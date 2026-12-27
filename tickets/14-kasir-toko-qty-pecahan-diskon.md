# 14: Kasir Toko Qty Pecahan (`1/4 kg`) & Diskon Transaksi

**What to build:** Melengkapi alur **Kasir Toko** agar kasir dapat mencari dan memilih produk tanpa barcode lewat pencarian/kategori, memilih **Qty Pecahan** pada produk bersatuan berat/curah (misalnya `Bawang Merah` tarif `Rp40.000/kg` dibeli `1/4 kg` menjadi `Rp10.000`) melalui bottom sheet **Pilih Berat / Qty** (`1/4 kg`, `1/2 kg`, `3/4 kg`, `1 kg` + input desimal bebas + preview subtotal), memotong **Batch Stok Kadaluarsa** secara pecahan FEFO, serta menambahkan kolom **Diskon Transaksi (Rp)** di layar Checkout (`Subtotal`, `Diskon`, `Total Bayar`) yang selalu terlihat jelas bersama pilihan metode bayar `Tunai`, `Transfer`, dan `Kasbon`.

**Blocked by:** 13: Katalog Produk Lengkap (Foto, Satuan, Batch Stok Kadaluarsa FEFO & Scan Barcode CRUD)

**Status:** done

- [x] Mengetuk **Produk Katalog** bersatuan berat/curah (`kg`/`liter`) di `pos_shell_screen.dart` membuka bottom sheet **Pilih Berat / Qty** (`FractionalQtySheet`) dengan tombol cepat `1/4`, `1/2`, `3/4`, `1` (`qty-preset-0.25`..`1.0`), input desimal bebas (`fractional-qty-input`), validasi stok, dan preview subtotal real-time.
- [x] Keranjang (`_openCartDetailSheet`) dan layar Checkout (`CheckoutSheet`) menampilkan satuan serta **Qty Pecahan** bergaya Indonesia (`formatQty` -> `0,25 kg x Rp40.000`) dan memotong **Batch Stok Kadaluarsa** FEFO sebesar pecahan tersebut saat checkout.
- [x] Layar Checkout **Kasir Toko** (`CheckoutSheet`) selalu menampilkan kolom **Diskon Transaksi (Rp)** (`checkout-discount-input`) beserta baris `Subtotal`, `Diskon`, dan `Total Bayar`, serta seluruh opsi metode bayar (`Tunai`, `Transfer`, `Kasbon`).
- [x] Nilai `subtotalAmount` dan `discountAmount` divalidasi (`>= 0`, `<= subtotal`), tersimpan di `StoreTransactions` (`schemaVersion => 3`), dan mengurangi **Total Bayar** secara akurat pada `checkoutCash`, `checkoutTransfer`, maupun `checkoutKasbon`.
- [x] Seam tests (`store_checkout_seam_test.dart`, `kasir_fractional_discount_seam_test.dart`) ditambahkan untuk perhitungan **Qty Pecahan**, pengurangan stok FEFO desimal, validasi **Diskon Transaksi** (termasuk skenario Kasbon Bu Sari `Rp46.000 - Rp1.000 = Rp45.000`), dan interaksi widget bottom sheet Pilih Berat & Checkout.
