# 18: Kepadatan Kasir Toko (Sub-Tab Riwayat, Qty Pecahan Custom, Uang Cepat) & Batalkan Transaksi

**What to build:** Melengkapi tab `Kasir Toko` dengan sub-tab `Katalog | Riwayat (N)` agar setiap transaksi toko yang baru dicatat langsung tampil lengkap (rincian item, diskon, metode bayar, tombol `Struk`, dan `Batalkan`), memastikan modal `Qty Pecahan` menampilkan 4 tombol preset sekaligus kolom ketik `Berat / Qty Custom` terbuka dengan preview subtotal real-time, menambahkan baris tombol nominal uang cepat (`Uang Pas`, `Rp20rb`, `Rp50rb`, `Rp100rb`, `Rp150rb`) di `Checkout` Tunai, serta menyediakan alur `Batalkan Transaksi` dengan alasan yang otomatis mengembalikan stok Batch Stok Kadaluarsa dan membalikkan Kas Tunai/Kasbon sambil menandai status `Dibatalkan`.

**Blocked by:** 17: Standar Modal Live-Backdrop, Pengaturan Toko/Printer & Pratinjau Struk 58mm Operasional

**Status:** ready-for-agent

- [ ] Tab `Kasir Toko` memiliki sub-tab `Katalog` | `Riwayat (N)` dengan badge jumlah transaksi hari ini yang langsung bertambah setelah checkout dan menampilkan kartu riwayat lengkap dengan tombol `Struk` & `Batalkan`.
- [ ] Modal `Qty Pecahan` menampilkan 4 preset (`1/4`, `1/2`, `3/4`, `1`) sekaligus kolom input `Berat / Qty Custom` terbuka (mis. `0,35` atau `1,5`) dan `Preview Subtotal` real-time.
- [ ] `Checkout` metode `Tunai` menampilkan baris tombol nominal uang cepat (`Uang Pas`, `Rp20rb`, `Rp50rb`, `Rp100rb`, `Rp150rb`) yang langsung mengisi nominal diterima dan menghitung kembalian.
- [ ] Fitur `Batalkan Transaksi` pada transaksi toko meminta alasan singkat, menandai transaksi berstatus `Dibatalkan` (tetap tercatat untuk audit), mengembalikan stok ke Batch Stok Kadaluarsa, dan membalikkan Kas Tunai / tagihan Kasbon secara atomik.
- [ ] Seam test memverifikasi checkout dengan Qty Pecahan custom + uang cepat serta pembalikan stok dan kas saat `Batalkan Transaksi`.
