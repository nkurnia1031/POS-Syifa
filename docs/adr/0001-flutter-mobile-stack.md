# Pilih Flutter untuk Aplikasi Mobile Android POS-Syifa

Kita memilih **Flutter** (dengan Drift SQLite untuk offline-first, ML Kit untuk scan barcode kamera, dan ekosistem Bluetooth thermal ESC/POS) sebagai stack mobile Android POS-Syifa karena dukungan printer thermal Bluetooth Classic (58mm/80mm) yang jauh lebih matang serta performa 60fps yang lebih stabil di HP Android kelas entry-level.

## Considered Options

- **Vue 3 + Capacitor**: Unggul untuk reuse komponen UI 1:1 ke video demo Hyperframes (HTML/CSS), tetapi tidak memiliki plugin resmi Bluetooth Classic SPP untuk printer thermal murah sehingga butuh bridge Kotlin kustom atau plugin Cordova lama.

## Consequences

- Video demo Hyperframes akan mereplikasi tampilan dan interaksi UI Flutter secara presisi (pixel-faithful) di HTML/CSS mengacu pada `DESIGN.md` tunggal agar UI/UX video tetap identik dengan aplikasi nyata.
