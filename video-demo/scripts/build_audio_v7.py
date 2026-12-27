#!/usr/bin/env python3
"""Build V7 audio mixes (7 episodes, 33 screens) with warm Leda VO + bgm_lofi_pop.wav auto-ducking + UI SFX + DP silence-pause aligned timings_v7.json."""
import json
import shutil
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
import build_audio_v5 as ba5

ROOT = Path("/working_dir/c_c0433bea886374e9/POS-Syifa")
TOOL_GEN = Path("/working_dir/c_c0433bea886374e9/user_uploaded_files/ttl=63d/tool_generated")
AUDIO_DIR = ROOT / "video-demo/assets/audio"
AUDIO_DIR.mkdir(parents=True, exist_ok=True)
TIMINGS_OUT = ROOT / "video-demo/assets/timings_v7.json"

LEAD_IN = 1.3
OUTRO_PAD = 2.2

EPISODES = {
    "ep1": {
        "title": "Ep 1: Buka Toko, Notifikasi Pagi, Pengaturan & Pengguna",
        "vo": "vo_v7_ep1.wav",
        "scenes": [
            "Pagi di Toko Syifa dimulai lebih tenang. Jam tujuh tiga puluh, aplikasi otomatis kasih pengingat offline barang mana yang mendekati kedaluwarsa dan stok mana yang mulai menipis, bahkan sebelum toko buka.",
            "Dari menu Pengaturan di tab Laporan, semua kontrol utama berkumpul rapi. Kasir aktif Syifa di HP satu utama langsung terkunci buat jejak transaksi, dan printer struk lima puluh delapan milimeter sudah tersambung lewat Bluetooth.",
            "Kalau toko dijaga karyawan, tinggal buka Manajemen Pengguna. Akun pemilik punya akses penuh, sementara kasir shift sore otomatis dibatasi. Aksi sensitif seperti membatalkan nota atau mengubah harga wajib izin PIN pemilik, jadi pembukuan tetap aman.",
        ],
        "sfx_events": [
            (0, 0.08, "pop", 0.72),
            (0, 0.55, "whoosh", 0.65),
            (1, 0.05, "whoosh", 0.68),
            (1, 0.42, "pop", 0.65),
            (2, 0.05, "whoosh", 0.68),
            (2, 0.35, "pop", 0.70),
            (2, 0.72, "key_tap", 0.65),
        ],
    },
    "ep2": {
        "title": "Ep 2: Produk, Label 58mm, Riwayat Harga & Belanja Stok",
        "vo": "vo_v7_ep2.wav",
        "scenes": [
            "Sekarang kita cek inventaris di tab Toko, sub-tab Produk. Tampilannya bisa diganti grid atau daftar, dan barang yang mendekati kedaluwarsa langsung kelihatan. Tambah sayur baru seperti Kangkung lima belas ikat cukup isi harga dan tanggal kedaluwarsanya, langsung siap dijual.",
            "Di Detail Produk, info margin dan mode curah tampil bersih, sementara tombol aksinya langsung terasa bisa diklik. Buat sayur atau curah tanpa barcode pabrik, tinggal cetak label harga dan barcode internal lima puluh delapan milimeter. Riwayat perubahan harga modal dan jual juga tercatat rapi.",
            "Waktu belanja stok eceran seperti Minyak Goreng delapan belas liter, tinggal buka Tambah Stok. Pilih sumber Dana Pribadi sebagai bawaan supaya uang laci kasir tidak ikut terpotong, lalu stok langsung bertambah dari enam jadi dua puluh empat liter.",
            "Kalau belanjanya dalam dus atau karung, cukup tekan tombol Satuan Beli. Masukkan dua dus Indomie dua ratus tiga puluh dua ribu, sistem langsung mengonversi otomatis jadi delapan puluh bungkus dengan harga modal dua ribu sembilan ratus per bungkus. Praktis tanpa hitung kalkulator lagi.",
        ],
        "sfx_events": [
            (0, 0.12, "pop", 0.68),
            (0, 0.48, "whoosh", 0.65),
            (0, 0.82, "cha_ching", 0.55),
            (1, 0.05, "whoosh", 0.68),
            (1, 0.45, "pop", 0.72),
            (1, 0.78, "whoosh", 0.62),
            (2, 0.05, "whoosh", 0.68),
            (2, 0.38, "key_tap", 0.70),
            (2, 0.80, "cha_ching", 0.62),
            (3, 0.05, "pop", 0.72),
            (3, 0.36, "key_tap", 0.72),
            (3, 0.52, "key_tap", 0.72),
            (3, 0.84, "cha_ching", 0.68),
        ],
    },
    "ep3": {
        "title": "Ep 3: Kasir Cepat, Curah Desimal, Tahan Nota, Struk & PIN",
        "vo": "vo_v7_ep3.wav",
        "scenes": [
            "Saat melayani pembeli, tombol Scan di bagian bawah langsung membuka kamera. Arahkan ke barcode Beras dan Minyak, bunyi bip, barang otomatis masuk keranjang dan totalnya langsung terhitung.",
            "Untuk barang curah seperti Bawang Merah, ada tombol timbangan cepat seperempat, setengah, atau satu kilo. Kalau beratnya tanggung, cukup ketik angka desimal misalnya nol koma tiga lima kilo, harganya terhitung otomatis sesuai katalog tanpa merusak harga satuan.",
            "Pembeli masih ambil barang tambahan? Klik Tahan Nota. Keranjangnya disimpan sementara tanpa memotong stok, jadi kasir bisa langsung melayani pembeli di belakangnya tanpa antrean macet.",
            "Kalau ada tawar-menawar, potongan masuk rapi ke kolom Diskon tiga ribu, total jadi seratus lima ribu. Begitu dibayar, pratinjau struk lima puluh delapan milimeter langsung muncul untuk dicetak, atau tekan Kirim WA kalau pembeli mau struk digital.",
            "Semua transaksi terekam di Riwayat lengkap dengan nama kasir dan perangkatnya. Dan kalau kasir mencoba membatalkan nota, sistem langsung meminta PIN pemilik dulu supaya tidak ada celah kecurangan.",
        ],
        "sfx_events": [
            (0, 0.25, "beep_scan", 0.80),
            (0, 0.58, "beep_scan", 0.80),
            (1, 0.05, "whoosh", 0.68),
            (1, 0.42, "key_tap", 0.72),
            (1, 0.52, "key_tap", 0.72),
            (1, 0.62, "key_tap", 0.72),
            (1, 0.82, "pop", 0.70),
            (2, 0.05, "whoosh", 0.68),
            (2, 0.45, "pop", 0.72),
            (3, 0.05, "whoosh", 0.68),
            (3, 0.26, "key_tap", 0.74),
            (3, 0.52, "cha_ching", 0.72),
            (3, 0.80, "pop", 0.68),
            (4, 0.05, "whoosh", 0.68),
            (4, 0.56, "pop", 0.72),
            (4, 0.68, "key_tap", 0.70),
            (4, 0.76, "key_tap", 0.70),
            (4, 0.84, "key_tap", 0.70),
        ],
    },
    "ep4": {
        "title": "Ep 4: Catat Basi, Stok Opname & Daftar Belanja WA",
        "vo": "vo_v7_ep4.wav",
        "scenes": [
            "Sayur atau bumbu ada yang layu? Jangan dibiarkan jadi stok hantu. Catat lewat tombol Catat Basi, masukkan setengah kilo Bawang Merah. Stok langsung terpotong jadi empat koma lima kilo dan kerugian modal enam belas ribu otomatis tercatat di riwayat produk.",
            "Untuk cek fisik berkala, buka Stok Opname langsung dari layar Produk. Masukkan berat timbangan asli Bawang Merah empat koma dua kilo. Selisih susut nol koma tiga kilo langsung dihitung dan masuk otomatis ke Log Audit.",
            "Mau belanja ke pasar atau agen? Buka Daftar Belanja di layar yang sama. Sistem sudah menggabungkan stok yang menipis dan barang paling laku lengkap dengan perkiraan dananya. Tinggal centang lalu kirim daftarnya ke WhatsApp.",
        ],
        "sfx_events": [
            (0, 0.15, "whoosh", 0.68),
            (0, 0.42, "key_tap", 0.70),
            (0, 0.74, "pop", 0.72),
            (1, 0.05, "whoosh", 0.68),
            (1, 0.45, "key_tap", 0.72),
            (1, 0.78, "cha_ching", 0.58),
            (2, 0.05, "whoosh", 0.68),
            (2, 0.55, "pop", 0.70),
            (2, 0.82, "cha_ching", 0.65),
        ],
    },
    "ep5": {
        "title": "Ep 5: Jasa Saldo Agen, Kelola Sumber & Transfer Internal",
        "vo": "vo_v7_ep5.wav",
        "scenes": [
            "Untuk usaha top-up dan tarik tunai, pindah ke tab Saldo. Lewat tombol Kelola, pemilik bisa memantau semua rekening agen seperti DANA dan BRI, atau menambahkan rekening baru kapan saja.",
            "Saat melayani top-up DANA lima puluh ribu plus admin dua ribu, aplikasi langsung menunjukkan dampaknya ke uang laci dan saldo DANA sebelum disimpan. Begitu juga saat tarik tunai, kas dan saldo selalu sinkron.",
            "Nah, kalau saldo DANA mulai tipis dan harus diisi dari BRI, gunakan fitur Transfer Internal. Pindah lima ratus ribu dengan biaya bank dua ribu lima ratus, saldo kedua rekening langsung akurat, biaya bank tercatat, dan tidak salah hitung jadi omzet.",
        ],
        "sfx_events": [
            (0, 0.12, "whoosh", 0.68),
            (0, 0.45, "pop", 0.70),
            (1, 0.05, "whoosh", 0.68),
            (1, 0.44, "cha_ching", 0.68),
            (1, 0.78, "pop", 0.68),
            (2, 0.05, "whoosh", 0.68),
            (2, 0.40, "key_tap", 0.70),
            (2, 0.80, "cha_ching", 0.68),
        ],
    },
    "ep6": {
        "title": "Ep 6: Kasbon Hybrid, Filter Umur Piutang, Plafon & Cicil",
        "vo": "vo_v7_ep6.wav",
        "scenes": [
            "Di tab Kasbon, semua kontrol piutang digabung dalam satu layar tanpa perlu buka sub-menu lagi. Cukup ketuk filter lebih dari empat belas hari, langsung terlihat piutang Bu Sari yang sudah enam belas hari dan hampir menyentuh batas plafon dua ratus ribu.",
            "Ketuk namanya untuk melihat rincian gabungan belanja toko dan jasa saldo. Bisa langsung kirim pengingat sopan ke WhatsApp, lalu saat Bu Sari mencicil tunai delapan puluh lima ribu, sisa piutang langsung turun ke seratus ribu dan batas plafonnya kembali aman.",
        ],
        "sfx_events": [
            (0, 0.10, "whoosh", 0.68),
            (0, 0.45, "pop", 0.74),
            (1, 0.05, "whoosh", 0.68),
            (1, 0.34, "pop", 0.70),
            (1, 0.56, "key_tap", 0.72),
            (1, 0.78, "cha_ching", 0.72),
        ],
    },
    "ep7": {
        "title": "Ep 7: Tutup Hari, Laporan, Audit, Kas Ops, Ekspor & Backup WA",
        "vo": "vo_v7_ep7.wav",
        "scenes": [
            "Menjelang tutup toko, buka tab Laporan. Grafik omzet tujuh hari, rugi barang basi, dan laba bersih langsung terbaca jelas. Ketuk kartu Paling Laku atau Kurang Laku untuk melihat daftar lima produk teratas sebagai panduan belanja.",
            "Di sub-tab Rekap, setiap transaksi jelas tercatat dari kasir dan HP mana. Sementara di sub-tab Audit, seluruh kejadian penting mulai dari ubah harga, stok opname, sampai auto-sync ke cloud tersimpan utuh.",
            "Saat Tutup Kas, ada uang laci yang disetor ke pemilik dua ratus ribu dan beli plastik lima belas ribu? Catat lewat tombol Kas Operasional dan Setor Laci. Saldo sistem otomatis menyesuaikan jadi lima ratus lima puluh ribu, cocok dengan uang fisik tanpa selisih.",
            "Terakhir, pembukuan bisa diekspor ke Excel atau PDF secara offline dan ringkasan tutup kas langsung dikirim ke WhatsApp pemilik. Tutup hari dengan Backup Terenkripsi yang bisa langsung dikirim ke WhatsApp juga. Data Toko Syifa aman, rapi, dan selalu siap untuk besok.",
        ],
        "sfx_events": [
            (0, 0.12, "whoosh", 0.68),
            (0, 0.58, "pop", 0.70),
            (1, 0.05, "whoosh", 0.68),
            (1, 0.48, "whoosh", 0.65),
            (2, 0.05, "whoosh", 0.68),
            (2, 0.40, "pop", 0.72),
            (2, 0.80, "cha_ching", 0.70),
            (3, 0.05, "whoosh", 0.68),
            (3, 0.42, "pop", 0.72),
            (3, 0.78, "cha_ching", 0.68),
        ],
    },
}


def main():
    sfx = {
        "whoosh": ba5.make_sfx_whoosh(),
        "pop": ba5.make_sfx_pop(),
        "key_tap": ba5.make_sfx_key_tap(),
        "beep_scan": ba5.make_sfx_beep_scan(),
        "cha_ching": ba5.make_sfx_cha_ching(),
    }
    bgm = ba5.load_wav_stereo(AUDIO_DIR / "bgm_lofi_pop.wav")

    timings = {}
    for ep_id, cfg in EPISODES.items():
        src_vo = TOOL_GEN / cfg["vo"]
        dst_vo = AUDIO_DIR / cfg["vo"]
        shutil.copy2(src_vo, dst_vo)

        vo_dur, rms, dt = ba5.read_wav_mono_rms(dst_vo)
        pauses = ba5.find_pause_candidates(rms, dt)
        bounds = ba5.align_scenes_dp(cfg["scenes"], vo_dur, pauses)
        total_dur = round(LEAD_IN + vo_dur + OUTRO_PAD, 2)

        scene_entries = []
        all_words = []
        for idx, ((s0, s1), text) in enumerate(zip(bounds, cfg["scenes"])):
            ts = round(LEAD_IN + s0, 3)
            te = round(LEAD_IN + s1, 3)
            scene_entries.append({"idx": idx, "start": ts, "end": te, "text": text})
            all_words.extend(ba5.build_word_captions(text, ts, te))

        mix_out = AUDIO_DIR / f"mix_v7_{ep_id}.wav"
        ba5.mix_episode_audio(dst_vo, bgm, sfx, cfg["sfx_events"], scene_entries, mix_out, total_dur)

        timings[ep_id] = {
            "title": cfg["title"],
            "duration": total_dur,
            "lead_in": LEAD_IN,
            "audio": f"assets/audio/mix_v7_{ep_id}.wav",
            "scenes": scene_entries,
            "words": all_words,
        }
        print(f"[{ep_id}] vo={vo_dur:.2f}s -> mix={total_dur:.2f}s | scenes={len(scene_entries)} | cuts={[s['start'] for s in scene_entries]}")

    TIMINGS_OUT.write_text(json.dumps(timings, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"WROTE {TIMINGS_OUT}")


if __name__ == "__main__":
    main()
