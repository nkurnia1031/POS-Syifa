---
id: 37
title: Tahan Nota (Hold / Park Cart) di Kasir Toko
status: todo
priority: medium
spec: SPEC-V6-OPERATIONAL-CONTROLS-USER-MANAGEMENT.md
blocked_by: [28]
---
# Tiket 37: Tahan Nota (Hold / Park Cart) di Kasir Toko

## Scope
- Tambahkan tombol `Tahan Nota` pada keranjang belanja `Tab Toko > Katalog` (dengan label opsional seperti nama/ciri pelanggan).
- Simpan keranjang tertahan secara lokal (tidak memotong stok sampai Checkout selesai) dan tampilkan badge `Tertahan (N)` di bagian atas `Katalog`.
- Kasir dapat membuka daftar nota tertahan untuk melanjutkan (`Lanjutkan`) ke keranjang aktif atau menghapus (`Hapus`) nota batal.

## Acceptance Criteria
- Kasir dapat menahan keranjang Pelanggan A, melayani dan mencetak struk Pelanggan B sampai selesai, lalu melanjutkan keranjang Pelanggan A tanpa kehilangan item maupun berat desimal barang curah.
