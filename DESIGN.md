# POS-Syifa: Panduan Desain Visual (DESIGN.md)

Dokumen ini menjadi acuan tunggal untuk UI aplikasi **Flutter** dan replika layar di seri 5 video tutorial **Hyperframes** agar warna, tipografi, komponen, dan interaksi identik 1:1 (*plek ketiplek*).

Dial: `ENERGY 2 / RHYTHM 3 / MOTION 1`

## 1. Arah Visual: Warm-Market Shop Ledger (Mode Terang)

POS-Syifa dirancang seperti buku kas toko modern yang terang, cepat dibaca di bawah lampu warung, dan nyaman dipakai satu tangan. Permukaan hangat menggantikan latar SaaS abu-abu dingin, dengan variasi struktur antar layar (strip ledger, daftar garis tipis, ubin katalog berfoto, dan dok bayar penuh di bawah).

### Token Palet Warna (WCAG AA)
- **Canvas Utama (`canvas`):** `#F6F7F5` (permukaan toko hangat, tidak menyilaukan)
- **Panel Permukaan (`surface`):** `#FFFFFF` dengan garis tipis (`border`) `#DCE3DF`
- **Strip Ledger Recessed (`surfaceMuted`):** `#EFF2EE` (untuk kolom pencarian, tray segmen, dan ringkasan dampak)
- **Teks Utama (`textPrimary`):** `#111827` (kontras > 14:1 di atas putih)
- **Teks Sekunder (`textSecondary`):** `#4B5563` (kontras > 7:1 di atas putih dan `#F6F7F5`)
- **Domain 1, Kasir Toko (`primary`):** `#0F766E` dengan latar lembut `#E6F4F1` dan sukses `#10B981`
- **Domain 2, Jasa Saldo (`jasaSaldoText`):** `#0369A1` (aksen `#0284C7`, latar lembut `#E0F2FE`)
- **Domain 3, Kasbon (`kasbonText`):** `#92400E` (border `#F59E0B`, latar lembut `#FEF3C7`)
- **Bahaya / Kadaluarsa / Error (`danger`):** `#B91C1C` (teks `#991B1B`, latar lembut `#FEE2E2`)

### Tipografi & Angka
- **Font Tunggal:** `Plus Jakarta Sans` untuk seluruh judul, label, dan isi.
- **Angka Tabular:** `font-variant-numeric: tabular-nums` (`FontFeature.tabularFigures()`) wajib untuk semua nominal Rupiah, jumlah stok, berat pecahan, dan subtotal.
- **Skala Tipografi:**
  - Nominal Total Ledger: `24px` ExtraBold (`letter-spacing: -0.4`)
  - Judul Layar: `19px` Bold (`letter-spacing: -0.2`)
  - Nama Produk & Label Seksi: `15px` SemiBold
  - Meta & Sub-info: `13px` Regular (`#4B5563`)
  - Label Navigasi & Badge Status: `11px` sampai `12px` SemiBold (sentence case, tanpa ALL-CAPS dekoratif)

### Variasi Radius & Elevasi (Non-SaaS)
- **Tanpa bayangan mengambang seragam:** Elemen datar memakai border `1px #DCE3DF`; elevasi hanya pada bottom sheet dan dok keranjang bawah.
- **Hierarki Radius (`PosRadii`):**
  - `6px`: badge jumlah item keranjang, badge status stok/kadaluarsa
  - `10px`: tombol aksi, input field, chip filter, tray segmen
  - `12px`: ubin katalog produk dan panel daftar
  - `16px`: sudut atas modal bottom sheet

## 2. Variasi Permukaan per Layar (RHYTHM 3)

Setiap tab memiliki komposisi khas sesuai fungsinya, tidak memakai tumpukan kartu SaaS yang seragam:

1. **Kerangka Navigasi & Header:**
   - Garis aksen domain `3px` di puncak AppBar berubah warna sesuai tab aktif (`#0F766E` Kasir Toko, `#0369A1` Jasa Saldo, `#92400E` Kasbon, `#111827` Laporan/Kelola).
   - Subjudul `Toko Syifa` di bawah judul tab, tombol cepat **Scan Barcode** di header Kasir Toko, dan indikator koneksi (`Online` / `Offline - Tersimpan Lokal`) yang dapat diketuk.
   - Bottom Navigation Bar 1 tangan: 4 menu + 1 tombol tengah **Scan Barcode** (`56px x 48px`) dengan garis indikator aktif di atas ikon tab terpilih.
2. **Kasir Toko:**
   - Baris pencarian produk (`Cari produk atau barcode...`) dengan tombol hapus cepat + tombol cepat **Nominal Bebas**.
   - Filter kategori horizontal (`Semua`, `Sembako`, `Sayuran & Ikan`, `Jajanan`) minimal tinggi `48px`.
   - Grid **Produk Katalog** 2 kolom dengan header visual kategori/foto di bagian atas ubin, nama produk, status stok/kadaluarsa, dan harga Rupiah rata kiri di kaki ubin.
   - Dok Keranjang di bagian bawah: ringkasan jumlah item & total Rupiah di kiri, tombol **Bayar** penuh minimal `48px` di kanan.
3. **Checkout & Pembayaran (Bottom Sheet):**
   - Ringkasan baris item, kolom **Diskon Transaksi (Rp)** yang selalu tampil, total bersih, dan 3 metode bayar (`Tunai`, `Transfer`, `Kasbon`).
   - Setelah simpan: ringkasan transaksi + tombol **Pratinjau & Cetak Struk 58mm** dan **Transaksi Baru**.
4. **Jasa Saldo:**
   - Tray segmen recessed `#EFF2EE` untuk memilih **Top-Up / Transfer** vs **Tarik Tunai**.
   - Daftar baris **Sumber Saldo** berbatas garis tipis, input **Nominal Pokok** & **Biaya Admin (Laba)** dengan tombol nominal cepat, metode bayar (`Tunai` / `Kasbon`), dan strip **Preview Dampak Transaksi** berlatar `#EFF2EE`.
5. **Kasbon:**
   - Strip ringkasan **Total Kasbon Aktif** berlatar `#FEF3C7` dengan garis bawah `#F59E0B` dan tombol tambah **Pelanggan**.
   - Daftar pelanggan dalam satu panel `#FFFFFF` berbatas garis tipis (`Divider` `#DCE3DF`), bukan kartu-kartu terpisah.
6. **Laporan & Kelola:**
   - Segmen 3 bagian (`Laporan`, `Produk`, `Sumber Saldo`).
   - Seksi Laporan dibuka dengan strip ledger 2 kolom berdampingan (**Omzet Kasir Toko** dan **Laba Jasa Saldo**), diikuti tabel ringkas 3 baris berbatas garis tipis (**Posisi Kas Tunai (Laci)**, **Total Kasbon Aktif**, **Pelunasan Kasbon Hari Ini**), lalu daftar **Rincian Saldo Digital**.

## 3. Standar Ergonomi, Aksesibilitas & Anti-Slop

- **Target Sentuh Minimum:** Semua tombol aksi utama, chip kategori, tombol keypad, dan item navigasi minimal `48px x 48px`.
- **Tiga State Wajib di Setiap Layar Data:**
  - **Empty State:** Pesan ringkas dalam bahasa Indonesia natural beserta tombol aksi langsung.
  - **Loading State:** Baris skeleton ringan dengan permukaan `#EFF2EE` dan `#DCE3DF`.
  - **Error State:** Panel merah lembut `#FEE2E2` dengan teks `#991B1B` dan tombol **Coba Lagi**.
- **Copywriting & Kejujuran Visual:** Kalimat aktif, sentence case, tanpa tanda em-dash, tanpa label ALL-CAPS dekoratif, dan tanpa angka fiktif yang tidak konsisten.

## 4. Aturan Paritas 1:1 Flutter dan Hyperframes

- Setiap adegan di seri 5 video tutorial **Hyperframes** wajib memakai hex warna, skala font `Plus Jakarta Sans`, radius sudut (`PosRadii`), komposisi layar, dan label tombol yang identik dengan kode Flutter di `app/lib/`.
- Seluruh angka transaksi, saldo kas, saldo digital, dan sisa kasbon wajib sinkron 100% dari Part 1 sampai Part 5 sesuai neraca terpadu pada `SPEC-V2-UI-KATALOG-VIDEO.md`.
