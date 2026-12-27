import 'package:flutter_test/flutter_test.dart';
import 'package:pos_syifa/data/app_database.dart';

void main() {
  late AppDatabase db;

  setUp(() {
    db = AppDatabase.inMemory();
  });

  tearDown(() async {
    await db.close();
  });

  test('seedDemoDataIfEmpty mengisi Produk Katalog, Batch Stok, Sumber Saldo, Pelanggan, dan Kas Tunai', () async {
    await db.seedDemoDataIfEmpty();

    final products = await db.getAllProducts();
    final sources = await db.getAllBalanceSources();
    final customers = await db.getAllCustomers();
    final cash = await db.getCashDrawerBalance();
    final minyakBatches = await db.getActiveStockBatches('prod-minyak-1l');
    final bawangBatches = await db.getActiveStockBatches('prod-bawang-merah');

    expect(products.length, 8);
    expect(products.any((p) => p.name == 'Beras Ramos 5kg' && p.trackStock), isTrue);
    expect(products.any((p) => p.name == 'Indomie Goreng' && !p.trackStock), isTrue);
    expect(products.any((p) => p.name == 'Bawang Merah' && p.barcode == null && p.unit == 'kg'), isTrue);
    expect(products.any((p) => p.name == 'Kangkung Segar' && p.barcode == null && p.unit == 'ikat'), isTrue);
    expect(products.any((p) => p.name == 'Ikan Lele Segar' && p.barcode == null && p.unit == 'kg'), isTrue);
    expect(minyakBatches.length, 2);
    expect(bawangBatches.length, 1);
    expect(sources.map((s) => s.name), containsAll(['DANA', 'Bank / Transfer']));
    expect(customers.any((c) => c.name == 'Bu Sari'), isTrue);
    expect(cash, 500000);
  });

  test('seedDemoDataIfEmpty tetap idempoten walau tabel katalog dikosongkan ulang', () async {
    await db.seedDemoDataIfEmpty();
    await db.delete(db.catalogProducts).go();
    await db.seedDemoDataIfEmpty();

    final products = await db.getAllProducts();
    final sources = await db.getAllBalanceSources();
    expect(products.length, 8);
    expect(sources.length, 2);
  });
}
