# SPEC V2: Redesign UI/UX `frontend-design`, Katalog Lengkap (Foto, Satuan, Batch Kadaluarsa), Diskon, Callback Kasbon & Seri 5 Video Tutorial 1:1

**Status:** ready-for-agent

## Problem Statement

Toko Syifa membutuhkan tampilan aplikasi kasir yang khas, tegas hierarkinya, dan mudah dibaca tanpa kesan kartu SaaS generik. Di sisi operasional, kasir juga menghadapi kendala nyata yang belum tertangani penuh pada versi awal: barang tanpa barcode seperti sayuran, ikan, dan bumbu tetap perlu masuk katalog dengan foto, satuan berat pecahan (seperti Bawang Merah 1/4 kg), dan pelacakan stok berdasarkan tanggal kadaluarsa per kulakan; checkout memerlukan kolom diskon opsional; pencatatan Kasbon dari Kasir Toko maupun Jasa Saldo perlu bisa ditelusuri kembali ke detail transaksi asalnya; dan Kak Syifa membutuhkan seri video tutorial yang 100% sama persis (plek ketiplek) dengan aplikasi Flutter, bertahap sejak membuka aplikasi, menampilkan setiap komponen kosong hingga diketik/dipilih, serta memiliki angka laporan yang konsisten sampai ke rupiah terakhir.

## Solution

Memperbarui arah visual POS-Syifa memakai prinsip `frontend-design` dan `antislop` di `DESIGN.md` serta aplikasi Flutter secara langsung, melengkapi model domain **Produk Katalog** (foto lokal, kategori, satuan, **Qty Pecahan**, **Batch Stok Kadaluarsa** FEFO, dan scan barcode langsung ke form tambah produk), menambahkan **Diskon Transaksi** di Checkout, menghadirkan callback detail transaksi **Kasbon** (dari **Kasir Toko** maupun **Jasa Saldo**), menyediakan simulasi & contoh output struk thermal 58mm, lalu memproduksi seri 5 video tutorial Hyperframes vertikal (`9:16`) yang mencerminkan seluruh layar dan alur Flutter secara 1:1 dengan konsistensi angka ledger penuh lintas episode.

## User Stories

1. As a **Pemilik**, I want a distinctive visual hierarchy across **Kasir Toko**, **Jasa Saldo**, and **Kasbon** menus using functional domain colors, so that my staff never confuses store sales with digital balance services.
2. As a **Pemilik**, I want to add a barcoded **Produk Katalog** by scanning its barcode directly from the product form, so that the barcode field fills automatically without manual typing errors.
3. As a **Pemilik**, I want to register non-barcoded items (such as `Bawang Merah`, `Kangkung`, and `Ikan Lele`) as normal **Produk Katalog** entries with product photos, categories, and units (`pcs`, `kg`, `ikat`, `bungkus`, `liter`), so that cashiers can find and sell them through search or category filters.
4. As a **Pemilik**, I want to record incoming stock with a specific expiration date per restock batch (**Batch Stok Kadaluarsa**), so that I know exactly how much stock expires soon.
5. As a **Pemilik**, I want clear visual expiry badges (neutral for >14 days, Amber warning for <=14 days, Red alert for expired) on both the catalog and stock management screens, so that I can prioritize selling near-expiry items.
6. As a **Pemilik**, I want to edit existing **Produk Katalog** details, add new restock batches with expiry dates, and delete unused test products cleanly, so that my catalog stays accurate over time.
7. As a **Kasir**, I want to open **Kasir Toko** from an empty cart state, scan multiple barcoded items (with automatic quantity increment on repeated scans), and search non-barcoded items by name or category, so that mixed baskets are handled smoothly.
8. As a **Kasir**, I want to tap a weight-based product (like `Bawang Merah` priced per `kg`) and choose fractional presets (`1/4 kg`, `1/2 kg`, `3/4 kg`, `1 kg`) or type a custom decimal quantity with a live subtotal preview, so that fractional sales compute accurately and deduct the exact fractional amount from stock.
9. As a **Kasir**, I want sold items to deduct automatically from the nearest-expiry **Batch Stok Kadaluarsa** (FEFO), so that stock records match physical shelf rotation.
10. As a **Kasir**, I want an optional **Diskon Transaksi** field in the checkout sheet showing `Subtotal`, `Diskon`, and `Total Bayar`, so that I can grant rupiah discounts when needed while keeping the field visible even when left at `Rp0`.
11. As a **Kasir**, I want all payment method choices (`Tunai`, `Transfer`, `Kasbon`) visible on the checkout screen even when only one is selected, so that the interface remains transparent and predictable.
12. As a **Kasir**, I want to record **Jasa Saldo** transactions (Top-Up and Tarik Tunai) using either `Tunai` or **Kasbon** payment methods with a real-time impact preview on **Kas Tunai**, **Saldo Digital**, and service profit, so that balances stay separated from store revenue.
13. As a **Pemilik** or **Kasir**, I want to select a **Pelanggan** in the **Kasbon** tab and see all of their open receivables from both **Kasir Toko** and **Jasa Saldo**, so that I have a complete view of what the customer owes.
14. As a **Pemilik** or **Kasir**, I want to tap any **Kasbon** record to open a callback detail view of the originating **Kasir Toko** basket (including items and discount) or **Jasa Saldo** transaction (source, principal, admin fee), so that customer questions are answered immediately without guesswork.
15. As a **Pemilik** or **Kasir**, I want to record partial or full **Kasbon** payments into **Kas Tunai** or a **Sumber Saldo** and see the remaining debt update immediately, so that installments are tracked reliably.
16. As a **Pemilik**, I want to preview and simulate printing a 58mm thermal receipt (`TOKO SYIFA`, timestamp, items including fractional quantities, subtotal, discount, total, cash received, and change), so that I can verify receipt layout before field deployment.
17. As a **Pemilik** (Kak Syifa), I want a 5-part step-by-step vertical tutorial video series that mirrors the real Flutter UI 1:1 from app launch through every empty state, keyboard typing, selection, tab transition, receipt print output, and reconciled daily report figures, so that I can understand and validate every workflow effortlessly.

## Implementation Decisions

- **Visual System (`frontend-design` + `antislop`)**: Retain the three domain colors (`#0F766E` Kasir Toko, `#0369A1` Jasa Saldo, `#92400E` Kasbon) on a warm neutral shop surface (`#F6F7F5`) with `#FFFFFF` panels and `#DCE3DF` borders. Replace uniform SaaS cards with varied structural hierarchy: photo-first catalog tiles, compact ledger summary strips, and full-width bottom primary CTAs (`>=48px` tap targets). Enforce zero em-dashes and WCAG AA contrast.
- **Catalog & Stock Batch Model**: Extend the product schema with `imagePath` (local offline-first path with clean category fallback), `unit` (`pcs`, `kg`, `ikat`, `bungkus`, `liter`), and fractional decimal quantities (`double`) across catalog stock, cart items, and transaction line items. Introduce a **Batch Stok Kadaluarsa** entity storing `productId`, `qtyRemaining`, `expiryDate`, and `createdAt`; product stock totals aggregate active batches and checkout deducts stock via FEFO order.
- **Barcode Scan in Product Form**: Reuse the camera barcode scanner flow inside the product creation/edit dialog so scanning immediately populates the barcode input field before the owner completes remaining fields.
- **Fractional Weight Picker & Discount**: Tapping a weight/bulk-unit catalog product opens a dedicated weight/quantity sheet with quick presets (`0.25`, `0.5`, `0.75`, `1.0`) plus decimal input and live subtotal preview. Add `discountAmount` (default `0`, capped at subtotal) to store checkout calculations and transaction storage; `Total Bayar = Subtotal - Diskon`.
- **Kasbon Transaction Callback**: Link each **Kasbon** record cleanly to its originating **Kasir Toko** transaction or **Jasa Saldo** transaction, and expose a query method returning the full source breakdown (line items + discount for store sales; source name + type + principal + admin fee for balance services) triggered from the customer's **Kasbon** detail view.
- **Thermal 58mm Receipt Preview & Print Simulation**: Add a reusable 58mm receipt preview modal that formats store header, timestamp, line items (supporting fractional units like `0.25 kg x Rp40.000`), subtotal, discount, total, payment method, cash paid, and change, with a simulated Bluetooth print progress state until hardware printing lands in Tiket 10.
- **5-Part 1:1 Tutorial Video Series**: Expand the Hyperframes storyboard from 4 to 5 vertical videos (`9:16`, `1080x1920`, `60fps`, `60-90s` each) covering: (1/5) CRUD Katalog & Batch Stok Kadaluarsa (barcoded via scan + non-barcoded `Bawang Merah` + restock batch + edit + delete), (2/5) Kasir Toko (app launch, empty cart, barcode scan, search `Bawang Merah 1/4 kg`, `Kangkung`, full Checkout Tunai), (3/5) Jasa Saldo (Top-Up & Tarik Tunai), (4/5) Kasbon (Kasir Toko with `Rp1.000` discount + Jasa Saldo Kasbon + Customer view with source callback + Installment payment), and (5/5) Offline Multi-HP Sync + Daily Owner Report (reconciled to the exact rupiah across all episodes: Omzet `Rp203.000`, Laba Jasa `Rp12.000`, Kas Tunai `Rp765.000`, Kasbon `Rp50.000`, Saldo Digital `Rp3.400.000`) + 58mm thermal print simulation & output. All video compositions must show every Flutter widget state faithfully (empty -> finger tap -> on-screen keyboard/numpad -> character-by-character typing -> selection -> result) with dynamic DOM-anchored focus arrows.

## Testing Decisions

- **Good Test Principle**: Verify external behavior through domain services, database state, and rendered widget interactions rather than internal private helpers.
- **Domain & Database Seam**: Test product CRUD (including `imagePath`, `unit`, optional barcode), **Batch Stok Kadaluarsa** creation and FEFO deduction across multiple expiry dates, expiry status classification (`>14d`, `<=14d`, expired), fractional quantity subtotal and stock deduction (`0.25 kg`), `discountAmount` clamping and net totals, and **Kasbon** source-transaction callback retrieval for both **Kasir Toko** and **Jasa Saldo** using in-memory database instances.
- **Widget Seam**: Test rendering and user flows for empty-to-filled states, fractional weight picker sheet, discount field visibility and live total recalculation, stock batch input form, **Kasbon** customer filter + source transaction callback dialog, and 58mm receipt preview modal.
- **Video Visual & Audio Seam**: Verify rendered MP4 specifications via `ffprobe` (`1080x1920`, `60fps`, H.264/AAC), zero em-dashes, and visual PNG keyframe audits covering every typing state, selection state, tab transition, dynamic arrow anchor, and cross-episode ledger arithmetic.
- **Prior Art**: Follow the existing service-level in-memory database test pattern and Flutter widget test suites already established in the codebase.

## Out of Scope

- Live Laravel/MySQL server implementation and multi-device cloud sync transport (covered in Tiket 08 and Tiket 09).
- Native Android Bluetooth ESC/POS hardware printer driver integration (covered in Tiket 10; this spec delivers the UI preview and print simulation only).
- Release APK signing and field testing (covered in Tiket 11).

## Further Notes

- Unified daily ledger starting balances across the 5-part tutorial series: **Kas Tunai** `Rp500.000`, **DANA** `Rp1.500.000`, **BRI** `Rp2.000.000`.
- All 5 tutorial episodes must reconcile mathematically to the exact rupiah in the Part 5/5 **Laporan Harian Pemilik** screen.
