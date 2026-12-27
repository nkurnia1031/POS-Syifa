---
id: 45
title: Backup Lokal Terenkripsi, Pemulihan Instan & Opsi Kirim ke WhatsApp
status: todo
priority: high
spec: SPEC-V7-PRINT-WHATSAPP-NOTIF-BACKUP.md
blocked_by: [31, 40]
---
# Tiket 45: Backup Lokal Terenkripsi, Restore & Opsi Kirim ke WhatsApp

## Scope
- Tambahkan bagian `Backup & Pulihkan Data` di `Tab Laporan > Pengaturan` (hanya peran `Owner` bila Tiket 40 aktif).
- **Backup Lokal Terenkripsi**: ekspor database SQLite (Drift) + metadata ke file terenkripsi bertanggal (`POS-Syifa_Backup_YYYYMMDD_HHMM.zip`) menggunakan PIN/sandi pengaman.
- **Opsi Kirim ke WhatsApp Setelah Backup**: segera setelah backup selesai, tampilkan modal konfirmasi dengan 2 pilihan aksi:
  - **`Kirim File Backup ke WhatsApp`** (membuka share sheet / WhatsApp dengan file backup terlampir agar Owner bisa langsung mengirim ke chat pribadi atau nomor cadangan).
  - `Simpan di HP Saja`.
- **Pulihkan Data (Restore)**: pilih file backup dari penyimpanan HP atau unduhan WhatsApp, verifikasi PIN/sandi dan kompatibilitas skema, buat snapshot pengaman otomatis, lalu pulihkan data.

## Acceptance Criteria
- Proses backup menghasilkan file terenkripsi valid dan langsung menawarkan tombol `Kirim ke WhatsApp` dengan file terlampir.
- Pemulihan dari file backup mengembalikan seluruh produk, stok batch, kasbon, riwayat transaksi, dan log audit secara utuh.
