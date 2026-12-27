#!/usr/bin/env python3
"""Build V5 audio mixes (6 episodes) with warm bgm_lofi_pop.wav + auto-ducking + UI SFX + DP silence-pause aligned timings_v5.json."""
import json
import os
import shutil
import subprocess
import wave
from pathlib import Path

import numpy as np
from scipy.signal import butter, lfilter

ROOT = Path("/working_dir/c_c0433bea886374e9/POS-Syifa")
TOOL_GEN = Path("/working_dir/c_c0433bea886374e9/user_uploaded_files/ttl=63d/tool_generated")
AUDIO_DIR = ROOT / "video-demo/assets/audio"
AUDIO_DIR.mkdir(parents=True, exist_ok=True)
TIMINGS_OUT = ROOT / "video-demo/assets/timings_v5.json"

SR = 48000
LEAD_IN = 1.4
OUTRO_PAD = 2.4

EPISODES = {
    "ep1": {
        "title": "Ep 1: Profil Kasir, Produk & Restok FEFO",
        "vo": "vo_v5b_ep1.wav",
        "scenes": [
            "Mulai dari menu Pengaturan di tab Laporan. Pilih akun kasir Syifa, beri nama perangkat hape satu utama, lalu cek printer lima puluh delapan milimeter sudah terhubung.",
            "Menu kelola produk sekarang ada di dalam tab Toko, sejajar dengan Katalog dan Riwayat. Saring barang yang hampir basi lewat chip filter, atau ganti tampilan antara grid dan list.",
            "Masukkan sayuran seperti Kangkung ke katalog. Isi harga modal tiga ribu, harga jual lima ribu per ikat, atur satuan ikat, lalu simpan bersama stok awal lima belas ikat.",
            "Saat barang kulakan datang, buka detail Minyak Goreng satu liter lalu ketuk restok. Isi delapan belas liter, tanggal kedaluwarsa, dan biarkan sumber dana di pilihan Dana Pribadi supaya uang di laci kasir tidak ikut terpotong.",
            "Karena harga modal kulakan naik, ubah harga jual Minyak Goreng satu liter dari tujuh belas ribu menjadi delapan belas ribu rupiah. Sistem langsung mencatat selisih, alasan, dan nama kasir pengubah di halaman Riwayat Perubahan Harga."
        ],
        "sfx_events": [
            (0, 0.30, "pop", 0.70),
            (1, 0.05, "whoosh", 0.65),
            (1, 0.45, "pop", 0.65),
            (2, 0.05, "whoosh", 0.65),
            (2, 0.78, "cha_ching", 0.55),
            (3, 0.05, "whoosh", 0.65),
            (3, 0.35, "pop", 0.65),
            (3, 0.80, "cha_ching", 0.55),
            (4, 0.05, "whoosh", 0.65),
            (4, 0.55, "pop", 0.65),
        ],
    },
    "ep2": {
        "title": "Ep 2: Kasir Toko, Scan, Preset Timbangan & Struk",
        "vo": "vo_v5b_ep2.wav",
        "scenes": [
            "Di tab Toko, ketuk tombol Scan di bawah untuk memindai barcode. Pindai Beras lima kilo dan Minyak Goreng satu liter, lalu ketuk selesai.",
            "Panel keranjang naik dari bawah menampilkan total belanja. Tambah dua Indomie Goreng dan satu ikat Kangkung, lalu ketuk panel keranjang untuk melihat rincian barang dan atur jumlah lewat tombol minus dan plus.",
            "Untuk barang timbangan seperti Bawang Merah, pilih langsung preset seperempat kilo, setengah kilo, atau satu kilo. Ketuk seperempat kilo, harga sepuluh ribu rupiah dan potongan stok otomatis mengikuti harga katalog.",
            "Ketuk Bayar untuk membuka ringkasan tagihan. Jika pembeli menawar atau ada potongan harga, masukkan di kolom Diskon tiga ribu rupiah tanpa merusak harga katalog. Total menjadi seratus lima ribu, ketuk uang cepat seratus lima puluh ribu, kembalian empat puluh lima ribu langsung terhitung.",
            "Setelah transaksi tersimpan, pratinjau struk lima puluh delapan milimeter langsung terbuka. Cek item dan kembalian, lalu ketuk Cetak Struk untuk mencetak ke printer Bluetooth.",
            "Nota tersimpan di sub-tab Riwayat lengkap dengan enam filter, nama kasir, tombol cetak ulang, dan tombol Batalkan untuk pembatalan nota."
        ],
        "sfx_events": [
            (0, 0.25, "beep_scan", 0.75),
            (0, 0.58, "beep_scan", 0.75),
            (1, 0.05, "whoosh", 0.65),
            (1, 0.42, "pop", 0.70),
            (2, 0.05, "whoosh", 0.65),
            (2, 0.55, "pop", 0.70),
            (3, 0.05, "whoosh", 0.65),
            (3, 0.48, "key_tap", 0.75),
            (3, 0.82, "cha_ching", 0.70),
            (4, 0.05, "whoosh", 0.65),
            (4, 0.75, "pop", 0.65),
            (5, 0.05, "whoosh", 0.65),
        ],
    },
    "ep3": {
        "title": "Ep 3: Jasa Saldo Dropdown, Kelola & Filter",
        "vo": "vo_v5b_ep3.wav",
        "scenes": [
            "Pindah ke tab Saldo untuk mencatat transaksi transfer dan e-wallet. Pilih sumber dana DANA atau BRI lewat dropdown di bagian atas.",
            "Untuk menambah rekening baru atau mengisi ulang saldo agen, buka Kelola Sumber. Masukkan nama sumber dan saldo awal, lalu simpan.",
            "Pada top-up DANA lima puluh ribu dengan admin dua ribu, kotak pratinjau langsung menunjukkan perubahan kas tunai dan saldo sebelum disimpan. Saat pindah ke Tarik Tunai seratus ribu, saldo DANA bertambah dan laba tiga ribu tercatat otomatis.",
            "Di bagian bawah, daftar transaksi jasa hari ini bisa disaring menurut sumber saldo, jenis layanan, atau metode bayar."
        ],
        "sfx_events": [
            (0, 0.35, "pop", 0.65),
            (1, 0.05, "whoosh", 0.65),
            (1, 0.75, "cha_ching", 0.55),
            (2, 0.05, "whoosh", 0.65),
            (2, 0.45, "cha_ching", 0.65),
            (2, 0.85, "cha_ching", 0.65),
            (3, 0.05, "whoosh", 0.65),
            (3, 0.40, "pop", 0.65),
        ],
    },
    "ep4": {
        "title": "Ep 4: Kasbon Terpadu, Pagination, WA & Cicil",
        "vo": "vo_v5b_ep4.wav",
        "scenes": [
            "Transaksi kasbon dicatat langsung dari tab Toko maupun tab Saldo. Belanja Bu Sari empat puluh lima ribu dan top-up DANA lima puluh dua ribu otomatis digabung menjadi total piutang sembilan puluh tujuh ribu rupiah.",
            "Di tab Kasbon, daftar pelanggan dibagi tiga nama per halaman. Daftar aktivitas kasbon harian dan filternya di bawah tetap terlihat tanpa harus menggulir terlalu jauh.",
            "Ketuk nama Bu Sari untuk melihat rincian belanja dan jasa saldo, lalu kirim pengingat tagihan ke WhatsApp. Saat Bu Sari membayar cicilan empat puluh tujuh ribu tunai, sisa piutang turun ke lima puluh ribu dan kas laci bertambah otomatis."
        ],
        "sfx_events": [
            (0, 0.45, "pop", 0.65),
            (1, 0.05, "whoosh", 0.65),
            (1, 0.50, "pop", 0.65),
            (2, 0.05, "whoosh", 0.65),
            (2, 0.45, "pop", 0.65),
            (2, 0.80, "cha_ching", 0.70),
        ],
    },
    "ep5": {
        "title": "Ep 5: Produk Basi (Kerugian) & Jejak Transaksi",
        "vo": "vo_v5b_ep5.wav",
        "scenes": [
            "Buka sub-tab Produk lalu ketuk filter Hampir Basi untuk mengecek barang segar yang mendekati kedaluwarsa. Ketuk Bawang Merah untuk melihat sisa stok dan marginnya.",
            "Jika ada setengah kilo Bawang Merah yang busuk dan dibuang, ketuk tombol Basi. Isi jumlah dan alasannya, stok batch langsung dipotong dan kerugian modal enam belas ribu rupiah tercatat ke laporan.",
            "Kembali ke detail Bawang Merah, daftar transaksi khusus produk ini menampilkan riwayat penjualan, restok, dan barang basi lengkap dengan nama kasir dan perangkatnya."
        ],
        "sfx_events": [
            (0, 0.35, "pop", 0.65),
            (1, 0.05, "whoosh", 0.65),
            (1, 0.40, "pop", 0.65),
            (1, 0.82, "key_tap", 0.75),
            (2, 0.05, "whoosh", 0.65),
            (2, 0.45, "pop", 0.65),
        ],
    },
    "ep6": {
        "title": "Ep 6: Laporan Grafis, Top 5, Audit & Cloud Sync",
        "vo": "vo_v5b_ep6.wav",
        "scenes": [
            "Di tab Laporan, pilih periode tujuh hari. Grafik batang menampilkan pergerakan omzet mingguan, sementara empat kartu di bawah merangkum produk paling laku, kurang laku, kerugian produk basi, dan laba bersih setelah dipotong kerugian.",
            "Ketuk kartu Paling Laku atau Kurang Laku untuk membuka daftar lima produk teratas dan lima produk yang paling lambat laku, lengkap dengan jumlah terjual, margin, dan saran restok.",
            "Saat hape terhubung internet, antrean transaksi lokal terkirim otomatis ke server cloud beserta transaksi dari kasir lain, lengkap dengan jam pembaruan terakhir dan tombol sync manual.",
            "Setelah data tersinkron, buka Rekap Transaksi untuk memeriksa catatan penjualan, jasa saldo, dan barang basi per kasir maupun per perangkat, baik dari Syifa di hape satu atau Kasir dua di hape dua.",
            "Halaman Log Audit merekam aksi penting seperti perubahan harga yang terhubung ke Riwayat Harga, pembatalan nota, pembuangan barang basi, dan sinkronisasi server. Tutup hari dengan mencocokkan uang fisik laci di form Tutup Kas, lalu simpan ringkasannya."
        ],
        "sfx_events": [
            (0, 0.25, "pop", 0.65),
            (1, 0.05, "whoosh", 0.65),
            (1, 0.45, "pop", 0.65),
            (2, 0.05, "whoosh", 0.65),
            (2, 0.65, "cha_ching", 0.60),
            (3, 0.05, "whoosh", 0.65),
            (3, 0.45, "pop", 0.65),
            (4, 0.05, "whoosh", 0.65),
            (4, 0.85, "cha_ching", 0.70),
        ],
    },
}


def save_wav(path: Path, stereo_float: np.ndarray):
    clipped = np.clip(stereo_float, -1.0, 1.0)
    pcm = (clipped * 32767.0).astype(np.int16)
    with wave.open(str(path), "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(SR)
        wf.writeframes(pcm.tobytes())


def load_wav_stereo(path: Path) -> np.ndarray:
    tmp = str(path) + ".48k.wav"
    subprocess.run(
        ["ffmpeg", "-y", "-loglevel", "error", "-i", str(path), "-ar", str(SR), "-ac", "2", tmp],
        check=True,
    )
    with wave.open(tmp, "rb") as wf:
        frames = wf.readframes(wf.getnframes())
    os.remove(tmp)
    arr = np.frombuffer(frames, dtype=np.int16).astype(np.float32) / 32768.0
    return arr.reshape(-1, 2)


def make_sfx_whoosh():
    dur = 0.36
    t = np.linspace(0, dur, int(SR * dur), endpoint=False)
    rng = np.random.default_rng(42)
    noise = rng.normal(0, 1, len(t))
    b1, a1 = butter(2, [300 / (SR / 2), 1800 / (SR / 2)], btype="band")
    b2, a2 = butter(2, [900 / (SR / 2), 3600 / (SR / 2)], btype="band")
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
    dur = 0.48
    t = np.linspace(0, dur, int(SR * dur), endpoint=False)
    bell1 = np.sin(2 * np.pi * 1318.5 * t) * np.exp(-t * 14.0)
    bell2 = np.sin(2 * np.pi * 1975.5 * np.maximum(0, t - 0.06)) * np.exp(-np.maximum(0, t - 0.06) * 9.5) * (t >= 0.06)
    bell3 = np.sin(2 * np.pi * 2637.0 * np.maximum(0, t - 0.11)) * np.exp(-np.maximum(0, t - 0.11) * 7.5) * (t >= 0.11)
    sig = (0.38 * bell1 + 0.36 * bell2 + 0.26 * bell3) * 0.48
    sig = sig.astype(np.float32)
    return np.stack([sig, sig], axis=1)


def overlay(buf: np.ndarray, clip: np.ndarray, start_sec: float, gain: float = 1.0):
    i0 = int(round(start_sec * SR))
    if i0 < 0 or i0 >= len(buf):
        return
    i1 = min(len(buf), i0 + len(clip))
    buf[i0:i1] += clip[: i1 - i0] * gain


def read_wav_mono_rms(wav_path: Path, frame_ms: int = 20):
    arr = load_wav_stereo(wav_path)
    mono = arr.mean(axis=1)
    dur = len(mono) / SR
    step = max(1, int(SR * frame_ms / 1000))
    rms = []
    for i in range(0, len(mono) - step + 1, step):
        seg = mono[i : i + step]
        rms.append(float(np.sqrt(np.mean(seg * seg))))
    return dur, rms, frame_ms / 1000.0


def find_pause_candidates(rms, dt, thresh=0.015, min_dur=0.22):
    pauses = []
    start = None
    for i, val in enumerate(rms):
        if val < thresh:
            if start is None:
                start = i
        else:
            if start is not None:
                d = (i - start) * dt
                if d >= min_dur:
                    pauses.append((round(start * dt, 3), round(i * dt, 3), round(d, 3)))
                start = None
    if start is not None:
        d = (len(rms) - start) * dt
        if d >= min_dur:
            pauses.append((round(start * dt, 3), round(len(rms) * dt, 3), round(d, 3)))
    return pauses


def align_scenes_dp(scenes, vo_dur, pauses):
    n = len(scenes)
    if n <= 1:
        return [(0.0, round(vo_dur, 3))]

    weights = [max(10, len(s)) for s in scenes]
    total_w = sum(weights)
    cum = []
    acc = 0
    for w in weights[:-1]:
        acc += w
        cum.append(vo_dur * acc / total_w)

    cands = []
    pause_bonus = {}
    for p0, p1, pd in pauses:
        mid = round((p0 + p1) * 0.5, 3)
        if 1.5 < mid < vo_dur - 1.5:
            cands.append(mid)
            pause_bonus[mid] = min(1.8, pd * 2.4)
    for exp_t in cum:
        if not any(abs(c - exp_t) < 2.5 for c in cands):
            cands.append(round(exp_t, 3))
    cands = sorted(set(cands))

    k = n - 1
    m = len(cands)
    INF = 1e9
    dp = [[INF] * m for _ in range(k)]
    prev = [[-1] * m for _ in range(k)]

    for j in range(m):
        err = abs(cands[j] - cum[0])
        bonus = pause_bonus.get(cands[j], 0.0) * 1.4
        dp[0][j] = err - bonus

    for i in range(1, k):
        for j in range(i, m):
            err = abs(cands[j] - cum[i])
            bonus = pause_bonus.get(cands[j], 0.0) * 1.4
            best_val = INF
            best_p = -1
            for p_idx in range(i - 1, j):
                if cands[j] - cands[p_idx] < 2.2:
                    continue
                val = dp[i - 1][p_idx] + err - bonus
                if val < best_val:
                    best_val = val
                    best_p = p_idx
            dp[i][j] = best_val
            prev[i][j] = best_p

    best_last = min(range(m), key=lambda j: dp[k - 1][j])
    cuts = []
    cur = best_last
    for i in range(k - 1, -1, -1):
        cuts.append(cands[cur])
        cur = prev[i][cur]
    cuts.reverse()

    bounds = []
    last = 0.0
    for c in cuts:
        bounds.append((round(last, 3), round(c, 3)))
        last = c
    bounds.append((round(last, 3), round(vo_dur, 3)))
    return bounds


def build_word_captions(text, t0, t1):
    words = text.split()
    if not words:
        return []
    span = max(0.5, t1 - t0)
    lens = [max(2, len(w)) for w in words]
    tot = sum(lens)
    out = []
    cur = t0
    for w, lw in zip(words, lens):
        d = span * lw / tot
        out.append({"w": w, "s": round(cur, 3), "e": round(cur + d, 3)})
        cur += d
    return out


def mix_episode_audio(vo_path: Path, bgm: np.ndarray, sfx: dict, sfx_events, scene_entries, out_path: Path, total_dur: float):
    total_samples = int(round(total_dur * SR))
    buf = np.zeros((total_samples, 2), dtype=np.float32)

    # Tile warm BGM with smooth auto-ducking during VO
    reps = (total_samples // len(bgm)) + 2
    bgm_full = np.tile(bgm, (reps, 1))[:total_samples]
    env_bgm = np.full(total_samples, 0.135, dtype=np.float32)

    vo = load_wav_stereo(vo_path)
    vo_start_i = int(round(LEAD_IN * SR))
    vo_end_i = min(total_samples, vo_start_i + len(vo))
    ramp = int(0.35 * SR)

    # Smooth duck down before VO, hold at 0.065, smooth rise after VO
    d0 = max(0, vo_start_i - ramp)
    env_bgm[d0:vo_start_i] = np.linspace(0.135, 0.065, vo_start_i - d0, dtype=np.float32)
    env_bgm[vo_start_i:vo_end_i] = 0.065
    d1 = min(total_samples, vo_end_i + ramp)
    if d1 > vo_end_i:
        env_bgm[vo_end_i:d1] = np.linspace(0.065, 0.135, d1 - vo_end_i, dtype=np.float32)

    fade_in = int(0.9 * SR)
    fade_out = int(1.6 * SR)
    env_bgm[:fade_in] *= np.linspace(0.0, 1.0, fade_in, dtype=np.float32)
    env_bgm[-fade_out:] *= np.linspace(1.0, 0.0, fade_out, dtype=np.float32)

    buf += bgm_full * env_bgm[:, None]

    # Overlay VO (normalized cleanly for warm presence)
    peak_vo = float(np.max(np.abs(vo))) or 1.0
    vo_gain = min(1.05, 0.88 / peak_vo)
    overlay(buf, vo, LEAD_IN, gain=vo_gain)

    # Overlay crisp UI SFX aligned to scenes
    for s_idx, frac, name, gain in sfx_events:
        if 0 <= s_idx < len(scene_entries):
            se = scene_entries[s_idx]
            ts = se["start"] + frac * (se["end"] - se["start"])
            overlay(buf, sfx[name], ts, gain=gain * 0.40)

    # Gentle peak limiter
    mx = float(np.max(np.abs(buf)))
    if mx > 0.96:
        buf *= 0.96 / mx

    save_wav(out_path, buf)


def main():
    sfx = {
        "whoosh": make_sfx_whoosh(),
        "pop": make_sfx_pop(),
        "key_tap": make_sfx_key_tap(),
        "beep_scan": make_sfx_beep_scan(),
        "cha_ching": make_sfx_cha_ching(),
    }
    bgm = load_wav_stereo(AUDIO_DIR / "bgm_lofi_pop.wav")

    timings = {}
    for ep_id, cfg in EPISODES.items():
        src_vo = TOOL_GEN / cfg["vo"]
        dst_vo = AUDIO_DIR / cfg["vo"]
        shutil.copy2(src_vo, dst_vo)

        vo_dur, rms, dt = read_wav_mono_rms(dst_vo)
        pauses = find_pause_candidates(rms, dt)
        bounds = align_scenes_dp(cfg["scenes"], vo_dur, pauses)
        total_dur = round(LEAD_IN + vo_dur + OUTRO_PAD, 2)

        scene_entries = []
        all_words = []
        for idx, ((s0, s1), text) in enumerate(zip(bounds, cfg["scenes"])):
            ts = round(LEAD_IN + s0, 3)
            te = round(LEAD_IN + s1, 3)
            scene_entries.append({"idx": idx, "start": ts, "end": te, "text": text})
            all_words.extend(build_word_captions(text, ts, te))

        mix_out = AUDIO_DIR / f"mix_v5_{ep_id}.wav"
        mix_episode_audio(dst_vo, bgm, sfx, cfg["sfx_events"], scene_entries, mix_out, total_dur)

        timings[ep_id] = {
            "title": cfg["title"],
            "duration": total_dur,
            "lead_in": LEAD_IN,
            "audio": f"assets/audio/mix_v5_{ep_id}.wav",
            "scenes": scene_entries,
            "words": all_words,
        }
        print(f"[{ep_id}] vo={vo_dur:.2f}s -> mix={total_dur:.2f}s | scenes={len(scene_entries)} | cuts={[s['start'] for s in scene_entries]}")

    TIMINGS_OUT.write_text(json.dumps(timings, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"WROTE {TIMINGS_OUT}")


if __name__ == "__main__":
    main()
