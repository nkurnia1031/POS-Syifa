---
id: 27
title: Refactor Tema Hybrid 08+05 (Top-Tab Berikon, Warm Neo-Brutalism Lite & Thumb Dock)
status: todo
priority: high
spec: SPEC-V5-HYBRID-UI-INVENTORY-AUDIT-CLOUD.md
blocked_by: []
---
# Tiket 27: Tema Hybrid 08+05, Top-Tab Berikon & Thumb Dock

## Scope
- Perbarui `app/lib/theme/pos_theme.dart` ke token Hybrid 08+05: border `2px solid #0F172A`, hard offset shadow `3px 3px 0 #0F172A`, radius kartu `13px`, input `10px`, pill `999px`, dengan 4 warna semantik tetap (`#0F766E`, `#0369A1`, `#92400E`, `#0F172A`).
- Ubah navigasi `app/lib/screens/pos_shell_screen.dart` dari bottom-nav 5 slot menjadi **Top-Tab 4 modul dengan ikon kecil** (`Toko`, `Saldo`, `Kasbon`, `Laporan`) dan **Thumb Dock kontekstual di bawah** (`SCAN` + `Bayar` di Katalog, CTA utama di modul lain).
- Terapkan gaya Hybrid 08+05 secara konsisten di `jasa_saldo_tab.dart`, `kasbon_tab.dart`, `kasbon_list_sections.dart`, dan `pos_operational_widgets.dart`.

## Acceptance Criteria
- Top-Tab 4 modul tampil tajam dengan ikon kecil di seluruh layar utama.
- Thumb Dock menampung tombol `SCAN` dan bar `Bayar` di Tab Toko tanpa menumpuk.
- Seluruh kartu, input, pill, dan modal memakai border 2px + hard shadow konsisten dengan kontras WCAG AA.
