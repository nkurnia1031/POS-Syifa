# SPEC V4: Soft-Tactile Gen-Z POS UI, Collapsible Cart, Multi-Attribute Filters, Kasbon Pagination & Synced Video Series

## 1. Visual System (Soft-Tactile Warm-Market Gen-Z)
- Canvas: `#F7F8FA`, Surface: `#FFFFFF`, Muted inset: `#F1F5F9`
- Preserved Semantic Accents: Teal `#0F766E` (Kasir Toko), Sky `#0369A1` (Jasa Saldo), Amber `#92400E` (Kasbon), Slate `#0F172A` (Laporan)
- Geometry: Cards `20px`, thumbnails `16px`, search & category chips & primary CTA `999px` pill, steppers `34px` circles
- Elevation: Soft diffused shadows (`0 4px 18px rgba(15,23,42,0.055)`) replacing heavy flat borders
- Iconography: Crisp icons on every bottom nav tab, app bar action, search bar, category chip, filter button, printer badge, WhatsApp button, and pagination control

## 2. Functional Scope (Tiket 22-26)
- **Tiket 22**: Soft-Tactile Theme, Iconography & Shared Soft Components (`pos_theme.dart`, `pos_shell_screen.dart`).
- **Tiket 23**: Kasir Toko Collapsible Cart Drawer (slide-up tween + `-`/`+` steppers), always-visible Checkout Discount + Order Summary, and 6-attribute Riwayat Filter (search item/customer, date, category, payment status).
- **Tiket 24**: Jasa Saldo Dropdown Source Selector + `Kelola Sumber` sheet flow + attribute filters (search, source, type, method, date).
- **Tiket 25**: Kasbon Customer List Pagination (3 per page) + Daily Activity Filters (search, type, status, date).
- **Tiket 26**: 5-Part Hyperframes V4 Video Series (1:1 Flutter V4 parity, shared components across Parts 1-5, Part 2 SCAN tab flow + cart slide-up tween + expand `-`/`+` + discount + riwayat filter, Part 3 dropdown + Kelola Sumber flow + filter, Part 4 identical Kasir/Jasa UI + Kasbon pagination + filter, DP sentence-synced audio-visual choreography).
