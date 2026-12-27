# 20: Laporan Operasional Lengkap (Kas Masuk/Keluar, Tutup Kas 58mm, Laba Kotor, Perlu Perhatian, Terlaris & Daftar Transaksi)

**What to build:** Melengkapi tab `Laporan/Kelola` agar berfungsi sebagai pusat kendali harian warung tanpa ruang kosong: menambahkan filter periode (`Hari Ini` | `7 Hari` | `Bulan Ini`), sub-angka `Laba Kotor Toko` di bawah Omzet, tombol cepat `+ Kas Masuk / Keluar` (`CashMovements`), fitur `Tutup Kas` (input uang fisik laci, hitung Cocok/Selisih otomatis, cetak struk rekap 58mm), kartu `Perlu Perhatian` (Segera Exp & Stok Menipis), strip `Produk Terlaris`, strip 3 metrik di sub-tab `Kelola Produk`, serta `Daftar Transaksi Hari Ini` terfilter lengkap dengan asal perangkat (`HP 1`/`HP 2`) dan status sinkronisasi (`Tersinkron`/`Tersimpan Lokal`).

**Blocked by:** 18: Kepadatan Kasir Toko (Sub-Tab Riwayat, Qty Pecahan Custom, Uang Cepat) & Batalkan Transaksi; 19: Kepadatan Jasa Saldo (Kelola Sumber, Riwayat Harian, Void) & Kasbon (Aktivitas Harian + Pengingat WA)

**Status:** ready-for-agent

- [ ] `Laporan Harian` menyediakan filter periode (`Hari Ini` | `7 Hari` | `Bulan Ini`) dan menampilkan sub-angka `Laba Kotor Toko` (selisih harga jual vs HPP) berdampingan dengan `Laba Jasa Saldo`.
- [ ] Tombol `+ Kas Masuk / Keluar` mencatat mutasi kas operasional (`Operasional`, `Kulakan Tunai`, `Setor/Tarik Modal`) ke tabel `CashMovements`, langsung memperbarui `Kas Tunai`, dan tampil di `Daftar Transaksi Hari Ini`.
- [ ] Tombol `Tutup Kas` membuka sheet input `Uang Fisik di Laci (Rp)`, menghitung status `Cocok` atau `Selisih (+/-)` terhadap `Kas Tunai` sistem, menyimpan riwayat rekonsiliasi, dan menyediakan cetak rekap Tutup Kas 58mm.
- [ ] Kartu `Perlu Perhatian` (Segera Exp & Stok Menipis dengan tombol cepat `+ Stok`), strip `Produk Terlaris` (top 3), dan `Daftar Transaksi Hari Ini` terfilter (`Semua` | `Kasir Toko` | `Jasa Saldo` | `Cicilan` | `Kas`) tampil lengkap di bawah KPI dengan asal perangkat (`HP 1`/`HP 2`) & status sync, cocok 100% dengan angka KPI.
- [ ] Sub-tab `Kelola Produk` menampilkan strip ringkasan 3 metrik (`Total Produk`, `Segera Exp`, `Stok Menipis`) di atas daftar produk.
- [ ] Seam test memverifikasi perhitungan Laba Kotor Toko, mutasi `CashMovements`, rekonsiliasi `Tutup Kas`, agregasi Produk Terlaris, dan konsistensi angka KPI terhadap Daftar Transaksi.
