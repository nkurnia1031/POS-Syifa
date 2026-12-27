import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:pos_syifa/data/app_database.dart';
import 'package:pos_syifa/main.dart';
import 'package:pos_syifa/state/connection_controller.dart';
import 'package:pos_syifa/theme/pos_theme.dart';
import 'package:pos_syifa/widgets/pos_state_view.dart';

void main() {
  testWidgets('navigasi menu utama, pencarian katalog, dan toggle status Online/Offline berfungsi', (tester) async {
    final db = AppDatabase.inMemory();
    addTearDown(db.close);
    final conn = ConnectionController(initialOnline: true);

    await tester.pumpWidget(PosSyifaApp(database: db, connectionController: conn));
    await tester.pumpAndSettle();

    expect(PosColors.canvas, const Color(0xFFF6F7F5));
    expect(find.text('Kasir Toko'), findsWidgets);
    expect(find.text('Toko Syifa'), findsOneWidget);
    expect(find.text('Beras Ramos 5kg'), findsOneWidget);
    expect(find.text('Online'), findsOneWidget);

    await tester.enterText(find.byKey(const Key('kasir-search-input')), 'Minyak');
    await tester.pumpAndSettle();
    expect(find.text('Beras Ramos 5kg'), findsNothing);
    expect(find.textContaining('Minyak'), findsOneWidget);

    await tester.tap(find.byKey(const Key('kasir-search-clear')));
    await tester.pumpAndSettle();
    expect(find.text('Beras Ramos 5kg'), findsOneWidget);

    await tester.tap(find.text('Online'));
    await tester.pumpAndSettle();
    expect(find.text('Offline - Tersimpan Lokal'), findsOneWidget);

    await tester.tap(find.text('Jasa Saldo'));
    await tester.pumpAndSettle();
    expect(find.text('Preview Dampak Transaksi'), findsOneWidget);
    expect(find.text('DANA'), findsOneWidget);

    await tester.tap(find.text('Kasbon'));
    await tester.pumpAndSettle();
    expect(find.text('Bu Sari'), findsOneWidget);

    await tester.tap(find.text('Laporan/Kelola'));
    await tester.pumpAndSettle();
    expect(find.textContaining('Laba Jasa Saldo'), findsOneWidget);
    expect(find.text('Posisi Kas Tunai (Laci)'), findsOneWidget);
  });

  testWidgets('PosStateView menampilkan state loading, empty, dan error', (tester) async {
    await tester.pumpWidget(
      const MaterialApp(
        home: Scaffold(
          body: PosStateView(
            state: PosViewState.loading,
            child: Text('Konten'),
          ),
        ),
      ),
    );
    expect(find.byType(ListView), findsOneWidget);

    await tester.pumpWidget(
      const MaterialApp(
        home: Scaffold(
          body: PosStateView(
            state: PosViewState.empty,
            emptyTitle: 'Kosong',
            child: Text('Konten'),
          ),
        ),
      ),
    );
    expect(find.text('Kosong'), findsOneWidget);

    var retried = false;
    await tester.pumpWidget(
      MaterialApp(
        home: Scaffold(
          body: PosStateView(
            state: PosViewState.error,
            onRetry: () => retried = true,
            child: const Text('Konten'),
          ),
        ),
      ),
    );

    expect(find.text('Coba Lagi'), findsOneWidget);
    await tester.tap(find.text('Coba Lagi'));
    expect(retried, isTrue);
  });
}
