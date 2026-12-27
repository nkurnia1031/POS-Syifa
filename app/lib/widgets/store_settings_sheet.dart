import 'package:flutter/material.dart';
import '../data/app_database.dart';
import '../theme/pos_theme.dart';

const List<String> kDefaultBluetoothPrinters = [
  'RPP02N Thermal 58mm',
  'EPPOS EP58D Bluetooth',
  'Panda PRJ-58B Thermal',
];

/// Modal Pengaturan Toko & Printer Bluetooth Default (Tiket 17).
class StoreSettingsSheet extends StatefulWidget {
  final AppDatabase db;

  const StoreSettingsSheet({super.key, required this.db});

  static Future<StoreSetting?> show(
    BuildContext context, {
    required AppDatabase db,
  }) {
    return showPosModalSheet<StoreSetting>(
      context: context,
      maxHeightFactor: PosModalHeights.longForm,
      builder: (_) => StoreSettingsSheet(db: db),
    );
  }

  @override
  State<StoreSettingsSheet> createState() => _StoreSettingsSheetState();
}

class _StoreSettingsSheetState extends State<StoreSettingsSheet> {
  final _formKey = GlobalKey<FormState>();
  final _nameCtrl = TextEditingController();
  final _subtitleCtrl = TextEditingController();
  final _addressCtrl = TextEditingController();
  final _phoneCtrl = TextEditingController();
  final _footerCtrl = TextEditingController();

  String _selectedPrinter = kDefaultBluetoothPrinters.first;
  bool _loading = true;
  bool _saving = false;

  @override
  void initState() {
    super.initState();
    _load();
  }

  Future<void> _load() async {
    final s = await widget.db.getStoreSettings();
    if (!mounted) return;
    _nameCtrl.text = s.storeName;
    _subtitleCtrl.text = s.storeSubtitle;
    _addressCtrl.text = s.storeAddress;
    _phoneCtrl.text = s.storePhone;
    _footerCtrl.text = s.receiptFooter;
    _selectedPrinter = s.printerName;
    setState(() => _loading = false);
  }

  @override
  void dispose() {
    _nameCtrl.dispose();
    _subtitleCtrl.dispose();
    _addressCtrl.dispose();
    _phoneCtrl.dispose();
    _footerCtrl.dispose();
    super.dispose();
  }

  Future<void> _save() async {
    if (!(_formKey.currentState?.validate() ?? false)) return;
    setState(() => _saving = true);
    try {
      final updated = await widget.db.saveStoreSettings(
        storeName: _nameCtrl.text.trim(),
        storeSubtitle: _subtitleCtrl.text.trim(),
        storeAddress: _addressCtrl.text.trim(),
        storePhone: _phoneCtrl.text.trim(),
        receiptFooter: _footerCtrl.text.trim(),
        printerName: _selectedPrinter,
      );
      if (!mounted) return;
      Navigator.of(context).pop(updated);
    } finally {
      if (mounted) setState(() => _saving = false);
    }
  }

  @override
  Widget build(BuildContext context) {
    final bottomInset = MediaQuery.of(context).viewInsets.bottom;
    return SafeArea(
      child: Padding(
        padding: EdgeInsets.fromLTRB(16, 4, 16, 16 + bottomInset),
        child: _loading
            ? const SizedBox(
                height: 180,
                child: Center(child: CircularProgressIndicator()),
              )
            : Form(
                key: _formKey,
                child: SingleChildScrollView(
                  child: Column(
                    mainAxisSize: MainAxisSize.min,
                    crossAxisAlignment: CrossAxisAlignment.stretch,
                    children: [
                      Row(
                        mainAxisAlignment: MainAxisAlignment.spaceBetween,
                        children: [
                          Text(
                            'Pengaturan Toko & Printer',
                            style: Theme.of(context).textTheme.titleLarge,
                          ),
                          IconButton(
                            tooltip: 'Tutup',
                            onPressed: () => Navigator.of(context).pop(),
                            icon: const Icon(Icons.close),
                          ),
                        ],
                      ),
                      const SizedBox(height: 12),
                      TextFormField(
                        key: const Key('settings-store-name'),
                        controller: _nameCtrl,
                        decoration: const InputDecoration(
                          labelText: 'Nama Toko (Header Struk)',
                        ),
                        validator: (v) => (v == null || v.trim().isEmpty)
                            ? 'Nama toko wajib diisi'
                            : null,
                      ),
                      const SizedBox(height: 10),
                      TextFormField(
                        key: const Key('settings-store-subtitle'),
                        controller: _subtitleCtrl,
                        decoration: const InputDecoration(
                          labelText: 'Subjudul / Jenis Usaha',
                        ),
                      ),
                      const SizedBox(height: 10),
                      TextFormField(
                        key: const Key('settings-store-address'),
                        controller: _addressCtrl,
                        decoration: const InputDecoration(
                          labelText: 'Alamat Toko',
                        ),
                      ),
                      const SizedBox(height: 10),
                      TextFormField(
                        key: const Key('settings-store-phone'),
                        controller: _phoneCtrl,
                        keyboardType: TextInputType.phone,
                        decoration: const InputDecoration(
                          labelText: 'Nomor HP / WhatsApp Toko',
                        ),
                      ),
                      const SizedBox(height: 10),
                      TextFormField(
                        key: const Key('settings-receipt-footer'),
                        controller: _footerCtrl,
                        decoration: const InputDecoration(
                          labelText: 'Catatan Kaki Struk 58mm',
                        ),
                      ),
                      const SizedBox(height: 14),
                      Text(
                        'Printer Thermal Bluetooth Default',
                        style: PosTheme.sectionTitle,
                      ),
                      const SizedBox(height: 8),
                      for (final printer in kDefaultBluetoothPrinters)
                        Padding(
                          padding: const EdgeInsets.only(bottom: 8),
                          child: InkWell(
                            borderRadius:
                                BorderRadius.circular(PosRadii.control),
                            onTap: () =>
                                setState(() => _selectedPrinter = printer),
                            child: Container(
                              padding: const EdgeInsets.symmetric(
                                horizontal: 12,
                                vertical: 10,
                              ),
                              decoration: BoxDecoration(
                                color: _selectedPrinter == printer
                                    ? PosColors.primarySoft
                                    : PosColors.surfaceMuted,
                                borderRadius:
                                    BorderRadius.circular(PosRadii.control),
                                border: Border.all(
                                  color: _selectedPrinter == printer
                                      ? PosColors.primary
                                      : PosColors.border,
                                ),
                              ),
                              child: Row(
                                children: [
                                  Icon(
                                    Icons.bluetooth_connected,
                                    size: 18,
                                    color: _selectedPrinter == printer
                                        ? PosColors.primary
                                        : PosColors.textSecondary,
                                  ),
                                  const SizedBox(width: 10),
                                  Expanded(
                                    child: Text(
                                      printer,
                                      style: TextStyle(
                                        fontWeight: FontWeight.w600,
                                        color: _selectedPrinter == printer
                                            ? PosColors.primary
                                            : PosColors.textPrimary,
                                      ),
                                    ),
                                  ),
                                  if (_selectedPrinter == printer)
                                    const Icon(
                                      Icons.check_circle,
                                      size: 18,
                                      color: PosColors.primary,
                                    ),
                                ],
                              ),
                            ),
                          ),
                        ),
                      const SizedBox(height: 12),
                      FilledButton.icon(
                        key: const Key('settings-save-button'),
                        onPressed: _saving ? null : _save,
                        icon: const Icon(Icons.save_outlined),
                        label: Text(
                          _saving
                              ? 'Menyimpan...'
                              : 'Simpan Pengaturan Toko',
                        ),
                      ),
                    ],
                  ),
                ),
              ),
      ),
    );
  }
}
