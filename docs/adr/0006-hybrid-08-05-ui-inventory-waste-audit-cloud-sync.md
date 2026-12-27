# ADR 0006: Hybrid 08+05 UI, Manajemen Produk di Tab Toko, Kerugian Basi, Audit Log, dan Auto-Sync Cloud

- **Status**: Accepted
- **Date**: 2026-12-27
- **Supersedes (UI layout)**: ADR 0005 (Soft-Tactile bottom-nav)

## Context
Hasil evaluasi contact sheet V4-V5 menetapkan arah visual **Hybrid 08 + 05** (Top-Tab berikon kecil + Warm Neo-Brutalism Lite + Thumb Dock bawah) dengan 4 warna semantik POS-Syifa tetap (`#0F766E` Toko, `#0369A1` Jasa Saldo, `#92400E` Kasbon, `#0F172A` Laporan). Evaluasi user journey juga menemukan kebutuhan operasional penting:
1. Kelola Produk perlu berada langsung di Tab `Toko` (`Katalog | Riwayat | Produk`), bukan di Laporan.
2. Produk curah/sayur seperti `Kangkung` masuk katalog resmi, namun `Nominal Bebas` tetap bisa diterapkan ke semua produk katalog dengan aturan potong stok eksplisit (`Proporsional` vs `1 Unit Penuh`) agar pembatalan nota akurat.
3. Pratinjau cetak struk 58mm otomatis muncul pasca penjualan selesai.
4. Diperlukan `Form Tambah Stok / Restok FEFO` (default `Dana Pribadi` agar tidak memotong Kas Laci tanpa sengaja) dan `Form Catat Produk Basi / Dibuang` yang langsung menghitung kerugian modal.
5. Sinkronisasi terjadi otomatis ke **Cloud/Server** saat online (bukan HP-ke-HP), dengan indikator antrean lokal offline, waktu update terakhir, dan tombol `Sync Manual`.
6. Laporan membutuhkan grafik tren, Decision Cards dengan drill-down Top 5 (Paling Laku & Kurang Laku), Rekap Transaksi dengan identitas `Kasir` + `Device`, `Log Audit`, `Riwayat Perubahan Harga`, serta `Pengaturan Kasir, Device & Printer`.

## Decision
1. **UI System (Hybrid 08+05)**: Top-Tab 4 modul dengan ikon kecil (`16px`) di atas, Thumb Dock aksi utama di bawah, kartu `2px solid #0F172A` + hard offset shadow `3px 3px 0 #0F172A` + radius `13px`, tetap menjaga kontras WCAG AA dan 0 em-dash.
2. **Schema Drift & Backend Additions**:
   - `stock_waste_logs`: `id, product_id, batch_id, qty, unit_cost, total_loss, reason, cashier_name, device_name, created_at, sync_status`.
   - `price_change_logs`: `id, product_id, old_buy_price, new_buy_price, old_sell_price, new_sell_price, reason, cashier_name, device_name, created_at`.
   - `audit_logs`: `id, action_type, entity_type, entity_id, summary, cashier_name, device_name, created_at`.
   - `stock_batches` restock metadata: `funding_source ('external' | 'cash_drawer')`, `supplier_name`.
   - `sale_items`: `is_custom_amount`, `custom_amount`, `stock_deduction_mode ('proportional' | 'full_unit')`, `deducted_qty`.
   - `device_profile`: `active_cashier_name`, `cashier_pin`, `device_label`, `last_cloud_sync_at`, `pending_sync_count`.
3. **Cloud Auto-Sync**: Connectivity listener memicu push/pull ke server POS-Syifa otomatis saat online; saat offline transaksi disimpan lokal dan jumlah antrean ditampilkan jelas dengan tombol `Sync Manual`.

## Consequences
- Seluruh 22 layar & form pada Contact Sheet Hybrid 08+05 terpetakan 1:1 ke widget Flutter dan 6 episode video tutorial V5.


## Amandemen V5.1 (2026-12-27): Penghapusan Nominal Bebas
- Fitur `Nominal Bebas` dihapus sepenuhnya agar tidak merusak harga katalog asli maupun form input awal.
- Produk timbangan (`Bawang Merah`, dll.) tetap menggunakan **Preset Timbangan** (`1/4 kg`, `1/2 kg`, `1 kg`, input gram) dengan harga mengikuti katalog.
- Jika pembeli menawar atau ada potongan harga, kasir memasukkannya ke kolom **Diskon / Tawar-menawar (Rp)** di Checkout.


## Amandemen V5.2 (2026-12-27): Custom Desimal pada Form Barang Curah
- Selain preset cepat (`1/4 kg`, `1/2 kg`, `1 kg`), Form Barang Curah / Timbangan wajib menyediakan kolom **Input Custom Desimal** (contoh: `0.35`, `0.75`, `1.25 kg`, presisi hingga 3 angka desimal).
- Subtotal dihitung otomatis dari `qty_decimal * harga_katalog` dan memotong stok batch FEFO sesuai angka desimal tersebut.
