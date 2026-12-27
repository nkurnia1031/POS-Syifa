---
id: 35
title: Batas Plafon Kasbon, Indikator Umur Piutang (Aging) & Filter Jatuh Tempo WA
status: todo
priority: medium
spec: SPEC-V6-OPERATIONAL-CONTROLS-USER-MANAGEMENT.md
blocked_by: [27, 30]
---
# Tiket 35: Batas Plafon & Umur Piutang Kasbon (Aging)

## Scope
- Tambahkan kolom opsional `Batas Plafon Kasbon (Rp)` pada data pelanggan Kasbon.
- Hitung umur piutang berdasarkan nota tertua yang belum lunas dan tampilkan badge status: Netral (`<= 7 hari`), Amber (`8-14 hari`), Merah (`> 14 hari`).
- Tampilkan peringatan saat transaksi Kasbon baru melebihi plafon pelanggan (dan minta PIN Owner bila Tiket 40 aktif).
- Tambahkan chip filter `> 7 Hari` dan `> 14 Hari` di `Tab Kasbon` untuk mempercepat pengiriman pengingat WhatsApp.

## Acceptance Criteria
- Pelanggan dengan plafon Rp200.000 dan saldo Rp180.000 memunculkan peringatan ketika ditambah kasbon baru Rp50.000.
- Badge umur piutang dan filter `> 14 Hari` tampil akurat di daftar pelanggan Kasbon.

## Amandemen UX Hybrid (Terkunci dari Contact Sheet Layar 22)
- **Tanpa Sub-Menu Terpisah**: Filter cepat umur piutang (`Semua`, `> 7 Hari`, `> 14 Hari`, `Toko`, `Jasa`), badge hari menunggak, dan progress bar batas plafon kredit digabung langsung di halaman utama **Tab Kasbon (Layar 22)** bersama pagination 3 pelanggan/halaman.
