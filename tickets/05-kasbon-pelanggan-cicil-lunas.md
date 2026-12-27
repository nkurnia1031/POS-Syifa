# 05: Modul Kasbon Pelanggan & Pelunasan Cicil/Lunas

**What to build:** Memungkinkan **Kasir** mencatat metode pembayaran **Kasbon** pada transaksi **Kasir Toko** maupun **Jasa Saldo** atas nama **Pelanggan** (pilih yang ada atau buat baru cepat), memantau daftar piutang aktif, serta mencatat pelunasan **cicil (sebagian)** maupun **lunas sekaligus**.

**Blocked by:** 02: Alur Kasir Toko Campuran (Produk Katalog + Nominal Bebas + Checkout Tunai/Transfer), 04: Transaksi Jasa Saldo Multi-Sumber (Top-Up, Tarik Tunai & Transfer)

**Status:** done

- [x] Transaksi **Kasir Toko** dan **Jasa Saldo** dapat disimpan dengan metode **Kasbon** yang terhubung ke **Pelanggan** tanpa menambah **Kas Tunai** pada saat transaksi awal.
- [x] Layar **Kasbon** menampilkan total piutang belum lunas (aksen amber) dan daftar **Pelanggan** beserta sisa tagihannya.
- [x] Pelunasan cicil maupun lunas meminta pilihan tujuan uang masuk (**Kas Tunai** atau **Sumber Saldo**) dan mencatat arus kas masuk pada tanggal pelunasan.
- [x] Uji perilaku memverifikasi siklus penuh: buat Kasbon -> bayar cicil -> sisa berkurang -> bayar lunas -> status selesai.
