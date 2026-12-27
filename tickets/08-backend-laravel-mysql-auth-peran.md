# 08: Backend Laravel REST API, MySQL & Autentikasi Peran (Pemilik vs Kasir)

**What to build:** Membangun backend **Laravel REST API + MySQL** yang ringan untuk shared hosting (~Rp25rb/bln) dengan autentikasi token Sanctum, pemisahan hak akses **Pemilik** vs **Kasir**, serta endpoint sinkronisasi push/pull offline-first.

**Blocked by:** 01: Fondasi Flutter, Tema Clean Warm-Market & Drift SQLite Lokal

**Status:** ready-for-agent

- [ ] Autentikasi login/token membedakan peran `owner` (**Pemilik**) dan `cashier` (**Kasir**) beserta middleware pembatasan akses endpoint.
- [ ] Endpoint `POST /api/sync/push` bersifat idempoten berdasarkan UUID v4 sehingga pengiriman ulang transaksi offline tidak pernah menggandakan data.
- [ ] Endpoint `GET /api/sync/pull?since=<timestamp>` mengembalikan perubahan master data (**Produk Katalog**, **Sumber Saldo**, **Pelanggan**) dan transaksi perangkat lain secara efisien.
- [ ] Uji API memverifikasi idempotensi push, isolasi peran **Pemilik** vs **Kasir**, dan konsistensi data MySQL.
