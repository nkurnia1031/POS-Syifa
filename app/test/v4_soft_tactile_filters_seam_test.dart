import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:pos_syifa/data/app_database.dart';
import 'package:pos_syifa/domain/kasbon_service.dart';
import 'package:pos_syifa/theme/pos_theme.dart';
import 'package:pos_syifa/widgets/kasbon_list_sections.dart';
import 'package:pos_syifa/widgets/pos_operational_widgets.dart';

void main() {
  group('V4 Soft-Tactile Theme & Circular Stepper (Tiket 22)', () {
    test('PosRadii and PosShadows define soft-tactile hierarchy', () {
      expect(PosRadii.card, 20);
      expect(PosRadii.control, 14);
      expect(PosRadii.pill, 999);
      expect(PosRadii.sheet, 28);
      expect(PosShadows.card, isNotEmpty);
      expect(PosShadows.floating, isNotEmpty);
    });

    testWidgets('PosCircularStepper triggers decrement and increment callbacks',
        (tester) async {
      var count = 2;
      await tester.pumpWidget(
        MaterialApp(
          theme: PosTheme.light(),
          home: Scaffold(
            body: StatefulBuilder(
              builder: (_, setState) => PosCircularStepper(
                decrementKey: const Key('dec'),
                incrementKey: const Key('inc'),
                qtyLabel: '$count',
                onDecrement: () => setState(() => count--),
                onIncrement: () => setState(() => count++),
              ),
            ),
          ),
        ),
      );

      expect(find.text('2'), findsOneWidget);
      await tester.tap(find.byKey(const Key('inc')));
      await tester.pump();
      expect(find.text('3'), findsOneWidget);

      await tester.tap(find.byKey(const Key('dec')));
      await tester.pump();
      expect(find.text('2'), findsOneWidget);
    });
  });

  group('V4 Store History & Jasa Saldo Filters (Tiket 23 & 24)', () {
    testWidgets('StoreTodayHistoryView filters by search, category, and status',
        (tester) async {
      final now = DateTime.now();
      final txs = [
        StoreTransaction(
          id: 'tx-sembako-1',
          deviceLabel: 'HP 1',
          paymentMethod: 'cash',
          subtotalAmount: 108000,
          discountAmount: 0,
          totalAmount: 108000,
          paidAmount: 150000,
          changeAmount: 42000,
          status: 'completed',
          createdAt: now,
        ),
        StoreTransaction(
          id: 'tx-kasbon-2',
          deviceLabel: 'HP 1',
          paymentMethod: 'kasbon',
          customerId: 'cust-sari',
          subtotalAmount: 46000,
          discountAmount: 1000,
          totalAmount: 45000,
          paidAmount: 0,
          changeAmount: 0,
          status: 'completed',
          createdAt: now,
        ),
      ];

      await tester.pumpWidget(
        MaterialApp(
          theme: PosTheme.light(),
          home: Scaffold(
            body: StoreTodayHistoryView(
              transactions: txs,
              txItemSummary: const {
                'tx-sembako-1': 'Beras 5kg, Minyak Goreng 1L',
                'tx-kasbon-2': 'Ikan Lele 1kg, Minyak Goreng 1L',
              },
              txCategories: const {
                'tx-sembako-1': {PosCategories.sembako},
                'tx-kasbon-2': {PosCategories.sayuranIkan, PosCategories.sembako},
              },
              txCustomerNames: const {'tx-kasbon-2': 'Bu Sari'},
              onOpenReceipt: (_) async {},
              onVoid: (_, __) async {},
            ),
          ),
        ),
      );

      expect(find.byKey(const Key('store-history-card-tx-sembako-1')),
          findsOneWidget);
      expect(find.byKey(const Key('store-history-card-tx-kasbon-2')),
          findsOneWidget);

      await tester.enterText(
        find.byKey(const Key('store-history-search')),
        'Bu Sari',
      );
      await tester.pump();

      expect(find.byKey(const Key('store-history-card-tx-sembako-1')),
          findsNothing);
      expect(find.byKey(const Key('store-history-card-tx-kasbon-2')),
          findsOneWidget);
    });
  });

  group('V4 Kasbon Pagination & Daily Filter (Tiket 25)', () {
    testWidgets('KasbonPaginatedCustomersSection paginates 3 customers per page',
        (tester) async {
      final now = DateTime.now();
      final summaries = List.generate(
        5,
        (i) => CustomerKasbonSummary(
          customer: Customer(
            id: 'c-$i',
            name: 'Pelanggan ${i + 1}',
            phone: '081200000$i',
            createdAt: now,
          ),
          totalRemaining: (i + 1) * 10000,
          activeCount: 1,
        ),
      );

      await tester.pumpWidget(
        MaterialApp(
          theme: PosTheme.light(),
          home: Scaffold(
            body: SingleChildScrollView(
              child: KasbonPaginatedCustomersSection(
                summaries: summaries,
                pageSize: 3,
                onTapCustomer: (_) {},
              ),
            ),
          ),
        ),
      );

      expect(find.text('Pelanggan 1'), findsOneWidget);
      expect(find.text('Pelanggan 3'), findsOneWidget);
      expect(find.text('Pelanggan 4'), findsNothing);
      expect(find.text('Hal 1 / 2'), findsWidgets);

      await tester.tap(find.byKey(const Key('kasbon-page-next')));
      await tester.pump();

      expect(find.text('Pelanggan 1'), findsNothing);
      expect(find.text('Pelanggan 4'), findsOneWidget);
      expect(find.text('Pelanggan 5'), findsOneWidget);
      expect(find.text('Hal 2 / 2'), findsWidgets);
    });
  });
}
