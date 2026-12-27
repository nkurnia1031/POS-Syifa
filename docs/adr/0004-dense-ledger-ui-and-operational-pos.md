# ADR 0004: Dense Ledger UI, Live-Backdrop Modals & Operational POS Workflows

## Status
Accepted (2026-12-26)

## Context
Audit visual V2 menemukan beberapa area kosong pada layar (di belakang bottom sheet yang tertutup scrim abu-abu kosong, ruang bawah tab Jasa Saldo, Kasbon, Laporan Harian, dan Pratinjau Struk 58mm), tidak adanya daftar transaksi langsung di masing-masing menu, serta label `"Simulasi"` pada tombol cetak Bluetooth yang membuat aplikasi terlihat seperti prototipe, bukan aplikasi POS operasional.

## Decision
1. **Live-Backdrop & Proportional Modal Heights**: Semua modal bottom sheet wajib merender layar induk tetap hidup di balik scrim gelap transparan lembut (`rgba(15, 23, 42, 0.42)`). Form panjang (`Tambah/Edit Produk`, `Checkout`) memakai tinggi 85% layar; sheet ringkas (`FractionalQtySheet`, `RestockBatchSheet`, `Detail Kasbon`, `Bayar Cicil`) memakai tinggi 55-60%.
2. **In-Menu Transaction Visibility & Multi-Device Sync Parity**: Setiap tab utama menampilkan **Riwayat Transaksi Hari Ini** sesuai konteksnya (`Kasir Toko` via sub-tab `Katalog | Riwayat (N)`, `Jasa Saldo` di bawah form, `Kasbon` via seksi `Aktivitas Kasbon & Cicilan Hari Ini`, dan `Laporan Harian` di bawah KPI lengkap dengan filter, status `Tersinkron`/`Tersimpan Lokal`, serta asal perangkat `HP 1`/`HP 2`). Pada skenario sinkronisasi 2 HP, kedua HP menampilkan kedua transaksi hasil penggabungan.
3. **Operational POS Completeness**:
   - Tombol pintas `Kelola Sumber` di tab `Jasa Saldo`, kolom input bebas `Berat / Qty Custom` terbuka di bawah preset `FractionalQtySheet`, dan tombol nominal uang cepat (`Uang Pas`, `Rp20rb`, `Rp50rb`, `Rp100rb`, `Rp150rb`) di `Checkout`.
   - Strip 3 metrik di `Kelola Produk`, `Kas Masuk / Keluar` (`CashMovements`), `Tutup Kas` (rekonsiliasi uang fisik laci + cetak rekap 58mm), estimasi `Laba Kotor Toko`, panel `Perlu Perhatian` (Exp & Stok Menipis) + `Produk Terlaris` + filter periode (`Hari Ini`/`7 Hari`/`Bulan Ini`) di `Laporan`.
   - `Batalkan Transaksi` (void dengan alasan + pembalikan stok batch FEFO & saldo otomatis + status `Dibatalkan` untuk jejak audit).
   - `Kirim Pengingat WA` di `Kasbon`, `Pengaturan Toko & Printer` (nama toko, alamat/HP, catatan kaki struk, printer Bluetooth default), serta panel status `Printer Thermal Bluetooth` dan label cetak operasional nyata tanpa kata `"Simulasi"`.
4. **1:1 Flutter-to-Hyperframes Video Parity**: Seluruh komponen, modal, dan alur operasional V3 wajib diterapkan di aplikasi Flutter sekaligus direfleksikan 1:1 pada seri 5 video tutorial Hyperframes.

## Consequences
- Layar tidak lagi menyisakan ruang kosong mati di menu mana pun.
- Angka KPI Laporan Harian (Omzet, Laba Kotor, Laba Jasa, Kas Tunai, Kasbon, Saldo Digital) dapat diverifikasi langsung baris demi baris pada daftar transaksi di layar yang sama.
- Membutuhkan pembaruan Flutter UI + domain/seam tests serta render ulang 5 video tutorial Hyperframes V3 agar tetap 1:1.
