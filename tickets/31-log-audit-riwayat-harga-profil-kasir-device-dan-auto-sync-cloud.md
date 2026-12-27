---
id: 31
title: Log Audit Aktivitas, Riwayat Perubahan Harga, Profil Kasir/Device & Auto-Sync Cloud
status: todo
priority: high
spec: SPEC-V5-HYBRID-UI-INVENTORY-AUDIT-CLOUD.md
blocked_by: [29, 30]
---
# Tiket 31: Log Audit, Riwayat Harga, Profil Kasir/Device & Auto-Sync Cloud

## Scope
- Tambahkan tabel `audit_logs` dan halaman **Log Audit Aktivitas** (Layar 20) dengan filter jenis aksi (`Ubah Harga`, `Batal / Basi`, `Cloud Sync`, `Tutup Kas`).
- Tambahkan tabel `price_change_logs` dan halaman **Riwayat Perubahan Harga Produk** (Layar 21) yang dapat diakses dari `Detail Produk` (`08`) dan `Laporan`.
- Buat halaman **Pengaturan Kasir, Device & Printer** (Layar 22) untuk ganti akun kasir ber-PIN (`Syifa` / `Kasir 2`), ubah label device (`HP 1 Utama`), dan kelola printer `RPP02N`.
- Refactor mekanisme sinkronisasi menjadi **Auto-Sync Cloud/Server** otomatis saat online, lengkap dengan indikator **Antrean Lokal Offline**, timestamp `Update Terakhir`, dan tombol `Sync Manual` di `Laporan > Tutup Kas` (Layar 18) serta `Rekap Transaksi` (Layar 17).

## Acceptance Criteria
- Edit harga di `09`/`10`, batal nota di `06`, catat basi di `11`, dan sync cloud otomatis tercatat ke `audit_logs` (dan `price_change_logs` khusus perubahan harga).
- Ganti kasir/device di Layar 22 langsung memengaruhi tag penginput pada transaksi berikutnya.
- Status Auto-Sync Cloud menampilkan waktu sync terakhir, jumlah antrean lokal saat offline, dan merespons tombol `Sync Manual`.
