# 13: Katalog Produk Lengkap (Foto, Satuan, Batch Stok Kadaluarsa FEFO & Scan Barcode CRUD)

**What to build:** Melengkapi manajemen **Produk Katalog** secara end-to-end agar mencakup produk ber-barcode (dengan tombol Scan kamera langsung di form tambah/ubah produk yang otomatis mengisi kolom barcode) maupun produk tanpa barcode seperti sayuran, ikan, dan bumbu (`Bawang Merah`, `Kangkung`, `Ikan Lele`). Setiap produk memiliki foto lokal (`imagePath` dengan fallback kategori bersih), kategori, satuan (`pcs`, `kg`, `ikat`, `bungkus`, `liter`), dan pelacakan **Batch Stok Kadaluarsa** (form input stok kulakan meminta jumlah masuk + tanggal kadaluarsa per batch, pengurangan otomatis FEFO, serta badge status netral `>14 hari`, Amber `Segera Exp <=14 hari`, dan Merah `Kadaluarsa`).

**Blocked by:** 12: Redesign Visual `frontend-design` (`DESIGN.md`, `PosTheme` & Shell UI)

**Status:** done

- [x] Skema database dan service mendukung `imagePath`, `unit`, stok desimal (`double`), serta tabel **Batch Stok Kadaluarsa** dengan agregasi stok aktif dan pengurangan FEFO (`schemaVersion => 2`, `ProductStockBatches`, `MasterDataService`, `StoreCheckoutService`, `BarcodeScanService`).
- [x] Form Tambah/Ubah **Produk Katalog** memiliki tombol Scan Barcode (`product-form-scan-barcode`, `BarcodeScannerScreen.pickBarcode`) yang membuka pemindai kamera dan langsung mengisi kode barcode ke kolom input.
- [x] Form **Input Stok Kulakan** (`_RestockBatchSheet`) menampilkan input jumlah stok masuk dan pemilih tanggal kadaluarsa batch secara jelas (plus preset +3/+7/+14/+30/+90 hari), serta menampilkan daftar batch aktif per produk urut kadaluarsa terdekat.
- [x] Kartu **Produk Katalog** di layar **Kasir Toko** dan daftar **Kelola Produk** menampilkan foto produk (`ProductThumbnail` dengan fallback kategori rapi), satuan, total stok desimal, dan badge status kadaluarsa otomatis (`ExpiryStatusBadge`: `>14 hari` netral, `<=14 hari` Amber, lewat Merah).
- [x] Data contoh Toko Syifa diperbarui dengan `imagePath` + folder aset `assets/products/` (fallback kategori bersih sampai foto asli diunggah) dan contoh produk tanpa barcode (`Bawang Merah`, `Kangkung Segar`, `Ikan Lele Segar`) beserta batch kadaluarsanya (`Minyak Goreng 1L` 2 batch FEFO).
- [x] Seam tests (`app_database_seam_test.dart`, `laporan_master_seam_test.dart`, `store_checkout_seam_test.dart`) diperbarui untuk CRUD produk, batch stok kadaluarsa, klasifikasi badge kadaluarsa, dan pengurangan stok FEFO lintas batch + pecahan `0.25 kg`.
