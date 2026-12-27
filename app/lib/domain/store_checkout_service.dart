import 'package:drift/drift.dart';
import 'package:uuid/uuid.dart';
import '../data/app_database.dart';
import '../theme/pos_theme.dart';

enum CartItemType {
  catalog('catalog'),
  nominalBebas('nominal_bebas');

  final String value;
  const CartItemType(this.value);
}

enum PaymentMethod {
  cash('cash'),
  transfer('transfer'),
  kasbon('kasbon');

  final String value;
  const PaymentMethod(this.value);
}

enum CashTargetType {
  cashDrawer('cash_drawer'),
  balanceSource('balance_source');

  final String value;
  const CashTargetType(this.value);
}

class CartItem {
  final String key;
  final CartItemType type;
  final String? productId;
  final String label;
  final String category;
  final String unit;
  final int unitPrice;
  final double qty;

  const CartItem({
    required this.key,
    required this.type,
    this.productId,
    required this.label,
    required this.category,
    this.unit = PosUnits.pcs,
    required this.unitPrice,
    this.qty = 1.0,
  });

  int get subtotal => (unitPrice * qty).round();

  CartItem copyWith({double? qty}) => CartItem(
        key: key,
        type: type,
        productId: productId,
        label: label,
        category: category,
        unit: unit,
        unitPrice: unitPrice,
        qty: qty ?? this.qty,
      );
}

class CheckoutResult {
  final String transactionId;
  final PaymentMethod paymentMethod;
  final int subtotalAmount;
  final int discountAmount;
  final int totalAmount;
  final int paidAmount;
  final int changeAmount;
  final String? kasbonId;

  const CheckoutResult({
    required this.transactionId,
    required this.paymentMethod,
    required this.subtotalAmount,
    this.discountAmount = 0,
    required this.totalAmount,
    required this.paidAmount,
    required this.changeAmount,
    this.kasbonId,
  });
}

/// Seam publik Ledger Engine untuk checkout Kasir Toko (Tunai, Transfer/QRIS, Kasbon)
/// dengan dukungan Qty Pecahan, Diskon Transaksi (Rp), dan pengurangan stok FEFO.
class StoreCheckoutService {
  final AppDatabase _db;
  static const Uuid _uuid = Uuid();

  StoreCheckoutService(this._db);

  int calculateSubtotal(List<CartItem> items) =>
      items.fold<int>(0, (sum, item) => sum + item.subtotal);

  int calculateTotal(List<CartItem> items, {int discountAmount = 0}) {
    final subtotal = calculateSubtotal(items);
    if (discountAmount <= 0) return subtotal;
    if (discountAmount >= subtotal) return 0;
    return subtotal - discountAmount;
  }

  void _validateItems(List<CartItem> items) {
    if (items.isEmpty) {
      throw ArgumentError('Keranjang belanja masih kosong.');
    }
    for (final item in items) {
      if (item.qty <= 0 || item.unitPrice <= 0) {
        throw ArgumentError('Jumlah dan harga item harus lebih dari Rp0.');
      }
    }
    if (calculateSubtotal(items) <= 0) {
      throw ArgumentError('Total belanja harus lebih dari Rp0.');
    }
  }

  int _validateAndApplyDiscount(int subtotal, int discountAmount) {
    if (discountAmount < 0) {
      throw ArgumentError('Diskon transaksi tidak boleh negatif.');
    }
    if (discountAmount > subtotal) {
      throw ArgumentError('Diskon tidak boleh melebihi subtotal belanja.');
    }
    return subtotal - discountAmount;
  }

  Future<CheckoutResult> checkoutCash({
    required List<CartItem> items,
    required int paidAmount,
    int discountAmount = 0,
  }) async {
    _validateItems(items);
    final subtotal = calculateSubtotal(items);
    final total = _validateAndApplyDiscount(subtotal, discountAmount);
    if (paidAmount < total) {
      throw ArgumentError('Uang tunai kurang dari total bayar.');
    }
    final change = paidAmount - total;

    return _executeCheckout(
      items: items,
      method: PaymentMethod.cash,
      subtotal: subtotal,
      discountAmount: discountAmount,
      total: total,
      paidAmount: paidAmount,
      changeAmount: change,
      applyLedger: (txId, now) async {
        final currentCash = await _db.getCashDrawerBalance();
        await _db.into(_db.cashDrawers).insertOnConflictUpdate(
              CashDrawersCompanion(
                id: const Value(AppDatabase.mainCashDrawerId),
                balance: Value(currentCash + total),
                updatedAt: Value(now),
              ),
            );

        await _db.into(_db.cashMovements).insert(
              CashMovementsCompanion.insert(
                id: _uuid.v4(),
                targetType: CashTargetType.cashDrawer.value,
                targetId: AppDatabase.mainCashDrawerId,
                deltaAmount: total,
                sourceRefId: txId,
                note: discountAmount > 0
                    ? 'Penjualan Kasir Toko (Tunai, Diskon ${formatRupiah(discountAmount)})'
                    : 'Penjualan Kasir Toko (Tunai)',
                createdAt: now,
              ),
            );
        return null;
      },
    );
  }

  Future<CheckoutResult> checkoutTransfer({
    required List<CartItem> items,
    required String balanceSourceId,
    int discountAmount = 0,
  }) async {
    _validateItems(items);
    final subtotal = calculateSubtotal(items);
    final total = _validateAndApplyDiscount(subtotal, discountAmount);

    return _executeCheckout(
      items: items,
      method: PaymentMethod.transfer,
      balanceSourceId: balanceSourceId,
      subtotal: subtotal,
      discountAmount: discountAmount,
      total: total,
      paidAmount: total,
      changeAmount: 0,
      applyLedger: (txId, now) async {
        final source = await _db.getBalanceSourceById(balanceSourceId);
        if (source == null) {
          throw ArgumentError('Sumber Saldo tidak ditemukan.');
        }

        await (_db.update(_db.balanceSources)
              ..where((t) => t.id.equals(balanceSourceId)))
            .write(
          BalanceSourcesCompanion(
            balance: Value(source.balance + total),
            updatedAt: Value(now),
          ),
        );

        await _db.into(_db.cashMovements).insert(
              CashMovementsCompanion.insert(
                id: _uuid.v4(),
                targetType: CashTargetType.balanceSource.value,
                targetId: balanceSourceId,
                deltaAmount: total,
                sourceRefId: txId,
                note: discountAmount > 0
                    ? 'Penjualan Kasir Toko (Transfer ke ${source.name}, Diskon ${formatRupiah(discountAmount)})'
                    : 'Penjualan Kasir Toko (Transfer ke ${source.name})',
                createdAt: now,
              ),
            );
        return null;
      },
    );
  }

  Future<CheckoutResult> checkoutKasbon({
    required List<CartItem> items,
    required String customerId,
    int discountAmount = 0,
    String? note,
  }) async {
    _validateItems(items);
    if (customerId.trim().isEmpty) {
      throw ArgumentError('Pilih Pelanggan untuk transaksi Kasbon.');
    }
    final subtotal = calculateSubtotal(items);
    final total = _validateAndApplyDiscount(subtotal, discountAmount);

    return _executeCheckout(
      items: items,
      method: PaymentMethod.kasbon,
      customerId: customerId,
      subtotal: subtotal,
      discountAmount: discountAmount,
      total: total,
      paidAmount: 0,
      changeAmount: 0,
      applyLedger: (txId, now) async {
        final customer = await _db.getCustomerById(customerId);
        if (customer == null) {
          throw ArgumentError('Pelanggan tidak ditemukan.');
        }
        final kasbonId = _uuid.v4();
        final defaultNote = discountAmount > 0
            ? 'Belanja Kasir Toko (${items.length} baris, Diskon ${formatRupiah(discountAmount)})'
            : 'Belanja Kasir Toko (${items.length} baris)';
        await _db.into(_db.kasbonEntries).insert(
              KasbonEntriesCompanion.insert(
                id: kasbonId,
                customerId: customerId,
                originType: 'store',
                originTxId: txId,
                originalAmount: total,
                remainingAmount: total,
                status: const Value('active'),
                note: Value(
                  note?.trim().isEmpty == true ? defaultNote : (note?.trim() ?? defaultNote),
                ),
                createdAt: now,
                updatedAt: now,
              ),
            );
        return kasbonId;
      },
    );
  }

  Future<CheckoutResult> _executeCheckout({
    required List<CartItem> items,
    required PaymentMethod method,
    String? balanceSourceId,
    String? customerId,
    required int subtotal,
    required int discountAmount,
    required int total,
    required int paidAmount,
    required int changeAmount,
    required Future<String?> Function(String txId, DateTime now) applyLedger,
  }) async {
    final txId = _uuid.v4();
    final now = DateTime.now();
    String? kasbonId;

    await _db.transaction(() async {
      await _db.into(_db.storeTransactions).insert(
            StoreTransactionsCompanion.insert(
              id: txId,
              paymentMethod: method.value,
              balanceSourceId: Value(balanceSourceId),
              customerId: Value(customerId),
              subtotalAmount: Value(subtotal),
              discountAmount: Value(discountAmount),
              totalAmount: total,
              paidAmount: paidAmount,
              changeAmount: Value(changeAmount),
              createdAt: now,
            ),
          );

      await _insertItemsAndAdjustStock(txId, items, now);
      kasbonId = await applyLedger(txId, now);
    });

    return CheckoutResult(
      transactionId: txId,
      paymentMethod: method,
      subtotalAmount: subtotal,
      discountAmount: discountAmount,
      totalAmount: total,
      paidAmount: paidAmount,
      changeAmount: changeAmount,
      kasbonId: kasbonId,
    );
  }

  Future<void> _insertItemsAndAdjustStock(
    String txId,
    List<CartItem> items,
    DateTime now,
  ) async {
    for (final item in items) {
      await _db.into(_db.storeTransactionItems).insert(
            StoreTransactionItemsCompanion.insert(
              id: _uuid.v4(),
              transactionId: txId,
              itemType: item.type.value,
              productId: Value(item.productId),
              label: item.label,
              category: item.category,
              unit: Value(item.unit),
              unitPrice: item.unitPrice,
              qty: Value(item.qty),
              subtotal: item.subtotal,
            ),
          );

      if (item.type == CartItemType.catalog && item.productId != null) {
        final prod = await _db.getProductById(item.productId!);
        if (prod != null && prod.trackStock) {
          if (item.qty > prod.stockQty + 1e-6) {
            throw ArgumentError(
              'Stok ${prod.name} tidak mencukupi (tersisa ${formatQty(prod.stockQty)} ${prod.unit}).',
            );
          }

          // Kurangi batch aktif secara FEFO (kadaluarsa terdekat duluan).
          final activeBatches =
              await _db.getActiveStockBatchesForProduct(prod.id);
          double remainingToDeduct = item.qty;
          for (final batch in activeBatches) {
            if (remainingToDeduct <= 1e-6) break;
            final take = batch.qtyRemaining >= remainingToDeduct
                ? remainingToDeduct
                : batch.qtyRemaining;
            final nextBatchQty = batch.qtyRemaining - take;
            await (_db.update(_db.productStockBatches)
                  ..where((t) => t.id.equals(batch.id)))
                .write(
              ProductStockBatchesCompanion(
                qtyRemaining: Value(nextBatchQty < 1e-6 ? 0.0 : nextBatchQty),
              ),
            );
            remainingToDeduct -= take;
          }

          final nextProductStock = prod.stockQty - item.qty;
          await (_db.update(_db.catalogProducts)
                ..where((t) => t.id.equals(prod.id)))
              .write(
            CatalogProductsCompanion(
              stockQty:
                  Value(nextProductStock < 1e-6 ? 0.0 : nextProductStock),
              updatedAt: Value(now),
            ),
          );
        }
      }
    }
  }

  /// Membatalkan transaksi Kasir Toko (Void) dengan alasan,
  /// mengembalikan stok Batch Stok Kadaluarsa dan membalikkan Kas Tunai / Sumber Saldo / Kasbon.
  Future<void> voidStoreTransaction({
    required String txId,
    required String reason,
  }) async {
    final cleanReason = reason.trim();
    if (cleanReason.isEmpty) {
      throw ArgumentError('Alasan pembatalan wajib diisi.');
    }
    await _db.transaction(() async {
      final tx = await _db.getStoreTransactionById(txId);
      if (tx == null) {
        throw ArgumentError('Transaksi tidak ditemukan.');
      }
      if (tx.status == 'voided') {
        throw ArgumentError('Transaksi sudah dibatalkan sebelumnya.');
      }
      final now = DateTime.now();

      await (_db.update(_db.storeTransactions)..where((t) => t.id.equals(txId)))
          .write(
        StoreTransactionsCompanion(
          status: const Value('voided'),
          voidReason: Value(cleanReason),
          voidedAt: Value(now),
        ),
      );

      final items = await _db.getStoreTransactionItems(txId);
      for (final item in items) {
        if (item.itemType == 'catalog' && item.productId != null) {
          final product = await _db.getProductById(item.productId!);
          if (product != null && product.trackStock) {
            await _db.insertStockBatch(
              ProductStockBatchesCompanion.insert(
                id: _uuid.v4(),
                productId: product.id,
                qty: Value(item.qty),
                receivedAt: now,
                note: Value('Batal transaksi #$txId: $cleanReason'),
              ),
            );
            await (_db.update(_db.catalogProducts)
                  ..where((t) => t.id.equals(product.id)))
                .write(
              CatalogProductsCompanion(
                stockQty: Value(product.stockQty + item.qty),
                updatedAt: Value(now),
              ),
            );
          }
        }
      }

      if (tx.paymentMethod == 'cash') {
        final currentCash = await _db.getCashDrawerBalance();
        await _db.into(_db.cashDrawers).insertOnConflictUpdate(
              CashDrawersCompanion.insert(
                id: AppDatabase.mainCashDrawerId,
                balance: Value(currentCash - tx.totalAmount),
                updatedAt: now,
              ),
            );
        await _db.into(_db.cashMovements).insert(
              CashMovementsCompanion.insert(
                id: _uuid.v4(),
                targetType: 'cash_drawer',
                targetId: AppDatabase.mainCashDrawerId,
                deltaAmount: -tx.totalAmount,
                sourceRefId: 'void-$txId',
                note: 'Batal Kasir Toko: $cleanReason',
                createdAt: now,
              ),
            );
      } else if (tx.paymentMethod == 'transfer' && tx.balanceSourceId != null) {
        final src = await _db.getBalanceSourceById(tx.balanceSourceId!);
        if (src != null) {
          await _db.upsertBalanceSource(
            BalanceSourcesCompanion.insert(
              id: src.id,
              name: src.name,
              balance: Value(src.balance - tx.totalAmount),
              updatedAt: now,
            ),
          );
        }
      } else if (tx.paymentMethod == 'kasbon') {
        await (_db.update(_db.kasbonEntries)
              ..where((t) => t.originTxId.equals(txId)))
            .write(
          KasbonEntriesCompanion(
            remainingAmount: const Value(0),
            status: const Value('voided'),
            note: Value('Dibatalkan: $cleanReason'),
            updatedAt: Value(now),
          ),
        );
      }
    });
  }
}
