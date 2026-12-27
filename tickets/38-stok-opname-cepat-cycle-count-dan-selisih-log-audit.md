---
id: 38
title: Stok Opname Cepat (Cycle Count) & Pencatatan Selisih ke Log Audit
status: todo
priority: medium
spec: SPEC-V6-OPERATIONAL-CONTROLS-USER-MANAGEMENT.md
blocked_by: [29, 31]
---
# Tiket 38: Stok Opname Cepat (Cycle Count)

## Scope
- Tambahkan aksi `Stok Opname` di `Tab Toko > Produk` dengan filter kategori (`Semua`, `Sayuran`, `Sembako`, `Jajanan`).
- Tampilkan daftar produk dengan kolom `Stok Sistem`, input `Stok Fisik` (mendukung angka desimal untuk barang curah), `Selisih (+/-)`, dan estimasi nilai modal selisih.
- Saat disimpan, sistem menyesuaikan batch stok sesuai selisih dan mencatat entri `STOK_OPNAME` lengkap ke `Log Audit` (kasir, perangkat, daftar item berselisih, total nilai selisih).

## Acceptance Criteria
- Mengoreksi stok fisik `Bawang Merah` dari `4.5 kg` ke `4.2 kg` otomatis mencatat selisih `-0.3 kg` (`-Rp9.600` modal) di `Log Audit` dan memperbarui stok aktif.
