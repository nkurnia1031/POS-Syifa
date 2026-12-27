import 'package:flutter_test/flutter_test.dart';
import 'package:pos_syifa/data/app_database.dart';
import 'package:pos_syifa/domain/store_checkout_service.dart';
import 'package:pos_syifa/widgets/receipt_preview_sheet.dart';

void main() {
  group('Tiket 17 Seam: StoreSettings & Operational 58mm Receipt', () {
    late AppDatabase db;

    setUp(() async {
      db = AppDatabase.inMemory();
      await db.seedDemoDataIfEmpty();
    });

    tearDown(() async {
      await db.close();
    });

    test('default StoreSettings seeded and persists updates', () async {
      final initial = await db.getStoreSettings();
      expect(initial.storeName, 'TOKO SYIFA');
      expect(initial.printerName, 'RPP02N Thermal 58mm');

      final updated = await db.saveStoreSettings(
        storeName: 'TOKO SYIFA BANJAR',
        storeSubtitle: 'Sembako, Sayur Segar & Agen Saldo',
        storeAddress: 'Jl. Merdeka No. 88, Banjar',
        storePhone: '0813-9999-0001',
        receiptFooter: 'Barang yang sudah dibeli dicek sebelum pulang',
        printerName: 'EPPOS EP58D Bluetooth',
      );

      expect(updated.storeName, 'TOKO SYIFA BANJAR');
      expect(updated.printerName, 'EPPOS EP58D Bluetooth');

      final reloaded = await db.getStoreSettings();
      expect(reloaded.storeAddress, 'Jl. Merdeka No. 88, Banjar');
      expect(reloaded.storePhone, '0813-9999-0001');
      expect(reloaded.receiptFooter, 'Barang yang sudah dibeli dicek sebelum pulang');
    });

    test('ThermalReceiptData applies StoreSetting and builds WhatsApp text without simulation wording', () async {
      final setting = await db.saveStoreSettings(
        storeName: 'TOKO SYIFA',
        storeSubtitle: 'Sembako, Sayur & Jasa Saldo',
        storeAddress: 'Jl. Pasar Baru No. 12, Banjar',
        storePhone: '0812-3456-7890',
        receiptFooter: 'Terima kasih sudah berbelanja',
        printerName: 'RPP02N Thermal 58mm',
      );

      final receipt = ThermalReceiptData.fromStoreCheckout(
        result: const CheckoutResult(
          transactionId: 'tx-toko-001',
          subtotalAmount: 108000,
          discountAmount: 0,
          totalAmount: 108000,
          paidAmount: 150000,
          changeAmount: 42000,
          paymentMethod: PaymentMethod.cash,
        ),
        items: const [
          CartItem(
            productId: 'prod-bawang',
            label: 'Bawang Merah',
            unit: 'kg',
            unitPrice: 40000,
            qty: 0.25,
          ),
        ],
        storeSetting: setting,
      );

      expect(receipt.storeName, 'TOKO SYIFA');
      expect(receipt.storeAddress, 'Jl. Pasar Baru No. 12, Banjar');
      expect(receipt.printerName, 'RPP02N Thermal 58mm');

      final waText = receipt.toWhatsAppText();
      expect(waText, contains('*TOKO SYIFA*'));
      expect(waText, contains('Bawang Merah'));
      expect(waText, contains('*TOTAL: Rp108.000*'));
      expect(waText.toLowerCase(), isNot(contains('simulasi')));
    });
  });
}
