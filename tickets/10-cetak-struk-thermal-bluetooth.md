# 10: Cetak Struk Printer Thermal Bluetooth (58mm/80mm ESC/POS)

**What to build:** Memungkinkan **Kasir** menghubungkan printer thermal Bluetooth Classic/BLE (58mm/80mm) dari menu pengaturan dan mencetak struk rapi untuk transaksi **Kasir Toko**, **Jasa Saldo**, serta bukti pelunasan **Kasbon**.

**Blocked by:** 02: Alur Kasir Toko Campuran (Produk Katalog + Nominal Bebas + Checkout Tunai/Transfer), 04: Transaksi Jasa Saldo Multi-Sumber (Top-Up, Tarik Tunai & Transfer), 05: Modul Kasbon Pelanggan & Pelunasan Cicil/Lunas

**Status:** ready-for-agent

- [ ] Menu Pengaturan Printer dapat memindai, memasangkan, menyimpan printer default, dan menjalankan uji cetak (test print).
- [ ] Format struk ESC/POS 58mm/80mm terbaca rapi untuk struk **Kasir Toko**, bukti **Jasa Saldo**, dan kuitansi pelunasan **Kasbon**.
- [ ] Menangani izin Bluetooth Android 12+ dan kondisi printer mati/terputus tanpa menyebabkan aplikasi crash.
