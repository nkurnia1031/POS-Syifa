# POS-Syifa

Aplikasi Point of Sale Android offline-first untuk toko serba ada (sembako, sayuran & ikan, bumbu, jajanan eceran) dan layanan jasa saldo digital milik Syifa Poetri Banjar.

## Language

### Transaksi & Produk

**Kasir Toko**:
Alur penjualan barang fisik yang menggabungkan **Produk Katalog** (ber-barcode maupun tanpa barcode, termasuk satuan curah/pecahan) dan **Produk Nominal Bebas** dalam satu keranjang transaksi, dengan dukungan **Diskon Transaksi**.
_Avoid_: POS utama, menu penjualan, transaksi umum

**Produk Katalog**:
Barang dagangan yang terdaftar di katalog toko (baik sembako/jajanan ber-barcode maupun sayuran, ikan, dan bumbu tanpa barcode) lengkap dengan foto produk, kategori, satuan (`pcs`, `kg`, `ikat`, `bungkus`, `liter`), harga jual, harga modal (HPP), serta opsi pelacakan **Batch Stok Kadaluarsa**.
_Avoid_: Item SKU, barang tetap, barang stok

**Produk Nominal Bebas**:
Jalan pintas pencatatan barang dadakan yang belum terdaftar di **Produk Katalog** dengan mengetik nominal rupiah langsung saat transaksi, tanpa pelacakan stok.
_Avoid_: Open price, item manual, barang curah

**Batch Stok Kadaluarsa**:
Unit pencatatan stok masuk (belanja stok) untuk **Produk Katalog** yang mengikat jumlah stok dengan tanggal kadaluarsa tertentu. Pengurangan stok saat penjualan mengikuti urutan FEFO (batch dengan tanggal kadaluarsa terdekat berkurang lebih dulu).
_Avoid_: Stok flat, jumlah stok tunggal, inventory lot

**Qty Pecahan**:
Jumlah pembelian non-bulat pada **Produk Katalog** bersatuan berat atau curah (baik lewat preset `1/4 kg`, `1/2 kg`, `3/4 kg`, `1 kg` maupun ketik angka desimal bebas seperti `0,35 kg` atau `1,5 kg`) yang menghitung subtotal secara proporsional terhadap tarif per satuan dan memotong **Batch Stok Kadaluarsa** sebesar pecahan tersebut.
_Avoid_: Berat manual, timbangan kasar, qty custom

**Diskon Transaksi**:
Potongan nominal rupiah opsional yang diterapkan pada total keranjang **Kasir Toko** sebelum menghitung pembayaran Tunai, Transfer, atau **Kasbon**.
_Avoid_: Promo, voucher, potongan harga umum

**Jasa Saldo**:
Alur transaksi layanan keuangan digital (seperti top-up DANA, tarik tunai, dan transfer) yang terpisah dari **Kasir Toko**, terdiri dari nominal pokok dan biaya admin sebagai laba.
_Avoid_: PPOB, transaksi DANA, penjualan saldo

**Riwayat Transaksi Hari Ini**:
Daftar transaksi aktif hari berjalan yang tampil langsung di masing-masing menu (**Kasir Toko**, **Jasa Saldo**, **Kasbon**, dan **Laporan Harian**) lengkap dengan status sinkronisasi (`Tersinkron` atau `Tersimpan Lokal`), asal perangkat (`HP 1`/`HP 2`), dan akses cepat pratinjau/cetak struk 58mm.
_Avoid_: Log penjualan, daftar history, catatan transaksi

### Keuangan & Kas

**Kas Tunai**:
Uang fisik yang berada di laci kasir toko; bertambah dari penjualan tunai, cicilan **Kasbon** tunai, top-up pelanggan, dan **Kas Masuk / Keluar** (masuk), serta berkurang saat pelanggan melakukan tarik tunai atau pencatatan pengeluaran laci.
_Avoid_: Uang laci, cash, dompet tunai

**Kas Masuk / Keluar**:
Pencatatan mutasi uang laci di luar penjualan (seperti pengeluaran operasional kantong plastik/es batu, belanja stok tunai, atau setor/tarik modal) agar saldo **Kas Tunai** sistem selalu cocok dengan fisik laci.
_Avoid_: Biaya lain, kas manual, pengeluaran umum

**Tutup Kas**:
Proses rekonsiliasi akhir hari dengan menginput jumlah uang tunai fisik di laci untuk membandingkannya secara otomatis terhadap saldo **Kas Tunai** sistem (menghasilkan status Cocok atau Selisih `+/-`) serta mencetak rekap struk 58mm.
_Avoid_: Closing shift, laporan malam, cek laci

**Saldo Digital**:
Dana elektronik yang tersimpan di akun dompet digital atau rekening (seperti DANA/bank) yang dipakai untuk melayani **Jasa Saldo**; berkurang saat top-up pelanggan dan bertambah saat tarik tunai.
_Avoid_: Saldo DANA, e-wallet, saldo aplikasi

**Sumber Saldo**:
Akun dompet digital atau rekening bank spesifik (seperti DANA, BRI, OVO) yang dikelola **Pemilik** (dapat diakses dari sub-tab `Sumber Saldo` maupun tombol pintas `Kelola Sumber` di tab **Jasa Saldo**).
_Avoid_: Dompet, akun bank, channel

**Kasbon**:
Transaksi **Kasir Toko** atau **Jasa Saldo** yang pembayarannya ditangguhkan oleh **Pelanggan** sebagai piutang toko, terhubung ke detail transaksi asalnya, dan dapat dilunasi sebagian atau penuh di kemudian hari.
_Avoid_: Hutang, piutang, bon, kredit

**Pelanggan**:
Orang yang dicatat nama dan nomor kontaknya (opsional) untuk melacak riwayat, detail transaksi asal, pengingat tagihan WhatsApp, dan pelunasan **Kasbon**.
_Avoid_: Pembeli, customer, member

### Peran & Sinkronisasi

**Pemilik**:
Akun administrator dengan akses penuh untuk mengelola katalog produk, **Batch Stok Kadaluarsa**, harga, melihat laporan laba, melakukan **Tutup Kas**, dan memantau seluruh perangkat.
_Avoid_: Admin, owner, superuser

**Kasir**:
Akun operasional di perangkat HP yang hanya dapat mencatat transaksi **Kasir Toko** serta **Jasa Saldo** dan melihat riwayat transaksinya sendiri.
_Avoid_: Staff, pegawai, operator
