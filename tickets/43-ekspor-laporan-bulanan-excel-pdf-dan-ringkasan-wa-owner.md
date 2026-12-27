---
id: 43
title: Ekspor Laporan Bulanan (Excel/PDF) & Ringkasan Tutup Kas ke WA Owner
status: todo
priority: medium
spec: SPEC-V7-PRINT-WHATSAPP-NOTIF-BACKUP.md
blocked_by: [30, 33]
---
# Tiket 43: Ekspor Laporan (Excel/PDF) & Ringkasan Harian WA Owner

## Scope
- Tambahkan tombol `Ekspor Laporan` (`.xlsx` dan `.pdf`) di `Tab Laporan > Ringkasan` untuk periode `Hari Ini`, `7 Hari`, `Bulan Ini`, dan rentang tanggal custom (memuat omzet, laba bersih, kerugian basi, kas operasional, dan rekap per kasir/perangkat).
- Di layar `Tutup Kas`, setelah rekonsiliasi disimpan, tampilkan tombol 1-ketuk `Kirim Ringkasan ke WA Owner` yang menyusun ringkasan lengkap harian (penjualan, jasa saldo, kasbon, setor laci, kerugian basi, kas fisik vs sistem, selisih).

## Acceptance Criteria
- File `.xlsx` dan `.pdf` dapat dibuat secara offline di perangkat dan dibagikan lewat share sheet Android.
- Tombol `Kirim Ringkasan ke WA Owner` menampilkan seluruh angka rekonsiliasi tutup kas dengan akurat.
