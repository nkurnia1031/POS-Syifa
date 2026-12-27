#!/usr/bin/env python3
"""
Render 5 POS-Syifa V4 Hyperframes 9:16 vertical videos (1080x1920, 60fps H.264 + AAC)
using headless Chromium CDP + Python websockets piped directly into ffmpeg.
"""

import argparse
import asyncio
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import render_videos_v3 as rv3

BASE_DIR = Path("/working_dir/c_c0433bea886374e9/POS-Syifa/video-demo")
COMP_DIR = BASE_DIR / "compositions"
AUDIO_DIR = BASE_DIR / "assets" / "audio"
OUT_DIR = BASE_DIR / "output"
PREVIEW_DIR = OUT_DIR / "previews_v4"

rv3.PREVIEW_DIR = PREVIEW_DIR
rv3.VIDEOS = [
    {
        "key": "part1",
        "html": COMP_DIR / "v4_part1_katalog_pengaturan.html",
        "audio": AUDIO_DIR / "mix_v4_part1_katalog_pengaturan.wav",
        "out": OUT_DIR / "POS-Syifa_V4_Part1_Katalog_Pengaturan.mp4",
        "preview_times": [18.0, 46.0],
        "port": 9261,
    },
    {
        "key": "part2",
        "html": COMP_DIR / "v4_part2_kasir_toko_scan_cart_filter.html",
        "audio": AUDIO_DIR / "mix_v4_part2_kasir_toko_scan_cart_filter.wav",
        "out": OUT_DIR / "POS-Syifa_V4_Part2_Kasir_Toko_Scan_Cart_Filter.mp4",
        "preview_times": [11.0, 22.0, 41.0, 48.0, 68.0],
        "port": 9262,
    },
    {
        "key": "part3",
        "html": COMP_DIR / "v4_part3_jasa_saldo_dropdown_kelola_filter.html",
        "audio": AUDIO_DIR / "mix_v4_part3_jasa_saldo_dropdown_kelola_filter.wav",
        "out": OUT_DIR / "POS-Syifa_V4_Part3_Jasa_Saldo_Dropdown_Kelola_Filter.mp4",
        "preview_times": [14.0, 23.0, 74.0],
        "port": 9263,
    },
    {
        "key": "part4",
        "html": COMP_DIR / "v4_part4_kasbon_konsisten_pagination_filter.html",
        "audio": AUDIO_DIR / "mix_v4_part4_kasbon_konsisten_pagination_filter.wav",
        "out": OUT_DIR / "POS-Syifa_V4_Part4_Kasbon_Konsisten_Pagination_Filter.mp4",
        "preview_times": [16.0, 30.0, 50.0, 59.0],
        "port": 9264,
    },
    {
        "key": "part5",
        "html": COMP_DIR / "v4_part5_sync_laporan_tutupkas_struk.html",
        "audio": AUDIO_DIR / "mix_v4_part5_sync_laporan_tutupkas_struk.wav",
        "out": OUT_DIR / "POS-Syifa_V4_Part5_Sync_Laporan_TutupKas_Struk.mp4",
        "preview_times": [35.0, 88.0],
        "port": 9265,
    },
]

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--previews-only", action="store_true")
    parser.add_argument("--only", type=str, default="")
    parser.add_argument("--capture-fps", type=int, default=30)
    parser.add_argument("--output-fps", type=int, default=60)
    parser.add_argument("--concurrency", type=int, default=3)
    asyncio.run(rv3.main_async(parser.parse_args()))
