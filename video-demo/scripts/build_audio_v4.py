import json
import os
import re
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


def spoken_weight(text):
    base = len(re.sub(r'[^a-zA-Z0-9]', '', text))
    commas = text.count(',') + text.count(':')
    return max(3.0, base + commas * 4.0)


def align_sentences_and_words(vo_stereo, script, offset_sec):
    mono = np.mean(vo_stereo, axis=1)
    dur = len(mono) / SR
    hop = int(SR * 0.01)
    n_frames = len(mono) // hop
    rms = np.sqrt(np.mean(mono[: n_frames * hop].reshape(n_frames, hop) ** 2, axis=1))
    rms_s = np.convolve(rms, np.ones(3) / 3.0, mode='same')
    thresh = max(0.006, float(np.percentile(rms_s, 80)) * 0.06)

    active = np.where(rms_s >= thresh)[0]
    sp_start = float(active[0]) * 0.01 if len(active) else 0.0
    sp_end = float(active[-1] + 1) * 0.01 if len(active) else dur

    is_silent = rms_s < thresh
    pauses = []
    i = 0
    while i < len(is_silent):
        if is_silent[i]:
            j = i
            while j < len(is_silent) and is_silent[j]:
                j += 1
            ps, pe = i * 0.01, j * 0.01
            pd = pe - ps
            if pd >= 0.22 and ps > sp_start + 0.45 and pe < sp_end - 0.45:
                pauses.append((ps, pe, pd))
            i = j
        else:
            i += 1

    sents = [s.strip() for s in re.split(r'(?<=[.!?])\s+', script.strip()) if s.strip()]
    weights = [spoken_weight(s) for s in sents]
    total_w = sum(weights)
    total_span = sp_end - sp_start
    exp_durs = [total_span * (w / total_w) for w in weights]

    nodes = [(sp_start, sp_start, 0.0)] + pauses + [(sp_end, sp_end, 0.0)]
    N = len(sents)
    M = len(nodes)
    INF = 1e18
    dp = [[INF] * M for _ in range(N + 1)]
    parent = [[-1] * M for _ in range(N + 1)]
    dp[0][0] = 0.0

    for k in range(1, N + 1):
        exp_d = exp_durs[k - 1]
        for j in range(1, M):
            if k < N and j == M - 1:
                continue
            if k == N and j != M - 1:
                continue
            end_t = nodes[j][0]
            pause_bonus = min(nodes[j][2], 0.9) * 0.85 if k < N else 0.0
            for prev in range(0, j):
                if dp[k - 1][prev] >= INF:
                    continue
                start_t = nodes[prev][1]
                act_d = end_t - start_t
                if act_d <= 0.4:
                    continue
                rel_err = (act_d - exp_d) / max(1.5, exp_d)
                cost = (rel_err ** 2) * 4.5 + abs(act_d - exp_d) * 0.08 - pause_bonus
                cand = dp[k - 1][prev] + cost
                if cand < dp[k][j]:
                    dp[k][j] = cand
                    parent[k][j] = prev

    chosen = [M - 1]
    cur = M - 1
    for k in range(N, 0, -1):
        cur = parent[k][cur]
        chosen.append(cur)
    chosen.reverse()

    sentences_out = []
    words_out = []
    for k in range(N):
        s_start = offset_sec + nodes[chosen[k]][1]
        s_end = offset_sec + nodes[chosen[k + 1]][0]
        s_text = sents[k]
        sentences_out.append({
            'idx': k + 1,
            'start': round(s_start, 3),
            'end': round(s_end, 3),
            'text': s_text,
        })
        s_words = s_text.split()
        w_weights = []
        for w in s_words:
            base = max(2.0, float(len(w.strip('.,!?;:'))))
            if w.endswith((',', ':')):
                base += 2.5
            w_weights.append(base)
        tw = sum(w_weights)
        span = max(0.2, s_end - s_start)
        wc = s_start
        for w, wt in zip(s_words, w_weights):
            wd = span * (wt / tw)
            words_out.append({'word': w, 'start': round(wc, 3), 'end': round(wc + wd, 3)})
            wc += wd

    return sentences_out, words_out, round(offset_sec + sp_end, 3)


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
    bgm_wav = os.path.join(AUDIO_DIR, 'bgm_lofi_pop.wav')
    bgm = load_wav_stereo(bgm_wav)

    parts = [
        {
            'id': 'part1',
            'slug': 'v4_part1_katalog_pengaturan',
            'vo_path': os.path.join(TOOL_GEN, 'vo_v3_part1_katalog_pengaturan.wav'),
            'bumper_sec': 2.0,
            'tail_sec': 1.8,
            'script': 'Halo, selamat datang di panduan POS Syifa untuk Toko Syifa. Di bagian pertama ini, kita atur dulu identitas toko, printer thermal, dan katalog produk. Masuk ke tab Laporan dan Kelola, lalu ketuk ikon pengaturan di pojok kanan atas. Di sini kamu bisa isi nama toko, alamat, nomor WhatsApp, dan memilih printer thermal Bluetooth yang terhubung, seperti RPP02N lima puluh delapan milimeter, lalu tekan Simpan Pengaturan. Sekarang kita pindah ke sub tab Kelola Produk. Di bagian atas langsung terlihat tiga ringkasan cepat: total produk, barang segera kadaluarsa, dan stok menipis. Tekan tombol Tambah Produk. Perhatikan layar katalog di belakang tetap terlihat hidup sehingga konteks tidak hilang. Ketuk Scan untuk memindai barcode Kopi Kapal Api, isi nama, harga dua ribu lima ratus rupiah, lalu simpan. Untuk produk timbangan tanpa barcode seperti Bawang Merah, pilih kategori Sayur dan satuan kilogram, masukkan stok lima kilogram dan tanggal kadaluarsa tujuh hari lagi. Terakhir, untuk stok masuk baru seperti Minyak Goreng satu liter, cukup tekan Restock Batch, tambah delapan belas liter, dan sistem FEFO otomatis mencatat batch terlama agar keluar lebih dulu. Semua tersimpan rapi offline di HP.',
            'sfx_rel': [
                (0, 0.0, 'whoosh', 0.8),
                (3, 0.82, 'pop', 0.8),
                (4, 0.90, 'cha_ching', 0.85),
                (5, 0.35, 'whoosh', 0.75),
                (7, 0.65, 'pop', 0.8),
                (9, 0.25, 'beep_scan', 0.95),
                (9, 0.92, 'cha_ching', 0.85),
                (10, 0.92, 'cha_ching', 0.85),
                (11, 0.45, 'pop', 0.8),
                (11, 0.94, 'cha_ching', 0.85),
            ],
        },
        {
            'id': 'part2',
            'slug': 'v4_part2_kasir_toko_scan_cart_filter',
            'vo_path': os.path.join(AUDIO_DIR, 'vo_v4_part2.wav'),
            'bumper_sec': 2.0,
            'tail_sec': 1.8,
            'script': 'Bagian dua: Kasir Toko yang cepat, rapi, dan nyaman dipakai di toko harian. Ketuk tombol Scan di tengah navigasi bawah untuk membuka kamera pemindai barcode. Arahkan kamera ke barcode Beras lima kilogram enam puluh delapan ribu rupiah dan Minyak Goreng satu liter delapan belas ribu rupiah. Setelah dipindai, panel keranjang langsung muncul halus dari bawah layar. Tambahkan Indomie dua bungkus tujuh ribu rupiah, lalu ketuk Bawang Merah seperempat kilogram sepuluh ribu rupiah yang juga punya input berat kustom. Untuk barang eceran non-katalog, ketuk Nominal Bebas dan masukkan Kangkung lima ribu rupiah. Ketuk panel keranjang untuk membuka daftar belanja dan atur jumlah tiap barang lewat tombol minus dan plus melingkar. Lanjut ketuk Bayar untuk membuka ringkasan pesanan lengkap dengan kolom Diskon Transaksi yang selalu terlihat. Subtotal seratus delapan ribu rupiah, diskon nol rupiah, lalu pilih uang cepat seratus lima puluh ribu rupiah dengan kembalian empat puluh dua ribu rupiah. Transaksi tersimpan dan Kas Tunai langsung naik menjadi enam ratus delapan ribu rupiah. Pindah ke tab Riwayat untuk mencari nota berdasarkan nama barang, pelanggan, tanggal, kategori, atau status bayar, lengkap dengan Struk lima puluh delapan milimeter dan tombol Batalkan.',
            'sfx_rel': [
                (0, 0.0, 'whoosh', 0.8),
                (2, 0.30, 'pop', 0.85),        # Ketuk tombol Scan di tengah
                (3, 0.32, 'beep_scan', 0.95),  # Scan Beras 5kg
                (3, 0.72, 'beep_scan', 0.95),  # Scan Minyak 1L
                (4, 0.38, 'whoosh', 0.75),     # Panel keranjang slide-up halus
                (5, 0.25, 'pop', 0.8),         # Indomie x2
                (5, 0.65, 'pop', 0.8),         # Bawang Merah 1/4 kg
                (6, 0.45, 'pop', 0.8),         # Nominal Bebas Kangkung
                (7, 0.28, 'whoosh', 0.75),     # Expand keranjang
                (7, 0.72, 'key_tap', 0.8),     # Stepper - / +
                (8, 0.25, 'whoosh', 0.8),      # Ketuk Bayar -> Checkout
                (9, 0.62, 'pop', 0.85),        # Uang cepat Rp150rb
                (10, 0.25, 'cha_ching', 0.95), # Transaksi tersimpan
                (11, 0.20, 'whoosh', 0.75),    # Pindah ke tab Riwayat
            ],
        },
        {
            'id': 'part3',
            'slug': 'v4_part3_jasa_saldo_dropdown_kelola_filter',
            'vo_path': os.path.join(AUDIO_DIR, 'vo_v4_part3.wav'),
            'bumper_sec': 2.0,
            'tail_sec': 1.8,
            'script': 'Bagian tiga: Jasa Saldo untuk melayani Top-Up e-wallet dan Tarik Tunai BRILink tanpa salah hitung. Di bagian atas, pilih sumber saldo cukup lewat dropdown praktis, misalnya DANA dengan saldo satu juta lima ratus ribu rupiah. Jika perlu menambah sumber dana baru atau top-up modal, ketuk tombol Kelola Sumber di sampingnya untuk membuka daftar DANA dan BRI secara langsung. Kembali ke formulir, masukkan Top-Up DANA lima puluh ribu rupiah dengan biaya admin dua ribu rupiah metode Tunai. Ringkasan dampak langsung tampil otomatis, lalu simpan agar Kas Tunai menjadi enam ratus enam puluh ribu rupiah, saldo DANA satu juta empat ratus lima puluh ribu rupiah, dan Laba Jasa dua ribu rupiah. Selanjutnya pindah ke tab Tarik Tunai, masukkan seratus ribu rupiah dengan biaya admin tiga ribu rupiah. Setelah disimpan, Kas Tunai berkurang menjadi lima ratus enam puluh tiga ribu rupiah, saldo DANA naik menjadi satu juta lima ratus lima puluh ribu rupiah, dan Laba Jasa lima ribu rupiah. Gulir ke bawah ke Transaksi Jasa Saldo Hari Ini untuk memfilter riwayat berdasarkan sumber dana, jenis layanan, metode bayar, atau tanggal.',
            'sfx_rel': [
                (0, 0.0, 'whoosh', 0.8),
                (2, 0.45, 'pop', 0.8),         # Dropdown sumber saldo
                (3, 0.50, 'whoosh', 0.8),      # Ketuk Kelola Sumber -> modal
                (4, 0.35, 'key_tap', 0.75),    # Input Top-Up DANA 50rb
                (5, 0.45, 'cha_ching', 0.9),   # Simpan Top-Up DANA
                (6, 0.28, 'whoosh', 0.75),     # Pindah ke Tarik Tunai
                (7, 0.15, 'cha_ching', 0.9),   # Simpan Tarik Tunai
                (8, 0.25, 'pop', 0.75),        # Filter Transaksi Jasa Saldo
            ],
        },
        {
            'id': 'part4',
            'slug': 'v4_part4_kasbon_konsisten_pagination_filter',
            'vo_path': os.path.join(AUDIO_DIR, 'vo_v4_part4.wav'),
            'bumper_sec': 2.0,
            'tail_sec': 1.8,
            'script': 'Bagian empat: pencatatan Kasbon terpadu dari Kasir Toko dan Jasa Saldo dengan tampilan menu yang konsisten. Di Kasir Toko, masukkan Ikan Lele satu kilogram dua puluh delapan ribu rupiah dan Minyak Goreng delapan belas ribu rupiah, beri diskon seribu rupiah, lalu pilih metode Kasbon untuk Bu Sari sebesar empat puluh lima ribu rupiah. Lanjut ke Jasa Saldo dengan dropdown sumber dana yang sama, catat Top-Up DANA lima puluh ribu rupiah plus admin dua ribu rupiah sebagai Kasbon Bu Sari. Saldo DANA menjadi satu juta lima ratus ribu rupiah, Laba Jasa tujuh ribu rupiah, dan total Kasbon aktif sembilan puluh tujuh ribu rupiah. Buka tab Kasbon: Daftar Piutang Pelanggan kini memakai pagination tiga nama per halaman agar daftar aktivitas harian tetap langsung terlihat di layar. Di bawahnya, saring Aktivitas Kasbon dan Cicilan Hari Ini lewat pencarian pelanggan, jenis transaksi, status lunas, atau tanggal. Ketuk kartu Bu Sari untuk melihat rincian tagihan dan kirim pengingat WhatsApp dalam satu sentuhan. Saat Bu Sari mencicil empat puluh tujuh ribu rupiah tunai, sisa Kasbon otomatis menjadi lima puluh ribu rupiah dan Kas Tunai naik menjadi enam ratus sepuluh ribu rupiah.',
            'sfx_rel': [
                (0, 0.0, 'whoosh', 0.8),
                (2, 0.88, 'cha_ching', 0.85),  # Simpan Kasbon Toko Rp45rb
                (3, 0.82, 'cha_ching', 0.85),  # Simpan Kasbon Jasa Rp52rb
                (5, 0.20, 'whoosh', 0.8),      # Buka tab Kasbon + pagination
                (6, 0.35, 'pop', 0.75),        # Filter Aktivitas Kasbon Harian
                (7, 0.25, 'pop', 0.8),         # Ketuk kartu Bu Sari + WA
                (8, 0.45, 'cha_ching', 0.95),  # Cicilan Rp47rb -> Sisa Rp50rb
            ],
        },
        {
            'id': 'part5',
            'slug': 'v4_part5_sync_laporan_tutupkas_struk',
            'vo_path': os.path.join(TOOL_GEN, 'vo_v3_part5_sync_laporan_tutupkas_struk.wav'),
            'bumper_sec': 2.0,
            'tail_sec': 2.0,
            'script': 'Di bagian kelima, kita lihat kekuatan sinkronisasi dua HP offline ke online, laporan harian lengkap, tutup kas, hingga cetak struk thermal lima puluh delapan milimeter. Saat internet mati, HP satu tetap lancar melayani belanja sembako lima puluh ribu rupiah, sementara HP dua tetap bisa memproses top up BRI seratus ribu rupiah plus admin lima ribu rupiah. Keduanya tersimpan aman secara lokal. Begitu internet menyala, kedua HP otomatis sinkron. Perhatikan layar keduanya: daftar transaksi di HP satu dan HP dua kini kompak menampilkan kedua transaksi secara lengkap dengan lencana HP satu, HP dua, dan status Tersinkron. Sekarang buka tab Laporan dan Kelola. Kamu bisa ganti periode Hari Ini, tujuh hari, atau bulan ini. Ringkasan menampilkan omzet toko dua ratus tiga ribu rupiah, estimasi laba kotor toko, laba jasa saldo dua belas ribu rupiah, kas tunai tujuh ratus enam puluh lima ribu rupiah, kasbon lima puluh ribu rupiah, dan saldo digital tiga juta empat ratus ribu rupiah. Ada tombol Kas Masuk atau Keluar untuk catat biaya operasional, tombol Tutup Kas untuk mencocokkan uang fisik laci dengan sistem, blok Perlu Perhatian untuk barang segera kadaluarsa dan stok menipis, tiga produk terlaris, serta daftar transaksi lengkap dengan filter. Terakhir, saat mencetak nota, pratinjau struk lima puluh delapan milimeter menampilkan status printer Bluetooth RPP02N terhubung, tombol Ganti Printer, Bagikan WhatsApp, dan Cetak Struk Bluetooth yang langsung mencetak struk rapi untuk pelanggan. Toko Syifa kini siap beroperasi lebih cepat, akurat, dan tenang.',
            'sfx_rel': [
                (0, 0.0, 'whoosh', 0.8),
                (2, 0.35, 'pop', 0.75),
                (2, 0.78, 'pop', 0.75),
                (4, 0.65, 'cha_ching', 0.9),
                (6, 0.50, 'whoosh', 0.8),
                (9, 0.32, 'pop', 0.8),
                (10, 0.20, 'whoosh', 0.8),
                (10, 0.78, 'cha_ching', 0.95),
            ],
        },
    ]

    timings_out = {}
    for p in parts:
        vo = load_wav_stereo(p['vo_path'])
        vo_dur = len(vo) / SR
        total_dur = round(p['bumper_sec'] + vo_dur + p['tail_sec'], 2)
        total_samples = int(total_dur * SR)

        sentences, word_timings, speech_end = align_sentences_and_words(vo, p['script'], p['bumper_sec'])

        buf = np.zeros((total_samples, 2), dtype=np.float32)
        reps = (total_samples // len(bgm)) + 2
        bgm_full = np.tile(bgm, (reps, 1))[:total_samples]
        env_bgm = np.full(total_samples, 0.14, dtype=np.float32)
        vo_start_i = int(p['bumper_sec'] * SR)
        vo_end_i = min(total_samples, vo_start_i + len(vo))
        env_bgm[vo_start_i:vo_end_i] = 0.068
        fade_in = int(0.8 * SR)
        fade_out = int(1.6 * SR)
        env_bgm[:fade_in] *= np.linspace(0.0, 1.0, fade_in, dtype=np.float32)
        env_bgm[-fade_out:] *= np.linspace(1.0, 0.0, fade_out, dtype=np.float32)
        buf += bgm_full * env_bgm[:, None]

        vo_peak = float(np.max(np.abs(vo))) or 1.0
        vo_norm = vo * (0.86 / vo_peak)
        overlay(buf, vo_norm, p['bumper_sec'], gain=1.0)

        for s_idx, frac, name, gain in p['sfx_rel']:
            if s_idx == 0:
                ts = 0.15
            else:
                s_obj = sentences[s_idx - 1]
                ts = s_obj['start'] + frac * (s_obj['end'] - s_obj['start'])
            overlay(buf, sfx[name], ts, gain=gain * 0.42)

        peak = float(np.max(np.abs(buf)))
        if peak > 0.96:
            buf *= 0.96 / peak

        out_wav = os.path.join(AUDIO_DIR, f"mix_{p['slug']}.wav")
        save_wav(out_wav, buf)

        timings_out[p['id']] = {
            'slug': p['slug'],
            'total_duration': total_dur,
            'bumper_sec': p['bumper_sec'],
            'vo_duration': round(vo_dur, 3),
            'speech_end': speech_end,
            'sentences': sentences,
            'word_timings': word_timings,
        }
        print(f"V4 SYNC-MIXED {p['slug']}: total={total_dur:.2f}s, sentences={len(sentences)}, words={len(word_timings)}")
        for s in sentences:
            print(f"  S{s['idx']:02d} [{s['start']:5.2f} - {s['end']:5.2f}] {s['text'][:68]}")

    timings_path = os.path.join(ROOT, 'assets', 'timings_v4.json')
    with open(timings_path, 'w', encoding='utf-8') as f:
        json.dump(timings_out, f, ensure_ascii=False, indent=2)
    print('WROTE:', timings_path)


if __name__ == '__main__':
    main()
