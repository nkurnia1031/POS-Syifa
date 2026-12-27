import 'package:flutter/material.dart';
import 'package:flutter/services.dart';
import '../data/app_database.dart';
import '../domain/cash_operations_service.dart';
import '../domain/master_data_service.dart';
import 'pos_operational_widgets.dart';
import '../screens/barcode_scanner_screen.dart';
import '../theme/pos_theme.dart';
import 'pos_state_view.dart';
import 'product_thumbnail.dart';
import 'store_settings_sheet.dart';

/// Layar Laporan Harian Pemilik + Kelola Master Data (Produk Katalog, Batch Stok FEFO & Sumber Saldo).
class LaporanKelolaTab extends StatefulWidget {
  final AppDatabase? db;
  final DailyReportSummary report;
  final List<CatalogProduct> products;
  final Map<String, ProductExpirySummary> expirySummaries;
  final MasterDataService masterDataService;
  final Future<void> Function() onDataChanged;
  final bool isOwner;
  final int initialSectionIndex;
  final ScannerViewBuilder? scannerViewBuilder;

  const LaporanKelolaTab({
    super.key,
    this.db,
    required this.report,
    required this.products,
    this.expirySummaries = const {},
    required this.masterDataService,
    required this.onDataChanged,
    this.isOwner = true,
    this.initialSectionIndex = 0,
    this.scannerViewBuilder,
  });

  @override
  State<LaporanKelolaTab> createState() => _LaporanKelolaTabState();
}

class _LaporanKelolaTabState extends State<LaporanKelolaTab> {
  late int _sectionIndex; // 0: Laporan, 1: Produk, 2: Sumber Saldo
  ReportPeriod _period = ReportPeriod.today;
  String _txFilter = 'all'; // all | store | jasa_saldo | kasbon_payment | cash_movement
  PeriodReportData? _periodData;

  @override
  void initState() {
    super.initState();
    _sectionIndex = widget.initialSectionIndex;
    _loadPeriodData();
  }

  @override
  void didUpdateWidget(covariant LaporanKelolaTab oldWidget) {
    super.didUpdateWidget(oldWidget);
    if (oldWidget.initialSectionIndex != widget.initialSectionIndex) {
      _sectionIndex = widget.initialSectionIndex;
    }
    _loadPeriodData();
  }

  Future<void> _loadPeriodData() async {
    final data = await widget.masterDataService.getPeriodReport(_period);
    if (mounted) setState(() => _periodData = data);
  }

  Future<void> _openManualCashSheet() async {
    final db = widget.db;
    if (db == null) return;
    final saved = await ManualCashMovementSheet.show(
      context,
      service: CashOperationsService(db),
    );
    if (saved == true) {
      await widget.onDataChanged();
      await _loadPeriodData();
    }
  }

  Future<void> _openCloseShiftSheet() async {
    final db = widget.db;
    if (db == null) return;
    final p = _periodData;
    final setting = await db.getStoreSettings();
    if (!mounted) return;
    await CloseCashShiftSheet.show(
      context,
      service: CashOperationsService(db),
      systemCashBalance: p?.cashBalance ?? widget.report.cashBalance,
      todayTurnover: p?.storeTurnover ?? widget.report.todayStoreTurnover,
      todayGrossProfit: p?.storeGrossProfit ?? 0,
      todayJasaProfit: p?.jasaSaldoProfit ?? widget.report.todayJasaSaldoProfit,
      totalActiveKasbon: p?.totalActiveKasbon ?? widget.report.totalActiveKasbon,
      storeSetting: setting,
    );
    await _loadPeriodData();
  }

  Future<void> _openStoreSettings() async {
    final db = widget.db;
    if (db == null) return;
    final saved = await StoreSettingsSheet.show(context, db: db);
    if (saved != null && mounted) {
      ScaffoldMessenger.of(context).showSnackBar(
        SnackBar(
          content: Text('Pengaturan ${saved.storeName} & printer ${saved.printerName} tersimpan.'),
        ),
      );
      await widget.onDataChanged();
    }
  }

  Future<void> _openProductForm({CatalogProduct? existing}) async {
    final saved = await showPosModalSheet<bool>(
      context: context,
      maxHeightFactor: PosModalHeights.longForm,
      builder: (_) => _ProductFormSheet(
        existing: existing,
        masterDataService: widget.masterDataService,
        scannerViewBuilder: widget.scannerViewBuilder,
      ),
    );
    if (saved == true) {
      await widget.onDataChanged();
    }
  }

  Future<void> _openRestockBatchSheet(CatalogProduct product) async {
    final saved = await showPosModalSheet<bool>(
      context: context,
      maxHeightFactor: PosModalHeights.compact,
      builder: (_) => _RestockBatchSheet(
        product: product,
        masterDataService: widget.masterDataService,
      ),
    );
    if (saved == true) {
      await widget.onDataChanged();
    }
  }

  Future<void> _confirmDeleteProduct(CatalogProduct product) async {
    final confirmed = await showDialog<bool>(
      context: context,
      builder: (ctx) => AlertDialog(
        title: const Text('Hapus Produk'),
        content: Text('Hapus ${product.name} dari Produk Katalog?'),
        actions: [
          TextButton(
            onPressed: () => Navigator.of(ctx).pop(false),
            child: const Text('Batal'),
          ),
          FilledButton(
            style: FilledButton.styleFrom(backgroundColor: PosColors.danger),
            onPressed: () => Navigator.of(ctx).pop(true),
            child: const Text('Hapus'),
          ),
        ],
      ),
    );
    if (confirmed == true) {
      try {
        await widget.masterDataService.deleteCatalogProduct(product.id);
        await widget.onDataChanged();
      } on ArgumentError catch (e) {
        if (!mounted) return;
        ScaffoldMessenger.of(context).showSnackBar(
          SnackBar(
            content: Text(e.message?.toString() ?? 'Gagal menghapus produk.'),
          ),
        );
      } catch (_) {
        if (!mounted) return;
        ScaffoldMessenger.of(context).showSnackBar(
          const SnackBar(
            content: Text('Gagal menghapus produk. Silakan coba lagi.'),
          ),
        );
      }
    }
  }

  Future<void> _openBalanceSourceForm({BalanceSource? existing}) async {
    final saved = await showDialog<bool>(
      context: context,
      builder: (_) => _BalanceSourceFormDialog(
        existing: existing,
        masterDataService: widget.masterDataService,
      ),
    );
    if (saved == true) {
      await widget.onDataChanged();
    }
  }

  @override
  Widget build(BuildContext context) {
    if (!widget.isOwner) {
      return const PosStateView(
        state: PosViewState.empty,
        emptyTitle: 'Khusus Pemilik Toko',
        emptySubtitle:
            'Laporan laba harian, HPP, dan pengelolaan master data hanya dapat diakses oleh akun Pemilik.',
        child: SizedBox.shrink(),
      );
    }

    return Column(
      children: [
        Padding(
          padding: const EdgeInsets.fromLTRB(16, 12, 16, 10),
          child: Container(
            padding: const EdgeInsets.all(4),
            decoration: BoxDecoration(
              color: PosColors.surfaceMuted,
              borderRadius: BorderRadius.circular(PosRadii.card),
              border: Border.all(color: PosColors.border),
            ),
            child: Row(
              children: [
                _sectionChip(0, 'Laporan'),
                const SizedBox(width: 4),
                _sectionChip(1, 'Produk'),
                const SizedBox(width: 4),
                _sectionChip(2, 'Sumber Saldo'),
                if (widget.db != null) ...[
                  const SizedBox(width: 4),
                  IconButton(
                    key: const Key('laporan-store-settings-button'),
                    tooltip: 'Pengaturan Toko & Printer',
                    onPressed: _openStoreSettings,
                    icon: const Icon(Icons.settings_outlined, size: 22),
                  ),
                ],
              ],
            ),
          ),
        ),
        Expanded(
          child: _sectionIndex == 0
              ? _buildReportSection(context)
              : (_sectionIndex == 1
                  ? _buildProductsSection(context)
                  : _buildBalanceSourcesSection(context)),
        ),
      ],
    );
  }

  Widget _sectionChip(int idx, String label) {
    final active = _sectionIndex == idx;
    return Expanded(
      child: ConstrainedBox(
        constraints: const BoxConstraints(minHeight: 48),
        child: ChoiceChip(
          key: Key('laporan-section-$idx'),
          label: Center(
            child: Text(label, maxLines: 1, overflow: TextOverflow.ellipsis),
          ),
          selected: active,
          selectedColor: PosColors.textPrimary,
          backgroundColor: Colors.transparent,
          side: BorderSide.none,
          showCheckmark: false,
          labelStyle: TextStyle(
            color: active ? Colors.white : PosColors.textPrimary,
            fontWeight: FontWeight.w700,
          ),
          onSelected: (_) => setState(() => _sectionIndex = idx),
        ),
      ),
    );
  }

  Widget _buildReportSection(BuildContext context) {
    final r = widget.report;
    final p = _periodData;
    final filteredTx = (p?.transactions ?? const <UnifiedTransactionRecord>[])
        .where((t) => _txFilter == 'all' || t.kind == _txFilter)
        .toList();
    final expiringCount = widget.expirySummaries.values
        .where((e) => e.status != ExpiryBadgeStatus.safe && e.status != ExpiryBadgeStatus.none)
        .length;
    final lowStockProducts = widget.products
        .where((pr) => pr.trackStock && pr.stockQty <= 5)
        .toList();
    return ListView(
      padding: const EdgeInsets.fromLTRB(16, 2, 16, 24),
      children: [
        Row(
          key: const Key('laporan-period-row'),
          children: [
            for (final item in const [
              (ReportPeriod.today, 'Hari Ini'),
              (ReportPeriod.last7Days, '7 Hari'),
              (ReportPeriod.thisMonth, 'Bulan Ini'),
            ])
              Padding(
                padding: const EdgeInsets.only(right: 6),
                child: ChoiceChip(
                  label: Text(item.$2),
                  selected: _period == item.$1,
                  onSelected: (_) {
                    setState(() => _period = item.$1);
                    _loadPeriodData();
                  },
                ),
              ),
          ],
        ),
        const SizedBox(height: 8),
        if (p != null)
          Container(
            padding: const EdgeInsets.symmetric(horizontal: 12, vertical: 8),
            margin: const EdgeInsets.only(bottom: 10),
            decoration: BoxDecoration(
              color: PosColors.primarySoft,
              borderRadius: BorderRadius.circular(PosRadii.control),
            ),
            child: Row(
              mainAxisAlignment: MainAxisAlignment.spaceBetween,
              children: [
                const Text(
                  'Estimasi Laba Kotor Toko',
                  style: TextStyle(fontSize: 12.5, fontWeight: FontWeight.w600),
                ),
                Text(
                  formatRupiah(p.storeGrossProfit),
                  style: PosTheme.tabularAmount.copyWith(color: PosColors.primary),
                ),
              ],
            ),
          ),
        if (widget.db != null) ...[
          Row(
            children: [
              Expanded(
                child: OutlinedButton.icon(
                  key: const Key('laporan-cash-movement-button'),
                  onPressed: _openManualCashSheet,
                  icon: const Icon(Icons.swap_vert_outlined, size: 18),
                  label: const Text('+ Kas Masuk/Keluar'),
                ),
              ),
              const SizedBox(width: 8),
              Expanded(
                child: FilledButton.icon(
                  key: const Key('laporan-close-shift-button'),
                  onPressed: _openCloseShiftSheet,
                  icon: const Icon(Icons.point_of_sale_outlined, size: 18),
                  label: const Text('Tutup Kas'),
                ),
              ),
            ],
          ),
          const SizedBox(height: 10),
        ],
        Row(
          children: [
            Expanded(
              child: _heroLedgerBlock(
                context,
                title: 'Omzet Kasir Toko',
                subtitle: '${r.todayStoreTxCount} transaksi hari ini',
                value: formatRupiah(r.todayStoreTurnover),
                bgColor: PosColors.primarySoft,
                accentColor: PosColors.primary,
              ),
            ),
            const SizedBox(width: 10),
            Expanded(
              child: _heroLedgerBlock(
                context,
                title: 'Laba Jasa Saldo',
                subtitle: '${r.todayJasaSaldoTxCount} transaksi hari ini',
                value: formatRupiah(r.todayJasaSaldoProfit),
                bgColor: PosColors.jasaSaldoSoft,
                accentColor: PosColors.jasaSaldoText,
              ),
            ),
          ],
        ),
        const SizedBox(height: 14),
        const Text('Posisi Kas & Piutang', style: PosTheme.sectionTitle),
        const SizedBox(height: 8),
        Container(
          decoration: BoxDecoration(
            color: PosColors.surface,
            borderRadius: BorderRadius.circular(PosRadii.card),
            border: Border.all(color: PosColors.border),
          ),
          child: Column(
            children: [
              _ledgerRow(
                context,
                'Posisi Kas Tunai (Laci)',
                formatRupiah(r.cashBalance),
                PosColors.textPrimary,
              ),
              const Divider(height: 1, color: PosColors.border),
              _ledgerRow(
                context,
                'Total Kasbon Aktif',
                formatRupiah(r.totalActiveKasbon),
                PosColors.kasbonText,
              ),
              const Divider(height: 1, color: PosColors.border),
              _ledgerRow(
                context,
                'Pelunasan Kasbon Hari Ini',
                formatRupiah(r.todayKasbonPayments),
                PosColors.primary,
              ),
            ],
          ),
        ),
        const SizedBox(height: 16),
        Text(
          'Rincian Saldo Digital (${formatRupiah(r.totalDigitalBalance)})',
          style: PosTheme.sectionTitle,
        ),
        const SizedBox(height: 8),
        if (r.balanceSources.isEmpty)
          const Text('Belum ada Sumber Saldo terdaftar.')
        else
          Container(
            decoration: BoxDecoration(
              color: PosColors.surface,
              borderRadius: BorderRadius.circular(PosRadii.card),
              border: Border.all(color: PosColors.border),
            ),
            child: Column(
              children: [
                for (var i = 0; i < r.balanceSources.length; i++) ...[
                  if (i > 0) const Divider(height: 1, color: PosColors.border),
                  _ledgerRow(
                    context,
                    r.balanceSources[i].name,
                    formatRupiah(r.balanceSources[i].balance),
                    PosColors.jasaSaldoText,
                  ),
                ],
              ],
            ),
          ),
        const SizedBox(height: 14),
        if (expiringCount > 0 || lowStockProducts.isNotEmpty) ...[
          Container(
            key: const Key('laporan-attention-panel'),
            padding: const EdgeInsets.all(12),
            decoration: BoxDecoration(
              color: PosColors.kasbonSoft,
              borderRadius: BorderRadius.circular(PosRadii.card),
              border: Border.all(color: PosColors.kasbon),
            ),
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                const Text(
                  'Perlu Perhatian (Exp & Stok Menipis)',
                  style: TextStyle(
                    fontWeight: FontWeight.w700,
                    color: PosColors.kasbonText,
                  ),
                ),
                const SizedBox(height: 4),
                Text(
                  '$expiringCount produk segera kadaluarsa • ${lowStockProducts.length} produk stok menipis',
                  style: const TextStyle(fontSize: 12.5, color: PosColors.kasbonText),
                ),
              ],
            ),
          ),
          const SizedBox(height: 12),
        ],
        if (p != null && p.topSelling.isNotEmpty) ...[
          const Text('Produk Terlaris', style: PosTheme.sectionTitle),
          const SizedBox(height: 6),
          for (final top in p.topSelling)
            Padding(
              padding: const EdgeInsets.only(bottom: 6),
              child: Row(
                mainAxisAlignment: MainAxisAlignment.spaceBetween,
                children: [
                  Expanded(
                    child: Text(
                      '${top.label} (${formatQty(top.totalQty)} ${top.unit})',
                      style: const TextStyle(fontSize: 13),
                    ),
                  ),
                  Text(
                    formatRupiah(top.totalRevenue),
                    style: PosTheme.tabularAmount.copyWith(fontSize: 13),
                  ),
                ],
              ),
            ),
          const SizedBox(height: 12),
        ],
        const Text('Daftar Transaksi', style: PosTheme.sectionTitle),
        const SizedBox(height: 6),
        SingleChildScrollView(
          scrollDirection: Axis.horizontal,
          child: Row(
            children: [
              for (final f in const [
                ('all', 'Semua'),
                ('store', 'Kasir Toko'),
                ('jasa_saldo', 'Jasa Saldo'),
                ('kasbon_payment', 'Cicilan'),
                ('cash_movement', 'Kas'),
              ])
                Padding(
                  padding: const EdgeInsets.only(right: 6),
                  child: ChoiceChip(
                    label: Text(f.$2),
                    selected: _txFilter == f.$1,
                    onSelected: (_) => setState(() => _txFilter = f.$1),
                  ),
                ),
            ],
          ),
        ),
        const SizedBox(height: 8),
        if (filteredTx.isEmpty)
          const Padding(
            padding: EdgeInsets.symmetric(vertical: 12),
            child: Text(
              'Belum ada transaksi pada periode ini.',
              style: TextStyle(color: PosColors.textSecondary),
            ),
          )
        else
          for (final tx in filteredTx)
            Container(
              margin: const EdgeInsets.only(bottom: 8),
              padding: const EdgeInsets.all(10),
              decoration: BoxDecoration(
                color: PosColors.surface,
                borderRadius: BorderRadius.circular(PosRadii.control),
                border: Border.all(color: PosColors.border),
              ),
              child: Row(
                children: [
                  Expanded(
                    child: Column(
                      crossAxisAlignment: CrossAxisAlignment.start,
                      children: [
                        Text(
                          tx.title,
                          style: const TextStyle(
                            fontWeight: FontWeight.w700,
                            fontSize: 13,
                          ),
                        ),
                        Text(
                          '${tx.subtitle} • ${tx.deviceLabel} • ${tx.syncLabel}',
                          style: const TextStyle(
                            fontSize: 11.5,
                            color: PosColors.textSecondary,
                          ),
                        ),
                      ],
                    ),
                  ),
                  Text(
                    tx.status == 'voided'
                        ? 'Dibatalkan'
                        : formatRupiah(tx.amount.abs()),
                    style: PosTheme.tabularAmount.copyWith(
                      fontSize: 13,
                      color: tx.status == 'voided'
                          ? PosColors.dangerText
                          : PosColors.textPrimary,
                    ),
                  ),
                ],
              ),
            ),
      ],
    );
  }

  Widget _heroLedgerBlock(
    BuildContext context, {
    required String title,
    required String subtitle,
    required String value,
    required Color bgColor,
    required Color accentColor,
  }) {
    return Container(
      padding: const EdgeInsets.all(14),
      decoration: BoxDecoration(
        color: bgColor,
        borderRadius: BorderRadius.circular(PosRadii.card),
        border: Border.all(color: accentColor.withAlpha(70)),
      ),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Text(
            title,
            maxLines: 1,
            overflow: TextOverflow.ellipsis,
            style: TextStyle(
              fontSize: 13,
              fontWeight: FontWeight.w700,
              color: accentColor,
            ),
          ),
          const SizedBox(height: 6),
          FittedBox(
            fit: BoxFit.scaleDown,
            alignment: Alignment.centerLeft,
            child: Text(
              value,
              style: PosTheme.totalAmount.copyWith(
                fontSize: 20,
                color: accentColor,
              ),
            ),
          ),
          const SizedBox(height: 4),
          Text(
            subtitle,
            maxLines: 1,
            overflow: TextOverflow.ellipsis,
            style: Theme.of(context).textTheme.bodyMedium,
          ),
        ],
      ),
    );
  }

  Widget _ledgerRow(
    BuildContext context,
    String label,
    String value,
    Color valueColor,
  ) {
    return Padding(
      padding: const EdgeInsets.symmetric(horizontal: 14, vertical: 14),
      child: Row(
        mainAxisAlignment: MainAxisAlignment.spaceBetween,
        children: [
          Expanded(
            child: Text(
              label,
              maxLines: 1,
              overflow: TextOverflow.ellipsis,
              style: Theme.of(context).textTheme.titleMedium,
            ),
          ),
          const SizedBox(width: 8),
          Text(
            value,
            style: PosTheme.tabularAmount.copyWith(
              fontSize: 16,
              color: valueColor,
            ),
          ),
        ],
      ),
    );
  }

  Widget _miniMetricCard(String label, String value, Color color) {
    return Container(
      padding: const EdgeInsets.symmetric(horizontal: 10, vertical: 8),
      decoration: BoxDecoration(
        color: PosColors.surface,
        borderRadius: BorderRadius.circular(PosRadii.control),
        border: Border.all(color: PosColors.border),
      ),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Text(label, style: const TextStyle(fontSize: 11, color: PosColors.textSecondary)),
          const SizedBox(height: 2),
          Text(value, style: PosTheme.tabularAmount.copyWith(fontSize: 16, color: color)),
        ],
      ),
    );
  }

  Widget _buildProductsSection(BuildContext context) {
    final expSoon = widget.expirySummaries.values
        .where((e) => e.status != ExpiryBadgeStatus.safe && e.status != ExpiryBadgeStatus.none)
        .length;
    final lowStock = widget.products
        .where((pr) => pr.trackStock && pr.stockQty <= 5)
        .length;
    return ListView(
      padding: const EdgeInsets.fromLTRB(16, 4, 16, 20),
      children: [
        Padding(
          key: const Key('kelola-produk-metrics'),
          padding: const EdgeInsets.only(bottom: 10),
          child: Row(
            children: [
              Expanded(
                child: _miniMetricCard('Total Produk', '${widget.products.length}', PosColors.textPrimary),
              ),
              const SizedBox(width: 8),
              Expanded(
                child: _miniMetricCard('Segera Exp', '$expSoon', PosColors.kasbonText),
              ),
              const SizedBox(width: 8),
              Expanded(
                child: _miniMetricCard('Stok Menipis', '$lowStock', PosColors.dangerText),
              ),
            ],
          ),
        ),
        FilledButton.icon(
          key: const Key('master-add-product'),
          onPressed: () => _openProductForm(),
          icon: const Icon(Icons.add),
          label: const Text('Tambah Produk Katalog'),
        ),
        const SizedBox(height: 12),
        if (widget.products.isEmpty)
          PosStateView(
            state: PosViewState.empty,
            emptyTitle: 'Belum ada Produk Katalog',
            emptySubtitle:
                'Tambahkan produk sembako, sayur, ikan, atau jajanan pertama.',
            emptyActionLabel: 'Tambah Produk',
            onEmptyAction: () => _openProductForm(),
            child: const SizedBox.shrink(),
          )
        else
          ...widget.products.map(
            (p) {
              final expiry = widget.expirySummaries[p.id];
              return Padding(
                padding: const EdgeInsets.only(bottom: 10),
                child: Card(
                  child: Padding(
                    padding: const EdgeInsets.all(12),
                    child: Column(
                      crossAxisAlignment: CrossAxisAlignment.stretch,
                      children: [
                        Row(
                          crossAxisAlignment: CrossAxisAlignment.start,
                          children: [
                            ProductThumbnail(
                              imagePath: p.imagePath,
                              category: p.category,
                              width: 56,
                              height: 56,
                              borderRadius: BorderRadius.circular(8),
                            ),
                            const SizedBox(width: 12),
                            Expanded(
                              child: Column(
                                crossAxisAlignment: CrossAxisAlignment.start,
                                children: [
                                  Row(
                                    mainAxisAlignment:
                                        MainAxisAlignment.spaceBetween,
                                    children: [
                                      Expanded(
                                        child: Text(
                                          p.name,
                                          maxLines: 1,
                                          overflow: TextOverflow.ellipsis,
                                          style: Theme.of(context)
                                              .textTheme
                                              .titleMedium,
                                        ),
                                      ),
                                      const SizedBox(width: 8),
                                      Text(
                                        '${formatRupiah(p.sellPrice)}/${p.unit}',
                                        style: PosTheme.tabularAmount.copyWith(
                                          fontSize: 14,
                                          color: PosColors.primary,
                                        ),
                                      ),
                                    ],
                                  ),
                                  const SizedBox(height: 4),
                                  Text(
                                    '${p.category} | ${p.trackStock ? 'Stok: ${formatQty(p.stockQty)} ${p.unit}' : 'Tanpa lacak stok'}${p.costPrice != null ? ' | HPP: ${formatRupiah(p.costPrice!)}' : ''}',
                                    style:
                                        Theme.of(context).textTheme.bodyMedium,
                                  ),
                                  const SizedBox(height: 4),
                                  Wrap(
                                    spacing: 6,
                                    runSpacing: 4,
                                    crossAxisAlignment:
                                        WrapCrossAlignment.center,
                                    children: [
                                      Text(
                                        p.barcode != null
                                            ? 'Barcode: ${p.barcode}'
                                            : 'Tanpa barcode',
                                        style: const TextStyle(
                                          fontSize: 11,
                                          color: PosColors.textSecondary,
                                        ),
                                      ),
                                      ExpiryStatusBadge(summary: expiry),
                                    ],
                                  ),
                                ],
                              ),
                            ),
                          ],
                        ),
                        const SizedBox(height: 10),
                        Wrap(
                          spacing: 8,
                          runSpacing: 8,
                          children: [
                            OutlinedButton.icon(
                              key: Key('restock-product-${p.id}'),
                              onPressed: () => _openRestockBatchSheet(p),
                              icon: const Icon(Icons.inventory_outlined, size: 17),
                              label: const Text('+ Stok & Batch'),
                            ),
                            OutlinedButton(
                              key: Key('edit-product-${p.id}'),
                              onPressed: () => _openProductForm(existing: p),
                              child: const Text('Ubah'),
                            ),
                            OutlinedButton(
                              key: Key('delete-product-${p.id}'),
                              onPressed: () => _confirmDeleteProduct(p),
                              child: const Text(
                                'Hapus',
                                style: TextStyle(color: PosColors.dangerText),
                              ),
                            ),
                          ],
                        ),
                      ],
                    ),
                  ),
                ),
              );
            },
          ),
      ],
    );
  }

  Widget _buildBalanceSourcesSection(BuildContext context) {
    final sources = widget.report.balanceSources;
    return ListView(
      padding: const EdgeInsets.fromLTRB(16, 4, 16, 20),
      children: [
        FilledButton.icon(
          key: const Key('master-add-source'),
          style: FilledButton.styleFrom(
            backgroundColor: PosColors.jasaSaldoText,
          ),
          onPressed: () => _openBalanceSourceForm(),
          icon: const Icon(Icons.add),
          label: const Text('Tambah Sumber Saldo'),
        ),
        const SizedBox(height: 12),
        if (sources.isEmpty)
          PosStateView(
            state: PosViewState.empty,
            emptyTitle: 'Belum ada Sumber Saldo',
            emptySubtitle: 'Tambahkan DANA, BRI, OVO, atau GoPay.',
            emptyActionLabel: 'Tambah Sumber Saldo',
            onEmptyAction: () => _openBalanceSourceForm(),
            child: const SizedBox.shrink(),
          )
        else
          Container(
            decoration: BoxDecoration(
              color: PosColors.surface,
              borderRadius: BorderRadius.circular(PosRadii.card),
              border: Border.all(color: PosColors.border),
            ),
            child: Column(
              children: [
                for (var i = 0; i < sources.length; i++) ...[
                  if (i > 0) const Divider(height: 1, color: PosColors.border),
                  ListTile(
                    title: Text(
                      sources[i].name,
                      style: Theme.of(context).textTheme.titleMedium,
                    ),
                    subtitle: Text(
                      formatRupiah(sources[i].balance),
                      style: PosTheme.tabularAmount.copyWith(
                        color: PosColors.jasaSaldoText,
                      ),
                    ),
                    trailing: OutlinedButton(
                      onPressed: () =>
                          _openBalanceSourceForm(existing: sources[i]),
                      child: const Text('Ubah'),
                    ),
                  ),
                ],
              ],
            ),
          ),
      ],
    );
  }
}

class _ProductFormSheet extends StatefulWidget {
  final CatalogProduct? existing;
  final MasterDataService masterDataService;
  final ScannerViewBuilder? scannerViewBuilder;

  const _ProductFormSheet({
    this.existing,
    required this.masterDataService,
    this.scannerViewBuilder,
  });

  @override
  State<_ProductFormSheet> createState() => _ProductFormSheetState();
}

class _ProductFormSheetState extends State<_ProductFormSheet> {
  late final TextEditingController _nameCtrl;
  late final TextEditingController _barcodeCtrl;
  late final TextEditingController _imageCtrl;
  late final TextEditingController _sellCtrl;
  late final TextEditingController _costCtrl;
  late final TextEditingController _stockCtrl;
  late String _category;
  late String _unit;
  late bool _trackStock;
  DateTime? _initialExpiryDate;
  bool _saving = false;
  String? _errorText;

  @override
  void initState() {
    super.initState();
    final e = widget.existing;
    _nameCtrl = TextEditingController(text: e?.name ?? '');
    _barcodeCtrl = TextEditingController(text: e?.barcode ?? '');
    _imageCtrl = TextEditingController(text: e?.imagePath ?? '');
    _sellCtrl = TextEditingController(text: e != null ? '${e.sellPrice}' : '');
    _costCtrl = TextEditingController(
      text: e?.costPrice != null ? '${e!.costPrice}' : '',
    );
    _stockCtrl = TextEditingController(
      text: e != null ? formatQty(e.stockQty) : '0',
    );
    _category = e?.category ?? PosCategories.sembako;
    _unit = e?.unit ?? PosUnits.pcs;
    _trackStock = e?.trackStock ?? false;
  }

  @override
  void dispose() {
    _nameCtrl.dispose();
    _barcodeCtrl.dispose();
    _imageCtrl.dispose();
    _sellCtrl.dispose();
    _costCtrl.dispose();
    _stockCtrl.dispose();
    super.dispose();
  }

  Future<void> _scanBarcodeIntoField() async {
    final code = await BarcodeScannerScreen.pickBarcode(
      context,
      scannerViewBuilder: widget.scannerViewBuilder,
    );
    if (code != null && code.trim().isNotEmpty && mounted) {
      setState(() {
        _barcodeCtrl.text = code.trim();
        _errorText = null;
      });
    }
  }

  Future<void> _pickInitialExpiryDate() async {
    final now = DateTime.now();
    final picked = await showDatePicker(
      context: context,
      initialDate: _initialExpiryDate ?? now.add(const Duration(days: 30)),
      firstDate: DateTime(now.year - 1),
      lastDate: DateTime(now.year + 5),
    );
    if (picked != null && mounted) {
      setState(() => _initialExpiryDate = picked);
    }
  }

  Future<void> _submit() async {
    final sellPrice = int.tryParse(_sellCtrl.text) ?? 0;
    final costPrice =
        _costCtrl.text.trim().isEmpty ? null : int.tryParse(_costCtrl.text);
    final stockQty =
        double.tryParse(_stockCtrl.text.replaceAll(',', '.')) ?? 0.0;
    setState(() {
      _saving = true;
      _errorText = null;
    });
    try {
      await widget.masterDataService.saveCatalogProduct(
        id: widget.existing?.id,
        name: _nameCtrl.text,
        barcode: _barcodeCtrl.text,
        category: _category,
        unit: _unit,
        imagePath: _imageCtrl.text,
        sellPrice: sellPrice,
        costPrice: costPrice,
        trackStock: _trackStock,
        stockQty: stockQty,
        initialExpiryDate: _initialExpiryDate,
      );
      if (!mounted) return;
      Navigator.of(context).pop(true);
    } on ArgumentError catch (e) {
      if (!mounted) return;
      setState(() {
        _errorText = e.message?.toString() ?? 'Data belum lengkap.';
        _saving = false;
      });
    } catch (_) {
      if (!mounted) return;
      setState(() {
        _errorText = 'Gagal menyimpan produk. Silakan coba lagi.';
        _saving = false;
      });
    }
  }

  @override
  Widget build(BuildContext context) {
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
            Text(
              widget.existing == null
                  ? 'Tambah Produk Katalog'
                  : 'Ubah Produk Katalog',
              style: Theme.of(context).textTheme.titleLarge,
            ),
            const SizedBox(height: 12),
            Row(
              children: [
                ProductThumbnail(
                  imagePath: _imageCtrl.text,
                  category: _category,
                  width: 56,
                  height: 56,
                  borderRadius: BorderRadius.circular(10),
                ),
                const SizedBox(width: 12),
                Expanded(
                  child: TextField(
                    key: const Key('product-form-image'),
                    controller: _imageCtrl,
                    onChanged: (_) => setState(() {}),
                    decoration: const InputDecoration(
                      labelText: 'Path Foto Produk (Opsional)',
                      hintText: 'assets/products/bawang_merah.jpg',
                    ),
                  ),
                ),
              ],
            ),
            const SizedBox(height: 10),
            TextField(
              key: const Key('product-form-name'),
              controller: _nameCtrl,
              decoration: const InputDecoration(
                labelText: 'Nama Produk',
              ),
            ),
            const SizedBox(height: 10),
            Row(
              children: [
                Expanded(
                  child: TextField(
                    key: const Key('product-form-barcode'),
                    controller: _barcodeCtrl,
                    decoration: const InputDecoration(
                      labelText: 'Barcode (Kosongkan untuk sayur/ikan)',
                    ),
                  ),
                ),
                const SizedBox(width: 8),
                OutlinedButton.icon(
                  key: const Key('product-form-scan-barcode'),
                  style: OutlinedButton.styleFrom(
                    foregroundColor: PosColors.primary,
                    side: const BorderSide(color: PosColors.primary),
                  ),
                  onPressed: _scanBarcodeIntoField,
                  icon: const Icon(Icons.qr_code_scanner, size: 20),
                  label: const Text('Scan'),
                ),
              ],
            ),
            const SizedBox(height: 10),
            const Text('Kategori', style: PosTheme.sectionTitle),
            const SizedBox(height: 6),
            Wrap(
              spacing: 8,
              runSpacing: 8,
              children: [
                PosCategories.sembako,
                PosCategories.sayuranIkan,
                PosCategories.jajanan,
              ].map((cat) {
                final active = cat == _category;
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
                    onSelected: (_) => setState(() => _category = cat),
                  ),
                );
              }).toList(),
            ),
            const SizedBox(height: 10),
            const Text('Satuan Jual', style: PosTheme.sectionTitle),
            const SizedBox(height: 6),
            Wrap(
              spacing: 8,
              runSpacing: 8,
              children: PosUnits.all.map((u) {
                final active = u == _unit;
                return ConstrainedBox(
                  constraints: const BoxConstraints(minHeight: 48),
                  child: ChoiceChip(
                    key: Key('product-unit-$u'),
                    label: Text(u),
                    selected: active,
                    selectedColor: PosColors.textPrimary,
                    showCheckmark: false,
                    labelStyle: TextStyle(
                      color: active ? Colors.white : PosColors.textPrimary,
                      fontWeight: FontWeight.w600,
                    ),
                    onSelected: (_) => setState(() => _unit = u),
                  ),
                );
              }).toList(),
            ),
            const SizedBox(height: 10),
            TextField(
              key: const Key('product-form-sell-price'),
              controller: _sellCtrl,
              keyboardType: TextInputType.number,
              inputFormatters: [FilteringTextInputFormatter.digitsOnly],
              decoration: InputDecoration(
                labelText: 'Harga Jual per $_unit (Rp)',
              ),
            ),
            const SizedBox(height: 10),
            TextField(
              controller: _costCtrl,
              keyboardType: TextInputType.number,
              inputFormatters: [FilteringTextInputFormatter.digitsOnly],
              decoration: InputDecoration(
                labelText: 'Harga Modal / HPP per $_unit (Opsional)',
              ),
            ),
            const SizedBox(height: 8),
            SwitchListTile(
              contentPadding: EdgeInsets.zero,
              title: const Text('Aktifkan pelacakan stok & kadaluarsa'),
              value: _trackStock,
              onChanged: (v) => setState(() => _trackStock = v),
            ),
            if (_trackStock) ...[
              TextField(
                key: const Key('product-form-stock'),
                controller: _stockCtrl,
                keyboardType:
                    const TextInputType.numberWithOptions(decimal: true),
                inputFormatters: [
                  FilteringTextInputFormatter.allow(RegExp(r'[0-9.,]')),
                ],
                decoration: InputDecoration(
                  labelText: 'Jumlah Stok Awal ($_unit)',
                ),
              ),
              if (widget.existing == null) ...[
                const SizedBox(height: 10),
                OutlinedButton.icon(
                  key: const Key('product-form-expiry-picker'),
                  onPressed: _pickInitialExpiryDate,
                  icon: const Icon(Icons.event_outlined, size: 18),
                  label: Text(
                    _initialExpiryDate == null
                        ? 'Pilih Tanggal Kadaluarsa Awal (Opsional)'
                        : 'Kadaluarsa Awal: ${formatShortDate(_initialExpiryDate!)}',
                  ),
                ),
              ],
              const SizedBox(height: 10),
            ],
            if (_errorText != null) ...[
              Text(
                _errorText!,
                style: const TextStyle(
                  color: PosColors.dangerText,
                  fontWeight: FontWeight.w600,
                ),
              ),
              const SizedBox(height: 8),
            ],
            FilledButton(
              key: const Key('product-form-save'),
              onPressed: _saving ? null : _submit,
              child: Text(_saving ? 'Menyimpan...' : 'Simpan Produk'),
            ),
          ],
        ),
      ),
    );
  }
}

/// Form Input Stok Kulakan berbasis Batch Kadaluarsa + daftar batch aktif urut FEFO.
class _RestockBatchSheet extends StatefulWidget {
  final CatalogProduct product;
  final MasterDataService masterDataService;

  const _RestockBatchSheet({
    required this.product,
    required this.masterDataService,
  });

  @override
  State<_RestockBatchSheet> createState() => _RestockBatchSheetState();
}

class _RestockBatchSheetState extends State<_RestockBatchSheet> {
  final _qtyCtrl = TextEditingController();
  final _noteCtrl = TextEditingController();
  DateTime? _expiresAt;
  bool _saving = false;
  String? _errorText;
  late Future<List<ProductStockBatch>> _batchesFuture;

  @override
  void initState() {
    super.initState();
    _batchesFuture =
        widget.masterDataService.getProductBatches(widget.product.id);
  }

  @override
  void dispose() {
    _qtyCtrl.dispose();
    _noteCtrl.dispose();
    super.dispose();
  }

  Future<void> _pickDate() async {
    final now = DateTime.now();
    final picked = await showDatePicker(
      context: context,
      initialDate: _expiresAt ?? now.add(const Duration(days: 30)),
      firstDate: DateTime(now.year - 1),
      lastDate: DateTime(now.year + 5),
    );
    if (picked != null && mounted) {
      setState(() => _expiresAt = picked);
    }
  }

  Future<void> _submit() async {
    final add = double.tryParse(_qtyCtrl.text.replaceAll(',', '.')) ?? 0.0;
    setState(() {
      _saving = true;
      _errorText = null;
    });
    try {
      await widget.masterDataService.restockCatalogProduct(
        productId: widget.product.id,
        addedQty: add,
        expiresAt: _expiresAt,
        note: _noteCtrl.text,
      );
      if (!mounted) return;
      Navigator.of(context).pop(true);
    } on ArgumentError catch (e) {
      if (!mounted) return;
      setState(() {
        _errorText = e.message?.toString() ?? 'Jumlah tidak valid.';
        _saving = false;
      });
    } catch (_) {
      if (!mounted) return;
      setState(() {
        _errorText = 'Gagal menambah stok batch. Silakan coba lagi.';
        _saving = false;
      });
    }
  }

  @override
  Widget build(BuildContext context) {
    final p = widget.product;
    final now = DateTime.now();
    final today = DateTime(now.year, now.month, now.day);

    return SafeArea(
      child: ConstrainedBox(
        constraints: BoxConstraints(
          maxHeight: MediaQuery.of(context).size.height * 0.88,
        ),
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
                  Expanded(
                    child: Text(
                      'Input Stok Kulakan: ${p.name}',
                      maxLines: 2,
                      overflow: TextOverflow.ellipsis,
                      style: Theme.of(context).textTheme.titleLarge,
                    ),
                  ),
                  IconButton(
                    tooltip: 'Tutup',
                    onPressed: () => Navigator.of(context).pop(false),
                    icon: const Icon(Icons.close),
                  ),
                ],
              ),
              Text(
                'Stok aktif saat ini: ${formatQty(p.stockQty)} ${p.unit} (otomatis berkurang FEFO)',
                style: Theme.of(context).textTheme.bodyMedium,
              ),
              const SizedBox(height: 12),
              TextField(
                key: const Key('restock-qty-input'),
                controller: _qtyCtrl,
                keyboardType:
                    const TextInputType.numberWithOptions(decimal: true),
                inputFormatters: [
                  FilteringTextInputFormatter.allow(RegExp(r'[0-9.,]')),
                ],
                decoration: InputDecoration(
                  labelText: 'Jumlah Stok Masuk (${p.unit})',
                  hintText: 'Contoh: 5 atau 2.5',
                ),
              ),
              const SizedBox(height: 10),
              OutlinedButton.icon(
                key: const Key('restock-expiry-picker'),
                onPressed: _pickDate,
                icon: const Icon(Icons.calendar_today_outlined, size: 18),
                label: Text(
                  _expiresAt == null
                      ? 'Pilih Tanggal Kadaluarsa Batch (Opsional)'
                      : 'Kadaluarsa: ${formatShortDate(_expiresAt!)}',
                ),
              ),
              const SizedBox(height: 8),
              Wrap(
                spacing: 8,
                runSpacing: 8,
                children: [
                  OutlinedButton(
                    onPressed: () => setState(
                      () => _expiresAt = today.add(const Duration(days: 7)),
                    ),
                    child: const Text('+7 hari'),
                  ),
                  OutlinedButton(
                    onPressed: () => setState(
                      () => _expiresAt = today.add(const Duration(days: 30)),
                    ),
                    child: const Text('+30 hari'),
                  ),
                  OutlinedButton(
                    onPressed: () => setState(
                      () => _expiresAt = today.add(const Duration(days: 90)),
                    ),
                    child: const Text('+90 hari'),
                  ),
                  OutlinedButton(
                    onPressed: () => setState(() => _expiresAt = null),
                    child: const Text('Tanpa Exp'),
                  ),
                ],
              ),
              const SizedBox(height: 10),
              TextField(
                controller: _noteCtrl,
                decoration: const InputDecoration(
                  labelText: 'Catatan Batch (Opsional)',
                  hintText: 'Misal: Kulakan Pasar Pagi',
                ),
              ),
              if (_errorText != null) ...[
                const SizedBox(height: 8),
                Text(
                  _errorText!,
                  style: const TextStyle(
                    color: PosColors.dangerText,
                    fontWeight: FontWeight.w600,
                  ),
                ),
              ],
              const SizedBox(height: 12),
              FilledButton(
                key: const Key('restock-submit-button'),
                onPressed: _saving ? null : _submit,
                child: Text(
                  _saving ? 'Menyimpan...' : 'Simpan Batch Stok Kulakan',
                ),
              ),
              const SizedBox(height: 16),
              const Text(
                'Daftar Batch Aktif (Urut FEFO)',
                style: PosTheme.sectionTitle,
              ),
              const SizedBox(height: 8),
              FutureBuilder<List<ProductStockBatch>>(
                future: _batchesFuture,
                builder: (context, snapshot) {
                  if (snapshot.connectionState == ConnectionState.waiting) {
                    return const Padding(
                      padding: EdgeInsets.symmetric(vertical: 12),
                      child: Center(child: CircularProgressIndicator()),
                    );
                  }
                  final batches = snapshot.data ?? const [];
                  if (batches.isEmpty) {
                    return Text(
                      'Belum ada batch stok aktif untuk produk ini.',
                      style: Theme.of(context).textTheme.bodyMedium,
                    );
                  }
                  return Container(
                    decoration: BoxDecoration(
                      color: PosColors.canvas,
                      borderRadius: BorderRadius.circular(PosRadii.card),
                      border: Border.all(color: PosColors.border),
                    ),
                    child: Column(
                      children: [
                        for (var i = 0; i < batches.length; i++) ...[
                          if (i > 0)
                            const Divider(height: 1, color: PosColors.border),
                          Padding(
                            padding: const EdgeInsets.symmetric(
                              horizontal: 12,
                              vertical: 10,
                            ),
                            child: Row(
                              children: [
                                Expanded(
                                  child: Column(
                                    crossAxisAlignment:
                                        CrossAxisAlignment.start,
                                    children: [
                                      Text(
                                        batches[i].expiresAt != null
                                            ? 'Exp: ${formatShortDate(batches[i].expiresAt!)}'
                                            : 'Tanpa tanggal kadaluarsa',
                                        style: Theme.of(context)
                                            .textTheme
                                            .titleMedium,
                                      ),
                                      if (batches[i].note != null)
                                        Text(
                                          batches[i].note!,
                                          style: Theme.of(context)
                                              .textTheme
                                              .bodyMedium,
                                        ),
                                    ],
                                  ),
                                ),
                                const SizedBox(width: 8),
                                Column(
                                  crossAxisAlignment: CrossAxisAlignment.end,
                                  children: [
                                    Text(
                                      '${formatQty(batches[i].qtyRemaining)} ${p.unit}',
                                      style: PosTheme.tabularAmount.copyWith(
                                        fontSize: 15,
                                        color: PosColors.primary,
                                      ),
                                    ),
                                    if (batches[i].expiresAt != null)
                                      ExpiryStatusBadge(
                                        compact: true,
                                        summary: ProductExpirySummary(
                                          productId: p.id,
                                          nearestExpiry: batches[i].expiresAt,
                                          status: classifyExpiryStatus(
                                            batches[i].expiresAt,
                                          ),
                                          activeBatchCount: 1,
                                          totalBatchQty:
                                              batches[i].qtyRemaining,
                                        ),
                                      ),
                                  ],
                                ),
                              ],
                            ),
                          ),
                        ],
                      ],
                    ),
                  );
                },
              ),
            ],
          ),
        ),
      ),
    );
  }
}

class _BalanceSourceFormDialog extends StatefulWidget {
  final BalanceSource? existing;
  final MasterDataService masterDataService;

  const _BalanceSourceFormDialog({
    this.existing,
    required this.masterDataService,
  });

  @override
  State<_BalanceSourceFormDialog> createState() =>
      _BalanceSourceFormDialogState();
}

class _BalanceSourceFormDialogState extends State<_BalanceSourceFormDialog> {
  late final TextEditingController _nameCtrl;
  late final TextEditingController _balCtrl;
  bool _saving = false;
  String? _errorText;

  @override
  void initState() {
    super.initState();
    _nameCtrl = TextEditingController(text: widget.existing?.name ?? '');
    _balCtrl = TextEditingController(
      text: widget.existing != null ? '${widget.existing!.balance}' : '0',
    );
  }

  @override
  void dispose() {
    _nameCtrl.dispose();
    _balCtrl.dispose();
    super.dispose();
  }

  Future<void> _submit() async {
    final bal = int.tryParse(_balCtrl.text) ?? 0;
    setState(() {
      _saving = true;
      _errorText = null;
    });
    try {
      await widget.masterDataService.saveBalanceSource(
        id: widget.existing?.id,
        name: _nameCtrl.text,
        balance: bal,
      );
      if (!mounted) return;
      Navigator.of(context).pop(true);
    } on ArgumentError catch (e) {
      if (!mounted) return;
      setState(() {
        _errorText = e.message?.toString() ?? 'Data tidak valid.';
        _saving = false;
      });
    } catch (_) {
      if (!mounted) return;
      setState(() {
        _errorText = 'Gagal menyimpan Sumber Saldo. Silakan coba lagi.';
        _saving = false;
      });
    }
  }

  @override
  Widget build(BuildContext context) {
    return AlertDialog(
      title: Text(
        widget.existing == null ? 'Tambah Sumber Saldo' : 'Ubah Sumber Saldo',
      ),
      content: Column(
        mainAxisSize: MainAxisSize.min,
        children: [
          TextField(
            controller: _nameCtrl,
            decoration: const InputDecoration(
              labelText: 'Nama (misal DANA, BRI, OVO)',
            ),
          ),
          const SizedBox(height: 10),
          TextField(
            controller: _balCtrl,
            keyboardType: TextInputType.number,
            inputFormatters: [FilteringTextInputFormatter.digitsOnly],
            decoration: const InputDecoration(
              labelText: 'Saldo Saat Ini (Rp)',
            ),
          ),
          if (_errorText != null) ...[
            const SizedBox(height: 8),
            Text(
              _errorText!,
              style: const TextStyle(color: PosColors.dangerText),
            ),
          ],
        ],
      ),
      actions: [
        TextButton(
          onPressed: _saving ? null : () => Navigator.of(context).pop(false),
          child: const Text('Batal'),
        ),
        FilledButton(
          onPressed: _saving ? null : _submit,
          child: Text(_saving ? 'Menyimpan...' : 'Simpan'),
        ),
      ],
    );
  }
}
