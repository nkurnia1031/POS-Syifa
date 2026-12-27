import 'package:flutter/material.dart';
import 'package:flutter/services.dart';
import '../data/app_database.dart';
import '../domain/jasa_saldo_service.dart';
import '../domain/kasbon_service.dart';
import '../domain/store_checkout_service.dart';
import '../theme/pos_theme.dart';
import 'pos_operational_widgets.dart';
import 'pos_state_view.dart';
import 'quick_customer_dialog.dart';

/// Layar Jasa Saldo Multi-Sumber (Dropdown Sumber Dana, Top-Up/Tarik Tunai, Tunai & Kasbon).
class JasaSaldoTab extends StatefulWidget {
  final List<BalanceSource> balanceSources;
  final List<Customer> customers;
  final int cashBalance;
  final JasaSaldoService jasaSaldoService;
  final KasbonService kasbonService;
  final Future<void> Function() onTransactionSaved;
  final List<BalanceServiceTransaction> todayTransactions;
  final VoidCallback? onOpenManageSources;
  final Future<void> Function(BalanceServiceTransaction tx, String reason)?
      onVoidTransaction;

  const JasaSaldoTab({
    super.key,
    required this.balanceSources,
    required this.customers,
    required this.cashBalance,
    required this.jasaSaldoService,
    required this.kasbonService,
    required this.onTransactionSaved,
    this.todayTransactions = const [],
    this.onOpenManageSources,
    this.onVoidTransaction,
  });

  @override
  State<JasaSaldoTab> createState() => _JasaSaldoTabState();
}

class _JasaSaldoTabState extends State<JasaSaldoTab> {
  JasaSaldoType _type = JasaSaldoType.topUpTransfer;
  PaymentMethod _paymentMethod = PaymentMethod.cash;
  String? _selectedSourceId;
  String? _selectedCustomerId;
  final _principalController = TextEditingController(text: '50000');
  final _adminController = TextEditingController(text: '2000');
  final _noteController = TextEditingController();
  bool _submitting = false;
  String? _errorText;

  static const _principalPresets = [20000, 50000, 100000, 200000];
  static const _adminPresets = [2000, 3000, 5000];

  int get _principalAmount => int.tryParse(_principalController.text) ?? 0;
  int get _adminFee => int.tryParse(_adminController.text) ?? 0;

  BalanceSource? get _selectedSource {
    if (widget.balanceSources.isEmpty) return null;
    for (final src in widget.balanceSources) {
      if (src.id == _selectedSourceId) return src;
    }
    return widget.balanceSources.first;
  }

  @override
  void initState() {
    super.initState();
    if (widget.balanceSources.isNotEmpty) {
      _selectedSourceId = widget.balanceSources.first.id;
    }
    if (widget.customers.isNotEmpty) {
      _selectedCustomerId = widget.customers.first.id;
    }
  }

  @override
  void didUpdateWidget(covariant JasaSaldoTab oldWidget) {
    super.didUpdateWidget(oldWidget);
    if (!widget.balanceSources.any((s) => s.id == _selectedSourceId)) {
      _selectedSourceId = widget.balanceSources.isNotEmpty
          ? widget.balanceSources.first.id
          : null;
    }
    if (!widget.customers.any((c) => c.id == _selectedCustomerId)) {
      _selectedCustomerId =
          widget.customers.isNotEmpty ? widget.customers.first.id : null;
    }
  }

  @override
  void dispose() {
    _principalController.dispose();
    _adminController.dispose();
    _noteController.dispose();
    super.dispose();
  }

  String _formatSigned(int delta) {
    if (delta > 0) return '+${formatRupiah(delta)}';
    return formatRupiah(delta);
  }

  Future<void> _createQuickCustomer() async {
    final created = await QuickCustomerDialog.show(
      context,
      kasbonService: widget.kasbonService,
    );
    if (created != null && mounted) {
      setState(() {
        _selectedCustomerId = created.id;
        _errorText = null;
      });
      await widget.onTransactionSaved();
    }
  }

  Future<void> _submit() async {
    final source = _selectedSource;
    if (source == null) return;

    setState(() {
      _submitting = true;
      _errorText = null;
    });

    try {
      final res = await widget.jasaSaldoService.recordTransaction(
        type: _type,
        balanceSourceId: source.id,
        principalAmount: _principalAmount,
        adminFee: _adminFee,
        paymentMethod: _paymentMethod,
        customerId:
            _paymentMethod == PaymentMethod.kasbon ? _selectedCustomerId : null,
        note: _noteController.text,
      );
      if (!mounted) return;
      _noteController.clear();
      await widget.onTransactionSaved();
      if (!mounted) return;
      final label = res.type == JasaSaldoType.topUpTransfer
          ? 'Top-Up/Transfer'
          : 'Tarik Tunai';
      final suffix = res.paymentMethod == PaymentMethod.kasbon
          ? ' (Kasbon)'
          : ' (Laba ${formatRupiah(res.adminFee)})';
      ScaffoldMessenger.of(context).showSnackBar(
        SnackBar(
          content: Text(
            '$label ${source.name} ${formatRupiah(res.principalAmount)} tersimpan$suffix.',
          ),
        ),
      );
    } on ArgumentError catch (e) {
      if (!mounted) return;
      setState(() {
        _errorText = e.message?.toString() ?? 'Input transaksi tidak valid.';
      });
    } catch (_) {
      if (!mounted) return;
      setState(() {
        _errorText = 'Gagal menyimpan transaksi Jasa Saldo.';
      });
    } finally {
      if (mounted) {
        setState(() => _submitting = false);
      }
    }
  }

  @override
  Widget build(BuildContext context) {
    final source = _selectedSource;
    if (source == null) {
      return PosStateView(
        state: PosViewState.empty,
        emptyTitle: 'Belum ada Sumber Saldo',
        emptySubtitle:
            'Tambahkan Sumber Saldo seperti DANA atau Bank di menu Kelola.',
        emptyActionLabel: 'Muat Ulang',
        onEmptyAction: widget.onTransactionSaved,
        child: const SizedBox.shrink(),
      );
    }

    final preview = widget.jasaSaldoService.previewImpact(
      type: _type,
      sourceName: source.name,
      currentDigitalBalance: source.balance,
      currentCashBalance: widget.cashBalance,
      principalAmount: _principalAmount,
      adminFee: _adminFee,
      paymentMethod: _paymentMethod,
    );

    final kasbonMissingCustomer = _paymentMethod == PaymentMethod.kasbon &&
        (_selectedCustomerId == null || _selectedCustomerId!.isEmpty);

    return ListView(
      padding: const EdgeInsets.fromLTRB(16, 14, 16, 24),
      children: [
        Container(
          padding: const EdgeInsets.all(4),
          decoration: BoxDecoration(
            color: PosColors.surface,
            borderRadius: BorderRadius.circular(PosRadii.pill),
            border: Border.all(color: PosColors.border),
            boxShadow: PosShadows.subtle,
          ),
          child: Row(
            children: [
              Expanded(
                child: ConstrainedBox(
                  constraints: const BoxConstraints(minHeight: 46),
                  child: ChoiceChip(
                    key: const Key('jasa-tab-topup'),
                    avatar: Icon(
                      Icons.north_east_rounded,
                      size: 16,
                      color: _type == JasaSaldoType.topUpTransfer
                          ? Colors.white
                          : PosColors.jasaSaldoText,
                    ),
                    label: const Text('Top-Up / Transfer'),
                    selected: _type == JasaSaldoType.topUpTransfer,
                    selectedColor: PosColors.jasaSaldoText,
                    backgroundColor: Colors.transparent,
                    side: BorderSide.none,
                    showCheckmark: false,
                    labelStyle: TextStyle(
                      color: _type == JasaSaldoType.topUpTransfer
                          ? Colors.white
                          : PosColors.textPrimary,
                      fontWeight: FontWeight.w700,
                    ),
                    onSelected: (_) => setState(() {
                      _type = JasaSaldoType.topUpTransfer;
                      _errorText = null;
                    }),
                  ),
                ),
              ),
              const SizedBox(width: 4),
              Expanded(
                child: ConstrainedBox(
                  constraints: const BoxConstraints(minHeight: 46),
                  child: ChoiceChip(
                    key: const Key('jasa-tab-tarik'),
                    avatar: Icon(
                      Icons.south_west_rounded,
                      size: 16,
                      color: _type == JasaSaldoType.tarikTunai
                          ? Colors.white
                          : PosColors.primary,
                    ),
                    label: const Text('Tarik Tunai'),
                    selected: _type == JasaSaldoType.tarikTunai,
                    selectedColor: PosColors.jasaSaldoText,
                    backgroundColor: Colors.transparent,
                    side: BorderSide.none,
                    showCheckmark: false,
                    labelStyle: TextStyle(
                      color: _type == JasaSaldoType.tarikTunai
                          ? Colors.white
                          : PosColors.textPrimary,
                      fontWeight: FontWeight.w700,
                    ),
                    onSelected: (_) => setState(() {
                      _type = JasaSaldoType.tarikTunai;
                      _paymentMethod = PaymentMethod.cash;
                      _errorText = null;
                    }),
                  ),
                ),
              ),
            ],
          ),
        ),
        const SizedBox(height: 14),
        Row(
          mainAxisAlignment: MainAxisAlignment.spaceBetween,
          children: [
            const Row(
              children: [
                Icon(
                  Icons.account_balance_wallet_outlined,
                  size: 18,
                  color: PosColors.jasaSaldoText,
                ),
                SizedBox(width: 6),
                Text('Pilih Sumber Saldo', style: PosTheme.sectionTitle),
              ],
            ),
            if (widget.onOpenManageSources != null)
              OutlinedButton.icon(
                key: const Key('jasa-manage-sources-button'),
                style: OutlinedButton.styleFrom(
                  minimumSize: const Size(44, 38),
                  padding: const EdgeInsets.symmetric(horizontal: 12),
                  foregroundColor: PosColors.jasaSaldoText,
                  side: const BorderSide(color: PosColors.jasaSaldo),
                  backgroundColor: PosColors.jasaSaldoSoft,
                ),
                onPressed: widget.onOpenManageSources,
                icon: const Icon(Icons.tune_rounded, size: 16),
                label: const Text('Kelola Sumber'),
              ),
          ],
        ),
        const SizedBox(height: 8),
        Container(
          decoration: BoxDecoration(
            color: PosColors.surface,
            borderRadius: BorderRadius.circular(PosRadii.card),
            boxShadow: PosShadows.card,
          ),
          child: DropdownButtonFormField<String>(
            key: const Key('jasa-source-dropdown'),
            value: source.id,
            isExpanded: true,
            icon: const Icon(
              Icons.keyboard_arrow_down_rounded,
              color: PosColors.jasaSaldoText,
            ),
            decoration: InputDecoration(
              prefixIcon: const Icon(
                Icons.account_balance_outlined,
                color: PosColors.jasaSaldoText,
              ),
              labelText: 'Sumber Dana Aktif',
              border: OutlineInputBorder(
                borderRadius: BorderRadius.circular(PosRadii.card),
                borderSide: const BorderSide(color: PosColors.border),
              ),
              enabledBorder: OutlineInputBorder(
                borderRadius: BorderRadius.circular(PosRadii.card),
                borderSide: const BorderSide(color: PosColors.border),
              ),
              focusedBorder: OutlineInputBorder(
                borderRadius: BorderRadius.circular(PosRadii.card),
                borderSide: const BorderSide(
                  color: PosColors.jasaSaldoText,
                  width: 1.8,
                ),
              ),
            ),
            items: widget.balanceSources
                .map(
                  (src) => DropdownMenuItem<String>(
                    value: src.id,
                    child: Row(
                      mainAxisAlignment: MainAxisAlignment.spaceBetween,
                      children: [
                        Expanded(
                          child: Text(
                            src.name,
                            maxLines: 1,
                            overflow: TextOverflow.ellipsis,
                            style: const TextStyle(fontWeight: FontWeight.w700),
                          ),
                        ),
                        const SizedBox(width: 8),
                        Text(
                          formatRupiah(src.balance),
                          style: PosTheme.tabularAmount.copyWith(
                            fontSize: 14,
                            color: PosColors.jasaSaldoText,
                          ),
                        ),
                      ],
                    ),
                  ),
                )
                .toList(),
            onChanged: (nextId) {
              if (nextId == null) return;
              setState(() {
                _selectedSourceId = nextId;
                _errorText = null;
              });
            },
          ),
        ),
        const SizedBox(height: 12),
        TextField(
          key: const Key('jasa-principal-input'),
          controller: _principalController,
          keyboardType: TextInputType.number,
          inputFormatters: [FilteringTextInputFormatter.digitsOnly],
          decoration: const InputDecoration(
            labelText: 'Nominal Pokok (Rp)',
            prefixIcon: Icon(Icons.payments_outlined, size: 19),
          ),
          onChanged: (_) => setState(() => _errorText = null),
        ),
        const SizedBox(height: 8),
        Wrap(
          spacing: 8,
          runSpacing: 8,
          children: _principalPresets.map((amt) {
            return OutlinedButton(
              onPressed: () => setState(() {
                _principalController.text = '$amt';
                _errorText = null;
              }),
              child: Text(formatRupiah(amt)),
            );
          }).toList(),
        ),
        const SizedBox(height: 12),
        TextField(
          key: const Key('jasa-admin-input'),
          controller: _adminController,
          keyboardType: TextInputType.number,
          inputFormatters: [FilteringTextInputFormatter.digitsOnly],
          decoration: const InputDecoration(
            labelText: 'Biaya Admin / Laba Jasa (Rp)',
            prefixIcon: Icon(Icons.trending_up_rounded, size: 19),
          ),
          onChanged: (_) => setState(() => _errorText = null),
        ),
        const SizedBox(height: 8),
        Wrap(
          spacing: 8,
          runSpacing: 8,
          children: _adminPresets.map((fee) {
            return OutlinedButton(
              onPressed: () => setState(() {
                _adminController.text = '$fee';
                _errorText = null;
              }),
              child: Text(formatRupiah(fee)),
            );
          }).toList(),
        ),
        if (_type == JasaSaldoType.topUpTransfer) ...[
          const SizedBox(height: 12),
          const Text('Metode Bayar Pelanggan', style: PosTheme.sectionTitle),
          const SizedBox(height: 8),
          Row(
            children: [
              Expanded(
                child: ConstrainedBox(
                  constraints: const BoxConstraints(minHeight: 48),
                  child: ChoiceChip(
                    key: const Key('jasa-pay-cash'),
                    avatar: Icon(
                      Icons.payments_outlined,
                      size: 16,
                      color: _paymentMethod == PaymentMethod.cash
                          ? Colors.white
                          : PosColors.primary,
                    ),
                    label: const Text('Tunai'),
                    selected: _paymentMethod == PaymentMethod.cash,
                    selectedColor: PosColors.primary,
                    showCheckmark: false,
                    labelStyle: TextStyle(
                      color: _paymentMethod == PaymentMethod.cash
                          ? Colors.white
                          : PosColors.textPrimary,
                      fontWeight: FontWeight.w700,
                    ),
                    onSelected: (_) => setState(() {
                      _paymentMethod = PaymentMethod.cash;
                      _errorText = null;
                    }),
                  ),
                ),
              ),
              const SizedBox(width: 8),
              Expanded(
                child: ConstrainedBox(
                  constraints: const BoxConstraints(minHeight: 48),
                  child: ChoiceChip(
                    key: const Key('jasa-pay-kasbon'),
                    avatar: Icon(
                      Icons.receipt_long_outlined,
                      size: 16,
                      color: _paymentMethod == PaymentMethod.kasbon
                          ? Colors.white
                          : PosColors.kasbonText,
                    ),
                    label: const Text('Kasbon'),
                    selected: _paymentMethod == PaymentMethod.kasbon,
                    selectedColor: PosColors.kasbonText,
                    showCheckmark: false,
                    labelStyle: TextStyle(
                      color: _paymentMethod == PaymentMethod.kasbon
                          ? Colors.white
                          : PosColors.textPrimary,
                      fontWeight: FontWeight.w700,
                    ),
                    onSelected: (_) => setState(() {
                      _paymentMethod = PaymentMethod.kasbon;
                      _errorText = null;
                    }),
                  ),
                ),
              ),
            ],
          ),
          if (_paymentMethod == PaymentMethod.kasbon) ...[
            const SizedBox(height: 10),
            Row(
              mainAxisAlignment: MainAxisAlignment.spaceBetween,
              children: [
                const Text('Pelanggan Kasbon', style: PosTheme.sectionTitle),
                TextButton.icon(
                  key: const Key('jasa-add-customer'),
                  onPressed: _createQuickCustomer,
                  icon: const Icon(Icons.person_add_alt_1_rounded, size: 18),
                  label: const Text('Pelanggan Baru'),
                ),
              ],
            ),
            if (widget.customers.isEmpty)
              PosStateView(
                state: PosViewState.empty,
                emptyTitle: 'Belum ada Pelanggan',
                emptySubtitle:
                    'Tambahkan pelanggan baru untuk mencatat Kasbon Jasa Saldo.',
                emptyActionLabel: 'Tambah Pelanggan',
                onEmptyAction: _createQuickCustomer,
                child: const SizedBox.shrink(),
              )
            else
              DropdownButtonFormField<String>(
                key: const Key('jasa-kasbon-customer'),
                value: _selectedCustomerId,
                decoration: const InputDecoration(
                  labelText: 'Pilih Pelanggan Kasbon',
                ),
                items: widget.customers
                    .map(
                      (c) => DropdownMenuItem(
                        value: c.id,
                        child: Text(c.name),
                      ),
                    )
                    .toList(),
                onChanged: (v) => setState(() => _selectedCustomerId = v),
              ),
          ],
        ],
        const SizedBox(height: 12),
        TextField(
          controller: _noteController,
          decoration: const InputDecoration(
            labelText: 'Catatan Singkat (Opsional)',
            prefixIcon: Icon(Icons.notes_rounded, size: 19),
          ),
        ),
        const SizedBox(height: 14),
        Container(
          key: const Key('jasa-preview-card'),
          padding: const EdgeInsets.all(14),
          decoration: BoxDecoration(
            color: PosColors.surface,
            borderRadius: BorderRadius.circular(PosRadii.card),
            border: Border.all(color: PosColors.border),
            boxShadow: PosShadows.card,
          ),
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.stretch,
            children: [
              const Row(
                children: [
                  Icon(
                    Icons.analytics_outlined,
                    size: 18,
                    color: PosColors.jasaSaldoText,
                  ),
                  SizedBox(width: 6),
                  Text(
                    'Preview Dampak Transaksi',
                    style: PosTheme.sectionTitle,
                  ),
                ],
              ),
              const SizedBox(height: 10),
              _previewRow(
                'Kas Tunai (akhir: ${formatRupiah(preview.projectedCashBalance)})',
                _formatSigned(preview.cashDelta),
                preview.cashDelta >= 0
                    ? PosColors.primary
                    : PosColors.dangerText,
              ),
              const Divider(height: 14, color: PosColors.border),
              _previewRow(
                'Saldo ${source.name} (akhir: ${formatRupiah(preview.projectedDigitalBalance)})',
                _formatSigned(preview.digitalDelta),
                preview.digitalDelta >= 0
                    ? PosColors.jasaSaldoText
                    : PosColors.dangerText,
              ),
              if (preview.kasbonDelta > 0) ...[
                const Divider(height: 14, color: PosColors.border),
                _previewRow(
                  'Tagihan Kasbon Baru',
                  _formatSigned(preview.kasbonDelta),
                  PosColors.kasbonText,
                ),
              ],
              const Divider(height: 14, color: PosColors.border),
              _previewRow(
                'Laba Jasa Saldo',
                _formatSigned(preview.profitDelta),
                PosColors.primary,
              ),
              if (preview.validationError != null) ...[
                const SizedBox(height: 10),
                Text(
                  preview.validationError!,
                  style: const TextStyle(
                    color: PosColors.dangerText,
                    fontWeight: FontWeight.w600,
                  ),
                ),
              ],
            ],
          ),
        ),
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
        FilledButton.icon(
          key: const Key('jasa-submit-button'),
          style: FilledButton.styleFrom(
            backgroundColor: _paymentMethod == PaymentMethod.kasbon
                ? PosColors.kasbonText
                : PosColors.jasaSaldoText,
          ),
          onPressed: (!_submitting && preview.canSubmit && !kasbonMissingCustomer)
              ? _submit
              : null,
          icon: const Icon(Icons.check_circle_outline_rounded, size: 19),
          label: Text(
            _submitting
                ? 'Menyimpan...'
                : (_paymentMethod == PaymentMethod.kasbon
                    ? 'Catat Jasa Saldo sebagai Kasbon'
                    : 'Simpan Transaksi Jasa Saldo'),
          ),
        ),
        JasaSaldoTodayHistorySection(
          transactions: widget.todayTransactions,
          sourceNames: {for (final s in widget.balanceSources) s.id: s.name},
          onVoid: widget.onVoidTransaction,
        ),
      ],
    );
  }

  Widget _previewRow(String label, String value, Color valueColor) {
    return Row(
      mainAxisAlignment: MainAxisAlignment.spaceBetween,
      children: [
        Expanded(
          child: Text(
            label,
            maxLines: 1,
            overflow: TextOverflow.ellipsis,
            style: Theme.of(context).textTheme.bodyMedium,
          ),
        ),
        const SizedBox(width: 8),
        Text(
          value,
          style: PosTheme.tabularAmount.copyWith(
            fontSize: 15,
            color: valueColor,
          ),
        ),
      ],
    );
  }
}
