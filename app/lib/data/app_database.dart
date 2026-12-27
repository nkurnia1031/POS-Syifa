import 'dart:io';
import 'package:drift/drift.dart';
import 'package:drift/native.dart';
import 'package:path/path.dart' as p;
import 'package:path_provider/path_provider.dart';
import '../theme/pos_theme.dart';

part 'app_database.g.dart';

/// Produk Katalog (baik ber-barcode maupun tanpa barcode seperti sayur/ikan/bumbu)
/// dengan foto lokal opsional, satuan, HPP opsional, dan stok desimal berbasis batch FEFO.
class CatalogProducts extends Table {
  TextColumn get id => text()();
  TextColumn get barcode => text().nullable().unique()();
  TextColumn get name => text()();
  TextColumn get category => text()();
  TextColumn get unit => text().withDefault(const Constant('pcs'))();
  TextColumn get imagePath => text().nullable()();
  IntColumn get sellPrice => integer()();
  IntColumn get costPrice => integer().nullable()();
  BoolColumn get trackStock => boolean().withDefault(const Constant(false))();
  RealColumn get stockQty => real().withDefault(const Constant(0.0))();
  DateTimeColumn get updatedAt => dateTime()();

  @override
  Set<Column> get primaryKey => {id};
}

/// Batch Stok Kadaluarsa per kulakan untuk pelacakan FEFO (First Expired, First Out).
class ProductStockBatches extends Table {
  TextColumn get id => text()();
  TextColumn get productId => text()();
  RealColumn get qtyRemaining => real()();
  DateTimeColumn get expiresAt => dateTime().nullable()();
  DateTimeColumn get receivedAt => dateTime()();
  TextColumn get note => text().nullable()();

  @override
  Set<Column> get primaryKey => {id};
}

/// Sumber Saldo untuk transaksi Jasa Saldo & pembayaran Transfer/QRIS.
class BalanceSources extends Table {
  TextColumn get id => text()();
  TextColumn get name => text()();
  IntColumn get balance => integer().withDefault(const Constant(0))();
  DateTimeColumn get updatedAt => dateTime()();

  @override
  Set<Column> get primaryKey => {id};
}

/// Pelanggan khusus pelacakan riwayat dan pelunasan Kasbon.
class Customers extends Table {
  TextColumn get id => text()();
  TextColumn get name => text()();
  TextColumn get phone => text().nullable()();
  DateTimeColumn get updatedAt => dateTime()();

  @override
  Set<Column> get primaryKey => {id};
}

/// Posisi Kas Tunai laci toko.
class CashDrawers extends Table {
  TextColumn get id => text()();
  IntColumn get balance => integer().withDefault(const Constant(0))();
  DateTimeColumn get updatedAt => dateTime()();

  @override
  Set<Column> get primaryKey => {id};
}

/// Transaksi Kasir Toko (append-only berbasis UUID v4).
class StoreTransactions extends Table {
  TextColumn get id => text()();
  TextColumn get paymentMethod => text()(); // cash | transfer | kasbon
  TextColumn get balanceSourceId => text().nullable()();
  TextColumn get customerId => text().nullable()();
  IntColumn get subtotalAmount => integer().withDefault(const Constant(0))();
  IntColumn get discountAmount => integer().withDefault(const Constant(0))();
  IntColumn get totalAmount => integer()();
  IntColumn get paidAmount => integer()();
  IntColumn get changeAmount => integer().withDefault(const Constant(0))();
  TextColumn get status => text().withDefault(const Constant('completed'))(); // completed | voided
  TextColumn get voidReason => text().nullable()();
  DateTimeColumn get voidedAt => dateTime().nullable()();
  TextColumn get deviceLabel => text().withDefault(const Constant('HP 1'))();
  DateTimeColumn get createdAt => dateTime()();
  BoolColumn get synced => boolean().withDefault(const Constant(false))();

  @override
  Set<Column> get primaryKey => {id};
}

/// Item di dalam satu transaksi Kasir Toko (Produk Katalog atau Produk Nominal Bebas).
class StoreTransactionItems extends Table {
  TextColumn get id => text()();
  TextColumn get transactionId => text()();
  TextColumn get itemType => text()(); // catalog | nominal_bebas
  TextColumn get productId => text().nullable()();
  TextColumn get label => text()();
  TextColumn get category => text()();
  TextColumn get unit => text().withDefault(const Constant('pcs'))();
  IntColumn get unitPrice => integer()();
  RealColumn get qty => real().withDefault(const Constant(1.0))();
  IntColumn get subtotal => integer()();

  @override
  Set<Column> get primaryKey => {id};
}

/// Transaksi Jasa Saldo terpisah dari omzet Kasir Toko (append-only UUID v4).
class BalanceServiceTransactions extends Table {
  TextColumn get id => text()();
  TextColumn get serviceType => text()(); // top_up_transfer | tarik_tunai
  TextColumn get balanceSourceId => text()();
  TextColumn get customerId => text().nullable()();
  IntColumn get principalAmount => integer()();
  IntColumn get adminFee => integer()();
  TextColumn get paymentMethod => text().withDefault(const Constant('cash'))();
  TextColumn get note => text().nullable()();
  TextColumn get status => text().withDefault(const Constant('completed'))(); // completed | voided
  TextColumn get voidReason => text().nullable()();
  DateTimeColumn get voidedAt => dateTime().nullable()();
  TextColumn get deviceLabel => text().withDefault(const Constant('HP 1'))();
  DateTimeColumn get createdAt => dateTime()();
  BoolColumn get synced => boolean().withDefault(const Constant(false))();

  @override
  Set<Column> get primaryKey => {id};
}

/// Catatan Kasbon pelanggan (mendukung cicil sebagian hingga lunas).
class KasbonEntries extends Table {
  TextColumn get id => text()();
  TextColumn get customerId => text()();
  TextColumn get originType => text()(); // store | jasa_saldo
  TextColumn get originTxId => text()();
  IntColumn get originalAmount => integer()();
  IntColumn get remainingAmount => integer()();
  TextColumn get status => text().withDefault(const Constant('active'))(); // active | paid
  TextColumn get note => text().nullable()();
  DateTimeColumn get createdAt => dateTime()();
  DateTimeColumn get updatedAt => dateTime()();
  BoolColumn get synced => boolean().withDefault(const Constant(false))();

  @override
  Set<Column> get primaryKey => {id};
}

/// Riwayat pembayaran cicil atau pelunasan Kasbon (append-only UUID v4).
class KasbonPayments extends Table {
  TextColumn get id => text()();
  TextColumn get kasbonId => text()();
  TextColumn get customerId => text()();
  IntColumn get amount => integer()();
  TextColumn get targetType => text()(); // cash_drawer | balance_source
  TextColumn get targetId => text()();
  DateTimeColumn get createdAt => dateTime()();
  BoolColumn get synced => boolean().withDefault(const Constant(false))();

  @override
  Set<Column> get primaryKey => {id};
}

/// Catatan mutasi arus Kas Tunai dan Saldo Digital agar selalu dapat diaudit.
class CashMovements extends Table {
  TextColumn get id => text()();
  TextColumn get targetType => text()(); // cash_drawer | balance_source
  TextColumn get targetId => text()();
  IntColumn get deltaAmount => integer()();
  TextColumn get sourceRefId => text()();
  TextColumn get note => text()();
  DateTimeColumn get createdAt => dateTime()();

  @override
  Set<Column> get primaryKey => {id};
}

class StoreSettings extends Table {
  TextColumn get id => text()();
  TextColumn get storeName => text().withDefault(const Constant('TOKO SYIFA'))();
  TextColumn get storeSubtitle =>
      text().withDefault(const Constant('Sembako, Sayur & Jasa Saldo'))();
  TextColumn get storeAddress =>
      text().withDefault(const Constant('Jl. Pasar Baru No. 12, Banjar'))();
  TextColumn get storePhone =>
      text().withDefault(const Constant('0812-3456-7890'))();
  TextColumn get receiptFooter =>
      text().withDefault(const Constant('Terima kasih sudah berbelanja'))();
  TextColumn get printerName =>
      text().withDefault(const Constant('RPP02N Thermal 58mm'))();
  DateTimeColumn get updatedAt => dateTime().withDefault(currentDateAndTime)();

  @override
  Set<Column> get primaryKey => {id};
}

class CashReconciliations extends Table {
  TextColumn get id => text()();
  IntColumn get systemCashBalance => integer()();
  IntColumn get physicalCashAmount => integer()();
  IntColumn get differenceAmount => integer()();
  TextColumn get note => text().nullable()();
  DateTimeColumn get createdAt => dateTime()();

  @override
  Set<Column> get primaryKey => {id};
}

@DriftDatabase(
  tables: [
    CatalogProducts,
    ProductStockBatches,
    BalanceSources,
    Customers,
    CashDrawers,
    StoreTransactions,
    StoreTransactionItems,
    BalanceServiceTransactions,
    KasbonEntries,
    KasbonPayments,
    CashMovements,
    StoreSettings,
    CashReconciliations,
  ],
)
class AppDatabase extends _$AppDatabase {
  static const String mainCashDrawerId = 'cash-main';

  AppDatabase([QueryExecutor? executor]) : super(executor ?? _openConnection());

  factory AppDatabase.inMemory() => AppDatabase(NativeDatabase.memory());

  @override
  int get schemaVersion => 5;

  @override
  MigrationStrategy get migration => MigrationStrategy(
        onCreate: (m) async => m.createAll(),
        onUpgrade: (m, from, to) async {
          if (from < 2) {
            await m.addColumn(catalogProducts, catalogProducts.unit);
            await m.addColumn(catalogProducts, catalogProducts.imagePath);
            await m.addColumn(storeTransactionItems, storeTransactionItems.unit);
            await m.createTable(productStockBatches);
          }
          if (from < 3) {
            await m.addColumn(storeTransactions, storeTransactions.subtotalAmount);
            await m.addColumn(storeTransactions, storeTransactions.discountAmount);
          }
          if (from < 4) {
            await m.createTable(storeSettings);
          }
          if (from < 5) {
            await m.addColumn(storeTransactions, storeTransactions.status);
            await m.addColumn(storeTransactions, storeTransactions.voidReason);
            await m.addColumn(storeTransactions, storeTransactions.voidedAt);
            await m.addColumn(storeTransactions, storeTransactions.deviceLabel);
            await m.addColumn(
                balanceServiceTransactions, balanceServiceTransactions.status);
            await m.addColumn(balanceServiceTransactions,
                balanceServiceTransactions.voidReason);
            await m.addColumn(balanceServiceTransactions,
                balanceServiceTransactions.voidedAt);
            await m.addColumn(balanceServiceTransactions,
                balanceServiceTransactions.deviceLabel);
            await m.createTable(cashReconciliations);
          }
        },
      );

  (DateTime, DateTime) _todayRange() {
    final now = DateTime.now();
    final start = DateTime(now.year, now.month, now.day);
    final end = DateTime(now.year, now.month, now.day + 1);
    return (start, end);
  }

  /// Mengisi data awal realistis Toko Syifa secara idempoten per tabel.
  Future<void> seedDemoDataIfEmpty() async {
    final now = DateTime.now();
    final today = DateTime(now.year, now.month, now.day);

    final hasProducts =
        (await (select(catalogProducts)..limit(1)).get()).isNotEmpty;
    final hasBatches =
        (await (select(productStockBatches)..limit(1)).get()).isNotEmpty;
    final hasSources =
        (await (select(balanceSources)..limit(1)).get()).isNotEmpty;
    final hasCustomers = (await (select(customers)..limit(1)).get()).isNotEmpty;
    final hasCash = (await (select(cashDrawers)..limit(1)).get()).isNotEmpty;

    await batch((b) {
      if (!hasProducts) {
        b.insertAll(
          catalogProducts,
          [
            CatalogProductsCompanion.insert(
              id: 'prod-beras-5kg',
              barcode: const Value('8991002100011'),
              name: 'Beras Ramos 5kg',
              category: PosCategories.sembako,
              unit: const Value(PosUnits.pcs),
              imagePath: const Value('assets/products/beras_ramos_5kg.jpg'),
              sellPrice: 68000,
              costPrice: const Value(62000),
              trackStock: const Value(true),
              stockQty: const Value(18.0),
              updatedAt: now,
            ),
            CatalogProductsCompanion.insert(
              id: 'prod-minyak-1l',
              barcode: const Value('8991002100028'),
              name: 'Minyak Goreng 1L',
              category: PosCategories.sembako,
              unit: const Value(PosUnits.liter),
              imagePath: const Value('assets/products/minyak_goreng_1l.jpg'),
              sellPrice: 18000,
              costPrice: const Value(16000),
              trackStock: const Value(true),
              stockQty: const Value(24.0),
              updatedAt: now,
            ),
            CatalogProductsCompanion.insert(
              id: 'prod-indomie-goreng',
              barcode: const Value('8991002100035'),
              name: 'Indomie Goreng',
              category: PosCategories.jajanan,
              unit: const Value(PosUnits.bungkus),
              imagePath: const Value('assets/products/indomie_goreng.jpg'),
              sellPrice: 3500,
              costPrice: const Value(3000),
              trackStock: const Value(false),
              stockQty: const Value(0.0),
              updatedAt: now,
            ),
            CatalogProductsCompanion.insert(
              id: 'prod-gula-1kg',
              barcode: const Value('8991002100042'),
              name: 'Gula Pasir 1kg',
              category: PosCategories.sembako,
              unit: const Value(PosUnits.kg),
              imagePath: const Value('assets/products/gula_pasir_1kg.jpg'),
              sellPrice: 17500,
              costPrice: const Value(15800),
              trackStock: const Value(true),
              stockQty: const Value(15.0),
              updatedAt: now,
            ),
            CatalogProductsCompanion.insert(
              id: 'prod-teh-pucuk',
              barcode: const Value('8991002100059'),
              name: 'Teh Pucuk 350ml',
              category: PosCategories.jajanan,
              unit: const Value(PosUnits.pcs),
              imagePath: const Value('assets/products/teh_pucuk.jpg'),
              sellPrice: 4000,
              costPrice: const Value(3200),
              trackStock: const Value(false),
              stockQty: const Value(0.0),
              updatedAt: now,
            ),
            CatalogProductsCompanion.insert(
              id: 'prod-bawang-merah',
              barcode: const Value(null),
              name: 'Bawang Merah',
              category: PosCategories.sayuranIkan,
              unit: const Value(PosUnits.kg),
              imagePath: const Value('assets/products/bawang_merah.jpg'),
              sellPrice: 40000,
              costPrice: const Value(34000),
              trackStock: const Value(true),
              stockQty: const Value(5.0),
              updatedAt: now,
            ),
            CatalogProductsCompanion.insert(
              id: 'prod-kangkung',
              barcode: const Value(null),
              name: 'Kangkung Segar',
              category: PosCategories.sayuranIkan,
              unit: const Value(PosUnits.ikat),
              imagePath: const Value('assets/products/kangkung.jpg'),
              sellPrice: 5000,
              costPrice: const Value(3500),
              trackStock: const Value(true),
              stockQty: const Value(12.0),
              updatedAt: now,
            ),
            CatalogProductsCompanion.insert(
              id: 'prod-ikan-lele',
              barcode: const Value(null),
              name: 'Ikan Lele Segar',
              category: PosCategories.sayuranIkan,
              unit: const Value(PosUnits.kg),
              imagePath: const Value('assets/products/ikan_lele.jpg'),
              sellPrice: 28000,
              costPrice: const Value(23000),
              trackStock: const Value(true),
              stockQty: const Value(4.0),
              updatedAt: now,
            ),
          ],
          mode: InsertMode.insertOrIgnore,
        );
      }

      if (!hasBatches) {
        b.insertAll(
          productStockBatches,
          [
            ProductStockBatchesCompanion.insert(
              id: 'batch-beras-1',
              productId: 'prod-beras-5kg',
              qtyRemaining: 18.0,
              expiresAt: Value(today.add(const Duration(days: 120))),
              receivedAt: now,
              note: const Value('Stok awal gudang'),
            ),
            ProductStockBatchesCompanion.insert(
              id: 'batch-minyak-1',
              productId: 'prod-minyak-1l',
              qtyRemaining: 6.0,
              expiresAt: Value(today.add(const Duration(days: 10))),
              receivedAt: now.subtract(const Duration(days: 30)),
              note: const Value('Kulakan lama'),
            ),
            ProductStockBatchesCompanion.insert(
              id: 'batch-minyak-2',
              productId: 'prod-minyak-1l',
              qtyRemaining: 18.0,
              expiresAt: Value(today.add(const Duration(days: 90))),
              receivedAt: now,
              note: const Value('Kulakan baru'),
            ),
            ProductStockBatchesCompanion.insert(
              id: 'batch-gula-1',
              productId: 'prod-gula-1kg',
              qtyRemaining: 15.0,
              expiresAt: Value(today.add(const Duration(days: 60))),
              receivedAt: now,
              note: const Value('Stok awal'),
            ),
            ProductStockBatchesCompanion.insert(
              id: 'batch-bawang-1',
              productId: 'prod-bawang-merah',
              qtyRemaining: 5.0,
              expiresAt: Value(today.add(const Duration(days: 7))),
              receivedAt: now,
              note: const Value('Pasar pagi'),
            ),
            ProductStockBatchesCompanion.insert(
              id: 'batch-kangkung-1',
              productId: 'prod-kangkung',
              qtyRemaining: 12.0,
              expiresAt: Value(today.add(const Duration(days: 2))),
              receivedAt: now,
              note: const Value('Sayur segar pagi'),
            ),
            ProductStockBatchesCompanion.insert(
              id: 'batch-lele-1',
              productId: 'prod-ikan-lele',
              qtyRemaining: 4.0,
              expiresAt: Value(today.add(const Duration(days: 1))),
              receivedAt: now,
              note: const Value('Kolam segar'),
            ),
          ],
          mode: InsertMode.insertOrIgnore,
        );
      }

      if (!hasSources) {
        b.insertAll(
          balanceSources,
          [
            BalanceSourcesCompanion.insert(
              id: 'src-dana',
              name: 'DANA',
              balance: const Value(1500000),
              updatedAt: now,
            ),
            BalanceSourcesCompanion.insert(
              id: 'src-bank',
              name: 'Bank / Transfer',
              balance: const Value(2000000),
              updatedAt: now,
            ),
          ],
          mode: InsertMode.insertOrIgnore,
        );
      }

      if (!hasCustomers) {
        b.insertAll(
          customers,
          [
            CustomersCompanion.insert(
              id: 'cust-bu-sari',
              name: 'Bu Sari',
              phone: const Value('081234567890'),
              updatedAt: now,
            ),
            CustomersCompanion.insert(
              id: 'cust-pak-hendra',
              name: 'Pak Hendra',
              phone: const Value('081298765432'),
              updatedAt: now,
            ),
          ],
          mode: InsertMode.insertOrIgnore,
        );
      }

      if (!hasCash) {
        b.insert(
          cashDrawers,
          CashDrawersCompanion.insert(
            id: mainCashDrawerId,
            balance: const Value(500000),
            updatedAt: now,
          ),
          mode: InsertMode.insertOrIgnore,
        );
      }
    });
  }

  Future<List<CatalogProduct>> getAllProducts() =>
      (select(catalogProducts)..orderBy([(t) => OrderingTerm.asc(t.name)])).get();

  Future<CatalogProduct?> getProductById(String id) =>
      (select(catalogProducts)..where((t) => t.id.equals(id))).getSingleOrNull();

  Future<CatalogProduct?> getProductByBarcode(String barcode) =>
      (select(catalogProducts)
            ..where((t) => t.barcode.equals(barcode))
            ..limit(1))
          .getSingleOrNull();

  Future<void> insertCatalogProduct(CatalogProductsCompanion entry) =>
      into(catalogProducts).insert(entry);

  Future<void> upsertCatalogProduct(CatalogProductsCompanion entry) =>
      into(catalogProducts).insertOnConflictUpdate(entry);

  Future<int> deleteCatalogProduct(String id) =>
      (delete(catalogProducts)..where((t) => t.id.equals(id))).go();

  Future<List<ProductStockBatch>> getActiveStockBatchesForProduct(
    String productId,
  ) async {
    final rows = await (select(productStockBatches)
          ..where(
            (t) =>
                t.productId.equals(productId) &
                t.qtyRemaining.isBiggerThanValue(0.0),
          ))
        .get();
    rows.sort((a, b) {
      if (a.expiresAt == null && b.expiresAt == null) {
        return a.receivedAt.compareTo(b.receivedAt);
      }
      if (a.expiresAt == null) return 1;
      if (b.expiresAt == null) return -1;
      final cmp = a.expiresAt!.compareTo(b.expiresAt!);
      if (cmp != 0) return cmp;
      return a.receivedAt.compareTo(b.receivedAt);
    });
    return rows;
  }

  Future<List<ProductStockBatch>> getAllActiveStockBatches() =>
      (select(productStockBatches)
            ..where((t) => t.qtyRemaining.isBiggerThanValue(0.0)))
          .get();

  Future<void> insertStockBatch(ProductStockBatchesCompanion entry) =>
      into(productStockBatches).insert(entry);

  Future<int> deleteStockBatchesForProduct(String productId) =>
      (delete(productStockBatches)
            ..where((t) => t.productId.equals(productId)))
          .go();

  Future<List<BalanceSource>> getAllBalanceSources() =>
      (select(balanceSources)..orderBy([(t) => OrderingTerm.asc(t.name)])).get();

  Future<BalanceSource?> getBalanceSourceById(String id) =>
      (select(balanceSources)..where((t) => t.id.equals(id))).getSingleOrNull();

  Future<void> upsertBalanceSource(BalanceSourcesCompanion entry) =>
      into(balanceSources).insertOnConflictUpdate(entry);

  Future<List<Customer>> getAllCustomers() =>
      (select(customers)..orderBy([(t) => OrderingTerm.asc(t.name)])).get();

  Future<Customer?> getCustomerById(String id) =>
      (select(customers)..where((t) => t.id.equals(id))).getSingleOrNull();

  Future<void> insertCustomer(CustomersCompanion entry) =>
      into(customers).insert(entry);

  Future<int> getCashDrawerBalance() async {
    final row = await (select(cashDrawers)
          ..where((t) => t.id.equals(mainCashDrawerId)))
        .getSingleOrNull();
    return row?.balance ?? 0;
  }

  Future<List<StoreTransaction>> getAllStoreTransactions() =>
      (select(storeTransactions)
            ..orderBy([(t) => OrderingTerm.desc(t.createdAt)]))
          .get();

  Future<List<StoreTransaction>> getTodayStoreTransactions() {
    final (start, end) = _todayRange();
    return (select(storeTransactions)
          ..where(
            (t) =>
                t.createdAt.isBiggerOrEqualValue(start) &
                t.createdAt.isSmallerThanValue(end),
          )
          ..orderBy([(t) => OrderingTerm.desc(t.createdAt)]))
        .get();
  }

  Future<StoreTransaction?> getStoreTransactionById(String id) =>
      (select(storeTransactions)..where((t) => t.id.equals(id)))
          .getSingleOrNull();

  Future<List<StoreTransactionItem>> getStoreTransactionItems(String txId) =>
      (select(storeTransactionItems)
            ..where((t) => t.transactionId.equals(txId)))
          .get();

  Future<BalanceServiceTransaction?> getBalanceServiceTransactionById(
          String id) =>
      (select(balanceServiceTransactions)..where((t) => t.id.equals(id)))
          .getSingleOrNull();

  Future<List<BalanceServiceTransaction>> getAllBalanceServiceTransactions() =>
      (select(balanceServiceTransactions)
            ..orderBy([(t) => OrderingTerm.desc(t.createdAt)]))
          .get();

  Future<List<BalanceServiceTransaction>> getTodayBalanceServiceTransactions() {
    final (start, end) = _todayRange();
    return (select(balanceServiceTransactions)
          ..where(
            (t) =>
                t.createdAt.isBiggerOrEqualValue(start) &
                t.createdAt.isSmallerThanValue(end),
          )
          ..orderBy([(t) => OrderingTerm.desc(t.createdAt)]))
        .get();
  }

  Future<List<KasbonEntry>> getAllKasbonEntries() =>
      (select(kasbonEntries)..orderBy([(t) => OrderingTerm.desc(t.createdAt)]))
          .get();

  Future<List<KasbonEntry>> getActiveKasbonEntries() =>
      (select(kasbonEntries)
            ..where((t) => t.status.equals('active'))
            ..orderBy([(t) => OrderingTerm.desc(t.createdAt)]))
          .get();

  Future<List<KasbonEntry>> getKasbonEntriesByCustomer(String customerId) =>
      (select(kasbonEntries)
            ..where((t) => t.customerId.equals(customerId))
            ..orderBy([(t) => OrderingTerm.desc(t.createdAt)]))
          .get();

  Future<KasbonEntry?> getKasbonById(String id) =>
      (select(kasbonEntries)..where((t) => t.id.equals(id))).getSingleOrNull();

  Future<List<KasbonPayment>> getKasbonPaymentsByKasbon(String kasbonId) =>
      (select(kasbonPayments)
            ..where((t) => t.kasbonId.equals(kasbonId))
            ..orderBy([(t) => OrderingTerm.desc(t.createdAt)]))
          .get();

  Future<List<KasbonPayment>> getKasbonPaymentsByCustomer(String customerId) =>
      (select(kasbonPayments)
            ..where((t) => t.customerId.equals(customerId))
            ..orderBy([(t) => OrderingTerm.desc(t.createdAt)]))
          .get();

  Future<List<KasbonPayment>> getTodayKasbonPayments() {
    final (start, end) = _todayRange();
    return (select(kasbonPayments)
          ..where(
            (t) =>
                t.createdAt.isBiggerOrEqualValue(start) &
                t.createdAt.isSmallerThanValue(end),
          )
          ..orderBy([(t) => OrderingTerm.desc(t.createdAt)]))
        .get();
  }

  Future<List<CashMovement>> getAllCashMovements() =>
      (select(cashMovements)..orderBy([(t) => OrderingTerm.desc(t.createdAt)]))
          .get();


  Future<List<StoreTransaction>> getStoreTransactionsInRange(
    DateTime start,
    DateTime end,
  ) {
    return (select(storeTransactions)
          ..where((t) =>
              t.createdAt.isBiggerOrEqualValue(start) &
              t.createdAt.isSmallerThanValue(end))
          ..orderBy([(t) => OrderingTerm.desc(t.createdAt)]))
        .get();
  }

  Future<List<BalanceServiceTransaction>> getBalanceServiceTransactionsInRange(
    DateTime start,
    DateTime end,
  ) {
    return (select(balanceServiceTransactions)
          ..where((t) =>
              t.createdAt.isBiggerOrEqualValue(start) &
              t.createdAt.isSmallerThanValue(end))
          ..orderBy([(t) => OrderingTerm.desc(t.createdAt)]))
        .get();
  }

  Future<List<CashMovement>> getCashMovementsInRange(
    DateTime start,
    DateTime end,
  ) {
    return (select(cashMovements)
          ..where((t) =>
              t.createdAt.isBiggerOrEqualValue(start) &
              t.createdAt.isSmallerThanValue(end))
          ..orderBy([(t) => OrderingTerm.desc(t.createdAt)]))
        .get();
  }

  Future<List<KasbonPayment>> getKasbonPaymentsInRange(
    DateTime start,
    DateTime end,
  ) {
    return (select(kasbonPayments)
          ..where((t) =>
              t.createdAt.isBiggerOrEqualValue(start) &
              t.createdAt.isSmallerThanValue(end))
          ..orderBy([(t) => OrderingTerm.desc(t.createdAt)]))
        .get();
  }

  Future<void> insertCashReconciliation(CashReconciliationsCompanion entry) =>
      into(cashReconciliations).insert(entry);

  Future<List<CashReconciliation>> getAllCashReconciliations() =>
      (select(cashReconciliations)
            ..orderBy([(t) => OrderingTerm.desc(t.createdAt)]))
          .get();

  static const String defaultStoreSettingId = 'default';

  Future<StoreSetting> getStoreSettings() async {
    final existing = await (select(storeSettings)
          ..where((t) => t.id.equals(defaultStoreSettingId)))
        .getSingleOrNull();
    if (existing != null) return existing;
    final companion = StoreSettingsCompanion.insert(
      id: defaultStoreSettingId,
    );
    await into(storeSettings).insertOnConflictUpdate(companion);
    return (select(storeSettings)
          ..where((t) => t.id.equals(defaultStoreSettingId)))
        .getSingle();
  }

  Future<StoreSetting> saveStoreSettings({
    required String storeName,
    required String storeSubtitle,
    required String storeAddress,
    required String storePhone,
    required String receiptFooter,
    required String printerName,
  }) async {
    await into(storeSettings).insertOnConflictUpdate(
      StoreSettingsCompanion.insert(
        id: defaultStoreSettingId,
        storeName: Value(storeName),
        storeSubtitle: Value(storeSubtitle),
        storeAddress: Value(storeAddress),
        storePhone: Value(storePhone),
        receiptFooter: Value(receiptFooter),
        printerName: Value(printerName),
        updatedAt: Value(DateTime.now()),
      ),
    );
    return getStoreSettings();
  }
}

LazyDatabase _openConnection() {
  return LazyDatabase(() async {
    final dir = await getApplicationDocumentsDirectory();
    final file = File(p.join(dir.path, 'pos_syifa.sqlite'));
    return NativeDatabase.createInBackground(file);
  });
}
