# Storyboard Seri 5 Video Tutorial Hyperframes POS-Syifa V2

Dokumen ini mengunci alur cerita, paritas visual 1:1 Flutter V2 (Warm-Market Shop Ledger), dan rekonsiliasi angka rupiah lintas 5 video tutorial vertikal (`9:16`, `1080x1920`, `60fps`).

## Saldo Awal Lintas Seri (100% Konsisten)

- Kas Tunai: `Rp500.000`
- Saldo DANA: `Rp1.500.000`
- Saldo BRI: `Rp2.000.000`
- Total Saldo Digital: `Rp3.500.000`
- Kasbon Aktif: `Rp0`

## Alur 5 Bagian

1. **Part 1/5: Katalog Produk, Satuan, dan Batch Stok Kadaluarsa FEFO** (`v2_part1_katalog_stok_fefo.html`, `75.96s`)
   - Transisi Splash -> Beranda -> Tab Laporan/Kelola -> Kelola Produk.
   - Tambah produk ber-barcode via kamera (`Kopi Kapal Api`, kode `8991002101012` terisi otomatis).
   - Tambah produk tanpa barcode (`Bawang Merah`, satuan `kg`, harga `Rp40.000/kg`, stok awal `5 kg`, kadaluarsa `+7 hari`, badge Amber `Segera Exp`).
   - Kulakan Tambah Stok Batch FEFO (`Minyak Goreng 1L` `+18 liter` dengan tanggal kadaluarsa baru -> 2 batch terpisah urut FEFO).

2. **Part 2/5: Kasir Toko, Qty Pecahan 1/4 kg, dan Checkout Tunai** (`v2_part2_kasir_toko_pecahan.html`, `76.56s`)
   - Scan `Beras 5kg` (`Rp68.000`), `Minyak 1L` (`Rp18.000`), `Indomie x2` (`Rp7.000`).
   - Cari produk tanpa barcode `Bawang Merah` -> buka `FractionalQtySheet` -> pilih `1/4 kg` (`0,25 kg x Rp40.000 = Rp10.000`), tambah `Kangkung 1 ikat` (`Rp5.000`).
   - Checkout menampilkan `Subtotal Rp108.000`, `Diskon Rp0`, `Total Bayar Rp108.000`, opsi `Tunai`/`Transfer`/`Kasbon`, bayar `Rp150.000`, kembalian `Rp42.000`.
   - Saldo akhir Part 2: Omzet `Rp108.000`, Kas Tunai `Rp608.000`.

3. **Part 3/5: Jasa Saldo Top-Up dan Tarik Tunai** (`v2_part3_jasa_saldo.html`, `77.56s`)
   - Transisi ke Tab Jasa Saldo (aksen `#0369A1`).
   - Top-Up DANA `Rp50.000 + Admin Rp2.000` (Tunai, opsi Kasbon terlihat): Kas Tunai `Rp660.000`, DANA `Rp1.450.000`, Laba Jasa `Rp2.000`.
   - Tarik Tunai DANA `Rp100.000 + Admin Rp3.000`: Kas Tunai `Rp563.000`, DANA `Rp1.550.000`, Laba Jasa `Rp5.000`.

4. **Part 4/5: Kasbon dengan Diskon, Jasa Saldo, Callback Detail, dan Cicil** (`v2_part4_kasbon_diskon_callback.html`, `77.52s`)
   - Kasir Toko Kasbon `Bu Sari`: `Ikan Lele 1 kg Rp28.000` + `Minyak 1L Rp18.000` = `Rp46.000` - `Diskon Rp1.000` = `Rp45.000`.
   - Jasa Saldo Kasbon `Bu Sari`: Top-Up DANA `Rp50.000 + Rp2.000 = Rp52.000` (DANA `Rp1.500.000`, Laba `Rp7.000`, Total Kasbon `Rp97.000`).
   - Tab Kasbon -> pilih `Bu Sari` -> callback `Lihat Detail Transaksi` untuk Kasir Toko dan Jasa Saldo -> Bayar Cicil `Rp47.000` masuk Kas Tunai.
   - Saldo akhir Part 4: Sisa Kasbon `Rp50.000`, Kas Tunai `Rp610.000`.

5. **Part 5/5: Offline-First 2 HP, Laporan Harian, dan Struk Thermal 58mm** (`v2_part5_offline_laporan_struk58mm.html`, `81.99s`)
   - 2 HP Offline: `HP 1` Sembako `Rp50.000` (Tunai), `HP 2` Top-Up BRI `Rp100.000 + Rp5.000` (Tunai) -> koneksi pulih -> sinkronisasi otomatis.
   - Laporan Harian 100% cocok: Omzet `Rp203.000`, Laba Jasa `Rp12.000`, Kas Tunai `Rp765.000`, Kasbon `Rp50.000`, Saldo Digital `Rp3.400.000` (`DANA Rp1.500.000` + `BRI Rp1.900.000`).
   - Pratinjau kertas thermal 58mm (`TOKO SYIFA`) dan simulasi cetak struk Bluetooth (Mode Simulasi).
