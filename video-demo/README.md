# POS-Syifa V2 Video Tutorial Series (Hyperframes 1:1 Flutter Parity)

Seri 5 video tutorial vertikal (`9:16`, `1080x1920`, `60fps` H.264 + AAC 48kHz stereo, `-movflags +faststart`) yang dibangun deterministik menggunakan HTML5/CSS3/JS Hyperframes Engine + Headless Chromium CDP + FFmpeg agar mencerminkan 1:1 tampilan aplikasi Flutter POS-Syifa V2 (Warm-Market Shop Ledger).

## Daftar 5 Video V2 (`output/`)

1. `POS-Syifa_V2_Part1_Katalog_Stok_FEFO.mp4` (`~76s`): Splash ke Beranda, Kelola Produk, tambah produk ber-barcode via kamera (`Kopi Kapal Api 8991002101012`), produk tanpa barcode satuan pecahan + kadaluarsa (`Bawang Merah 5 kg`, badge Amber `Segera Exp`), dan Tambah Stok Batch FEFO (`Minyak Goreng 1L +18 liter`).
2. `POS-Syifa_V2_Part2_Kasir_Toko_Pecahan.mp4` (`~77s`): Kasir Toko Tunai `Rp108.000` (`Beras 5kg`, `Minyak 1L`, `Indomie x2`, `Bawang Merah 1/4 kg` via `FractionalQtySheet`, `Kangkung 1 ikat`), komponen Checkout lengkap (`Diskon Rp0`, `Tunai`/`Transfer`/`Kasbon`), bayar `Rp150.000`, kembalian `Rp42.000` (`Omzet Rp108.000`, `Kas Tunai Rp608.000`).
3. `POS-Syifa_V2_Part3_Jasa_Saldo.mp4` (`~78s`): Jasa Saldo Top-Up DANA `Rp50.000 + Admin Rp2.000` (Tunai -> `Kas Rp660.000`, `DANA Rp1.450.000`, `Laba Rp2.000`) dan Tarik Tunai DANA `Rp100.000 + Admin Rp3.000` (`Kas Rp563.000`, `DANA Rp1.550.000`, `Laba Rp5.000`).
4. `POS-Syifa_V2_Part4_Kasbon_Diskon_Callback.mp4` (`~78s`): Kasbon pelanggan `Bu Sari` dari Kasir Toko (`Ikan Lele 1 kg Rp28.000` + `Minyak 1L Rp18.000` - `Diskon Rp1.000` = `Rp45.000`) dan Jasa Saldo Top-Up DANA (`Rp50.000 + Rp2.000 = Rp52.000`, Total Kasbon `Rp97.000`), callback `Lihat Detail Transaksi` kedua jenis di Tab Kasbon, dan cicil `Rp47.000` masuk Kas Tunai (`Sisa Rp50.000`, `Kas Tunai Rp610.000`).
5. `POS-Syifa_V2_Part5_Offline_Laporan_Struk58mm.mp4` (`~82s`): Simulasi 2 HP Offline (`HP 1` Sembako `Rp50.000` Tunai, `HP 2` Top-Up BRI `Rp100.000 + Rp5.000` Tunai) -> Online Sync -> Laporan Harian konsisten 100% (`Omzet Rp203.000`, `Laba Jasa Rp12.000`, `Kas Tunai Rp765.000`, `Kasbon Rp50.000`, `Saldo Digital Rp3.400.000`: `DANA Rp1.500.000` + `BRI Rp1.900.000`) -> Pratinjau & Simulasi Cetak Struk Thermal 58mm (`TOKO SYIFA`).

## Cara Rebuild

```bash
cd video-demo
python3 scripts/build_audio.py
python3 scripts/generate_compositions_v2.py
python3 scripts/render_videos.py --previews-only
python3 scripts/render_videos.py --capture-fps 30 --output-fps 60 --concurrency 3
```
