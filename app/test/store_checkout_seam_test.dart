import 'package:flutter_test/flutter_test.dart';
import 'package:pos_syifa/data/app_database.dart';
import 'package:pos_syifa/domain/store_checkout_service.dart';
import 'package:pos_syifa/theme/pos_theme.dart';

void main() {
  late AppDatabase db;
  late StoreCheckoutService service;

  setUp(() async {
    db = AppDatabase.inMemory();
    await db.seedDemoDataIfEmpty();
    service = StoreCheckoutService(db);
  });

  tearDown(() async {
    await db.close();
  });

  test('checkoutCash keranjang campuran mencatat transaksi, item, mutasi kas, dan stok aktif', () async {
    final items = [
      const CartItem(
        key: 'cat-beras',
        type: CartItemType.catalog,
        productId: 'prod-beras-5kg',
        label: 'Beras Ramos 5kg',
        category: 'Sembako',
        unitPrice: 68000,
        qty: 1,
      ),
      const CartItem(
        key: 'cat-indomie',
        type: CartItemType.catalog,
        productId: 'prod-indomie-goreng',
        label: 'Indomie Goreng',
        category: 'Jajanan',
        unitPrice: 3500,
        qty: 2,
      ),
      const CartItem(
        key: 'nominal-sayur',
        type: CartItemType.nominalBebas,
        label: 'Sayuran & Ikan',
        category: 'Sayuran & Ikan',
        unitPrice: 15000,
        qty: 1,
      ),
    ];

    final result = await service.checkoutCash(items: items, paidAmount: 100000);

    expect(result.subtotalAmount, 90000);
    expect(result.discountAmount, 0);
    expect(result.totalAmount, 90000);
    expect(result.changeAmount, 10000);
    expect(await db.getCashDrawerBalance(), 590000);

    final beras = await db.getProductById('prod-beras-5kg');
    final indomie = await db.getProductById('prod-indomie-goreng');
    expect(beras!.stockQty, 17.0);
    expect(indomie!.stockQty, 0.0);

    final txs = await db.getAllStoreTransactions();
    final txItems = await db.getStoreTransactionItems(result.transactionId);
    final movements = await db.getAllCashMovements();
    expect(txs.length, 1);
    expect(txItems.length, 3);
    expect(movements.length, 1);
    expect(movements.first.deltaAmount, 90000);
    expect(movements.first.targetType, CashTargetType.cashDrawer.value);
  });

  test('checkout mengurangi batch stok lintas kadaluarsa secara FEFO dan mendukung qty pecahan', () async {
    // Minyak Goreng 1L punya 2 batch: 6.0 (exp +10 hari) dan 18.0 (exp +90 hari)
    // Beli 8 liter -> batch pertama habis (0), batch kedua berkurang 2 jadi 16.0
    // Bawang Merah 0.25 kg (Rp40.000/kg -> Rp10.000) -> stok 5.0 jadi 4.75
    final items = [
      const CartItem(
        key: 'cat-minyak',
        type: CartItemType.catalog,
        productId: 'prod-minyak-1l',
        label: 'Minyak Goreng 1L',
        category: PosCategories.sembako,
        unit: PosUnits.liter,
        unitPrice: 18000,
        qty: 8.0,
      ),
      const CartItem(
        key: 'cat-bawang',
        type: CartItemType.catalog,
        productId: 'prod-bawang-merah',
        label: 'Bawang Merah',
        category: PosCategories.sayuranIkan,
        unit: PosUnits.kg,
        unitPrice: 40000,
        qty: 0.25,
      ),
    ];

    final res = await service.checkoutCash(items: items, paidAmount: 200000);
    expect(res.totalAmount, 154000);

    final minyak = await db.getProductById('prod-minyak-1l');
    final minyakBatches =
        await db.getActiveStockBatchesForProduct('prod-minyak-1l');
    expect(minyak!.stockQty, 16.0);
    expect(minyakBatches.length, 1);
    expect(minyakBatches.first.id, 'batch-minyak-2');
    expect(minyakBatches.first.qtyRemaining, 16.0);

    final bawang = await db.getProductById('prod-bawang-merah');
    expect(bawang!.stockQty, 4.75);
  });

  test('diskon transaksi mengurangi Total Bayar pada Tunai, Transfer, dan Kasbon secara akurat', () async {
    // Skenario Kasbon Bu Sari: Rp46.000 - Diskon Rp1.000 = Rp45.000
    final kasbonItems = [
      const CartItem(
        key: 'cat-lele',
        type: CartItemType.catalog,
        productId: 'prod-ikan-lele',
        label: 'Ikan Lele Segar',
        category: PosCategories.sayuranIkan,
        unit: PosUnits.kg,
        unitPrice: 28000,
        qty: 1.0,
      ),
      const CartItem(
        key: 'cat-minyak',
        type: CartItemType.catalog,
        productId: 'prod-minyak-1l',
        label: 'Minyak Goreng 1L',
        category: PosCategories.sembako,
        unit: PosUnits.liter,
        unitPrice: 18000,
        qty: 1.0,
      ),
    ];

    final kasbonRes = await service.checkoutKasbon(
      items: kasbonItems,
      customerId: 'cust-bu-sari',
      discountAmount: 1000,
    );
    expect(kasbonRes.subtotalAmount, 46000);
    expect(kasbonRes.discountAmount, 1000);
    expect(kasbonRes.totalAmount, 45000);

    final savedTx = (await db.getAllStoreTransactions())
        .firstWhere((tx) => tx.id == kasbonRes.transactionId);
    expect(savedTx.subtotalAmount, 46000);
    expect(savedTx.discountAmount, 1000);
    expect(savedTx.totalAmount, 45000);

    final kasbonRows = await db.getKasbonEntriesByCustomer('cust-bu-sari');
    expect(kasbonRows.length, 1);
    expect(kasbonRows.first.originalAmount, 45000);
    expect(kasbonRows.first.remainingAmount, 45000);

    // Tunai dengan diskon: Rp10.000 - Rp2.000 = Rp8.000, bayar Rp10.000 -> kembalian Rp2.000
    final cashItems = [
      const CartItem(
        key: 'cat-bawang-quarter',
        type: CartItemType.catalog,
        productId: 'prod-bawang-merah',
        label: 'Bawang Merah',
        category: PosCategories.sayuranIkan,
        unit: PosUnits.kg,
        unitPrice: 40000,
        qty: 0.25,
      ),
    ];
    final cashRes = await service.checkoutCash(
      items: cashItems,
      paidAmount: 10000,
      discountAmount: 2000,
    );
    expect(cashRes.subtotalAmount, 10000);
    expect(cashRes.discountAmount, 2000);
    expect(cashRes.totalAmount, 8000);
    expect(cashRes.changeAmount, 2000);
    expect(await db.getCashDrawerBalance(), 508000);

    // Transfer dengan diskon: Rp25.000 - Rp5.000 = Rp20.000
    final transferRes = await service.checkoutTransfer(
      items: const [
        CartItem(
          key: 'nom-transfer',
          type: CartItemType.nominalBebas,
          label: 'Bumbu Dapur',
          category: PosCategories.bumbuDapur,
          unitPrice: 25000,
          qty: 1.0,
        ),
      ],
      balanceSourceId: 'src-dana',
      discountAmount: 5000,
    );
    expect(transferRes.totalAmount, 20000);
    expect((await db.getBalanceSourceById('src-dana'))!.balance, 1520000);
  });

  test('checkoutTransfer menambah Sumber Saldo tujuan dan mencatat mutasi tanpa ubah Kas Tunai', () async {
    final items = [
      const CartItem(
        key: 'nominal-ikan',
        type: CartItemType.nominalBebas,
        label: 'Sayuran & Ikan',
        category: 'Sayuran & Ikan',
        unitPrice: 25000,
        qty: 1,
      ),
    ];

    final result = await service.checkoutTransfer(
      items: items,
      balanceSourceId: 'src-dana',
    );

    expect(result.totalAmount, 25000);
    expect(result.changeAmount, 0);

    final dana = await db.getBalanceSourceById('src-dana');
    final cash = await db.getCashDrawerBalance();
    final movements = await db.getAllCashMovements();
    expect(dana!.balance, 1525000);
    expect(cash, 500000);
    expect(movements.length, 1);
    expect(movements.first.targetId, 'src-dana');
  });

  test('validasi menolak keranjang kosong, uang kurang, diskon tidak valid, sumber saldo invalid, dan oversell stok', () async {
    expect(
      () => service.checkoutCash(items: const [], paidAmount: 10000),
      throwsArgumentError,
    );

    const sayur = CartItem(
      key: 'nominal-sayur',
      type: CartItemType.nominalBebas,
      label: 'Sayuran & Ikan',
      category: 'Sayuran & Ikan',
      unitPrice: 20000,
      qty: 1,
    );

    expect(
      () => service.checkoutCash(items: const [sayur], paidAmount: 10000),
      throwsArgumentError,
    );

    expect(
      () => service.checkoutCash(
        items: const [sayur],
        paidAmount: 20000,
        discountAmount: -500,
      ),
      throwsArgumentError,
    );

    expect(
      () => service.checkoutCash(
        items: const [sayur],
        paidAmount: 0,
        discountAmount: 25000,
      ),
      throwsArgumentError,
    );

    expect(
      () => service.checkoutTransfer(
        items: const [sayur],
        balanceSourceId: 'tidak-ada',
      ),
      throwsArgumentError,
    );

    const oversellBeras = CartItem(
      key: 'cat-beras',
      type: CartItemType.catalog,
      productId: 'prod-beras-5kg',
      label: 'Beras Ramos 5kg',
      category: 'Sembako',
      unitPrice: 68000,
      qty: 99,
    );

    expect(
      () => service.checkoutCash(items: const [oversellBeras], paidAmount: 9999999),
      throwsArgumentError,
    );
  });
}
