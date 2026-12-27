---
id: 34
title: Transfer Internal Antar-Sumber Saldo & Biaya Admin Bank Riil
status: todo
priority: medium
spec: SPEC-V6-OPERATIONAL-CONTROLS-USER-MANAGEMENT.md
blocked_by: [27, 30]
---
# Tiket 34: Transfer Internal Antar-Sumber Saldo & Biaya Admin Bank Riil

## Scope
- Di `Tab Saldo > Kelola Sumber`, tambahkan fitur `Transfer Internal` antar akun agen (`Kas Laci`, `BRI`, `DANA`, e-wallet lain) tanpa tercatat sebagai omzet maupun laba jasa.
- Pada form transaksi `Top-Up` dan `Transfer`, tambahkan input opsional `Biaya Admin Bank / Provider (Rp)` (default Rp0).
- Hitung `Laba Bersih Jasa = Biaya Admin Pelanggan - Biaya Admin Bank` dan tampilkan keduanya di pratinjau dampak sebelum simpan.

## Acceptance Criteria
- Transfer internal Rp500.000 dari `BRI` ke `DANA` memotong saldo BRI, menambah saldo DANA, dan menjaga Laba Jasa tetap Rp0.
- Top-up dengan admin pelanggan Rp5.000 dan biaya BI-Fast Rp2.500 mencatat laba bersih jasa Rp2.500 di Laporan.
