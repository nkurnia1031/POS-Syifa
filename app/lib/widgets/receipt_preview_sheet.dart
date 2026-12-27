import 'package:flutter/material.dart';
import 'package:flutter/services.dart';
import '../data/app_database.dart';
import '../domain/kasbon_service.dart';
import '../domain/store_checkout_service.dart';
import '../theme/pos_theme.dart';
import 'store_settings_sheet.dart';

class ThermalReceiptLine {
  final String label;
  final String detail;
  final int subtotal;

  const ThermalReceiptLine({
    required this.label,
    required this.detail,
    required this.subtotal,
  });
}

class ThermalReceiptData {
  final String storeName;
  final String storeSubtitle;
  final String storeAddress;
  final String storePhone;
  final String receiptFooter;
  final String printerName;
  final String transactionId;
  final DateTime createdAt;
  final String paymentMethodLabel;
  final String? customerName;
  final List<ThermalReceiptLine> lines;
  final int subtotalAmount;
  final int discountAmount;
  final int totalAmount;
  final int paidAmount;
  final int changeAmount;
  final String? footerNote;

  const ThermalReceiptData({
    this.storeName = 'TOKO SYIFA',
    this.storeSubtitle = 'Sembako, Sayur & Jasa Saldo',
    this.storeAddress = 'Jl. Pasar Baru No. 12, Banjar',
    this.storePhone = '0812-3456-7890',
    this.receiptFooter = 'Terima kasih sudah berbelanja',
    this.printerName = 'RPP02N Thermal 58mm',
    required this.transactionId,
    required this.createdAt,
    required this.paymentMethodLabel,
    this.customerName,
    required this.lines,
    required this.subtotalAmount,
    this.discountAmount = 0,
    required this.totalAmount,
    required this.paidAmount,
    required this.changeAmount,
    this.footerNote,
  });

  ThermalReceiptData applyStoreSetting(StoreSetting setting) {
    return ThermalReceiptData(
      storeName: setting.storeName,
      storeSubtitle: setting.storeSubtitle,
      storeAddress: setting.storeAddress,
      storePhone: setting.storePhone,
      receiptFooter: setting.receiptFooter,
      printerName: setting.printerName,
      transactionId: transactionId,
      createdAt: createdAt,
      paymentMethodLabel: paymentMethodLabel,
      customerName: customerName,
      lines: lines,
      subtotalAmount: subtotalAmount,
      discountAmount: discountAmount,
      totalAmount: totalAmount,
      paidAmount: paidAmount,
      changeAmount: changeAmount,
      footerNote: footerNote,
    );
  }

  String toWhatsAppText() {
    final buf = StringBuffer()
      ..writeln('*$storeName*')
      ..writeln(storeSubtitle);
    if (storeAddress.isNotEmpty) buf.writeln(storeAddress);
    if (storePhone.isNotEmpty) buf.writeln('HP/WA: $storePhone');
    buf
      ..writeln('--------------------------------')
      ..writeln('No. Ref: #${transactionId.replaceAll('-', '').toUpperCase().substring(0, transactionId.replaceAll('-', '').length > 8 ? 8 : transactionId.replaceAll('-', '').length)}');
    if (customerName != null && customerName!.isNotEmpty) {
      buf.writeln('Pelanggan: $customerName');
    }
    buf.writeln('Metode: $paymentMethodLabel');
    buf.writeln('--------------------------------');
    for (final line in lines) {
      buf.writeln('${line.label} (${line.detail}): ${formatRupiah(line.subtotal)}');
    }
    buf
      ..writeln('--------------------------------')
      ..writeln('Subtotal: ${formatRupiah(subtotalAmount)}')
      ..writeln('Diskon: ${discountAmount > 0 ? '-${formatRupiah(discountAmount)}' : 'Rp0'}')
      ..writeln('*TOTAL: ${formatRupiah(totalAmount)}*');
    if (paidAmount > 0) {
      buf
        ..writeln('Diterima: ${formatRupiah(paidAmount)}')
        ..writeln('Kembalian: ${formatRupiah(changeAmount)}');
    }
    if (footerNote != null && footerNote!.isNotEmpty) {
      buf.writeln(footerNote);
    }
    buf.writeln(receiptFooter);
    return buf.toString().trim();
  }

  factory ThermalReceiptData.fromStoreCheckout({
    required CheckoutResult result,
    required List<CartItem> items,
    String? customerName,
    DateTime? createdAt,
    StoreSetting? storeSetting,
  }) {
    final methodLabel = result.paymentMethod == PaymentMethod.cash
        ? 'Tunai'
        : (result.paymentMethod == PaymentMethod.transfer
            ? 'Transfer / QRIS'
            : 'Kasbon (Belum Lunas)');
    final base = ThermalReceiptData(
      transactionId: result.transactionId,
      createdAt: createdAt ?? DateTime.now(),
      paymentMethodLabel: methodLabel,
      customerName: customerName,
      lines: items
          .map(
            (i) => ThermalReceiptLine(
              label: i.label,
              detail:
                  '${formatQty(i.qty)} ${i.unit} x ${formatRupiah(i.unitPrice)}',
              subtotal: i.subtotal,
            ),
          )
          .toList(),
      subtotalAmount: result.subtotalAmount,
      discountAmount: result.discountAmount,
      totalAmount: result.totalAmount,
      paidAmount: result.paidAmount,
      changeAmount: result.changeAmount,
    );
    return storeSetting != null ? base.applyStoreSetting(storeSetting) : base;
  }

  factory ThermalReceiptData.fromKasbonDetail(
    KasbonOriginTransactionDetail detail, {
    StoreSetting? storeSetting,
  }) {
    final entry = detail.entry;
    ThermalReceiptData base;
    if (detail.isJasaSaldo && detail.jasaSaldoTransaction != null) {
      final tx = detail.jasaSaldoTransaction!;
      final svcLabel = tx.serviceType == 'tarik_tunai'
          ? 'Tarik Tunai'
          : 'Top-Up / Transfer';
      final srcName = detail.balanceSource?.name ?? tx.balanceSourceId;
      final total = tx.principalAmount + tx.adminFee;
      base = ThermalReceiptData(
        transactionId: tx.id,
        createdAt: tx.createdAt,
        paymentMethodLabel: 'Kasbon Jasa Saldo',
        customerName: detail.customer?.name,
        lines: [
          ThermalReceiptLine(
            label: '$svcLabel $srcName',
            detail: 'Nominal pokok',
            subtotal: tx.principalAmount,
          ),
          ThermalReceiptLine(
            label: 'Biaya Admin Jasa',
            detail: 'Layanan saldo',
            subtotal: tx.adminFee,
          ),
        ],
        subtotalAmount: total,
        discountAmount: 0,
        totalAmount: total,
        paidAmount: 0,
        changeAmount: 0,
        footerNote: entry.remainingAmount > 0
            ? 'Sisa Kasbon: ${formatRupiah(entry.remainingAmount)}'
            : 'Status Kasbon: LUNAS',
      );
    } else {
      final storeTx = detail.storeTransaction;
      final subtotal = storeTx != null && storeTx.subtotalAmount > 0
          ? storeTx.subtotalAmount
          : entry.originalAmount;
      final discount = storeTx?.discountAmount ?? 0;
      final total = storeTx?.totalAmount ?? entry.originalAmount;
      base = ThermalReceiptData(
        transactionId: entry.originTxId,
        createdAt: storeTx?.createdAt ?? entry.createdAt,
        paymentMethodLabel: 'Kasbon Kasir Toko',
        customerName: detail.customer?.name,
        lines: detail.storeItems
            .map(
              (i) => ThermalReceiptLine(
                label: i.label,
                detail:
                    '${formatQty(i.qty)} ${i.unit} x ${formatRupiah(i.unitPrice)}',
                subtotal: i.subtotal,
              ),
            )
            .toList(),
        subtotalAmount: subtotal,
        discountAmount: discount,
        totalAmount: total,
        paidAmount: 0,
        changeAmount: 0,
        footerNote: entry.remainingAmount > 0
            ? 'Sisa Kasbon: ${formatRupiah(entry.remainingAmount)}'
            : 'Status Kasbon: LUNAS',
      );
    }
    return storeSetting != null ? base.applyStoreSetting(storeSetting) : base;
  }
}

enum _ReceiptPrintStatus { idle, printing, printed }

/// Modal Pratinjau & Cetak Struk Thermal Bluetooth 58mm (Tiket 17).
class ReceiptPreviewSheet extends StatefulWidget {
  final ThermalReceiptData data;

  const ReceiptPreviewSheet({
    super.key,
    required this.data,
  });

  static Future<void> show(
    BuildContext context, {
    required ThermalReceiptData data,
  }) {
    return showPosModalSheet<void>(
      context: context,
      maxHeightFactor: PosModalHeights.longForm,
      builder: (_) => ReceiptPreviewSheet(data: data),
    );
  }

  @override
  State<ReceiptPreviewSheet> createState() => _ReceiptPreviewSheetState();
}

class _ReceiptPreviewSheetState extends State<ReceiptPreviewSheet> {
  _ReceiptPrintStatus _status = _ReceiptPrintStatus.idle;
  late String _activePrinter;

  @override
  void initState() {
    super.initState();
    _activePrinter = widget.data.printerName;
  }

  String _formatTimestamp(DateTime dt) {
    final local = dt.toLocal();
    final hh = local.hour.toString().padLeft(2, '0');
    final mm = local.minute.toString().padLeft(2, '0');
    return '${formatShortDate(local)}, $hh:$mm';
  }

  String _shortRef(String id) {
    final clean = id.replaceAll('-', '').toUpperCase();
    return clean.length > 8 ? clean.substring(0, 8) : clean;
  }

  Future<void> _printBluetooth() async {
    setState(() => _status = _ReceiptPrintStatus.printing);
    await Future<void>.delayed(const Duration(milliseconds: 250));
    if (!mounted) return;
    setState(() => _status = _ReceiptPrintStatus.printed);
  }

  Future<void> _shareToWhatsApp() async {
    final text = widget.data.toWhatsAppText();
    await Clipboard.setData(ClipboardData(text: text));
    if (!mounted) return;
    ScaffoldMessenger.of(context).showSnackBar(
      const SnackBar(
        content: Text('Teks struk siap kirim ke WhatsApp disalin ke clipboard.'),
      ),
    );
  }

  Future<void> _pickPrinter() async {
    final picked = await showPosModalSheet<String>(
      context: context,
      maxHeightFactor: PosModalHeights.compact,
      builder: (ctx) => SafeArea(
        child: Padding(
          padding: const EdgeInsets.fromLTRB(16, 4, 16, 20),
          child: Column(
            mainAxisSize: MainAxisSize.min,
            crossAxisAlignment: CrossAxisAlignment.stretch,
            children: [
              Text(
                'Pilih Printer Thermal Bluetooth',
                style: Theme.of(ctx).textTheme.titleMedium,
              ),
              const SizedBox(height: 12),
              for (final p in kDefaultBluetoothPrinters)
                ListTile(
                  leading: const Icon(Icons.bluetooth_connected),
                  title: Text(p),
                  trailing: _activePrinter == p
                      ? const Icon(Icons.check_circle, color: PosColors.primary)
                      : null,
                  onTap: () => Navigator.of(ctx).pop(p),
                ),
            ],
          ),
        ),
      ),
    );
    if (picked != null && mounted) {
      setState(() => _activePrinter = picked);
    }
  }

  @override
  Widget build(BuildContext context) {
    final d = widget.data;
    const monoStyle = TextStyle(
      fontFamily: 'monospace',
      fontSize: 12.5,
      height: 1.38,
      color: PosColors.textPrimary,
    );

    return SafeArea(
      child: SingleChildScrollView(
        padding: const EdgeInsets.fromLTRB(16, 4, 16, 20),
        child: Column(
          mainAxisSize: MainAxisSize.min,
          crossAxisAlignment: CrossAxisAlignment.stretch,
          children: [
            Row(
              mainAxisAlignment: MainAxisAlignment.spaceBetween,
              children: [
                Text(
                  'Pratinjau Struk 58mm',
                  style: Theme.of(context).textTheme.titleLarge,
                ),
                IconButton(
                  tooltip: 'Tutup',
                  onPressed: () => Navigator.of(context).pop(),
                  icon: const Icon(Icons.close),
                ),
              ],
            ),
            const SizedBox(height: 8),
            Center(
              child: Container(
                key: const Key('thermal-receipt-paper'),
                width: double.infinity,
                constraints: const BoxConstraints(maxWidth: 312),
                padding: const EdgeInsets.fromLTRB(16, 18, 16, 18),
                decoration: BoxDecoration(
                  color: const Color(0xFFFFFDF9),
                  borderRadius: BorderRadius.circular(8),
                  border: Border.all(color: PosColors.border, width: 1.2),
                ),
                child: Column(
                  crossAxisAlignment: CrossAxisAlignment.stretch,
                  children: [
                    Text(
                      d.storeName,
                      textAlign: TextAlign.center,
                      style: monoStyle.copyWith(
                        fontSize: 16,
                        fontWeight: FontWeight.w800,
                        letterSpacing: 0.6,
                      ),
                    ),
                    const SizedBox(height: 2),
                    Text(
                      d.storeSubtitle,
                      textAlign: TextAlign.center,
                      style: monoStyle.copyWith(
                        fontSize: 11.5,
                        color: PosColors.textSecondary,
                      ),
                    ),
                    if (d.storeAddress.isNotEmpty)
                      Text(
                        d.storeAddress,
                        textAlign: TextAlign.center,
                        style: monoStyle.copyWith(
                          fontSize: 11,
                          color: PosColors.textSecondary,
                        ),
                      ),
                    if (d.storePhone.isNotEmpty)
                      Text(
                        'HP/WA: ${d.storePhone}',
                        textAlign: TextAlign.center,
                        style: monoStyle.copyWith(
                          fontSize: 11,
                          color: PosColors.textSecondary,
                        ),
                      ),
                    const SizedBox(height: 8),
                    const Text(
                      '--------------------------------',
                      textAlign: TextAlign.center,
                      maxLines: 1,
                      overflow: TextOverflow.clip,
                      style: monoStyle,
                    ),
                    _paperMetaRow(
                      'Waktu',
                      _formatTimestamp(d.createdAt),
                      monoStyle,
                    ),
                    _paperMetaRow(
                      'No. Ref',
                      '#${_shortRef(d.transactionId)}',
                      monoStyle,
                    ),
                    if (d.customerName != null && d.customerName!.isNotEmpty)
                      _paperMetaRow('Pelanggan', d.customerName!, monoStyle),
                    const Text(
                      '--------------------------------',
                      textAlign: TextAlign.center,
                      maxLines: 1,
                      overflow: TextOverflow.clip,
                      style: monoStyle,
                    ),
                    const SizedBox(height: 4),
                    for (final line in d.lines) ...[
                      Text(
                        line.label,
                        style: monoStyle.copyWith(fontWeight: FontWeight.w700),
                      ),
                      Row(
                        mainAxisAlignment: MainAxisAlignment.spaceBetween,
                        children: [
                          Expanded(
                            child: Text(
                              line.detail,
                              style: monoStyle.copyWith(
                                fontSize: 11.5,
                                color: PosColors.textSecondary,
                              ),
                            ),
                          ),
                          Text(
                            formatRupiah(line.subtotal),
                            style: monoStyle.copyWith(
                              fontWeight: FontWeight.w600,
                            ),
                          ),
                        ],
                      ),
                      const SizedBox(height: 5),
                    ],
                    const Text(
                      '--------------------------------',
                      textAlign: TextAlign.center,
                      maxLines: 1,
                      overflow: TextOverflow.clip,
                      style: monoStyle,
                    ),
                    _paperMetaRow(
                      'Subtotal',
                      formatRupiah(d.subtotalAmount),
                      monoStyle,
                    ),
                    _paperMetaRow(
                      'Diskon',
                      d.discountAmount > 0
                          ? '-${formatRupiah(d.discountAmount)}'
                          : 'Rp0',
                      monoStyle,
                    ),
                    _paperMetaRow(
                      'TOTAL',
                      formatRupiah(d.totalAmount),
                      monoStyle.copyWith(
                        fontSize: 14,
                        fontWeight: FontWeight.w800,
                      ),
                    ),
                    const SizedBox(height: 4),
                    _paperMetaRow('Metode', d.paymentMethodLabel, monoStyle),
                    if (d.paidAmount > 0) ...[
                      _paperMetaRow(
                        'Diterima',
                        formatRupiah(d.paidAmount),
                        monoStyle,
                      ),
                      _paperMetaRow(
                        'Kembalian',
                        formatRupiah(d.changeAmount),
                        monoStyle.copyWith(fontWeight: FontWeight.w700),
                      ),
                    ],
                    if (d.footerNote != null && d.footerNote!.isNotEmpty) ...[
                      const SizedBox(height: 4),
                      Text(
                        d.footerNote!,
                        textAlign: TextAlign.center,
                        style: monoStyle.copyWith(
                          fontWeight: FontWeight.w700,
                          color: PosColors.kasbonText,
                        ),
                      ),
                    ],
                    const SizedBox(height: 6),
                    const Text(
                      '--------------------------------',
                      textAlign: TextAlign.center,
                      maxLines: 1,
                      overflow: TextOverflow.clip,
                      style: monoStyle,
                    ),
                    Text(
                      d.receiptFooter,
                      textAlign: TextAlign.center,
                      style: monoStyle.copyWith(
                        fontSize: 11.5,
                        color: PosColors.textSecondary,
                      ),
                    ),
                  ],
                ),
              ),
            ),
            const SizedBox(height: 14),
            Container(
              key: const Key('receipt-printer-panel'),
              padding: const EdgeInsets.all(12),
              decoration: BoxDecoration(
                color: PosColors.surfaceMuted,
                borderRadius: BorderRadius.circular(PosRadii.control),
                border: Border.all(color: PosColors.border),
              ),
              child: Row(
                children: [
                  const Icon(
                    Icons.bluetooth_connected,
                    size: 20,
                    color: PosColors.primary,
                  ),
                  const SizedBox(width: 10),
                  Expanded(
                    child: Column(
                      crossAxisAlignment: CrossAxisAlignment.start,
                      children: [
                        const Text(
                          'Printer Thermal Bluetooth',
                          style: TextStyle(
                            fontSize: 11.5,
                            color: PosColors.textSecondary,
                          ),
                        ),
                        Text(
                          '$_activePrinter • Terhubung',
                          style: const TextStyle(
                            fontSize: 13,
                            fontWeight: FontWeight.w700,
                            color: PosColors.textPrimary,
                          ),
                        ),
                      ],
                    ),
                  ),
                  TextButton(
                    key: const Key('receipt-change-printer-button'),
                    onPressed: _pickPrinter,
                    child: const Text('Ganti Printer'),
                  ),
                ],
              ),
            ),
            const SizedBox(height: 10),
            Container(
              key: const Key('receipt-print-status'),
              padding: const EdgeInsets.all(12),
              decoration: BoxDecoration(
                color: _status == _ReceiptPrintStatus.printed
                    ? PosColors.primarySoft
                    : PosColors.surface,
                borderRadius: BorderRadius.circular(PosRadii.control),
                border: Border.all(
                  color: _status == _ReceiptPrintStatus.printed
                      ? PosColors.primary
                      : PosColors.border,
                ),
              ),
              child: Row(
                children: [
                  Icon(
                    _status == _ReceiptPrintStatus.printed
                        ? Icons.check_circle_outline
                        : Icons.print_outlined,
                    size: 20,
                    color: _status == _ReceiptPrintStatus.printed
                        ? PosColors.primary
                        : PosColors.textSecondary,
                  ),
                  const SizedBox(width: 10),
                  Expanded(
                    child: Text(
                      _status == _ReceiptPrintStatus.printing
                          ? 'Mengirim ke Printer Thermal 58mm...'
                          : (_status == _ReceiptPrintStatus.printed
                              ? 'Struk 58mm berhasil dicetak.'
                              : 'Siap dicetak ke printer thermal 58mm.'),
                      style: TextStyle(
                        fontSize: 13,
                        fontWeight: FontWeight.w600,
                        color: _status == _ReceiptPrintStatus.printed
                            ? PosColors.primary
                            : PosColors.textPrimary,
                      ),
                    ),
                  ),
                ],
              ),
            ),
            const SizedBox(height: 12),
            Row(
              children: [
                Expanded(
                  flex: 3,
                  child: FilledButton.icon(
                    key: const Key('receipt-print-button'),
                    onPressed: _status == _ReceiptPrintStatus.printing
                        ? null
                        : _printBluetooth,
                    icon: const Icon(Icons.print_outlined),
                    label: Text(
                      _status == _ReceiptPrintStatus.printing
                          ? 'Mencetak...'
                          : (_status == _ReceiptPrintStatus.printed
                              ? 'Cetak Ulang (58mm)'
                              : 'Cetak Struk Bluetooth (58mm)'),
                    ),
                  ),
                ),
                const SizedBox(width: 8),
                Expanded(
                  flex: 2,
                  child: OutlinedButton.icon(
                    key: const Key('receipt-share-wa-button'),
                    onPressed: _shareToWhatsApp,
                    icon: const Icon(Icons.share_outlined, size: 18),
                    label: const Text('Bagikan WA'),
                  ),
                ),
              ],
            ),
          ],
        ),
      ),
    );
  }

  Widget _paperMetaRow(String label, String value, TextStyle style) {
    return Row(
      mainAxisAlignment: MainAxisAlignment.spaceBetween,
      children: [
        Text(label, style: style),
        const SizedBox(width: 8),
        Flexible(
          child: Text(
            value,
            textAlign: TextAlign.right,
            style: style,
          ),
        ),
      ],
    );
  }
}
