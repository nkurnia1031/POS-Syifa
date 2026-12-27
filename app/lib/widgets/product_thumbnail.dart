import 'dart:io';
import 'package:flutter/material.dart';
import '../domain/master_data_service.dart';
import '../theme/pos_theme.dart';

/// Menampilkan foto lokal produk (`imagePath`) atau fallback rapi sesuai kategori.
class ProductThumbnail extends StatelessWidget {
  final String? imagePath;
  final String category;
  final double height;
  final double? width;
  final BorderRadius? borderRadius;

  const ProductThumbnail({
    super.key,
    required this.imagePath,
    required this.category,
    this.height = 72,
    this.width,
    this.borderRadius,
  });

  Widget _fallback() {
    final tint = PosCategories.tintFor(category);
    final ink = PosCategories.inkFor(category);
    return Container(
      width: width,
      height: height,
      color: tint,
      alignment: Alignment.center,
      child: Icon(
        PosCategories.iconFor(category),
        size: height >= 64 ? 28 : 22,
        color: ink,
      ),
    );
  }

  @override
  Widget build(BuildContext context) {
    final path = imagePath?.trim();
    Widget imageWidget;
    if (path == null || path.isEmpty) {
      imageWidget = _fallback();
    } else if (path.startsWith('assets/')) {
      imageWidget = Image.asset(
        path,
        width: width,
        height: height,
        fit: BoxFit.cover,
        errorBuilder: (_, __, ___) => _fallback(),
      );
    } else {
      final file = File(path);
      imageWidget = file.existsSync()
          ? Image.file(
              file,
              width: width,
              height: height,
              fit: BoxFit.cover,
              errorBuilder: (_, __, ___) => _fallback(),
            )
          : _fallback();
    }

    if (borderRadius != null) {
      return ClipRRect(borderRadius: borderRadius!, child: imageWidget);
    }
    return imageWidget;
  }
}

/// Badge status kadaluarsa otomatis berdasarkan batch aktif terdekat (ADR-0003):
/// >14 hari netral, <=14 hari Amber (`Segera Exp`), lewat Merah (`Kadaluarsa`).
class ExpiryStatusBadge extends StatelessWidget {
  final ProductExpirySummary? summary;
  final bool compact;

  const ExpiryStatusBadge({
    super.key,
    required this.summary,
    this.compact = false,
  });

  @override
  Widget build(BuildContext context) {
    final data = summary;
    if (data == null ||
        data.nearestExpiry == null ||
        data.status == ExpiryBadgeStatus.none) {
      return const SizedBox.shrink();
    }

    final Color bg;
    final Color fg;
    final String label;
    final dateText = formatShortDate(data.nearestExpiry!);

    switch (data.status) {
      case ExpiryBadgeStatus.expired:
        bg = PosColors.dangerSoft;
        fg = PosColors.dangerText;
        label = compact ? 'Kadaluarsa' : 'Kadaluarsa ($dateText)';
        break;
      case ExpiryBadgeStatus.expiringSoon:
        bg = PosColors.kasbonSoft;
        fg = PosColors.kasbonText;
        label = compact ? 'Segera Exp' : 'Segera Exp ($dateText)';
        break;
      case ExpiryBadgeStatus.safe:
        bg = PosColors.surfaceMuted;
        fg = PosColors.textSecondary;
        label = 'Exp $dateText';
        break;
      case ExpiryBadgeStatus.none:
        return const SizedBox.shrink();
    }

    return Container(
      padding: const EdgeInsets.symmetric(horizontal: 6, vertical: 2),
      decoration: BoxDecoration(
        color: bg,
        borderRadius: BorderRadius.circular(PosRadii.badge),
      ),
      child: Text(
        label,
        maxLines: 1,
        overflow: TextOverflow.ellipsis,
        style: TextStyle(
          color: fg,
          fontSize: 11,
          fontWeight: FontWeight.w700,
        ),
      ),
    );
  }
}
