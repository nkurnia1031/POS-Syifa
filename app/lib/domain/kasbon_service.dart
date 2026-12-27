import '../utils/formatters.dart';
import 'package:drift/drift.dart';
import 'package:uuid/uuid.dart';
import '../data/app_database.dart';
import 'store_checkout_service.dart';

class CustomerKasbonSummary {
  final Customer customer;
  final int totalRemaining;
  final int activeCount;
  final List<KasbonEntry> activeEntries;

  const CustomerKasbonSummary({
    required this.customer,
    required this.totalRemaining,
    required this.activeCount,
    required this.activeEntries,
  });
}

class CustomerKasbonHistory {
  final List<KasbonEntry> entries;
  final List<KasbonPayment> payments;

  const CustomerKasbonHistory({
    required this.entries,
    required this.payments,
  });
}

/// Rincian transaksi asal (callback) untuk sebuah catatan Kasbon,
/// baik yang berasal dari Kasir Toko maupun Jasa Saldo.
class KasbonOriginTransactionDetail {
  final KasbonEntry entry;
  final Customer? customer;
  final StoreTransaction? storeTransaction;
  final List<StoreTransactionItem> storeItems;
  final BalanceServiceTransaction? jasaSaldoTransaction;
  final BalanceSource? balanceSource;

  const KasbonOriginTransactionDetail({
    required this.entry,
    this.customer,
    this.storeTransaction,
    this.storeItems = const [],
    this.jasaSaldoTransaction,
    this.balanceSource,
  });

  bool get isStore => entry.originType == 'store';
  bool get isJasaSaldo => entry.originType == 'jasa_saldo';
}

class KasbonPaymentResult {
  final String paymentId;
  final String kasbonId;
  final int paidAmount;
  final int remainingAfter;
  final bool isFullyPaid;

  const KasbonPaymentResult({
    required this.paymentId,
    required this.kasbonId,
    required this.paidAmount,
    required this.remainingAfter,
    required this.isFullyPaid,
  });
}

/// Seam publik untuk pengelolaan Pelanggan, catatan Kasbon, callback transaksi asal,
/// dan pelunasan cicil/lunas.
class KasbonService {
  final AppDatabase _db;
  static const Uuid _uuid = Uuid();

  KasbonService(this._db);

  Future<Customer> createQuickCustomer({
    required String name,
    String? phone,
  }) async {
    final cleanName = name.trim();
    if (cleanName.isEmpty) {
      throw ArgumentError('Nama pelanggan tidak boleh kosong.');
    }
    final cleanPhone = phone?.trim();
    final id = 'cust-${_uuid.v4()}';
    final now = DateTime.now();

    await _db.insertCustomer(
      CustomersCompanion.insert(
        id: id,
        name: cleanName,
        phone: Value(cleanPhone == null || cleanPhone.isEmpty ? null : cleanPhone),
        updatedAt: now,
      ),
    );

    final created = await _db.getCustomerById(id);
    if (created == null) {
      throw StateError('Gagal memuat pelanggan baru.');
    }
    return created;
  }

  Future<int> getTotalActiveKasbon() async {
    final active = await _db.getActiveKasbonEntries();
    return active.fold<int>(0, (sum, e) => sum + e.remainingAmount);
  }

  Future<List<CustomerKasbonSummary>> getCustomerSummaries() async {
    final customers = await _db.getAllCustomers();
    final active = await _db.getActiveKasbonEntries();

    final summaries = customers.map((c) {
      final entries = active.where((e) => e.customerId == c.id).toList();
      final total = entries.fold<int>(0, (sum, e) => sum + e.remainingAmount);
      return CustomerKasbonSummary(
        customer: c,
        totalRemaining: total,
        activeCount: entries.length,
        activeEntries: entries,
      );
    }).toList();

    summaries.sort((a, b) {
      final debtCmp = b.totalRemaining.compareTo(a.totalRemaining);
      if (debtCmp != 0) return debtCmp;
      return a.customer.name.compareTo(b.customer.name);
    });
    return summaries;
  }

  Future<CustomerKasbonHistory> getCustomerHistory(String customerId) async {
    final entries = await _db.getKasbonEntriesByCustomer(customerId);
    final payments = await _db.getKasbonPaymentsByCustomer(customerId);
    return CustomerKasbonHistory(entries: entries, payments: payments);
  }

  /// Menelusuri transaksi asal dari sebuah catatan Kasbon (Kasir Toko atau Jasa Saldo).
  Future<KasbonOriginTransactionDetail> getOriginTransactionDetail(
    KasbonEntry entry,
  ) async {
    final customer = await _db.getCustomerById(entry.customerId);
    if (entry.originType == 'jasa_saldo') {
      final jasaTx = await _db.getBalanceServiceTransactionById(entry.originTxId);
      final source = jasaTx != null
          ? await _db.getBalanceSourceById(jasaTx.balanceSourceId)
          : null;
      return KasbonOriginTransactionDetail(
        entry: entry,
        customer: customer,
        jasaSaldoTransaction: jasaTx,
        balanceSource: source,
      );
    }

    final storeTx = await _db.getStoreTransactionById(entry.originTxId);
    final items = await _db.getStoreTransactionItems(entry.originTxId);
    return KasbonOriginTransactionDetail(
      entry: entry,
      customer: customer,
      storeTransaction: storeTx,
      storeItems: items,
    );
  }

  Future<KasbonPaymentResult> payKasbon({
    required String kasbonId,
    required int amount,
    required CashTargetType targetType,
    String? balanceSourceId,
  }) async {
    if (amount <= 0) {
      throw ArgumentError('Nominal pembayaran harus lebih dari Rp0.');
    }

    final paymentId = _uuid.v4();
    final now = DateTime.now();
    late int remainingAfter;

    await _db.transaction(() async {
      final entry = await _db.getKasbonById(kasbonId);
      if (entry == null) {
        throw ArgumentError('Catatan Kasbon tidak ditemukan.');
      }
      if (entry.status == 'paid' || entry.remainingAmount <= 0) {
        throw ArgumentError('Kasbon ini sudah lunas.');
      }
      if (amount > entry.remainingAmount) {
        throw ArgumentError('Nominal bayar melebihi sisa tagihan Kasbon.');
      }

      remainingAfter = entry.remainingAmount - amount;
      final nextStatus = remainingAfter == 0 ? 'paid' : 'active';
      late String targetId;
      late String targetLabel;

      if (targetType == CashTargetType.cashDrawer) {
        targetId = AppDatabase.mainCashDrawerId;
        targetLabel = 'Kas Tunai';
        final currentCash = await _db.getCashDrawerBalance();
        await _db.into(_db.cashDrawers).insertOnConflictUpdate(
              CashDrawersCompanion(
                id: const Value(AppDatabase.mainCashDrawerId),
                balance: Value(currentCash + amount),
                updatedAt: Value(now),
              ),
            );
      } else {
        if (balanceSourceId == null || balanceSourceId.trim().isEmpty) {
          throw ArgumentError('Pilih Sumber Saldo tujuan pelunasan.');
        }
        final source = await _db.getBalanceSourceById(balanceSourceId);
        if (source == null) {
          throw ArgumentError('Sumber Saldo tidak ditemukan.');
        }
        targetId = source.id;
        targetLabel = source.name;
        await (_db.update(_db.balanceSources)
              ..where((t) => t.id.equals(source.id)))
            .write(
          BalanceSourcesCompanion(
            balance: Value(source.balance + amount),
            updatedAt: Value(now),
          ),
        );
      }

      await _db.into(_db.kasbonPayments).insert(
            KasbonPaymentsCompanion.insert(
              id: paymentId,
              kasbonId: kasbonId,
              customerId: entry.customerId,
              amount: amount,
              targetType: targetType.value,
              targetId: targetId,
              createdAt: now,
            ),
          );

      await (_db.update(_db.kasbonEntries)..where((t) => t.id.equals(kasbonId)))
          .write(
        KasbonEntriesCompanion(
          remainingAmount: Value(remainingAfter),
          status: Value(nextStatus),
          updatedAt: Value(now),
        ),
      );

      final payKind = remainingAfter == 0 ? 'Pelunasan' : 'Cicilan';
      await _db.into(_db.cashMovements).insert(
            CashMovementsCompanion.insert(
              id: _uuid.v4(),
              targetType: targetType.value,
              targetId: targetId,
              deltaAmount: amount,
              sourceRefId: paymentId,
              note: '$payKind Kasbon masuk $targetLabel',
              createdAt: now,
            ),
          );
    });

    return KasbonPaymentResult(
      paymentId: paymentId,
      kasbonId: kasbonId,
      paidAmount: amount,
      remainingAfter: remainingAfter,
      isFullyPaid: remainingAfter == 0,
    );
  }

  /// Menyusun teks pengingat tagihan Kasbon rapi untuk dikirim via WhatsApp.
  String buildWhatsAppReminderText(
    CustomerKasbonHistory history, {
    String storeName = 'TOKO SYIFA',
  }) {
    final activeEntries = history.entries
        .where((e) => e.status == 'active' && e.remainingAmount > 0)
        .toList();
    final total = activeEntries.fold<int>(0, (s, e) => s + e.remainingAmount);
    final buf = StringBuffer()
      ..writeln('Assalamualaikum ${history.customer.name},')
      ..writeln('Berikut rincian catatan Kasbon aktif di *$storeName*:');
    for (var i = 0; i < activeEntries.length; i++) {
      final e = activeEntries[i];
      final jenis = e.originType == 'jasa_saldo' ? 'Jasa Saldo' : 'Kasir Toko';
      buf.writeln(
        '${i + 1}. $jenis (${formatShortDate(e.createdAt)}): ${formatRupiah(e.remainingAmount)}',
      );
    }
    buf
      ..writeln('Total Sisa Kasbon: *${formatRupiah(total)}*')
      ..writeln('Terima kasih.');
    return buf.toString().trim();
  }
}
