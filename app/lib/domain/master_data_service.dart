import 'package:drift/drift.dart';
import 'package:uuid/uuid.dart';
import '../data/app_database.dart';
import '../theme/pos_theme.dart';
import 'store_checkout_service.dart';

class DailyReportSummary {
  final int todayStoreTurnover;
  final int todayStoreTxCount;
  final int todayJasaSaldoProfit;
  final int todayJasaSaldoTxCount;
  final int cashBalance;
  final List<BalanceSource> balanceSources;
  final int totalActiveKasbon;
  final int todayKasbonPayments;

  const DailyReportSummary({
    required this.todayStoreTurnover,
    required this.todayStoreTxCount,
    required this.todayJasaSaldoProfit,
    required this.todayJasaSaldoTxCount,
    required this.cashBalance,
    required this.balanceSources,
    required this.totalActiveKasbon,
    this.todayKasbonPayments = 0,
  });

  int get totalDigitalBalance =>
      balanceSources.fold<int>(0, (sum, s) => sum + s.balance);
}

class ProductExpirySummary {
  final String productId;
  final DateTime? nearestExpiry;
  final ExpiryBadgeStatus status;
  final int activeBatchCount;
  final double totalBatchQty;

  const ProductExpirySummary({
    required this.productId,
    required this.nearestExpiry,
    required this.status,
    required this.activeBatchCount,
    required this.totalBatchQty,
  });
}

/// Seam publik Laporan Harian Pemilik & Kelola Master Data (Produk Katalog, Batch Stok FEFO & Sumber Saldo).

enum ReportPeriod { today, last7Days, thisMonth }

class TopSellingProduct {
  final String label;
  final String unit;
  final double totalQty;
  final int totalRevenue;

  const TopSellingProduct({
    required this.label,
    required this.unit,
    required this.totalQty,
    required this.totalRevenue,
  });
}

class UnifiedTransactionRecord {
  final String id;
  final String kind; // store | jasa_saldo | kasbon_payment | cash_movement
  final String title;
  final String subtitle;
  final int amount;
  final String status; // completed | voided
  final String deviceLabel;
  final String syncLabel;
  final DateTime createdAt;

  const UnifiedTransactionRecord({
    required this.id,
    required this.kind,
    required this.title,
    required this.subtitle,
    required this.amount,
    this.status = 'completed',
    this.deviceLabel = 'HP 1',
    this.syncLabel = 'Tersinkron',
    required this.createdAt,
  });
}

class PeriodReportData {
  final ReportPeriod period;
  final int storeTurnover;
  final int storeGrossProfit;
  final int storeTxCount;
  final int jasaSaldoProfit;
  final int jasaSaldoTxCount;
  final int cashBalance;
  final int totalActiveKasbon;
  final int totalDigitalBalance;
  final int manualCashIn;
  final int manualCashOut;
  final List<TopSellingProduct> topSelling;
  final List<UnifiedTransactionRecord> transactions;

  const PeriodReportData({
    required this.period,
    required this.storeTurnover,
    required this.storeGrossProfit,
    required this.storeTxCount,
    required this.jasaSaldoProfit,
    required this.jasaSaldoTxCount,
    required this.cashBalance,
    required this.totalActiveKasbon,
    required this.totalDigitalBalance,
    required this.manualCashIn,
    required this.manualCashOut,
    required this.topSelling,
    required this.transactions,
  });
}

class MasterDataService {
  final AppDatabase _db;
  static const Uuid _uuid = Uuid();

  MasterDataService(this._db);

  Future<DailyReportSummary> getDailyReport() async {
    final todayStoreTxs = await _db.getTodayStoreTransactions();
    final todayJasaTxs = await _db.getTodayBalanceServiceTransactions();
    final todayKasbonPay = await _db.getTodayKasbonPayments();
    final cash = await _db.getCashDrawerBalance();
    final sources = await _db.getAllBalanceSources();
    final activeKasbon = await _db.getActiveKasbonEntries();

    return DailyReportSummary(
      todayStoreTurnover:
          todayStoreTxs.fold<int>(0, (sum, tx) => sum + tx.totalAmount),
      todayStoreTxCount: todayStoreTxs.length,
      todayJasaSaldoProfit:
          todayJasaTxs.fold<int>(0, (sum, tx) => sum + tx.adminFee),
      todayJasaSaldoTxCount: todayJasaTxs.length,
      cashBalance: cash,
      balanceSources: sources,
      totalActiveKasbon:
          activeKasbon.fold<int>(0, (sum, e) => sum + e.remainingAmount),
      todayKasbonPayments:
          todayKasbonPay.fold<int>(0, (sum, p) => sum + p.amount),
    );
  }

  Future<List<ProductStockBatch>> getProductBatches(String productId) =>
      _db.getActiveStockBatchesForProduct(productId);

  Future<Map<String, ProductExpirySummary>> getProductExpirySummaries({
    DateTime? now,
  }) async {
    final batches = await _db.getAllActiveStockBatches();
    final grouped = <String, List<ProductStockBatch>>{};
    for (final b in batches) {
      grouped.putIfAbsent(b.productId, () => []).add(b);
    }

    final result = <String, ProductExpirySummary>{};
    for (final entry in grouped.entries) {
      final list = entry.value;
      DateTime? nearest;
      double totalQty = 0;
      for (final b in list) {
        totalQty += b.qtyRemaining;
        if (b.expiresAt != null) {
          if (nearest == null || b.expiresAt!.isBefore(nearest)) {
            nearest = b.expiresAt;
          }
        }
      }
      result[entry.key] = ProductExpirySummary(
        productId: entry.key,
        nearestExpiry: nearest,
        status: classifyExpiryStatus(nearest, now: now),
        activeBatchCount: list.length,
        totalBatchQty: totalQty,
      );
    }
    return result;
  }

  Future<CatalogProduct> saveCatalogProduct({
    String? id,
    required String name,
    String? barcode,
    required String category,
    String unit = PosUnits.pcs,
    String? imagePath,
    required int sellPrice,
    int? costPrice,
    required bool trackStock,
    required double stockQty,
    DateTime? initialExpiryDate,
  }) async {
    final cleanName = name.trim();
    final cleanBarcode = barcode?.trim();
    final normalizedBarcode =
        cleanBarcode == null || cleanBarcode.isEmpty ? null : cleanBarcode;
    final cleanUnit = unit.trim().isEmpty ? PosUnits.pcs : unit.trim();
    final cleanImage = imagePath?.trim();
    final normalizedImage =
        cleanImage == null || cleanImage.isEmpty ? null : cleanImage;

    if (cleanName.isEmpty) {
      throw ArgumentError('Nama produk tidak boleh kosong.');
    }
    if (sellPrice <= 0) {
      throw ArgumentError('Harga jual harus lebih dari Rp0.');
    }
    if (costPrice != null && costPrice < 0) {
      throw ArgumentError('Harga modal (HPP) tidak boleh negatif.');
    }
    if (stockQty < 0) {
      throw ArgumentError('Stok tidak boleh negatif.');
    }

    final targetId = id ?? 'prod-${_uuid.v4()}';
    final now = DateTime.now();

    return _db.transaction(() async {
      if (normalizedBarcode != null) {
        final existing = await _db.getProductByBarcode(normalizedBarcode);
        if (existing != null && existing.id != targetId) {
          throw ArgumentError(
            'Barcode sudah dipakai oleh ${existing.name}.',
          );
        }
      }

      final previous = id != null ? await _db.getProductById(id) : null;
      final existingBatches =
          previous != null ? await _db.getActiveStockBatchesForProduct(targetId) : const <ProductStockBatch>[];
      final resolvedStockQty =
          trackStock ? stockQty : (previous?.stockQty ?? 0.0);

      await _db.upsertCatalogProduct(
        CatalogProductsCompanion(
          id: Value(targetId),
          barcode: Value(normalizedBarcode),
          name: Value(cleanName),
          category: Value(category),
          unit: Value(cleanUnit),
          imagePath: Value(normalizedImage),
          sellPrice: Value(sellPrice),
          costPrice: Value(costPrice),
          trackStock: Value(trackStock),
          stockQty: Value(resolvedStockQty),
          updatedAt: Value(now),
        ),
      );

      if (trackStock && stockQty > 0 && existingBatches.isEmpty) {
        await _db.insertStockBatch(
          ProductStockBatchesCompanion.insert(
            id: 'batch-${_uuid.v4()}',
            productId: targetId,
            qtyRemaining: stockQty,
            expiresAt: Value(initialExpiryDate),
            receivedAt: now,
            note: const Value('Stok awal produk'),
          ),
        );
      }

      final saved = await _db.getProductById(targetId);
      if (saved == null) {
        throw StateError('Gagal memuat produk yang disimpan.');
      }
      return saved;
    });
  }

  Future<CatalogProduct> restockCatalogProduct({
    required String productId,
    required double addedQty,
    DateTime? expiresAt,
    String? note,
  }) async {
    if (addedQty <= 0) {
      throw ArgumentError('Jumlah tambah stok harus lebih dari 0.');
    }

    return _db.transaction(() async {
      final prod = await _db.getProductById(productId);
      if (prod == null) {
        throw ArgumentError('Produk tidak ditemukan.');
      }

      final now = DateTime.now();
      final existingBatches =
          await _db.getActiveStockBatchesForProduct(productId);
      if (existingBatches.isEmpty && prod.stockQty > 0) {
        await _db.insertStockBatch(
          ProductStockBatchesCompanion.insert(
            id: 'batch-${_uuid.v4()}',
            productId: productId,
            qtyRemaining: prod.stockQty,
            expiresAt: const Value(null),
            receivedAt: now.subtract(const Duration(seconds: 1)),
            note: const Value('Penyesuaian stok sebelumnya'),
          ),
        );
      }

      final cleanNote = note?.trim();
      await _db.insertStockBatch(
        ProductStockBatchesCompanion.insert(
          id: 'batch-${_uuid.v4()}',
          productId: productId,
          qtyRemaining: addedQty,
          expiresAt: Value(expiresAt),
          receivedAt: now,
          note: Value(
            cleanNote == null || cleanNote.isEmpty ? 'Kulakan baru' : cleanNote,
          ),
        ),
      );

      final updatedBatches =
          await _db.getActiveStockBatchesForProduct(productId);
      final totalQty = updatedBatches.fold<double>(
        0.0,
        (sum, b) => sum + b.qtyRemaining,
      );

      await (_db.update(_db.catalogProducts)
            ..where((t) => t.id.equals(productId)))
          .write(
        CatalogProductsCompanion(
          trackStock: const Value(true),
          stockQty: Value(totalQty),
          updatedAt: Value(now),
        ),
      );
      return (await _db.getProductById(productId))!;
    });
  }

  Future<void> deleteCatalogProduct(String productId) async {
    await _db.transaction(() async {
      final deleted = await _db.deleteCatalogProduct(productId);
      if (deleted == 0) {
        throw ArgumentError('Produk tidak ditemukan.');
      }
      await _db.deleteStockBatchesForProduct(productId);
    });
  }

  Future<BalanceSource> saveBalanceSource({
    String? id,
    required String name,
    required int balance,
  }) async {
    final cleanName = name.trim();
    if (cleanName.isEmpty) {
      throw ArgumentError('Nama Sumber Saldo tidak boleh kosong.');
    }
    if (balance < 0) {
      throw ArgumentError('Saldo tidak boleh negatif.');
    }

    final targetId = id ?? 'src-${_uuid.v4()}';
    final now = DateTime.now();

    return _db.transaction(() async {
      final allSources = await _db.getAllBalanceSources();
      final duplicate = allSources.where(
        (s) => s.id != targetId && s.name.toLowerCase() == cleanName.toLowerCase(),
      );
      if (duplicate.isNotEmpty) {
        throw ArgumentError(
          'Sumber Saldo dengan nama ${duplicate.first.name} sudah ada.',
        );
      }

      final previous = id != null ? await _db.getBalanceSourceById(id) : null;

      await _db.upsertBalanceSource(
        BalanceSourcesCompanion(
          id: Value(targetId),
          name: Value(cleanName),
          balance: Value(balance),
          updatedAt: Value(now),
        ),
      );

      final delta = previous == null ? balance : balance - previous.balance;
      if (delta != 0) {
        await _db.into(_db.cashMovements).insert(
              CashMovementsCompanion.insert(
                id: _uuid.v4(),
                targetType: CashTargetType.balanceSource.value,
                targetId: targetId,
                deltaAmount: delta,
                sourceRefId: targetId,
                note: previous == null
                    ? 'Saldo awal Sumber Saldo $cleanName'
                    : 'Penyesuaian manual Sumber Saldo $cleanName',
                createdAt: now,
              ),
            );
      }

      final saved = await _db.getBalanceSourceById(targetId);
      if (saved == null) {
        throw StateError('Gagal memuat Sumber Saldo.');
      }
      return saved;
    });
  }

  Future<PeriodReportData> getPeriodReport(ReportPeriod period) async {
    final now = DateTime.now();
    final end = DateTime(now.year, now.month, now.day + 1);
    final start = switch (period) {
      ReportPeriod.today => DateTime(now.year, now.month, now.day),
      ReportPeriod.last7Days =>
        DateTime(now.year, now.month, now.day).subtract(const Duration(days: 6)),
      ReportPeriod.thisMonth => DateTime(now.year, now.month, 1),
    };

    final storeTxs = await _db.getStoreTransactionsInRange(start, end);
    final jasaTxs = await _db.getBalanceServiceTransactionsInRange(start, end);
    final payments = await _db.getKasbonPaymentsInRange(start, end);
    final movements = await _db.getCashMovementsInRange(start, end);
    final products = await _db.getAllProducts();
    final sources = await _db.getAllBalanceSources();
    final activeKasbon = await _db.getActiveKasbonEntries();
    final cash = await _db.getCashDrawerBalance();

    final prodMap = {for (final p in products) p.id: p};
    final srcMap = {for (final s in sources) s.id: s.name};

    int turnover = 0;
    int grossProfit = 0;
    int activeStoreCount = 0;
    final topAgg = <String, ({String unit, double qty, int rev})>{};
    final unified = <UnifiedTransactionRecord>[];

    for (final tx in storeTxs) {
      final isVoid = tx.status == 'voided';
      final items = await _db.getStoreTransactionItems(tx.id);
      if (!isVoid) {
        turnover += tx.totalAmount;
        activeStoreCount++;
        for (final it in items) {
          final prod = it.productId != null ? prodMap[it.productId] : null;
          final cost = prod?.costPrice ?? (it.unitPrice * 0.85).round();
          grossProfit += ((it.unitPrice - cost) * it.qty).round();
          final prev = topAgg[it.label];
          topAgg[it.label] = (
            unit: it.unit,
            qty: (prev?.qty ?? 0) + it.qty,
            rev: (prev?.rev ?? 0) + it.subtotal,
          );
        }
        grossProfit -= tx.discountAmount;
      }
      final summaryLabel = items.isEmpty
          ? 'Kasir Toko'
          : (items.length == 1
              ? items.first.label
              : '${items.first.label} +${items.length - 1} item');
      unified.add(
        UnifiedTransactionRecord(
          id: tx.id,
          kind: 'store',
          title: summaryLabel,
          subtitle:
              'Kasir Toko • ${tx.paymentMethod}${tx.discountAmount > 0 ? ' • Diskon Rp${tx.discountAmount}' : ''}',
          amount: tx.totalAmount,
          status: tx.status,
          deviceLabel: tx.deviceLabel,
          createdAt: tx.createdAt,
        ),
      );
    }

    int jasaProfit = 0;
    int activeJasaCount = 0;
    for (final tx in jasaTxs) {
      final isVoid = tx.status == 'voided';
      if (!isVoid) {
        jasaProfit += tx.adminFee;
        activeJasaCount++;
      }
      final srcName = srcMap[tx.balanceSourceId] ?? tx.balanceSourceId;
      final svc = tx.serviceType == 'tarik_tunai' ? 'Tarik Tunai' : 'Top-Up';
      unified.add(
        UnifiedTransactionRecord(
          id: tx.id,
          kind: 'jasa_saldo',
          title: '$svc $srcName',
          subtitle: 'Jasa Saldo • ${tx.paymentMethod} • Admin Rp${tx.adminFee}',
          amount: tx.principalAmount + tx.adminFee,
          status: tx.status,
          deviceLabel: tx.deviceLabel,
          createdAt: tx.createdAt,
        ),
      );
    }

    for (final p in payments) {
      unified.add(
        UnifiedTransactionRecord(
          id: p.id,
          kind: 'kasbon_payment',
          title: 'Cicilan Kasbon Masuk',
          subtitle: p.targetType == 'cash_drawer' ? 'Masuk Kas Tunai' : 'Masuk Saldo Digital',
          amount: p.amount,
          createdAt: p.createdAt,
        ),
      );
    }

    int manualIn = 0;
    int manualOut = 0;
    for (final m in movements) {
      if (m.sourceRefId.startsWith('manual-')) {
        if (m.deltaAmount >= 0) {
          manualIn += m.deltaAmount;
        } else {
          manualOut += m.deltaAmount.abs();
        }
        unified.add(
          UnifiedTransactionRecord(
            id: m.id,
            kind: 'cash_movement',
            title: m.deltaAmount >= 0 ? 'Kas Masuk' : 'Kas Keluar',
            subtitle: m.note,
            amount: m.deltaAmount,
            createdAt: m.createdAt,
          ),
        );
      }
    }

    unified.sort((a, b) => b.createdAt.compareTo(a.createdAt));

    final topList = topAgg.entries
        .map(
          (e) => TopSellingProduct(
            label: e.key,
            unit: e.value.unit,
            totalQty: e.value.qty,
            totalRevenue: e.value.rev,
          ),
        )
        .toList()
      ..sort((a, b) => b.totalRevenue.compareTo(a.totalRevenue));

    final totalKasbon = activeKasbon
        .where((e) => e.status == 'active')
        .fold<int>(0, (s, e) => s + e.remainingAmount);
    final totalDigital = sources.fold<int>(0, (s, e) => s + e.balance);

    return PeriodReportData(
      period: period,
      storeTurnover: turnover,
      storeGrossProfit: grossProfit < 0 ? 0 : grossProfit,
      storeTxCount: activeStoreCount,
      jasaSaldoProfit: jasaProfit,
      jasaSaldoTxCount: activeJasaCount,
      cashBalance: cash,
      totalActiveKasbon: totalKasbon,
      totalDigitalBalance: totalDigital,
      manualCashIn: manualIn,
      manualCashOut: manualOut,
      topSelling: topList.take(3).toList(),
      transactions: unified,
    );
  }
}
