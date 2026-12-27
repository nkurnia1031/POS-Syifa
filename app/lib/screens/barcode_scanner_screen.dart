import 'package:flutter/material.dart';
import 'package:flutter/services.dart';
import 'package:mobile_scanner/mobile_scanner.dart';
import '../data/app_database.dart';
import '../domain/barcode_scan_service.dart';
import '../theme/pos_theme.dart';

typedef ScannerViewBuilder = Widget Function(
  BuildContext context,
  void Function(String code) onBarcodeDetected,
  VoidCallback onPermissionError,
);

/// Layar pemindai barcode kamera HP (ML Kit) untuk Kasir Toko maupun pengisian form CRUD produk.
class BarcodeScannerScreen extends StatefulWidget {
  final BarcodeScanService? scanService;
  final bool Function(CatalogProduct product)? onProductAdded;
  final void Function(CatalogProduct product)? onProductRegistered;
  final bool isOwner;
  final bool pickCodeOnly;
  final ScannerViewBuilder? scannerViewBuilder;

  const BarcodeScannerScreen({
    super.key,
    this.scanService,
    this.onProductAdded,
    this.onProductRegistered,
    this.isOwner = true,
    this.pickCodeOnly = false,
    this.scannerViewBuilder,
  });

  /// Membuka pemindai kamera khusus untuk mengambil kode barcode ke form Produk Katalog.
  static Future<String?> pickBarcode(
    BuildContext context, {
    ScannerViewBuilder? scannerViewBuilder,
  }) {
    return Navigator.of(context).push<String>(
      MaterialPageRoute(
        builder: (_) => BarcodeScannerScreen(
          pickCodeOnly: true,
          scannerViewBuilder: scannerViewBuilder,
        ),
      ),
    );
  }

  @override
  State<BarcodeScannerScreen> createState() => _BarcodeScannerScreenState();
}

class _BarcodeScannerScreenState extends State<BarcodeScannerScreen> {
  MobileScannerController? _controller;
  bool _cameraError = false;
  bool _busy = false;
  bool _torchOn = false;
  String? _lastScannedCode;
  DateTime? _lastScanTime;
  String? _feedbackBanner;
  bool _feedbackIsWarning = false;
  int _scannedCount = 0;

  @override
  void initState() {
    super.initState();
    if (widget.scannerViewBuilder == null) {
      _controller = MobileScannerController(
        detectionSpeed: DetectionSpeed.normal,
        facing: CameraFacing.back,
      );
    }
  }

  @override
  void dispose() {
    _controller?.dispose();
    super.dispose();
  }

  Future<void> _handleCode(String rawCode) async {
    final code = rawCode.trim();
    if (code.isEmpty || _busy) return;

    if (widget.pickCodeOnly) {
      _busy = true;
      HapticFeedback.mediumImpact();
      SystemSound.play(SystemSoundType.click);
      if (mounted) {
        Navigator.of(context).pop(code);
      }
      return;
    }

    final scanService = widget.scanService;
    final onProductAdded = widget.onProductAdded;
    if (scanService == null || onProductAdded == null) return;

    final now = DateTime.now();
    if (_lastScannedCode == code &&
        _lastScanTime != null &&
        now.difference(_lastScanTime!).inMilliseconds < 1200) {
      return;
    }

    if (mounted) {
      setState(() => _busy = true);
    }
    _lastScannedCode = code;
    _lastScanTime = now;

    try {
      final result = await scanService.lookupBarcode(code);
      if (!mounted) return;

      if (result.status == BarcodeLookupStatus.matched &&
          result.product != null) {
        final added = onProductAdded(result.product!);
        if (added) {
          HapticFeedback.mediumImpact();
          SystemSound.play(SystemSoundType.click);
          setState(() {
            _scannedCount += 1;
            _feedbackIsWarning = false;
            _feedbackBanner =
                'Masuk keranjang: ${result.product!.name} (${formatRupiah(result.product!.sellPrice)})';
          });
        } else {
          HapticFeedback.heavyImpact();
          setState(() {
            _feedbackIsWarning = true;
            _feedbackBanner =
                'Stok ${result.product!.name} sudah mencapai batas (${formatQty(result.product!.stockQty)} ${result.product!.unit}).';
          });
        }
      } else if (result.status == BarcodeLookupStatus.notFound) {
        HapticFeedback.heavyImpact();
        await _showUnregisteredDialog(result.barcode);
      }
    } finally {
      if (mounted) {
        setState(() => _busy = false);
      }
    }
  }

  Future<void> _showUnregisteredDialog(String barcode) async {
    final action = await showPosModalSheet<String>(
      context: context,
      heightFraction: PosModalHeights.compact,
      builder: (ctx) => SafeArea(
        child: Padding(
          padding: const EdgeInsets.all(20),
          child: Column(
            mainAxisSize: MainAxisSize.min,
            crossAxisAlignment: CrossAxisAlignment.stretch,
            children: [
              Text(
                'Barcode Belum Terdaftar',
                style: Theme.of(ctx).textTheme.titleLarge,
              ),
              const SizedBox(height: 8),
              Text(
                widget.isOwner
                    ? 'Kode $barcode belum ada di Produk Katalog. Daftarkan sekarang atau kembali ke Kasir.'
                    : 'Kode $barcode belum ada di Produk Katalog. Hubungi Pemilik untuk mendaftarkan produk ini.',
                style: Theme.of(ctx).textTheme.bodyMedium,
              ),
              const SizedBox(height: 16),
              if (widget.isOwner) ...[
                FilledButton(
                  key: const Key('scan-register-product-button'),
                  onPressed: () => Navigator.of(ctx).pop('register'),
                  child: const Text('Daftarkan Produk Baru'),
                ),
                const SizedBox(height: 8),
              ],
              OutlinedButton(
                key: const Key('scan-back-kasir-button'),
                onPressed: () => Navigator.of(ctx).pop('back'),
                child: const Text('Kembali ke Kasir'),
              ),
            ],
          ),
        ),
      ),
    );

    if (!mounted) return;
    if (action == 'register') {
      await _showQuickRegisterSheet(barcode);
    } else if (action == 'back') {
      Navigator.of(context).pop();
    }
  }

  Future<void> _showQuickRegisterSheet(String barcode) async {
    final scanService = widget.scanService;
    if (scanService == null) return;

    final nameController = TextEditingController();
    final priceController = TextEditingController();
    final stockController = TextEditingController(text: '0');
    String selectedCategory = PosCategories.sembako;
    String selectedUnit = PosUnits.pcs;
    bool trackStock = false;
    String? formError;

    final created = await showPosModalSheet<CatalogProduct>(
      context: context,
      heightFraction: PosModalHeights.longForm,
      builder: (ctx) => StatefulBuilder(
        builder: (ctx, setModalState) => SafeArea(
          child: SingleChildScrollView(
            padding: EdgeInsets.fromLTRB(
              16,
              16,
              16,
              MediaQuery.of(ctx).viewInsets.bottom + 20,
            ),
            child: Column(
              mainAxisSize: MainAxisSize.min,
              crossAxisAlignment: CrossAxisAlignment.stretch,
              children: [
                Text(
                  'Daftar Produk Cepat',
                  style: Theme.of(ctx).textTheme.titleLarge,
                ),
                const SizedBox(height: 4),
                Text(
                  'Barcode: $barcode',
                  style: Theme.of(ctx).textTheme.bodyMedium,
                ),
                const SizedBox(height: 12),
                TextField(
                  key: const Key('quick-product-name'),
                  controller: nameController,
                  decoration: const InputDecoration(
                    labelText: 'Nama Produk',
                  ),
                ),
                const SizedBox(height: 10),
                TextField(
                  key: const Key('quick-product-price'),
                  controller: priceController,
                  keyboardType: TextInputType.number,
                  inputFormatters: [FilteringTextInputFormatter.digitsOnly],
                  decoration: const InputDecoration(
                    labelText: 'Harga Jual (Rp)',
                  ),
                ),
                const SizedBox(height: 10),
                Wrap(
                  spacing: 8,
                  runSpacing: 8,
                  children: [
                    PosCategories.sembako,
                    PosCategories.jajanan,
                    PosCategories.sayuranIkan,
                  ].map((cat) {
                    final active = cat == selectedCategory;
                    return ConstrainedBox(
                      constraints: const BoxConstraints(minHeight: 48),
                      child: ChoiceChip(
                        label: Text(cat),
                        selected: active,
                        selectedColor: PosColors.primary,
                        showCheckmark: false,
                        labelStyle: TextStyle(
                          color: active ? Colors.white : PosColors.textPrimary,
                          fontWeight: FontWeight.w600,
                        ),
                        onSelected: (_) =>
                            setModalState(() => selectedCategory = cat),
                      ),
                    );
                  }).toList(),
                ),
                const SizedBox(height: 8),
                Wrap(
                  spacing: 8,
                  runSpacing: 8,
                  children: PosUnits.all.map((unit) {
                    final active = unit == selectedUnit;
                    return ConstrainedBox(
                      constraints: const BoxConstraints(minHeight: 48),
                      child: ChoiceChip(
                        label: Text(unit),
                        selected: active,
                        selectedColor: PosColors.textPrimary,
                        showCheckmark: false,
                        labelStyle: TextStyle(
                          color: active ? Colors.white : PosColors.textPrimary,
                          fontWeight: FontWeight.w600,
                        ),
                        onSelected: (_) =>
                            setModalState(() => selectedUnit = unit),
                      ),
                    );
                  }).toList(),
                ),
                const SizedBox(height: 8),
                SwitchListTile(
                  contentPadding: EdgeInsets.zero,
                  title: const Text('Lacak stok otomatis'),
                  value: trackStock,
                  onChanged: (v) => setModalState(() => trackStock = v),
                ),
                if (trackStock) ...[
                  TextField(
                    key: const Key('quick-product-stock'),
                    controller: stockController,
                    keyboardType:
                        const TextInputType.numberWithOptions(decimal: true),
                    inputFormatters: [
                      FilteringTextInputFormatter.allow(RegExp(r'[0-9.,]')),
                    ],
                    decoration: InputDecoration(
                      labelText: 'Stok Awal ($selectedUnit)',
                    ),
                  ),
                  const SizedBox(height: 10),
                ],
                if (formError != null) ...[
                  Text(
                    formError!,
                    style: const TextStyle(
                      color: PosColors.dangerText,
                      fontWeight: FontWeight.w600,
                    ),
                  ),
                  const SizedBox(height: 8),
                ],
                FilledButton(
                  key: const Key('quick-product-save'),
                  onPressed: () async {
                    final sellPrice = int.tryParse(priceController.text) ?? 0;
                    final stockQty = double.tryParse(
                          stockController.text.replaceAll(',', '.'),
                        ) ??
                        0.0;
                    try {
                      final prod = await scanService.registerQuickProduct(
                        barcode: barcode,
                        name: nameController.text,
                        category: selectedCategory,
                        unit: selectedUnit,
                        sellPrice: sellPrice,
                        trackStock: trackStock,
                        stockQty: stockQty,
                      );
                      if (!ctx.mounted) return;
                      Navigator.of(ctx).pop(prod);
                    } on ArgumentError catch (e) {
                      setModalState(() {
                        formError =
                            e.message?.toString() ?? 'Data produk belum lengkap.';
                      });
                    }
                  },
                  child: const Text('Simpan & Masuk Keranjang'),
                ),
              ],
            ),
          ),
        ),
      ),
    );

    nameController.dispose();
    priceController.dispose();
    stockController.dispose();

    if (created != null && mounted) {
      widget.onProductRegistered?.call(created);
      final added = widget.onProductAdded?.call(created) ?? false;
      setState(() {
        if (added) {
          _scannedCount += 1;
          _feedbackIsWarning = false;
          _feedbackBanner =
              'Produk baru masuk keranjang: ${created.name} (${formatRupiah(created.sellPrice)})';
        } else {
          _feedbackIsWarning = true;
          _feedbackBanner =
              'Produk ${created.name} terdaftar (stok awal 0, belum masuk keranjang).';
        }
      });
    }
  }

  Future<void> _retryCamera() async {
    setState(() => _cameraError = false);
    if (_controller == null) return;
    try {
      await _controller!.start();
    } catch (_) {
      if (!mounted) return;
      setState(() => _cameraError = true);
    }
  }

  Future<void> _toggleTorch() async {
    if (_controller == null) return;
    try {
      await _controller!.toggleTorch();
      if (!mounted) return;
      setState(() => _torchOn = !_torchOn);
    } catch (_) {
      if (!mounted) return;
      setState(() {
        _feedbackIsWarning = true;
        _feedbackBanner = 'Lampu kilat tidak tersedia di perangkat ini.';
      });
    }
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      backgroundColor: Colors.black,
      appBar: AppBar(
        backgroundColor: PosColors.surface,
        surfaceTintColor: Colors.transparent,
        title: Text(
          widget.pickCodeOnly ? 'Scan Barcode Produk' : 'Scan Barcode',
        ),
        actions: [
          if (_controller != null && !_cameraError)
            IconButton(
              tooltip: 'Lampu Kilat',
              onPressed: _toggleTorch,
              icon: Icon(
                _torchOn ? Icons.flash_on : Icons.flash_off,
                color: PosColors.primary,
              ),
            ),
        ],
      ),
      body: _cameraError
          ? Container(
              color: PosColors.canvas,
              padding: const EdgeInsets.all(24),
              child: Center(
                child: Container(
                  padding: const EdgeInsets.all(20),
                  decoration: BoxDecoration(
                    color: PosColors.dangerSoft,
                    borderRadius: BorderRadius.circular(PosRadii.card),
                    border: Border.all(color: PosColors.danger.withAlpha(77)),
                  ),
                  child: Column(
                    mainAxisSize: MainAxisSize.min,
                    children: [
                      const Icon(
                        Icons.videocam_off_outlined,
                        size: 40,
                        color: PosColors.danger,
                      ),
                      const SizedBox(height: 12),
                      const Text(
                        'Izin kamera ditolak atau kamera tidak tersedia. Aktifkan izin kamera pada pengaturan HP lalu coba lagi.',
                        textAlign: TextAlign.center,
                        style: TextStyle(
                          color: PosColors.dangerText,
                          fontWeight: FontWeight.w600,
                        ),
                      ),
                      const SizedBox(height: 16),
                      FilledButton(
                        key: const Key('scan-retry-camera'),
                        style: FilledButton.styleFrom(
                          backgroundColor: PosColors.danger,
                        ),
                        onPressed: _retryCamera,
                        child: const Text('Coba Lagi'),
                      ),
                    ],
                  ),
                ),
              ),
            )
          : Stack(
              fit: StackFit.expand,
              children: [
                if (widget.scannerViewBuilder != null)
                  widget.scannerViewBuilder!(
                    context,
                    _handleCode,
                    () => setState(() => _cameraError = true),
                  )
                else
                  MobileScanner(
                    controller: _controller,
                    onDetect: (capture) {
                      for (final barcode in capture.barcodes) {
                        final raw = barcode.rawValue;
                        if (raw != null && raw.trim().isNotEmpty) {
                          _handleCode(raw);
                          break;
                        }
                      }
                    },
                    errorBuilder: (context, error, child) {
                      WidgetsBinding.instance.addPostFrameCallback((_) {
                        if (mounted && !_cameraError) {
                          setState(() => _cameraError = true);
                        }
                      });
                      return const SizedBox.shrink();
                    },
                  ),
                Center(
                  child: Container(
                    width: 260,
                    height: 160,
                    decoration: BoxDecoration(
                      border: Border.all(color: PosColors.success, width: 3),
                      borderRadius: BorderRadius.circular(14),
                    ),
                  ),
                ),
                Positioned(
                  left: 16,
                  right: 16,
                  bottom: 24,
                  child: SafeArea(
                    child: Column(
                      mainAxisSize: MainAxisSize.min,
                      crossAxisAlignment: CrossAxisAlignment.stretch,
                      children: [
                        if (widget.pickCodeOnly)
                          Container(
                            margin: const EdgeInsets.only(bottom: 10),
                            padding: const EdgeInsets.all(10),
                            decoration: BoxDecoration(
                              color: PosColors.surface,
                              borderRadius:
                                  BorderRadius.circular(PosRadii.control),
                            ),
                            child: const Text(
                              'Arahkan kamera ke barcode kemasan untuk mengisi kolom otomatis.',
                              textAlign: TextAlign.center,
                              style: TextStyle(
                                color: PosColors.textPrimary,
                                fontWeight: FontWeight.w600,
                              ),
                            ),
                          ),
                        if (_busy && !widget.pickCodeOnly)
                          Container(
                            margin: const EdgeInsets.only(bottom: 10),
                            padding: const EdgeInsets.all(10),
                            decoration: BoxDecoration(
                              color: PosColors.surface,
                              borderRadius:
                                  BorderRadius.circular(PosRadii.control),
                            ),
                            child: const Row(
                              mainAxisAlignment: MainAxisAlignment.center,
                              children: [
                                SizedBox(
                                  width: 16,
                                  height: 16,
                                  child: CircularProgressIndicator(
                                    strokeWidth: 2,
                                    color: PosColors.primary,
                                  ),
                                ),
                                SizedBox(width: 8),
                                Text(
                                  'Mencari barcode...',
                                  style: TextStyle(
                                    color: PosColors.textPrimary,
                                    fontWeight: FontWeight.w600,
                                  ),
                                ),
                              ],
                            ),
                          ),
                        if (_feedbackBanner != null)
                          Container(
                            margin: const EdgeInsets.only(bottom: 10),
                            padding: const EdgeInsets.all(12),
                            decoration: BoxDecoration(
                              color: _feedbackIsWarning
                                  ? PosColors.danger
                                  : PosColors.primary,
                              borderRadius:
                                  BorderRadius.circular(PosRadii.control),
                            ),
                            child: Text(
                              _feedbackBanner!,
                              textAlign: TextAlign.center,
                              style: const TextStyle(
                                color: Colors.white,
                                fontWeight: FontWeight.w700,
                              ),
                            ),
                          ),
                        FilledButton(
                          key: const Key('scan-finish-button'),
                          onPressed: () => Navigator.of(context).pop(),
                          child: Text(
                            widget.pickCodeOnly
                                ? 'Batal Scan'
                                : (_scannedCount > 0
                                    ? 'Selesai ($_scannedCount item masuk keranjang)'
                                    : 'Kembali ke Kasir'),
                          ),
                        ),
                      ],
                    ),
                  ),
                ),
              ],
            ),
    );
  }
}
