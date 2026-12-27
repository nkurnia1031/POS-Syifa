#!/usr/bin/env python3
"""
Render 6 POS-Syifa V5 Hybrid 08+05 9:16 vertical videos (1080x1920, 60fps H.264 + AAC)
using headless Chromium CDP + Python websockets piped directly into ffmpeg.
"""

import argparse
import asyncio
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import render_videos_v3 as rv3

BASE_DIR = Path("/working_dir/c_c0433bea886374e9/POS-Syifa/video-demo")
COMP_DIR = BASE_DIR / "compositions"
OUT_DIR = BASE_DIR / "output"
PREVIEW_DIR = OUT_DIR / "previews_v5"
TIMINGS = json.loads((BASE_DIR / "assets" / "timings_v5.json").read_text(encoding="utf-8"))

EP_SPEC = [
    ("ep1", "v5_ep1_profil_produk_restok_harga.html", "POS-Syifa_V5_Ep1_Profil_Produk_Restok_Harga.mp4", 9271),
    ("ep2", "v5_ep2_kasir_scan_nominal_bebas_struk.html", "POS-Syifa_V5_Ep2_Kasir_Scan_Timbangan_Diskon_Struk.mp4", 9272),
    ("ep3", "v5_ep3_jasa_saldo_dropdown_kelola_filter.html", "POS-Syifa_V5_Ep3_Jasa_Saldo_Dropdown_Kelola_Filter.mp4", 9273),
    ("ep4", "v5_ep4_kasbon_pagination_wa_cicil.html", "POS-Syifa_V5_Ep4_Kasbon_Pagination_WA_Cicil.mp4", 9274),
    ("ep5", "v5_ep5_produk_basi_kerugian_jejak.html", "POS-Syifa_V5_Ep5_Produk_Basi_Kerugian_Jejak.mp4", 9275),
    ("ep6", "v5_ep6_laporan_grafis_top5_audit_cloud.html", "POS-Syifa_V5_Ep6_Laporan_Grafis_Top5_Audit_Cloud.mp4", 9276),
]

rv3.PREVIEW_DIR = PREVIEW_DIR
rv3.VIDEOS = []
for key, html_name, mp4_name, port in EP_SPEC:
    cfg = TIMINGS[key]
    pts = [round((s["start"] + s["end"]) * 0.5, 1) for s in cfg["scenes"]]
    rv3.VIDEOS.append(
        {
            "key": key,
            "html": COMP_DIR / html_name,
            "audio": BASE_DIR / cfg["audio"],
            "out": OUT_DIR / mp4_name,
            "preview_times": pts,
            "port": port,
        }
    )

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--previews-only", action="store_true")
    parser.add_argument("--only", type=str, default="")
    parser.add_argument("--capture-fps", type=int, default=30)
    parser.add_argument("--output-fps", type=int, default=60)
    parser.add_argument("--concurrency", type=int, default=3)
    asyncio.run(rv3.main_async(parser.parse_args()))
