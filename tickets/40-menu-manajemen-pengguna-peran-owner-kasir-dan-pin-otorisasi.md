---
id: 40
title: Menu Manajemen Pengguna (User Management), Peran Owner/Kasir & PIN Otorisasi
status: todo
priority: high
spec: SPEC-V6-OPERATIONAL-CONTROLS-USER-MANAGEMENT.md
blocked_by: [31]
---
# Tiket 40: Menu Manajemen Pengguna (User Management), Peran & PIN Otorisasi

## Scope
- Bangun menu tersendiri **`Manajemen Pengguna`** di bawah `Tab Laporan > Pengaturan` (khusus peran `Owner`).
- **CRUD Pengguna**: tambah, edit, aktif/nonaktifkan akun pengguna (nama, peran `Owner` atau `Kasir`, PIN 4-6 digit tersimpan dalam bentuk hash aman di SQLite & tersinkron ke server cloud).
- **Matriks Izin Peran**:
  - `Owner`: akses penuh ke seluruh modul, `Manajemen Pengguna`, `Ubah Harga`, `Batal Nota`, `Diskon` tanpa batas, `Lihat Laba Bersih`, `Ekspor Laporan`, dan `Tutup Kas`.
  - `Kasir`: akses penuh transaksi (`Toko`, `Saldo`, `Kasbon`), Restok, Catat Basi, dan Tutup Kas; aksi sensitif (`Batal Nota`, `Ubah Harga`, `Diskon > batas konfigurasi`, `Lihat Laba Bersih`, `Hapus Produk`) dilindungi oleh **Modal PIN Otorisasi Owner**.
- **Ganti Kasir Ber-PIN**: perpindahan akun aktif di perangkat wajib memasukkan PIN pengguna tujuan dan dicatat ke `Log Audit`.

## Acceptance Criteria
- `Owner` dapat menambah akun `Kasir 2`, mengatur PIN, dan menonaktifkan akun lama dari menu `Manajemen Pengguna`.
- Saat login sebagai `Kasir`, mengetuk `Batal Nota` atau `Ubah Harga` memunculkan modal PIN Owner; input PIN valid membuka aksi dan mencatat `approved_by` pada `Log Audit`.
- Akses ke menu `Manajemen Pengguna` dan angka `Laba Bersih` tersembunyi/terkunci bagi peran `Kasir`.
