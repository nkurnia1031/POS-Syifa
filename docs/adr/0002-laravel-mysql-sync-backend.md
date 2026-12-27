# Gunakan Laravel REST API dan MySQL untuk Backend Sinkronisasi

Kita memilih **Laravel REST API + MySQL** pada shared hosting cPanel murah sebagai backend sinkronisasi multi-HP POS-Syifa karena paling stabil dan ekonomis untuk biaya operasional ~Rp25.000/bulan (termasuk domain), sekaligus mudah dipelihara tanpa mengelola server VPS sendiri.

## Considered Options

- **PocketBase / Node.js + SQLite**: Ringan dan cepat, tetapi membutuhkan VPS atau container yang biaya bulanannya lebih tinggi atau perlu pemeliharaan server manual.
- **Supabase (Free Tier)**: Praktis untuk prototipe, tetapi berisiko terkena pause otomatis saat tidak aktif atau batas kuota jika transaksi harian toko membesar.

## Consequences

- Sinkronisasi dari aplikasi Flutter menggunakan pola pull/push REST berbasis timestamp (`updated_at`) dan UUID transaksi (append-only) tanpa ketergantungan pada WebSocket persisten.
