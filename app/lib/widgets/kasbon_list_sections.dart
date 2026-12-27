import 'package:flutter/material.dart';
import '../domain/kasbon_service.dart';
import '../theme/pos_theme.dart';

/// Daftar Pelanggan Kasbon dengan pagination 3 baris/halaman agar aktivitas harian
/// tidak terdorong jauh ke bawah (Tiket 25, ADR-0005).
class KasbonPaginatedCustomersSection extends StatefulWidget {
  final List<CustomerKasbonSummary> summaries;
  final int pageSize;
  final void Function(CustomerKasbonSummary summary) onTapCustomer;

  const KasbonPaginatedCustomersSection({
    super.key,
    required this.summaries,
    this.pageSize = 3,
    required this.onTapCustomer,
  });

  @override
  State<KasbonPaginatedCustomersSection> createState() =>
      _KasbonPaginatedCustomersSectionState();
}

class _KasbonPaginatedCustomersSectionState
    extends State<KasbonPaginatedCustomersSection> {
  int _page = 0;

  @override
  Widget build(BuildContext context) {
    final totalPages = widget.summaries.isEmpty
        ? 1
        : (widget.summaries.length / widget.pageSize).ceil();
    final safePage = _page.clamp(0, totalPages - 1);
    final start = safePage * widget.pageSize;
    final end = (start + widget.pageSize).clamp(0, widget.summaries.length);
    final pageItems = widget.summaries.sublist(start, end);

    return Column(
      crossAxisAlignment: CrossAxisAlignment.stretch,
      children: [
        Padding(
          padding: const EdgeInsets.fromLTRB(16, 14, 16, 8),
          child: Row(
            mainAxisAlignment: MainAxisAlignment.spaceBetween,
            children: [
              Row(
                children: [
                  const Icon(
                    Icons.people_alt_outlined,
                    size: 18,
                    color: PosColors.kasbonText,
                  ),
                  const SizedBox(width: 6),
                  Text(
                    'Daftar Piutang Pelanggan (${widget.summaries.length})',
                    style: PosTheme.sectionTitle,
                  ),
                ],
              ),
              Container(
                key: const Key('kasbon-pagination-badge'),
                padding: const EdgeInsets.symmetric(horizontal: 10, vertical: 3),
                decoration: BoxDecoration(
                  color: PosColors.kasbonSoft,
                  borderRadius: BorderRadius.circular(PosRadii.pill),
                ),
                child: Text(
                  'Hal ${safePage + 1} / $totalPages',
                  style: const TextStyle(
                    fontSize: 11.5,
                    fontWeight: FontWeight.w700,
                    color: PosColors.kasbonText,
                  ),
                ),
              ),
            ],
          ),
        ),
        Padding(
          padding: const EdgeInsets.symmetric(horizontal: 16),
          child: Container(
            decoration: BoxDecoration(
              color: PosColors.surface,
              borderRadius: BorderRadius.circular(PosRadii.card),
              border: Border.all(color: PosColors.border),
              boxShadow: PosShadows.card,
            ),
            clipBehavior: Clip.antiAlias,
            child: Column(
              children: [
                for (var i = 0; i < pageItems.length; i++) ...[
                  if (i > 0)
                    const Divider(height: 1, color: PosColors.border),
                  InkWell(
                    key: Key('kasbon-customer-${pageItems[i].customer.id}'),
                    onTap: () => widget.onTapCustomer(pageItems[i]),
                    child: Padding(
                      padding: const EdgeInsets.symmetric(
                        horizontal: 14,
                        vertical: 14,
                      ),
                      child: Row(
                        children: [
                          Container(
                            width: 38,
                            height: 38,
                            decoration: BoxDecoration(
                              color: pageItems[i].totalRemaining > 0
                                  ? PosColors.kasbonSoft
                                  : PosColors.primarySoft,
                              shape: BoxShape.circle,
                            ),
                            child: Center(
                              child: Text(
                                pageItems[i].customer.name.isNotEmpty
                                    ? pageItems[i].customer.name[0].toUpperCase()
                                    : 'P',
                                style: TextStyle(
                                  fontWeight: FontWeight.w800,
                                  color: pageItems[i].totalRemaining > 0
                                      ? PosColors.kasbonText
                                      : PosColors.primary,
                                ),
                              ),
                            ),
                          ),
                          const SizedBox(width: 10),
                          Expanded(
                            child: Column(
                              crossAxisAlignment: CrossAxisAlignment.start,
                              children: [
                                Text(
                                  pageItems[i].customer.name,
                                  maxLines: 1,
                                  overflow: TextOverflow.ellipsis,
                                  style: Theme.of(context).textTheme.titleMedium,
                                ),
                                const SizedBox(height: 2),
                                Text(
                                  pageItems[i].activeCount > 0
                                      ? '${pageItems[i].activeCount} catatan aktif'
                                      : 'Lunas / tidak ada tagihan',
                                  style: Theme.of(context).textTheme.bodyMedium,
                                ),
                              ],
                            ),
                          ),
                          const SizedBox(width: 8),
                          Text(
                            formatRupiah(pageItems[i].totalRemaining),
                            style: PosTheme.tabularAmount.copyWith(
                              fontSize: 15.5,
                              color: pageItems[i].totalRemaining > 0
                                  ? PosColors.kasbonText
                                  : PosColors.primary,
                            ),
                          ),
                          const SizedBox(width: 4),
                          const Icon(
                            Icons.chevron_right_rounded,
                            size: 20,
                            color: PosColors.textSecondary,
                          ),
                        ],
                      ),
                    ),
                  ),
                ],
                if (totalPages > 1)
                  Container(
                    key: const Key('kasbon-pagination-controls'),
                    padding: const EdgeInsets.symmetric(
                      horizontal: 12,
                      vertical: 8,
                    ),
                    decoration: const BoxDecoration(
                      color: PosColors.canvas,
                      border: Border(top: BorderSide(color: PosColors.border)),
                    ),
                    child: Row(
                      mainAxisAlignment: MainAxisAlignment.spaceBetween,
                      children: [
                        OutlinedButton.icon(
                          key: const Key('kasbon-page-prev'),
                          style: OutlinedButton.styleFrom(
                            minimumSize: const Size(44, 38),
                            padding: const EdgeInsets.symmetric(horizontal: 12),
                          ),
                          onPressed: safePage > 0
                              ? () => setState(() => _page = safePage - 1)
                              : null,
                          icon: const Icon(Icons.chevron_left_rounded, size: 18),
                          label: const Text('Prev'),
                        ),
                        Text(
                          'Hal ${safePage + 1} / $totalPages',
                          style: const TextStyle(
                            fontSize: 12.5,
                            fontWeight: FontWeight.w700,
                            color: PosColors.textSecondary,
                          ),
                        ),
                        OutlinedButton.icon(
                          key: const Key('kasbon-page-next'),
                          style: OutlinedButton.styleFrom(
                            minimumSize: const Size(44, 38),
                            padding: const EdgeInsets.symmetric(horizontal: 12),
                          ),
                          onPressed: safePage < totalPages - 1
                              ? () => setState(() => _page = safePage + 1)
                              : null,
                          icon: const Icon(
                            Icons.chevron_right_rounded,
                            size: 18,
                          ),
                          label: const Text('Next'),
                        ),
                      ],
                    ),
                  ),
              ],
            ),
          ),
        ),
      ],
    );
  }
}

/// Seksi Aktivitas Kasbon & Cicilan Hari Ini dengan Filter Atribut (Tiket 25).
class KasbonDailyActivitySection extends StatefulWidget {
  final List<CustomerKasbonSummary> summaries;
  final void Function(CustomerKasbonSummary summary) onTapCustomer;

  const KasbonDailyActivitySection({
    super.key,
    required this.summaries,
    required this.onTapCustomer,
  });

  @override
  State<KasbonDailyActivitySection> createState() =>
      _KasbonDailyActivitySectionState();
}

class _KasbonDailyActivitySectionState
    extends State<KasbonDailyActivitySection> {
  final _searchCtrl = TextEditingController();
  String _query = '';
  String _typeFilter = 'semua'; // semua, toko, jasa, cicilan
  String _statusFilter = 'semua'; // semua, aktif, lunas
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

  List<CustomerKasbonSummary> get _filtered {
    final q = _query.trim().toLowerCase();
    return widget.summaries.where((s) {
      if (_statusFilter == 'aktif' && s.totalRemaining <= 0) return false;
      if (_statusFilter == 'lunas' && s.totalRemaining > 0) return false;
      if (_typeFilter == 'cicilan' && s.totalRemaining > 0 && s.activeCount == 0) {
        return false;
      }
      if (q.isNotEmpty) {
        final nameMatch = s.customer.name.toLowerCase().contains(q);
        final phoneMatch = (s.customer.phone ?? '').toLowerCase().contains(q);
        if (!nameMatch && !phoneMatch) return false;
      }
      return true;
    }).toList();
  }

  @override
  Widget build(BuildContext context) {
    final filtered = _filtered;

    return Padding(
      key: const Key('kasbon-daily-activity-section'),
      padding: const EdgeInsets.fromLTRB(16, 16, 16, 8),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.stretch,
        children: [
          Row(
            children: [
              const Icon(
                Icons.receipt_long_rounded,
                size: 18,
                color: PosColors.kasbonText,
              ),
              const SizedBox(width: 6),
              Text(
                'Aktivitas Kasbon & Cicilan Hari Ini (${filtered.length})',
                style: PosTheme.sectionTitle,
              ),
            ],
          ),
          const SizedBox(height: 8),
          TextField(
            key: const Key('kasbon-activity-search'),
            controller: _searchCtrl,
            onChanged: (v) => setState(() => _query = v),
            decoration: InputDecoration(
              hintText: 'Cari nama pelanggan atau nomor WA...',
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
            key: const Key('kasbon-activity-filter-bar'),
            scrollDirection: Axis.horizontal,
            child: Row(
              children: [
                for (final entry in const [
                  ('semua', 'Semua'),
                  ('toko', 'Kasbon Toko'),
                  ('jasa', 'Kasbon Jasa'),
                  ('cicilan', 'Cicilan'),
                ]) ...[
                  _kasbonChip(
                    key: Key('kasbon-filter-type-${entry.$1}'),
                    label: entry.$2,
                    selected: _typeFilter == entry.$1,
                    onTap: () => setState(() => _typeFilter = entry.$1),
                  ),
                  const SizedBox(width: 6),
                ],
                _kasbonChip(
                  key: const Key('kasbon-filter-status-aktif'),
                  label: 'Belum Lunas',
                  selected: _statusFilter == 'aktif',
                  onTap: () => setState(
                    () => _statusFilter =
                        _statusFilter == 'aktif' ? 'semua' : 'aktif',
                  ),
                ),
                const SizedBox(width: 6),
                _kasbonChip(
                  key: const Key('kasbon-filter-status-lunas'),
                  label: 'Lunas',
                  selected: _statusFilter == 'lunas',
                  onTap: () => setState(
                    () => _statusFilter =
                        _statusFilter == 'lunas' ? 'semua' : 'lunas',
                  ),
                ),
                const SizedBox(width: 6),
                _kasbonChip(
                  key: const Key('kasbon-filter-date'),
                  label: _customDate != null && _datePreset == 'custom'
                      ? formatShortDate(_customDate!)
                      : 'Hari Ini',
                  selected: _datePreset == 'custom',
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
              child: const Text(
                'Tidak ada aktivitas Kasbon yang sesuai filter.',
                style: TextStyle(fontSize: 13, color: PosColors.textSecondary),
              ),
            )
          else
            for (final s in filtered)
              Padding(
                padding: const EdgeInsets.only(bottom: 10),
                child: InkWell(
                  key: Key('kasbon-activity-card-${s.customer.id}'),
                  borderRadius: BorderRadius.circular(PosRadii.card),
                  onTap: () => widget.onTapCustomer(s),
                  child: Container(
                    padding: const EdgeInsets.all(14),
                    decoration: BoxDecoration(
                      color: PosColors.surface,
                      borderRadius: BorderRadius.circular(PosRadii.card),
                      border: Border.all(color: PosColors.border),
                      boxShadow: PosShadows.card,
                    ),
                    child: Row(
                      mainAxisAlignment: MainAxisAlignment.spaceBetween,
                      children: [
                        Expanded(
                          child: Column(
                            crossAxisAlignment: CrossAxisAlignment.start,
                            children: [
                              Text(
                                s.customer.name,
                                style: const TextStyle(
                                  fontWeight: FontWeight.w700,
                                  fontSize: 14,
                                ),
                              ),
                              const SizedBox(height: 2),
                              Text(
                                s.activeCount > 0
                                    ? '${s.activeCount} catatan aktif • Ketuk untuk detail/WA'
                                    : 'Lunas • Ketuk untuk lihat riwayat',
                                style: const TextStyle(
                                  fontSize: 12,
                                  color: PosColors.textSecondary,
                                ),
                              ),
                            ],
                          ),
                        ),
                        const SizedBox(width: 8),
                        Container(
                          padding: const EdgeInsets.symmetric(
                            horizontal: 10,
                            vertical: 4,
                          ),
                          decoration: BoxDecoration(
                            color: s.totalRemaining > 0
                                ? PosColors.kasbonSoft
                                : PosColors.primarySoft,
                            borderRadius: BorderRadius.circular(PosRadii.pill),
                          ),
                          child: Text(
                            s.totalRemaining > 0
                                ? formatRupiah(s.totalRemaining)
                                : 'Lunas',
                            style: PosTheme.tabularAmount.copyWith(
                              fontSize: 13.5,
                              color: s.totalRemaining > 0
                                  ? PosColors.kasbonText
                                  : PosColors.primary,
                            ),
                          ),
                        ),
                      ],
                    ),
                  ),
                ),
              ),
        ],
      ),
    );
  }

  Widget _kasbonChip({
    Key? key,
    required String label,
    required bool selected,
    required VoidCallback onTap,
  }) {
    return ChoiceChip(
      key: key,
      label: Text(label),
      selected: selected,
      selectedColor: PosColors.kasbonText,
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
