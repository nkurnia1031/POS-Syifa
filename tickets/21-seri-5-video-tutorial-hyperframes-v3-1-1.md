# 21: Seri 5 Video Tutorial Hyperframes V3 (1:1 Seluruh UI/UX V3, Live-Backdrop, List Transaksi & Sync 2 HP)

**What to build:** Memperbarui `docs/HYPERFRAMES-STORYBOARD.md`, narasi VO natural `id-ID`, audio mix, dan memproduksi ulang seri **5 video tutorial vertikal V3** (`9:16`, `1080x1920`, `60fps`, H.264 + AAC 48kHz stereo) yang mencerminkan 1:1 seluruh UI, modal, dan alur operasional V3 dari Tiket 17 sampai 20: layar induk selalu tampil hidup di balik scrim untuk semua bottom sheet (tanpa ruang abu-abu kosong), daftar transaksi terlihat di setiap menu (Part 1-4), kedua transaksi tampil serempak di kedua daftar HP setelah sinkronisasi (Part 5), tombol `Kelola Sumber` di Jasa Saldo, input `Berat / Qty Custom` terbuka bersama preset di `Qty Pecahan`, tombol uang cepat di `Checkout`, `Pengingat WA` Kasbon, `Kas Masuk/Keluar`, `Tutup Kas`, `Laba Kotor`, serta `Pratinjau Struk 58mm` dengan panel printer Bluetooth operasional tanpa kata "Simulasi".

**Blocked by:** 20: Laporan Operasional Lengkap (Kas Masuk/Keluar, Tutup Kas 58mm, Laba Kotor, Perlu Perhatian, Terlaris & Daftar Transaksi)

**Status:** ready-for-agent

- [ ] Seluruh 5 komposisi HTML V3 merender layar induk tetap hidup di balik scrim pada semua modal bottom sheet (0 ruang abu-abu kosong) dengan proporsi 85% (form panjang) dan 55-60% (sheet ringkas).
- [ ] Part 1/5 menampilkan strip 3 metrik `Kelola Produk`, tambah produk ber-barcode via kamera, tambah produk tanpa barcode + satuan + exp, restok batch FEFO, dan `Pengaturan Toko & Printer`.
- [ ] Part 2/5 menampilkan `Qty Pecahan` preset + kolom `Berat / Qty Custom` terbuka, tombol uang cepat di `Checkout`, dan perpindahan ke sub-tab `Riwayat (1)` di `Kasir Toko` yang menampilkan transaksi baru lengkap dengan tombol `Struk` & `Batalkan`.
- [ ] Part 3/5 menampilkan tombol pintas `Kelola Sumber` di baris `DANA`/`BRI` dan daftar `Transaksi Jasa Saldo Hari Ini` di bawah form yang langsung bertambah saat Top-Up dan Tarik Tunai disimpan.
- [ ] Part 4/5 menampilkan `Aktivitas Kasbon & Cicilan Hari Ini` di bawah kartu `Bu Sari`, callback `Lihat Detail Transaksi` kedua jenis, tombol `Kirim Pengingat WA`, dan cicilan masuk Kas Tunai.
- [ ] Part 5/5 menampilkan 2 HP offline yang setelah online menampilkan **kedua transaksi di kedua list HP**, `Laporan Harian` padat (`Laba Kotor`, `Kas Masuk/Keluar`, `Tutup Kas`, `Perlu Perhatian`, `Produk Terlaris`, `Daftar Transaksi Hari Ini` 100% cocok KPI), serta `Pratinjau Struk 58mm` operasional dengan panel printer Bluetooth tanpa kata "Simulasi".
- [ ] Audit visual PNG (0 JS exceptions, 0 em-dash, 0 kata "Simulasi", 0 tumpang tindih callout), lolos `ffprobe` (5/5 `1080x1920`, `60fps`), dan diunggah ke Google Drive `/POS-Syifa/video-demo`.
