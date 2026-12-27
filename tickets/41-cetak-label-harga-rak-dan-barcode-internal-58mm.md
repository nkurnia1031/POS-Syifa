---
id: 41
title: Cetak Label Harga Rak & Barcode Internal via Printer Thermal 58mm
status: todo
priority: medium
spec: SPEC-V7-PRINT-WHATSAPP-NOTIF-BACKUP.md
blocked_by: [29]
---
# Tiket 41: Cetak Label Harga Rak & Barcode Internal (Thermal 58mm)

## Scope
- Tambahkan tombol `Cetak Label 58mm` pada `Toko > Produk > Detail Produk`.
- Dukung 2 mode cetak ke printer Bluetooth 58mm (RPP02N):
  - `Label Harga Rak`: nama produk, harga jual/satuan (mis. `Rp5.000/ikat`), dan tanggal cetak.
  - `Barcode Internal`: buat kode barcode internal (`200...`, Code-128) bagi produk tanpa barcode pabrik (sayuran, bawang, barang curah) lalu cetak ke kertas thermal 58mm.
- Sediakan pemilih jumlah salinan (`1 - 20` lembar) dan pratinjau label sebelum cetak.

## Acceptance Criteria
- Kasir dapat mencetak label harga + barcode internal untuk `Kangkung Segar` atau `Bawang Merah` dan memindainya kembali lewat `Scanner` di Tab Toko.
