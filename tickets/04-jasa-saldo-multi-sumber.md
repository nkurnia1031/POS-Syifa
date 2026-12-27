# 04: Transaksi Jasa Saldo Multi-Sumber (Top-Up, Tarik Tunai & Transfer)

**What to build:** Memungkinkan **Kasir** mencatat transaksi **Jasa Saldo** (Top-Up/Transfer maupun Tarik Tunai) secara terpisah dari **Kasir Toko** dengan memilih **Sumber Saldo**, memasukkan nominal pokok dan biaya admin, serta melihat preview perubahan **Kas Tunai** vs **Saldo Digital** sebelum menekan simpan.

**Blocked by:** 01: Fondasi Flutter, Tema Clean Warm-Market & Drift SQLite Lokal

**Status:** done

- [x] Tab Top-Up/Transfer mengurangi **Saldo Digital** pada **Sumber Saldo** terpilih sebesar nominal pokok, menambah **Kas Tunai** (jika bayar tunai) sebesar pokok + admin, dan mencatat biaya admin sebagai laba jasa.
- [x] Tab Tarik Tunai menambah **Saldo Digital** pada **Sumber Saldo** terpilih, mengurangi **Kas Tunai** laci sesuai nominal diserahkan, dan mencatat biaya admin sebagai laba jasa.
- [x] Kartu preview dampak perubahan kas, saldo, dan laba selalu tampil dinamis sebelum tombol Simpan ditekan.
- [x] Uji perilaku Ledger Engine memverifikasi nominal pokok **Jasa Saldo** tidak pernah tercampur ke omzet penjualan barang **Kasir Toko**.
