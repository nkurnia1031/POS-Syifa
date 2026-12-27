# Spesifikasi Rancangan Awal: POS-Syifa (SPEC.md)

## Problem Statement

Syifa Poetri Banjar mengelola toko dengan 4 lini jualan yang sifatnya berbeda (sembako, sayuran dan ikan, jajanan eceran, serta jasa top-up DANA dan tarik tunai) di lebih dari 1 HP Android. Saat ini pencatatan masih rawan tercampur antara omzet penjualan barang, nominal pokok top-up/tarik tunai, uang laci fisik (**Kas Tunai**), saldo dompet digital (**Saldo Digital**), serta catatan **Kasbon** pelanggan. Toko juga membutuhkan aplikasi yang tetap bisa dipakai saat internet mati (offline) dan sinkron otomatis saat online dengan biaya hosting hemat (~Rp25.000/bulan).

## Solution

Membangun aplikasi Android **POS-Syifa** berbasis **Flutter** dengan pendekatan offline-first (**Drift SQLite** lokal + sinkronisasi **Laravel REST API & MySQL**). Aplikasi memisahkan secara jelas **Kasir Toko** (gabungan **Produk Katalog** ber-barcode dan **Produk Nominal Bebas**), menu **Jasa Saldo** (multi-**Sumber Saldo** dengan kalkulasi otomatis **Kas Tunai** vs **Saldo Digital** dan biaya admin), serta modul **Kasbon** dengan pelunasan cicil atau penuh. Untuk validasi awal dalam 1 minggu, disiapkan demo fungsional lokal beserta video panduan interaktif **Hyperframes** (VO wanita, gaya Gen Z/CapCut) yang mereplikasi UI/UX aplikasi secara presisi.

## User Stories

### Kasir Toko & Barcode
1. Sebagai **Kasir**, saya ingin memindai barcode sembako atau jajanan langsung menggunakan kamera HP, sehingga item langsung masuk keranjang tanpa mengetik manual.
2. Sebagai **Kasir**, saya ingin menambahkan **Produk Nominal Bebas** (seperti sayuran, ikan, atau jajanan tanpa barcode) cukup dengan memilih kategori lalu mengetik nominal rupiahnya, sehingga transaksi tetap cepat tanpa harus mendaftarkan setiap variasi berat/harga.
3. Sebagai **Kasir**, saya ingin menggabungkan **Produk Katalog** dan **Produk Nominal Bebas** dalam satu keranjang **Kasir Toko**, sehingga pelanggan yang membeli beras sekaligus sayuran cukup membayar satu struk.
4. Sebagai **Kasir**, saya ingin melihat tombol nominal uang cepat dan perhitungan kembalian otomatis saat checkout **Tunai**, sehingga mengurangi kesalahan hitung saat antrean ramai.
5. Sebagai **Kasir**, saya ingin memilih pembayaran **Transfer/QRIS** dan menautkannya ke **Sumber Saldo** tertentu, sehingga arus dana non-tunai langsung menambah saldo akun tujuan yang benar.
6. Sebagai **Kasir**, saya ingin mencetak struk belanja ke printer thermal Bluetooth 58mm/80mm (pada fase build penuh), sehingga pelanggan mendapatkan bukti transaksi fisik bila diminta.

### Jasa Saldo (Top-Up, Tarik Tunai, Transfer)
7. Sebagai **Pemilik**, saya ingin menambah, mengubah, dan mengatur saldo awal beberapa **Sumber Saldo** (default: DANA dan Bank/Transfer, serta bisa menambah OVO, GoPay, BRI, dll.), sehingga saya bisa memantau saldo tiap dompet secara akurat.
8. Sebagai **Kasir**, saya ingin mencatat transaksi Top-Up / Transfer dengan memasukkan **Sumber Saldo**, nominal pokok, dan biaya admin, sehingga sistem otomatis mengurangi **Saldo Digital** terkait, menambah **Kas Tunai** (jika tunai), dan mencatat biaya admin sebagai laba.
9. Sebagai **Kasir**, saya ingin mencatat transaksi Tarik Tunai dengan memasukkan **Sumber Saldo**, nominal pokok, dan biaya admin, sehingga sistem otomatis menambah **Saldo Digital** terkait, mengurangi **Kas Tunai** laci sesuai nominal yang diserahkan, dan mencatat biaya admin sebagai laba.
10. Sebagai **Kasir**, saya ingin melihat preview dampak perubahan **Kas Tunai** dan **Sumber Saldo** sebelum menekan simpan pada transaksi **Jasa Saldo**, sehingga tidak salah pilih antara Top-Up dan Tarik Tunai.

### Kasbon & Pelanggan
11. Sebagai **Kasir**, saya ingin memilih metode pembayaran **Kasbon** pada transaksi **Kasir Toko** maupun **Jasa Saldo** dan mengaitkannya ke **Pelanggan** (pilih yang sudah ada atau buat baru cepat dengan nama & nomor HP opsional), sehingga piutang tercatat rapi.
12. Sebagai **Kasir** atau **Pemilik**, saya ingin melihat daftar **Pelanggan** yang memiliki **Kasbon** aktif beserta total sisa tagihannya, sehingga mudah menagih dan memantau piutang.
13. Sebagai **Kasir** atau **Pemilik**, saya ingin mencatat pelunasan **Kasbon** secara **cicil (sebagian)** maupun **lunas sekaligus** dengan memilih uang masuk ke **Kas Tunai** atau **Sumber Saldo** tertentu, sehingga arus kas masuk tercatat pada tanggal pelunasan.

### Produk, Stok Opsional & Peran
14. Sebagai **Pemilik**, saya ingin menambahkan **Produk Katalog** dengan opsi mengaktifkan atau menonaktifkan pelacakan stok serta harga modal (HPP) per produk, sehingga sembako utama bisa dipantau stoknya sementara jajanan kecil tidak merepotkan.
15. Sebagai **Pemilik**, saya ingin stok **Produk Katalog** yang pelacakan stoknya aktif otomatis berkurang saat terjual dan bisa ditambah saat kulakan/restok, sehingga saya tahu sisa barang di toko.
16. Sebagai **Pemilik**, saya ingin membedakan akun **Pemilik** (akses penuh laporan laba, kelola produk, kelola **Sumber Saldo**) dan akun **Kasir** (hanya transaksi dan riwayat shift sendiri), sehingga keamanan data laba terjaga di multi-HP.

### Offline-First, Multi-HP & Laporan
17. Sebagai **Kasir**, saya ingin tetap bisa mencatat transaksi **Kasir Toko**, **Jasa Saldo**, dan **Kasbon** saat HP tidak memiliki koneksi internet, sehingga operasional toko tidak pernah berhenti.
18. Sebagai **Kasir**, saya ingin melihat indikator status sinkronisasi (Online, Offline, atau jumlah transaksi menunggu sinkronisasi) di layar utama, sehingga saya yakin data tersimpan aman.
19. Sebagai **Pemilik**, saya ingin seluruh transaksi dari lebih dari 1 HP otomatis tersinkronisasi ke server saat internet tersedia tanpa saling menimpa, sehingga saya bisa melihat rekap gabungan toko dari HP saya.
20. Sebagai **Pemilik**, saya ingin melihat laporan harian yang memisahkan Omzet **Kasir Toko**, Laba **Jasa Saldo**, Posisi **Kas Tunai**, Saldo per **Sumber Saldo**, dan Total **Kasbon** aktif, sehingga tutup kasir di malam hari cepat dan akurat.

### Demo 1 Minggu & Video Panduan
21. Sebagai **Pemilik** (klien Syifa), saya ingin menerima demo fungsional aplikasi dan video panduan bergaya modern yang tampilannya persis sama dengan aplikasi nyata dalam 1 minggu, sehingga saya bisa menguji alur kerja dan memberi masukan sebelum tahap pembuatan penuh.

## Implementation Decisions

- **Stack Mobile (ADR-0001):** Flutter dengan **Drift (SQLite)** untuk penyimpanan lokal offline-first, **ML Kit (`mobile_scanner`)** untuk scan barcode kamera HP, dan pustaka ESC/POS Bluetooth Classic/BLE (`print_bluetooth_thermal` + `esc_pos_utils_plus`) untuk kesiapan cetak struk thermal 58mm/80mm.
- **Stack Backend (ADR-0002):** **Laravel REST API + MySQL** pada shared hosting cPanel murah (~Rp25.000/bulan termasuk domain).
- **Model Buku Besar & Akuntansi Ringan (Ledger Engine):**
  - Setiap transaksi menghasilkan entri mutasi kas/saldo eksplisit (`cash_movements` / `wallet_movements`) sehingga saldo **Kas Tunai** dan tiap **Sumber Saldo** selalu dapat diaudit dari riwayat transaksi.
  - Transaksi **Kasbon** membuat catatan piutang tanpa menambah **Kas Tunai** pada saat transaksi; mutasi kas masuk baru dibuat saat **Pelanggan** membayar cicilan atau pelunasan pada tanggal bayar.
  - Transaksi **Jasa Saldo** memisahkan `principal_amount` (nominal pokok, bukan omzet barang) dan `admin_fee` (laba jasa).
- **Arsitektur Sinkronisasi Offline-First:**
  - Setiap perangkat menghasilkan **UUID v4** untuk setiap transaksi, entri kasbon, dan pembayaran cicilan (pola **append-only**, idempoten di endpoint `POST /api/sync/push` sehingga retry tidak menggandakan data).
  - Perubahan master data (**Produk Katalog**, **Sumber Saldo**, **Pelanggan**) menggunakan stempel waktu `updated_at` dengan resolusi **last-write-wins** (perubahan terbaru dari **Pemilik** menang) melalui `GET /api/sync/pull?since=<timestamp>`.
- **Kontrol Akses Peran:** Autentikasi token ringan (Laravel Sanctum) dengan role `owner` (**Pemilik**) dan `cashier` (**Kasir**), disimpan aman di perangkat agar login tetap bertahan saat offline.
- **Strategi 2 Fase (Demo 1 Minggu -> Build Penuh):**
  - **Fase 1 (Demo 1 Minggu):** Aplikasi demo Flutter lokal (Drift SQLite + data contoh realistis toko Syifa + mode simulasi offline/online) + video demo **Hyperframes** (VO wanita, gaya Gen Z/CapCut, paritas UI 1:1 dengan `DESIGN.md`).
  - **Fase 2 (Build Penuh + 2 Bulan Penyesuaian):** Backend Laravel sync multi-HP, autentikasi peran, integrasi printer thermal Bluetooth, dan penyesuaian lapangan 2 bulan.

## Testing Decisions

- **Prinsip Uji:** Uji perilaku eksternal (input -> hasil saldo, stok, status kasbon, dan antrean sinkronisasi), bukan detail implementasi internal widget atau query mentah.
- **Seam Utama yang Diuji (Prioritas Tertinggi):**
  1. **Seam Transaksi & Ledger Engine:** Memverifikasi perhitungan keranjang campuran (**Produk Katalog** + **Produk Nominal Bebas**), pengurangan stok opsional, dampak **Jasa Saldo** (Top-Up vs Tarik Tunai) terhadap **Kas Tunai** dan **Sumber Saldo**, serta siklus **Kasbon** (buat -> cicil -> lunas).
  2. **Seam Offline Sync Queue:** Memverifikasi idempotensi UUID saat push berulang, urutan sinkronisasi saat kembali online, dan resolusi last-write-wins untuk katalog produk.
  3. **Seam Peran & Akses:** Memverifikasi bahwa akun **Kasir** tidak dapat mengakses laporan laba atau mengubah harga/katalog **Pemilik**.

## Out of Scope

- Integrasi otomatis langsung ke API server pulsa/PPOB atau API resmi DANA/bank (pencatatan **Jasa Saldo** dilakukan manual input nominal oleh **Kasir**, sesuai brief di `chat.md`).
- Versi iOS atau desktop Windows/macOS (fokus penuh Android sesuai brief klien).
- Manajemen multi-cabang toko, penggajian karyawan, atau akuntansi neraca/pajak kompleks.
- Integrasi payment gateway QRIS dinamis otomatis (pencatatan Transfer/QRIS bersifat manual konfirmasi oleh **Kasir**).

## Further Notes

- **Komitmen Klien (dari `chat.md`):** DP awal Rp300.000 (estimasi total awal Rp1 jutaan, final disepakati setelah demo), termin 30% / 50% / 20% (setelah 2 bulan pemakaian & penyesuaian), biaya domain + hosting + support Rp25.000/bulan.
- **Portabilitas Workspace:** Seluruh dokumen ini, `GLOSSARY.md`, `DESIGN.md`, ADR, dan folder `skills/` diarsipkan di `/POS-Syifa/backups/` (retensi maksimal 5 ZIP terbaru).
