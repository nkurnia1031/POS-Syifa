# 02: Alur Kasir Toko Campuran (Produk Katalog + Nominal Bebas + Checkout Tunai/Transfer)

**What to build:** Memungkinkan **Kasir** memilih **Produk Katalog** (dengan potongan stok opsional), menambahkan **Produk Nominal Bebas** (sayuran, ikan, jajanan tanpa barcode) melalui keypad angka besar dalam satu keranjang **Kasir Toko**, lalu menyelesaikan pembayaran **Tunai** (tombol uang cepat + hitung kembalian otomatis) atau **Transfer/QRIS** yang langsung menambah **Sumber Saldo** tujuan.

**Blocked by:** 01: Fondasi Flutter, Tema Clean Warm-Market & Drift SQLite Lokal

**Status:** done (verifikasi lokal `flutter test` diperlukan di mesin ber-SDK Flutter)

- [x] **Kasir** dapat menggabungkan **Produk Katalog** dan **Produk Nominal Bebas** dalam satu keranjang dan melihat total otomatis.
- [x] Checkout **Tunai** menyediakan tombol nominal cepat, menghitung kembalian otomatis, dan mencatat mutasi masuk ke **Kas Tunai**.
- [x] Checkout **Transfer/QRIS** meminta pilihan **Sumber Saldo** tujuan dan mencatat mutasi masuk ke **Saldo Digital** tersebut.
- [x] Stok **Produk Katalog** berkurang otomatis hanya jika pelacakan stok pada produk tersebut aktif.
- [x] Uji perilaku (`test/store_checkout_seam_test.dart`) pada Ledger Engine memverifikasi total keranjang, stok opsional, dan mutasi kas/saldo.
