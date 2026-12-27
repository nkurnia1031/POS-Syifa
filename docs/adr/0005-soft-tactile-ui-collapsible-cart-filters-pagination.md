# ADR 0005: Soft-Tactile Gen-Z POS UI, Collapsible Cart Tween, Multi-Attribute Filters, and Kasbon Pagination

- Status: Accepted
- Date: 2026-12-26
- Decision Makers: Syifa Poetri Banjar (Owner), Autonomous V4 Architecture Grill

## Context
User review of V3 identified five concrete UX gaps:
1. Visual surfaces felt too sparse and boxy without icons; target aesthetic is soft-tactile modern mobile POS (soft diffused shadows, generous 20px card radii, pill search/chips/CTAs, circular stepper controls, and crisp vector icons) while keeping POS-Syifa's 4 semantic accents (Teal Toko, Sky Jasa Saldo, Amber Kasbon, Slate Laporan).
2. Kasir Toko needed a visible center SCAN tab workflow, a collapsible bottom cart drawer with per-item `-`/`+` controls and slide-up entry tween, an always-visible discount input at checkout, and rich filtering in Riwayat (search item/customer, date, category, payment status).
3. Jasa Saldo needed a compact Dropdown selector for funding sources (instead of a tall multi-card grid), a documented/demonstrated `Kelola Sumber` workflow, and attribute filters on its daily history list.
4. Kasbon needed pagination on the customer list so `Aktivitas Kasbon & Cicilan Hari Ini` stays reachable without endless scrolling, plus filters on daily kasbon activities.
5. Tutorial Video Part 4 must share identical UI components with Parts 2 and 3 when visiting Kasir Toko and Jasa Saldo.

## Decision
1. **Soft-Tactile Visual System**: Keep existing 4 semantic colors (`#0F766E`, `#0369A1`, `#92400E`, `#0F172A`) on `#F7F8FA` canvas with pure `#FFFFFF` floating cards (`radius: 20px`, `shadow: 0 4px 18px rgba(15,23,42,0.055)`), pill search bar (`999px`), icon-equipped category pills, circular `34px` `-`/`+` steppers, pill CTAs (`999px`), and crisp Material/SVG icons on all nav tabs, chips, headers, and action buttons.
2. **Collapsible Cart Drawer + Entry Tween**: `KasirToko` renders a bottom cart drawer wrapped in `AnimatedSlide` + `AnimatedSize` (280ms `Curves.easeOutCubic`) that rises smoothly when items are added and toggles between compact summary bar and expanded item list with `-`/`+` circular steppers.
3. **Checkout Order Summary + Discount**: `CheckoutSheet` always displays a soft `#F8FAFC` Order Summary card (`Subtotal`, `Diskon Transaksi (Rp)` input, `Total Bayar`) above payment methods and quick cash chips.
4. **Jasa Saldo Dropdown & Filters**: Replace funding-source card grid with a single modern Dropdown (`Pilih Sumber Saldo`) paired with a `Kelola Sumber` button and attribute filter bar (`search`, `source`, `type`, `method`, `date`).
5. **Kasbon Pagination & Filters**: Paginate `Daftar Pelanggan Kasbon` at 3 customers per page (`< Prev | Hal X / Y | Next >`) and add filter controls (`search`, `type`, `status`, `date`) on `Aktivitas Kasbon & Cicilan Hari Ini`.
6. **Shared Video Component Library**: `generate_compositions_v4.py` uses one shared set of HTML/CSS/SVG renderers across all 5 parts with DP sentence-pause audio alignment.

## Consequences
- Zero layout drift between Flutter screens and all 5 tutorial videos.
- Faster one-handed operation on mobile screens with high visual polish and immediate scannability.
