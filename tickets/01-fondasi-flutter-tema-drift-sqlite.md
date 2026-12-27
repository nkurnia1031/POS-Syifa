# 01: Fondasi Flutter, Tema Clean Warm-Market & Drift SQLite Lokal

**What to build:** Menyiapkan proyek Flutter Android yang dapat langsung dijalankan dengan penyimpanan lokal Drift SQLite berisi data contoh realistis toko Syifa, penerapan token visual `DESIGN.md` (tema Clean Warm-Market, target sentuh minimal 48px, serta 3 state wajib empty/loading/error), navigasi 1 tangan untuk 5 layar utama, dan indikator status koneksi (Online / simulasi Offline).

**Blocked by:** None (can start immediately)

**Status:** done (verifikasi lokal `flutter test` diperlukan di mesin ber-SDK Flutter)

- [x] Proyek Flutter disusun di `app/` dengan navigasi bawah 5 menu (Kasir Toko, Jasa Saldo, tombol tengah Scan, Kasbon, Laporan/Kelola).
- [x] Token warna, tipografi tabular Rupiah, dan komponen 3 state wajib (`empty`, `loading`, `error`) terpasang sesuai `DESIGN.md`.
- [x] Skema lokal Drift SQLite (`CatalogProducts`, `BalanceSources`, `Customers`, `CashDrawers`) dan seeding idempoten data awal Toko Syifa tersedia.
- [x] Indikator status koneksi di header dapat di-toggle antara `Online` dan `Offline (Tersimpan Lokal)`.
- [x] Unit test seam database dan widget test seam navigasi shell ditulis di `app/test/`.
