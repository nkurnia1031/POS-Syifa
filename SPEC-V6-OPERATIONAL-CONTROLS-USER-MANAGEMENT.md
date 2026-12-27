# SPEC-V6: Kontrol Operasional Lanjutan, Belanja Stok & Manajemen Pengguna (POS-Syifa)

Dokumen ini melengkapi `SPEC-V5-HYBRID-UI-INVENTORY-AUDIT-CLOUD.md` (Amandemen V5.1 & V5.2) dengan 8 kapabilitas operasional harian yang disetujui untuk Toko Syifa, menggunakan istilah baku **`Belanja Stok`** sebagai pengganti istilah daerah *kulakan*.

## 1. Standarisasi Istilah
- **Belanja Stok** (menggantikan *kulakan*): proses pembelian/penambahan stok barang dari pemasok atau pasar ke inventaris toko. Pada tombol aksi sempit tetap boleh disingkat **Restok**.

## 2. Daftar Kapabilitas V6 (Tiket 33 - 40)

### 2.1 Kas Masuk / Keluar Operasional & Setor Laci (*Cash Drop*) - Tiket 33
- Tambah sub-aksi `Kas Operasional & Setor Laci` di `Tab Laporan > Tutup Kas` (dan ringkasan laci).
- Kategori terpisah dari penjualan & belanja stok: `Pengeluaran Operasional` (plastik, listrik, bensin, es batu), `Setor Laci ke Pemilik (Cash Drop)`, dan `Tambah Modal Laci`.
- Setiap mutasi wajib mencatat nominal, kategori, catatan, kasir, perangkat, dan waktu; langsung memengaruhi saldo `Kas Sistem (Tunai)` pada rekonsiliasi `Tutup Kas` dan terekam di `Log Audit`.

### 2.2 Transfer Internal Antar-Sumber Saldo & Biaya Admin Riil - Tiket 34
- Di `Tab Saldo > Kelola Sumber`, tambahkan aksi **Transfer Internal** (`Kas Laci <-> BRI <-> DANA <-> E-Wallet lain`) tanpa tercatat sebagai omzet maupun laba.
- Pada formulir `Top-Up` dan `Transfer`, tambahkan kolom opsional `Biaya Admin Bank / Provider (Rp)` (mis. BI-Fast `Rp2.500`) sehingga `Laba Bersih Jasa = Biaya Admin Pelanggan - Biaya Admin Bank`.

### 2.3 Batas Plafon & Umur Piutang Kasbon (*Aging*) - Tiket 35
- Pada profil pelanggan di `Tab Kasbon`, tambahkan kolom opsional `Batas Plafon Kasbon (Rp)` (mis. `Rp200.000`).
- Tampilkan indikator umur piutang berdasarkan tanggal nota tertua yang belum lunas: Netral (`<= 7 hari`), Amber (`8 - 14 hari`), Merah (`> 14 hari`).
- Tampilkan peringatan non-pemblokir (atau butuh PIN Owner jika Tiket 40 aktif) ketika transaksi kasbon baru melebihi plafon, serta dukung filter `Lewat Jatuh Tempo` untuk kirim pengingat WhatsApp massal/cepat.

### 2.4 Multi-Satuan & Konversi Belanja Stok (Dus/Karton -> Pcs/Ikat) - Tiket 36
- Pada data produk (`Toko > Produk`), tambahkan opsional `Satuan Beli` (mis. `dus`, `karton`, `bal`, `karung`) dan `Isi per Satuan Beli` (mis. `1 dus = 40 pcs`, `1 dus = 12 liter`).
- Pada `Form Tambah Stok / Restok FEFO`, kasir bisa memilih input dalam `Satuan Eceran` atau `Satuan Beli`. Sistem otomatis mengonversi ke stok eceran (`qty_beli * isi_konversi`) dan menghitung `Harga Modal / Unit Eceran = Total Harga Beli / Total Unit Eceran`.

### 2.5 Tahan Nota (*Hold / Park Cart*) di Kasir Toko - Tiket 37
- Di panel keranjang `Tab Toko > Katalog`, tambahkan tombol `Tahan Nota` (menyimpan keranjang aktif ke daftar sementara lokal dengan label opsional nama pelanggan/catatan, mis. *"Ibu baju biru"*).
- Badge jumlah nota tertahan tampil di bilah atas `Katalog`; kasir dapat melayani pelanggan lain lalu membuka kembali (*Resume*) atau membatalkan nota tertahan kapan saja tanpa mengurangi stok sebelum Checkout selesai.

### 2.6 Stok Opname Cepat (*Cycle Count*) & Selisih ke Log Audit - Tiket 38
- Di `Tab Toko > Produk`, tambahkan aksi `Stok Opname` yang bisa disaring per kategori (`Sayuran`, `Sembako`, `Jajanan`, `Semua`).
- Kasir menginput jumlah fisik di rak (mendukung angka desimal untuk barang curah). Sistem menampilkan `Stok Sistem`, `Stok Fisik`, `Selisih (+/-)`, dan estimasi nilai modal selisih.
- Saat disimpan, batch stok disesuaikan otomatis dan ringkasan opname tercatat permanen ke `Log Audit` beserta nama kasir dan perangkat.

### 2.7 Daftar Belanja Stok Otomatis (*Restock Shopping List*) - Tiket 39
- Di `Tab Toko > Produk` (dan dapat diakses dari kartu `Paling Laku` di `Laporan`), sediakan halaman `Daftar Belanja Stok`.
- Sistem otomatis mengelompokkan produk dengan `stok <= batas minimum` dan produk `Top 5 Paling Laku` dengan saran jumlah pembelian + estimasi total modal berdasarkan harga modal terakhir.
- Tersedia tombol checklist item saat belanja dan tombol **Salin / Kirim ke WhatsApp** dalam format teks rapi untuk pemilik atau pemasok.

### 2.8 Menu Manajemen Pengguna (*User Management*), Peran & PIN Otorisasi - Tiket 40
- Tambahkan menu tersendiri **`Manajemen Pengguna`** di bawah `Tab Laporan > Pengaturan` (hanya bisa diakses oleh peran `Owner`).
- **Kelola Akun**: tambah, ubah, nonaktifkan/aktifkan akun pengguna (nama, peran `Owner` atau `Kasir`, PIN 4-6 digit ter-hash lokal + tersinkron ke server cloud).
- **Matriks Izin Peran**:
  - `Owner`: akses penuh termasuk Manajemen Pengguna, Ubah Harga, Batal Nota, Diskon tanpa batas, Lihat Laba Bersih, Ekspor Laporan, dan Tutup Kas.
  - `Kasir`: akses penuh jual beli (`Toko`, `Saldo`, `Kasbon`), Restok, Catat Basi, dan Tutup Kas; aksi sensitif (`Batal Nota`, `Ubah Harga`, `Diskon > batas maksimal`, `Lihat Laba Bersih`, `Hapus Produk`) terkunci dan memunculkan **Modal PIN Otorisasi Owner** jika ingin dieksekusi di perangkat kasir.
- Setiap ganti akun aktif (`Switch Kasir`) di HP memerlukan input PIN pengguna tujuan agar jejak `Kasir` pada `Rekap Transaksi` dan `Log Audit` tidak bisa dipalsukan.


## Referensi Peta Navigasi & UX 33 Layar Terkunci (Acuan Implementasi Flutter Tiket 27..31 & 33..45)

Seluruh 33 layar prototipe interaktif di `client-presentation/index.html` (`102` tombol navigasi aktif, `0` layar yatim) menjadi acuan baku layout, hierarki induk-anak, dan label UI saat implementasi Flutter:

1. **Aturan Affordance & Istilah UI (Wajib)**:
   - Bedakan **label informasi read-only** (flat soft pill tanpa hard shadow, mis. `Margin +25%`, `Curah: Preset + Desimal`) dari **tombol aksi klik** (border `2px solid #0F172A`, hard shadow `2px 2px`, chevron/ikon, mis. `Riwayat Harga ›`, `Cetak Label 58mm`).
   - **Dilarang** menampilkan kata `"FEFO"` di tampilan pengguna (tetap jalankan FEFO di logika latar belakang; teks UI gunakan `Kedaluwarsa` / `Stok Awal & Kedaluwarsa`).
   - **Dilarang** memakai kata `"kulakan"` (gunakan `Belanja Stok` atau tombol singkat `Restok`) dan **dilarang** memakai `"Nominal Bebas"` (gunakan `Preset Timbangan + Custom Desimal` & `Diskon / Tawar-menawar` di Checkout).
2. **Peta Induk -> Anak 33 Layar (Urut per Domain & Induk Akses)**:
   - **Toko > Kasir & Struk (`01..08`)**: `01` Katalog Kasir (`Tertahan (2)` & `Tahan` -> `04`, produk curah -> `03`, `SCAN` -> `02`, `Bayar` -> `05`) -> `06` Pratinjau Struk 58mm (`Kirim WA` -> `07`); sub-tab `08` Riwayat (`Cetak` -> `06`, `WA` -> `07`, `Batalkan` -> `32` PIN Owner).
   - **Toko > Produk, Stok & Basi (`09..18`)**: `09` Produk (tombol atas `Stok Opname ›` -> `17`, `Daftar Belanja (3) ›` -> `18`; dock `Catat Basi` -> `16`, `+ Tambah Produk` -> `15`; tap kartu -> `10`) -> `10` Detail Produk (`Riwayat Harga ›` -> `11`, `Cetak Label 58mm` -> `12`, `+ Tambah Stok` -> `13`, `Basi` -> `16`) -> `13` Form Tambah Stok (pemilih `Satuan Eceran` vs `Satuan Beli (Dus) ›` -> `14` Multi-Satuan).
   - **Jasa Saldo (`19..21`)**: `19` Saldo (`Kelola` -> `20`, `Transfer ›` -> `21`).
   - **Kasbon Hybrid (`22..23`)**: `22` Kasbon Terpadu menggabungkan Daftar Kasbon + Pagination + Quick Filter Aging (`Semua`, `> 7 Hari`, `> 14 Hari`, `Toko`, `Jasa`) + bar Plafon Kredit dalam **satu layar tanpa sub-menu** -> tap pelanggan ke `23` Detail, Plafon, WA & Cicil.
   - **Laporan, Audit, Tutup Kas & Pengaturan (`24..33`)**: Bar sub-tab konsisten di seluruh layar Laporan (`Ringkasan 24 | Rekap 26 | Audit 27 | Tutup Kas 28 | Atur 31`). `24` Ringkasan (tap Top 5 -> `25`, `Ekspor` -> `30`); `27` Audit (tap Ubah Harga -> `11`, `Ekspor` -> `30`); `28` Tutup Kas (`+ Kas Ops / Setor ›` -> `29`, `Ringkasan WA ›` -> `30`, `Atur ›` -> `31`); `31` Pengaturan (tombol baris penuh `Manajemen Pengguna & PIN Owner ›` -> `32`, `Notifikasi Pagi & Backup + WA ›` -> `33`).
