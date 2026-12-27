import 'package:flutter/material.dart';
import 'package:flutter/services.dart';
import '../data/app_database.dart';
import '../domain/cash_operations_service.dart';
import '../domain/master_data_service.dart';
import '../theme/pos_theme.dart';
import 'receipt_preview_sheet.dart';

/// Dialog alasan pembatalan transaksi (Void) - Tiket 18 & 19.
Future<String?> showVoidReasonDialog(
  BuildContext context, {
  required String title,
}) async {
  final ctrl = TextEditingController();
  final result = await showDialog<String>(
    context: context,
    builder: (ctx) => AlertDialog(
      title: Text(title),
      content: TextField(
        key: const Key('void-reason-input'),
        controller: ctrl,
        autofocus: true,
        decoration: const InputDecoration(
          labelText: 'Alasan Pembatalan',
          hintText: 'Contoh: Salah scan barang / salah nominal',
        ),
      ),
      actions: [
        TextButton(
          onPressed: () => Navigator.of(ctx).pop(),
          child: const Text('Batal'),
        ),
        FilledButton(
          key: const Key('void-confirm-button'),
          style: FilledButton.styleFrom(backgroundColor: PosColors.danger),
          onPressed: () {
            final text = ctrl.text.trim();
            if (text.isNotEmpty) Navigator.of(ctx).pop(text);
          },
          child: const Text('Batalkan Transaksi'),
        ),
      ],
    ),
  );
  ctrl.dispose();
  return result;
}

bool _isSameDay(DateTime a, DateTime b) =>
    a.year == b.year && a.month == b.month && a.day == b.day;

/// Sub-tab Riwayat Transaksi Kasir Toko dengan filter 6 atribut (Tiket 18 & 23).
class StoreTodayHistoryView extends StatefulWidget {
  final List<StoreTransaction> transactions;
  final Map<String, String> txItemSummary;
  final Map<String, Set<String>> txCategories;
  final Map<String, String> txCustomerNames;
  final Future<void> Function(StoreTransaction tx) onOpenReceipt;
  final Future<void> Function(StoreTransaction tx, String reason) onVoid;

  const StoreTodayHistoryView({
    super.key,
    required this.transactions,
    this.txItemSummary = const {},
    this.txCategories = const {},
    this.txCustomerNames = const {},
    required this.onOpenReceipt,
    required this.onVoid,
  });

  @override
  State<StoreTodayHistoryView> createState() => _StoreTodayHistoryViewState();
}

class _StoreTodayHistoryViewState extends State<StoreTodayHistoryView> {
  final _searchCtrl = TextEditingController();
  String _query = '';
  String _datePreset = 'hari_ini'; // hari_ini, 7_hari, custom
  DateTime? _customDate;
  String _selectedCategory = PosCategories.all;
  String _selectedStatus = 'semua'; // semua, cash, transfer, kasbon, voided

  @override
  void dispose() {
    _searchCtrl.dispose();
    super.dispose();
  }

  Future<void> _pickCustomDate() async {
    final now = DateTime.now();
    final picked = await showDatePicker(
      context: context,
      initialDate: _customDate ?? now,
      firstDate: now.subtract(const Duration(days: 365)),
      lastDate: now.add(const Duration(days: 1)),
    );
    if (picked != null && mounted) {
      setState(() {
        _customDate = picked;
        _datePreset = 'custom';
      });
    }
  }

  List<StoreTransaction> get _filteredTransactions {
    final q = _query.trim().toLowerCase();
    final now = DateTime.now();
    final weekAgo = now.subtract(const Duration(days: 7));

    return widget.transactions.where((tx) {
      // Filter tanggal
      if (_datePreset == 'hari_ini' && !_isSameDay(tx.createdAt, now)) {
        return false;
      }
      if (_datePreset == '7_hari' && tx.createdAt.isBefore(weekAgo)) {
        return false;
      }
      if (_datePreset == 'custom' &&
          _customDate != null &&
          !_isSameDay(tx.createdAt, _customDate!)) {
        return false;
      }

      // Filter status bayar
      if (_selectedStatus == 'voided') {
        if (tx.status != 'voided') return false;
      } else if (_selectedStatus != 'semua') {
        if (tx.status == 'voided' || tx.paymentMethod != _selectedStatus) {
          return false;
        }
      }

      // Filter kategori barang
      if (_selectedCategory != PosCategories.all) {
        final cats = widget.txCategories[tx.id];
        if (cats != null && cats.isNotEmpty && !cats.contains(_selectedCategory)) {
          return false;
        }
      }

      // Filter pencarian (nama barang, pelanggan, nota, nominal)
      if (q.isNotEmpty) {
        final itemsText = (widget.txItemSummary[tx.id] ?? '').toLowerCase();
        final custText = (widget.txCustomerNames[tx.id] ?? '').toLowerCase();
        final idText = tx.id.toLowerCase();
        final methodText = tx.paymentMethod.toLowerCase();
        final match = itemsText.contains(q) ||
            custText.contains(q) ||
            idText.contains(q) ||
            methodText.contains(q);
        if (!match) return false;
      }
      return true;
    }).toList();
  }

  bool get _hasActiveFilter =>
      _query.trim().isNotEmpty ||
      _datePreset != 'hari_ini' ||
      _selectedCategory != PosCategories.all ||
      _selectedStatus != 'semua';

  void _resetFilters() {
    _searchCtrl.clear();
    setState(() {
      _query = '';
      _datePreset = 'hari_ini';
      _customDate = null;
      _selectedCategory = PosCategories.all;
      _selectedStatus = 'semua';
    });
  }

  @override
  Widget build(BuildContext context) {
    final filtered = _filteredTransactions;

    return Column(
      children: [
        Container(
          key: const Key('store-history-filter-bar'),
          padding: const EdgeInsets.fromLTRB(16, 8, 16, 10),
          decoration: const BoxDecoration(
            color: PosColors.surface,
            border: Border(bottom: BorderSide(color: PosColors.border)),
          ),
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.stretch,
            children: [
              TextField(
                key: const Key('store-history-search'),
                controller: _searchCtrl,
                onChanged: (v) => setState(() => _query = v),
                decoration: InputDecoration(
                  hintText: 'Cari nama barang, pelanggan, atau nota...',
                  filled: true,
                  fillColor: PosColors.surfaceMuted,
                  prefixIcon: const Icon(
                    Icons.search_rounded,
                    size: 20,
                    color: PosColors.textSecondary,
                  ),
                  suffixIcon: _query.isNotEmpty
                      ? IconButton(
                          tooltip: 'Hapus pencarian',
                          onPressed: () {
                            _searchCtrl.clear();
                            setState(() => _query = '');
                          },
                          icon: const Icon(Icons.close_rounded, size: 18),
                        )
                      : null,
                  border: OutlineInputBorder(
                    borderRadius: BorderRadius.circular(PosRadii.pill),
                    borderSide: BorderSide.none,
                  ),
                  enabledBorder: OutlineInputBorder(
                    borderRadius: BorderRadius.circular(PosRadii.pill),
                    borderSide: BorderSide.none,
                  ),
                  contentPadding: const EdgeInsets.symmetric(
                    horizontal: 14,
                    vertical: 10,
                  ),
                ),
              ),
              const SizedBox(height: 8),
              SingleChildScrollView(
                scrollDirection: Axis.horizontal,
                child: Row(
                  children: [
                    _filterChip(
                      key: const Key('store-filter-date-today'),
                      icon: Icons.today_rounded,
                      label: 'Hari Ini',
                      selected: _datePreset == 'hari_ini',
                      onTap: () => setState(() => _datePreset = 'hari_ini'),
                    ),
                    const SizedBox(width: 6),
                    _filterChip(
                      key: const Key('store-filter-date-7d'),
                      icon: Icons.date_range_rounded,
                      label: '7 Hari',
                      selected: _datePreset == '7_hari',
                      onTap: () => setState(() => _datePreset = '7_hari'),
                    ),
                    const SizedBox(width: 6),
                    _filterChip(
                      key: const Key('store-filter-date-custom'),
                      icon: Icons.calendar_month_rounded,
                      label: _customDate != null && _datePreset == 'custom'
                          ? formatShortDate(_customDate!)
                          : 'Pilih Tgl',
                      selected: _datePreset == 'custom',
                      onTap: _pickCustomDate,
                    ),
                    const SizedBox(width: 10),
                    for (final cat in PosCategories.catalogFilters) ...[
                      _filterChip(
                        key: Key('store-filter-cat-$cat'),
                        icon: PosCategories.iconFor(cat),
                        label: cat,
                        selected: _selectedCategory == cat,
                        onTap: () => setState(() => _selectedCategory = cat),
                      ),
                      const SizedBox(width: 6),
                    ],
                  ],
                ),
              ),
              const SizedBox(height: 6),
              SingleChildScrollView(
                scrollDirection: Axis.horizontal,
                child: Row(
                  children: [
                    for (final entry in const [
                      ('semua', 'Semua Status', Icons.filter_list_rounded),
                      ('cash', 'Tunai', Icons.payments_outlined),
                      ('transfer', 'Transfer', Icons.account_balance_outlined),
                      ('kasbon', 'Kasbon', Icons.receipt_long_outlined),
                      ('voided', 'Dibatalkan', Icons.undo_rounded),
                    ]) ...[
                      _filterChip(
                        key: Key('store-filter-status-${entry.$1}'),
                        icon: entry.$3,
                        label: entry.$2,
                        selected: _selectedStatus == entry.$1,
                        accent: entry.$1 == 'voided'
                            ? PosColors.danger
                            : (entry.$1 == 'kasbon'
                                ? PosColors.kasbonText
                                : PosColors.primary),
                        onTap: () =>
                            setState(() => _selectedStatus = entry.$1),
                      ),
                      const SizedBox(width: 6),
                    ],
                    if (_hasActiveFilter)
                      TextButton.icon(
                        key: const Key('store-filter-reset'),
                        onPressed: _resetFilters,
                        icon: const Icon(Icons.refresh_rounded, size: 16),
                        label: const Text('Reset'),
                      ),
                  ],
                ),
              ),
            ],
          ),
        ),
        Expanded(
          child: filtered.isEmpty
              ? Center(
                  child: Padding(
                    padding: const EdgeInsets.all(24),
                    child: Column(
                      mainAxisSize: MainAxisSize.min,
                      children: [
                        const Icon(
                          Icons.receipt_long_outlined,
                          size: 40,
                          color: PosColors.textSecondary,
                        ),
                        const SizedBox(height: 8),
                        Text(
                          widget.transactions.isEmpty
                              ? 'Belum ada transaksi Kasir Toko hari ini.'
                              : 'Tidak ada transaksi yang cocok dengan filter.',
                          textAlign: TextAlign.center,
                          style: const TextStyle(color: PosColors.textSecondary),
                        ),
                        if (_hasActiveFilter) ...[
                          const SizedBox(height: 10),
                          OutlinedButton(
                            onPressed: _resetFilters,
                            child: const Text('Reset Filter'),
                          ),
                        ],
                      ],
                    ),
                  ),
                )
              : ListView.separated(
                  padding: const EdgeInsets.fromLTRB(16, 12, 16, 24),
                  itemCount: filtered.length,
                  separatorBuilder: (_, __) => const SizedBox(height: 10),
                  itemBuilder: (ctx, i) {
                    final tx = filtered[i];
                    final isVoid = tx.status == 'voided';
                    final shortId = tx.id.replaceAll('-', '').toUpperCase();
                    final notaCode = shortId.substring(
                      0,
                      shortId.length > 6 ? 6 : shortId.length,
                    );
                    final itemSummary = widget.txItemSummary[tx.id];
                    final customerName = widget.txCustomerNames[tx.id];

                    return Container(
                      key: Key('store-history-card-${tx.id}'),
                      padding: const EdgeInsets.all(14),
                      decoration: BoxDecoration(
                        color:
                            isVoid ? PosColors.surfaceMuted : PosColors.surface,
                        borderRadius: BorderRadius.circular(PosRadii.card),
                        border: Border.all(
                          color:
                              isVoid ? PosColors.dangerSoft : PosColors.border,
                        ),
                        boxShadow: isVoid ? null : PosShadows.card,
                      ),
                      child: Column(
                        crossAxisAlignment: CrossAxisAlignment.start,
                        children: [
                          Row(
                            mainAxisAlignment: MainAxisAlignment.spaceBetween,
                            children: [
                              Expanded(
                                child: Row(
                                  children: [
                                    Icon(
                                      isVoid
                                          ? Icons.cancel_outlined
                                          : Icons.shopping_bag_outlined,
                                      size: 16,
                                      color: isVoid
                                          ? PosColors.dangerText
                                          : PosColors.primary,
                                    ),
                                    const SizedBox(width: 6),
                                    Expanded(
                                      child: Text(
                                        'Nota #$notaCode • ${tx.paymentMethod.toUpperCase()}',
                                        maxLines: 1,
                                        overflow: TextOverflow.ellipsis,
                                        style: const TextStyle(
                                          fontWeight: FontWeight.w700,
                                          fontSize: 13.5,
                                        ),
                                      ),
                                    ),
                                  ],
                                ),
                              ),
                              Container(
                                padding: const EdgeInsets.symmetric(
                                  horizontal: 9,
                                  vertical: 3,
                                ),
                                decoration: BoxDecoration(
                                  color: isVoid
                                      ? PosColors.dangerSoft
                                      : PosColors.primarySoft,
                                  borderRadius:
                                      BorderRadius.circular(PosRadii.pill),
                                ),
                                child: Text(
                                  isVoid ? 'Dibatalkan' : tx.deviceLabel,
                                  style: TextStyle(
                                    fontSize: 11,
                                    fontWeight: FontWeight.w700,
                                    color: isVoid
                                        ? PosColors.dangerText
                                        : PosColors.primary,
                                  ),
                                ),
                              ),
                            ],
                          ),
                          if (itemSummary != null &&
                              itemSummary.isNotEmpty) ...[
                            const SizedBox(height: 5),
                            Text(
                              itemSummary,
                              maxLines: 1,
                              overflow: TextOverflow.ellipsis,
                              style: const TextStyle(
                                fontSize: 12.5,
                                color: PosColors.textPrimary,
                              ),
                            ),
                          ],
                          const SizedBox(height: 6),
                          Row(
                            mainAxisAlignment: MainAxisAlignment.spaceBetween,
                            children: [
                              Expanded(
                                child: Text(
                                  [
                                    if (customerName != null &&
                                        customerName.isNotEmpty)
                                      customerName,
                                    if (tx.discountAmount > 0)
                                      'Diskon ${formatRupiah(tx.discountAmount)}'
                                    else
                                      formatShortDate(tx.createdAt),
                                  ].join(' • '),
                                  maxLines: 1,
                                  overflow: TextOverflow.ellipsis,
                                  style: const TextStyle(
                                    fontSize: 12,
                                    color: PosColors.textSecondary,
                                  ),
                                ),
                              ),
                              const SizedBox(width: 8),
                              Text(
                                formatRupiah(tx.totalAmount),
                                style: PosTheme.tabularAmount.copyWith(
                                  fontSize: 15,
                                  decoration: isVoid
                                      ? TextDecoration.lineThrough
                                      : null,
                                  color: isVoid
                                      ? PosColors.textSecondary
                                      : PosColors.primary,
                                ),
                              ),
                            ],
                          ),
                          if (isVoid && tx.voidReason != null) ...[
                            const SizedBox(height: 4),
                            Text(
                              'Alasan: ${tx.voidReason}',
                              style: const TextStyle(
                                fontSize: 11.5,
                                color: PosColors.dangerText,
                              ),
                            ),
                          ],
                          const SizedBox(height: 10),
                          Row(
                            children: [
                              Expanded(
                                child: OutlinedButton.icon(
                                  onPressed: () => widget.onOpenReceipt(tx),
                                  icon: const Icon(
                                    Icons.receipt_long_outlined,
                                    size: 16,
                                  ),
                                  label: const Text('Struk 58mm'),
                                ),
                              ),
                              if (!isVoid) ...[
                                const SizedBox(width: 8),
                                OutlinedButton.icon(
                                  style: OutlinedButton.styleFrom(
                                    foregroundColor: PosColors.danger,
                                    side: const BorderSide(
                                      color: PosColors.dangerSoft,
                                    ),
                                  ),
                                  onPressed: () async {
                                    final reason = await showVoidReasonDialog(
                                      context,
                                      title: 'Batalkan Transaksi Toko?',
                                    );
                                    if (reason != null) {
                                      await widget.onVoid(tx, reason);
                                    }
                                  },
                                  icon: const Icon(
                                    Icons.undo_rounded,
                                    size: 16,
                                  ),
                                  label: const Text('Batalkan'),
                                ),
                              ],
                            ],
                          ),
                        ],
                      ),
                    );
                  },
                ),
        ),
      ],
    );
  }

  Widget _filterChip({
    Key? key,
    required IconData icon,
    required String label,
    required bool selected,
    required VoidCallback onTap,
    Color accent = PosColors.primary,
  }) {
    return ChoiceChip(
      key: key,
      avatar: Icon(
        icon,
        size: 15,
        color: selected ? Colors.white : PosColors.textSecondary,
      ),
      label: Text(label),
      selected: selected,
      selectedColor: accent,
      backgroundColor: PosColors.canvas,
      showCheckmark: false,
      labelStyle: TextStyle(
        fontSize: 12,
        fontWeight: FontWeight.w600,
        color: selected ? Colors.white : PosColors.textPrimary,
      ),
      onSelected: (_) => onTap(),
    );
  }
}

/// Seksi Daftar Transaksi Jasa Saldo Hari Ini dengan Filter Atribut (Tiket 19 & 24).
class JasaSaldoTodayHistorySection extends StatefulWidget {
  final List<BalanceServiceTransaction> transactions;
  final Map<String, String> sourceNames;
  final Future<void> Function(BalanceServiceTransaction tx, String reason)?
      onVoid;

  const JasaSaldoTodayHistorySection({
    super.key,
    required this.transactions,
    required this.sourceNames,
    this.onVoid,
  });

  @override
  State<JasaSaldoTodayHistorySection> createState() =>
      _JasaSaldoTodayHistorySectionState();
}

class _JasaSaldoTodayHistorySectionState
    extends State<JasaSaldoTodayHistorySection> {
  final _searchCtrl = TextEditingController();
  String _query = '';
  String _sourceFilter = 'semua';
  String _typeFilter = 'semua'; // semua, top_up_transfer, tarik_tunai
  String _methodFilter = 'semua'; // semua, cash, kasbon
  String _datePreset = 'hari_ini'; // hari_ini, 7_hari, custom
  DateTime? _customDate;

  @override
  void dispose() {
    _searchCtrl.dispose();
    super.dispose();
  }

  Future<void> _pickCustomDate() async {
    final now = DateTime.now();
    final picked = await showDatePicker(
      context: context,
      initialDate: _customDate ?? now,
      firstDate: now.subtract(const Duration(days: 365)),
      lastDate: now.add(const Duration(days: 1)),
    );
    if (picked != null && mounted) {
      setState(() {
        _customDate = picked;
        _datePreset = 'custom';
      });
    }
  }

  List<BalanceServiceTransaction> get _filtered {
    final q = _query.trim().toLowerCase();
    final now = DateTime.now();
    final weekAgo = now.subtract(const Duration(days: 7));

    return widget.transactions.where((tx) {
      if (_datePreset == 'hari_ini' && !_isSameDay(tx.createdAt, now)) {
        return false;
      }
      if (_datePreset == '7_hari' && tx.createdAt.isBefore(weekAgo)) {
        return false;
      }
      if (_datePreset == 'custom' &&
          _customDate != null &&
          !_isSameDay(tx.createdAt, _customDate!)) {
        return false;
      }
      if (_sourceFilter != 'semua' && tx.balanceSourceId != _sourceFilter) {
        return false;
      }
      if (_typeFilter != 'semua' && tx.serviceType != _typeFilter) {
        return false;
      }
      if (_methodFilter != 'semua' && tx.paymentMethod != _methodFilter) {
        return false;
      }
      if (q.isNotEmpty) {
        final srcName =
            (widget.sourceNames[tx.balanceSourceId] ?? tx.balanceSourceId)
                .toLowerCase();
        final typeLabel =
            tx.serviceType == 'tarik_tunai' ? 'tarik tunai' : 'top-up';
        final match = srcName.contains(q) ||
            typeLabel.contains(q) ||
            tx.paymentMethod.toLowerCase().contains(q) ||
            '${tx.principalAmount}'.contains(q);
        if (!match) return false;
      }
      return true;
    }).toList();
  }

  @override
  Widget build(BuildContext context) {
    final filtered = _filtered;

    return Column(
      key: const Key('jasa-history-section'),
      crossAxisAlignment: CrossAxisAlignment.stretch,
      children: [
        const SizedBox(height: 18),
        Row(
          children: [
            const Icon(
              Icons.history_rounded,
              size: 18,
              color: PosColors.jasaSaldoText,
            ),
            const SizedBox(width: 6),
            Text(
              'Transaksi Jasa Saldo Hari Ini (${filtered.length})',
              style: PosTheme.sectionTitle,
            ),
          ],
        ),
        const SizedBox(height: 8),
        TextField(
          key: const Key('jasa-history-search'),
          controller: _searchCtrl,
          onChanged: (v) => setState(() => _query = v),
          decoration: InputDecoration(
            hintText: 'Cari sumber saldo, nominal, atau metode...',
            filled: true,
            fillColor: PosColors.surface,
            prefixIcon: const Icon(
              Icons.search_rounded,
              size: 19,
              color: PosColors.textSecondary,
            ),
            suffixIcon: _query.isNotEmpty
                ? IconButton(
                    tooltip: 'Hapus pencarian',
                    onPressed: () {
                      _searchCtrl.clear();
                      setState(() => _query = '');
                    },
                    icon: const Icon(Icons.close_rounded, size: 17),
                  )
                : null,
            border: OutlineInputBorder(
              borderRadius: BorderRadius.circular(PosRadii.pill),
              borderSide: const BorderSide(color: PosColors.border),
            ),
            enabledBorder: OutlineInputBorder(
              borderRadius: BorderRadius.circular(PosRadii.pill),
              borderSide: const BorderSide(color: PosColors.border),
            ),
            contentPadding: const EdgeInsets.symmetric(
              horizontal: 14,
              vertical: 10,
            ),
          ),
        ),
        const SizedBox(height: 8),
        SingleChildScrollView(
          key: const Key('jasa-history-filter-bar'),
          scrollDirection: Axis.horizontal,
          child: Row(
            children: [
              _jasaChip(
                key: const Key('jasa-filter-source-all'),
                label: 'Semua Sumber',
                selected: _sourceFilter == 'semua',
                onTap: () => setState(() => _sourceFilter = 'semua'),
              ),
              const SizedBox(width: 6),
              for (final entry in widget.sourceNames.entries) ...[
                _jasaChip(
                  key: Key('jasa-filter-source-${entry.key}'),
                  label: entry.value,
                  selected: _sourceFilter == entry.key,
                  onTap: () => setState(() => _sourceFilter = entry.key),
                ),
                const SizedBox(width: 6),
              ],
              _jasaChip(
                key: const Key('jasa-filter-type-topup'),
                label: 'Top-Up',
                selected: _typeFilter == 'top_up_transfer',
                onTap: () => setState(
                  () => _typeFilter = _typeFilter == 'top_up_transfer'
                      ? 'semua'
                      : 'top_up_transfer',
                ),
              ),
              const SizedBox(width: 6),
              _jasaChip(
                key: const Key('jasa-filter-type-tarik'),
                label: 'Tarik Tunai',
                selected: _typeFilter == 'tarik_tunai',
                onTap: () => setState(
                  () => _typeFilter =
                      _typeFilter == 'tarik_tunai' ? 'semua' : 'tarik_tunai',
                ),
              ),
              const SizedBox(width: 6),
              _jasaChip(
                key: const Key('jasa-filter-method-cash'),
                label: 'Tunai',
                selected: _methodFilter == 'cash',
                onTap: () => setState(
                  () => _methodFilter =
                      _methodFilter == 'cash' ? 'semua' : 'cash',
                ),
              ),
              const SizedBox(width: 6),
              _jasaChip(
                key: const Key('jasa-filter-method-kasbon'),
                label: 'Kasbon',
                selected: _methodFilter == 'kasbon',
                onTap: () => setState(
                  () => _methodFilter =
                      _methodFilter == 'kasbon' ? 'semua' : 'kasbon',
                ),
              ),
              const SizedBox(width: 6),
              _jasaChip(
                key: const Key('jasa-filter-date'),
                label: _customDate != null && _datePreset == 'custom'
                    ? formatShortDate(_customDate!)
                    : (_datePreset == '7_hari' ? '7 Hari' : 'Hari Ini'),
                selected: _datePreset != 'hari_ini',
                onTap: _pickCustomDate,
              ),
            ],
          ),
        ),
        const SizedBox(height: 10),
        if (filtered.isEmpty)
          Container(
            padding: const EdgeInsets.all(14),
            decoration: BoxDecoration(
              color: PosColors.surfaceMuted,
              borderRadius: BorderRadius.circular(PosRadii.card),
              border: Border.all(color: PosColors.border),
            ),
            child: Text(
              widget.transactions.isEmpty
                  ? 'Belum ada transaksi Jasa Saldo hari ini.'
                  : 'Tidak ada transaksi Jasa Saldo yang sesuai filter.',
              style: const TextStyle(
                fontSize: 13,
                color: PosColors.textSecondary,
              ),
            ),
          )
        else
          for (final tx in filtered)
            Padding(
              padding: const EdgeInsets.only(bottom: 10),
              child: Container(
                key: Key('jasa-history-card-${tx.id}'),
                padding: const EdgeInsets.all(14),
                decoration: BoxDecoration(
                  color: tx.status == 'voided'
                      ? PosColors.surfaceMuted
                      : PosColors.surface,
                  borderRadius: BorderRadius.circular(PosRadii.card),
                  border: Border.all(color: PosColors.border),
                  boxShadow: tx.status == 'voided' ? null : PosShadows.card,
                ),
                child: Row(
                  children: [
                    Container(
                      width: 38,
                      height: 38,
                      decoration: BoxDecoration(
                        color: tx.serviceType == 'tarik_tunai'
                            ? PosColors.primarySoft
                            : PosColors.jasaSaldoSoft,
                        borderRadius: BorderRadius.circular(12),
                      ),
                      child: Icon(
                        tx.serviceType == 'tarik_tunai'
                            ? Icons.south_west_rounded
                            : Icons.north_east_rounded,
                        size: 20,
                        color: tx.serviceType == 'tarik_tunai'
                            ? PosColors.primary
                            : PosColors.jasaSaldoText,
                      ),
                    ),
                    const SizedBox(width: 10),
                    Expanded(
                      child: Column(
                        crossAxisAlignment: CrossAxisAlignment.start,
                        children: [
                          Text(
                            '${tx.serviceType == 'tarik_tunai' ? 'Tarik Tunai' : 'Top-Up'} ${widget.sourceNames[tx.balanceSourceId] ?? tx.balanceSourceId}',
                            style: const TextStyle(
                              fontWeight: FontWeight.w700,
                              fontSize: 13.5,
                            ),
                          ),
                          const SizedBox(height: 2),
                          Text(
                            'Pokok ${formatRupiah(tx.principalAmount)} + Admin ${formatRupiah(tx.adminFee)} • ${tx.paymentMethod.toUpperCase()}',
                            style: const TextStyle(
                              fontSize: 12,
                              color: PosColors.textSecondary,
                            ),
                          ),
                        ],
                      ),
                    ),
                    Column(
                      crossAxisAlignment: CrossAxisAlignment.end,
                      children: [
                        Text(
                          tx.status == 'voided'
                              ? 'Dibatalkan'
                              : '+${formatRupiah(tx.adminFee)}',
                          style: TextStyle(
                            fontWeight: FontWeight.w700,
                            fontSize: 13,
                            color: tx.status == 'voided'
                                ? PosColors.dangerText
                                : PosColors.jasaSaldoText,
                          ),
                        ),
                        if (tx.status != 'voided' && widget.onVoid != null)
                          TextButton(
                            onPressed: () async {
                              final reason = await showVoidReasonDialog(
                                context,
                                title: 'Batalkan Jasa Saldo?',
                              );
                              if (reason != null) {
                                await widget.onVoid!(tx, reason);
                              }
                            },
                            child: const Text(
                              'Batalkan',
                              style: TextStyle(
                                fontSize: 12,
                                color: PosColors.danger,
                              ),
                            ),
                          ),
                      ],
                    ),
                  ],
                ),
              ),
            ),
      ],
    );
  }

  Widget _jasaChip({
    Key? key,
    required String label,
    required bool selected,
    required VoidCallback onTap,
  }) {
    return ChoiceChip(
      key: key,
      label: Text(label),
      selected: selected,
      selectedColor: PosColors.jasaSaldoText,
      backgroundColor: PosColors.surface,
      showCheckmark: false,
      labelStyle: TextStyle(
        fontSize: 12,
        fontWeight: FontWeight.w600,
        color: selected ? Colors.white : PosColors.textPrimary,
      ),
      onSelected: (_) => onTap(),
    );
  }
}

/// Modal Catat Kas Masuk / Keluar Operasional (Tiket 20).
class ManualCashMovementSheet extends StatefulWidget {
  final CashOperationsService service;

  const ManualCashMovementSheet({super.key, required this.service});

  static Future<bool?> show(
    BuildContext context, {
    required CashOperationsService service,
  }) {
    return showPosModalSheet<bool>(
      context: context,
      maxHeightFactor: PosModalHeights.compact,
      builder: (_) => ManualCashMovementSheet(service: service),
    );
  }

  @override
  State<ManualCashMovementSheet> createState() =>
      _ManualCashMovementSheetState();
}

class _ManualCashMovementSheetState extends State<ManualCashMovementSheet> {
  bool _isCashIn = false;
  CashMovementCategory _category = CashMovementCategory.operasional;
  final _amountCtrl = TextEditingController();
  final _noteCtrl = TextEditingController();
  bool _saving = false;
  String? _error;

  @override
  void dispose() {
    _amountCtrl.dispose();
    _noteCtrl.dispose();
    super.dispose();
  }

  Future<void> _submit() async {
    final amt = int.tryParse(_amountCtrl.text.trim()) ?? 0;
    setState(() {
      _error = null;
      _saving = true;
    });
    try {
      await widget.service.recordManualMovement(
        amount: amt,
        isCashIn: _isCashIn,
        category: _category,
        note: _noteCtrl.text.trim(),
      );
      if (!mounted) return;
      Navigator.of(context).pop(true);
    } on ArgumentError catch (e) {
      if (mounted) setState(() => _error = e.message?.toString());
    } finally {
      if (mounted) setState(() => _saving = false);
    }
  }

  @override
  Widget build(BuildContext context) {
    final inset = MediaQuery.of(context).viewInsets.bottom;
    return SafeArea(
      child: SingleChildScrollView(
        padding: EdgeInsets.fromLTRB(16, 4, 16, 16 + inset),
        child: Column(
          mainAxisSize: MainAxisSize.min,
          crossAxisAlignment: CrossAxisAlignment.stretch,
          children: [
            Text(
              'Catat Kas Masuk / Keluar',
              style: Theme.of(context).textTheme.titleLarge,
            ),
            const SizedBox(height: 12),
            Row(
              children: [
                Expanded(
                  child: ChoiceChip(
                    label: const Center(child: Text('Kas Keluar')),
                    selected: !_isCashIn,
                    onSelected: (_) => setState(() => _isCashIn = false),
                  ),
                ),
                const SizedBox(width: 8),
                Expanded(
                  child: ChoiceChip(
                    label: const Center(child: Text('Kas Masuk')),
                    selected: _isCashIn,
                    onSelected: (_) => setState(() => _isCashIn = true),
                  ),
                ),
              ],
            ),
            const SizedBox(height: 10),
            Wrap(
              spacing: 6,
              children: [
                for (final cat in CashMovementCategory.values)
                  ChoiceChip(
                    label: Text(switch (cat) {
                      CashMovementCategory.operasional => 'Operasional',
                      CashMovementCategory.kulakanTunai => 'Kulakan Tunai',
                      CashMovementCategory.setorModal => 'Setor Modal',
                      CashMovementCategory.tarikModal => 'Tarik Modal',
                    }),
                    selected: _category == cat,
                    onSelected: (_) => setState(() => _category = cat),
                  ),
              ],
            ),
            const SizedBox(height: 10),
            TextField(
              key: const Key('cash-movement-amount'),
              controller: _amountCtrl,
              keyboardType: TextInputType.number,
              inputFormatters: [FilteringTextInputFormatter.digitsOnly],
              decoration: const InputDecoration(
                labelText: 'Nominal (Rp)',
                prefixText: 'Rp ',
              ),
            ),
            const SizedBox(height: 10),
            TextField(
              key: const Key('cash-movement-note'),
              controller: _noteCtrl,
              decoration: const InputDecoration(
                labelText: 'Keterangan',
                hintText: 'Contoh: Beli kantong plastik & es batu',
              ),
            ),
            if (_error != null) ...[
              const SizedBox(height: 8),
              Text(_error!, style: const TextStyle(color: PosColors.danger)),
            ],
            const SizedBox(height: 14),
            FilledButton.icon(
              key: const Key('cash-movement-save'),
              onPressed: _saving ? null : _submit,
              icon: const Icon(Icons.save_outlined),
              label: Text(_saving ? 'Menyimpan...' : 'Simpan Mutasi Kas'),
            ),
          ],
        ),
      ),
    );
  }
}

/// Modal Tutup Kas & Rekonsiliasi Laci Fisik + Cetak Rekap 58mm (Tiket 20).
class CloseCashShiftSheet extends StatefulWidget {
  final CashOperationsService service;
  final int systemCashBalance;
  final int todayTurnover;
  final int todayGrossProfit;
  final int todayJasaProfit;
  final int totalActiveKasbon;
  final StoreSetting? storeSetting;

  const CloseCashShiftSheet({
    super.key,
    required this.service,
    required this.systemCashBalance,
    required this.todayTurnover,
    required this.todayGrossProfit,
    required this.todayJasaProfit,
    required this.totalActiveKasbon,
    this.storeSetting,
  });

  static Future<bool?> show(
    BuildContext context, {
    required CashOperationsService service,
    required int systemCashBalance,
    required int todayTurnover,
    required int todayGrossProfit,
    required int todayJasaProfit,
    required int totalActiveKasbon,
    StoreSetting? storeSetting,
  }) {
    return showPosModalSheet<bool>(
      context: context,
      maxHeightFactor: PosModalHeights.compact,
      builder: (_) => CloseCashShiftSheet(
        service: service,
        systemCashBalance: systemCashBalance,
        todayTurnover: todayTurnover,
        todayGrossProfit: todayGrossProfit,
        todayJasaProfit: todayJasaProfit,
        totalActiveKasbon: totalActiveKasbon,
        storeSetting: storeSetting,
      ),
    );
  }

  @override
  State<CloseCashShiftSheet> createState() => _CloseCashShiftSheetState();
}

class _CloseCashShiftSheetState extends State<CloseCashShiftSheet> {
  final _physicalCtrl = TextEditingController();
  bool _saving = false;

  @override
  void initState() {
    super.initState();
    _physicalCtrl.text = widget.systemCashBalance.toString();
  }

  @override
  void dispose() {
    _physicalCtrl.dispose();
    super.dispose();
  }

  int get _physical => int.tryParse(_physicalCtrl.text.trim()) ?? 0;
  int get _diff => _physical - widget.systemCashBalance;

  Future<void> _saveAndPreview() async {
    setState(() => _saving = true);
    try {
      final result = await widget.service.closeCashShift(
        physicalCashAmount: _physical,
      );
      if (!mounted) return;
      final receipt = widget.service.buildCloseShiftReceipt(
        result: result,
        todayTurnover: widget.todayTurnover,
        todayGrossProfit: widget.todayGrossProfit,
        todayJasaProfit: widget.todayJasaProfit,
        totalActiveKasbon: widget.totalActiveKasbon,
        storeSetting: widget.storeSetting,
      );
      Navigator.of(context).pop(true);
      await ReceiptPreviewSheet.show(context, data: receipt);
    } finally {
      if (mounted) setState(() => _saving = false);
    }
  }

  @override
  Widget build(BuildContext context) {
    final inset = MediaQuery.of(context).viewInsets.bottom;
    final matched = _diff == 0;
    return SafeArea(
      child: SingleChildScrollView(
        padding: EdgeInsets.fromLTRB(16, 4, 16, 16 + inset),
        child: Column(
          mainAxisSize: MainAxisSize.min,
          crossAxisAlignment: CrossAxisAlignment.stretch,
          children: [
            Text(
              'Tutup Kas & Cocokkan Laci',
              style: Theme.of(context).textTheme.titleLarge,
            ),
            const SizedBox(height: 10),
            Container(
              padding: const EdgeInsets.all(12),
              decoration: BoxDecoration(
                color: PosColors.surfaceMuted,
                borderRadius: BorderRadius.circular(PosRadii.control),
              ),
              child: Row(
                mainAxisAlignment: MainAxisAlignment.spaceBetween,
                children: [
                  const Text('Kas Tunai Sistem'),
                  Text(
                    formatRupiah(widget.systemCashBalance),
                    style: PosTheme.tabularAmount,
                  ),
                ],
              ),
            ),
            const SizedBox(height: 10),
            TextField(
              key: const Key('close-shift-physical-input'),
              controller: _physicalCtrl,
              keyboardType: TextInputType.number,
              inputFormatters: [FilteringTextInputFormatter.digitsOnly],
              onChanged: (_) => setState(() {}),
              decoration: const InputDecoration(
                labelText: 'Uang Fisik di Laci (Rp)',
                prefixText: 'Rp ',
              ),
            ),
            const SizedBox(height: 10),
            Container(
              padding: const EdgeInsets.all(12),
              decoration: BoxDecoration(
                color: matched ? PosColors.primarySoft : PosColors.kasbonSoft,
                borderRadius: BorderRadius.circular(PosRadii.control),
              ),
              child: Row(
                mainAxisAlignment: MainAxisAlignment.spaceBetween,
                children: [
                  Text(
                    matched ? 'Status Laci: Cocok' : 'Selisih Kas Fisik',
                    style: TextStyle(
                      fontWeight: FontWeight.w700,
                      color: matched ? PosColors.primary : PosColors.kasbonText,
                    ),
                  ),
                  Text(
                    matched
                        ? 'Rp0'
                        : '${_diff > 0 ? '+' : '-'}${formatRupiah(_diff.abs())}',
                    style: PosTheme.tabularAmount.copyWith(
                      color: matched ? PosColors.primary : PosColors.kasbonText,
                    ),
                  ),
                ],
              ),
            ),
            const SizedBox(height: 14),
            FilledButton.icon(
              key: const Key('close-shift-print-button'),
              onPressed: _saving ? null : _saveAndPreview,
              icon: const Icon(Icons.print_outlined),
              label: Text(
                _saving
                    ? 'Menyimpan...'
                    : 'Simpan & Cetak Rekap Tutup Kas (58mm)',
              ),
            ),
          ],
        ),
      ),
    );
  }
}
