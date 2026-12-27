import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:pos_syifa/data/app_database.dart';
import 'package:pos_syifa/domain/kasbon_service.dart';
import 'package:pos_syifa/domain/store_checkout_service.dart';
import 'package:pos_syifa/screens/pos_shell_screen.dart';
import 'package:pos_syifa/state/connection_controller.dart';
import 'package:pos_syifa/theme/pos_theme.dart';
import 'package:pos_syifa/widgets/checkout_sheet.dart';
import 'package:pos_syifa/widgets/fractional_qty_sheet.dart';

void main() {
  late AppDatabase db;
  late ConnectionController connection;
  late StoreCheckoutService checkoutService;
  late KasbonService kasbonService;

  setUp(() async {
    db = AppDatabase.inMemory();
    await db.seedDemoDataIfEmpty();
    connection = ConnectionController();
    checkoutService = StoreCheckoutService(db);
    kasbonService = KasbonService(db);
  });

  tearDown(() async {
    connection.dispose();
    await db.close();
  });

  testWidgets('FractionalQtySheet menghitung preview 1/4 kg Bawang Merah menjadi Rp10.000', (tester) async {
    final bawang = (await db.getProductById('prod-bawang-merah'))!;
    double? picked;

    await tester.pumpWidget(
      MaterialApp(
        theme: PosTheme.light(),
        home: Scaffold(
          body: Builder(
            builder: (ctx) => Center(
              child: FilledButton(
                onPressed: () async {
                  picked = await showModalBottomSheet<double>(
                    context: ctx,
                    isScrollControlled: true,
                    builder: (_) => FractionalQtySheet(product: bawang),
                  );
                },
                child: const Text('Buka'),
              ),
            ),
          ),
        ),
      ),
    );

    await tester.tap(find.text('Buka'));
    await tester.pumpAndSettle();

    expect(find.text('Pilih Berat / Qty'), findsOneWidget);
    expect(find.byKey(const Key('qty-preset-0.25')), findsOneWidget);
    expect(find.byKey(const Key('qty-preset-0.5')), findsOneWidget);
    expect(find.byKey(const Key('qty-preset-0.75')), findsOneWidget);
    expect(find.byKey(const Key('qty-preset-1.0')), findsOneWidget);
    expect(find.text('0,25 kg x Rp40.000'), findsOneWidget);
    expect(find.text('Rp10.000'), findsWidgets);

    await tester.tap(find.byKey(const Key('qty-preset-0.5')));
    await tester.pumpAndSettle();
    expect(find.text('0,5 kg x Rp40.000'), findsOneWidget);
    expect(find.text('Rp20.000'), findsWidgets);

    await tester.tap(find.byKey(const Key('qty-preset-0.25')));
    await tester.pumpAndSettle();
    await tester.tap(find.byKey(const Key('fractional-qty-confirm')));
    await tester.pumpAndSettle();

    expect(picked, 0.25);
  });

  testWidgets('Mengetuk Bawang Merah di Kasir Toko membuka Pilih Berat dan Checkout menampilkan Diskon Transaksi', (tester) async {
    await tester.pumpWidget(
      MaterialApp(
        theme: PosTheme.light(),
        home: PosShellScreen(
          database: db,
          connectionController: connection,
        ),
      ),
    );
    await tester.pumpAndSettle();

    // Cari produk tanpa barcode lewat kolom pencarian
    await tester.enterText(
      find.byKey(const Key('kasir-search-input')),
      'Bawang Merah',
    );
    await tester.pumpAndSettle();

    await tester.tap(find.byKey(const Key('product-tile-prod-bawang-merah')));
    await tester.pumpAndSettle();

    expect(find.text('Pilih Berat / Qty'), findsOneWidget);
    await tester.tap(find.byKey(const Key('fractional-qty-confirm')));
    await tester.pumpAndSettle();

    // Lanjut ke CheckoutSheet
    await tester.tap(find.byKey(const Key('cart-pay-button')));
    await tester.pumpAndSettle();

    expect(find.byKey(const Key('checkout-discount-input')), findsOneWidget);
    expect(find.byKey(const Key('checkout-method-cash')), findsOneWidget);
    expect(find.byKey(const Key('checkout-method-transfer')), findsOneWidget);
    expect(find.byKey(const Key('checkout-method-kasbon')), findsOneWidget);
    expect(find.text('0,25 kg x Rp40.000'), findsOneWidget);
    expect(find.text('Total Bayar'), findsOneWidget);

    // Input diskon Rp1.000 -> Total Bayar turun dari Rp10.000 ke Rp9.000
    await tester.enterText(
      find.byKey(const Key('checkout-discount-input')),
      '1000',
    );
    await tester.pumpAndSettle();
    expect(find.text('Rp9.000'), findsWidgets);

    await tester.tap(find.byKey(const Key('checkout-confirm-button')));
    await tester.pumpAndSettle();
    expect(find.text('Transaksi Tersimpan'), findsOneWidget);

    final bawangAfter = await db.getProductById('prod-bawang-merah');
    expect(bawangAfter!.stockQty, 4.75);

    final txs = await db.getAllStoreTransactions();
    expect(txs.length, 1);
    expect(txs.first.subtotalAmount, 10000);
    expect(txs.first.discountAmount, 1000);
    expect(txs.first.totalAmount, 9000);
  });

  testWidgets('CheckoutSheet menolak diskon melebihi subtotal', (tester) async {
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
      '15000',
    );
    await tester.pumpAndSettle();

    expect(find.text('Maksimal diskon Rp10.000'), findsOneWidget);
    final btn = tester.widget<FilledButton>(
      find.byKey(const Key('checkout-confirm-button')),
    );
    expect(btn.onPressed, isNull);
  });
}
