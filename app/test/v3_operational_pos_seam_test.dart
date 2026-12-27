import 'package:flutter_test/flutter_test.dart';
import 'package:pos_syifa/data/app_database.dart';
import 'package:pos_syifa/domain/cash_operations_service.dart';
import 'package:pos_syifa/domain/jasa_saldo_service.dart';
import 'package:pos_syifa/domain/kasbon_service.dart';
import 'package:pos_syifa/domain/master_data_service.dart';
import 'package:pos_syifa/domain/store_checkout_service.dart';

void main() {
  group('Tiket 18-20 Seam: Void, WA Reminder, Cash Movements, Close Shift & Period Report', () {
    late AppDatabase db;
    late StoreCheckoutService checkoutService;
    late JasaSaldoService jasaService;
    late KasbonService kasbonService;
    late MasterDataService masterService;
    late CashOperationsService cashOps;

    setUp(() async {
      db = AppDatabase.inMemory();
      await db.seedDemoDataIfEmpty();
      checkoutService = StoreCheckoutService(db);
      jasaService = JasaSaldoService(db);
      kasbonService = KasbonService(db);
      masterService = MasterDataService(db);
      cashOps = CashOperationsService(db);
    });

    tearDown(() async {
      await db.close();
    });

    test('Tiket 18: custom fractional qty checkout & void restores stock and cash atomically', () async {
      final beforeCash = await db.getCashDrawerBalance();
      final bawang = await db.getProductById('prod-bawang-merah');
      expect(bawang, isNotNull);
      final beforeStock = bawang!.stockQty;

      final res = await checkoutService.checkoutCash(
        items: [
          CartItem(
            productId: bawang.id,
            label: bawang.name,
            unit: bawang.unit,
            unitPrice: bawang.sellPrice,
            qty: 0.35, // custom fractional qty
          ),
        ],
        paidAmount: 20000,
      );
      expect(res.totalAmount, (bawang.sellPrice * 0.35).round());

      await checkoutService.voidStoreTransaction(
        txId: res.transactionId,
        reason: 'Salah timbang berat',
      );

      final afterCash = await db.getCashDrawerBalance();
      final afterBawang = await db.getProductById('prod-bawang-merah');
      final voidedTx = await db.getStoreTransactionById(res.transactionId);

      expect(afterCash, beforeCash);
      expect(afterBawang!.stockQty, closeTo(beforeStock, 0.001));
      expect(voidedTx!.status, 'voided');
      expect(voidedTx.voidReason, 'Salah timbang berat');
    });

    test('Tiket 19: Jasa Saldo void reverses digital balance & cash, Kasbon WA reminder formats active entries', () async {
      final beforeCash = await db.getCashDrawerBalance();
      final danaBefore = (await db.getBalanceSourceById('src-dana'))!.balance;

      final txRes = await jasaService.recordTransaction(
        serviceType: JasaSaldoType.topUpTransfer,
        balanceSourceId: 'src-dana',
        principalAmount: 50000,
        adminFee: 2000,
        paymentMethod: JasaSaldoPaymentMethod.cash,
      );

      await jasaService.voidBalanceServiceTransaction(
        txId: txRes.transactionId,
        reason: 'Salah nomor tujuan',
      );

      expect(await db.getCashDrawerBalance(), beforeCash);
      expect((await db.getBalanceSourceById('src-dana'))!.balance, danaBefore);

      final cust = await kasbonService.createQuickCustomer(name: 'Bu Sari');
      await checkoutService.checkoutKasbon(
        items: const [
          CartItem(
            productId: 'prod-minyak-1l',
            label: 'Minyak Goreng 1L',
            unit: 'liter',
            unitPrice: 18000,
            qty: 1,
          ),
        ],
        customerId: cust.id,
      );
      final history = await kasbonService.getCustomerHistory(cust.id);
      final waMsg = kasbonService.buildWhatsAppReminderText(history);
      expect(waMsg, contains('Bu Sari'));
      expect(waMsg, contains('TOKO SYIFA'));
      expect(waMsg, contains('Rp18.000'));
    });

    test('Tiket 20: manual CashMovement, Close Shift reconciliation & PeriodReport gross profit + unified list', () async {
      final beforeCash = await db.getCashDrawerBalance();
      await cashOps.recordManualMovement(
        amount: 15000,
        isCashIn: false,
        category: CashMovementCategory.operasional,
        note: 'Beli kantong plastik',
      );
      expect(await db.getCashDrawerBalance(), beforeCash - 15000);

      final recon = await cashOps.closeCashShift(
        physicalCashAmount: beforeCash - 15000,
      );
      expect(recon.isMatched, isTrue);
      expect(recon.statusLabel, 'Cocok');

      final report = await masterService.getPeriodReport(ReportPeriod.today);
      expect(report.manualCashOut, 15000);
      expect(report.transactions.any((t) => t.kind == 'cash_movement'), isTrue);
    });
  });
}
