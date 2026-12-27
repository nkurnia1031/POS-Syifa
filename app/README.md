# POS-Syifa (Flutter Android App)

Aplikasi Android offline-first untuk **POS-Syifa** (Tiket 01 sampai Tiket 06: Fondasi Drift SQLite, Kasir Toko Campuran, Scan Barcode Kamera HP, Jasa Saldo Multi-Sumber, Kasbon Pelanggan Cicil/Lunas, serta Laporan Harian & Kelola Master Data).

## Cara Menjalankan di Lokal

1. Pastikan Flutter SDK (>= 3.27 / Dart >= 3.6.0) sudah terpasang.
2. Masuk ke folder `app/` dan jalankan:

```bash
flutter create --platforms=android .
flutter pub get
dart run build_runner build --delete-conflicting-outputs
flutter test
flutter run
```
