---
id: 30
title: Laporan Grafis 7 Hari, Decision Cards + Drill-Down Top 5 & Rekap Transaksi (Kasir & Device)
status: todo
priority: high
spec: SPEC-V5-HYBRID-UI-INVENTORY-AUDIT-CLOUD.md
blocked_by: [28, 29]
---
# Tiket 30: Laporan Grafis, Decision Cards Drill-Down & Rekap Transaksi Beridentitas Kasir/Device

## Scope
- Bangun sub-tab `Laporan > Ringkasan` (Layar 16) berisi **Grafik Batang Omzet & Laba 7 Hari** serta 4 **Decision Cards**: `Paling Laku`, `Kurang Laku`, `Kerugian Basi`, dan `Laba Bersih` (sudah dikurangi kerugian basi).
- Bangun halaman **Detail Peringkat Produk** (Layar 19) yang terbuka saat kartu `Paling Laku` / `Kurang Laku` diketuk, menampilkan Top 5+ produk (qty terjual, omzet, margin, saran aksi stok).
- Bangun sub-tab `Laporan > Rekap Transaksi` (Layar 17) yang menggabungkan penjualan toko, jasa saldo, cicilan, dan pembuangan basi dengan badge jelas **Kasir penginput** dan **Nama Device**, plus filter per kasir & device.

## Acceptance Criteria
- Grafik 7 hari merender data nyata dari SQLite lokal tanpa library berat yang merusak performa.
- Kartu `Paling Laku` dan `Kurang Laku` dapat diketuk untuk membuka daftar Top 5+ produk.
- Setiap baris di `Rekap Transaksi` menampilkan nama kasir dan device secara konsisten.
