enum ExpiryBadgeStatus { none, safe, expiringSoon, expired }

String formatRupiah(int amount) {
  final sign = amount < 0 ? '-' : '';
  final digits = amount.abs().toString();
  final buffer = StringBuffer();
  for (var i = 0; i < digits.length; i++) {
    final fromEnd = digits.length - i;
    buffer.write(digits[i]);
    if (fromEnd > 1 && fromEnd % 3 == 1) {
      buffer.write('.');
    }
  }
  return '${sign}Rp$buffer';
}

/// Memformat angka stok/qty desimal bergaya Indonesia tanpa nol berlebih
/// (misal 18.0 -> "18", 0.25 -> "0,25", 1.5 -> "1,5").
String formatQty(num qty) {
  final value = qty.toDouble();
  if ((value - value.roundToDouble()).abs() < 1e-6) {
    return value.round().toString();
  }
  final fixed = value.toStringAsFixed(2).replaceFirst(RegExp(r'\.?0+$'), '');
  return fixed.replaceAll('.', ',');
}

const _indonesianMonths = [
  'Jan',
  'Feb',
  'Mar',
  'Apr',
  'Mei',
  'Jun',
  'Jul',
  'Agu',
  'Sep',
  'Okt',
  'Nov',
  'Des',
];

String formatShortDate(DateTime date) {
  final local = date.toLocal();
  return '${local.day} ${_indonesianMonths[local.month - 1]} ${local.year}';
}

/// Mengklasifikasikan badge kadaluarsa berdasarkan batch aktif terdekat (ADR-0003).
ExpiryBadgeStatus classifyExpiryStatus(
  DateTime? nearestExpiry, {
  DateTime? now,
}) {
  if (nearestExpiry == null) return ExpiryBadgeStatus.none;
  final ref = now ?? DateTime.now();
  final today = DateTime(ref.year, ref.month, ref.day);
  final expDay = DateTime(
    nearestExpiry.year,
    nearestExpiry.month,
    nearestExpiry.day,
  );
  final daysLeft = expDay.difference(today).inDays;
  if (daysLeft < 0) return ExpiryBadgeStatus.expired;
  if (daysLeft <= 14) return ExpiryBadgeStatus.expiringSoon;
  return ExpiryBadgeStatus.safe;
}
