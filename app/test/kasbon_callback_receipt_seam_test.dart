import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:pos_syifa/data/app_database.dart';
import 'package:pos_syifa/domain/jasa_saldo_service.dart';
import 'package:pos_syifa/domain/kasbon_service.dart';
import 'package:pos_syifa/domain/store_checkout_service.dart';
import 'package:pos_syifa/theme/pos_theme.dart';
import 'package:pos_syifa/widgets/checkout_sheet.dart';
import 'package:pos_syifa/widgets/kasbon_tab.dart';

void main() {
  late AppDatabase db;
  late StoreCheckoutService checkoutService;
  late JasaSaldoService jasaSaldoService;
  late KasbonService kasbonService;

  setUp(() async {
    db = AppDatabase.inMemory();
    await db.seedDemoDataIfEmpty();
    checkoutService = StoreCheckoutService(db);
    jasaSaldoService = JasaSaldoService(db);
    kasbonService = KasbonService(db);
  });

  tearDown(() async {
    await db.close();
  });

  test('getOriginTransactionDetail menelusuri balik Kasbon dari Kasir Toko dan Jasa Saldo', () async {
    // 1. Kasbon dari Kasir Toko (Bu Sari: Rp46.000 - Diskon Rp1.000 = Rp45.000)
    final storeRes = await checkoutService.checkoutKasbon(
      items: const [
        CartItem(
          key: 'cat-lele',
          type: CartItemType.catalog,
          productId: 'prod-ikan-lele',
          label: 'Ikan Lele Segar',
          category: PosCategories.sayuranIkan,
          unit: PosUnits.kg,
          unitPrice: 28000,
          qty: 1.0,
        ),
        CartItem(
          key: 'cat-minyak',
          type: CartItemType.catalog,
          productId: 'prod-minyak-1l',
          label: 'Minyak Goreng 1L',
          category: PosCategories.sembako,
          unit: PosUnits.liter,
          unitPrice: 18000,
          qty: 1.0,
        ),
      ],
      customerId: 'cust-bu-sari',
      discountAmount: 1000,
    );

    // 2. Kasbon dari Jasa Saldo (Bu Sari: Top-Up DANA Rp50.000 + Admin Rp2.000 = Rp52.000)
    final jasaRes = await jasaSaldoService.recordTransaction(
      type: JasaSaldoType.topUpTransfer,
      balanceSourceId: 'src-dana',
      principalAmount: 50000,
      adminFee: 2000,
      paymentMethod: PaymentMethod.kasbon,
      customerId: 'cust-bu-sari',
      note: 'Top-Up DANA Bu Sari',
    );

    final history = await kasbonService.getCustomerHistory('cust-bu-sari');
    expect(history.entries.length, 2);

    final storeEntry =
        history.entries.firstWhere((e) => e.id == storeRes.kasbonId);
    final jasaEntry =
        history.entries.firstWhere((e) => e.id == jasaRes.kasbonId);

    final storeDetail = await kasbonService.getOriginTransactionDetail(storeEntry);
    expect(storeDetail.isStore, isTrue);
    expect(storeDetail.customer?.name, 'Bu Sari');
    expect(storeDetail.storeTransaction?.subtotalAmount, 46000);
    expect(storeDetail.storeTransaction?.discountAmount, 1000);
    expect(storeDetail.storeTransaction?.totalAmount, 45000);
    expect(storeDetail.storeItems.length, 2);

    final jasaDetail = await kasbonService.getOriginTransactionDetail(jasaEntry);
    expect(jasaDetail.isJasaSaldo, isTrue);
    expect(jasaDetail.balanceSource?.name, 'DANA');
    expect(jasaDetail.jasaSaldoTransaction?.principalAmount, 50000);
    expect(jasaDetail.jasaSaldoTransaction?.adminFee, 2000);
  });

  testWidgets('KasbonTab menampilkan penanda Kasir Toko vs Jasa Saldo serta callback Lihat Detail Transaksi', (tester) async {
    final storeRes = await checkoutService.checkoutKasbon(
      items: const [
        CartItem(
          key: 'cat-bawang',
          type: CartItemType.catalog,
          productId: 'prod-bawang-merah',
          label: 'Bawang Merah',
          category: PosCategories.sayuranIkan,
          unit: PosUnits.kg,
          unitPrice: 40000,
          qty: 0.25,
        ),
      ],
      customerId: 'cust-bu-sari',
      discountAmount: 1000,
    );

    final jasaRes = await jasaSaldoService.recordTransaction(
      type: JasaSaldoType.topUpTransfer,
      balanceSourceId: 'src-dana',
      principalAmount: 50000,
      adminFee: 2000,
      paymentMethod: PaymentMethod.kasbon,
      customerId: 'cust-bu-sari',
    );

    final summaries = await kasbonService.getCustomerSummaries();
    final totalActive = await kasbonService.getTotalActiveKasbon();
    final sources = await db.getAllBalanceSources();

    await tester.pumpWidget(
      MaterialApp(
        theme: PosTheme.light(),
        home: Scaffold(
          body: KasbonTab(
            summaries: summaries,
            totalActiveKasbon: totalActive,
            balanceSources: sources,
            kasbonService: kasbonService,
            onUpdated: () async {},
          ),
        ),
      ),
    );
    await tester.pumpAndSettle();

    await tester.tap(find.byKey(const Key('kasbon-customer-cust-bu-sari')));
    await tester.pumpAndSettle();

    expect(find.text('Kasir Toko'), findsOneWidget);
    expect(find.text('Jasa Saldo'), findsOneWidget);
    expect(find.text('Lihat Detail Transaksi'), findsNWidgets(2));

    // Buka detail transaksi Kasir Toko
    await tester.tap(find.byKey(Key('kasbon-detail-${storeRes.kasbonId}')));
    await tester.pumpAndSettle();

    expect(find.text('Detail Kasbon Kasir Toko'), findsOneWidget);
    expect(find.text('Bawang Merah'), findsOneWidget);
    expect(find.text('0,25 kg x Rp40.000'), findsOneWidget);
    expect(find.text('-Rp1.000'), findsOneWidget);

    await tester.tap(find.text('Kembali ke Kasbon'));
    await tester.pumpAndSettle();

    // Buka detail transaksi Jasa Saldo
    await tester.tap(find.byKey(Key('kasbon-detail-${jasaRes.kasbonId}')));
    await tester.pumpAndSettle();

    expect(find.text('Detail Kasbon Jasa Saldo'), findsOneWidget);
    expect(find.text('DANA'), findsOneWidget);
    expect(find.text('Rp50.000'), findsOneWidget);
    expect(find.text('Rp2.000'), findsOneWidget);
  });

  testWidgets('CheckoutSheet membuka modal Pratinjau Struk 58mm TOKO SYIFA dan menjalankan simulasi cetak', (tester) async {
    final sources = await db.getAllBalanceSources();
    final customers = await db.getAllCustomers();

    await tester.pumpWidget(
      MaterialApp(
        theme: PosTheme.light(),
        home: Scaffold(
          body: CheckoutSheet(
            items: const [
              CartItem(
                key: 'cat-bawang',
                type: CartItemType.catalog,
                productId: 'prod-bawang-merah',
                label: 'Bawang Merah',
                category: PosCategories.sayuranIkan,
                unit: PosUnits.kg,
                unitPrice: 40000,
                qty: 0.25,
              ),
            ],
            balanceSources: sources,
            customers: customers,
            checkoutService: checkoutService,
            kasbonService: kasbonService,
          ),
        ),
      ),
    );
    await tester.pumpAndSettle();

    await tester.enterText(
      find.byKey(const Key('checkout-discount-input')),
      '1000',
    );
    await tester.pumpAndSettle();

    await tester.tap(find.byKey(const Key('checkout-confirm-button')));
    await tester.pumpAndSettle();

    expect(find.byKey(const Key('checkout-print-receipt')), findsOneWidget);
    await tester.tap(find.byKey(const Key('checkout-print-receipt')));
    await tester.pumpAndSettle();

    expect(find.byKey(const Key('thermal-receipt-paper')), findsOneWidget);
    expect(find.text('TOKO SYIFA'), findsOneWidget);
    expect(find.text('Bawang Merah'), findsOneWidget);
    expect(find.text('0,25 kg x Rp40.000'), findsOneWidget);
    expect(find.text('-Rp1.000'), findsOneWidget);

    await tester.tap(find.byKey(const Key('receipt-print-button')));
    await tester.pumpAndSettle();

    expect(
      find.text('Simulasi cetak struk 58mm selesai (Mode Simulasi).'),
      findsOneWidget,
    );
  });
}
