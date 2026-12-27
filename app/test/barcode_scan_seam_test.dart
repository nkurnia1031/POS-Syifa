import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:pos_syifa/data/app_database.dart';
import 'package:pos_syifa/domain/barcode_scan_service.dart';
import 'package:pos_syifa/screens/barcode_scanner_screen.dart';
import 'package:pos_syifa/theme/pos_theme.dart';

void main() {
  late AppDatabase db;
  late BarcodeScanService service;

  setUp(() async {
    db = AppDatabase.inMemory();
    await db.seedDemoDataIfEmpty();
    service = BarcodeScanService(db);
  });

  tearDown(() async {
    await db.close();
  });

  test('lookupBarcode membedakan matched, notFound, dan emptyCode', () async {
    final empty = await service.lookupBarcode('   ');
    expect(empty.status, BarcodeLookupStatus.emptyCode);

    final found = await service.lookupBarcode('8991002100011');
    expect(found.status, BarcodeLookupStatus.matched);
    expect(found.product!.name, 'Beras Ramos 5kg');

    final missing = await service.lookupBarcode('8999999000001');
    expect(missing.status, BarcodeLookupStatus.notFound);
    expect(missing.product, isNull);
  });

  test('registerQuickProduct menyimpan produk baru dan menolak duplikat atau harga <= 0', () async {
    final created = await service.registerQuickProduct(
      barcode: '8999999000002',
      name: 'Kecap Manis 135ml',
      category: PosCategories.sembako,
      sellPrice: 12000,
      trackStock: true,
      stockQty: 10,
    );

    expect(created.name, 'Kecap Manis 135ml');
    final lookup = await service.lookupBarcode('8999999000002');
    expect(lookup.status, BarcodeLookupStatus.matched);

    expect(
      () => service.registerQuickProduct(
        barcode: '8999999000002',
        name: 'Duplikat',
        category: PosCategories.sembako,
        sellPrice: 10000,
      ),
      throwsArgumentError,
    );

    expect(
      () => service.registerQuickProduct(
        barcode: '8999999000003',
        name: 'Harga Nol',
        category: PosCategories.sembako,
        sellPrice: 0,
      ),
      throwsArgumentError,
    );
  });

  testWidgets('BarcodeScannerScreen menangani scan cocok, stok penuh, dan daftar produk cepat', (tester) async {
    final added = <CatalogProduct>[];
    var allowAdd = true;
    late void Function(String) triggerScan;

    await tester.pumpWidget(
      MaterialApp(
        theme: PosTheme.light(),
        home: BarcodeScannerScreen(
          scanService: service,
          onProductAdded: (p) {
            if (!allowAdd) return false;
            added.add(p);
            return true;
          },
          scannerViewBuilder: (_, onDetect, __) {
            triggerScan = onDetect;
            return const SizedBox.expand();
          },
        ),
      ),
    );

    triggerScan('8991002100011');
    await tester.pumpAndSettle();
    expect(added.length, 1);
    expect(find.textContaining('Masuk keranjang: Beras Ramos 5kg'), findsOneWidget);

    allowAdd = false;
    triggerScan('8991002100028');
    await tester.pumpAndSettle();
    expect(added.length, 1);
    expect(find.textContaining('sudah mencapai batas'), findsOneWidget);

    allowAdd = true;
    triggerScan('8999999000099');
    await tester.pumpAndSettle();
    expect(find.text('Barcode Belum Terdaftar'), findsOneWidget);
    await tester.tap(find.byKey(const Key('scan-register-product-button')));
    await tester.pumpAndSettle();

    await tester.enterText(find.byKey(const Key('quick-product-name')), 'Kopi Sachet');
    await tester.enterText(find.byKey(const Key('quick-product-price')), '2500');
    await tester.tap(find.byKey(const Key('quick-product-save')));
    await tester.pumpAndSettle();
    expect(added.any((p) => p.name == 'Kopi Sachet'), isTrue);
  });

  testWidgets('BarcodeScannerScreen menampilkan error izin kamera dan tombol Coba Lagi', (tester) async {
    late VoidCallback triggerError;

    await tester.pumpWidget(
      MaterialApp(
        theme: PosTheme.light(),
        home: BarcodeScannerScreen(
          scanService: service,
          onProductAdded: (_) => true,
          scannerViewBuilder: (_, __, onPermError) {
            triggerError = onPermError;
            return const SizedBox.expand();
          },
        ),
      ),
    );

    triggerError();
    await tester.pumpAndSettle();
    expect(find.byKey(const Key('scan-retry-camera')), findsOneWidget);
  });
}
