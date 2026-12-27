import 'package:flutter_test/flutter_test.dart';
import 'package:pos_syifa/data/app_database.dart';
import 'package:pos_syifa/domain/jasa_saldo_service.dart';
import 'package:pos_syifa/domain/kasbon_service.dart';
import 'package:pos_syifa/domain/store_checkout_service.dart';
import 'package:pos_syifa/theme/pos_theme.dart';

void main() {
  late AppDatabase db;
  late StoreCheckoutService storeService;
  late JasaSaldoService jasaService;
  late KasbonService kasbonService;

  setUp(() async {
    db = AppDatabase.inMemory();
    await db.seedDemoDataIfEmpty();
    storeService = StoreCheckoutService(db);
    jasaService = JasaSaldoService(db);
    kasbonService = KasbonService(db);
  });

  tearDown(() async {
    await db.close();
  });

  test('siklus penuh Kasbon Kasir Toko: buat -> cicil ke Kas Tunai -> lunas ke Sumber Saldo', () async {
    final res = await storeService.checkoutKasbon(
      items: const [
        CartItem(
          key: 'cat-beras',
          type: CartItemType.catalog,
          productId: 'prod-beras-5kg',
          label: 'Beras Ramos 5kg',
          category: PosCategories.sembako,
          unitPrice: 68000,
          qty: 1,
        ),
      ],
      customerId: 'cust-bu-sari',
    );

    expect(res.kasbonId, isNotNull);
    expect(await db.getCashDrawerBalance(), 500000);
    expect(await kasbonService.getTotalActiveKasbon(), 68000);
    expect((await db.getProductById('prod-beras-5kg'))!.stockQty, 17);
    expect(await db.getAllCashMovements(), isEmpty);

    final cicil = await kasbonService.payKasbon(
      kasbonId: res.kasbonId!,
      amount: 30000,
      targetType: CashTargetType.cashDrawer,
    );
    expect(cicil.remainingAfter, 38000);
    expect(cicil.isFullyPaid, isFalse);
    expect(await db.getCashDrawerBalance(), 530000);
    expect(await kasbonService.getTotalActiveKasbon(), 38000);

    final lunas = await kasbonService.payKasbon(
      kasbonId: res.kasbonId!,
      amount: 38000,
      targetType: CashTargetType.balanceSource,
      balanceSourceId: 'src-dana',
    );
    expect(lunas.remainingAfter, 0);
    expect(lunas.isFullyPaid, isTrue);

    final dana = await db.getBalanceSourceById('src-dana');
    final entry = await db.getKasbonById(res.kasbonId!);
    final history = await kasbonService.getCustomerHistory('cust-bu-sari');
    final movements = await db.getAllCashMovements();
    expect(dana!.balance, 1538000);
    expect(entry!.status, 'paid');
    expect(history.payments.length, 2);
    expect(movements.length, 2);
    expect(await kasbonService.getTotalActiveKasbon(), 0);
  });

  test('Jasa Saldo Top-Up via Kasbon mengurangi Saldo Digital tanpa menambah Kas Tunai', () async {
    final res = await jasaService.recordTransaction(
      type: JasaSaldoType.topUpTransfer,
      balanceSourceId: 'src-dana',
      principalAmount: 50000,
      adminFee: 2000,
      paymentMethod: PaymentMethod.kasbon,
      customerId: 'cust-pak-hendra',
    );

    expect(res.kasbonId, isNotNull);
    expect(await db.getCashDrawerBalance(), 500000);
    expect((await db.getBalanceSourceById('src-dana'))!.balance, 1450000);
    expect(await kasbonService.getTotalActiveKasbon(), 52000);
  });

  test('validasi Kasbon: tolak overpayment, <=0, sudah lunas, pelanggan kosong, dan quick create', () async {
    final created = await kasbonService.createQuickCustomer(
      name: '  Bu Wati  ',
      phone: '  081300000000 ',
    );
    expect(created.name, 'Bu Wati');
    expect(created.phone, '081300000000');

    expect(
      () => kasbonService.createQuickCustomer(name: '   '),
      throwsArgumentError,
    );

    expect(
      () => storeService.checkoutKasbon(
        items: const [
          CartItem(
            key: 'nom-1',
            type: CartItemType.nominalBebas,
            label: 'Sayur',
            category: PosCategories.sayuranIkan,
            unitPrice: 10000,
            qty: 1,
          ),
        ],
        customerId: '',
      ),
      throwsArgumentError,
    );

    final res = await storeService.checkoutKasbon(
      items: const [
        CartItem(
          key: 'nom-2',
          type: CartItemType.nominalBebas,
          label: 'Sayur',
          category: PosCategories.sayuranIkan,
          unitPrice: 10000,
          qty: 1,
        ),
      ],
      customerId: created.id,
    );

    expect(
      () => kasbonService.payKasbon(
        kasbonId: res.kasbonId!,
        amount: 0,
        targetType: CashTargetType.cashDrawer,
      ),
      throwsArgumentError,
    );
    expect(
      () => kasbonService.payKasbon(
        kasbonId: res.kasbonId!,
        amount: 15000,
        targetType: CashTargetType.cashDrawer,
      ),
      throwsArgumentError,
    );
    expect(
      () => kasbonService.payKasbon(
        kasbonId: res.kasbonId!,
        amount: 5000,
        targetType: CashTargetType.balanceSource,
        balanceSourceId: null,
      ),
      throwsArgumentError,
    );

    await kasbonService.payKasbon(
      kasbonId: res.kasbonId!,
      amount: 10000,
      targetType: CashTargetType.cashDrawer,
    );
    expect(
      () => kasbonService.payKasbon(
        kasbonId: res.kasbonId!,
        amount: 1000,
        targetType: CashTargetType.cashDrawer,
      ),
      throwsArgumentError,
    );
  });
}
