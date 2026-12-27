---
id: 33
title: Kas Masuk / Keluar Operasional & Setor Laci (Cash Drop)
status: todo
priority: high
spec: SPEC-V6-OPERATIONAL-CONTROLS-USER-MANAGEMENT.md
blocked_by: [30, 31]
---
# Tiket 33: Kas Masuk / Keluar Operasional & Setor Laci (Cash Drop)

## Scope
- Tambahkan form `Kas Operasional & Setor Laci` pada `Tab Laporan > Tutup Kas` dan pintasan di `Ringkasan`.
- Kategori mutasi: `Pengeluaran Operasional` (plastik, listrik, bensin, es batu), `Setor Laci ke Pemilik (Cash Drop)`, dan `Tambah Modal Laci`.
- Setiap catatan menyimpan nominal, kategori, catatan, kasir, perangkat, timestamp, dan masuk ke antrean Auto-Sync Cloud serta `Log Audit`.
- Saldo `Kas Sistem (Tunai)` di layar `Tutup Kas` otomatis memperhitungkan seluruh mutasi operasional dan setor laci hari ini.

## Acceptance Criteria
- Pengeluaran operasional Rp15.000 (plastik) dan setor laci Rp200.000 langsung menurunkan `Kas Sistem (Tunai)` sebesar Rp215.000 tanpa memengaruhi angka omzet penjualan.
- Seluruh mutasi tampil di `Rekap Transaksi` dengan tag kasir dan perangkat.
