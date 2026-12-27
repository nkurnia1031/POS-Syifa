# 03: Scan Barcode Kamera HP di Kasir Toko

**What to build:** Memungkinkan **Kasir** memindai barcode sembako atau jajanan langsung menggunakan kamera HP (ML Kit) dari tombol tengah navigasi agar item langsung masuk ke keranjang **Kasir Toko** tanpa mengetik manual.

**Blocked by:** 02: Alur Kasir Toko Campuran (Produk Katalog + Nominal Bebas + Checkout Tunai/Transfer)

**Status:** done

- [x] Tombol tengah Scan membuka pemindai kamera HP dengan bingkai bidik yang jelas dan respon cepat.
- [x] Barcode yang cocok dengan **Produk Katalog** langsung menambah item (atau menaikkan qty) di keranjang dengan feedback visual/suara.
- [x] Barcode yang belum terdaftar menampilkan pesan ramah dengan opsi cepat mendaftarkan produk baru (untuk **Pemilik**) atau kembali ke kasir.
- [x] Menangani izin kamera ditolak dengan pesan error yang jelas dan tombol coba lagi.
