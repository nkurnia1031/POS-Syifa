---
id: 39
title: Daftar Belanja Stok Otomatis (Restock Shopping List) & Bagikan WhatsApp
status: todo
priority: medium
spec: SPEC-V6-OPERATIONAL-CONTROLS-USER-MANAGEMENT.md
blocked_by: [29, 30]
---
# Tiket 39: Daftar Belanja Stok Otomatis & Bagikan WhatsApp

## Scope
- Tambahkan layar `Daftar Belanja Stok` yang dapat diakses dari `Tab Toko > Produk` maupun kartu `Paling Laku` di `Tab Laporan`.
- Isi otomatis dari gabungan produk dengan `stok <= batas minimum` dan produk `Top 5 Paling Laku`, lengkap dengan saran jumlah beli, satuan beli (jika dikonfigurasi di Tiket 36), dan estimasi total dana berdasarkan harga modal terakhir.
- Sediakan checkbox penanda sudah dibeli, tombol tambah item manual, serta tombol `Salin / Kirim WhatsApp` dalam format daftar belanja rapi.

## Acceptance Criteria
- Produk yang stoknya turun di bawah batas minimum langsung muncul di `Daftar Belanja Stok` beserta estimasi total modal belanja.
- Tombol `Kirim WhatsApp` menghasilkan teks daftar belanja terstruktur yang siap dikirim ke pemilik atau pemasok.
