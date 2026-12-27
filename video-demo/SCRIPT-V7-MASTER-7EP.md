# Master Script Video Demo POS-Syifa (Seri Lengkap 7 Episode · 33 Layar Hybrid 08+05)

Standar Produksi:
- **Format**: Vertikal `1080x1920` (9:16), `60fps` H.264, `AAC 48000Hz` stereo.
- **Audio**: VO ramah santai (`voice: Leda`, `id-ID`, `<short pause>` antar adegan) + `bgm_lofi_pop.wav` auto-ducking + UI SFX (`whoosh`, `pop`, `key_tap`, `beep_scan`, `cha_ching`).
- **Animasi Tween UI (Terkunci)**:
  1. *Tactile Button Press*: tombol turun `translate(2px, 2px)` + shadow `0px` lalu pantul *spring* (`cubic-bezier(0.34, 1.56, 0.64, 1)`).
  2. *Sliding Tab & Directional Push*: indikator tab meluncur, layar induk mengecil tipis `scale(0.95)` + layar anak masuk dari kanan (`320ms`).
  3. *Spring Bottom Sheet + Staggered Content*: modal naik dengan pantulan ringan + blok konten muncul beruntun (`40ms`).
  4. *Micro-Interactions*: Rolling Number Counter, Animated Progress Bar & Chart, Keypad/PIN Typing (`key_tap`), Thermal Paper Roll-Out (Struk & Label 58mm), serta *Tactile Touch Ring + Tap Ripple*.
- **Larangan Teks UI & VO**: `0` kata `"FEFO"`, `0` kata `"kulakan"` (gunakan `Belanja Stok` / `Restok`), `0` `"Nominal Bebas"`, `0` `"Simulasi"`, `0` em-dash (`—`).

## Buku Besar Konsistensi Angka Lintas-Episode (Ep 1 s.d. Ep 7)
- **Kangkung Segar**: Ep 2 tambah `+15 ikat` -> Ep 3 terjual `-1 ikat` -> Ep 4 Opname `14 ikat` (Cocok `0`).
- **Minyak Goreng 1L**: awal `6 L` -> Ep 2 Belanja Stok eceran `+18 L` (Rp15.800/L, Dana Pribadi `Rp284.400`) = `24 L` -> Ep 3 terjual `-1 L` = `23 L`.
- **Indomie Goreng**: awal `12 pcs` -> Ep 2 Belanja Stok Multi-Satuan `2 Dus` (`Rp232.000`, konversi `+80 pcs`, modal `Rp2.900/pcs`) = `92 pcs` -> Ep 3 terjual `-2 pcs` = `90 pcs`.
- **Bawang Merah**: awal `5.25 kg` (modal `Rp32.000`, jual `Rp40.000`) -> Ep 3 terjual `-0.25 kg` (`Rp10.000`) = `5.0 kg` -> Ep 4 Catat Basi `-0.5 kg` (rugi `-Rp16.000`) = `4.5 kg` -> Ep 4 Opname fisik `4.2 kg` (selisih `-0.3 kg`, susut `-Rp9.600`, masuk Log Audit).
- **Nota #SYF001 (Ep 3)**: Beras `68rb` + Minyak `18rb` + Indomie x2 `7rb` + Kangkung `5rb` + Bawang 1/4 kg `10rb` = Subtotal `Rp108.000` - Diskon `Rp3.000` = **Total `Rp105.000`** (Tunai `Rp150.000`, Kembali `Rp45.000`).
- **Jasa Saldo (Ep 5)**: DANA awal `Rp1.500.000`, BRI awal `Rp2.000.000`. Top-Up DANA `Rp50rb` (+admin `Rp2rb`, Kas `+Rp52rb`, DANA `Rp1.450.000`) -> Tarik Tunai DANA `Rp100rb` (+admin `Rp3rb`, Kas `-Rp97rb`, DANA `Rp1.550.000`) -> Transfer Internal BRI ke DANA `Rp500rb` + biaya bank `Rp2.500` -> **BRI `Rp1.497.500`**, **DANA `Rp2.050.000`**, Omzet `Rp0`, Laba Bersih Jasa `Rp2.500`.
- **Kasbon Hybrid (Ep 6)**: Bu Sari `Rp185.000 / Rp200.000` (`92%`, 16 hari) + Pak Hendra `Rp60.000 / Rp150.000` (9 hari) = Total `Rp245.000` -> Cicil tunai Bu Sari `Rp85.000` -> Sisa Bu Sari `Rp100.000` (`50%`), Total Kasbon `Rp160.000`, Kas Laci `+Rp85.000`.
- **Tutup Kas (Ep 7)**: Modal laci awal `Rp620.000` + Toko `Rp105.000` + Jasa `-Rp45.000` + Cicil `Rp85.000` = Kas Sistem **`Rp765.000`** -> Kas Ops & Setor Laci (`-Rp200.000` setor + `-Rp15.000` plastik = `-Rp215.000`) -> Fisik Laci **`Rp550.000`**, Selisih **`Rp0 (Cocok)`**.

---

## Episode 1: Buka Toko, Notifikasi Pagi, Pengaturan & Manajemen Pengguna (~58 dtk)
**Cakupan Layar**: `33`, `31`, `32`
**Scene 1 (0-14s | Layar 33 - Notifikasi Pagi 07:30 WIB)**:
- *Visual & Tween*: Banner notifikasi lokal meluncur turun dari atas layar (`spring`) bertuliskan pengingat pagi `07:30 WIB`: 2 barang hampir kedaluwarsa & 3 stok menipis. Touch ring mengetuk notifikasi, masuk ke layar Notifikasi & Backup (`33`).
- *VO*: "Pagi di Toko Syifa dimulai lebih tenang. Jam tujuh tiga puluh, aplikasi otomatis kasih pengingat offline barang mana yang mendekati kedaluwarsa dan stok mana yang mulai menipis, bahkan sebelum toko buka."

**Scene 2 (14-36s | Layar 31 - Laporan > Atur: Profil Kasir, Device & Printer)**:
- *Visual & Tween*: Touch ring mengetuk `‹` kembali ke `Laporan > Atur (31)`. Terlihat 5 sub-tab Laporan konsisten (`Ringkasan | Rekap | Audit | Tutup Kas | Atur`). Highlight pada akun aktif `Syifa (Owner)`, identitas `HP 1 Utama`, dan status `RPP02N Thermal 58mm Terhubung`.
- *VO*: "Dari menu Pengaturan di tab Laporan, semua kontrol utama berkumpul rapi. Kasir aktif Syifa di HP satu utama langsung terkunci buat jejak transaksi, dan printer struk lima puluh delapan milimeter sudah tersambung lewat Bluetooth."

**Scene 3 (36-58s | Layar 32 - Menu Manajemen Pengguna & PIN Owner)**:
- *Visual & Tween*: Touch ring menekan tombol baris timbul `Manajemen Pengguna & PIN Owner ›` (efek tekan 2px + push layar kanan). Tampil kartu `Syifa (Owner)` akses penuh dan `Kasir 2 (Siti)` dengan batas kunci: Batal Nota, Ubah Harga, dan Laba Bersih butuh PIN Owner.
- *VO*: "Kalau toko dijaga karyawan, tinggal buka Manajemen Pengguna. Akun pemilik punya akses penuh, sementara kasir shift sore otomatis dibatasi. Aksi sensitif seperti membatalkan nota atau mengubah harga wajib izin PIN pemilik, jadi pembukuan tetap aman."

---

## Episode 2: Produk, Label 58mm, Riwayat Harga & Belanja Stok (~76 dtk)
**Cakupan Layar**: `09`, `15`, `10`, `12`, `11`, `13`, `14`
**Scene 1 (0-18s | Layar 09 -> 15: Toko > Produk & Tambah Kangkung)**:
- *Visual & Tween*: Touch ring klik sub-tab `Produk (09)`, tes toggle `Grid` -> `List` -> `Grid` (transisi layout mulus), klik filter `Hampir Basi (2)`, lalu tekan `+ Tambah Produk Baru` -> push ke Layar `15`. Input `Kangkung Segar`, modal `Rp3.000`, jual `Rp5.000`, stok awal `+15 ikat`, tanggal kedaluwarsa `29 Des 2026`. Simpan -> kartu Kangkung muncul dengan *card pop*.
- *VO*: "Sekarang kita cek inventaris di tab Toko, sub-tab Produk. Tampilannya bisa diganti grid atau daftar, dan barang yang mendekati kedaluwarsa langsung kelihatan. Tambah sayur baru seperti Kangkung lima belas ikat cukup isi harga dan tanggal kedaluwarsanya, langsung siap dijual."

**Scene 2 (18-38s | Layar 10 -> 12 -> 11: Detail Produk, Label 58mm & Riwayat Harga)**:
- *Visual & Tween*: Tap kartu `Bawang Merah` -> push ke `Detail Produk (10)`. Sorot perbedaan info read-only (`Margin +25%`, `Curah: Preset + Desimal`) vs tombol timbul `Cetak Label 58mm` dan `Riwayat Harga ›`. Klik `Cetak Label 58mm (12)` -> animasi **Thermal Paper Roll-Out** menampilkan label harga + barcode internal Code-128. Lalu klik `Riwayat Harga › (11)` melihat kronologi kenaikan `Rp38.000 -> Rp40.000`.
- *VO*: "Di Detail Produk, info margin dan mode curah tampil bersih, sementara tombol aksinya langsung terasa bisa diklik. Buat sayur atau curah tanpa barcode pabrik, tinggal cetak label harga dan barcode internal lima puluh delapan milimeter. Riwayat perubahan harga modal dan jual juga tercatat rapi."

**Scene 3 (38-56s | Layar 13: Belanja Stok Biasa / Eceran)**:
- *Visual & Tween*: Dari Detail `Minyak Goreng 1L`, tekan `+ Tambah Stok` -> spring bottom sheet Layar `13`. Mode aktif `Satuan Eceran (L)`. Isi `+18 Liter`, modal `Rp15.800/L`, total belanja stok `Rp284.400`, sumber dana `Dana Pribadi (Default)` agar tidak mengganggu kas laci. Simpan -> angka stok bergulir `6 L -> 24 L`.
- *VO*: "Waktu belanja stok eceran seperti Minyak Goreng delapan belas liter, tinggal buka Tambah Stok. Pilih sumber Dana Pribadi sebagai bawaan supaya uang laci kasir tidak ikut terpotong, lalu stok langsung bertambah dari enam jadi dua puluh empat liter."

**Scene 4 (56-76s | Layar 13 -> 14: Multi-Satuan Belanja Stok Dus ke Eceran)**:
- *Visual & Tween*: Di Form Tambah Stok `Indomie Goreng` (`13`), touch ring menekan tombol timbul `Satuan Beli (Dus) ›` -> transisi ke mode Multi-Satuan (`14`). Ketik `2 Dus`, total beli `Rp232.000`. Kartu `Konversi Otomatis` menyala: `+80 pcs`, modal baru `Rp2.900 / pcs` (rolling counter). Simpan -> stok Indomie naik `12 -> 92 pcs`.
- *VO*: "Kalau belanjanya dalam dus atau karung, cukup tekan tombol Satuan Beli. Masukkan dua dus Indomie dua ratus tiga puluh dua ribu, sistem langsung mengonversi otomatis jadi delapan puluh bungkus dengan harga modal dua ribu sembilan ratus per bungkus. Praktis tanpa hitung kalkulator lagi."

---

## Episode 3: Kasir Cepat, Curah Desimal, Tahan Nota, Struk & PIN Batal (~80 dtk)
**Cakupan Layar**: `01`, `02`, `03`, `04`, `05`, `06`, `07`, `08`, `32`
**Scene 1 (0-18s | Layar 01 -> 02: Scan Barcode)**:
- *Visual & Tween*: Di `Toko > Katalog (01)`, tekan `SCAN` di Thumb Dock -> buka `Kamera Barcode (02)`. Garis laser memindai `Beras 5 kg` (`beep_scan`) & `Minyak 1L` (`beep_scan`), angka total di kartu bawah bergulir `Rp68.000 -> Rp86.000`. Selesai Scan -> kembali ke Katalog.
- *VO*: "Saat melayani pembeli, tombol Scan di bagian bawah langsung membuka kamera. Arahkan ke barcode Beras dan Minyak, bunyi bip, barang otomatis masuk keranjang dan totalnya langsung terhitung."

**Scene 2 (18-36s | Layar 03: Barang Curah Preset + Custom Desimal)**:
- *Visual & Tween*: Tap kartu `Bawang Merah (Curah)` -> spring bottom sheet `Timbangan Barang Curah (03)`. Tunjukkan preset cepat `1/4 kg`, `1/2 kg`, `1 kg`. Touch ring mengetuk kolom custom desimal, mengetik `0.35` (`key_tap` x4) -> harga langsung hitung otomatis `Rp14.000`. Lalu pembeli minta `1/4 kg` (`Rp10.000`) -> klik `Tambah ke Keranjang`.
- *VO*: "Untuk barang curah seperti Bawang Merah, ada tombol timbangan cepat seperempat, setengah, atau satu kilo. Kalau beratnya tanggung, cukup ketik angka desimal misalnya nol koma tiga lima kilo, harganya terhitung otomatis sesuai katalog tanpa merusak harga satuan."

**Scene 3 (36-50s | Layar 04: Tahan Nota)**:
- *Visual & Tween*: Di keranjang Layar `01`, klik tombol timbul `Tahan` -> modal `Daftar Nota Tertahan (04)` naik, menampilkan `Ibu Baju Biru (Rp42.000)` dengan badge `Belum Potong Stok`. Lalu klik `Lanjutkan ke Kasir` pada antrean berikutnya.
- *VO*: "Pembeli masih ambil barang tambahan? Klik Tahan Nota. Keranjangnya disimpan sementara tanpa memotong stok, jadi kasir bisa langsung melayani pembeli di belakangnya tanpa antrean macet."

**Scene 4 (50-68s | Layar 05 -> 06 -> 07: Checkout Diskon, Struk 58mm & Struk WA)**:
- *Visual & Tween*: Klik `Bayar Rp108.000` -> modal `Checkout (05)`. Ketik Diskon tawar-menawar `Rp3.000` (`key_tap`) -> Total Bayar bergulir `Rp108.000 -> Rp105.000`. Pilih `Tunai`, klik `Rp150rb` -> Kembalian `Rp45.000`. Klik `Bayar & Pratinjau Struk` (`cha_ching`) -> **Thermal Paper Roll-Out** Struk 58mm (`06`). Klik `Kirim WA` -> modal `Struk Digital WA (07)` siap kirim.
- *VO*: "Kalau ada tawar-menawar, potongan masuk rapi ke kolom Diskon tiga ribu, total jadi seratus lima ribu. Begitu dibayar, pratinjau struk lima puluh delapan milimeter langsung muncul untuk dicetak, atau tekan Kirim WA kalau pembeli mau struk digital."

**Scene 5 (68-80s | Layar 08 -> 32: Riwayat & Otorisasi PIN Owner saat Batal)**:
- *Visual & Tween*: Klik sub-tab `Riwayat (08)`, tampil `Nota #SYF001`. Simulasi Kasir 2 klik tombol merah `Batalkan` -> modal `Otorisasi PIN Owner (32)` langsung muncul. 6 titik PIN terisi satu per satu (`key_tap`).
- *VO*: "Semua transaksi terekam di Riwayat lengkap dengan nama kasir dan perangkatnya. Dan kalau kasir mencoba membatalkan nota, sistem langsung meminta PIN pemilik dulu supaya tidak ada celah kecurangan."

---

## Episode 4: Kontrol Stok Harian, Catat Basi, Stok Opname & Daftar Belanja WA (~60 dtk)
**Cakupan Layar**: `09`, `16`, `10`, `17`, `18`
**Scene 1 (0-20s | Layar 09 -> 16 -> 10: Catat Basi & Cek Jejak Produk)**:
- *Visual & Tween*: Di `Toko > Produk (09)`, klik `Catat Basi` -> modal `16`. Pilih `Bawang Merah`, qty `0.5 kg`, alasan `Layu` -> kotak kerugian menyala `-Rp16.000`. Simpan -> buka `Detail Produk (10)`, baris `Buang Basi -0.50 kg (Rugi Rp16.000)` muncul dengan *card pop*, stok Bawang Merah turun `5.0 -> 4.5 kg`.
- *VO*: "Sayur atau bumbu ada yang layu? Jangan dibiarkan jadi stok hantu. Catat lewat tombol Catat Basi, masukkan setengah kilo Bawang Merah. Stok langsung terpotong jadi empat koma lima kilo dan kerugian modal enam belas ribu otomatis tercatat di riwayat produk."

**Scene 2 (20-40s | Layar 09 -> 17: Stok Opname Cepat)**:
- *Visual & Tween*: Kembali ke `Produk (09)`, klik tombol atas `Stok Opname ›` -> push ke Layar `17`. Filter `Sayuran`. `Kangkung` cocok (`14 ikat`), `Bawang Merah` sistem `4.5 kg` diisi fisik `4.2 kg` (`key_tap`) -> badge selisih `-0.3 kg` (`-Rp9.600 susut timbangan`) menyala. Klik `Simpan Opname ke Log Audit`.
- *VO*: "Untuk cek fisik berkala, buka Stok Opname langsung dari layar Produk. Masukkan berat timbangan asli Bawang Merah empat koma dua kilo. Selisih susut nol koma tiga kilo langsung dihitung dan masuk otomatis ke Log Audit."

**Scene 3 (40-60s | Layar 09 -> 18: Daftar Belanja Stok Otomatis + WA)**:
- *Visual & Tween*: Dari `Produk (09)`, klik `Daftar Belanja (3) ›` -> push ke Layar `18`. Kartu estimasi modal menyala `Rp1.120.000` (Beras 5 kg Top 1, Minyak 1L 2 dus, Telur Ayam 5 kg). Centang item -> klik `Kirim Daftar ke WhatsApp`.
- *VO*: "Mau belanja ke pasar atau agen? Buka Daftar Belanja di layar yang sama. Sistem sudah menggabungkan stok yang menipis dan barang paling laku lengkap dengan perkiraan dananya. Tinggal centang lalu kirim daftarnya ke WhatsApp."

---

## Episode 5: Jasa Saldo Agen, Kelola Sumber & Transfer Internal (~56 dtk)
**Cakupan Layar**: `19`, `20`, `21`
**Scene 1 (0-18s | Layar 19 -> 20: Dropdown Saldo & Kelola Sumber)**:
- *Visual & Tween*: Klik Top-Tab `Saldo (19)` (sliding indicator biru). Tekan tombol timbul `Kelola` -> modal `Kelola Sumber Saldo (20)` menunjukkan `DANA Rp1.500.000` dan `BRI Rp2.000.000`, serta form tambah sumber baru (`SeaBank / OVO`).
- *VO*: "Untuk usaha top-up dan tarik tunai, pindah ke tab Saldo. Lewat tombol Kelola, pemilik bisa memantau semua rekening agen seperti DANA dan BRI, atau menambahkan rekening baru kapan saja."

**Scene 2 (18-36s | Layar 19: Transaksi Top-Up & Tarik Tunai + Pratinjau Dampak)**:
- *Visual & Tween*: Di Layar `19`, pilih `Top-Up`, dropdown `DANA`, input `Rp50.000`, admin `Rp2.000`. Kartu pratinjau dampak langsung bergulir: `Kas Tunai +Rp52.000`, `Saldo DANA -Rp50.000`. Simpan (`cha_ching`), lalu tampilkan sekilas `Tarik Tunai Rp100.000 + admin Rp3.000` -> Saldo DANA kini `Rp1.550.000`.
- *VO*: "Saat melayani top-up DANA lima puluh ribu plus admin dua ribu, aplikasi langsung menunjukkan dampaknya ke uang laci dan saldo DANA sebelum disimpan. Begitu juga saat tarik tunai, kas dan saldo selalu sinkron."

**Scene 3 (36-56s | Layar 19 -> 21: Transfer Internal & Biaya Admin Bank)**:
- *Visual & Tween*: Klik tombol timbul `Transfer ›` di kanan atas Layar `19` -> push ke `Transfer Internal Agen (21)`. Pilih `BRI -> DANA`, nominal `Rp500.000`, biaya admin bank `Rp2.500 (BI-Fast)`. Pratinjau bergulir: `BRI Rp1.497.500`, `DANA Rp2.050.000`, `Dampak Omzet: Rp0 (Mutasi Internal)`. Simpan.
- *VO*: "Nah, kalau saldo DANA mulai tipis dan harus diisi dari BRI, gunakan fitur Transfer Internal. Pindah lima ratus ribu dengan biaya bank dua ribu lima ratus, saldo kedua rekening langsung akurat, biaya bank tercatat, dan tidak salah hitung jadi omzet."

---

## Episode 6: Kasbon Hybrid, Filter Umur Piutang, Plafon, WA & Cicil (~52 dtk)
**Cakupan Layar**: `22`, `23`
**Scene 1 (0-24s | Layar 22: Kasbon Hybrid Tanpa Sub-Menu)**:
- *Visual & Tween*: Klik Top-Tab `Kasbon (22)` (sliding indicator amber). Tampil total piutang `Rp245.000` + bar quick filter (`Semua 5 | > 7 Hari 2 | > 14 Hari 1 | Toko | Jasa`) + pagination `Hal 1 / 2`. Touch ring klik filter `> 14 Hari (1)` -> kartu `Bu Sari` tersaring dengan badge merah `16 hari` dan progress bar plafon penuh `92%` (`Rp185rb / Rp200rb`).
- *VO*: "Di tab Kasbon, semua kontrol piutang digabung dalam satu layar tanpa perlu buka sub-menu lagi. Cukup ketuk filter lebih dari empat belas hari, langsung terlihat piutang Bu Sari yang sudah enam belas hari dan hampir menyentuh batas plafon dua ratus ribu."

**Scene 2 (24-52s | Layar 22 -> 23 -> 22: Tagih WA & Catat Cicilan)**:
- *Visual & Tween*: Tap kartu `Bu Sari` -> spring modal `Detail Pelanggan (23)` menampilkan rincian gabungan `Toko Rp133.000` + `Jasa DANA Rp52.000`. Klik `Kirim Pengingat WhatsApp` (toast terkirim), lalu ketik cicilan tunai `Rp85.000` -> sisa bergulir `Rp100.000`. Klik `Simpan Cicilan Tunai` (`cha_ching`) -> kembali ke `22`, **Animated Progress Bar** Bu Sari menyusut halus dari `92%` merah menjadi `50%` amber, Total Kasbon bergulir `Rp245.000 -> Rp160.000`.
- *VO*: "Ketuk namanya untuk melihat rincian gabungan belanja toko dan jasa saldo. Bisa langsung kirim pengingat sopan ke WhatsApp, lalu saat Bu Sari mencicil tunai delapan puluh lima ribu, sisa piutang langsung turun ke seratus ribu dan batas plafonnya kembali aman."

---

## Episode 7: Tutup Hari, Laporan Grafis, Audit, Kas Operasional, Ekspor & Backup WA (~78 dtk)
**Cakupan Layar**: `24`, `25`, `26`, `27`, `28`, `29`, `30`, `33`
**Scene 1 (0-18s | Layar 24 -> 25: Laporan Ringkasan & Drill-Down Top 5)**:
- *Visual & Tween*: Klik Top-Tab `Laporan (24)`. Batang grafik omzet 7 hari tumbuh beruntun dari bawah (*stagger*). Kartu `Kerugian Basi -Rp16.000` dan `Laba Bersih Rp199.000` tampil kontras. Tap kartu `PALING LAKU Top 5 ›` -> push ke `Peringkat Performa Produk (25)`.
- *VO*: "Menjelang tutup toko, buka tab Laporan. Grafik omzet tujuh hari, rugi barang basi, dan laba bersih langsung terbaca jelas. Ketuk kartu Paling Laku atau Kurang Laku untuk melihat daftar lima produk teratas sebagai panduan belanja."

**Scene 2 (18-34s | Layar 26 -> 27: Rekap Kasir/HP & Log Audit)**:
- *Visual & Tween*: Klik sub-tab `Rekap (26)` -> filter `HP 1` / `HP 2` memperlihatkan siapa penginput tiap transaksi. Klik sub-tab `Audit (27)` -> jejak kronologis Ubah Harga, Auto-Sync Cloud, Catat Basi, dan Stok Opname tersusun rapi.
- *VO*: "Di sub-tab Rekap, setiap transaksi jelas tercatat dari kasir dan HP mana. Sementara di sub-tab Audit, seluruh kejadian penting mulai dari ubah harga, stok opname, sampai auto-sync ke cloud tersimpan utuh."

**Scene 3 (34-56s | Layar 28 -> 29 -> 28: Tutup Kas + Kas Operasional & Setor Laci)**:
- *Visual & Tween*: Klik sub-tab `Tutup Kas (28)`. Kas Sistem awal `Rp765.000`. Klik tombol timbul `+ Kas Ops / Setor ›` -> push ke Layar `29`. Catat `Setor Laci ke Owner -Rp200.000` dan `Plastik Kresek -Rp15.000`. Simpan -> kembali ke `28`, Kas Sistem bergulir `Rp765.000 -> Rp550.000`, cocok dengan Hitung Fisik Laci `Rp550.000`, badge hijau `Selisih Rp0 (Cocok)` menyala (`cha_ching`).
- *VO*: "Saat Tutup Kas, ada uang laci yang disetor ke pemilik dua ratus ribu dan beli plastik lima belas ribu? Catat lewat tombol Kas Operasional dan Setor Laci. Saldo sistem otomatis menyesuaikan jadi lima ratus lima puluh ribu, cocok dengan uang fisik tanpa selisih."

**Scene 4 (56-78s | Layar 30 -> 33: Ekspor Excel/PDF, Ringkasan WA & Backup Terenkripsi + WA)**:
- *Visual & Tween*: Dari `Tutup Kas (28)`, klik `Ringkasan WA ›` -> Layar `30` (tombol `Ekspor Excel .xlsx`, `Ekspor PDF`, dan `Kirim Ringkasan ke WA Owner`). Lalu klik sub-tab `Atur` -> `Notifikasi & Backup (33)`: progress bar `Backup Terenkripsi` selesai (`1.4 MB`), tombol besar `Kirim File Backup ke WhatsApp` ditekan (`pop`). Closing card POS-Syifa.
- *VO*: "Terakhir, pembukuan bisa diekspor ke Excel atau PDF secara offline dan ringkasan tutup kas langsung dikirim ke WhatsApp pemilik. Tutup hari dengan Backup Terenkripsi yang bisa langsung dikirim ke WhatsApp juga. Data Toko Syifa aman, rapi, dan selalu siap untuk besok."
