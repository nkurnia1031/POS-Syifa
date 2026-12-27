import 'package:drift/drift.dart';
import 'package:uuid/uuid.dart';
import '../data/app_database.dart';
import '../utils/formatters.dart';
import 'store_checkout_service.dart';

enum JasaSaldoType {
  topUpTransfer('top_up_transfer'),
  tarikTunai('tarik_tunai');

  final String value;
  const JasaSaldoType(this.value);
}

class JasaSaldoImpactPreview {
  final JasaSaldoType type;
  final PaymentMethod paymentMethod;
  final String sourceName;
  final int principalAmount;
  final int adminFee;
  final int cashDelta;
  final int digitalDelta;
  final int kasbonDelta;
  final int profitDelta;
  final int projectedCashBalance;
  final int projectedDigitalBalance;
  final String? validationError;

  const JasaSaldoImpactPreview({
    required this.type,
    required this.paymentMethod,
    required this.sourceName,
    required this.principalAmount,
    required this.adminFee,
    required this.cashDelta,
    required this.digitalDelta,
    required this.kasbonDelta,
    required this.profitDelta,
    required this.projectedCashBalance,
    required this.projectedDigitalBalance,
    this.validationError,
  });

  bool get canSubmit => validationError == null;
}

class JasaSaldoResult {
  final String transactionId;
  final JasaSaldoType type;
  final PaymentMethod paymentMethod;
  final String balanceSourceId;
  final int principalAmount;
  final int adminFee;
  final int cashDelta;
  final int digitalDelta;
  final String? kasbonId;

  const JasaSaldoResult({
    required this.transactionId,
    required this.type,
    required this.paymentMethod,
    required this.balanceSourceId,
    required this.principalAmount,
    required this.adminFee,
    required this.cashDelta,
    required this.digitalDelta,
    this.kasbonId,
  });
}

/// Seam publik Ledger Engine untuk Jasa Saldo (terpisah dari omzet Kasir Toko).
class JasaSaldoService {
  final AppDatabase _db;
  static const Uuid _uuid = Uuid();

  JasaSaldoService(this._db);

  JasaSaldoImpactPreview previewImpact({
    required JasaSaldoType type,
    required String sourceName,
    required int currentDigitalBalance,
    required int currentCashBalance,
    required int principalAmount,
    required int adminFee,
    PaymentMethod paymentMethod = PaymentMethod.cash,
  }) {
    final int cashDelta;
    final int digitalDelta;
    final int kasbonDelta;
    String? error;

    if (principalAmount <= 0) {
      error = 'Nominal pokok harus lebih dari Rp0.';
    } else if (adminFee < 0) {
      error = 'Biaya admin tidak boleh negatif.';
    } else if (paymentMethod == PaymentMethod.transfer) {
      error = 'Jasa Saldo hanya mendukung bayar Tunai atau Kasbon.';
    }

    if (type == JasaSaldoType.topUpTransfer) {
      digitalDelta = principalAmount > 0 ? -principalAmount : 0;
      if (paymentMethod == PaymentMethod.kasbon) {
        cashDelta = 0;
        kasbonDelta = principalAmount > 0 ? principalAmount + adminFee : 0;
      } else {
        cashDelta = principalAmount > 0 ? principalAmount + adminFee : 0;
        kasbonDelta = 0;
      }
      if (error == null && currentDigitalBalance < principalAmount) {
        error = 'Saldo $sourceName tidak mencukupi.';
      }
    } else {
      kasbonDelta = 0;
      digitalDelta = principalAmount > 0 ? principalAmount : 0;
      if (error == null && paymentMethod == PaymentMethod.kasbon) {
        error = 'Tarik Tunai tidak menggunakan metode Kasbon.';
        cashDelta = 0;
      } else if (error == null && adminFee >= principalAmount) {
        error = 'Biaya admin harus lebih kecil dari nominal pokok.';
        cashDelta = 0;
      } else {
        final cashDisbursed =
            principalAmount > adminFee ? principalAmount - adminFee : 0;
        cashDelta = -cashDisbursed;
        if (error == null && currentCashBalance < cashDisbursed) {
          error = 'Kas Tunai laci tidak mencukupi untuk tarik tunai.';
        }
      }
    }

    return JasaSaldoImpactPreview(
      type: type,
      paymentMethod: paymentMethod,
      sourceName: sourceName,
      principalAmount: principalAmount,
      adminFee: adminFee,
      cashDelta: cashDelta,
      digitalDelta: digitalDelta,
      kasbonDelta: kasbonDelta,
      profitDelta: error == null ? adminFee : 0,
      projectedCashBalance: currentCashBalance + cashDelta,
      projectedDigitalBalance: currentDigitalBalance + digitalDelta,
      validationError: error,
    );
  }

  Future<JasaSaldoResult> recordTransaction({
    required JasaSaldoType type,
    required String balanceSourceId,
    required int principalAmount,
    required int adminFee,
    PaymentMethod paymentMethod = PaymentMethod.cash,
    String? customerId,
    String? note,
  }) async {
    final txId = _uuid.v4();
    final now = DateTime.now();
    late int cashDelta;
    late int digitalDelta;
    String? kasbonId;

    await _db.transaction(() async {
      final source = await _db.getBalanceSourceById(balanceSourceId);
      if (source == null) {
        throw ArgumentError('Sumber Saldo tidak ditemukan.');
      }
      final currentCash = await _db.getCashDrawerBalance();

      final preview = previewImpact(
        type: type,
        sourceName: source.name,
        currentDigitalBalance: source.balance,
        currentCashBalance: currentCash,
        principalAmount: principalAmount,
        adminFee: adminFee,
        paymentMethod: paymentMethod,
      );
      if (preview.validationError != null) {
        throw ArgumentError(preview.validationError);
      }

      if (paymentMethod == PaymentMethod.kasbon) {
        if (customerId == null || customerId.trim().isEmpty) {
          throw ArgumentError('Pilih Pelanggan untuk transaksi Kasbon.');
        }
        final customer = await _db.getCustomerById(customerId);
        if (customer == null) {
          throw ArgumentError('Pelanggan tidak ditemukan.');
        }
      }

      cashDelta = preview.cashDelta;
      digitalDelta = preview.digitalDelta;

      await _db.into(_db.balanceServiceTransactions).insert(
            BalanceServiceTransactionsCompanion.insert(
              id: txId,
              serviceType: type.value,
              balanceSourceId: balanceSourceId,
              customerId: Value(
                paymentMethod == PaymentMethod.kasbon ? customerId : null,
              ),
              principalAmount: principalAmount,
              adminFee: adminFee,
              paymentMethod: Value(paymentMethod.value),
              note: Value(note?.trim().isEmpty == true ? null : note?.trim()),
              createdAt: now,
            ),
          );

      await (_db.update(_db.balanceSources)
            ..where((t) => t.id.equals(balanceSourceId)))
          .write(
        BalanceSourcesCompanion(
          balance: Value(source.balance + digitalDelta),
          updatedAt: Value(now),
        ),
      );

      final label =
          type == JasaSaldoType.topUpTransfer ? 'Top-Up/Transfer' : 'Tarik Tunai';

      await _db.into(_db.cashMovements).insert(
            CashMovementsCompanion.insert(
              id: _uuid.v4(),
              targetType: CashTargetType.balanceSource.value,
              targetId: balanceSourceId,
              deltaAmount: digitalDelta,
              sourceRefId: txId,
              note: 'Jasa Saldo $label (${source.name})',
              createdAt: now,
            ),
          );

      if (paymentMethod == PaymentMethod.kasbon) {
        final kasbonTotal = principalAmount + adminFee;
        kasbonId = _uuid.v4();
        await _db.into(_db.kasbonEntries).insert(
              KasbonEntriesCompanion.insert(
                id: kasbonId!,
                customerId: customerId!,
                originType: 'jasa_saldo',
                originTxId: txId,
                originalAmount: kasbonTotal,
                remainingAmount: kasbonTotal,
                status: const Value('active'),
                note: Value(note?.trim().isEmpty == true
                    ? '$label ${source.name} (${formatRupiah(principalAmount)} + admin ${formatRupiah(adminFee)})'
                    : note?.trim()),
                createdAt: now,
                updatedAt: now,
              ),
            );
      } else {
        await _db.into(_db.cashDrawers).insertOnConflictUpdate(
              CashDrawersCompanion(
                id: const Value(AppDatabase.mainCashDrawerId),
                balance: Value(currentCash + cashDelta),
                updatedAt: Value(now),
              ),
            );

        await _db.into(_db.cashMovements).insert(
              CashMovementsCompanion.insert(
                id: _uuid.v4(),
                targetType: CashTargetType.cashDrawer.value,
                targetId: AppDatabase.mainCashDrawerId,
                deltaAmount: cashDelta,
                sourceRefId: txId,
                note:
                    'Jasa Saldo $label (${source.name}, admin ${formatRupiah(adminFee)})',
                createdAt: now,
              ),
            );
      }
    });

    return JasaSaldoResult(
      transactionId: txId,
      type: type,
      paymentMethod: paymentMethod,
      balanceSourceId: balanceSourceId,
      principalAmount: principalAmount,
      adminFee: adminFee,
      cashDelta: cashDelta,
      digitalDelta: digitalDelta,
      kasbonId: kasbonId,
    );
  }

  /// Membatalkan transaksi Jasa Saldo (Void) dengan alasan,
  /// membalikkan Saldo Digital dan Kas Tunai / Kasbon secara atomik.
  Future<void> voidBalanceServiceTransaction({
    required String txId,
    required String reason,
  }) async {
    final cleanReason = reason.trim();
    if (cleanReason.isEmpty) {
      throw ArgumentError('Alasan pembatalan wajib diisi.');
    }
    await _db.transaction(() async {
      final tx = await _db.getBalanceServiceTransactionById(txId);
      if (tx == null) {
        throw ArgumentError('Transaksi Jasa Saldo tidak ditemukan.');
      }
      if (tx.status == 'voided') {
        throw ArgumentError('Transaksi sudah dibatalkan sebelumnya.');
      }
      final now = DateTime.now();

      await (_db.update(_db.balanceServiceTransactions)
            ..where((t) => t.id.equals(txId)))
          .write(
        BalanceServiceTransactionsCompanion(
          status: const Value('voided'),
          voidReason: Value(cleanReason),
          voidedAt: Value(now),
        ),
      );

      final src = await _db.getBalanceSourceById(tx.balanceSourceId);
      final isTopUp = tx.serviceType == 'top_up_transfer';
      if (src != null) {
        final reverseDigital = isTopUp ? tx.principalAmount : -tx.principalAmount;
        await _db.upsertBalanceSource(
          BalanceSourcesCompanion.insert(
            id: src.id,
            name: src.name,
            balance: Value(src.balance + reverseDigital),
            updatedAt: now,
          ),
        );
      }

      if (tx.paymentMethod == 'cash') {
        final currentCash = await _db.getCashDrawerBalance();
        final reverseCash = isTopUp
            ? -(tx.principalAmount + tx.adminFee)
            : (tx.principalAmount - tx.adminFee);
        await _db.into(_db.cashDrawers).insertOnConflictUpdate(
              CashDrawersCompanion.insert(
                id: AppDatabase.mainCashDrawerId,
                balance: Value(currentCash + reverseCash),
                updatedAt: now,
              ),
            );
        await _db.into(_db.cashMovements).insert(
              CashMovementsCompanion.insert(
                id: _uuid.v4(),
                targetType: 'cash_drawer',
                targetId: AppDatabase.mainCashDrawerId,
                deltaAmount: reverseCash,
                sourceRefId: 'void-jasa-$txId',
                note: 'Batal Jasa Saldo: $cleanReason',
                createdAt: now,
              ),
            );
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
