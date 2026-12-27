import 'package:drift/drift.dart';
import 'package:uuid/uuid.dart';
import '../data/app_database.dart';
import '../widgets/receipt_preview_sheet.dart';

enum CashMovementCategory {
  operasional,
  kulakanTunai,
  setorModal,
  tarikModal,
}

class CashReconciliationResult {
  final String reconciliationId;
  final int systemCashBalance;
  final int physicalCashAmount;
  final int differenceAmount;
  final DateTime createdAt;

  const CashReconciliationResult({
    required this.reconciliationId,
    required this.systemCashBalance,
    required this.physicalCashAmount,
    required this.differenceAmount,
    required this.createdAt,
  });

  bool get isMatched => differenceAmount == 0;

  String get statusLabel {
    if (differenceAmount == 0) return 'Cocok';
    return differenceAmount > 0 ? 'Lebih' : 'Kurang';
  }
}

/// Layanan Kas Masuk / Keluar Operasional & Tutup Kas (Rekonsiliasi Laci) - Tiket 20.
class CashOperationsService {
  final AppDatabase _db;
  final Uuid _uuid;

  CashOperationsService(this._db, {Uuid? uuid}) : _uuid = uuid ?? const Uuid();

  Future<CashMovement> recordManualMovement({
    required int amount,
    required bool isCashIn,
    required CashMovementCategory category,
    required String note,
  }) async {
    if (amount <= 0) {
      throw ArgumentError('Nominal kas harus lebih besar dari 0.');
    }
    final cleanNote = note.trim();
    if (cleanNote.isEmpty) {
      throw ArgumentError('Keterangan kas wajib diisi.');
    }

    final delta = isCashIn ? amount : -amount;
    final catLabel = switch (category) {
      CashMovementCategory.operasional => 'Operasional',
      CashMovementCategory.kulakanTunai => 'Kulakan Tunai',
      CashMovementCategory.setorModal => 'Setor Modal',
      CashMovementCategory.tarikModal => 'Tarik Modal',
    };

    return _db.transaction(() async {
      final now = DateTime.now();
      final id = _uuid.v4();
      final currentCash = await _db.getCashDrawerBalance();
      final nextCash = currentCash + delta;
      if (nextCash < 0) {
        throw ArgumentError('Saldo Kas Tunai tidak mencukupi.');
      }

      await _db.into(_db.cashDrawers).insertOnConflictUpdate(
            CashDrawersCompanion.insert(
              id: AppDatabase.mainCashDrawerId,
              balance: Value(nextCash),
              updatedAt: now,
            ),
          );

      final entry = CashMovementsCompanion.insert(
        id: id,
        targetType: 'cash_drawer',
        targetId: AppDatabase.mainCashDrawerId,
        deltaAmount: delta,
        sourceRefId: 'manual-$id',
        note: '[$catLabel] $cleanNote',
        createdAt: now,
      );
      await _db.into(_db.cashMovements).insert(entry);

      return (_db.select(_db.cashMovements)..where((t) => t.id.equals(id)))
          .getSingle();
    });
  }

  Future<CashReconciliationResult> closeCashShift({
    required int physicalCashAmount,
    String? note,
  }) async {
    if (physicalCashAmount < 0) {
      throw ArgumentError('Uang fisik tidak boleh negatif.');
    }

    return _db.transaction(() async {
      final now = DateTime.now();
      final id = _uuid.v4();
      final systemCash = await _db.getCashDrawerBalance();
      final diff = physicalCashAmount - systemCash;

      await _db.insertCashReconciliation(
        CashReconciliationsCompanion.insert(
          id: id,
          systemCashBalance: systemCash,
          physicalCashAmount: physicalCashAmount,
          differenceAmount: diff,
          note: Value(note?.trim().isEmpty == true ? null : note?.trim()),
          createdAt: now,
        ),
      );

      return CashReconciliationResult(
        reconciliationId: id,
        systemCashBalance: systemCash,
        physicalCashAmount: physicalCashAmount,
        differenceAmount: diff,
        createdAt: now,
      );
    });
  }

  ThermalReceiptData buildCloseShiftReceipt({
    required CashReconciliationResult result,
    required int todayTurnover,
    required int todayGrossProfit,
    required int todayJasaProfit,
    required int totalActiveKasbon,
    StoreSetting? storeSetting,
  }) {
    final base = ThermalReceiptData(
      transactionId: result.reconciliationId,
      createdAt: result.createdAt,
      paymentMethodLabel: 'Rekap Tutup Kas (${result.statusLabel})',
      lines: [
        ThermalReceiptLine(
          label: 'Omzet Kasir Toko',
          detail: 'Penjualan hari ini',
          subtotal: todayTurnover,
        ),
        ThermalReceiptLine(
          label: 'Laba Kotor Toko',
          detail: 'Estimasi margin',
          subtotal: todayGrossProfit,
        ),
        ThermalReceiptLine(
          label: 'Laba Jasa Saldo',
          detail: 'Admin top-up & tarik',
          subtotal: todayJasaProfit,
        ),
        ThermalReceiptLine(
          label: 'Kas Tunai Sistem',
          detail: 'Saldo laci tercatat',
          subtotal: result.systemCashBalance,
        ),
        ThermalReceiptLine(
          label: 'Kas Tunai Fisik',
          detail: 'Hasil hitung laci',
          subtotal: result.physicalCashAmount,
        ),
      ],
      subtotalAmount: result.systemCashBalance,
      discountAmount: 0,
      totalAmount: result.physicalCashAmount,
      paidAmount: result.physicalCashAmount,
      changeAmount: result.differenceAmount.abs(),
      footerNote:
          'Selisih Laci: ${result.statusLabel} (${result.differenceAmount >= 0 ? '+' : ''}${result.differenceAmount}) | Kasbon Aktif: Rp$totalActiveKasbon',
    );
    return storeSetting != null ? base.applyStoreSetting(storeSetting) : base;
  }
}
