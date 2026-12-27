---
id: 29
title: Pindah Kelola Produk ke Tab Toko (Filter, Grid/List, Detail + Transaksi, Form Tambah Stok FEFO & Catat Basi)
status: todo
priority: high
spec: SPEC-V5-HYBRID-UI-INVENTORY-AUDIT-CLOUD.md
blocked_by: [27]
---
# Tiket 29: Sub-Tab Produk di Tab Toko, Detail Produk, Form Tambah Stok & Catat Produk Basi

## Scope
- Pindahkan menu `Kelola Produk` ke sub-tab ke-3 di Tab `Toko`: `Katalog | Riwayat | Produk` (Layar 07).
- Tambahkan filter produk (search, kategori, `Hampir Basi FEFO`) dan toggle tampilan **Grid / List**.
- Buat halaman **Detail Produk** (Layar 08) berisi harga jual/modal, margin %, stok aktif, tautan `Riwayat Harga >`, tombol `Restok Batch FEFO`, tombol `Catat Basi`, dan **Daftar Transaksi Terkait Produk** (jual, restok, basi lengkap kasir & device).
- Buat **Form Tambah Stok / Restok Batch FEFO** (Layar 10) dengan qty masuk, harga modal, tgl kedaluwarsa, supplier, dan opsi sumber belanja (`Dana Pribadi / Luar` default vs `Potong Kas Laci`).
- Buat **Form Catat Produk Basi / Dibuang** (Layar 11) + tabel `stock_waste_logs` yang memotong stok batch dan menghitung kerugian modal (`qty * unit_cost`).

## Acceptance Criteria
- Tab `Toko` memiliki 3 sub-tab fungsional (`Katalog`, `Riwayat`, `Produk`).
- Toggle `Grid` / `List` di `Toko > Produk` berfungsi instan.
- Restok default `Dana Pribadi` tidak mengubah Kas Laci; pilihan `Potong Kas Laci` mencatat arus kas keluar.
- Catat produk basi memotong stok batch dan muncul di Detail Produk serta Laporan Kerugian Basi.
