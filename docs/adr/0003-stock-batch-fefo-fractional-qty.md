# ADR 0003: Batch Stok Kadaluarsa (FEFO) dan Qty Pecahan pada Produk Katalog

## Status
Accepted

## Context
Toko Syifa menjual dua kelompok barang fisik yang sama-sama rutin: sembako/jajanan kemasan ber-barcode dengan tanggal kadaluarsa berbeda tiap kulakan, serta sayuran, ikan, dan bumbu tanpa barcode yang dibeli dalam satuan berat pecahan (misalnya Bawang Merah 1/4 kg dari tarif 1 kg). Menyimpan stok sebagai satu bilangan bulat tunggal membuat toko tidak bisa melacak tanggal kadaluarsa per kulakan dan tidak bisa memotong stok sebesar 0.25 kg.

## Decision
1. Setiap **Produk Katalog** memiliki satuan (`pcs`, `kg`, `ikat`, `bungkus`, `liter`), foto lokal opsional (`imagePath`), dan mendukung **Qty Pecahan** bertipe desimal (`double`) pada keranjang, item transaksi, serta stok.
2. Stok **Produk Katalog** yang dilacak disimpan sebagai daftar **Batch Stok Kadaluarsa** (jumlah tersisa + tanggal kadaluarsa opsional per batch masuk). Total stok produk merupakan agregasi seluruh batch aktifnya.
3. Saat transaksi **Kasir Toko** selesai, pengurangan stok berjalan otomatis secara FEFO (batch aktif dengan tanggal kadaluarsa paling dekat dikurangi lebih dulu, diikuti batch tanpa tanggal kadaluarsa).
4. Indikator status kadaluarsa dihitung dari batch aktif terdekat: netral (`>14 hari`), peringatan Amber (`<=14 hari`), dan peringatan Merah (sudah lewat tanggal).

## Consequences
- **Positif**: Pemilik mendapat visibilitas stok mendekati kadaluarsa per kulakan, kasir dapat menjual barang curah pecahan secara akurat, dan pencatatan tetap 100% offline-first di SQLite lokal.
- **Trade-off**: Skema database menambah tabel batch stok dan mengubah kolom stok serta qty dari bilangan bulat ke desimal, sehingga modul sinkronisasi multi-HP (Tiket 09) harus ikut membawa entitas batch stok secara append-only/idempoten.
