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
            "Pagi di Toko Syifa dimulai lebih tenang. Jam tujuh tiga puluh, aplikasi otomatis memberi pengingat offline soal barang yang mendekati kedaluwarsa dan stok yang mulai menipis, bahkan sebelum toko buka.",
            "Di pengaturan toko, kasir aktif Syifa pada HP satu utama langsung tercatat untuk setiap transaksi, dan printer struk lima puluh delapan milimeter sudah tersambung lewat Bluetooth.",
            "Kalau toko dijaga karyawan, atur peran lewat Manajemen Pengguna. Pemilik punya akses penuh, sementara kasir shift sore dibatasi. Aksi sensitif seperti membatalkan nota atau mengubah harga wajib izin PIN pemilik, jadi pembukuan tetap aman.",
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
            "Di menu Produk, seluruh stok toko dan barang yang mendekati kedaluwarsa langsung terlihat jelas. Tambah sayur baru seperti Kangkung lima belas ikat cukup isi harga dan tanggal kedaluwarsanya, langsung siap dijual.",
            "Masuk ke detail Bawang Merah, keuntungan per kilo dan aturan timbangan curahnya langsung terbaca. Untuk sayur atau barang curah tanpa barcode pabrik, tinggal cetak label harga dan barcode lima puluh delapan milimeter, sementara riwayat perubahan harga modal dan jual tetap tersimpan.",
            "Saat belanja stok eceran seperti Minyak Goreng delapan belas liter, catat lewat Tambah Stok. Sumber Dana Pribadi terpilih otomatis agar uang laci kasir tidak terpotong, lalu stok bertambah dari enam jadi dua puluh empat liter.",
            "Kalau belanja dalam dus atau karung, cukup pilih Satuan Beli. Masukkan dua dus Indomie dua ratus tiga puluh dua ribu, stok otomatis dikonversi jadi delapan puluh bungkus dengan harga modal dua ribu sembilan ratus per bungkus, tanpa perlu hitung kalkulator lagi.",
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
            "Saat melayani pembeli, buka pemindai barcode langsung dari layar kasir. Arahkan ke kemasan Beras dan Minyak, bunyi bip, barang langsung masuk keranjang dan totalnya terhitung otomatis.",
            "Untuk barang curah seperti Bawang Merah, tinggal pilih berat cepat seperempat, setengah, atau satu kilo. Kalau beratnya tanggung, cukup ketik angka desimal misalnya nol koma tiga lima kilo, harganya langsung mengikuti harga per kilo.",
            "Pembeli masih ambil barang tambahan? Tahan notanya dulu. Keranjang tersimpan sementara tanpa memotong stok, jadi kasir bisa langsung melayani pembeli berikutnya tanpa antrean macet.",
            "Kalau ada tawar-menawar, potongan masuk rapi ke kolom Diskon tiga ribu sehingga total jadi seratus lima ribu. Begitu dibayar, struk lima puluh delapan milimeter siap dicetak, atau langsung dikirim lewat WhatsApp jika pembeli ingin struk digital.",
            "Semua transaksi tersimpan di Riwayat lengkap dengan nama kasir dan perangkatnya. Jika kasir mencoba membatalkan nota, aplikasi langsung meminta PIN pemilik lebih dulu agar pembukuan tetap terjaga.",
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
            "Ada sayur atau bumbu yang layu? Langsung catat di Catat Basi agar tidak jadi stok selisih. Masukkan setengah kilo Bawang Merah, stok otomatis terpotong jadi empat koma lima kilo dan kerugian modal enam belas ribu tercatat di riwayat produk.",
            "Untuk pemeriksaan fisik berkala, buka Stok Opname. Masukkan hasil timbangan asli Bawang Merah empat koma dua kilo, selisih susut nol koma tiga kilo langsung dihitung dan masuk ke catatan audit.",
            "Mau belanja ke pasar atau agen? Buka Daftar Belanja. Aplikasi sudah menggabungkan stok menipis dan barang paling laku lengkap dengan perkiraan dananya, tinggal centang lalu kirim daftarnya ke WhatsApp.",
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
            "Untuk layanan top-up dan tarik tunai, pindah ke bagian Saldo. Pemilik bisa memantau semua rekening agen seperti DANA dan BRI, atau menambahkan rekening baru kapan saja.",
            "Saat melayani top-up DANA lima puluh ribu plus biaya admin dua ribu, aplikasi langsung memperlihatkan perubahan uang laci dan saldo DANA sebelum disimpan. Begitu juga saat tarik tunai, kas dan saldo selalu sejalan.",
            "Kalau saldo DANA mulai menipis dan perlu diisi dari BRI, catat lewat Transfer Internal. Pindah lima ratus ribu dengan biaya bank dua ribu lima ratus, saldo kedua rekening tetap akurat, biaya bank tercatat, dan tidak ikut terhitung sebagai omzet.",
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
            "Semua catatan kasbon berkumpul dalam satu layar. Cukup saring piutang lebih dari empat belas hari, langsung terlihat tagihan Bu Sari yang sudah enam belas hari dan hampir menyentuh batas plafon dua ratus ribu.",
            "Buka rinciannya untuk melihat gabungan belanja toko dan jasa saldo. Pengingat sopan bisa langsung dikirim lewat WhatsApp, dan saat Bu Sari mencicil tunai delapan puluh lima ribu, sisa piutangnya turun ke seratus ribu sehingga batas plafonnya kembali aman.",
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
            "Menjelang tutup toko, buka Laporan. Grafik omzet tujuh hari, kerugian barang basi, dan laba bersih langsung terbaca jelas. Buka daftar Paling Laku atau Kurang Laku untuk melihat lima produk teratas sebagai acuan belanja berikutnya.",
            "Di bagian Rekap, setiap transaksi tercatat lengkap dengan kasir dan perangkat penginputnya. Sementara di bagian Audit, seluruh kejadian penting mulai dari ubah harga, stok opname, sampai sinkronisasi otomatis ke cloud tersimpan utuh.",
            "Saat Tutup Kas, ada uang laci yang disetor ke pemilik dua ratus ribu dan beli plastik lima belas ribu? Catat di Kas Operasional dan Setor Laci. Saldo kas otomatis menyesuaikan jadi lima ratus lima puluh ribu, cocok dengan uang fisik tanpa selisih.",
            "Terakhir, pembukuan bisa diekspor ke Excel atau PDF secara offline dan ringkasan tutup kas langsung dikirim ke WhatsApp pemilik. Tutup hari dengan Backup Terenkripsi yang juga bisa langsung dikirim ke WhatsApp. Data Toko Syifa aman, rapi, dan siap untuk besok.",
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
