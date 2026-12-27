import 'dart:ui';
import 'package:flutter/material.dart';
import 'package:google_fonts/google_fonts.dart';

export '../utils/formatters.dart';

/// Token warna resmi dari DESIGN.md & ADR-0005 (Soft-Tactile Shop Ledger, Mode Terang).
class PosColors {
  static const Color canvas = Color(0xFFF7F8FA);
  static const Color surface = Color(0xFFFFFFFF);
  static const Color surfaceMuted = Color(0xFFF1F5F9);
  static const Color border = Color(0xFFE2E8F0);

  // Domain 1: Kasir Toko (Sembako & Ritel)
  static const Color primary = Color(0xFF0F766E);
  static const Color primarySoft = Color(0xFFE6F4F1);
  static const Color success = Color(0xFF10B981);

  // Domain 2: Jasa Saldo (BRILink & E-Wallet)
  static const Color jasaSaldo = Color(0xFF0284C7);
  static const Color jasaSaldoSoft = Color(0xFFE0F2FE);
  static const Color jasaSaldoText = Color(0xFF0369A1); // WCAG AA >= 4.5:1

  // Domain 3: Kasbon & Peringatan Kadaluarsa
  static const Color kasbon = Color(0xFFF59E0B);
  static const Color kasbonSoft = Color(0xFFFEF3C7);
  static const Color kasbonText = Color(0xFF92400E); // WCAG AA >= 4.5:1

  // Bahaya / Kadaluarsa / Error
  static const Color danger = Color(0xFFB91C1C);
  static const Color dangerSoft = Color(0xFFFEE2E2);
  static const Color dangerText = Color(0xFF991B1B);

  // Tipografi
  static const Color textPrimary = Color(0xFF0F172A);
  static const Color textSecondary = Color(0xFF475569);
}

/// Variasi radius sudut berdasarkan hierarki komponen (R-11, ADR-0005).
class PosRadii {
  static const double badge = 8;
  static const double control = 14;
  static const double thumbnail = 16;
  static const double card = 20;
  static const double sheet = 28;
  static const double pill = 999;
}

/// Elevasi bayangan lembut terarah untuk hierarki kartu & drawer (R-12, ADR-0005).
class PosShadows {
  static const List<BoxShadow> subtle = [
    BoxShadow(
      color: Color(0x0A0F172A),
      blurRadius: 10,
      offset: Offset(0, 2),
    ),
  ];

  static const List<BoxShadow> card = [
    BoxShadow(
      color: Color(0x0E0F172A),
      blurRadius: 18,
      offset: Offset(0, 4),
    ),
  ];

  static const List<BoxShadow> floating = [
    BoxShadow(
      color: Color(0x180F172A),
      blurRadius: 24,
      offset: Offset(0, -4),
    ),
  ];
}

/// Daftar satuan kanonik Produk Katalog (ADR-0003).
class PosUnits {
  static const String pcs = 'pcs';
  static const String kg = 'kg';
  static const String ikat = 'ikat';
  static const String bungkus = 'bungkus';
  static const String liter = 'liter';

  static const List<String> all = [pcs, kg, ikat, bungkus, liter];

  static bool supportsFractional(String unit) => unit == kg || unit == liter;
}

/// Daftar kategori kanonik agar tidak terduplikasi lintas file.
class PosCategories {
  static const String all = 'Semua';
  static const String sembako = 'Sembako';
  static const String sayuranIkan = 'Sayuran & Ikan';
  static const String jajanan = 'Jajanan';

  static const List<String> catalogFilters = [
    all,
    sembako,
    sayuranIkan,
    jajanan,
  ];

  static const List<String> nominalBebas = [
    sayuranIkan,
    jajanan,
    sembako,
  ];

  static IconData iconFor(String category) {
    switch (category) {
      case sembako:
        return Icons.inventory_2_outlined;
      case sayuranIkan:
        return Icons.eco_outlined;
      case jajanan:
        return Icons.local_cafe_outlined;
      default:
        return Icons.grid_view_rounded;
    }
  }

  static Color tintFor(String category) {
    switch (category) {
      case sembako:
        return PosColors.primarySoft;
      case sayuranIkan:
        return const Color(0xFFEAF5E4);
      case jajanan:
        return PosColors.kasbonSoft;
      default:
        return PosColors.surfaceMuted;
    }
  }

  static Color inkFor(String category) {
    switch (category) {
      case sembako:
        return PosColors.primary;
      case sayuranIkan:
        return const Color(0xFF2F6B2F);
      case jajanan:
        return PosColors.kasbonText;
      default:
        return PosColors.textSecondary;
    }
  }
}

/// Stepper melingkar 34px (- / qty / +) untuk keranjang & checkout (ADR-0005).
class PosCircularStepper extends StatelessWidget {
  final String qtyLabel;
  final VoidCallback onDecrement;
  final VoidCallback onIncrement;
  final Color accentColor;
  final Key? decrementKey;
  final Key? incrementKey;

  const PosCircularStepper({
    super.key,
    required this.qtyLabel,
    required this.onDecrement,
    required this.onIncrement,
    this.accentColor = PosColors.primary,
    this.decrementKey,
    this.incrementKey,
  });

  @override
  Widget build(BuildContext context) {
    return Row(
      mainAxisSize: MainAxisSize.min,
      children: [
        Material(
          color: PosColors.surfaceMuted,
          shape: const CircleBorder(),
          child: InkWell(
            key: decrementKey,
            customBorder: const CircleBorder(),
            onTap: onDecrement,
            child: const SizedBox(
              width: 34,
              height: 34,
              child: Icon(
                Icons.remove_rounded,
                size: 18,
                color: PosColors.textPrimary,
              ),
            ),
          ),
        ),
        Padding(
          padding: const EdgeInsets.symmetric(horizontal: 10),
          child: Text(
            qtyLabel,
            style: PosTheme.tabularAmount.copyWith(fontSize: 13.5),
          ),
        ),
        Material(
          color: accentColor,
          shape: const CircleBorder(),
          child: InkWell(
            key: incrementKey,
            customBorder: const CircleBorder(),
            onTap: onIncrement,
            child: const SizedBox(
              width: 34,
              height: 34,
              child: Icon(
                Icons.add_rounded,
                size: 18,
                color: Colors.white,
              ),
            ),
          ),
        ),
      ],
    );
  }
}

class PosTheme {
  static const TextStyle tabularAmount = TextStyle(
    fontFeatures: [FontFeature.tabularFigures()],
    fontWeight: FontWeight.w700,
    color: PosColors.textPrimary,
  );

  static const TextStyle totalAmount = TextStyle(
    fontFeatures: [FontFeature.tabularFigures()],
    fontSize: 24,
    fontWeight: FontWeight.w800,
    letterSpacing: -0.4,
    color: PosColors.primary,
  );

  static const TextStyle sectionTitle = TextStyle(
    fontSize: 15,
    fontWeight: FontWeight.w700,
    letterSpacing: -0.1,
    color: PosColors.textPrimary,
  );

  static ThemeData light() {
    final baseText = GoogleFonts.plusJakartaSansTextTheme().apply(
      bodyColor: PosColors.textPrimary,
      displayColor: PosColors.textPrimary,
    );

    return ThemeData(
      useMaterial3: true,
      brightness: Brightness.light,
      scaffoldBackgroundColor: PosColors.canvas,
      dividerColor: PosColors.border,
      colorScheme: const ColorScheme.light(
        primary: PosColors.primary,
        secondary: PosColors.jasaSaldoText,
        surface: PosColors.surface,
        error: PosColors.danger,
        onPrimary: Colors.white,
        onSecondary: Colors.white,
        onSurface: PosColors.textPrimary,
        onError: Colors.white,
      ),
      textTheme: baseText.copyWith(
        titleLarge: baseText.titleLarge?.copyWith(
          fontSize: 19,
          fontWeight: FontWeight.w700,
          letterSpacing: -0.2,
          color: PosColors.textPrimary,
        ),
        titleMedium: baseText.titleMedium?.copyWith(
          fontSize: 15,
          fontWeight: FontWeight.w600,
          color: PosColors.textPrimary,
        ),
        bodyMedium: baseText.bodyMedium?.copyWith(
          fontSize: 13,
          color: PosColors.textSecondary,
        ),
      ),
      appBarTheme: const AppBarTheme(
        backgroundColor: PosColors.surface,
        foregroundColor: PosColors.textPrimary,
        elevation: 0,
        scrolledUnderElevation: 0,
        surfaceTintColor: Colors.transparent,
      ),
      cardTheme: CardThemeData(
        color: PosColors.surface,
        elevation: 0,
        margin: EdgeInsets.zero,
        shape: RoundedRectangleBorder(
          borderRadius: BorderRadius.circular(PosRadii.card),
          side: const BorderSide(color: PosColors.border),
        ),
      ),
      inputDecorationTheme: InputDecorationTheme(
        filled: true,
        fillColor: PosColors.surface,
        contentPadding: const EdgeInsets.symmetric(horizontal: 16, vertical: 14),
        border: OutlineInputBorder(
          borderRadius: BorderRadius.circular(PosRadii.control),
          borderSide: const BorderSide(color: PosColors.border),
        ),
        enabledBorder: OutlineInputBorder(
          borderRadius: BorderRadius.circular(PosRadii.control),
          borderSide: const BorderSide(color: PosColors.border),
        ),
        focusedBorder: OutlineInputBorder(
          borderRadius: BorderRadius.circular(PosRadii.control),
          borderSide: const BorderSide(color: PosColors.primary, width: 1.8),
        ),
      ),
      chipTheme: ChipThemeData(
        backgroundColor: PosColors.surface,
        padding: const EdgeInsets.symmetric(horizontal: 12, vertical: 10),
        shape: RoundedRectangleBorder(
          borderRadius: BorderRadius.circular(PosRadii.pill),
          side: const BorderSide(color: PosColors.border),
        ),
      ),
      filledButtonTheme: FilledButtonThemeData(
        style: FilledButton.styleFrom(
          minimumSize: const Size(48, 48),
          backgroundColor: PosColors.primary,
          foregroundColor: Colors.white,
          elevation: 0,
          textStyle: const TextStyle(fontSize: 15, fontWeight: FontWeight.w700),
          shape: RoundedRectangleBorder(
            borderRadius: BorderRadius.circular(PosRadii.pill),
          ),
        ),
      ),
      outlinedButtonTheme: OutlinedButtonThemeData(
        style: OutlinedButton.styleFrom(
          minimumSize: const Size(48, 48),
          foregroundColor: PosColors.textPrimary,
          backgroundColor: PosColors.surface,
          side: const BorderSide(color: PosColors.border),
          textStyle: const TextStyle(fontSize: 14, fontWeight: FontWeight.w600),
          shape: RoundedRectangleBorder(
            borderRadius: BorderRadius.circular(PosRadii.pill),
          ),
        ),
      ),
      iconButtonTheme: IconButtonThemeData(
        style: IconButton.styleFrom(
          minimumSize: const Size(44, 44),
        ),
      ),
      snackBarTheme: SnackBarThemeData(
        behavior: SnackBarBehavior.floating,
        backgroundColor: PosColors.textPrimary,
        contentTextStyle: const TextStyle(
          color: Colors.white,
          fontSize: 13,
          fontWeight: FontWeight.w600,
        ),
        shape: RoundedRectangleBorder(
          borderRadius: BorderRadius.circular(PosRadii.control),
        ),
      ),
    );
  }
}

/// Proporsi tinggi standar modal bottom sheet (ADR-0004).
class PosModalHeights {
  static const double longForm = 0.85;
  static const double compact = 0.60;
}

/// Helper standar modal bottom sheet POS-Syifa:
/// mempertahankan layar induk tetap hidup di balik scrim lembut + drag handle.
Future<T?> showPosModalSheet<T>({
  required BuildContext context,
  required WidgetBuilder builder,
  double maxHeightFactor = PosModalHeights.compact,
}) {
  return showModalBottomSheet<T>(
    context: context,
    isScrollControlled: true,
    showDragHandle: true,
    useSafeArea: true,
    barrierColor: const Color(0x6B0F172A),
    backgroundColor: PosColors.surface,
    shape: const RoundedRectangleBorder(
      borderRadius: BorderRadius.vertical(
        top: Radius.circular(PosRadii.sheet),
      ),
    ),
    builder: (ctx) => ConstrainedBox(
      constraints: BoxConstraints(
        maxHeight: MediaQuery.of(ctx).size.height * maxHeightFactor,
      ),
      child: builder(ctx),
    ),
  );
}
