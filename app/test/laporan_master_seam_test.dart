import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:pos_syifa/data/app_database.dart';
import 'package:pos_syifa/domain/jasa_saldo_service.dart';
import 'package:pos_syifa/domain/kasbon_service.dart';
import 'package:pos_syifa/domain/master_data_service.dart';
import 'package:pos_syifa/domain/store_checkout_service.dart';
import 'package:pos_syifa/theme/pos_theme.dart';
import 'package:pos_syifa/widgets/laporan_kelola_tab.dart';

void main() {
  late AppDatabase db;
  late MasterDataService masterService;
  late StoreCheckoutService storeService;
  late JasaSaldoService jasaService;
  late KasbonService kasbonService;

  setUp(() async {
    db = AppDatabase.inMemory();
    await db.seedDemoDataIfEmpty();
    masterService = MasterDataService(db);
    storeService = StoreCheckoutService(db);
    jasaService = JasaSaldoService(db);
    kasbonService = KasbonService(db);
  });

  tearDown(() async {
    await db.close();
  });

  test('getDailyReport memisahkan Omzet Toko, Laba Jasa Saldo, Kas Tunai, Sumber Saldo, Pelunasan, dan Kasbon Aktif serta batas tanggal', () async {
    final yesterday = DateTime.now().subtract(const Duration(days: 1));
    final tomorrow = DateTime.now().add(const Duration(days: 1));
    await db.into(db.storeTransactions).insert(
          StoreTransactionsCompanion.insert(
            id: 'tx-yesterday',
            paymentMethod: 'cash',
            totalAmount: 99000,
            paidAmount: 99000,
            createdAt: yesterday,
          ),
        );
    await db.into(db.storeTransactions).insert(
          StoreTransactionsCompanion.insert(
            id: 'tx-tomorrow',
            paymentMethod: 'cash',
            totalAmount: 88000,
            paidAmount: 88000,
            createdAt: tomorrow,
          ),
        );

    await storeService.checkoutCash(
      items: const [
        CartItem(
          key: 'nominal-sayur',
          type: CartItemType.nominalBebas,
          label: 'Sayuran & Ikan',
          category: PosCategories.sayuranIkan,
          unitPrice: 20000,
          qty: 1,
        ),
      ],
      paidAmount: 20000,
    );

    await jasaService.recordTransaction(
      type: JasaSaldoType.topUpTransfer,
      balanceSourceId: 'src-dana',
      principalAmount: 50000,
      adminFee: 2000,
    );

    final kasbonTx = await storeService.checkoutKasbon(
      items: const [
        CartItem(
          key: 'cat-gula',
          type: CartItemType.catalog,
          productId: 'prod-gula-1kg',
          label: 'Gula Pasir 1kg',
          category: PosCategories.sembako,
          unitPrice: 17500,
          qty: 1,
        ),
      ],
      customerId: 'cust-bu-sari',
    );
    await kasbonService.payKasbon(
      kasbonId: kasbonTx.kasbonId!,
      amount: 7500,
      targetType: CashTargetType.cashDrawer,
    );

    final report = await masterService.getDailyReport();
    expect(report.todayStoreTurnover, 37500);
    expect(report.todayStoreTxCount, 2);
    expect(report.todayJasaSaldoProfit, 2000);
    expect(report.todayJasaSaldoTxCount, 1);
    expect(report.cashBalance, 579500);
    expect(report.totalActiveKasbon, 10000);
    expect(report.todayKasbonPayments, 7500);
    expect(report.totalDigitalBalance, 3450000);
  });

  test('CRUD Produk Katalog, foto, satuan, batch stok kadaluarsa FEFO, dan audit Sumber Saldo', () async {
    final now = DateTime.now();
    final today = DateTime(now.year, now.month, now.day);

    // Seed memuat produk tanpa barcode (Bawang Merah, Kangkung Segar, Ikan Lele Segar)
    final seeded = await db.getAllProducts();
    final bawang = seeded.firstWhere((p) => p.id == 'prod-bawang-merah');
    expect(bawang.barcode, isNull);
    expect(bawang.unit, PosUnits.kg);
    expect(bawang.imagePath, isNotNull);
    expect(bawang.stockQty, 5.0);

    final created = await masterService.saveCatalogProduct(
      name: 'Telur Ayam 1kg',
      barcode: '8991002199999',
      category: PosCategories.sembako,
      unit: PosUnits.kg,
      imagePath: 'assets/products/telur.jpg',
      sellPrice: 28000,
      costPrice: 25000,
      trackStock: true,
      stockQty: 10.0,
      initialExpiryDate: today.add(const Duration(days: 20)),
    );
    expect(created.unit, PosUnits.kg);
    expect(created.imagePath, 'assets/products/telur.jpg');

    expect(
      () => masterService.saveCatalogProduct(
        name: 'Duplikat',
        barcode: '8991002199999',
        category: PosCategories.sembako,
        sellPrice: 10000,
        trackStock: false,
        stockQty: 0,
      ),
      throwsArgumentError,
    );

    final restocked = await masterService.restockCatalogProduct(
      productId: created.id,
      addedQty: 5.5,
      expiresAt: today.add(const Duration(days: 5)),
      note: 'Kulakan pagi',
    );
    expect(restocked.stockQty, 15.5);

    // Urutan FEFO: batch +5 hari harus di depan batch +20 hari
    final batches = await masterService.getProductBatches(created.id);
    expect(batches.length, 2);
    expect(batches.first.qtyRemaining, 5.5);
    expect(batches.last.qtyRemaining, 10.0);

    // Ringkasan kadaluarsa memilih batch terdekat (+5 hari -> expiringSoon)
    final summaries = await masterService.getProductExpirySummaries(now: today);
    expect(summaries[created.id]!.status, ExpiryBadgeStatus.expiringSoon);

    // Klasifikasi badge kadaluarsa: >14 hari safe, <=14 hari expiringSoon, <0 expired
    expect(
      classifyExpiryStatus(today.add(const Duration(days: 15)), now: today),
      ExpiryBadgeStatus.safe,
    );
    expect(
      classifyExpiryStatus(today.add(const Duration(days: 14)), now: today),
      ExpiryBadgeStatus.expiringSoon,
    );
    expect(
      classifyExpiryStatus(today.subtract(const Duration(days: 1)), now: today),
      ExpiryBadgeStatus.expired,
    );

    final untrackedEdit = await masterService.saveCatalogProduct(
      id: created.id,
      name: 'Telur Ayam 1kg',
      barcode: '8991002199999',
      category: PosCategories.sembako,
      unit: PosUnits.kg,
      sellPrice: 29000,
      costPrice: 25000,
      trackStock: false,
      stockQty: 0,
    );
    expect(untrackedEdit.stockQty, 15.5);

    await masterService.deleteCatalogProduct(created.id);
    expect(await db.getProductById(created.id), isNull);
    expect(await masterService.getProductBatches(created.id), isEmpty);

    final ovo = await masterService.saveBalanceSource(
      name: 'OVO',
      balance: 750000,
    );
    expect(ovo.name, 'OVO');
    expect(
      () => masterService.saveBalanceSource(name: 'ovo', balance: 100000),
      throwsArgumentError,
    );

    await masterService.saveBalanceSource(
      id: ovo.id,
      name: 'OVO',
      balance: 900000,
    );
    final movements = await db.getAllCashMovements();
    expect(movements.any((m) => m.targetId == ovo.id && m.deltaAmount == 150000), isTrue);
  });

  testWidgets('LaporanKelolaTab memblokir akses saat isOwner = false', (tester) async {
    final report = await masterService.getDailyReport();
    final products = await db.getAllProducts();

    await tester.pumpWidget(
      MaterialApp(
        theme: PosTheme.light(),
        home: Scaffold(
          body: LaporanKelolaTab(
            report: report,
            products: products,
            masterDataService: masterService,
            onDataChanged: () async {},
            isOwner: false,
          ),
        ),
      ),
    );

    expect(find.text('Khusus Pemilik Toko'), findsOneWidget);
    expect(find.byKey(const Key('master-add-product')), findsNothing);
  });

  testWidgets('Form CRUD Produk mengisi kolom barcode otomatis dari tombol Scan', (tester) async {
    final report = await masterService.getDailyReport();
    final products = await db.getAllProducts();
    late void Function(String) triggerScan;

    await tester.pumpWidget(
      MaterialApp(
        theme: PosTheme.light(),
        home: Scaffold(
          body: LaporanKelolaTab(
            report: report,
            products: products,
            masterDataService: masterService,
            onDataChanged: () async {},
            scannerViewBuilder: (_, onDetect, __) {
              triggerScan = onDetect;
              return const SizedBox.expand();
            },
          ),
        ),
      ),
    );

    await tester.tap(find.byKey(const Key('laporan-section-1')));
    await tester.pumpAndSettle();

    await tester.tap(find.byKey(const Key('master-add-product')));
    await tester.pumpAndSettle();

    await tester.tap(find.byKey(const Key('product-form-scan-barcode')));
    await tester.pumpAndSettle();

    triggerScan('8998866200555');
    await tester.pumpAndSettle();

    final field = tester.widget<TextField>(
      find.byKey(const Key('product-form-barcode')),
    );
    expect(field.controller!.text, '8998866200555');
  });
}
