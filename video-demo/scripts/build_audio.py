import json
import math
import os
import shutil
import subprocess
import wave
import numpy as np
from scipy.signal import butter, lfilter

ROOT = '/working_dir/c_c0433bea886374e9/POS-Syifa/video-demo'
AUDIO_DIR = os.path.join(ROOT, 'assets', 'audio')
TOOL_GEN = '/working_dir/c_c0433bea886374e9/user_uploaded_files/ttl=63d/tool_generated'
SR = 48000

os.makedirs(AUDIO_DIR, exist_ok=True)


def save_wav(path, stereo_float):
    clipped = np.clip(stereo_float, -1.0, 1.0)
    pcm = (clipped * 32767.0).astype(np.int16)
    with wave.open(path, 'wb') as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(SR)
        wf.writeframes(pcm.tobytes())


def load_wav_stereo(path):
    tmp = path + '.48k.wav'
    subprocess.run(
        ['ffmpeg', '-y', '-loglevel', 'error', '-i', path, '-ar', str(SR), '-ac', '2', tmp],
        check=True,
    )
    with wave.open(tmp, 'rb') as wf:
        frames = wf.readframes(wf.getnframes())
    os.remove(tmp)
    arr = np.frombuffer(frames, dtype=np.int16).astype(np.float32) / 32768.0
    return arr.reshape(-1, 2)


def make_sfx_whoosh():
    dur = 0.36
    t = np.linspace(0, dur, int(SR * dur), endpoint=False)
    rng = np.random.default_rng(42)
    noise = rng.normal(0, 1, len(t))
    b1, a1 = butter(2, [300 / (SR / 2), 1800 / (SR / 2)], btype='band')
    b2, a2 = butter(2, [900 / (SR / 2), 3600 / (SR / 2)], btype='band')
    w = lfilter(b1, a1, noise) * (1 - t / dur) + lfilter(b2, a2, noise) * (t / dur)
    env = np.sin(np.pi * t / dur) ** 1.6
    sig = (w * env * 0.45).astype(np.float32)
    return np.stack([sig, sig], axis=1)


def make_sfx_pop():
    dur = 0.11
    t = np.linspace(0, dur, int(SR * dur), endpoint=False)
    freq = 420 * np.exp(1.6 * (t / dur))
    phase = 2 * np.pi * np.cumsum(freq) / SR
    env = np.exp(-t * 36.0) * np.minimum(1.0, t / 0.004)
    sig = (np.sin(phase) * env * 0.48).astype(np.float32)
    return np.stack([sig, sig], axis=1)


def make_sfx_key_tap():
    dur = 0.045
    t = np.linspace(0, dur, int(SR * dur), endpoint=False)
    env = np.exp(-t * 95.0) * np.minimum(1.0, t / 0.002)
    sig = (0.65 * np.sin(2 * np.pi * 1150 * t) + 0.35 * np.sin(2 * np.pi * 2300 * t)) * env * 0.25
    sig = sig.astype(np.float32)
    return np.stack([sig, sig], axis=1)


def make_sfx_beep_scan():
    dur = 0.13
    t = np.linspace(0, dur, int(SR * dur), endpoint=False)
    env = np.minimum(1.0, t / 0.004) * np.minimum(1.0, (dur - t) / 0.012)
    sig = (0.75 * np.sin(2 * np.pi * 2450 * t) + 0.25 * np.sin(2 * np.pi * 4900 * t)) * env * 0.36
    sig = sig.astype(np.float32)
    return np.stack([sig, sig], axis=1)


def make_sfx_cha_ching():
    dur = 0.58
    t = np.linspace(0, dur, int(SR * dur), endpoint=False)
    e1 = np.exp(-t * 14.0) * (t < 0.22)
    t2 = np.maximum(0.0, t - 0.11)
    e2 = np.exp(-t2 * 7.5) * (t >= 0.11)
    s1 = (np.sin(2 * np.pi * 987.77 * t) + 0.4 * np.sin(2 * np.pi * 1975.53 * t)) * e1
    s2 = (
        np.sin(2 * np.pi * 1318.51 * t)
        + 0.45 * np.sin(2 * np.pi * 2637.02 * t)
        + 0.2 * np.sin(2 * np.pi * 3955.5 * t)
    ) * e2
    sig = ((s1 + s2) * 0.34).astype(np.float32)
    return np.stack([sig, sig], axis=1)


def compute_word_timings(vo_stereo, words, offset_sec):
    mono = np.mean(np.abs(vo_stereo), axis=1)
    win = int(SR * 0.02)
    n_bins = len(mono) // win
    energy = mono[: n_bins * win].reshape(n_bins, win).mean(axis=1)
    thresh = max(0.008, float(np.percentile(energy, 75)) * 0.12)
    active = np.where(energy > thresh)[0]
    start_bin = int(active[0]) if len(active) else 0
    end_bin = int(active[-1]) if len(active) else n_bins - 1
    speech_start = start_bin * 0.02
    speech_end = max(speech_start + 1.0, (end_bin + 1) * 0.02)

    weights = []
    for w in words:
        base = max(2, len(w.strip('.,!?;:')))
        if w.endswith(('.', '!', '?')):
            base += 5
        elif w.endswith((',', ':')):
            base += 2.5
        weights.append(float(base))
    total_w = sum(weights)
    span = speech_end - speech_start

    cur = offset_sec + speech_start
    result = []
    for w, wt in zip(words, weights):
        dur = span * (wt / total_w)
        result.append({'word': w, 'start': round(cur, 3), 'end': round(cur + dur, 3)})
        cur += dur
    return result, round(offset_sec + speech_end, 3)


def overlay(buf, clip, start_sec, gain=1.0):
    idx = int(start_sec * SR)
    if idx >= len(buf):
        return
    end = min(len(buf), idx + len(clip))
    buf[idx:end] += clip[: end - idx] * gain


def main():
    sfx = {
        'whoosh': make_sfx_whoosh(),
        'pop': make_sfx_pop(),
        'key_tap': make_sfx_key_tap(),
        'beep_scan': make_sfx_beep_scan(),
        'cha_ching': make_sfx_cha_ching(),
    }
    for name, arr in sfx.items():
        save_wav(os.path.join(AUDIO_DIR, f'sfx_{name}.wav'), arr)

    bgm_src = os.path.join(TOOL_GEN, 'sunlight_on_white_oak.mp4')
    bgm_wav = os.path.join(AUDIO_DIR, 'bgm_lofi_pop.wav')
    subprocess.run(
        ['ffmpeg', '-y', '-loglevel', 'error', '-i', bgm_src, '-vn', '-ar', str(SR), '-ac', '2', bgm_wav],
        check=True,
    )
    bgm = load_wav_stereo(bgm_wav)

    parts = [
        {
            'id': 'part1',
            'slug': 'v2_part1_katalog_stok_fefo',
            'vo_file': 'vo_v2_part1_katalog_stok_fefo.wav',
            'bumper_sec': 2.2,
            'tail_sec': 1.8,
            'script': 'Halo Kak Syifa! Di bagian satu dari lima ini, kita lihat cara kelola katalog produk dan batch stok kadaluarsa di POS-Syifa versi baru. Mulai dari buka aplikasi, masuk ke tab Laporan dan Kelola, lalu pilih Kelola Produk. Pertama, tambah produk ber-barcode: ketuk Tambah Produk, tekan tombol Scan di kolom barcode, kamera langsung mengisi kode Kopi Kapal Api otomatis. Tinggal ketik nama, pilih kategori Minuman, satuan pcs, harga dua ribu lima ratus rupiah, lalu simpan. Kedua, untuk produk tanpa barcode seperti sayuran, ketuk Tambah Produk lagi, ketik Bawang Merah, kategori Sayuran dan Ikan, pilih satuan kilogram, harga empat puluh ribu per kilo, pasang foto produk, isi stok awal lima kilo dengan tanggal kadaluarsa tujuh hari lagi. Hasilnya langsung tampil dengan foto dan tanda Segera Exp warna amber. Untuk kulakan baru, ketuk tombol Stok pada Minyak Goreng satu liter, masukkan delapan belas liter beserta tanggal kadaluarsanya. Daftar batch otomatis tersusun berdasarkan kadaluarsa terdekat dengan sistem FEFO. Produk juga gampang diubah atau dihapus kapan saja. Katalog rapi, stok aman!',
            'sfx_events': [
                (0.15, 'whoosh', 0.8),
                (6.5, 'pop', 0.75),
                (11.0, 'pop', 0.75),
                (16.5, 'pop', 0.75),
                (19.2, 'beep_scan', 0.9),
                (23.0, 'key_tap', 0.7),
                (23.3, 'key_tap', 0.7),
                (23.6, 'key_tap', 0.7),
                (29.0, 'cha_ching', 0.8),
                (34.5, 'pop', 0.75),
                (37.5, 'key_tap', 0.7),
                (37.8, 'key_tap', 0.7),
                (47.0, 'cha_ching', 0.85),
                (54.0, 'whoosh', 0.75),
                (56.5, 'pop', 0.8),
                (63.0, 'cha_ching', 0.85),
                (69.5, 'pop', 0.75),
            ],
        },
        {
            'id': 'part2',
            'slug': 'v2_part2_kasir_toko_pecahan',
            'vo_file': 'vo_v2_part2_kasir_toko_pecahan.wav',
            'bumper_sec': 2.2,
            'tail_sec': 1.8,
            'script': 'Lanjut ke bagian dua dari lima, alur lengkap Kasir Toko dengan qty pecahan dan pembayaran tunai, Kak Syifa. Mulai dari keranjang yang masih kosong, ketuk tombol Scan Barcode di bawah. Scan Beras Ramos lima kilo, lanjut Minyak Goreng satu liter, lalu scan Indomie Goreng dua kali, jumlahnya langsung naik jadi dua otomatis. Sekarang kalau pembeli mau beli sayuran tanpa barcode, ketuk kolom pencarian lalu ketik kata Bawang. Ketuk kartu Bawang Merah, langsung muncul jendela Pilih Berat dan Qty. Pilih tombol cepat seperempat kilo, harga otomatis terhitung sepuluh ribu rupiah dari tarif empat puluh ribu per kilo, lalu tambah ke keranjang. Lanjut ketuk Kangkung Segar satu ikat lima ribu rupiah. Sekarang ketuk tombol Bayar. Di layar Checkout, semua komponen tampil jelas: rincian item pecahan nol koma dua lima kilo, kolom Diskon Transaksi rupiah, baris Subtotal dan Total Bayar seratus delapan ribu rupiah, serta pilihan Tunai, Transfer, dan Kasbon. Pembeli bayar tunai seratus lima puluh ribu, kembalian empat puluh dua ribu rupiah langsung terhitung. Simpan transaksi, Omzet tercatat seratus delapan ribu dan Kas Tunai naik jadi enam ratus delapan ribu rupiah!',
            'sfx_events': [
                (0.15, 'whoosh', 0.8),
                (9.0, 'pop', 0.75),
                (12.2, 'beep_scan', 0.9),
                (14.8, 'beep_scan', 0.9),
                (17.2, 'beep_scan', 0.9),
                (18.6, 'beep_scan', 0.95),
                (25.0, 'pop', 0.75),
                (27.0, 'key_tap', 0.7),
                (27.25, 'key_tap', 0.7),
                (27.5, 'key_tap', 0.7),
                (27.75, 'key_tap', 0.7),
                (31.0, 'whoosh', 0.75),
                (34.5, 'pop', 0.85),
                (40.0, 'pop', 0.8),
                (44.5, 'pop', 0.8),
                (48.0, 'whoosh', 0.75),
                (63.0, 'pop', 0.8),
                (69.5, 'cha_ching', 0.95),
            ],
        },
        {
            'id': 'part3',
            'slug': 'v2_part3_jasa_saldo',
            'vo_file': 'vo_v2_part3_jasa_saldo.wav',
            'bumper_sec': 2.2,
            'tail_sec': 1.8,
            'script': 'Masuk ke bagian tiga dari lima, menu Jasa Saldo untuk Top-Up dan Tarik Tunai yang terpisah rapi dari omzet toko, Kak Syifa. Dari Kasir Toko, kita pindah ke tab Jasa Saldo di menu bawah, warna penanda langsung berubah biru agar kasir tidak tertukar. Pertama, pelanggan mau Top-Up DANA lima puluh ribu rupiah dengan biaya admin dua ribu rupiah. Pilih sumber saldo DANA yang saldonya satu juta lima ratus ribu, ketik pokok lima puluh ribu dan admin dua ribu, lalu pilih metode bayar Tunai. Opsi Kasbon juga terlihat jelas jika pelanggan bayar nanti. Sebelum simpan, kotak Preview Dampak langsung menghitung otomatis: Kas Tunai naik lima puluh dua ribu menjadi enam ratus enam puluh ribu, Saldo DANA turun jadi satu juta empat ratus lima puluh ribu, dan Laba Jasa tercatat dua ribu rupiah. Ketuk simpan. Kedua, ganti ke tab Tarik Tunai, pilih DANA, ketik seratus ribu rupiah dengan admin tiga ribu. Preview langsung membalik aliran: Saldo DANA naik jadi satu juta lima ratus lima puluh ribu, Kas Tunai keluar sembilan puluh tujuh ribu menjadi lima ratus enam puluh tiga ribu, dan total Laba Jasa menjadi lima ribu rupiah. Semua saldo pasti cocok!',
            'sfx_events': [
                (0.15, 'whoosh', 0.8),
                (10.5, 'whoosh', 0.75),
                (12.0, 'pop', 0.8),
                (22.5, 'pop', 0.75),
                (27.0, 'key_tap', 0.7),
                (27.3, 'key_tap', 0.7),
                (31.0, 'pop', 0.75),
                (48.5, 'cha_ching', 0.9),
                (51.5, 'whoosh', 0.75),
                (53.0, 'pop', 0.8),
                (56.5, 'key_tap', 0.7),
                (56.8, 'key_tap', 0.7),
                (70.5, 'cha_ching', 0.95),
            ],
        },
        {
            'id': 'part4',
            'slug': 'v2_part4_kasbon_diskon_callback',
            'vo_file': 'vo_v2_part4_kasbon_diskon_callback.wav',
            'bumper_sec': 2.2,
            'tail_sec': 1.8,
            'script': 'Sekarang bagian empat dari lima, alur Kasbon dengan diskon transaksi dan penelusuran detail transaksi asal, Kak Syifa. Pertama di Kasir Toko, Bu Sari belanja Ikan Lele Segar satu kilo dua puluh delapan ribu ditambah Minyak Goreng delapan belas ribu, subtotal empat puluh enam ribu rupiah. Di layar Checkout, kita ketik Diskon Transaksi seribu rupiah, Total Bayar langsung turun jadi empat puluh lima ribu rupiah. Pilih metode Kasbon, pilih pelanggan Bu Sari, lalu catat. Kedua, kita pindah ke tab Jasa Saldo. Bu Sari juga Top-Up DANA lima puluh ribu dengan admin dua ribu rupiah secara Kasbon. Total tagihan Bu Sari kini sembilan puluh tujuh ribu rupiah, saldo DANA turun jadi satu juta lima ratus ribu, dan Laba Jasa bertambah dua ribu menjadi tujuh ribu. Sekarang buka tab Kasbon lalu ketuk nama Bu Sari. Kedua catatan langsung tampil dengan penanda jelas Kasir Toko dan Jasa Saldo. Ketuk Lihat Detail Transaksi pada Kasir Toko untuk cek daftar item dan diskon seribu rupiah, lalu cek juga detail Jasa Saldo DANA. Saat Bu Sari bayar cicil empat puluh tujuh ribu masuk Kas Tunai, sisa tagihan otomatis menjadi lima puluh ribu rupiah dan Kas Tunai naik ke enam ratus sepuluh ribu rupiah!',
            'sfx_events': [
                (0.15, 'whoosh', 0.8),
                (14.5, 'pop', 0.75),
                (18.0, 'key_tap', 0.7),
                (18.25, 'key_tap', 0.7),
                (18.5, 'key_tap', 0.7),
                (23.5, 'pop', 0.8),
                (26.5, 'cha_ching', 0.85),
                (29.0, 'whoosh', 0.75),
                (35.0, 'pop', 0.8),
                (39.0, 'cha_ching', 0.85),
                (44.5, 'whoosh', 0.75),
                (47.5, 'pop', 0.8),
                (53.5, 'pop', 0.8),
                (60.5, 'pop', 0.8),
                (65.0, 'whoosh', 0.75),
                (70.5, 'cha_ching', 0.95),
            ],
        },
        {
            'id': 'part5',
            'slug': 'v2_part5_offline_laporan_struk58mm',
            'vo_file': 'vo_v2_part5_offline_laporan_struk58mm.wav',
            'bumper_sec': 2.2,
            'tail_sec': 2.0,
            'script': 'Terakhir bagian lima dari lima, keunggulan offline multi HP, Laporan Harian yang akurat seratus persen, dan simulasi cetak struk lima puluh delapan milimeter, Kak Syifa. Saat internet mati, dua HP kasir tetap jalan lancar. HP satu mencatat penjualan sembako lima puluh ribu rupiah tunai, sementara HP dua mencatat Top-Up BRI seratus ribu rupiah dengan admin lima ribu rupiah tunai. Begitu internet kembali aktif, kedua HP langsung sinkron otomatis saling melengkapi tanpa menimpa data. Sekarang buka tab Laporan dan Kelola untuk melihat Laporan Harian Pemilik. Seluruh angka dari bagian satu hingga lima cocok seratus persen: Omzet Toko dua ratus tiga ribu rupiah, Laba Jasa Saldo dua belas ribu rupiah, Kas Tunai tujuh ratus enam puluh lima ribu rupiah, Kasbon aktif lima puluh ribu rupiah, dan total Saldo Digital tiga juta empat ratus ribu rupiah dari DANA satu juta lima ratus ribu ditambah BRI satu juta sembilan ratus ribu. Untuk bukti transaksi, ketuk Cetak Struk Bluetooth lima puluh delapan milimeter. Pratinjau kertas struk Toko Syifa tampil lengkap dengan item pecahan, diskon, dan kembalian, lalu ketuk Simulasi Cetak Bluetooth dan struk siap tercetak rapi. Terima kasih Kak Syifa!',
            'sfx_events': [
                (0.15, 'whoosh', 0.8),
                (13.0, 'pop', 0.8),
                (18.5, 'pop', 0.8),
                (25.0, 'whoosh', 0.85),
                (28.0, 'cha_ching', 0.85),
                (33.5, 'whoosh', 0.8),
                (40.0, 'pop', 0.75),
                (61.5, 'pop', 0.85),
                (65.0, 'whoosh', 0.75),
                (73.0, 'cha_ching', 0.95),
            ],
        },
    ]

    timings_out = {}
    for p in parts:
        vo_src = os.path.join(TOOL_GEN, p['vo_file'])
        vo_dst = os.path.join(AUDIO_DIR, p['vo_file'])
        shutil.copy2(vo_src, vo_dst)
        vo = load_wav_stereo(vo_dst)
        peak = float(np.max(np.abs(vo))) or 1.0
        vo = vo * (0.84 / peak)

        vo_dur = len(vo) / SR
        total_dur = round(p['bumper_sec'] + vo_dur + p['tail_sec'], 2)
        total_samples = int(total_dur * SR)

        reps = math.ceil(total_samples / len(bgm))
        bgm_track = np.tile(bgm, (reps, 1))[:total_samples].copy()
        vo_padded = np.zeros((total_samples, 2), dtype=np.float32)
        overlay(vo_padded, vo, p['bumper_sec'], gain=1.0)

        vo_env = np.mean(np.abs(vo_padded), axis=1)
        win = int(SR * 0.15)
        kernel = np.ones(win, dtype=np.float32) / win
        smooth_env = np.convolve(vo_env, kernel, mode='same')
        duck_factor = np.clip(smooth_env / 0.04, 0.0, 1.0)
        bgm_gain = 0.125 * (1.0 - 0.50 * duck_factor)
        fi = int(SR * 0.5)
        fo = int(SR * 1.4)
        bgm_gain[:fi] *= np.linspace(0.0, 1.0, fi)
        bgm_gain[-fo:] *= np.linspace(1.0, 0.0, fo)
        bgm_track *= bgm_gain[:, None]

        mix = bgm_track + vo_padded
        for t_sec, sfx_name, gain in p['sfx_events']:
            overlay(mix, sfx[sfx_name], t_sec, gain=gain)

        mix_path = os.path.join(AUDIO_DIR, f"mix_{p['slug']}.wav")
        save_wav(mix_path, mix)

        words = p['script'].split()
        word_timings, speech_end = compute_word_timings(vo, words, p['bumper_sec'])
        timings_out[p['id']] = {
            'slug': p['slug'],
            'duration': total_dur,
            'vo_start': p['bumper_sec'],
            'vo_end': speech_end,
            'mix_wav': mix_path,
            'words': word_timings,
        }
        print(f"{p['id']}: dur={total_dur:.2f}s (vo={vo_dur:.2f}s), words={len(word_timings)}")

    with open(os.path.join(ROOT, 'assets', 'timings_v2.json'), 'w', encoding='utf-8') as f:
        json.dump(timings_out, f, ensure_ascii=False, indent=2)


if __name__ == '__main__':
    main()
