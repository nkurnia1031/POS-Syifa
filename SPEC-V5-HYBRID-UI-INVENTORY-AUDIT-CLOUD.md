# SPEC V5: POS-Syifa Hybrid 08+05 UI, Inventory & Waste Ledger, Audit Trail & Cloud Auto-Sync

## 1. Visual & Navigation Architecture (Hybrid 08+05)
- **Palette (Locked)**: Teal Toko `#0F766E`, Sky Jasa Saldo `#0369A1`, Amber Kasbon `#92400E`, Slate Laporan `#0F172A`, Danger/Basi `#DC2626`, Canvas `#F8FAFC`, White `#FFFFFF`.
- **Navigation**:
  - Top-Tab 4 modul dengan ikon kecil: `Toko` | `Saldo` | `Kasbon` | `Laporan`.
  - Bottom Thumb Dock kontekstual per layar (mis. `SCAN` + `Bayar` di Katalog, `Simpan` di form, `Catat Basi` + `+ Tambah Produk` di Produk).
- **Surface Style (Warm Neo-Brutalism Lite)**: Border `2px solid #0F172A`, offset hard shadow `3px 3px 0 #0F172A`, card radius `13px`, input radius `10px`, pill chips `999px`.

## 2. Functional Scope (22 Layar & Form)
### A. Tab Toko: Kasir, Scan, Nominal Bebas & Struk (Layar 01-06)
- `01` **Katalog + Keranjang Expand**: Sub-tab `Katalog | Riwayat | Produk`. `Kangkung` (`Rp5.000/ikat`) masuk katalog resmi. Keranjang bawah slide-up + expand stepper `-`/`+`.
- `02` **Kamera Barcode Scanner**: Dipicu dari tombol `SCAN` di Thumb Dock.
- `03` **Modal Nominal Bebas Universal**: Bisa diterapkan ke semua produk katalog (Kangkung, Bawang Merah, dll.) maupun item non-katalog. Wajib menyediakan toggle **Aturan Potong Stok**: `Proporsional` (`nominal / harga_katalog`, mis. `Rp3.000 / Rp5.000 = 0.6 ikat`) atau `1 Unit Penuh` agar void nota mengembalikan qty persis.
- `04` **Modal Checkout & Diskon**: Input `Diskon Transaksi (Rp)` langsung terlihat, metode `Tunai`/`Transfer`/`Kasbon`, preset uang cepat, kembalian.
- `05` **Modal Pratinjau Cetak Struk 58mm (Pasca Penjualan)**: Muncul otomatis tepat setelah penjualan tersimpan, tanpa kata "Simulasi", siap cetak ke Bluetooth `RPP02N`.
- `06` **Toko > Riwayat + Filter 6 Atribut**: Filter barang/pelanggan/nota, tanggal, kategori, status bayar, menampilkan badge `Kasir` + `Device`, tombol `Cetak Ulang` dan `Batalkan` (void mengembalikan stok sesuai `deducted_qty` dan menulis ke `Log Audit`).

### B. Tab Toko: Kelola Produk, Restok FEFO & Produk Basi (Layar 07-11)
- `07` **Toko > Produk**: Pindah dari Laporan ke sub-tab `Produk` di Tab `Toko`. Dilengkapi search, filter kategori/hampir basi FEFO, dan toggle tampilan **Grid / List**.
- `08` **Detail Produk + Transaksi Terkait**: Menampilkan harga jual, harga modal, margin %, stok aktif, tombol `Riwayat Harga >`, `Restok Batch FEFO`, `Catat Basi`, dan **Daftar Transaksi Terkait Produk** (penjualan, restok, pembuangan basi lengkap dengan kasir & device).
- `09` **Form Tambah / Edit Produk**: Nama, modal, harga jual, kategori, satuan, toggle `Izinkan Nominal Bebas`, batch FEFO awal. Perubahan harga otomatis menulis ke `price_change_logs` dan `audit_logs`.
- `10` **Form Tambah Stok / Restok Batch FEFO**: Pilih produk, qty masuk, harga modal/unit, tgl kedaluwarsa, supplier, dan pilihan sumber dana belanja stok (`Dana Pribadi / Luar` sebagai default agar tidak memotong Kas Laci tanpa sengaja, atau `Potong Kas Laci`).
- `11` **Form Catat Produk Basi / Dibuang**: Pilih produk & batch, qty dibuang, alasan (`Basi / Busuk`, `Layu`, `Rusak Kemasan`, `Kedaluwarsa`), hitung otomatis kerugian modal (`qty * unit_cost`), potong stok batch, tulis ke `stock_waste_logs` dan `audit_logs`.

### C. Tab Jasa Saldo & Kasbon (Layar 12-15)
- `12` **Jasa Saldo**: Dropdown `Pilih Sumber Saldo`, `Kelola Sumber`, preview dampak kas/saldo/laba, `Riwayat Jasa Hari Ini` + filter atribut.
- `13` **Modal Kelola Sumber Saldo**: Daftar sumber, tambah sumber baru, isi/sesuaikan saldo.
- `14` **Kasbon**: Total Kasbon Aktif, `Daftar Piutang Pelanggan` pagination `3/hal`, `Aktivitas Kasbon Hari Ini` + filter.
- `15` **Detail Pelanggan Kasbon, WA & Cicilan**: Rincian gabungan Toko + Saldo, tombol `Kirim Pengingat WhatsApp`, input cicilan tunai.

### D. Tab Laporan, Grafis, Audit & Cloud Sync (Layar 16-22)
- `16` **Laporan > Ringkasan Grafis & Decision Cards**: Grafik batang tren Omzet & Laba 7 hari + 4 kartu keputusan (`Paling Laku`, `Kurang Laku`, `Kerugian Basi`, `Laba Bersih`).
- `17` **Laporan > Rekap Transaksi**: Daftar transaksi lintas modul lengkap dengan filter & badge penginput (`Syifa` / `Kasir 2`) dan `Device` (`HP 1` / `HP 2`), plus tombol `Sync Cloud Manual`.
- `18` **Laporan > Tutup Kas & Auto-Sync Cloud**: Status `Auto-Sync Cloud` (otomatis saat online, jumlah antrean lokal saat offline, waktu update terakhir, tombol `Sync Manual`), rekonsiliasi fisik laci kas, dan status printer `RPP02N`.
- `19` **Detail Peringkat Produk (Drill-Down)**: Dibuka dari kartu `Paling Laku` / `Kurang Laku` untuk melihat Top 5+ produk beserta qty, omzet, margin, dan saran aksi stok.
- `20` **Log Audit Aktivitas**: Kronologi seluruh aksi sensitif (ubah harga, batal nota, catat basi, tutup kas, auto-sync cloud) dengan filter jenis aksi, kasir, device, dan waktu.
- `21` **Riwayat Perubahan Harga Produk**: Kronologi perubahan harga modal & jual (`lama -> baru`, selisih Rp, alasan, kasir, device), dapat diakses dari `Detail Produk` (`08`) maupun `Laporan`.
- `22` **Pengaturan Kasir, Device & Printer**: Pemilihan akun kasir aktif ber-PIN (`Syifa` / `Kasir 2`), label device (`HP 1 Utama`), konfigurasi Cloud Sync, dan koneksi printer Bluetooth `RPP02N`.

## 3. Tickets & Execution Order
- Tiket 27 -> Tiket 28 & 29 (paralel) -> Tiket 30 -> Tiket 31 -> Tiket 32 (6 Episode Video V5 setelah script disetujui).


## Amandemen V5.1 (2026-12-27): Penghapusan Nominal Bebas
- Fitur `Nominal Bebas` dihapus sepenuhnya agar tidak merusak harga katalog asli maupun form input awal.
- Produk timbangan (`Bawang Merah`, dll.) tetap menggunakan **Preset Timbangan** (`1/4 kg`, `1/2 kg`, `1 kg`, input gram) dengan harga mengikuti katalog.
- Jika pembeli menawar atau ada potongan harga, kasir memasukkannya ke kolom **Diskon / Tawar-menawar (Rp)** di Checkout.


## Amandemen V5.2 (2026-12-27): Custom Desimal pada Form Barang Curah
- Selain preset cepat (`1/4 kg`, `1/2 kg`, `1 kg`), Form Barang Curah / Timbangan wajib menyediakan kolom **Input Custom Desimal** (contoh: `0.35`, `0.75`, `1.25 kg`, presisi hingga 3 angka desimal).
- Subtotal dihitung otomatis dari `qty_decimal * harga_katalog` dan memotong stok batch FEFO sesuai angka desimal tersebut.
