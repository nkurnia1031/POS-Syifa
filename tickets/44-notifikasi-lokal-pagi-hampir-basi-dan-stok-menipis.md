---
id: 44
title: Notifikasi Lokal Pagi Otomatis (Barang Hampir Basi & Stok Menipis)
status: todo
priority: medium
spec: SPEC-V7-PRINT-WHATSAPP-NOTIF-BACKUP.md
blocked_by: [29, 39]
---
# Tiket 44: Notifikasi Lokal Pagi (Hampir Basi & Stok Menipis)

## Scope
- Tambahkan pengaturan `Pengingat Pagi Otomatis` (toggle aktif/nonaktif + pemilih jam, default `07:30 WIB`) di `Tab Laporan > Pengaturan`.
- Jadwalkan notifikasi lokal Android secara offline yang mengecek produk `Hampir Basi` (batch FEFO `<= 3 hari`) dan produk dengan `stok <= batas minimum`.
- Mengetuk notifikasi langsung membuka `Toko > Produk` dengan filter `Hampir Basi` atau `Daftar Belanja Stok`.

## Acceptance Criteria
- Saat ada produk hampir basi atau stok menipis, notifikasi lokal muncul sesuai jam terjadwal tanpa membutuhkan koneksi internet.
