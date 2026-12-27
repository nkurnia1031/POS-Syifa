# SPEC-V3: Kepadatan Layout Operasional POS-Syifa & Paritas 1:1 Video Tutorial V3

## Problem Statement

Pada versi V2, beberapa layar aplikasi POS-Syifa dan video tutorialnya masih menyisakan ruang kosong yang mengganggu keterbacaan (latar belakang abu-abu kosong saat modal terbuka, ruang bawah tab Jasa Saldo, Kasbon, Laporan Harian, serta Pratinjau Struk 58mm). Transaksi yang baru dicatat belum tampil langsung di daftar masing-masing menu, hasil sinkronisasi 2 HP belum memperlihatkan daftar transaksi gabungan di kedua perangkat, akses ke kelola Sumber Saldo dari tab Jasa Saldo belum terlihat langsung, opsi ketik Qty Pecahan bebas belum tampak terbuka bersama preset, label cetak masih memuat kata "Simulasi", dan beberapa kebutuhan operasional warung harian (Kas Masuk/Keluar laci, Tutup Kas fisik, Batalkan Transaksi, Laba Kotor Toko, pengingat tagihan WhatsApp, uang cepat Checkout, serta Pengaturan Toko & Printer) belum tersedia.

## Solution

Menyempurnakan aplikasi Flutter POS-Syifa dan seri 5 video tutorial Hyperframes menjadi satu kesatuan operasional yang padat, bebas ruang kosong mati, dan 1:1 konsisten:
1. Semua bottom sheet menampilkan layar induk tetap hidup di balik scrim lembut dengan proporsi tinggi terstandar (85% untuk form panjang, 55-60% untuk sheet ringkas).
2. Setiap menu utama menampilkan Riwayat Transaksi Hari Ini yang hidup dan cocok 100% dengan angka KPI Laporan Harian, termasuk tampilan sinkronisasi 2 HP yang memuat daftar transaksi kedua perangkat.
3. Melengkapi alur operasional harian warung sembako & agen saldo: tombol pintas Kelola Sumber di Jasa Saldo, input Qty Pecahan bebas terbuka di bawah preset, tombol uang cepat di Checkout, Kas Masuk/Keluar laci, Tutup Kas rekonsiliasi fisik, Batalkan Transaksi dengan pembalikan stok/saldo, estimasi Laba Kotor Toko, panel Perlu Perhatian (Exp & Stok Menipis) + Produk Terlaris + filter periode, Pengingat WA Kasbon, Pengaturan Toko & Printer, serta Pratinjau Struk 58mm operasional tanpa kata "Simulasi".

## User Stories

1. Sebagai Kasir, saya ingin melihat layar induk tetap hidup di balik scrim saat membuka modal bottom sheet, sehingga konteks kerja tidak hilang menjadi bidang abu-abu kosong.
2. Sebagai Kasir, saya ingin form panjang seperti Tambah/Edit Produk dan Checkout memakai tinggi 85% layar dengan drag handle, sehingga seluruh isian lega dan nyaman disentuh.
3. Sebagai Kasir, saya ingin berpindah cepat antara sub-tab Katalog dan Riwayat (N) di tab Kasir Toko, sehingga setiap transaksi toko yang baru disimpan langsung terlihat dan bisa dicetak ulang struknya.
4. Sebagai Kasir, saya ingin melihat 4 preset berat (1/4, 1/2, 3/4, 1 kg) sekaligus kolom ketik Berat/Qty Custom di modal Qty Pecahan, sehingga saya bisa melayani pembeli yang meminta berat bebas seperti 0,35 kg dengan subtotal real-time.
5. Sebagai Kasir, saya ingin mengetuk tombol nominal uang cepat (Uang Pas, Rp20rb, Rp50rb, Rp100rb, Rp150rb) saat Checkout Tunai, sehingga antrean ramai terlayani lebih cepat tanpa salah ketik.
6. Sebagai Kasir, saya ingin melihat Riwayat Transaksi Jasa Saldo Hari Ini tepat di bawah form Jasa Saldo, sehingga tidak ada ruang kosong dan setiap Top-Up atau Tarik Tunai langsung terverifikasi.
7. Sebagai Pemilik atau Kasir, saya ingin tombol pintas Kelola Sumber terlihat jelas di sebelah pemilih DANA/BRI pada tab Jasa Saldo, sehingga penambahan atau penyesuaian modal Sumber Saldo cukup satu ketukan.
8. Sebagai Kasir, saya ingin melihat seksi Aktivitas Kasbon & Cicilan Hari Ini di bawah daftar Pelanggan pada tab Kasbon, sehingga riwayat tagihan baru dan cicilan masuk langsung terbaca tanpa ruang kosong.
9. Sebagai Pemilik, saya ingin mengetuk Kirim Pengingat WA pada detail Pelanggan Kasbon, sehingga rincian nota dan sisa tagihan terkirim rapi ke WhatsApp pelanggan.
10. Sebagai Pemilik, saya ingin melihat strip ringkasan 3 metrik (Total Produk, Segera Exp, Stok Menipis) dan tombol aksi lengkap (+ Stok, Ubah, Hapus) di sub-tab Kelola Produk, sehingga kondisi katalog langsung terbaca.
11. Sebagai Pemilik, saya ingin mencatat Kas Masuk / Keluar operasional (kantong plastik, kulakan tunai, setor/tarik modal) dari Laporan Harian, sehingga saldo Kas Tunai sistem selalu cocok dengan uang di laci.
12. Sebagai Pemilik, saya ingin menjalankan Tutup Kas di akhir hari dengan memasukkan uang fisik laci untuk melihat status Cocok atau Selisih (+/-) dan mencetak struk rekap Tutup Kas 58mm.
13. Sebagai Pemilik, saya ingin melihat Laba Kotor Toko di bawah Omzet Kasir Toko, filter periode (Hari Ini, 7 Hari, Bulan Ini), panel Perlu Perhatian (Segera Exp & Stok Menipis), strip Produk Terlaris, serta Daftar Transaksi Hari Ini terfilter di Laporan, sehingga setiap angka KPI terbukti baris demi baris.
14. Sebagai Kasir atau Pemilik, saya ingin membatalkan transaksi yang salah input dengan mencatat alasan singkat, sehingga stok Batch Stok Kadaluarsa dan saldo Kas Tunai/Sumber Saldo kembali otomatis sambil menyimpan jejak status Dibatalkan.
15. Sebagai Pemilik, saya ingin mengatur Nama Toko, Alamat/HP struk, catatan kaki struk, dan Printer Bluetooth default di Pengaturan Toko, sehingga struk 58mm selalu akurat.
16. Sebagai Kasir, saya ingin layar Pratinjau Struk 58mm menampilkan panel status Printer Thermal Bluetooth, tombol Cetak Struk Bluetooth (58mm) operasional tanpa kata "Simulasi", dan tombol Bagikan ke WhatsApp.
17. Sebagai Pemilik yang memakai 2 HP secara offline lalu online, saya ingin melihat kedua transaksi dari HP 1 dan HP 2 tampil serempak pada daftar transaksi di kedua perangkat setelah sinkronisasi.
18. Sebagai calon pengguna dan klien (Syifa Poetri Banjar), saya ingin seri 5 video tutorial Hyperframes V3 menampilkan 1:1 seluruh UI, modal, daftar transaksi, aksi operasional, dan angka rupiah konsisten sesuai aplikasi Flutter terbaru.

## Implementation Decisions

- **Modal & Scrim Standard**: Seluruh modal bottom sheet mempertahankan tampilan layar induk aktif di belakang scrim gelap transparan lembut; modal form panjang (Tambah/Edit Produk, Checkout) memakai batas tinggi 85% layar, sementara modal ringkas memakai 55-60%.
- **Schema & Domain Services**:
  - Memperluas skema lokal SQLite untuk mendukung status pembatalan transaksi (`status`, `voidReason`, `voidedAt`), pencatatan riwayat Tutup Kas (`CashReconciliations`), serta preferensi profil toko & printer Bluetooth default (`StoreSettings`).
  - Memanfaatkan tabel mutasi kas (`CashMovements`) untuk fitur Kas Masuk / Keluar melalui layanan kas khusus yang memperbarui Kas Tunai secara atomik.
  - Menyediakan layanan pembatalan transaksi (Void) pada layanan Kasir Toko dan Jasa Saldo yang secara atomik mengembalikan stok ke Batch Stok Kadaluarsa (atau batch pengembalian), membalikkan Kas Tunai / Saldo Digital / Kasbon terkait, dan menandai status `Dibatalkan`.
  - Menghitung Laba Kotor Toko dari selisih harga jual terhadap harga modal (HPP) item transaksi toko yang aktif (tidak dibatalkan) dan mengagregasi Produk Terlaris serta daftar Perlu Perhatian (Segera Exp & Stok Menipis).
- **UI & Navigasi Per Menu**:
  - **Kasir Toko**: Sub-tab `Katalog` | `Riwayat (N)`, modal Qty Pecahan menampilkan 4 preset + kolom input custom terbuka + preview subtotal, Checkout Tunai dilengkapi baris tombol nominal uang cepat (`Uang Pas`, `Rp20rb`, `Rp50rb`, `Rp100rb`, `Rp150rb`).
  - **Jasa Saldo**: Tombol pintas `Kelola Sumber` di baris header Sumber Saldo, serta daftar `Transaksi Jasa Saldo Hari Ini` di bawah form.
  - **Kasbon**: Seksi `Aktivitas Kasbon & Cicilan Hari Ini` di bawah daftar pelanggan, serta tombol `Kirim Pengingat WA` pada detail pelanggan.
  - **Laporan / Kelola**: Filter periode (`Hari Ini` | `7 Hari` | `Bulan Ini`), ikon `Pengaturan Toko & Printer`, sub-angka `Laba Kotor Toko`, tombol cepat `+ Kas Masuk / Keluar` dan `Tutup Kas`, panel `Perlu Perhatian`, strip `Produk Terlaris`, serta `Daftar Transaksi Hari Ini` terfilter (dengan asal perangkat & status sync) dan aksi detail/struk/batal. Sub-tab `Kelola Produk` ditambah strip 3 metrik.
  - **Pratinjau Struk 58mm**: Menghapus seluruh kata "Simulasi", menambahkan panel status `Printer Thermal Bluetooth`, tombol utama `Cetak Struk Bluetooth (58mm)`, dan tombol sekunder `Bagikan ke WhatsApp`.
- **Seri 5 Video Tutorial Hyperframes V3**: Memperbarui komposisi HTML, narasi VO `id-ID`, audio mix, dan render 5 MP4 (`1080x1920`, `60fps`) agar seluruh elemen V3 tampil 1:1 dengan aplikasi Flutter, termasuk live-backdrop modal, daftar transaksi di setiap menu, sinkronisasi 2 HP yang menampilkan kedua transaksi di kedua list HP, serta angka buku besar 100% konsisten.

## Testing Decisions

- Pengujian berfokus pada perilaku eksternal di seam layanan domain dan penyimpanan lokal (bukan detail internal widget):
  - **Seam Kasir Toko & Void**: checkout dengan Qty Pecahan preset/custom + Diskon + uang cepat, riwayat hari ini, serta pembatalan transaksi yang membalikkan stok Batch Stok Kadaluarsa dan Kas Tunai.
  - **Seam Jasa Saldo & Void**: simpan Top-Up/Tarik Tunai, riwayat harian, serta pembatalan yang membalikkan Saldo Digital dan Kas Tunai.
  - **Seam Kasbon & Pengingat WA**: aktivitas harian kasbon/cicilan dan pembangkitan teks pengingat WhatsApp yang memuat seluruh rincian tagihan aktif.
  - **Seam Laporan, Kas Masuk/Keluar, Tutup Kas & Profil Toko**: konsistensi agregasi Omzet, Laba Kotor Toko, Laba Jasa Saldo, Kas Masuk/Keluar, perhitungan selisih Tutup Kas, daftar Perlu Perhatian, Produk Terlaris, serta persistensi Pengaturan Toko & Printer.
  - **Seam Video Hyperframes V3**: audit visual PNG per adegan kunci (0 JS exceptions, 0 area abu-abu kosong, 0 overlap callout, 0 kata "Simulasi", 0 em-dash) + validasi `ffprobe` pada 5 MP4 akhir.

## Out of Scope

- Integrasi driver hardware Bluetooth ESC/POS fisik asli ke perangkat eksternal (tetap memakai kanal cetak operasional terabstraksi di aplikasi hingga pengujian perangkat keras printer fisik dilakukan).
- Pembuatan aplikasi web admin terpisah atau integrasi QRIS dinamis berbayar pihak ketiga.

## Further Notes

- Mengacu pada `GLOSSARY.md` dan `docs/adr/0004-dense-ledger-ui-and-operational-pos.md`.
- Menjaga aturan `antislop` (0 em-dash, kontras WCAG AA, tanpa klaim palsu) dan konsistensi angka rupiah lintas Part 1 sampai Part 5.
