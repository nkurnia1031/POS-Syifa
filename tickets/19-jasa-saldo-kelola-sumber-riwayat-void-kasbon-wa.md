# 19: Kepadatan Jasa Saldo (Kelola Sumber, Riwayat Harian, Void) & Kasbon (Aktivitas Harian + Pengingat WA)

**What to build:** Menghilangkan ruang kosong di tab `Jasa Saldo` dan `Kasbon` dengan menambahkan tombol pintas `Kelola Sumber` tepat di baris pemilih `DANA`/`BRI` pada `Jasa Saldo`, menampilkan daftar `Transaksi Jasa Saldo Hari Ini` tepat di bawah form (lengkap dengan aksi `Struk` dan `Batalkan Transaksi` yang membalikkan Saldo Digital & Kas Tunai/Kasbon), menambahkan seksi `Aktivitas Kasbon & Cicilan Hari Ini` di bawah daftar pelanggan `Kasbon`, serta tombol `Kirim Pengingat WA` di detail pelanggan Kasbon.

**Blocked by:** 17: Standar Modal Live-Backdrop, Pengaturan Toko/Printer & Pratinjau Struk 58mm Operasional

**Status:** ready-for-agent

- [ ] Tab `Jasa Saldo` menampilkan tombol pintas jelas `Kelola Sumber` di baris header Sumber Saldo yang membuka manajemen sumber dana (tambah/sesuaikan saldo `DANA`/`BRI`).
- [ ] Tab `Jasa Saldo` menampilkan daftar `Transaksi Jasa Saldo Hari Ini` tepat di bawah form Simpan, langsung bertambah saat transaksi baru dicatat, dengan akses `Struk` dan `Batalkan Transaksi` (membalikkan Saldo Digital, Kas Tunai/Kasbon, dan menandai status `Dibatalkan`).
- [ ] Tab `Kasbon` menampilkan seksi `Aktivitas Kasbon & Cicilan Hari Ini` di bawah daftar pelanggan yang menampilkan setiap catatan hutang baru (`Kasir Toko` / `Jasa Saldo`) maupun cicilan masuk dan dapat diketuk untuk membuka detail atau struk.
- [ ] Detail pelanggan `Kasbon` menyediakan tombol `Kirim Pengingat WA` yang menyusun pesan tagihan rapi berisi daftar nota aktif dan sisa tagihan pelanggan.
- [ ] Seam test memverifikasi riwayat harian + void Jasa Saldo serta penyusunan pesan pengingat WA Kasbon.
