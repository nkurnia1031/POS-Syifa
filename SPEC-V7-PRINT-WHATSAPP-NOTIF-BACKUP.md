# SPEC-V7: Cetak Label 58mm, Struk & Laporan WhatsApp, Notifikasi Pagi & Backup Lokal + Kirim WA (POS-Syifa)

Dokumen ini melengkapi `SPEC-V5` (Hybrid 08+05) dan `SPEC-V6` (Kontrol Operasional & Manajemen Pengguna) dengan 5 fitur utilitas harian untuk efisiensi kasir dan keamanan data Toko Syifa (Tiket 41 - 45).

## 1. Cetak Label Harga Rak & Barcode Internal 58mm - Tiket 41
- Di `Toko > Produk > Detail Produk`, tambahkan tombol `Cetak Label 58mm`.
- Mendukung 2 mode cetak thermal 58mm (RPP02N):
  - **Label Harga Rak**: nama produk, harga jual per satuan (`Rp5.000/ikat`, `Rp40.000/kg`), dan tanggal cetak.
  - **Barcode Internal**: menghasilkan kode barcode unik (Code-128 / EAN-13 internal `200...`) bagi produk tanpa barcode pabrik (sayuran, bawang, bumbu curah) untuk ditempel di keranjang atau buku kode kasir.
- Bisa cetak 1 label atau beberapa salinan (`1 - 20` copy) sekaligus.

## 2. Struk Digital WhatsApp (*E-Receipt*) - Tiket 42
- Di modal `Pratinjau Cetak Struk 58mm` (pasca Checkout) dan di `Toko > Riwayat`, tambahkan tombol `Kirim Struk WA`.
- Mengirim ringkasan nota rapi via WhatsApp (teks terformat atau gambar nota opsional): nama toko, nomor nota, kasir, rincian item (termasuk berat desimal barang curah), diskon tawar-menawar, total, tunai/kembalian.
- Mendukung nomor WhatsApp pelanggan dari data `Kasbon` atau input cepat nomor tujuan sebelum membuka WhatsApp.

## 3. Ekspor Laporan Bulanan (Excel/PDF) & Ringkasan Tutup Kas ke WA Owner - Tiket 43
- Di `Tab Laporan > Ringkasan` dan `Tutup Kas`, tambahkan tombol `Ekspor Laporan` (`.xlsx` dan `.pdf`) untuk periode `Hari Ini`, `7 Hari`, `Bulan Ini`, atau rentang tanggal custom (berisi ringkasan omzet, laba bersih, kerugian basi, kas operasional, rekap transaksi per kasir/perangkat).
- Di layar `Tutup Kas`, setelah menyimpan rekonsiliasi harian, tampilkan tombol 1-ketuk `Kirim Ringkasan ke WA Owner` berisi total penjualan, laba jasa saldo, kasbon baru/cicilan, kas operasional/setor laci, kerugian basi, kas sistem vs fisik laci, dan selisih.

## 4. Notifikasi Lokal Pagi (Hampir Basi & Stok Menipis) - Tiket 44
- Di `Tab Laporan > Pengaturan`, tambahkan toggle `Pengingat Pagi Otomatis` dengan pilihan jam (default `07:30 WIB`).
- Berjalan 100% offline via local notification scheduler di Android: memeriksa batch FEFO yang kedaluwarsa `<= 3 hari` (`Hampir Basi`) serta produk dengan `stok <= batas minimum`.
- Mengetuk notifikasi langsung membuka `Toko > Produk` dengan chip filter `Hampir Basi` atau `Daftar Belanja Stok`.

## 5. Backup Lokal Terenkripsi, Pemulihan Instan & Opsi Kirim ke WA - Tiket 45
- Di `Tab Laporan > Pengaturan` (khusus peran `Owner` jika Tiket 40 aktif), tambahkan bagian `Backup & Pulihkan Data`.
- **Buat Backup Lokal**: mengekspor snapshot database SQLite (Drift) beserta metadata ke file terenkripsi (`.posbackup` / `.zip` ber-password/PIN) di penyimpanan perangkat dengan nama bertanggal (`POS-Syifa_Backup_YYYYMMDD_HHMM.zip`).
- **Opsi Kirim ke WhatsApp Setelah Backup**: tepat setelah file backup berhasil dibuat, tampilkan sheet konfirmasi dengan tombol langsung **`Kirim File Backup ke WhatsApp`** (membuka share sheet Android / WhatsApp dengan file backup terlampir agar Owner bisa langsung mengirimnya ke chat pribadi atau nomor cadangan) dan tombol `Simpan di HP Saja`.
- **Pulihkan Data (*Restore*)**: memilih file backup lokal/dari WA, memverifikasi password/PIN & integritas skema, lalu memulihkan database dengan backup pengaman otomatis sebelum menimpa data lama.
