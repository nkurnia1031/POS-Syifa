# 17: Standar Modal Live-Backdrop, Pengaturan Toko/Printer & Pratinjau Struk 58mm Operasional

**What to build:** Menambahkan tabel dan pengaturan profil toko serta printer Bluetooth default (`Pengaturan Toko & Printer`: Nama Toko, Alamat/No. HP struk, catatan kaki struk, printer thermal 58mm default), menerapkan standar proporsi modal bottom sheet (85% untuk form panjang, 55-60% untuk sheet ringkas) dengan layar induk selalu tampil hidup di balik scrim lembut, serta memperbarui `Pratinjau Struk 58mm` agar bebas kata "Simulasi" dengan panel status `Printer Thermal Bluetooth`, tombol utama `Cetak Struk Bluetooth (58mm)`, dan tombol sekunder `Bagikan ke WhatsApp`.

**Blocked by:** None (can start immediately)

**Status:** done

- [x] Tabel & layanan `StoreSettings` menyimpan dan memuat Nama Toko, Alamat/HP, footer struk, serta nama printer Bluetooth default (`RPP02N Thermal 58mm`) secara persisten di SQLite.
- [x] Ikon `Pengaturan Toko` tersedia di pojok kanan atas `Laporan/Kelola` dan langsung memengaruhi header/footer pada `Pratinjau Struk 58mm`.
- [x] Seluruh modal bottom sheet menggunakan proporsi tinggi terstandar (85% form panjang `Tambah/Edit Produk` & `Checkout`, 55-60% sheet ringkas) dengan layar induk tetap tampil di balik scrim gelap transparan lembut.
- [x] Seluruh teks `"Simulasi"` / `"Mode Simulasi"` dihapus dari `Pratinjau Struk 58mm` dan diganti label operasional nyata (`Cetak Struk Bluetooth (58mm)`, `Mengirim ke Printer Thermal 58mm...`, `Struk 58mm berhasil dicetak`), dilengkapi panel status printer dan tombol `Bagikan ke WhatsApp`.
- [x] Seam test memverifikasi persistensi `StoreSettings` dan format data struk 58mm menggunakan profil toko tersimpan.
