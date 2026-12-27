import 'package:flutter/material.dart';
import 'package:flutter/services.dart';
import '../data/app_database.dart';
import '../domain/kasbon_service.dart';
import '../domain/store_checkout_service.dart';
import '../theme/pos_theme.dart';
import 'pos_state_view.dart';
import 'quick_customer_dialog.dart';
import 'receipt_preview_sheet.dart';

/// Bottom sheet Checkout Kasir Toko (Tunai, Transfer/QRIS, dan Kasbon Pelanggan)
/// dengan kolom Diskon Transaksi (Rp) yang selalu terlihat beserta Subtotal, Diskon, dan Total Bayar.
class CheckoutSheet extends StatefulWidget {
  final List<CartItem> items;
  final List<BalanceSource> balanceSources;
  final List<Customer> customers;
  final StoreCheckoutService checkoutService;
  final KasbonService kasbonService;

  const CheckoutSheet({
    super.key,
    required this.items,
    required this.balanceSources,
    required this.customers,
    required this.checkoutService,
    required this.kasbonService,
  });

  @override
  State<CheckoutSheet> createState() => _CheckoutSheetState();
}

class _CheckoutSheetState extends State<CheckoutSheet> {
  PaymentMethod _method = PaymentMethod.cash;
  late final TextEditingController _discountController;
  late final TextEditingController _cashController;
  late List<Customer> _customers;
  String? _selectedSourceId;
  String? _selectedCustomerId;
  bool _cashFollowsExact = true;
  bool _submitting = false;
  String? _errorText;
  CheckoutResult? _completedResult;

  int get _subtotal => widget.checkoutService.calculateSubtotal(widget.items);
  int get _discountAmount => int.tryParse(_discountController.text) ?? 0;
  bool get _discountExceedsSubtotal => _discountAmount > _subtotal;
  int get _total => _discountExceedsSubtotal ? 0 : (_subtotal - _discountAmount);
  int get _paidAmount => int.tryParse(_cashController.text) ?? 0;
  int get _shortageAmount => _paidAmount < _total ? _total - _paidAmount : 0;
  int get _changeAmount => _paidAmount >= _total ? _paidAmount - _total : 0;

  @override
  void initState() {
    super.initState();
    _discountController = TextEditingController(text: '');
    _cashController = TextEditingController(text: '$_subtotal');
    _customers = List<Customer>.from(widget.customers);
    if (widget.balanceSources.isNotEmpty) {
      _selectedSourceId = widget.balanceSources.first.id;
    }
    if (_customers.isNotEmpty) {
      _selectedCustomerId = _customers.first.id;
    }
  }

  @override
  void dispose() {
    _discountController.dispose();
    _cashController.dispose();
    super.dispose();
  }

  void _onDiscountChanged(String _) {
    setState(() {
      _errorText = null;
      if (_cashFollowsExact && !_discountExceedsSubtotal) {
        _cashController.text = '$_total';
      }
    });
  }

  Future<void> _createQuickCustomer() async {
    final created = await QuickCustomerDialog.show(
      context,
      kasbonService: widget.kasbonService,
    );
    if (created != null && mounted) {
      setState(() {
        _customers = [..._customers, created];
        _selectedCustomerId = created.id;
        _errorText = null;
      });
    }
  }

  Future<void> _submitCheckout() async {
    if (_discountExceedsSubtotal) {
      setState(() {
        _errorText =
            'Diskon tidak boleh melebihi subtotal (${formatRupiah(_subtotal)}).';
      });
      return;
    }
    setState(() {
      _submitting = true;
      _errorText = null;
    });
    try {
      final CheckoutResult result;
      if (_method == PaymentMethod.cash) {
        result = await widget.checkoutService.checkoutCash(
          items: widget.items,
          paidAmount: _paidAmount,
          discountAmount: _discountAmount,
        );
      } else if (_method == PaymentMethod.transfer) {
        result = await widget.checkoutService.checkoutTransfer(
          items: widget.items,
          balanceSourceId: _selectedSourceId ?? '',
          discountAmount: _discountAmount,
        );
      } else {
        result = await widget.checkoutService.checkoutKasbon(
          items: widget.items,
          customerId: _selectedCustomerId ?? '',
          discountAmount: _discountAmount,
        );
      }
      if (!mounted) return;
      setState(() {
        _completedResult = result;
        _submitting = false;
      });
    } on ArgumentError catch (e) {
      if (!mounted) return;
      setState(() {
        _errorText = e.message?.toString() ?? 'Input pembayaran tidak valid.';
        _submitting = false;
      });
    } catch (_) {
      if (!mounted) return;
      setState(() {
        _errorText = 'Gagal menyimpan transaksi lokal. Silakan coba lagi.';
        _submitting = false;
      });
    }
  }

  @override
  Widget build(BuildContext context) {
    if (_completedResult != null) {
      return _buildSuccessReceipt(context, _completedResult!);
    }

    final quickAmounts = [
      _total,
      10000,
      20000,
      50000,
      100000,
      150000,
    ].toSet().toList()
      ..sort();

    final kasbonMissingCustomer = _method == PaymentMethod.kasbon &&
        (_selectedCustomerId == null || _selectedCustomerId!.isEmpty);
    final transferMissingSource = _method == PaymentMethod.transfer &&
        (_selectedSourceId == null || _selectedSourceId!.isEmpty);

    return SafeArea(
      child: SingleChildScrollView(
        padding: EdgeInsets.fromLTRB(
          16,
          16,
          16,
          MediaQuery.of(context).viewInsets.bottom + 20,
        ),
        child: Column(
          mainAxisSize: MainAxisSize.min,
          crossAxisAlignment: CrossAxisAlignment.stretch,
          children: [
            Row(
              mainAxisAlignment: MainAxisAlignment.spaceBetween,
              children: [
                Text('Checkout Kasir Toko',
                    style: Theme.of(context).textTheme.titleLarge),
                IconButton(
                  tooltip: 'Tutup',
                  onPressed: () => Navigator.of(context).pop(),
                  icon: const Icon(Icons.close),
                ),
              ],
            ),
            const SizedBox(height: 8),
            Container(
              padding: const EdgeInsets.all(14),
              decoration: BoxDecoration(
                color: PosColors.canvas,
                borderRadius: BorderRadius.circular(PosRadii.card),
                border: Border.all(color: PosColors.border),
              ),
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.stretch,
                children: [
                  ...widget.items.map(
                    (item) => Padding(
                      padding: const EdgeInsets.only(bottom: 6),
                      child: Row(
                        crossAxisAlignment: CrossAxisAlignment.start,
                        mainAxisAlignment: MainAxisAlignment.spaceBetween,
                        children: [
                          Expanded(
                            child: Column(
                              crossAxisAlignment: CrossAxisAlignment.start,
                              children: [
                                Text(
                                  item.label,
                                  maxLines: 1,
                                  overflow: TextOverflow.ellipsis,
                                  style: Theme.of(context)
                                      .textTheme
                                      .bodyMedium
                                      ?.copyWith(
                                        color: PosColors.textPrimary,
                                        fontWeight: FontWeight.w600,
                                      ),
                                ),
                                Text(
                                  '${formatQty(item.qty)} ${item.unit} x ${formatRupiah(item.unitPrice)}',
                                  style: PosTheme.tabularAmount.copyWith(
                                    fontSize: 12,
                                    fontWeight: FontWeight.w500,
                                    color: PosColors.textSecondary,
                                  ),
                                ),
                              ],
                            ),
                          ),
                          const SizedBox(width: 8),
                          Text(
                            formatRupiah(item.subtotal),
                            style: PosTheme.tabularAmount.copyWith(fontSize: 13),
                          ),
                        ],
                      ),
                    ),
                  ),
                  const Divider(height: 14, color: PosColors.border),
                  _summaryRow(
                    label: 'Subtotal (${widget.items.length} baris)',
                    value: formatRupiah(_subtotal),
                  ),
                  const SizedBox(height: 4),
                  _summaryRow(
                    label: 'Diskon',
                    value: _discountAmount > 0
                        ? '-${formatRupiah(_discountAmount)}'
                        : 'Rp0',
                    valueColor: _discountAmount > 0
                        ? PosColors.dangerText
                        : PosColors.textSecondary,
                  ),
                  const Divider(height: 14, color: PosColors.border),
                  Row(
                    mainAxisAlignment: MainAxisAlignment.spaceBetween,
                    children: [
                      Expanded(
                        child: Text(
                          'Total Bayar',
                          maxLines: 1,
                          overflow: TextOverflow.ellipsis,
                          style: Theme.of(context).textTheme.titleMedium,
                        ),
                      ),
                      const SizedBox(width: 8),
                      Text(
                        formatRupiah(_total),
                        key: const Key('checkout-final-total'),
                        style: PosTheme.totalAmount,
                      ),
                    ],
                  ),
                ],
              ),
            ),
            const SizedBox(height: 12),
            TextField(
              key: const Key('checkout-discount-input'),
              controller: _discountController,
              keyboardType: TextInputType.number,
              inputFormatters: [FilteringTextInputFormatter.digitsOnly],
              decoration: InputDecoration(
                labelText: 'Diskon Transaksi (Rp)',
                hintText: '0',
                prefixText: 'Rp ',
                errorText: _discountExceedsSubtotal
                    ? 'Maksimal diskon ${formatRupiah(_subtotal)}'
                    : null,
                suffixIcon: _discountAmount > 0
                    ? IconButton(
                        key: const Key('checkout-discount-clear'),
                        tooltip: 'Hapus diskon',
                        onPressed: () {
                          _discountController.clear();
                          _onDiscountChanged('');
                        },
                        icon: const Icon(Icons.close, size: 18),
                      )
                    : null,
              ),
              onChanged: _onDiscountChanged,
            ),
            const SizedBox(height: 12),
            Row(
              children: [
                _methodChip(
                  key: const Key('checkout-method-cash'),
                  label: 'Tunai',
                  method: PaymentMethod.cash,
                  selectedColor: PosColors.primary,
                ),
                const SizedBox(width: 6),
                _methodChip(
                  key: const Key('checkout-method-transfer'),
                  label: 'Transfer',
                  method: PaymentMethod.transfer,
                  selectedColor: PosColors.jasaSaldoText,
                ),
                const SizedBox(width: 6),
                _methodChip(
                  key: const Key('checkout-method-kasbon'),
                  label: 'Kasbon',
                  method: PaymentMethod.kasbon,
                  selectedColor: PosColors.kasbonText,
                ),
              ],
            ),
            const SizedBox(height: 14),
            if (_method == PaymentMethod.cash) ...[
              TextField(
                key: const Key('checkout-cash-input'),
                controller: _cashController,
                keyboardType: TextInputType.number,
                inputFormatters: [FilteringTextInputFormatter.digitsOnly],
                decoration: const InputDecoration(
                  labelText: 'Uang Tunai Diterima (Rp)',
                ),
                onChanged: (_) => setState(() {
                  _cashFollowsExact = false;
                  _errorText = null;
                }),
              ),
              const SizedBox(height: 10),
              Wrap(
                spacing: 8,
                runSpacing: 8,
                children: quickAmounts.map((amt) {
                  final isExact = amt == _total;
                  final label = isExact ? 'Uang Pas' : formatRupiah(amt);
                  final enabled = amt >= _total;
                  return OutlinedButton(
                    onPressed: enabled
                        ? () {
                            setState(() {
                              _cashController.text = '$amt';
                              _cashFollowsExact = isExact;
                              _errorText = null;
                            });
                          }
                        : null,
                    child: Text(label),
                  );
                }).toList(),
              ),
              const SizedBox(height: 12),
              Container(
                padding: const EdgeInsets.all(12),
                decoration: BoxDecoration(
                  color: _shortageAmount > 0
                      ? PosColors.dangerSoft
                      : PosColors.primarySoft,
                  borderRadius: BorderRadius.circular(PosRadii.control),
                ),
                child: Row(
                  mainAxisAlignment: MainAxisAlignment.spaceBetween,
                  children: [
                    Text(
                      _shortageAmount > 0 ? 'Kurang Bayar' : 'Kembalian',
                      style: TextStyle(
                        color: _shortageAmount > 0
                            ? PosColors.dangerText
                            : PosColors.primary,
                        fontWeight: FontWeight.w700,
                      ),
                    ),
                    Text(
                      formatRupiah(
                        _shortageAmount > 0 ? _shortageAmount : _changeAmount,
                      ),
                      style: PosTheme.tabularAmount.copyWith(
                        fontSize: 18,
                        color: _shortageAmount > 0
                            ? PosColors.dangerText
                            : PosColors.primary,
                      ),
                    ),
                  ],
                ),
              ),
            ] else if (_method == PaymentMethod.transfer) ...[
              Text('Pilih Sumber Saldo Tujuan',
                  style: Theme.of(context).textTheme.titleMedium),
              const SizedBox(height: 8),
              if (widget.balanceSources.isEmpty)
                const PosStateView(
                  state: PosViewState.empty,
                  emptyTitle: 'Belum ada Sumber Saldo',
                  emptySubtitle:
                      'Tambahkan Sumber Saldo (seperti DANA atau Bank) di menu Kelola.',
                  child: SizedBox.shrink(),
                )
              else
                ...widget.balanceSources.map(
                  (src) => Padding(
                    padding: const EdgeInsets.only(bottom: 8),
                    child: OutlinedButton(
                      style: OutlinedButton.styleFrom(
                        backgroundColor: _selectedSourceId == src.id
                            ? PosColors.jasaSaldoSoft
                            : PosColors.surface,
                        side: BorderSide(
                          color: _selectedSourceId == src.id
                              ? PosColors.jasaSaldoText
                              : PosColors.border,
                          width: _selectedSourceId == src.id ? 2 : 1,
                        ),
                      ),
                      onPressed: () => setState(() {
                        _selectedSourceId = src.id;
                        _errorText = null;
                      }),
                      child: Row(
                        mainAxisAlignment: MainAxisAlignment.spaceBetween,
                        children: [
                          Expanded(
                            child: Text(
                              src.name,
                              maxLines: 1,
                              overflow: TextOverflow.ellipsis,
                            ),
                          ),
                          const SizedBox(width: 8),
                          Text(formatRupiah(src.balance),
                              style: PosTheme.tabularAmount),
                        ],
                      ),
                    ),
                  ),
                ),
            ] else ...[
              Row(
                mainAxisAlignment: MainAxisAlignment.spaceBetween,
                children: [
                  Text('Pilih Pelanggan Kasbon',
                      style: Theme.of(context).textTheme.titleMedium),
                  TextButton.icon(
                    key: const Key('checkout-add-customer'),
                    onPressed: _createQuickCustomer,
                    icon: const Icon(Icons.person_add_alt_1, size: 18),
                    label: const Text('Pelanggan Baru'),
                  ),
                ],
              ),
              const SizedBox(height: 6),
              if (_customers.isEmpty)
                PosStateView(
                  state: PosViewState.empty,
                  emptyTitle: 'Belum ada Pelanggan',
                  emptySubtitle:
                      'Tambahkan pelanggan baru untuk mencatat Kasbon.',
                  emptyActionLabel: 'Tambah Pelanggan',
                  onEmptyAction: _createQuickCustomer,
                  child: const SizedBox.shrink(),
                )
              else
                ..._customers.map(
                  (c) => Padding(
                    padding: const EdgeInsets.only(bottom: 8),
                    child: OutlinedButton(
                      style: OutlinedButton.styleFrom(
                        backgroundColor: _selectedCustomerId == c.id
                            ? PosColors.kasbonSoft
                            : PosColors.surface,
                        side: BorderSide(
                          color: _selectedCustomerId == c.id
                              ? PosColors.kasbonText
                              : PosColors.border,
                          width: _selectedCustomerId == c.id ? 2 : 1,
                        ),
                      ),
                      onPressed: () => setState(() {
                        _selectedCustomerId = c.id;
                        _errorText = null;
                      }),
                      child: Row(
                        mainAxisAlignment: MainAxisAlignment.spaceBetween,
                        children: [
                          Expanded(
                            child: Text(
                              c.name,
                              maxLines: 1,
                              overflow: TextOverflow.ellipsis,
                            ),
                          ),
                          Text(
                            c.phone ?? 'Tanpa HP',
                            style: Theme.of(context).textTheme.bodyMedium,
                          ),
                        ],
                      ),
                    ),
                  ),
                ),
            ],
            if (_errorText != null) ...[
              const SizedBox(height: 10),
              Text(
                _errorText!,
                style: const TextStyle(
                  color: PosColors.dangerText,
                  fontWeight: FontWeight.w600,
                ),
              ),
            ],
            const SizedBox(height: 14),
            FilledButton(
              key: const Key('checkout-confirm-button'),
              style: FilledButton.styleFrom(
                backgroundColor: _method == PaymentMethod.kasbon
                    ? PosColors.kasbonText
                    : (_method == PaymentMethod.transfer
                        ? PosColors.jasaSaldoText
                        : PosColors.primary),
              ),
              onPressed: (_submitting ||
                      _discountExceedsSubtotal ||
                      kasbonMissingCustomer ||
                      transferMissingSource)
                  ? null
                  : _submitCheckout,
              child: Text(
                _submitting
                    ? 'Menyimpan...'
                    : (_method == PaymentMethod.kasbon
                        ? 'Catat sebagai Kasbon'
                        : 'Selesaikan Transaksi'),
              ),
            ),
          ],
        ),
      ),
    );
  }

  Widget _summaryRow({
    required String label,
    required String value,
    Color? valueColor,
  }) {
    return Row(
      mainAxisAlignment: MainAxisAlignment.spaceBetween,
      children: [
        Text(
          label,
          style: const TextStyle(
            fontSize: 13,
            color: PosColors.textSecondary,
            fontWeight: FontWeight.w500,
          ),
        ),
        Text(
          value,
          style: PosTheme.tabularAmount.copyWith(
            fontSize: 13,
            color: valueColor ?? PosColors.textPrimary,
          ),
        ),
      ],
    );
  }

  Widget _methodChip({
    required Key key,
    required String label,
    required PaymentMethod method,
    required Color selectedColor,
  }) {
    final active = _method == method;
    return Expanded(
      child: ConstrainedBox(
        constraints: const BoxConstraints(minHeight: 48),
        child: ChoiceChip(
          key: key,
          label: Center(child: Text(label)),
          selected: active,
          selectedColor: selectedColor,
          showCheckmark: false,
          labelStyle: TextStyle(
            color: active ? Colors.white : PosColors.textPrimary,
            fontWeight: FontWeight.w700,
          ),
          onSelected: (_) => setState(() {
            _method = method;
            _errorText = null;
          }),
        ),
      ),
    );
  }

  Widget _buildSuccessReceipt(BuildContext context, CheckoutResult result) {
    final methodLabel = result.paymentMethod == PaymentMethod.cash
        ? 'Tunai'
        : (result.paymentMethod == PaymentMethod.transfer
            ? 'Transfer / QRIS'
            : 'Kasbon (Belum Lunas)');
    return SafeArea(
      child: Padding(
        padding: const EdgeInsets.all(20),
        child: Column(
          mainAxisSize: MainAxisSize.min,
          crossAxisAlignment: CrossAxisAlignment.stretch,
          children: [
            Icon(
              Icons.check_circle,
              size: 48,
              color: result.paymentMethod == PaymentMethod.kasbon
                  ? PosColors.kasbon
                  : PosColors.success,
            ),
            const SizedBox(height: 10),
            Text(
              result.paymentMethod == PaymentMethod.kasbon
                  ? 'Kasbon Tercatat'
                  : 'Transaksi Tersimpan',
              textAlign: TextAlign.center,
              style: Theme.of(context).textTheme.titleLarge,
            ),
            const SizedBox(height: 12),
            Card(
              child: Padding(
                padding: const EdgeInsets.all(14),
                child: Column(
                  children: [
                    _receiptRow('Subtotal', formatRupiah(result.subtotalAmount)),
                    const SizedBox(height: 6),
                    _receiptRow(
                      'Diskon',
                      result.discountAmount > 0
                          ? '-${formatRupiah(result.discountAmount)}'
                          : 'Rp0',
                    ),
                    const SizedBox(height: 6),
                    _receiptRow('Total Bayar', formatRupiah(result.totalAmount)),
                    const SizedBox(height: 6),
                    _receiptRow('Metode', methodLabel),
                    if (result.paymentMethod == PaymentMethod.cash) ...[
                      const SizedBox(height: 6),
                      _receiptRow('Diterima', formatRupiah(result.paidAmount)),
                      const SizedBox(height: 6),
                      _receiptRow(
                        'Kembalian',
                        formatRupiah(result.changeAmount),
                        highlight: true,
                      ),
                    ],
                  ],
                ),
              ),
            ),
            const SizedBox(height: 12),
            OutlinedButton.icon(
              key: const Key('checkout-print-receipt'),
              onPressed: () {
                String? customerName;
                if (result.paymentMethod == PaymentMethod.kasbon &&
                    _selectedCustomerId != null) {
                  for (final c in _customers) {
                    if (c.id == _selectedCustomerId) {
                      customerName = c.name;
                      break;
                    }
                  }
                }
                ReceiptPreviewSheet.show(
                  context,
                  data: ThermalReceiptData.fromStoreCheckout(
                    result: result,
                    items: widget.items,
                    customerName: customerName,
                  ),
                );
              },
              icon: const Icon(Icons.print_outlined),
              label: const Text('Cetak Struk Bluetooth (58mm)'),
            ),
            const SizedBox(height: 10),
            FilledButton(
              key: const Key('checkout-done-button'),
              onPressed: () => Navigator.of(context).pop(result),
              child: const Text('Transaksi Baru'),
            ),
          ],
        ),
      ),
    );
  }

  Widget _receiptRow(String label, String value, {bool highlight = false}) {
    return Row(
      mainAxisAlignment: MainAxisAlignment.spaceBetween,
      children: [
        Text(label),
        Text(
          value,
          style: PosTheme.tabularAmount.copyWith(
            color: highlight ? PosColors.primary : PosColors.textPrimary,
          ),
        ),
      ],
    );
  }
}
