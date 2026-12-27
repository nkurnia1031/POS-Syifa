---
id: 42
title: Struk Digital WhatsApp (E-Receipt) dari Pratinjau Struk & Riwayat
status: todo
priority: medium
spec: SPEC-V7-PRINT-WHATSAPP-NOTIF-BACKUP.md
blocked_by: [28]
---
# Tiket 42: Struk Digital WhatsApp (E-Receipt)

## Scope
- Tambahkan tombol `Kirim Struk WA` pada modal `Pratinjau Cetak Struk 58mm` (pasca Checkout) dan pada kartu nota di `Toko > Riwayat`.
- Format struk WhatsApp memuat nama toko, nomor nota, kasir, daftar item (termasuk berat desimal barang curah), diskon tawar-menawar, total, serta tunai/kembalian.
- Sediakan input cepat nomor WhatsApp pelanggan (atau otomatis terisi jika transaksi terkait pelanggan Kasbon) sebelum meluncurkan WhatsApp.

## Acceptance Criteria
- Mengetuk `Kirim Struk WA` membuka WhatsApp dengan teks nota lengkap dan akurat sesuai isi struk 58mm.
