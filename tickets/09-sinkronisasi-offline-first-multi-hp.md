# 09: Mesin Sinkronisasi Offline-First Multi-HP & Pembatasan Peran

**What to build:** Menghubungkan aplikasi Flutter ke backend Laravel sehingga transaksi yang dicatat offline di >1 HP otomatis tersinkronisasi saat koneksi internet tersedia tanpa konflik, dan tampilan menu menyesuaikan peran **Pemilik** vs **Kasir**.

**Blocked by:** 05: Modul Kasbon Pelanggan & Pelunasan Cicil/Lunas, 06: Laporan Harian Pemilik & Kelola Master Data, 08: Backend Laravel REST API, MySQL & Autentikasi Peran (Pemilik vs Kasir)

**Status:** ready-for-agent

- [ ] Transaksi offline tersimpan di antrean lokal dengan UUID unik dan otomatis terkirim saat koneksi kembali online.
- [ ] Perubahan katalog produk dan **Sumber Saldo** mengikuti resolusi *last-write-wins* berdasarkan `updated_at`.
- [ ] Akun **Kasir** hanya dapat mengakses transaksi dan riwayat miliknya sendiri; laporan laba dan kelola harga/katalog terkunci khusus untuk **Pemilik**.
- [ ] Uji seam Offline Sync Queue memverifikasi retry otomatis, bebas duplikasi, dan konvergensi data antar 2 perangkat.
