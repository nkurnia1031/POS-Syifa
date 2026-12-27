# Script Video Tutorial POS-Syifa V5 (6 Episode User Journey, Smooth Tween & Anti-Slop VO)

- **Gaya Visual**: Hybrid 08 + 05 (Top-Tab berikon kecil, Warm Neo-Brutalism Lite 2px border + hard shadow, Thumb Dock bawah, 4 warna semantik tetap: Teal `#0F766E` Toko, Sky `#0369A1` Saldo, Amber `#92400E` Kasbon, Slate `#0F172A` Laporan).
- **Format Teknis**: 9:16 Vertikal (`1080x1920`, `60fps` H.264 + AAC 48kHz stereo), narasi Bahasa Indonesia (`voice: Leda`), 0 kata "Simulasi" di UI struk.
- **Standar VO Anti-Slop**: Tanpa pembuka promosi ("Selamat datang di..."), tanpa pertanyaan retoris ("Butuh...?"), tanpa buzzword ("praktis, canggih, seratus persen konsisten, pengawasan penuh, tanpa jejak"). Pakai kalimat operasional pendek, konkret, langsung ke aksi dan angka.
- **Ledger Terpadu Lintas 6 Episode**:
  - Saldo awal: Kas Tunai `Rp500.000`, DANA `Rp1.500.000`, BRI `Rp2.000.000`.
  - Kasir aktif: `Syifa` (`HP 1 Utama`), Kasir shift kedua: `Kasir 2` (`HP 2 Belakang`).

## Spesifikasi Motion & Tween UI/UX (60fps Deterministik)
- **Pindah Top-Tab (`Toko` / `Saldo` / `Kasbon` / `Laporan`)**: Indikator garis bawah bergeser mulus (`240ms`, `easeInOutCubic`) + konten masuk secara lateral (`translateX ±24px -> 0`, `opacity 0 -> 1`).
- **Pindah Sub-Tab (`Katalog` / `Riwayat` / `Produk`, `Ringkasan` / `Rekap` / `Tutup Kas`)**: Pill aktif bergeser (`220ms`) + konten bergeser lembut (`±14px`).
- **Push / Pop Halaman Detail (`Detail Produk`, `Top 5`, `Log Audit`, `Riwayat Harga`)**: Layar baru masuk dari kanan (`translateX 100% -> 0`, `300ms`, `easeOutCubic`), layar lama bergeser `-18%` dan sedikit meredup.
- **Kemunculan & Tutup Modal Bottom Sheet**: Latar belakang meredup (`rgba(15,23,42, 0 -> 0.48)`) + sheet meluncur naik dari bawah (`translateY 100% -> 0`, `320ms`, `easeOutCubic`), dan turun saat ditutup (`240ms`).
- **Keranjang Bawah (`Cart Drawer`)**: Muncul dari bawah (`translateY 110% -> 0`, `300ms`) saat item pertama masuk + expand/collapse tinggi mulus (`280ms`, `easeInOutCubic`) + angka total bergulir naik.
- **Micro-Interaction**: Efek tekan tombol/chip/stepper (`scale 0.96 -> 1.0`, `140ms`), morph `Grid` <-> `List` (`260ms`), batang grafik 7 hari naik bertahap (`scaleY 0 -> 1`, jeda `40ms` per batang), ikon sync berputar + transisi warna badge (`Amber 3 Antrean` -> `Teal 0 Antrean`).

## Ringkasan 6 Episode
1. **Episode 1 (~78s)**: Profil Kasir/Device, Produk di Tab Toko, Tambah Kangkung, Form Tambah Stok FEFO & Riwayat Harga (`22, 07, 09, 08, 10, 21`).
2. **Episode 2 (~82s)**: Kasir Toko, Scan Barcode, Keranjang Expand, Nominal Bebas Proporsional, Checkout Diskon & Preview Cetak (`01, 02, 03, 04, 05, 06`).
3. **Episode 3 (~72s)**: Jasa Saldo Dropdown Sumber, Modal Kelola Dana, Top-Up/Tarik Tunai & Filter Riwayat (`12, 13`).
4. **Episode 4 (~78s)**: Kasbon dari Toko & Saldo, Pagination 3/hal, Filter Harian, WA & Cicilan (`14, 15`).
5. **Episode 5 (~68s)**: Filter Hampir Basi, Catat Produk Basi (Kerugian Modal) & Jejak Transaksi per Produk (`07, 08, 11`).
6. **Episode 6 (~92s)**: Laporan Grafis, Drill-Down Top 5, Rekap Kasir/Device, Log Audit, Riwayat Harga & Auto-Sync Cloud (`16, 19, 17, 20, 21, 18`).

## EPISODE 1: Profil Kasir/Device, Produk di Tab Toko, Restok FEFO & Riwayat Harga
**Target Durasi**: ~78 detik | **Layar**: `22, 07, 09, 08, 10, 21`

- **Scene 1.1 (00:00 - 00:12) | Profil Kasir, Device & Printer (`Layar 22`)**
  - **Tween**: Fade-in layar pengaturan (`260ms`), tap ripple pada chip `Syifa (Pemilik)` dan badge `Terhubung` printer `RPP02N`.
  - **VO**: "Mulai dari menu Pengaturan di tab Laporan. Pilih akun kasir Syifa, beri nama perangkat hape satu utama, lalu cek printer lima puluh delapan milimeter sudah terhubung."
- **Scene 1.2 (00:12 - 00:25) | Produk di Tab Toko + Toggle Grid/List (`Layar 07`)**
  - **Tween**: Top-Tab slide ke `Toko` (`240ms`), sub-tab geser ke `Produk` (`220ms`), tap filter `Hampir Basi`, lalu morph layout `Grid` -> `List` -> `Grid` (`260ms`).
  - **VO**: "Menu kelola produk sekarang ada di dalam tab Toko, sejajar dengan Katalog dan Riwayat. Saring barang yang hampir basi lewat chip filter, atau ganti tampilan antara grid dan list."
- **Scene 1.3 (00:25 - 00:40) | Tambah Kangkung ke Katalog (`Layar 09`)**
  - **Tween**: Push lateral dari kanan (`300ms`) ke form produk. Ketik `Kangkung Segar`, modal `Rp3.000`, jual `Rp5.000`, toggle `Izinkan Nominal Bebas` aktif (`160ms`), batch `+15 ikat` Exp `29 Des 2026`.
  - **VO**: "Masukkan sayuran seperti Kangkung ke katalog. Isi harga modal tiga ribu, harga jual lima ribu per ikat, aktifkan izin nominal bebas, lalu simpan bersama stok awal lima belas ikat."
- **Scene 1.4 (00:40 - 01:00) | Detail Produk & Form Tambah Stok FEFO (`Layar 08` -> `Layar 10`)**
  - **Tween**: Push lateral ke `Detail Minyak Goreng 1L` (`300ms`). Tap `+ Restok Batch FEFO` -> bottom sheet `Form Tambah Stok` slide-up (`320ms`). Isi `+18 Liter`, modal `Rp15.800`, Exp `30 Jun 2027`, supplier `Agen Jaya`, pilih default `Dana Pribadi`. Sheet slide-down (`240ms`), stok berubah `6 L -> 24 L`.
  - **VO**: "Saat barang kulakan datang, buka detail Minyak Goreng satu liter lalu ketuk restok. Isi delapan belas liter, tanggal kedaluwarsa, dan biarkan sumber dana di pilihan Dana Pribadi supaya uang di laci kasir tidak ikut terpotong."
- **Scene 1.5 (01:00 - 01:18) | Ubah Harga & Riwayat Perubahan Harga (`Layar 08` -> `Layar 21`)**
  - **Tween**: Masih di `Detail Minyak Goreng 1L`, edit harga jual `Rp17.000` -> `Rp18.000/L` (alasan: Harga modal kulakan naik). Tap pill `Riwayat Harga >` -> push lateral (`300ms`) ke Layar 21 menampilkan selisih `+Rp1.000`, alasan, dan pengubah `Syifa (HP 1)`.
  - **VO**: "Karena harga modal kulakan naik, ubah harga jual Minyak Goreng satu liter dari tujuh belas ribu menjadi delapan belas ribu rupiah. Sistem langsung mencatat selisih, alasan, dan nama kasir pengubah di halaman Riwayat Perubahan Harga."

## EPISODE 2: Kasir Toko, Scan, Nominal Bebas Proporsional, Diskon & Preview Cetak
**Target Durasi**: ~82 detik | **Layar**: `01, 02, 03, 04, 05, 06`

- **Scene 2.1 (00:00 - 00:14) | Katalog & Scan dari Thumb Dock (`Layar 01` -> `Layar 02`)**
  - **Tween**: Tap `SCAN` di Thumb Dock (`scale 0.96 -> 1`) -> viewfinder kamera slide-up (`300ms`). Garis laser scan bergerak, badge barcode `Beras 5 kg` & `Minyak 1L` pop (`easeOutBack`), tap `Selesai Scan`.
  - **VO**: "Di tab Toko, ketuk tombol Scan di bawah untuk memindai barcode. Pindai Beras lima kilo dan Minyak Goreng satu liter, lalu ketuk selesai."
- **Scene 2.2 (00:14 - 00:28) | Keranjang Slide-Up & Stepper (`Layar 01`)**
  - **Tween**: Panel keranjang bawah slide-up (`translateY 110% -> 0`, `300ms`). Tap `Indomie Goreng` x2, ketuk bar keranjang -> smooth height expand (`280ms`), tap stepper `-`/`+` (`scale 0.94 -> 1`).
  - **VO**: "Panel keranjang naik dari bawah menampilkan total belanja. Ketuk panelnya untuk membuka rincian barang dan atur jumlah langsung lewat tombol minus dan plus."
- **Scene 2.3 (00:28 - 00:46) | Nominal Bebas Universal + Potong Stok Proporsional (`Layar 03`)**
  - **Tween**: Tap `+ Bebas` -> bottom sheet `Nominal Bebas` slide-up (`320ms`). Pilih `Kangkung`, ketik `Rp3.000`, highlight pill `Proporsional (0.6 ikat)` (bukan `1 Unit Penuh`). Ulangi untuk `Bawang Merah Rp10.000`. Sheet slide-down, subtotal bergulir ke `Rp106.000`.
  - **VO**: "Untuk pembeli eceran, nominal bebas bisa dipakai ke semua produk katalog. Masukkan Kangkung tiga ribu dan Bawang Merah sepuluh ribu rupiah dengan mode potong stok proporsional, agar hitungan stok tetap pas termasuk saat nota dibatalkan."
- **Scene 2.4 (00:46 - 01:00) | Checkout & Diskon Transaksi (`Layar 04`)**
  - **Tween**: Tap `Bayar` -> bottom sheet `Checkout` slide-up (`320ms`). Isi `Diskon Transaksi` `Rp1.000` (total `Rp105.000`), tap `Tunai` dan uang cepat `Rp150rb`, kembalian `Rp45.000` muncul.
  - **VO**: "Ketuk Bayar untuk membuka ringkasan tagihan dan kolom diskon. Masukkan diskon seribu rupiah, lalu ketuk uang cepat seratus lima puluh ribu untuk menghitung kembalian empat puluh lima ribu."
- **Scene 2.5 (01:00 - 01:12) | Preview Cetak Struk Otomatis (`Layar 05`)**
  - **Tween**: Sheet Checkout cross-morph (`280ms`) ke `Pratinjau Cetak Struk 58mm` dengan badge `Penjualan Tersimpan!` (`easeOutBack`). Tap `Cetak Struk 58mm`.
  - **VO**: "Setelah transaksi tersimpan, pratinjau struk lima puluh delapan milimeter langsung terbuka. Cek item dan kembalian, lalu ketuk Cetak Struk untuk mencetak ke printer Bluetooth."
- **Scene 2.6 (01:12 - 01:22) | Riwayat Kasir Filter 6 Atribut (`Layar 06`)**
  - **Tween**: Sub-tab geser ke `Riwayat` (`220ms`). Tap chip `Hari Ini` dan `Tunai` -> tampil `Nota #SYF001 • Syifa • HP 1` (`Rp105.000`, Kas Tunai `Rp605.000`) beserta sorotan tombol `Cetak Ulang` dan `Batalkan`.
  - **VO**: "Nota tersimpan di sub-tab Riwayat lengkap dengan enam filter, nama kasir, tombol cetak ulang, dan tombol Batalkan untuk pembatalan nota."

## EPISODE 3: Jasa Saldo Agen (Dropdown Sumber, Kelola Dana & Filter Riwayat)
**Target Durasi**: ~72 detik | **Layar**: `12, 13`

- **Scene 3.1 (00:00 - 00:16) | Top-Tab Saldo & Dropdown Sumber (`Layar 12`)**
  - **Tween**: Top-Tab slide ke `Saldo` (`240ms`, aksen Sky `#0369A1`). Tap dropdown `Pilih Sumber Saldo` -> menu dropdown expand (`220ms`) menampilkan `DANA • Rp1.500.000` dan `BRI • Rp2.000.000`.
  - **VO**: "Pindah ke tab Saldo untuk mencatat transaksi transfer dan e-wallet. Pilih sumber dana DANA atau BRI lewat dropdown di bagian atas."
- **Scene 3.2 (00:16 - 00:32) | Modal Kelola Sumber Saldo (`Layar 13`)**
  - **Tween**: Tap pill `Kelola Sumber` -> bottom sheet slide-up (`320ms`). Tampilkan daftar saldo `DANA Agen` & `BRI`, sorot form tambah/isi saldo sumber baru, lalu slide-down (`240ms`).
  - **VO**: "Untuk menambah rekening baru atau mengisi ulang saldo agen, buka Kelola Sumber. Masukkan nama sumber dan saldo awal, lalu simpan."
- **Scene 3.3 (00:32 - 00:56) | Top-Up DANA & Tarik Tunai (`Layar 12`)**
  - **Tween**: Isi Top-Up DANA `Rp50.000` + admin `Rp2.000` -> kotak preview dampak bergulir (`Kas +Rp52.000`, `DANA -Rp50.000`) -> tap simpan (`Kas Rp657.000`, `DANA Rp1.450.000`). Pindah sub-pill ke `Tarik Tunai` (`200ms`), isi `Rp100.000` + admin `Rp3.000` -> simpan (`Kas Rp560.000`, `DANA Rp1.550.000`, `Laba Rp5.000`).
  - **VO**: "Pada top-up DANA lima puluh ribu dengan admin dua ribu, kotak pratinjau langsung menunjukkan perubahan kas tunai dan saldo sebelum disimpan. Saat pindah ke Tarik Tunai seratus ribu, saldo DANA bertambah dan laba tiga ribu tercatat otomatis."
- **Scene 3.4 (00:56 - 01:12) | Filter Riwayat Jasa Hari Ini (`Layar 12`)**
  - **Tween**: Scroll lembut ke `Riwayat Jasa Hari Ini (2)`, tap chip filter `DANA` -> kartu riwayat tersaring mulus (`200ms`).
  - **VO**: "Di bagian bawah, daftar transaksi jasa hari ini bisa disaring menurut sumber saldo, jenis layanan, atau metode bayar."

## EPISODE 4: Kasbon Terpadu, Pagination 3/hal, WA & Cicilan
**Target Durasi**: ~78 detik | **Layar**: `04, 12, 14, 15`

- **Scene 4.1 (00:00 - 00:22) | Catat Kasbon dari Toko & Saldo (`Layar 04` -> `Layar 12`)**
  - **Tween**: Di `Checkout Toko` pilih metode `Kasbon` atas nama `Bu Sari` (`Rp45.000`), lalu Top-Tab slide ke `Saldo` (`240ms`), catat Top-Up DANA `Rp52.000` metode `Kasbon` `Bu Sari`. Total piutang `Rp97.000` (`DANA Rp1.500.000`, `Laba Rp7.000`).
  - **VO**: "Transaksi kasbon dicatat langsung dari tab Toko maupun tab Saldo. Belanja Bu Sari empat puluh lima ribu dan top-up DANA lima puluh dua ribu otomatis digabung menjadi total piutang sembilan puluh tujuh ribu rupiah."
- **Scene 4.2 (00:22 - 00:46) | Tab Kasbon: Pagination 3/hal & Filter Harian (`Layar 14`)**
  - **Tween**: Top-Tab slide ke `Kasbon` (`240ms`, aksen Amber `#92400E`). Tap `Next >` pada `Daftar Piutang Pelanggan` (`Hal 1 / 2` -> `Hal 2 / 2` slide lateral `220ms`) lalu kembali ke `Hal 1 / 2`. Tap chip filter `Belum Lunas` di `Aktivitas Kasbon Hari Ini`.
  - **VO**: "Di tab Kasbon, daftar pelanggan dibagi tiga nama per halaman. Daftar aktivitas kasbon harian dan filternya di bawah tetap terlihat tanpa harus menggulir terlalu jauh."
- **Scene 4.3 (00:46 - 01:18) | Detail Bu Sari, WA & Cicilan (`Layar 15`)**
  - **Tween**: Tap baris `Bu Sari` -> bottom sheet detail slide-up (`320ms`). Tap tombol `Kirim Pengingat WhatsApp` (badge konfirmasi pop `180ms`). Isi cicilan tunai `Rp47.000` -> sisa berubah ke `Rp50.000` -> simpan (`Kas Tunai Rp607.000`).
  - **VO**: "Ketuk nama Bu Sari untuk melihat rincian belanja dan jasa saldo, lalu kirim pengingat tagihan ke WhatsApp. Saat Bu Sari membayar cicilan empat puluh tujuh ribu tunai, sisa piutang turun ke lima puluh ribu dan kas laci bertambah otomatis."

## EPISODE 5: Kontrol Produk Basi (Kerugian) & Jejak Transaksi per Produk
**Target Durasi**: ~68 detik | **Layar**: `07, 08, 11`

- **Scene 5.1 (00:00 - 00:18) | Saring Produk Hampir Basi (`Layar 07` -> `Layar 08`)**
  - **Tween**: Di `Toko > Produk`, tap chip `Hampir Basi (2)` -> list tersaring ke `Kangkung` dan `Bawang Merah`. Tap `Bawang Merah` -> push lateral (`300ms`) ke `Detail Produk`.
  - **VO**: "Buka sub-tab Produk lalu ketuk filter Hampir Basi untuk mengecek barang segar yang mendekati kedaluwarsa. Ketuk Bawang Merah untuk melihat sisa stok dan marginnya."
- **Scene 5.2 (00:18 - 00:44) | Catat Produk Basi & Kerugian Modal (`Layar 11`)**
  - **Tween**: Tap tombol merah `Basi` di Thumb Dock -> bottom sheet `Catat Produk Basi` slide-up (`320ms`). Pilih `Batch #B12`, isi `0.5 kg`, tap alasan `Basi / Busuk` -> kotak kerugian merah bergulir ke `-Rp16.000`. Tap `Simpan & Potong Stok`.
  - **VO**: "Jika ada setengah kilo Bawang Merah yang busuk dan dibuang, ketuk tombol Basi. Isi jumlah dan alasannya, stok batch langsung dipotong dan kerugian modal enam belas ribu rupiah tercatat ke laporan."
- **Scene 5.3 (00:44 - 01:08) | Jejak Transaksi per Produk (`Layar 08`)**
  - **Tween**: Sheet slide-down (`240ms`) kembali ke `Detail Bawang Merah`. Baris baru `Buang Basi (-0.50 kg, Rugi Rp16.000)` masuk dengan highlight lembut di bagian atas kartu `Transaksi Terkait Produk Ini (3)`.
  - **VO**: "Kembali ke detail Bawang Merah, daftar transaksi khusus produk ini menampilkan riwayat penjualan, restok, dan barang basi lengkap dengan nama kasir dan perangkatnya."

## EPISODE 6: Laporan Grafis, Drill-Down Top 5, Rekap Kasir/Device, Log Audit & Auto-Sync Cloud
**Target Durasi**: ~92 detik | **Layar**: `16, 19, 17, 20, 21, 18`

- **Scene 6.1 (00:00 - 00:20) | Laporan Grafis 7 Hari & Decision Cards (`Layar 16`)**
  - **Tween**: Top-Tab slide ke `Laporan` (`240ms`, aksen Slate `#0F172A`). Batang grafik 7 hari naik bertahap (`scaleY 0 -> 1`, jeda `40ms`/batang), lalu 4 kartu keputusan (`Paling Laku`, `Kurang Laku`, `Kerugian Basi -Rp16.000`, `Laba Bersih Rp199.000`) fade-in berurutan.
  - **VO**: "Di tab Laporan, pilih periode tujuh hari. Grafik batang menampilkan pergerakan omzet mingguan, sementara empat kartu di bawah merangkum produk paling laku, kurang laku, kerugian produk basi, dan laba bersih setelah dipotong kerugian."
- **Scene 6.2 (00:20 - 00:36) | Drill-Down Top 5 Produk (`Layar 19`)**
  - **Tween**: Tap kartu `Paling Laku (5 produk >)` -> push lateral (`300ms`) ke `Detail Peringkat Performa Produk`. Sorot peringkat 1 sampai 5 beserta tag saran stok, lalu tap pill `Kurang Laku (5)`.
  - **VO**: "Ketuk kartu Paling Laku atau Kurang Laku untuk membuka daftar lima produk teratas dan lima produk yang paling lambat laku, lengkap dengan jumlah terjual, margin, dan saran restok."
- **Scene 6.3 (00:36 - 00:52) | Rekap Transaksi Kasir & Device (`Layar 17`)**
  - **Tween**: Pop kembali lalu sub-tab geser ke `Rekap Transaksi` (`220ms`). Tap filter `HP 1` dan `Kasir 2` -> baris transaksi lintas modul tersaring dengan badge `Syifa • HP 1` dan `Kasir 2 • HP 2`.
  - **VO**: "Pada sub-tab Rekap Transaksi, semua catatan penjualan, jasa saldo, dan barang basi bisa disaring per kasir maupun per perangkat untuk mengecek siapa yang menginput tiap transaksi."
- **Scene 6.4 (00:52 - 01:10) | Log Audit & Riwayat Perubahan Harga (`Layar 20` -> `Layar 21`)**
  - **Tween**: Push lateral (`300ms`) ke `Log Audit Aktivitas` (sorot `UBAH HARGA`, `AUTO-SYNC CLOUD`, `CATAT PRODUK BASI`, `BATAL NOTA`), lalu geser ke `Riwayat Perubahan Harga`.
  - **VO**: "Halaman Log Audit merekam aksi penting seperti perubahan harga, pembatalan nota, pembuangan barang basi, dan sinkronisasi server, lengkap dengan jam dan nama penginput."
- **Scene 6.5 (01:10 - 01:32) | Auto-Sync Cloud, Antrean Offline & Tutup Kas (`Layar 18`)**
  - **Tween**: Sub-tab geser ke `Tutup Kas` (`220ms`). Banner `Auto-Sync Cloud (3 Antrean Lokal)` berputar ikon sync-nya lalu berubah warna halus ke `Teal: Auto-Sync Cloud Aktif • 0 Antrean • 09:40 WIB`. Ketuk `Sync Manual`, isi hitung fisik laci `Rp607.000` (`Selisih Rp0`), ketuk `Simpan Tutup Kas`.
  - **VO**: "Saat hape terhubung internet, antrean transaksi lokal terkirim otomatis ke server cloud, lengkap dengan jam pembaruan terakhir dan tombol sync manual. Tutup hari dengan mencocokkan uang fisik laci di form Tutup Kas, lalu simpan ringkasannya."
