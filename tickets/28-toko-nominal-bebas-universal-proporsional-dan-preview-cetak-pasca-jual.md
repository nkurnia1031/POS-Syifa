---
id: 28
title: Toko Form Barang Curah (Preset Timbangan + Custom Desimal), Kangkung Katalog, Diskon Tawar-Menawar & Preview Cetak Pasca Jual
status: todo
priority: high
spec: SPEC-V5-HYBRID-UI-INVENTORY-AUDIT-CLOUD.md
blocked_by: [27]
---
# Tiket 28: Form Barang Curah (Preset + Custom Desimal), Kangkung Katalog, Diskon & Preview Cetak Pasca Jual

## Scope (Diperbarui sesuai Amandemen V5.1 & V5.2)
- **Hapus Nominal Bebas**: Fitur `Nominal Bebas` dihapus sepenuhnya agar harga katalog asli dan form input awal tidak rusak.
- Masukkan `Kangkung Segar` (`Rp5.000/ikat`, modal `Rp3.000`, satuan `ikat`, masa simpan `2 hari`) ke seed katalog produk di database Drift.
- **Form Barang Curah / Timbangan**: Untuk produk curah/berat (`Bawang Merah Rp40.000/kg`, `Telur`, `Gula Curah`, dll.), sediakan:
  - Tombol preset cepat: `1/4 kg` (`0.25`), `1/2 kg` (`0.5`), `1 kg` (`1.0`).
  - **Input Custom Desimal**: kolom input angka desimal (contoh `0.35`, `0.75`, `1.25 kg`, validasi `> 0`, presisi hingga 3 angka di belakang koma) yang otomatis menghitung `subtotal = round(qty_decimal * harga_katalog)` dan memotong stok batch FEFO sebesar `qty_decimal`.
- **Diskon / Tawar-Menawar (Rp)**: Jika pelanggan menawar atau mendapat potongan harga, kasir memasukkannya ke kolom `Diskon / Tawar-menawar (Rp)` di layar Checkout tanpa mengubah harga satuan di katalog.
- Simpan `qty_decimal` dan `discount_amount` pada transaksi sehingga pembatalan nota (`void`) di `Riwayat` mengembalikan stok desimal secara presisi ke batch FEFO asal.
- Tampilkan **Modal Pratinjau Cetak Struk 58mm otomatis tepat setelah Checkout berhasil** (Layar 05), lengkap dengan tombol `Cetak Struk 58mm` (RPP02N) dan `Selesai`, tanpa kata "Simulasi".

## Acceptance Criteria
- Memilih `Bawang Merah` lalu mengetuk preset `1/4 kg` atau mengetik custom desimal `0.35` otomatis menampilkan subtotal `Rp10.000` (`0.25 kg`) atau `Rp14.000` (`0.35 kg`) dan memotong stok batch FEFO sesuai angka desimal tersebut.
- Memasukkan potongan tawar-menawar `Rp3.000` di Checkout mengurangi total tagihan tanpa mengubah harga katalog item.
- Pembatalan nota mengembalikan persis `qty_decimal` ke batch stok asal.
- Setelah `Bayar`, pratinjau struk 58mm langsung terbuka sebelum kembali ke Katalog.
