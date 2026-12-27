import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:pos_syifa/data/app_database.dart';
import 'package:pos_syifa/domain/jasa_saldo_service.dart';
import 'package:pos_syifa/domain/kasbon_service.dart';
import 'package:pos_syifa/domain/store_checkout_service.dart';
import 'package:pos_syifa/theme/pos_theme.dart';
import 'package:pos_syifa/widgets/jasa_saldo_tab.dart';

void main() {
  late AppDatabase db;
  late JasaSaldoService service;
  late StoreCheckoutService storeService;

  setUp(() async {
    db = AppDatabase.inMemory();
    await db.seedDemoDataIfEmpty();
    service = JasaSaldoService(db);
    storeService = StoreCheckoutService(db);
  });

  tearDown(() async {
    await db.close();
  });

  test('Top-Up/Transfer mengurangi Saldo Digital, menambah Kas Tunai, dan terpisah dari omzet Kasir Toko', () async {
    await storeService.checkoutCash(
      items: const [
        CartItem(
          key: 'nominal-sayur',
          type: CartItemType.nominalBebas,
          label: 'Sayuran & Ikan',
          category: PosCategories.sayuranIkan,
          unitPrice: 15000,
          qty: 1,
        ),
      ],
      paidAmount: 20000,
    );

    final res = await service.recordTransaction(
      type: JasaSaldoType.topUpTransfer,
      balanceSourceId: 'src-dana',
      principalAmount: 50000,
      adminFee: 2000,
    );

    expect(res.digitalDelta, -50000);
    expect(res.cashDelta, 52000);

    final dana = await db.getBalanceSourceById('src-dana');
    final cash = await db.getCashDrawerBalance();
    final storeTxs = await db.getTodayStoreTransactions();
    final storeTurnover =
        storeTxs.fold<int>(0, (sum, tx) => sum + tx.totalAmount);

    expect(dana!.balance, 1450000);
    expect(cash, 567000);
    expect(storeTurnover, 15000);
  });

  test('Tarik Tunai menambah Saldo Digital, mengurangi Kas Tunai netto, dan tidak masuk omzet Kasir Toko', () async {
    final res = await service.recordTransaction(
      type: JasaSaldoType.tarikTunai,
      balanceSourceId: 'src-dana',
      principalAmount: 100000,
      adminFee: 5000,
    );

    expect(res.digitalDelta, 100000);
    expect(res.cashDelta, -95000);

    final dana = await db.getBalanceSourceById('src-dana');
    final cash = await db.getCashDrawerBalance();
    final storeTxs = await db.getAllStoreTransactions();

    expect(dana!.balance, 1600000);
    expect(cash, 405000);
    expect(storeTxs, isEmpty);
  });

  test('validasi menolak saldo kurang, metode tidak valid, admin negatif/terlalu besar, dan tarik tunai kasbon', () async {
    expect(
      () => service.recordTransaction(
        type: JasaSaldoType.topUpTransfer,
        balanceSourceId: 'src-dana',
        principalAmount: 99999999,
        adminFee: 2000,
      ),
      throwsArgumentError,
    );

    expect(
      () => service.recordTransaction(
        type: JasaSaldoType.tarikTunai,
        balanceSourceId: 'src-dana',
        principalAmount: 9999999,
        adminFee: 5000,
      ),
      throwsArgumentError,
    );

    expect(
      () => service.recordTransaction(
        type: JasaSaldoType.topUpTransfer,
        balanceSourceId: 'src-dana',
        principalAmount: 0,
        adminFee: 2000,
      ),
      throwsArgumentError,
    );

    expect(
      () => service.recordTransaction(
        type: JasaSaldoType.topUpTransfer,
        balanceSourceId: 'src-dana',
        principalAmount: 50000,
        adminFee: -1000,
      ),
      throwsArgumentError,
    );

    expect(
      () => service.recordTransaction(
        type: JasaSaldoType.tarikTunai,
        balanceSourceId: 'src-dana',
        principalAmount: 50000,
        adminFee: 50000,
      ),
      throwsArgumentError,
    );

    expect(
      () => service.recordTransaction(
        type: JasaSaldoType.tarikTunai,
        balanceSourceId: 'src-dana',
        principalAmount: 50000,
        adminFee: 2000,
        paymentMethod: PaymentMethod.kasbon,
        customerId: 'cust-bu-sari',
      ),
      throwsArgumentError,
    );

    expect(
      () => service.recordTransaction(
        type: JasaSaldoType.topUpTransfer,
        balanceSourceId: 'src-dana',
        principalAmount: 50000,
        adminFee: 2000,
        paymentMethod: PaymentMethod.transfer,
      ),
      throwsArgumentError,
    );
  });

  testWidgets('JasaSaldoTab memperbarui kartu preview dinamis dan mendukung empty state', (tester) async {
    final sources = await db.getAllBalanceSources();
    final customers = await db.getAllCustomers();
    final kasbonService = KasbonService(db);

    await tester.pumpWidget(
      MaterialApp(
        theme: PosTheme.light(),
        home: Scaffold(
          body: JasaSaldoTab(
            balanceSources: sources,
            customers: customers,
            cashBalance: 500000,
            jasaSaldoService: service,
            kasbonService: kasbonService,
            onTransactionSaved: () async {},
          ),
        ),
      ),
    );

    expect(find.byKey(const Key('jasa-preview-card')), findsOneWidget);
    expect(find.text('+Rp52.000'), findsOneWidget);

    await tester.tap(find.byKey(const Key('jasa-tab-tarik')));
    await tester.pumpAndSettle();
    expect(find.text('-Rp48.000'), findsOneWidget);

    await tester.pumpWidget(
      MaterialApp(
        theme: PosTheme.light(),
        home: Scaffold(
          body: JasaSaldoTab(
            balanceSources: const [],
            customers: const [],
            cashBalance: 500000,
            jasaSaldoService: service,
            kasbonService: kasbonService,
            onTransactionSaved: () async {},
          ),
        ),
      ),
    );
    expect(find.text('Belum ada Sumber Saldo'), findsOneWidget);
  });
}
