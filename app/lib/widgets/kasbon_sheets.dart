part of 'kasbon_tab.dart';

class _CustomerDetailSheet extends StatefulWidget {
  final CustomerKasbonSummary summary;
  final KasbonService kasbonService;
  final Future<void> Function(KasbonEntry entry) onPayEntry;

  const _CustomerDetailSheet({
    required this.summary,
    required this.kasbonService,
    required this.onPayEntry,
  });

  @override
  State<_CustomerDetailSheet> createState() => _CustomerDetailSheetState();
}

class _CustomerDetailSheetState extends State<_CustomerDetailSheet> {
  late final Future<CustomerKasbonHistory> _historyFuture;

  @override
  void initState() {
    super.initState();
    _historyFuture =
        widget.kasbonService.getCustomerHistory(widget.summary.customer.id);
  }

  Future<void> _openOriginDetail(KasbonEntry entry) async {
    await showPosModalSheet<void>(
      context: context,
      maxHeightFactor: PosModalHeights.compact,
      builder: (_) => _KasbonOriginDetailSheet(
        entry: entry,
        kasbonService: widget.kasbonService,
      ),
    );
  }

  @override
  Widget build(BuildContext context) {
    final summary = widget.summary;
    return SafeArea(
      child: ConstrainedBox(
        constraints: BoxConstraints(
          maxHeight: MediaQuery.of(context).size.height * 0.88,
        ),
        child: SingleChildScrollView(
          padding: const EdgeInsets.fromLTRB(16, 16, 16, 20),
          child: Column(
            mainAxisSize: MainAxisSize.min,
            crossAxisAlignment: CrossAxisAlignment.stretch,
            children: [
              Row(
                mainAxisAlignment: MainAxisAlignment.spaceBetween,
                children: [
                  Expanded(
                    child: Text(
                      summary.customer.name,
                      maxLines: 1,
                      overflow: TextOverflow.ellipsis,
                      style: Theme.of(context).textTheme.titleLarge,
                    ),
                  ),
                  IconButton(
                    tooltip: 'Tutup',
                    onPressed: () => Navigator.of(context).pop(),
                    icon: const Icon(Icons.close),
                  ),
                ],
              ),
              const SizedBox(height: 4),
              Text(
                'Total Sisa Tagihan: ${formatRupiah(summary.totalRemaining)}',
                style: PosTheme.tabularAmount.copyWith(
                  fontSize: 16,
                  color: summary.totalRemaining > 0
                      ? PosColors.kasbonText
                      : PosColors.primary,
                ),
              ),
              const SizedBox(height: 12),
              FutureBuilder<CustomerKasbonHistory>(
                future: _historyFuture,
                builder: (context, snapshot) {
                  if (snapshot.connectionState == ConnectionState.waiting) {
                    return const Padding(
                      padding: EdgeInsets.symmetric(vertical: 20),
                      child: Center(child: CircularProgressIndicator()),
                    );
                  }
                  if (snapshot.hasError) {
                    return const Text(
                      'Gagal memuat catatan Kasbon pelanggan.',
                      style: TextStyle(color: PosColors.dangerText),
                    );
                  }
                  final entries = snapshot.data?.entries ?? summary.activeEntries;
                  final payments = snapshot.data?.payments ?? const [];
                  final activeEntries =
                      entries.where((e) => e.status == 'active').toList();
                  final paidEntries =
                      entries.where((e) => e.status != 'active').toList();

                  return Column(
                    crossAxisAlignment: CrossAxisAlignment.stretch,
                    children: [
                      Text(
                        'Catatan Kasbon Aktif (${activeEntries.length})',
                        style: Theme.of(context).textTheme.titleMedium,
                      ),
                      const SizedBox(height: 8),
                      if (activeEntries.isEmpty)
                        const Padding(
                          padding: EdgeInsets.symmetric(vertical: 10),
                          child: Text(
                            'Tidak ada tagihan Kasbon aktif.',
                            textAlign: TextAlign.center,
                          ),
                        )
                      else
                        ...activeEntries.map(
                          (entry) => _buildEntryCard(
                            context,
                            entry,
                            showPayButton: true,
                          ),
                        ),
                      if (paidEntries.isNotEmpty) ...[
                        const SizedBox(height: 10),
                        Text(
                          'Catatan Kasbon Lunas (${paidEntries.length})',
                          style: Theme.of(context).textTheme.titleMedium,
                        ),
                        const SizedBox(height: 8),
                        ...paidEntries.map(
                          (entry) => _buildEntryCard(
                            context,
                            entry,
                            showPayButton: false,
                          ),
                        ),
                      ],
                      const SizedBox(height: 10),
                      OutlinedButton.icon(
                      key: const Key('kasbon-wa-reminder-button'),
                      onPressed: () async {
                        final msg = widget.kasbonService
                            .buildWhatsAppReminderText(history);
                        await Clipboard.setData(ClipboardData(text: msg));
                        if (!context.mounted) return;
                        ScaffoldMessenger.of(context).showSnackBar(
                          const SnackBar(
                            content: Text(
                              'Pesan pengingat tagihan WhatsApp disalin ke clipboard.',
                            ),
                          ),
                        );
                      },
                      icon: const Icon(Icons.chat_outlined, size: 18),
                      label: const Text('Kirim Pengingat WA'),
                    ),
                    const SizedBox(height: 12),
                    Text(
                        'Riwayat Pembayaran Cicilan (${payments.length})',
                        style: Theme.of(context).textTheme.titleMedium,
                      ),
                      const SizedBox(height: 8),
                      if (payments.isEmpty)
                        Text(
                          'Belum ada riwayat cicilan atau pelunasan.',
                          style: Theme.of(context).textTheme.bodyMedium,
                        )
                      else
                        ...payments.map(
                          (pay) => Padding(
                            padding: const EdgeInsets.only(bottom: 6),
                            child: Row(
                              mainAxisAlignment: MainAxisAlignment.spaceBetween,
                              children: [
                                Expanded(
                                  child: Text(
                                    '${pay.targetType == CashTargetType.cashDrawer.value ? 'Masuk Kas Tunai' : 'Masuk Sumber Saldo'} (${formatShortDate(pay.createdAt)})',
                                    style:
                                        Theme.of(context).textTheme.bodyMedium,
                                  ),
                                ),
                                Text(
                                  formatRupiah(pay.amount),
                                  style: PosTheme.tabularAmount.copyWith(
                                    fontSize: 13,
                                    color: PosColors.primary,
                                  ),
                                ),
                              ],
                            ),
                          ),
                        ),
                    ],
                  );
                },
              ),
            ],
          ),
        ),
      ),
    );
  }

  Widget _buildEntryCard(
    BuildContext context,
    KasbonEntry entry, {
    required bool showPayButton,
  }) {
    final isJasa = entry.originType == 'jasa_saldo';
    final isPaid = entry.status == 'paid' || entry.remainingAmount <= 0;
    final originLabel = isJasa ? 'Jasa Saldo' : 'Kasir Toko';
    final originBg = isJasa ? PosColors.jasaSaldoSoft : PosColors.primarySoft;
    final originFg = isJasa ? PosColors.jasaSaldoText : PosColors.primary;

    return Padding(
      padding: const EdgeInsets.only(bottom: 10),
      child: Container(
        padding: const EdgeInsets.all(12),
        decoration: BoxDecoration(
          color: PosColors.canvas,
          borderRadius: BorderRadius.circular(PosRadii.card),
          border: Border.all(color: PosColors.border),
        ),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.stretch,
          children: [
            Row(
              children: [
                Container(
                  padding: const EdgeInsets.symmetric(
                    horizontal: 8,
                    vertical: 3,
                  ),
                  decoration: BoxDecoration(
                    color: originBg,
                    borderRadius: BorderRadius.circular(PosRadii.badge),
                  ),
                  child: Text(
                    originLabel,
                    style: TextStyle(
                      fontSize: 11.5,
                      fontWeight: FontWeight.w700,
                      color: originFg,
                    ),
                  ),
                ),
                const SizedBox(width: 6),
                Container(
                  padding: const EdgeInsets.symmetric(
                    horizontal: 8,
                    vertical: 3,
                  ),
                  decoration: BoxDecoration(
                    color: isPaid ? PosColors.primarySoft : PosColors.kasbonSoft,
                    borderRadius: BorderRadius.circular(PosRadii.badge),
                  ),
                  child: Text(
                    isPaid ? 'Lunas' : 'Aktif',
                    style: TextStyle(
                      fontSize: 11.5,
                      fontWeight: FontWeight.w700,
                      color: isPaid ? PosColors.primary : PosColors.kasbonText,
                    ),
                  ),
                ),
                const Spacer(),
                Text(
                  formatShortDate(entry.createdAt),
                  style: Theme.of(context).textTheme.bodyMedium?.copyWith(
                        fontSize: 12,
                      ),
                ),
              ],
            ),
            const SizedBox(height: 8),
            Row(
              mainAxisAlignment: MainAxisAlignment.spaceBetween,
              children: [
                Expanded(
                  child: Text(
                    entry.note ??
                        (isJasa ? 'Kasbon Jasa Saldo' : 'Kasbon Kasir Toko'),
                    maxLines: 2,
                    overflow: TextOverflow.ellipsis,
                    style: Theme.of(context).textTheme.titleMedium,
                  ),
                ),
                const SizedBox(width: 8),
                Column(
                  crossAxisAlignment: CrossAxisAlignment.end,
                  children: [
                    Text(
                      formatRupiah(
                        isPaid ? entry.originalAmount : entry.remainingAmount,
                      ),
                      style: PosTheme.tabularAmount.copyWith(
                        fontSize: 15,
                        color: isPaid ? PosColors.primary : PosColors.kasbonText,
                      ),
                    ),
                    if (!isPaid && entry.remainingAmount < entry.originalAmount)
                      Text(
                        'Awal ${formatRupiah(entry.originalAmount)}',
                        style: Theme.of(context).textTheme.bodyMedium?.copyWith(
                              fontSize: 11.5,
                            ),
                      ),
                  ],
                ),
              ],
            ),
            const SizedBox(height: 10),
            OutlinedButton.icon(
              key: Key('kasbon-detail-${entry.id}'),
              onPressed: () => _openOriginDetail(entry),
              icon: const Icon(Icons.receipt_long_outlined, size: 18),
              label: const Text('Lihat Detail Transaksi'),
            ),
            if (showPayButton) ...[
              const SizedBox(height: 8),
              FilledButton(
                key: Key('pay-kasbon-${entry.id}'),
                style: FilledButton.styleFrom(
                  backgroundColor: PosColors.kasbonText,
                ),
                onPressed: () async {
                  Navigator.of(context).pop();
                  await widget.onPayEntry(entry);
                },
                child: const Text('Bayar Cicil / Lunasi'),
              ),
            ],
          ],
        ),
      ),
    );
  }
}

class _KasbonOriginDetailSheet extends StatefulWidget {
  final KasbonEntry entry;
  final KasbonService kasbonService;

  const _KasbonOriginDetailSheet({
    required this.entry,
    required this.kasbonService,
  });

  @override
  State<_KasbonOriginDetailSheet> createState() =>
      _KasbonOriginDetailSheetState();
}

class _KasbonOriginDetailSheetState extends State<_KasbonOriginDetailSheet> {
  late final Future<KasbonOriginTransactionDetail> _detailFuture;

  @override
  void initState() {
    super.initState();
    _detailFuture =
        widget.kasbonService.getOriginTransactionDetail(widget.entry);
  }

  @override
  Widget build(BuildContext context) {
    return SafeArea(
      child: ConstrainedBox(
        constraints: BoxConstraints(
          maxHeight: MediaQuery.of(context).size.height * 0.85,
        ),
        child: SingleChildScrollView(
          padding: const EdgeInsets.fromLTRB(16, 16, 16, 20),
          child: FutureBuilder<KasbonOriginTransactionDetail>(
            future: _detailFuture,
            builder: (context, snapshot) {
              if (snapshot.connectionState == ConnectionState.waiting) {
                return const Padding(
                  padding: EdgeInsets.symmetric(vertical: 28),
                  child: Center(child: CircularProgressIndicator()),
                );
              }
              if (snapshot.hasError || !snapshot.hasData) {
                return Column(
                  mainAxisSize: MainAxisSize.min,
                  crossAxisAlignment: CrossAxisAlignment.stretch,
                  children: [
                    Text(
                      'Detail Transaksi Kasbon',
                      style: Theme.of(context).textTheme.titleLarge,
                    ),
                    const SizedBox(height: 12),
                    const Text(
                      'Gagal memuat rincian transaksi asal.',
                      style: TextStyle(color: PosColors.dangerText),
                    ),
                  ],
                );
              }

              final detail = snapshot.data!;
              return Column(
                mainAxisSize: MainAxisSize.min,
                crossAxisAlignment: CrossAxisAlignment.stretch,
                children: [
                  Row(
                    mainAxisAlignment: MainAxisAlignment.spaceBetween,
                    children: [
                      Expanded(
                        child: Text(
                          detail.isJasaSaldo
                              ? 'Detail Kasbon Jasa Saldo'
                              : 'Detail Kasbon Kasir Toko',
                          style: Theme.of(context).textTheme.titleLarge,
                        ),
                      ),
                      IconButton(
                        tooltip: 'Tutup',
                        onPressed: () => Navigator.of(context).pop(),
                        icon: const Icon(Icons.close),
                      ),
                    ],
                  ),
                  const SizedBox(height: 6),
                  Text(
                    'Pelanggan: ${detail.customer?.name ?? '-'} | ${formatShortDate(detail.entry.createdAt)}',
                    style: Theme.of(context).textTheme.bodyMedium,
                  ),
                  const SizedBox(height: 12),
                  if (detail.isJasaSaldo)
                    _buildJasaSaldoDetail(context, detail)
                  else
                    _buildStoreDetail(context, detail),
                  const SizedBox(height: 12),
                  OutlinedButton.icon(
                    key: const Key('kasbon-origin-print-receipt'),
                    onPressed: () => ReceiptPreviewSheet.show(
                      context,
                      data: ThermalReceiptData.fromKasbonDetail(detail),
                    ),
                    icon: const Icon(Icons.print_outlined, size: 18),
                    label: const Text('Cetak Struk Bluetooth (58mm)'),
                  ),
                  const SizedBox(height: 8),
                  FilledButton(
                    onPressed: () => Navigator.of(context).pop(),
                    child: const Text('Kembali ke Kasbon'),
                  ),
                ],
              );
            },
          ),
        ),
      ),
    );
  }

  Widget _buildStoreDetail(
    BuildContext context,
    KasbonOriginTransactionDetail detail,
  ) {
    final tx = detail.storeTransaction;
    final subtotal = tx != null && tx.subtotalAmount > 0
        ? tx.subtotalAmount
        : detail.entry.originalAmount;
    final discount = tx?.discountAmount ?? 0;
    final total = tx?.totalAmount ?? detail.entry.originalAmount;

    return Container(
      padding: const EdgeInsets.all(14),
      decoration: BoxDecoration(
        color: PosColors.canvas,
        borderRadius: BorderRadius.circular(PosRadii.card),
        border: Border.all(color: PosColors.border),
      ),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.stretch,
        children: [
          Text(
            'Rincian Item Belanja (${detail.storeItems.length} baris)',
            style: Theme.of(context).textTheme.titleMedium,
          ),
          const SizedBox(height: 8),
          if (detail.storeItems.isEmpty)
            const Text('Rincian item tidak ditemukan.')
          else
            ...detail.storeItems.map(
              (item) => Padding(
                padding: const EdgeInsets.only(bottom: 8),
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
                            style: const TextStyle(
                              fontWeight: FontWeight.w600,
                              color: PosColors.textPrimary,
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
          const Divider(height: 16, color: PosColors.border),
          _detailRow('Subtotal', formatRupiah(subtotal)),
          const SizedBox(height: 4),
          _detailRow(
            'Diskon',
            discount > 0 ? '-${formatRupiah(discount)}' : 'Rp0',
            valueColor:
                discount > 0 ? PosColors.dangerText : PosColors.textSecondary,
          ),
          const SizedBox(height: 4),
          _detailRow(
            'Total Transaksi',
            formatRupiah(total),
            bold: true,
          ),
          const Divider(height: 16, color: PosColors.border),
          _detailRow(
            'Sisa Tagihan Kasbon',
            formatRupiah(detail.entry.remainingAmount),
            bold: true,
            valueColor: detail.entry.remainingAmount > 0
                ? PosColors.kasbonText
                : PosColors.primary,
          ),
        ],
      ),
    );
  }

  Widget _buildJasaSaldoDetail(
    BuildContext context,
    KasbonOriginTransactionDetail detail,
  ) {
    final tx = detail.jasaSaldoTransaction;
    final srcName = detail.balanceSource?.name ?? tx?.balanceSourceId ?? '-';
    final serviceLabel = tx?.serviceType == 'tarik_tunai'
        ? 'Tarik Tunai'
        : 'Top-Up / Transfer';
    final principal = tx?.principalAmount ?? detail.entry.originalAmount;
    final adminFee = tx?.adminFee ?? 0;

    return Container(
      padding: const EdgeInsets.all(14),
      decoration: BoxDecoration(
        color: PosColors.canvas,
        borderRadius: BorderRadius.circular(PosRadii.card),
        border: Border.all(color: PosColors.border),
      ),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.stretch,
        children: [
          Text(
            'Rincian Layanan Jasa Saldo',
            style: Theme.of(context).textTheme.titleMedium,
          ),
          const SizedBox(height: 8),
          _detailRow('Jenis Layanan', serviceLabel),
          const SizedBox(height: 6),
          _detailRow('Sumber Saldo', srcName, valueColor: PosColors.jasaSaldoText),
          const SizedBox(height: 6),
          _detailRow('Nominal Pokok', formatRupiah(principal)),
          const SizedBox(height: 6),
          _detailRow('Biaya Admin', formatRupiah(adminFee)),
          if (tx?.note != null && tx!.note!.trim().isNotEmpty) ...[
            const SizedBox(height: 6),
            _detailRow('Catatan', tx.note!),
          ],
          const Divider(height: 16, color: PosColors.border),
          _detailRow(
            'Total Tagihan Awal',
            formatRupiah(detail.entry.originalAmount),
            bold: true,
          ),
          const SizedBox(height: 4),
          _detailRow(
            'Sisa Tagihan Kasbon',
            formatRupiah(detail.entry.remainingAmount),
            bold: true,
            valueColor: detail.entry.remainingAmount > 0
                ? PosColors.kasbonText
                : PosColors.primary,
          ),
        ],
      ),
    );
  }

  Widget _detailRow(
    String label,
    String value, {
    bool bold = false,
    Color? valueColor,
  }) {
    return Row(
      mainAxisAlignment: MainAxisAlignment.spaceBetween,
      children: [
        Text(
          label,
          style: TextStyle(
            fontSize: 13,
            fontWeight: bold ? FontWeight.w700 : FontWeight.w500,
            color: bold ? PosColors.textPrimary : PosColors.textSecondary,
          ),
        ),
        const SizedBox(width: 8),
        Flexible(
          child: Text(
            value,
            textAlign: TextAlign.right,
            style: PosTheme.tabularAmount.copyWith(
              fontSize: bold ? 15 : 13,
              fontWeight: bold ? FontWeight.w700 : FontWeight.w600,
              color: valueColor ?? PosColors.textPrimary,
            ),
          ),
        ),
      ],
    );
  }
}

class _KasbonPaymentSheet extends StatefulWidget {
  final KasbonEntry entry;
  final List<BalanceSource> balanceSources;
  final KasbonService kasbonService;

  const _KasbonPaymentSheet({
    required this.entry,
    required this.balanceSources,
    required this.kasbonService,
  });

  @override
  State<_KasbonPaymentSheet> createState() => _KasbonPaymentSheetState();
}

class _KasbonPaymentSheetState extends State<_KasbonPaymentSheet> {
  late final TextEditingController _amountCtrl;
  CashTargetType _targetType = CashTargetType.cashDrawer;
  String? _selectedSourceId;
  String? _errorText;
  bool _submitting = false;

  @override
  void initState() {
    super.initState();
    _amountCtrl = TextEditingController(text: '${widget.entry.remainingAmount}');
    if (widget.balanceSources.isNotEmpty) {
      _selectedSourceId = widget.balanceSources.first.id;
    }
  }

  @override
  void dispose() {
    _amountCtrl.dispose();
    super.dispose();
  }

  Future<void> _submit() async {
    final amt = int.tryParse(_amountCtrl.text) ?? 0;
    setState(() {
      _submitting = true;
      _errorText = null;
    });
    try {
      final res = await widget.kasbonService.payKasbon(
        kasbonId: widget.entry.id,
        amount: amt,
        targetType: _targetType,
        balanceSourceId: _selectedSourceId,
      );
      if (!mounted) return;
      Navigator.of(context).pop(res);
    } on ArgumentError catch (e) {
      if (!mounted) return;
      setState(() {
        _errorText = e.message?.toString() ?? 'Nominal tidak valid.';
        _submitting = false;
      });
    } catch (_) {
      if (!mounted) return;
      setState(() {
        _errorText = 'Gagal menyimpan pembayaran. Silakan coba lagi.';
        _submitting = false;
      });
    }
  }

  @override
  Widget build(BuildContext context) {
    final entry = widget.entry;
    final missingSource = _targetType == CashTargetType.balanceSource &&
        (widget.balanceSources.isEmpty || _selectedSourceId == null);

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
            Text('Bayar Kasbon', style: Theme.of(context).textTheme.titleLarge),
            const SizedBox(height: 4),
            Text(
              'Sisa tagihan: ${formatRupiah(entry.remainingAmount)}',
              style: Theme.of(context).textTheme.bodyMedium,
            ),
            const SizedBox(height: 12),
            TextField(
              key: const Key('kasbon-pay-amount'),
              controller: _amountCtrl,
              keyboardType: TextInputType.number,
              inputFormatters: [FilteringTextInputFormatter.digitsOnly],
              decoration: const InputDecoration(
                labelText: 'Nominal Bayar (Rp)',
              ),
              onChanged: (_) => setState(() => _errorText = null),
            ),
            const SizedBox(height: 8),
            Wrap(
              spacing: 8,
              runSpacing: 8,
              children: [
                OutlinedButton(
                  onPressed: () => setState(() {
                    _amountCtrl.text = '${entry.remainingAmount}';
                    _errorText = null;
                  }),
                  child: const Text('Bayar Lunas'),
                ),
                if (entry.remainingAmount >= 20000)
                  OutlinedButton(
                    onPressed: () => setState(() {
                      _amountCtrl.text = '${entry.remainingAmount ~/ 2}';
                      _errorText = null;
                    }),
                    child: const Text('Cicil 50%'),
                  ),
              ],
            ),
            const SizedBox(height: 12),
            Text('Uang Masuk ke:',
                style: Theme.of(context).textTheme.titleMedium),
            const SizedBox(height: 8),
            Row(
              children: [
                Expanded(
                  child: ConstrainedBox(
                    constraints: const BoxConstraints(minHeight: 48),
                    child: ChoiceChip(
                      label: const Center(child: Text('Kas Tunai')),
                      selected: _targetType == CashTargetType.cashDrawer,
                      selectedColor: PosColors.primary,
                      showCheckmark: false,
                      labelStyle: TextStyle(
                        color: _targetType == CashTargetType.cashDrawer
                            ? Colors.white
                            : PosColors.textPrimary,
                        fontWeight: FontWeight.w700,
                      ),
                      onSelected: (_) => setState(() {
                        _targetType = CashTargetType.cashDrawer;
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
                      label: const Center(child: Text('Sumber Saldo')),
                      selected: _targetType == CashTargetType.balanceSource,
                      selectedColor: PosColors.jasaSaldoText,
                      showCheckmark: false,
                      labelStyle: TextStyle(
                        color: _targetType == CashTargetType.balanceSource
                            ? Colors.white
                            : PosColors.textPrimary,
                        fontWeight: FontWeight.w700,
                      ),
                      onSelected: (_) => setState(() {
                        _targetType = CashTargetType.balanceSource;
                        _errorText = null;
                      }),
                    ),
                  ),
                ),
              ],
            ),
            if (_targetType == CashTargetType.balanceSource) ...[
              const SizedBox(height: 10),
              if (widget.balanceSources.isEmpty)
                const Text(
                  'Belum ada Sumber Saldo terdaftar. Tambahkan di menu Laporan/Kelola.',
                  style: TextStyle(
                    color: PosColors.dangerText,
                    fontWeight: FontWeight.w600,
                  ),
                )
              else
                DropdownButtonFormField<String>(
                  value: _selectedSourceId,
                  decoration: const InputDecoration(
                    labelText: 'Pilih Sumber Saldo',
                  ),
                  items: widget.balanceSources
                      .map(
                        (s) => DropdownMenuItem(
                          value: s.id,
                          child: Text(s.name),
                        ),
                      )
                      .toList(),
                  onChanged: (v) => setState(() => _selectedSourceId = v),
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
              key: const Key('kasbon-pay-submit'),
              onPressed: (_submitting || missingSource) ? null : _submit,
              child: Text(_submitting ? 'Menyimpan...' : 'Simpan Pembayaran'),
            ),
          ],
        ),
      ),
    );
  }
}
