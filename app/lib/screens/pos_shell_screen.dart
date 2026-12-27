import 'package:flutter/material.dart';
import '../data/app_database.dart';
import '../domain/barcode_scan_service.dart';
import '../domain/jasa_saldo_service.dart';
import '../domain/kasbon_service.dart';
import '../domain/master_data_service.dart';
import '../domain/store_checkout_service.dart';
import '../state/connection_controller.dart';
import '../theme/pos_theme.dart';
import '../widgets/checkout_sheet.dart';
import '../widgets/connection_banner.dart';
import '../widgets/fractional_qty_sheet.dart';
import '../widgets/jasa_saldo_tab.dart';
import '../widgets/kasbon_tab.dart';
import '../widgets/laporan_kelola_tab.dart';
import '../widgets/open_price_sheet.dart';
import '../widgets/pos_operational_widgets.dart';
import '../widgets/pos_state_view.dart';
import '../widgets/product_thumbnail.dart';
import '../widgets/receipt_preview_sheet.dart';
import 'barcode_scanner_screen.dart';

class PosShellScreen extends StatefulWidget {
  final AppDatabase database;
  final ConnectionController connectionController;
  final bool isOwner;

  const PosShellScreen({
    super.key,
    required this.database,
    required this.connectionController,
    this.isOwner = true,
  });

  @override
  State<PosShellScreen> createState() => _PosShellScreenState();
}

class _PosShellScreenState extends State<PosShellScreen> {
  static const _tabTitles = [
    'Kasir Toko',
    'Jasa Saldo',
    'Kasbon',
    'Laporan/Kelola',
  ];

  static const _tabIcons = [
    Icons.storefront_rounded,
    Icons.account_balance_wallet_rounded,
    Icons.receipt_long_rounded,
    Icons.bar_chart_rounded,
  ];

  static const _tabAccents = [
    PosColors.primary,
    PosColors.jasaSaldoText,
    PosColors.kasbonText,
    PosColors.textPrimary,
  ];

  int _selectedIndex = 0;
  int _storeSubTab = 0;
  int _laporanInitialSection = 0;
  bool _cartExpanded = false;
  PosViewState _viewState = PosViewState.loading;
  String _selectedCategory = PosCategories.all;
  String _searchQuery = '';
  final TextEditingController _searchController = TextEditingController();

  List<CatalogProduct> _products = const [];
  Map<String, ProductExpirySummary> _expirySummaries = const {};
  List<StoreTransaction> _todayStoreTxs = const [];
  List<BalanceServiceTransaction> _todayJasaTxs = const [];
  Map<String, String> _txItemSummary = const {};
  Map<String, Set<String>> _txCategories = const {};
  Map<String, String> _txCustomerNames = const {};
  List<Customer> _customers = const [];
  List<CustomerKasbonSummary> _kasbonSummaries = const [];
  DailyReportSummary _dailyReport = const DailyReportSummary(
    todayStoreTurnover: 0,
    todayStoreTxCount: 0,
    todayJasaSaldoProfit: 0,
    todayJasaSaldoTxCount: 0,
    cashBalance: 0,
    balanceSources: [],
    totalActiveKasbon: 0,
  );
  final List<CartItem> _cart = [];

  late final StoreCheckoutService _checkoutService;
  late final BarcodeScanService _scanService;
  late final JasaSaldoService _jasaSaldoService;
  late final KasbonService _kasbonService;
  late final MasterDataService _masterDataService;

  @override
  void initState() {
    super.initState();
    _checkoutService = StoreCheckoutService(widget.database);
    _scanService = BarcodeScanService(widget.database);
    _jasaSaldoService = JasaSaldoService(widget.database);
    _kasbonService = KasbonService(widget.database);
    _masterDataService = MasterDataService(widget.database);
    _loadWorkspaceData();
  }

  @override
  void dispose() {
    _searchController.dispose();
    super.dispose();
  }

  Future<void> _loadWorkspaceData() async {
    setState(() => _viewState = PosViewState.loading);
    try {
      await widget.database.seedDemoDataIfEmpty();
      final products = await widget.database.getAllProducts();
      final todayStore = await widget.database.getTodayStoreTransactions();
      final todayJasa =
          await widget.database.getTodayBalanceServiceTransactions();
      final expirySummaries =
          await _masterDataService.getProductExpirySummaries();
      final customers = await widget.database.getAllCustomers();
      final kasbonSummaries = await _kasbonService.getCustomerSummaries();
      final report = await _masterDataService.getDailyReport();

      final productCategoryById = {for (final p in products) p.id: p.category};
      final customerNameById = {for (final c in customers) c.id: c.name};
      final itemSummaryMap = <String, String>{};
      final categoryMap = <String, Set<String>>{};
      final txCustomerMap = <String, String>{};

      for (final tx in todayStore) {
        final items = await widget.database.getStoreTransactionItems(tx.id);
        if (items.isNotEmpty) {
          itemSummaryMap[tx.id] = items
              .map((i) => '${i.label} (${formatQty(i.qty)} ${i.unit})')
              .join(', ');
          categoryMap[tx.id] = items
              .map((i) => productCategoryById[i.productId] ?? PosCategories.all)
              .toSet();
        }
        if (tx.customerId != null && customerNameById.containsKey(tx.customerId)) {
          txCustomerMap[tx.id] = customerNameById[tx.customerId]!;
        }
      }

      if (!mounted) return;
      setState(() {
        _products = products;
        _expirySummaries = expirySummaries;
        _todayStoreTxs = todayStore;
        _todayJasaTxs = todayJasa;
        _txItemSummary = itemSummaryMap;
        _txCategories = categoryMap;
        _txCustomerNames = txCustomerMap;
        _customers = customers;
        _kasbonSummaries = kasbonSummaries;
        _dailyReport = report;
        _viewState = PosViewState.ready;
      });
    } catch (_) {
      if (!mounted) return;
      setState(() => _viewState = PosViewState.error);
    }
  }

  Future<T?> _showPosBottomSheet<T>(
    Widget child, {
    double maxHeightFactor = PosModalHeights.compact,
  }) {
    return showPosModalSheet<T>(
      context: context,
      maxHeightFactor: maxHeightFactor,
      builder: (_) => child,
    );
  }

  bool _addCatalogToCart(
    CatalogProduct product, {
    double qtyDelta = 1.0,
    bool showSnackBar = true,
  }) {
    final currentQty = _cartQtyForProduct(product.id);
    if (product.trackStock && currentQty + qtyDelta > product.stockQty + 1e-6) {
      if (showSnackBar) {
        ScaffoldMessenger.of(context).showSnackBar(
          SnackBar(
            content: Text(
              'Stok ${product.name} tersisa ${formatQty(product.stockQty)} ${product.unit}.',
            ),
          ),
        );
      }
      return false;
    }

    setState(() {
      final idx = _cart.indexWhere(
        (c) => c.type == CartItemType.catalog && c.productId == product.id,
      );
      if (idx >= 0) {
        _cart[idx] = _cart[idx].copyWith(qty: _cart[idx].qty + qtyDelta);
      } else {
        _cart.add(
          CartItem(
            key: 'cat-${product.id}',
            type: CartItemType.catalog,
            productId: product.id,
            label: product.name,
            category: product.category,
            unit: product.unit,
            unitPrice: product.sellPrice,
            qty: qtyDelta,
          ),
        );
      }
    });
    return true;
  }

  void _updateCartItemQty(String key, double delta) {
    final idx = _cart.indexWhere((c) => c.key == key);
    if (idx < 0) return;
    final item = _cart[idx];
    final nextQty = item.qty + delta;
    if (nextQty <= 1e-6) {
      setState(() {
        _cart.removeAt(idx);
        if (_cart.isEmpty) _cartExpanded = false;
      });
      return;
    }
    if (delta > 0 &&
        item.type == CartItemType.catalog &&
        item.productId != null) {
      final match = _products.where((p) => p.id == item.productId);
      if (match.isNotEmpty &&
          match.first.trackStock &&
          nextQty > match.first.stockQty + 1e-6) {
        ScaffoldMessenger.of(context).showSnackBar(
          SnackBar(
            content: Text(
              'Stok ${match.first.name} tersisa ${formatQty(match.first.stockQty)} ${match.first.unit}.',
            ),
          ),
        );
        return;
      }
    }
    setState(() => _cart[idx] = item.copyWith(qty: nextQty));
  }

  Future<void> _handleProductTileTap(CatalogProduct product) async {
    if (PosUnits.supportsFractional(product.unit)) {
      final selectedQty = await _showPosBottomSheet<double>(
        FractionalQtySheet(
          product: product,
          qtyAlreadyInCart: _cartQtyForProduct(product.id),
        ),
      );
      if (selectedQty != null && selectedQty > 0 && mounted) {
        _addCatalogToCart(product, qtyDelta: selectedQty);
      }
      return;
    }
    _addCatalogToCart(product);
  }

  Future<void> _openNominalBebasSheet() async {
    final item = await _showPosBottomSheet<CartItem>(const OpenPriceSheet());
    if (item != null && mounted) {
      setState(() => _cart.add(item));
    }
  }

  Future<void> _openCheckoutSheet() async {
    if (_cart.isEmpty) return;
    final result = await _showPosBottomSheet<CheckoutResult>(
      CheckoutSheet(
        items: List<CartItem>.from(_cart),
        balanceSources: _dailyReport.balanceSources,
        customers: _customers,
        checkoutService: _checkoutService,
        kasbonService: _kasbonService,
      ),
      maxHeightFactor: PosModalHeights.longForm,
    );
    if (result != null && mounted) {
      setState(() {
        _cart.clear();
        _cartExpanded = false;
      });
      await _loadWorkspaceData();
    }
  }

  Future<void> _openBarcodeScanner() async {
    await Navigator.of(context).push<void>(
      MaterialPageRoute(
        builder: (_) => BarcodeScannerScreen(
          scanService: _scanService,
          onProductAdded: (prod) {
            setState(() {
              _selectedIndex = 0;
              _storeSubTab = 0;
            });
            return _addCatalogToCart(prod, showSnackBar: false);
          },
          onProductRegistered: (created) {
            setState(() => _products = [..._products, created]);
            _loadWorkspaceData();
          },
        ),
      ),
    );
  }

  double _cartQtyForProduct(String productId) {
    final idx = _cart.indexWhere(
      (c) => c.type == CartItemType.catalog && c.productId == productId,
    );
    return idx >= 0 ? _cart[idx].qty : 0.0;
  }

  @override
  Widget build(BuildContext context) {
    final activeAccent = _tabAccents[_selectedIndex];
    return Scaffold(
      appBar: AppBar(
        toolbarHeight: 64,
        titleSpacing: 16,
        title: Row(
          children: [
            Container(
              width: 36,
              height: 36,
              decoration: BoxDecoration(
                color: activeAccent.withValues(alpha: 0.12),
                borderRadius: BorderRadius.circular(12),
              ),
              child: Icon(
                _tabIcons[_selectedIndex],
                size: 20,
                color: activeAccent,
              ),
            ),
            const SizedBox(width: 10),
            Expanded(
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                mainAxisSize: MainAxisSize.min,
                children: [
                  Text(
                    _tabTitles[_selectedIndex],
                    maxLines: 1,
                    overflow: TextOverflow.ellipsis,
                    style: Theme.of(context).textTheme.titleLarge,
                  ),
                  const Text(
                    'Toko Syifa',
                    style: TextStyle(
                      fontSize: 12,
                      fontWeight: FontWeight.w500,
                      color: PosColors.textSecondary,
                    ),
                  ),
                ],
              ),
            ),
          ],
        ),
        actions: [
          if (_selectedIndex == 0)
            IconButton(
              key: const Key('header-scan-button'),
              tooltip: 'Scan Barcode',
              onPressed: _openBarcodeScanner,
              icon: const Icon(
                Icons.qr_code_scanner_rounded,
                color: PosColors.primary,
              ),
            ),
          Padding(
            padding: const EdgeInsets.only(right: 12),
            child: ConnectionBanner(controller: widget.connectionController),
          ),
        ],
        bottom: PreferredSize(
          preferredSize: const Size.fromHeight(3),
          child: Container(
            height: 3,
            color: activeAccent,
          ),
        ),
      ),
      body: PosStateView(
        state: _viewState,
        onRetry: _loadWorkspaceData,
        child: _buildCurrentTab(),
      ),
      bottomNavigationBar: SafeArea(
        child: Container(
          decoration: const BoxDecoration(
            color: PosColors.surface,
            border: Border(top: BorderSide(color: PosColors.border)),
            boxShadow: PosShadows.subtle,
          ),
          padding: const EdgeInsets.symmetric(horizontal: 8, vertical: 6),
          child: Row(
            children: [
              _NavItem(
                label: 'Kasir Toko',
                icon: Icons.storefront_rounded,
                selected: _selectedIndex == 0,
                accentColor: PosColors.primary,
                onTap: () => setState(() => _selectedIndex = 0),
              ),
              _NavItem(
                label: 'Jasa Saldo',
                icon: Icons.account_balance_wallet_rounded,
                selected: _selectedIndex == 1,
                accentColor: PosColors.jasaSaldoText,
                onTap: () => setState(() => _selectedIndex = 1),
              ),
              Padding(
                padding: const EdgeInsets.symmetric(horizontal: 6),
                child: Semantics(
                  button: true,
                  label: 'Scan Barcode',
                  child: FilledButton(
                    key: const Key('nav-scan-button'),
                    style: FilledButton.styleFrom(
                      minimumSize: const Size(58, 48),
                      padding: const EdgeInsets.symmetric(horizontal: 14),
                      backgroundColor: PosColors.primary,
                      shape: RoundedRectangleBorder(
                        borderRadius: BorderRadius.circular(18),
                      ),
                    ),
                    onPressed: _openBarcodeScanner,
                    child: const Icon(Icons.qr_code_scanner_rounded, size: 24),
                  ),
                ),
              ),
              _NavItem(
                label: 'Kasbon',
                icon: Icons.receipt_long_rounded,
                selected: _selectedIndex == 2,
                accentColor: PosColors.kasbonText,
                onTap: () => setState(() => _selectedIndex = 2),
              ),
              _NavItem(
                label: 'Laporan',
                icon: Icons.bar_chart_rounded,
                selected: _selectedIndex == 3,
                accentColor: PosColors.textPrimary,
                onTap: () => setState(() => _selectedIndex = 3),
              ),
            ],
          ),
        ),
      ),
    );
  }

  Widget _buildCurrentTab() {
    switch (_selectedIndex) {
      case 0:
        return _buildKasirTokoTab();
      case 1:
        return JasaSaldoTab(
          balanceSources: _dailyReport.balanceSources,
          customers: _customers,
          cashBalance: _dailyReport.cashBalance,
          jasaSaldoService: _jasaSaldoService,
          kasbonService: _kasbonService,
          todayTransactions: _todayJasaTxs,
          onOpenManageSources: () => setState(() {
            _laporanInitialSection = 2;
            _selectedIndex = 3;
          }),
          onVoidTransaction: (tx, reason) async {
            await _jasaSaldoService.voidBalanceServiceTransaction(
              txId: tx.id,
              reason: reason,
            );
            await _loadWorkspaceData();
          },
          onTransactionSaved: _loadWorkspaceData,
        );
      case 2:
        return KasbonTab(
          summaries: _kasbonSummaries,
          totalActiveKasbon: _dailyReport.totalActiveKasbon,
          balanceSources: _dailyReport.balanceSources,
          kasbonService: _kasbonService,
          onUpdated: _loadWorkspaceData,
        );
      default:
        return LaporanKelolaTab(
          db: widget.database,
          initialSectionIndex: _laporanInitialSection,
          report: _dailyReport,
          products: _products,
          expirySummaries: _expirySummaries,
          masterDataService: _masterDataService,
          onDataChanged: _loadWorkspaceData,
          isOwner: widget.isOwner,
        );
    }
  }

  Widget _buildStoreSubTabBar() {
    return Padding(
      key: const Key('kasir-subtab-row'),
      padding: const EdgeInsets.fromLTRB(16, 10, 16, 6),
      child: Row(
        children: [
          Expanded(
            child: ChoiceChip(
              key: const Key('kasir-subtab-catalog'),
              avatar: Icon(
                Icons.grid_view_rounded,
                size: 16,
                color: _storeSubTab == 0 ? Colors.white : PosColors.textSecondary,
              ),
              label: const Text('Katalog'),
              selected: _storeSubTab == 0,
              selectedColor: PosColors.primary,
              backgroundColor: PosColors.surface,
              showCheckmark: false,
              labelStyle: TextStyle(
                color: _storeSubTab == 0 ? Colors.white : PosColors.textPrimary,
                fontWeight: FontWeight.w700,
              ),
              onSelected: (_) => setState(() => _storeSubTab = 0),
            ),
          ),
          const SizedBox(width: 8),
          Expanded(
            child: ChoiceChip(
              key: const Key('kasir-subtab-history'),
              avatar: Icon(
                Icons.history_rounded,
                size: 16,
                color: _storeSubTab == 1 ? Colors.white : PosColors.textSecondary,
              ),
              label: Text('Riwayat (${_todayStoreTxs.length})'),
              selected: _storeSubTab == 1,
              selectedColor: PosColors.primary,
              backgroundColor: PosColors.surface,
              showCheckmark: false,
              labelStyle: TextStyle(
                color: _storeSubTab == 1 ? Colors.white : PosColors.textPrimary,
                fontWeight: FontWeight.w700,
              ),
              onSelected: (_) => setState(() => _storeSubTab = 1),
            ),
          ),
        ],
      ),
    );
  }

  Widget _buildCollapsibleCartDrawer(int cartTotal, int cartLines) {
    final hasCart = _cart.isNotEmpty;
    return AnimatedSlide(
      key: const Key('cart-slide-tween'),
      offset: hasCart ? Offset.zero : const Offset(0, 1.15),
      duration: const Duration(milliseconds: 280),
      curve: Curves.easeOutCubic,
      child: AnimatedOpacity(
        opacity: hasCart ? 1.0 : 0.0,
        duration: const Duration(milliseconds: 220),
        child: hasCart
            ? Container(
                key: const Key('cart-collapsible-drawer'),
                decoration: const BoxDecoration(
                  color: PosColors.surface,
                  borderRadius: BorderRadius.vertical(
                    top: Radius.circular(PosRadii.sheet),
                  ),
                  border: Border(
                    top: BorderSide(color: PosColors.primary, width: 1.5),
                  ),
                  boxShadow: PosShadows.floating,
                ),
                child: Column(
                  mainAxisSize: MainAxisSize.min,
                  children: [
                    AnimatedSize(
                      duration: const Duration(milliseconds: 240),
                      curve: Curves.easeOutCubic,
                      child: _cartExpanded
                          ? Container(
                              key: const Key('cart-expanded-items'),
                              constraints: const BoxConstraints(maxHeight: 220),
                              padding: const EdgeInsets.fromLTRB(16, 12, 16, 4),
                              decoration: const BoxDecoration(
                                border: Border(
                                  bottom: BorderSide(color: PosColors.border),
                                ),
                              ),
                              child: Column(
                                mainAxisSize: MainAxisSize.min,
                                children: [
                                  Row(
                                    mainAxisAlignment:
                                        MainAxisAlignment.spaceBetween,
                                    children: [
                                      Row(
                                        children: [
                                          const Icon(
                                            Icons.shopping_bag_outlined,
                                            size: 17,
                                            color: PosColors.primary,
                                          ),
                                          const SizedBox(width: 6),
                                          Text(
                                            'Rincian Keranjang ($cartLines)',
                                            style: PosTheme.sectionTitle,
                                          ),
                                        ],
                                      ),
                                      TextButton(
                                        key: const Key('cart-clear-button'),
                                        onPressed: () => setState(() {
                                          _cart.clear();
                                          _cartExpanded = false;
                                        }),
                                        child: const Text(
                                          'Kosongkan',
                                          style: TextStyle(
                                            color: PosColors.dangerText,
                                            fontSize: 12.5,
                                          ),
                                        ),
                                      ),
                                    ],
                                  ),
                                  Flexible(
                                    child: ListView.separated(
                                      shrinkWrap: true,
                                      itemCount: _cart.length,
                                      separatorBuilder: (_, __) =>
                                          const Divider(
                                        height: 12,
                                        color: PosColors.border,
                                      ),
                                      itemBuilder: (_, idx) {
                                        final item = _cart[idx];
                                        final step = PosUnits.supportsFractional(
                                          item.unit,
                                        )
                                            ? 0.25
                                            : 1.0;
                                        return Row(
                                          children: [
                                            Expanded(
                                              child: Column(
                                                crossAxisAlignment:
                                                    CrossAxisAlignment.start,
                                                children: [
                                                  Text(
                                                    item.label,
                                                    maxLines: 1,
                                                    overflow:
                                                        TextOverflow.ellipsis,
                                                    style: const TextStyle(
                                                      fontWeight:
                                                          FontWeight.w700,
                                                      fontSize: 13.5,
                                                    ),
                                                  ),
                                                  Text(
                                                    '${formatQty(item.qty)} ${item.unit} • ${formatRupiah(item.subtotal)}',
                                                    style: const TextStyle(
                                                      fontSize: 12,
                                                      color: PosColors
                                                          .textSecondary,
                                                    ),
                                                  ),
                                                ],
                                              ),
                                            ),
                                            const SizedBox(width: 8),
                                            PosCircularStepper(
                                              decrementKey: Key(
                                                'cart-dec-${item.key}',
                                              ),
                                              incrementKey: Key(
                                                'cart-inc-${item.key}',
                                              ),
                                              qtyLabel: formatQty(item.qty),
                                              onDecrement: () =>
                                                  _updateCartItemQty(
                                                item.key,
                                                -step,
                                              ),
                                              onIncrement: () =>
                                                  _updateCartItemQty(
                                                item.key,
                                                step,
                                              ),
                                            ),
                                          ],
                                        );
                                      },
                                    ),
                                  ),
                                ],
                              ),
                            )
                          : const SizedBox.shrink(),
                    ),
                    Padding(
                      padding: const EdgeInsets.fromLTRB(16, 10, 16, 12),
                      child: Row(
                        children: [
                          Expanded(
                            child: InkWell(
                              key: const Key('cart-detail-trigger'),
                              borderRadius:
                                  BorderRadius.circular(PosRadii.control),
                              onTap: () => setState(
                                () => _cartExpanded = !_cartExpanded,
                              ),
                              child: Padding(
                                padding:
                                    const EdgeInsets.symmetric(vertical: 2),
                                child: Column(
                                  crossAxisAlignment: CrossAxisAlignment.start,
                                  children: [
                                    Row(
                                      children: [
                                        Text(
                                          '$cartLines item di keranjang',
                                          style: Theme.of(context)
                                              .textTheme
                                              .bodyMedium,
                                        ),
                                        const SizedBox(width: 4),
                                        Icon(
                                          _cartExpanded
                                              ? Icons.keyboard_arrow_down_rounded
                                              : Icons.keyboard_arrow_up_rounded,
                                          size: 18,
                                          color: PosColors.primary,
                                        ),
                                      ],
                                    ),
                                    Text(
                                      formatRupiah(cartTotal),
                                      style: PosTheme.totalAmount,
                                    ),
                                  ],
                                ),
                              ),
                            ),
                          ),
                          const SizedBox(width: 12),
                          FilledButton.icon(
                            key: const Key('cart-pay-button'),
                            style: FilledButton.styleFrom(
                              minimumSize: const Size(122, 50),
                            ),
                            onPressed: _openCheckoutSheet,
                            icon: const Icon(Icons.payments_outlined, size: 18),
                            label: const Text('Bayar'),
                          ),
                        ],
                      ),
                    ),
                  ],
                ),
              )
            : const SizedBox.shrink(),
      ),
    );
  }

  Widget _buildKasirTokoTab() {
    if (_storeSubTab == 1) {
      return Column(
        children: [
          _buildStoreSubTabBar(),
          Expanded(
            child: StoreTodayHistoryView(
              transactions: _todayStoreTxs,
              txItemSummary: _txItemSummary,
              txCategories: _txCategories,
              txCustomerNames: _txCustomerNames,
              onOpenReceipt: (tx) async {
                final items =
                    await widget.database.getStoreTransactionItems(tx.id);
                final setting = await widget.database.getStoreSettings();
                if (!mounted) return;
                await ReceiptPreviewSheet.show(
                  context,
                  data: ThermalReceiptData(
                    transactionId: tx.id,
                    createdAt: tx.createdAt,
                    paymentMethodLabel: tx.paymentMethod == 'cash'
                        ? 'Tunai'
                        : (tx.paymentMethod == 'transfer'
                            ? 'Transfer / QRIS'
                            : 'Kasbon'),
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
                    subtotalAmount: tx.subtotalAmount > 0
                        ? tx.subtotalAmount
                        : tx.totalAmount,
                    discountAmount: tx.discountAmount,
                    totalAmount: tx.totalAmount,
                    paidAmount: tx.paidAmount,
                    changeAmount: tx.changeAmount,
                  ).applyStoreSetting(setting),
                );
              },
              onVoid: (tx, reason) async {
                await _checkoutService.voidStoreTransaction(
                  txId: tx.id,
                  reason: reason,
                );
                await _loadWorkspaceData();
              },
            ),
          ),
        ],
      );
    }
    if (_products.isEmpty) {
      return PosStateView(
        state: PosViewState.empty,
        emptyTitle: 'Katalog produk masih kosong',
        emptySubtitle:
            'Muat data contoh Toko Syifa untuk mulai menguji alur kasir.',
        emptyActionLabel: 'Muat Data Contoh',
        onEmptyAction: _loadWorkspaceData,
        child: const SizedBox.shrink(),
      );
    }

    final normalizedQuery = _searchQuery.trim().toLowerCase();
    final filtered = _products.where((p) {
      final matchesCategory = _selectedCategory == PosCategories.all ||
          p.category == _selectedCategory;
      if (!matchesCategory) return false;
      if (normalizedQuery.isEmpty) return true;
      final inName = p.name.toLowerCase().contains(normalizedQuery);
      final inBarcode =
          (p.barcode ?? '').toLowerCase().contains(normalizedQuery);
      return inName || inBarcode;
    }).toList();

    final cartTotal = _checkoutService.calculateTotal(_cart);
    final cartLines = _cart.length;

    return Column(
      children: [
        _buildStoreSubTabBar(),
        Container(
          color: PosColors.surface,
          padding: const EdgeInsets.fromLTRB(16, 10, 16, 10),
          child: Column(
            children: [
              Row(
                children: [
                  Expanded(
                    child: TextField(
                      key: const Key('kasir-search-input'),
                      controller: _searchController,
                      onChanged: (value) =>
                          setState(() => _searchQuery = value),
                      decoration: InputDecoration(
                        hintText: 'Cari produk atau barcode...',
                        filled: true,
                        fillColor: PosColors.surfaceMuted,
                        prefixIcon: const Icon(
                          Icons.search_rounded,
                          size: 20,
                          color: PosColors.textSecondary,
                        ),
                        suffixIcon: _searchQuery.isNotEmpty
                            ? IconButton(
                                key: const Key('kasir-search-clear'),
                                tooltip: 'Hapus pencarian',
                                onPressed: () {
                                  _searchController.clear();
                                  setState(() => _searchQuery = '');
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
                          vertical: 12,
                        ),
                      ),
                    ),
                  ),
                  const SizedBox(width: 8),
                  OutlinedButton.icon(
                    key: const Key('open-price-button'),
                    style: OutlinedButton.styleFrom(
                      padding: const EdgeInsets.symmetric(horizontal: 12),
                      foregroundColor: PosColors.primary,
                      side: const BorderSide(color: PosColors.primary),
                    ),
                    onPressed: _openNominalBebasSheet,
                    icon: const Icon(Icons.add_circle_outline_rounded, size: 18),
                    label: const Text('Nominal Bebas'),
                  ),
                ],
              ),
              const SizedBox(height: 8),
              SizedBox(
                height: 46,
                child: ListView.separated(
                  scrollDirection: Axis.horizontal,
                  itemCount: PosCategories.catalogFilters.length,
                  separatorBuilder: (_, __) => const SizedBox(width: 8),
                  itemBuilder: (_, idx) {
                    final cat = PosCategories.catalogFilters[idx];
                    final active = cat == _selectedCategory;
                    return ChoiceChip(
                      avatar: Icon(
                        PosCategories.iconFor(cat),
                        size: 16,
                        color: active ? Colors.white : PosColors.textSecondary,
                      ),
                      label: Text(cat),
                      selected: active,
                      selectedColor: PosColors.primary,
                      backgroundColor: PosColors.canvas,
                      showCheckmark: false,
                      labelStyle: TextStyle(
                        color: active ? Colors.white : PosColors.textPrimary,
                        fontWeight: FontWeight.w600,
                      ),
                      onSelected: (_) =>
                          setState(() => _selectedCategory = cat),
                    );
                  },
                ),
              ),
            ],
          ),
        ),
        const Divider(height: 1, color: PosColors.border),
        Expanded(
          child: filtered.isEmpty
              ? PosStateView(
                  state: PosViewState.empty,
                  emptyTitle: _searchQuery.trim().isNotEmpty
                      ? 'Produk "$_searchQuery" tidak ditemukan'
                      : 'Kategori $_selectedCategory belum ada produk katalog',
                  emptySubtitle: _searchQuery.trim().isNotEmpty
                      ? 'Coba kata kunci lain atau masukkan lewat Nominal Bebas.'
                      : 'Ketuk tombol di bawah untuk langsung mengetik nominal rupiahnya.',
                  emptyActionLabel: _searchQuery.trim().isNotEmpty
                      ? 'Reset Pencarian'
                      : 'Input Nominal Bebas',
                  onEmptyAction: _searchQuery.trim().isNotEmpty
                      ? () {
                          _searchController.clear();
                          setState(() => _searchQuery = '');
                        }
                      : _openNominalBebasSheet,
                  child: const SizedBox.shrink(),
                )
              : GridView.builder(
                  padding: const EdgeInsets.fromLTRB(16, 12, 16, 16),
                  gridDelegate: const SliverGridDelegateWithFixedCrossAxisCount(
                    crossAxisCount: 2,
                    crossAxisSpacing: 12,
                    mainAxisSpacing: 12,
                    childAspectRatio: 0.82,
                  ),
                  itemCount: filtered.length,
                  itemBuilder: (_, idx) {
                    final item = filtered[idx];
                    final qtyInCart = _cartQtyForProduct(item.id);
                    final expiry = _expirySummaries[item.id];
                    return Container(
                      decoration: BoxDecoration(
                        color: PosColors.surface,
                        borderRadius: BorderRadius.circular(PosRadii.card),
                        border: Border.all(
                          color: qtyInCart > 0
                              ? PosColors.primary
                              : PosColors.border,
                          width: qtyInCart > 0 ? 1.6 : 1,
                        ),
                        boxShadow: PosShadows.card,
                      ),
                      clipBehavior: Clip.antiAlias,
                      child: Material(
                        color: Colors.transparent,
                        child: InkWell(
                          key: Key('product-tile-${item.id}'),
                          onTap: () => _handleProductTileTap(item),
                          child: Column(
                            crossAxisAlignment: CrossAxisAlignment.stretch,
                            children: [
                              Padding(
                                padding: const EdgeInsets.fromLTRB(8, 8, 8, 0),
                                child: ClipRRect(
                                  borderRadius: BorderRadius.circular(
                                    PosRadii.thumbnail,
                                  ),
                                  child: Stack(
                                    children: [
                                      ProductThumbnail(
                                        imagePath: item.imagePath,
                                        category: item.category,
                                        width: double.infinity,
                                        height: 76,
                                      ),
                                      if (qtyInCart > 0)
                                        Positioned(
                                          top: 6,
                                          right: 6,
                                          child: Container(
                                            padding: const EdgeInsets.symmetric(
                                              horizontal: 8,
                                              vertical: 3,
                                            ),
                                            decoration: BoxDecoration(
                                              color: PosColors.primary,
                                              borderRadius:
                                                  BorderRadius.circular(
                                                PosRadii.pill,
                                              ),
                                            ),
                                            child: Text(
                                              'x${formatQty(qtyInCart)}',
                                              style: const TextStyle(
                                                color: Colors.white,
                                                fontSize: 11.5,
                                                fontWeight: FontWeight.w700,
                                              ),
                                            ),
                                          ),
                                        ),
                                    ],
                                  ),
                                ),
                              ),
                              Expanded(
                                child: Padding(
                                  padding:
                                      const EdgeInsets.fromLTRB(10, 8, 10, 10),
                                  child: Column(
                                    crossAxisAlignment:
                                        CrossAxisAlignment.start,
                                    mainAxisAlignment:
                                        MainAxisAlignment.spaceBetween,
                                    children: [
                                      Column(
                                        crossAxisAlignment:
                                            CrossAxisAlignment.start,
                                        children: [
                                          Text(
                                            item.name,
                                            maxLines: 2,
                                            overflow: TextOverflow.ellipsis,
                                            style: Theme.of(context)
                                                .textTheme
                                                .titleMedium,
                                          ),
                                          const SizedBox(height: 4),
                                          ExpiryStatusBadge(
                                            summary: expiry,
                                            compact: true,
                                          ),
                                        ],
                                      ),
                                      Column(
                                        crossAxisAlignment:
                                            CrossAxisAlignment.start,
                                        children: [
                                          Text(
                                            item.trackStock
                                                ? 'Stok: ${formatQty(item.stockQty)} ${item.unit}'
                                                : 'Satuan: ${item.unit}',
                                            maxLines: 1,
                                            overflow: TextOverflow.ellipsis,
                                            style: Theme.of(context)
                                                .textTheme
                                                .bodyMedium,
                                          ),
                                          const SizedBox(height: 2),
                                          Text(
                                            '${formatRupiah(item.sellPrice)}/${item.unit}',
                                            style:
                                                PosTheme.tabularAmount.copyWith(
                                              fontSize: 15,
                                              fontWeight: FontWeight.w800,
                                              color: PosColors.primary,
                                            ),
                                          ),
                                        ],
                                      ),
                                    ],
                                  ),
                                ),
                              ),
                            ],
                          ),
                        ),
                      ),
                    );
                  },
                ),
        ),
        _buildCollapsibleCartDrawer(cartTotal, cartLines),
      ],
    );
  }
}

class _NavItem extends StatelessWidget {
  final String label;
  final IconData icon;
  final bool selected;
  final Color accentColor;
  final VoidCallback onTap;

  const _NavItem({
    required this.label,
    required this.icon,
    required this.selected,
    required this.onTap,
    this.accentColor = PosColors.primary,
  });

  @override
  Widget build(BuildContext context) {
    final color = selected ? accentColor : PosColors.textSecondary;
    return Expanded(
      child: InkWell(
        borderRadius: BorderRadius.circular(PosRadii.control),
        onTap: onTap,
        child: ConstrainedBox(
          constraints: const BoxConstraints(minHeight: 48),
          child: Column(
            mainAxisSize: MainAxisSize.min,
            mainAxisAlignment: MainAxisAlignment.center,
            children: [
              Container(
                padding: const EdgeInsets.symmetric(horizontal: 10, vertical: 3),
                decoration: BoxDecoration(
                  color: selected
                      ? accentColor.withValues(alpha: 0.12)
                      : Colors.transparent,
                  borderRadius: BorderRadius.circular(PosRadii.pill),
                ),
                child: Icon(icon, size: 21, color: color),
              ),
              const SizedBox(height: 2),
              Text(
                label,
                maxLines: 1,
                overflow: TextOverflow.ellipsis,
                style: TextStyle(
                  fontSize: 11,
                  fontWeight: selected ? FontWeight.w700 : FontWeight.w500,
                  color: color,
                ),
              ),
            ],
          ),
        ),
      ),
    );
  }
}
