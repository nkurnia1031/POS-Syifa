---
id: 36
title: Multi-Satuan & Konversi Belanja Stok (Dus/Karton ke Pcs/Ikat/Liter)
status: todo
priority: medium
spec: SPEC-V6-OPERATIONAL-CONTROLS-USER-MANAGEMENT.md
blocked_by: [29]
---
# Tiket 36: Multi-Satuan & Konversi Belanja Stok

## Scope
- Tambahkan field opsional `Satuan Beli` (contoh: `dus`, `karton`, `bal`, `karung`) dan `Isi per Satuan Beli` (contoh: `40` untuk 1 dus = 40 pcs) pada form produk di `Toko > Produk`.
- Pada `Form Tambah Stok / Restok FEFO`, tampilkan toggle satuan input (`Satuan Eceran` vs `Satuan Beli`).
- Ketika kasir memasukkan `2 dus` seharga total `Rp232.000` (isi 40 pcs/dus), sistem otomatis mengonversi ke `+80 pcs` dengan harga modal `Rp2.900/pcs` dan menyimpannya ke batch FEFO.

## Acceptance Criteria
- Input Belanja Stok dalam satuan `dus`/`karton` otomatis menambah stok eceran dan memperbarui harga modal per unit eceran secara akurat.
- Riwayat transaksi produk menampilkan keterangan konversi (mis. `Restok +80 pcs (2 dus)`).
