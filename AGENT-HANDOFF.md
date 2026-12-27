# AGENT HANDOFF: POS-Syifa (V5.1 / V5.2 Hybrid 08+05)

Dokumen ini adalah panduan serah terima teknis lengkap agar agent AI lain dapat langsung melanjutkan implementasi **POS-Syifa** (offline-first Android POS Flutter + Cloud Sync) di lingkungan lokal/baru tanpa kehilangan konteks keputusan desain, arsitektur, maupun status tiket.

---

## 1. Ringkasan Proyek & Identitas Klien
- **Nama Aplikasi**: POS-Syifa
- **Klien / Pengguna Utama**: Toko Syifa (Syifa Poetri Banjar) - toko kelontong, sembako, sayuran segar, sekaligus agen Jasa Saldo (DANA / BRILink) dan pencatatan Kasbon terpadu.
- **Arsitektur Inti**: Offline-First Flutter Android (`app/`) dengan database lokal **Drift (SQLite)**, cetak struk thermal Bluetooth **58mm (RPP02N)**, serta **Auto-Sync Cloud/Server** (otomatis saat online, antrean lokal saat offline, info waktu sinkron terakhir, dan tombol `Sync Manual`).
- **Presentasi Klien Siap Buka**: `client-presentation/index.html` (halaman HTML responsif berisi 6 video demo V5.1 + 22-layar Contact Sheet Hybrid 08+05 interaktif).

---

## 2. Struktur Direktori Repositori
- `app/` : Kode sumber Flutter (`lib/data`, `lib/domain`, `lib/screens`, `lib/state`, `lib/theme`, `lib/utils`, `lib/widgets`, `test/`, `assets/products/`, `pubspec.yaml`). Saat ini berada di baseline **V4 (Tiket 1-26 done)** dan siap dieksekusi untuk **V5 (Tiket 27-31)**.
- `docs/adr/` : Architecture Decision Records (`0001` sampai `0006`). Baca `0006-hybrid-08-05-ui-inventory-waste-audit-cloud-sync.md` sebagai sumber kebenaran desain V5.
- `SPEC-V5-HYBRID-UI-INVENTORY-AUDIT-CLOUD.md` : Spesifikasi fungsional V5 lengkap beserta Amandemen V5.1 & V5.2.
- `DESIGN.md` & `GLOSSARY.md` : Token desain dan kamus domain POS-Syifa.
- `tickets/` :
  - `01` s/d `26`: `done` (V1-V4 selesai).
  - `27` s/d `31`: **`todo`** (backlog implementasi Flutter V5 yang harus dikerjakan berikutnya).
  - `32`: `done` (seri 6 video demo Hyperframes V5.1 selesai dirender & diverifikasi).
- `client-presentation/index.html` : Portal presentasi klien responsif (Contact Sheet 22 layar + 6 video demo V5.1).
- `video-demo/` : Skrip narasi (`SCRIPT-V5-USER-JOURNEY-EPISODES.md`), generator komposisi HTML (`scripts/generate_compositions_v5.py`), audio mixer (`scripts/build_audio_v5.py`), CDP renderer (`scripts/render_videos_v5.py`), dan 6 file MP4 final V5.1 di `video-demo/output/`.

---

## 3. Keputusan Desain Terkunci (JANGAN DILANGGAR)

### A. Bahasa Visual: Hybrid 08 + 05
- **Navigasi Atas**: Top-Tab 4 modul utama dengan ikon kecil crisp: `Toko`, `Saldo`, `Kasbon`, `Laporan`.
- **Gaya Permukaan**: Warm Neo-Brutalism Lite (`border: 2px solid #0F172A`, hard shadow `3px 3px 0 #0F172A`, radius tegas `12-16px` untuk kartu/tombol, `999px` hanya untuk pill/chip filter).
- **Bottom Thumb Dock**: Kontekstual di bagian bawah untuk aksi primer jempol (`SCAN` + `Bayar`, `Catat Basi` + `+ Tambah Produk`, dll.).
- **4 Warna Semantik Wajib (Dipertahankan 100%)**:
  - Toko / Kasir / Produk: `#0F766E` (Teal)
  - Jasa Saldo / E-Wallet / Bank: `#0369A1` (Sky)
  - Kasbon / Peringatan FEFO: `#92400E` (Amber)
  - Laporan / Audit / Netral Gelap: `#0F172A` (Slate)
  - Produk Basi / Kerugian / Batal: `#DC2626` (Danger Red)
- **Aturan Copywriting & Struk**:
  - Dilarang memakai karakter em-dash (`—`) pada teks UI/copy.
  - Dilarang menampilkan kata `"Simulasi"` pada pratinjau struk 58mm maupun UI produksi.

### B. Perubahan Alur Bisnis V5.1 & V5.2 (Kritis!)
1. **Kelola Produk dipindah ke Tab Toko**: Tab `Toko` memiliki 3 sub-tab sejajar: `Katalog | Riwayat | Produk`.
2. **Nominal Bebas DIHAPUS (Amandemen V5.1)**: Jangan implementasikan tombol `+ Bebas` atau input harga bebas per item agar harga katalog asli tetap terjaga.
3. **Form Barang Curah / Timbangan (Amandemen V5.2)**: Untuk barang curah (`Bawang Merah`, `Gula`, `Telur`, dll.), sediakan tombol preset (`1/4 kg`, `1/2 kg`, `1 kg`) **DAN input custom desimal** (mis. `0.35 kg`, `0.75 kg`, `1.25 kg`, presisi hingga 3 angka desimal). Harga dihitung otomatis dari `qty_decimal * harga_katalog` dan stok batch FEFO dipotong tepat sebesar `qty_decimal`.
4. **Diskon / Tawar-menawar (Rp)**: Semua negosiasi harga atau potongan masuk ke kolom `Diskon / Tawar-menawar (Rp)` di modal Checkout.
5. **Kangkung & Sayuran di Katalog**: Sayuran seperti `Kangkung Segar` (`Rp5.000/ikat`, modal `Rp3.000`, exp `+2 hari`) masuk katalog resmi dengan satuan `ikat`.
6. **Pratinjau Cetak Struk 58mm Otomatis**: Muncul langsung setelah transaksi Checkout tersimpan (tombol `Cetak Struk 58mm` + `Selesai`).
7. **Kelola Produk (`Toko > Produk`)**:
   - Filter chip (`Semua`, `Sembako`, `Hampir Basi`), toggle tampilan `Grid` / `List`.
   - `Detail Produk`: menampilkan harga jual/modal, stok aktif, tombol `Riwayat Harga`, `Restok`, `Basi`, serta daftar **Transaksi Terkait Produk Ini** (penjualan, restok, dan pembuangan basi lengkap dengan nama kasir & perangkat).
   - **Form Tambah Stok / Restok FEFO**: default sumber dana **wajib `Dana Pribadi (Default)`** (opsi kedua `Potong Kas Laci`) agar belanja stok tidak tidak sengaja memotong uang laci harian saat Tutup Kas.
   - **Form Catat Produk Basi**: input qty dibuang + alasan (`Basi/Busuk`, `Layu`, `Kedaluwarsa`), memotong batch FEFO dan mencatat kerugian modal otomatis (`qty * modal`).
8. **Laporan, Decision Cards, Audit & Cloud Sync (`Tab Laporan`)**:
   - Sub-tab: `Ringkasan | Rekap | Log Audit | Tutup Kas`.
   - Grafik omzet/laba 7 hari + 4 Decision Cards (`Paling Laku`, `Kurang Laku`, `Kerugian Basi`, `Laba Bersih`) dengan drill-down **Top 5 Terlaris & Top 5 Kurang Laku**.
   - `Rekap Transaksi`: filter per perangkat (`HP 1`, `HP 2`) dan per kasir (`Syifa`, `Kasir 2`), tiap baris wajib menampilkan tag kasir & perangkat.
   - `Log Audit` & `Riwayat Perubahan Harga`: merekam perubahan harga jual/modal (sebelum -> sesudah + alasan), void nota, catat basi, dan sinkronisasi server.
   - **Auto-Sync Cloud/Server**: bukan peer-to-peer antar HP, melainkan sinkronisasi otomatis ke server cloud saat online, antrean lokal saat offline, menampilkan timestamp terakhir sinkron, dan tombol `Sync Manual`.

---

## 4. Urutan Eksekusi Tiket Berikutnya (Flutter V5)
Kerjakan berurutan sesuai graf `blocked_by`:
1. **`tickets/27-tema-hybrid-08-05-top-tab-berikon-dan-thumb-dock.md`** (`status: todo`)
   - Refactor `app/lib/theme/` ke token Hybrid 08+05 (`2px solid #0F172A`, hard shadow `3px 3px 0`), ganti bottom nav menjadi Top-Tab 4 modul berikon kecil + contextual bottom Thumb Dock.
2. **`tickets/28-toko-nominal-bebas-universal-proporsional-dan-preview-cetak-pasca-jual.md`** (`status: todo`, `blocked_by: [27]`)
   - Implementasikan **Form Barang Curah (Preset `1/4`, `1/2`, `1 kg` + Input Custom Desimal)**, seed `Kangkung Segar`, `Diskon / Tawar-menawar (Rp)` di Checkout, dan auto-popup Pratinjau Struk 58mm pasca jual (0 kata Simulasi).
3. **`tickets/29-toko-tab-produk-grid-list-detail-transaksi-restok-fefo-dan-basi.md`** (`status: todo`, `blocked_by: [27]`)
   - Pindahkan Kelola Produk ke `Toko > Produk` dengan filter `Hampir Basi`, toggle `Grid`/`List`, `Detail Produk` + daftar transaksi terkait produk, Form Restok FEFO (default `Dana Pribadi`), dan Form Catat Produk Basi (kerugian modal otomatis).
4. **`tickets/30-laporan-grafis-decision-cards-drilldown-rekap-kasir-device.md`** (`status: todo`, `blocked_by: [28, 29]`)
   - Implementasikan grafik 7 hari, 4 Decision Cards + halaman drill-down Top 5 Terlaris/Kurang Laku, serta `Rekap Transaksi` dengan filter Kasir & Device.
5. **`tickets/31-log-audit-riwayat-harga-profil-kasir-device-dan-auto-sync-cloud.md`** (`status: todo`, `blocked_by: [29, 30]`)
   - Implementasikan tabel & layar `Log Audit`, `Riwayat Perubahan Harga`, Pengaturan Profil Kasir/Device/Printer, dan layanan `Auto-Sync Cloud/Server` (antrean offline + timestamp terakhir + tombol `Sync Manual`).

---

## 5. Cara Menjalankan di Lingkungan Baru
### Menjalankan Presentasi Klien (Offline / Lokal)
Buka langsung `client-presentation/index.html` di browser modern (Chrome/Edge/Safari/Firefox). Seluruh 6 video MP4 V5.1 dimuat dari `../video-demo/output/` secara lokal tanpa butuh internet.

### Menjalankan & Menguji Aplikasi Flutter
```bash
cd app
flutter pub get
dart run build_runner build --delete-conflicting-outputs
flutter analyze
flutter test
flutter run
```

### Merender Ulang Video Demo (Opsional)
Membutuhkan Python 3, `numpy`, `scipy`, `websockets`, `ffmpeg`, dan Chromium headless:
```bash
cd video-demo
python3 scripts/build_audio_v5.py
python3 scripts/generate_compositions_v5.py
python3 scripts/render_videos_v5.py --previews-only --concurrency 6
python3 scripts/render_videos_v5.py --only ep1,ep2,ep3 --concurrency 3
python3 scripts/render_videos_v5.py --only ep4,ep5,ep6 --concurrency 3
```

---

## 6. Referensi Google Drive Proyek (`/POS-Syifa`)
- Root `POS-Syifa`: `1e1NtxYd82SUc-q3ybWaqZ8h2Nhzjmmxc`
- `backups`: `1wD6B37hchIWpd22gUG2mx8Pjsc09g6Yo`
- `tickets`: `1pHHw5tZndJIW3CchBi6ZHuc45tbHRuKq`
- `video-demo`: `1G1_G2R2V_6rcR9C-FdYdzuIvo0HKneFa`
  - Ep 1 V5.1: `1thRDyLOAHy4ZVigdmS82UZSB7bJslE7a`
  - Ep 2 V5.1: `1eV_hTdR54tJybQdeofKRI0W1AzMLM0De`
  - Ep 3 V5.1: `1zzHxMpcUaECz96ngLxEs4LJVvE04hr-h`
  - Ep 4 V5.1: `1nhP_bolMTnBKqT3tscJ5D1QP2dQcZekV`
  - Ep 5 V5.1: `1CpzDFDI-6NvKSKAtHqpAlvCDyFxJTuwt`
  - Ep 6 V5.1: `1TqHS0KQ3BpzFXXOZ_f0bNrdkqj5VKy5I`

## 7. Backlog Lanjutan V6 (Tiket 33 - 40, `SPEC-V6-OPERATIONAL-CONTROLS-USER-MANAGEMENT.md`)
- `33`: Kas Operasional & Setor Laci (Cash Drop)
- `34`: Transfer Internal Antar-Sumber Saldo & Biaya Admin Bank Riil
- `35`: Batas Plafon & Umur Piutang Kasbon (Aging)
- `36`: Multi-Satuan & Konversi Belanja Stok (Dus/Karton -> Eceran)
- `37`: Tahan Nota (Hold / Park Cart)
- `38`: Stok Opname Cepat (Cycle Count) -> Log Audit
- `39`: Daftar Belanja Stok Otomatis & Bagikan WhatsApp
- `40`: Menu Manajemen Pengguna (User Management), Peran Owner/Kasir & PIN Otorisasi

## 8. Backlog Lanjutan V7 (Tiket 41 - 45, `SPEC-V7-PRINT-WHATSAPP-NOTIF-BACKUP.md`)
- `41`: Cetak Label Harga Rak & Barcode Internal via Printer Thermal 58mm
- `42`: Struk Digital WhatsApp (E-Receipt) dari Pratinjau Struk & Riwayat
- `43`: Ekspor Laporan Bulanan (Excel/PDF) & Ringkasan Tutup Kas ke WA Owner
- `44`: Notifikasi Lokal Pagi Otomatis (Barang Hampir Basi & Stok Menipis)
- `45`: Backup Lokal Terenkripsi, Pemulihan Instan & Opsi Kirim ke WhatsApp Setelah Backup

> **Catatan Status Implementasi**: Seluruh revisi & rekomendasi V5-V7 (`tickets/27..31` dan `tickets/33..45`) berstatus `todo` (belum diimplementasikan ke kode Flutter `app/lib/`). Fokus fase saat ini adalah Contact Sheet, Script Video, VO, Animasi, dan Video Demo; implementasi Flutter dikerjakan belakangan sesuai arahan pengguna.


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
