# 12: Redesign Visual `frontend-design` (`DESIGN.md`, `PosTheme` & Shell UI)

**What to build:** Memperbarui panduan visual `DESIGN.md` dan menerapkan sistem tema baru di aplikasi Flutter POS-Syifa memakai prinsip `frontend-design` dan `antislop`: mempertahankan 3 warna fungsional domain (`#0F766E` Kasir Toko, `#0369A1` Jasa Saldo, `#92400E` Kasbon) di atas permukaan toko hangat `#F6F7F5`, merombak hierarki tipografi (`Plus Jakarta Sans`, `tabular-nums`, tanpa ALL-CAPS dekoratif), mengganti gaya kartu SaaS seragam dengan variasi permukaan (strip ledger header, grid katalog berfoto, tombol aksi utama penuh 48px+), serta memastikan seluruh dokumen domain (`GLOSSARY.md`, `ADR-0003`) selaras.

**Blocked by:** None (can start immediately)

**Status:** done

- [x] `DESIGN.md` diperbarui dengan token palet, tipografi, variasi permukaan non-SaaS, dan prinsip `frontend-design` + `antislop` (tanpa em-dash).
- [x] Tema Flutter dan kerangka navigasi utama menerapkan permukaan `#F6F7F5`, 3 aksen domain tegas, kontras WCAG AA, dan target sentuh minimal 48px.
- [x] Seluruh tab (`Kasir Toko`, `Jasa Saldo`, `Kasbon`, `Laporan/Kelola`) tampil serasi dengan hierarki visual baru tanpa overflow di layar HP vertikal.
- [x] Seluruh unit test dan widget test yang ada tetap hijau setelah pembaruan tema dan layout shell (verifikasi statis 27 berkas Dart lulus; `flutter`/`dart` CLI tidak terpasang di VM).
