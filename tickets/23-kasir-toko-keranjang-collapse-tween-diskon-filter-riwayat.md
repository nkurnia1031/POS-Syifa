---
id: 23
title: Kasir Toko Keranjang Collapsible + Tween + Stepper, Diskon Checkout & Filter Riwayat Lengkap
status: done
priority: high
spec: SPEC-V4-SOFT-TACTILE-POS-FILTERS-VIDEO.md
---
# Tiket 23: Kasir Toko Collapsible Cart, Tween, Discount & Riwayat Filters

## Scope
- Add collapsible bottom cart drawer in `PosShellScreen` with `AnimatedSlide` + `AnimatedSize` slide-up tween when items are added and per-item `-`/`+` circular steppers.
- Ensure `CheckoutSheet` prominently renders `Diskon Transaksi (Rp)` inside a soft Order Summary card.
- Add multi-attribute filter bar in `StoreTodayHistoryView`: search (item name / customer name), date, category, and payment status.
