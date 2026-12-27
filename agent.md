# POS-Syifa - Agent Instructions (agent.md)

Panduan konteks, skill, dan aturan pengelolaan workspace AI agent untuk pengembangan proyek **POS-Syifa**.

## Ringkasan Proyek

- **Nama Proyek:** POS-Syifa (Point of Sale)
- **Lokasi Workspace:** Google Drive `/POS-Syifa`
- **Status:** Inisialisasi

## Struktur Workspace

```text
/POS-Syifa/
├── agent.md              # Panduan utama dan aturan operasional agent
├── skills/               # Salinan seluruh skill aktif proyek (portabel)
│   ├── antislop/
│   ├── caveman/
│   ├── ask-matt/
│   ├── setup-matt-pocock-skills/
│   ├── grill-me/
│   ├── grill-with-docs/
│   ├── grilling/
│   ├── domain-modeling/
│   ├── to-spec/
│   ├── to-tickets/
│   ├── implement/
│   ├── tdd/
│   └── code-review/
└── backups/              # Arsip ZIP perubahan proyek (maksimal 5 versi terbaru)
```

## Agent Skills Terpasang

Seluruh skill di bawah ini wajib selalu tersinkronisasi di folder `skills/` dalam workspace `/POS-Syifa`:

### 1. Matt Pocock Engineering Skills (mattpocock/skills)
- `ask-matt`: Router untuk memilih skill atau alur kerja yang tepat.
- `setup-matt-pocock-skills`: Konfigurasi issue tracker, label triage, dan domain docs (`GLOSSARY.md`, `docs/adr/`).
- `grill-me` / `grill-with-docs` (dengan `grilling` & `domain-modeling`): Wawancara mendalam untuk mempertajam spesifikasi dan domain model sebelum implementasi.
- `to-spec`: Menyusun hasil diskusi menjadi spesifikasi terstruktur.
- `to-tickets`: Memecah spesifikasi menjadi tiket tracer-bullet beserta dependensinya.
- `implement`: Mengimplementasikan tiket menggunakan alur `tdd` dan ditutup dengan `code-review`.
- `tdd`: Siklus Red-Green-Refactor bertahap.
- `code-review`: Review kode berdasarkan standar dan kesesuaian spesifikasi.

### 2. Caveman (JuliusBrussee/caveman)
- `caveman`: Mode respons ringkas dan hemat token tanpa mengurangi akurasi teknis (kode, path, perintah, dan error tetap verbatim). Gunakan `/caveman` untuk mengaktifkan dan `stop caveman` untuk kembali ke mode normal.

### 3. Anti Slop (miqdadbadjuber/anti-slop)
- `antislop`: Aturan kualitas UI, halaman web, copywriting, dan komentar kode agar hasil terasa dirancang oleh desainer (bukan pola generik AI). Tidak digunakan untuk tugas murni backend/data/infrastruktur kecuali pembersihan komentar kode.

## Kebijakan Portabilitas & Backup ZIP (WAJIB)

1. **Selalu buat file ZIP saat ada perubahan proyek:** Setiap kali terjadi perubahan signifikan pada struktur proyek, skill, atau dokumen inti, buat arsip ZIP portabel berisi seluruh workspace (kecuali folder `backups/` itu sendiri) dan simpan di `/POS-Syifa/backups/` dengan format nama `POS-Syifa_YYYY-MM-DD_HHMM.zip`.
2. **Retensi Maksimal 5 Perubahan Teratas:** Folder `/POS-Syifa/backups/` **wajib selalu hanya menyimpan maksimal 5 file ZIP terbaru**. Jika jumlah file ZIP melebihi 5 setelah pembuatan arsip baru, **hapus file ZIP terlama** hingga tersisa tepat 5 perubahan terbaru.
3. **Sinkronisasi Skill:** Setiap skill baru yang dipasang wajib ikut disalin ke `/POS-Syifa/skills/` agar file ZIP selalu siap dipindahkan ke lingkungan atau perangkat lain secara utuh.

## Alur Kerja Utama (Idea -> Ship)

1. **Eksplorasi & Spesifikasi:** Mulai dengan `/grill-with-docs` (atau `/grill-me`) untuk memastikan kebutuhan bisnis POS-Syifa jelas.
2. **Perencanaan:** Ubah hasil diskusi menjadi spesifikasi (`/to-spec`), lalu pecah menjadi tiket (`/to-tickets`).
3. **Implementasi:** Kerjakan per tiket dengan `/implement` (mengikuti `/tdd`, dan terapkan `antislop` untuk setiap pekerjaan UI/copy).
4. **Verifikasi & Backup:** Jalankan `/code-review`, perbarui `agent.md` jika ada perubahan konvensi, buat ZIP baru di `/POS-Syifa/backups/`, dan pastikan hanya 5 ZIP terbaru yang tersisa.

## Catatan & Konvensi Proyek

- Tambahkan tech stack, struktur repositori, perintah build/test, dan aturan bisnis POS-Syifa di sini.
