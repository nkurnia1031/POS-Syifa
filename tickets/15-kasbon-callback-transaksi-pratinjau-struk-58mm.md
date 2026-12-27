# 15: Callback Detail Transaksi Kasbon (Kasir Toko & Jasa Saldo) & Pratinjau Struk Thermal 58mm

**What to build:** Menghadirkan penelusuran balik (callback) transaksi pada menu **Kasbon** sehingga saat memilih **Pelanggan** (seperti `Bu Sari`), tampil seluruh catatan **Kasbon** baik yang berasal dari **Kasir Toko** maupun **Jasa Saldo** lengkap dengan tombol **Lihat Detail Transaksi** untuk membuka rincian item belanja (termasuk qty pecahan & diskon) atau detail layanan saldo asalnya. Sekaligus membangun modal **Simulasi Cetak & Pratinjau Struk Thermal 58mm** (`TOKO SYIFA`) yang menampilkan contoh output struk nyata dan status simulasi cetak Bluetooth dari layar sukses Checkout maupun riwayat transaksi.

**Blocked by:** 14: Kasir Toko Qty Pecahan (`1/4 kg`) & Diskon Transaksi

**Status:** done

- [x] Tab **Kasbon** (`kasbon_tab.dart`) memungkinkan memilih **Pelanggan** dan menampilkan semua catatan **Kasbon** aktif maupun lunas milik pelanggan tersebut dengan penanda asal yang jelas (`Kasir Toko` vs `Jasa Saldo`) dan status (`Aktif` vs `Lunas`).
- [x] Setiap catatan **Kasbon** memiliki aksi **Lihat Detail Transaksi** (`kasbon-detail-<id>` -> `KasbonService.getOriginTransactionDetail` + `_KasbonOriginDetailSheet`) yang menampilkan rincian lengkap transaksi asalnya (daftar item, satuan pecahan, subtotal, diskon, total untuk **Kasir Toko**; sumber saldo, jenis layanan, nominal pokok, biaya admin untuk **Jasa Saldo**).
- [x] Alur **Bayar Cicil / Lunasi** (`pay-kasbon-<id>`, `_KasbonPaymentSheet`) tetap memperbarui sisa tagihan pelanggan dan saldo **Kas Tunai** atau **Sumber Saldo** tujuan secara akurat.
- [x] Tombol **Cetak Struk Bluetooth (58mm)** di layar sukses Checkout (`checkout-print-receipt`) dan detail transaksi Kasbon (`kasbon-origin-print-receipt`) membuka modal `ReceiptPreviewSheet` dengan contoh output kertas struk 58mm lengkap (`TOKO SYIFA`, waktu, daftar item termasuk qty pecahan, subtotal, diskon, total, metode bayar, uang diterima, kembalian) dan tombol simulasi cetak Bluetooth (`receipt-print-button`).
- [x] Seam tests (`kasbon_callback_receipt_seam_test.dart`) lulus secara audit statis untuk callback detail **Kasbon** dari kedua sumber transaksi serta render modal pratinjau & simulasi cetak struk 58mm.
