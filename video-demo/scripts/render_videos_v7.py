#!/usr/bin/env python3
"""Render 7 POS-Syifa V7 Hybrid 08+05 9:16 vertical videos (1080x1920, 60fps H.264 + AAC)."""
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
PREVIEW_DIR = OUT_DIR / "previews_v7"
TIMINGS = json.loads((BASE_DIR / "assets" / "timings_v7.json").read_text(encoding="utf-8"))

EP_SPEC = [
    ("ep1", "v7_ep1_buka_toko_notif_pengaturan_pengguna.html", "POS-Syifa_V7_Ep1_Buka_Toko_Notif_Pengaturan_Pengguna.mp4", 9281),
    ("ep2", "v7_ep2_produk_label_harga_belanja_stok.html", "POS-Syifa_V7_Ep2_Produk_Label_Harga_Belanja_Stok.mp4", 9282),
    ("ep3", "v7_ep3_kasir_scan_curah_tahan_struk_pin.html", "POS-Syifa_V7_Ep3_Kasir_Scan_Curah_Tahan_Struk_PIN.mp4", 9283),
    ("ep4", "v7_ep4_catat_basi_opname_daftar_belanja.html", "POS-Syifa_V7_Ep4_Catat_Basi_Opname_Daftar_Belanja.mp4", 9284),
    ("ep5", "v7_ep5_jasa_saldo_kelola_transfer_internal.html", "POS-Syifa_V7_Ep5_Jasa_Saldo_Kelola_Transfer_Internal.mp4", 9285),
    ("ep6", "v7_ep6_kasbon_hybrid_aging_plafon_cicil.html", "POS-Syifa_V7_Ep6_Kasbon_Hybrid_Aging_Plafon_Cicil.mp4", 9286),
    ("ep7", "v7_ep7_tutup_hari_laporan_audit_kas_backup.html", "POS-Syifa_V7_Ep7_Tutup_Hari_Laporan_Audit_Kas_Backup.mp4", 9287),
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
    parser.add_argument("--concurrency", type=int, default=4)
    asyncio.run(rv3.main_async(parser.parse_args()))
