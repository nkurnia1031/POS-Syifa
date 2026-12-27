#!/usr/bin/env python3
"""
Render 5 POS-Syifa V3 Hyperframes 9:16 vertical videos (1080x1920, 60fps H.264 + AAC)
using headless Chromium CDP + Python websockets piped directly into ffmpeg.
"""

import argparse
import asyncio
import base64
import json
import shutil
import subprocess
import time
import urllib.request
from pathlib import Path

import websockets

BASE_DIR = Path(__file__).resolve().parent.parent
COMP_DIR = BASE_DIR / "compositions"
AUDIO_DIR = BASE_DIR / "assets" / "audio"
OUT_DIR = BASE_DIR / "output"
PREVIEW_DIR = OUT_DIR / "previews_v3"

VIDEOS = [
    {
        "key": "part1",
        "html": COMP_DIR / "v3_part1_katalog_pengaturan.html",
        "audio": AUDIO_DIR / "mix_v3_part1_katalog_pengaturan.wav",
        "out": OUT_DIR / "POS-Syifa_V3_Part1_Katalog_Pengaturan.mp4",
        "preview_times": [18.0, 40.5, 59.0, 71.0],
        "port": 9251,
    },
    {
        "key": "part2",
        "html": COMP_DIR / "v3_part2_kasir_toko_riwayat.html",
        "audio": AUDIO_DIR / "mix_v3_part2_kasir_toko_riwayat.wav",
        "out": OUT_DIR / "POS-Syifa_V3_Part2_Kasir_Toko_Riwayat.mp4",
        "preview_times": [33.0, 52.5, 67.0],
        "port": 9252,
    },
    {
        "key": "part3",
        "html": COMP_DIR / "v3_part3_jasa_saldo_riwayat.html",
        "audio": AUDIO_DIR / "mix_v3_part3_jasa_saldo_riwayat.wav",
        "out": OUT_DIR / "POS-Syifa_V3_Part3_Jasa_Saldo_Riwayat.mp4",
        "preview_times": [14.0, 40.0, 68.0],
        "port": 9253,
    },
    {
        "key": "part4",
        "html": COMP_DIR / "v3_part4_kasbon_cicil_wa.html",
        "audio": AUDIO_DIR / "mix_v3_part4_kasbon_cicil_wa.wav",
        "out": OUT_DIR / "POS-Syifa_V3_Part4_Kasbon_Cicil_WA.mp4",
        "preview_times": [12.0, 41.0, 54.0, 68.0],
        "port": 9254,
    },
    {
        "key": "part5",
        "html": COMP_DIR / "v3_part5_sync_laporan_tutupkas_struk.html",
        "audio": AUDIO_DIR / "mix_v3_part5_sync_laporan_tutupkas_struk.wav",
        "out": OUT_DIR / "POS-Syifa_V3_Part5_Sync_Laporan_TutupKas_Struk.mp4",
        "preview_times": [27.0, 45.0, 62.0, 89.5],
        "port": 9255,
    },
]


def start_chromium(port: int, user_data_dir: Path) -> subprocess.Popen:
    user_data_dir.mkdir(parents=True, exist_ok=True)
    chrome_bin = (
        shutil.which("chromium")
        or shutil.which("chromium-browser")
        or shutil.which("google-chrome")
        or shutil.which("google-chrome-stable")
    )
    if not chrome_bin:
        raise RuntimeError("Chromium / Google Chrome binary not found in PATH")
    cmd = [
        chrome_bin,
        "--headless=new",
        "--no-sandbox",
        "--disable-gpu",
        "--disable-dev-shm-usage",
        "--disable-software-rasterizer",
        "--hide-scrollbars",
        "--mute-audio",
        f"--remote-debugging-port={port}",
        f"--user-data-dir={user_data_dir}",
        "--window-size=1080,1920",
        "about:blank",
    ]
    proc = subprocess.Popen(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    deadline = time.time() + 15
    while time.time() < deadline:
        try:
            with urllib.request.urlopen(f"http://127.0.0.1:{port}/json", timeout=1) as resp:
                pages = json.loads(resp.read().decode())
                for p in pages:
                    if p.get("type") == "page" and "webSocketDebuggerUrl" in p:
                        return proc
        except Exception:
            time.sleep(0.15)
    proc.terminate()
    raise RuntimeError(f"Chromium failed to start on port {port}")


def get_ws_url(port: int) -> str:
    with urllib.request.urlopen(f"http://127.0.0.1:{port}/json", timeout=5) as resp:
        pages = json.loads(resp.read().decode())
        for p in pages:
            if p.get("type") == "page" and "webSocketDebuggerUrl" in p:
                return p["webSocketDebuggerUrl"]
    raise RuntimeError(f"No debuggable page on port {port}")


class CDPSession:
    def __init__(self, ws):
        self.ws = ws
        self._id = 0
        self.exceptions = []

    async def send(self, method: str, params: dict | None = None) -> dict:
        self._id += 1
        req_id = self._id
        payload = {"id": req_id, "method": method}
        if params:
            payload["params"] = params
        await self.ws.send(json.dumps(payload))
        while True:
            raw = await self.ws.recv()
            msg = json.loads(raw)
            if msg.get("method") == "Runtime.exceptionThrown":
                self.exceptions.append(msg.get("params", {}))
            if msg.get("id") == req_id:
                if "error" in msg:
                    raise RuntimeError(f"CDP error in {method}: {msg['error']}")
                return msg.get("result", {})


async def prepare_page(cdp: CDPSession, html_path: Path) -> float:
    await cdp.send("Page.enable")
    await cdp.send("Runtime.enable")
    await cdp.send(
        "Emulation.setDeviceMetricsOverride",
        {"width": 1080, "height": 1920, "deviceScaleFactor": 1, "mobile": False},
    )
    await cdp.send("Page.navigate", {"url": html_path.resolve().as_uri()})
    for _ in range(60):
        res = await cdp.send(
            "Runtime.evaluate",
            {
                "expression": "document.readyState === 'complete' && typeof window.__HYPERFRAMES_SEEK__ === 'function'",
                "returnByValue": True,
            },
        )
        if res.get("result", {}).get("value") is True:
            break
        await asyncio.sleep(0.1)
    await cdp.send(
        "Runtime.evaluate",
        {"expression": "document.fonts.ready.then(() => true)", "awaitPromise": True, "returnByValue": True},
    )
    dur_res = await cdp.send(
        "Runtime.evaluate",
        {"expression": "window.__HYPERFRAMES_DURATION__", "returnByValue": True},
    )
    return float(dur_res["result"]["value"])


async def capture_previews_for_video(cfg: dict):
    PREVIEW_DIR.mkdir(parents=True, exist_ok=True)
    profile_dir = Path(f"/tmp/chrome_hf_v3_prev_{cfg['key']}")
    proc = start_chromium(cfg["port"], profile_dir)
    try:
        ws_url = get_ws_url(cfg["port"])
        async with websockets.connect(ws_url, max_size=50 * 1024 * 1024) as ws:
            cdp = CDPSession(ws)
            duration = await prepare_page(cdp, cfg["html"])
            print(f"[{cfg['key']}] duration={duration:.2f}s, capturing {len(cfg['preview_times'])} previews", flush=True)
            for t in cfg["preview_times"]:
                t_clamped = min(t, max(0.0, duration - 0.1))
                await cdp.send(
                    "Runtime.evaluate",
                    {"expression": f"window.__HYPERFRAMES_SEEK__({t_clamped:.4f})"},
                )
                shot = await cdp.send("Page.captureScreenshot", {"format": "png"})
                out_png = PREVIEW_DIR / f"{cfg['key']}_t{int(round(t_clamped)):02d}s.png"
                out_png.write_bytes(base64.b64decode(shot["data"]))
            if cdp.exceptions:
                print(f"[{cfg['key']}] JS EXCEPTIONS: {len(cdp.exceptions)} -> {cdp.exceptions[0]}", flush=True)
            else:
                print(f"[{cfg['key']}] PREVIEWS OK (0 JS exceptions)", flush=True)
    finally:
        proc.terminate()
        try:
            proc.wait(timeout=3)
        except Exception:
            proc.kill()


async def render_mp4_for_video(cfg: dict, capture_fps: int, output_fps: int, sem: asyncio.Semaphore):
    async with sem:
        Path(cfg["out"]).parent.mkdir(parents=True, exist_ok=True)
        profile_dir = Path(f"/tmp/chrome_hf_v3_{cfg['key']}")
        proc = start_chromium(cfg["port"], profile_dir)
        ffmpeg_proc = None
        log_path = Path(f"/tmp/ffmpeg_v3_{cfg['key']}.log")
        log_file = open(log_path, "wb")
        try:
            ws_url = get_ws_url(cfg["port"])
            async with websockets.connect(ws_url, max_size=50 * 1024 * 1024) as ws:
                cdp = CDPSession(ws)
                duration = await prepare_page(cdp, cfg["html"])
                total_frames = int(round(duration * capture_fps))

                audio_path = Path(cfg["audio"])
                if audio_path.is_file() and audio_path.stat().st_size > 0:
                    audio_input = ["-i", str(audio_path)]
                else:
                    audio_input = ["-f", "lavfi", "-t", f"{duration:.3f}", "-i", "anullsrc=channel_layout=stereo:sample_rate=48000"]

                ffmpeg_cmd = [
                    "ffmpeg",
                    "-y",
                    "-f", "image2pipe",
                    "-vcodec", "mjpeg",
                    "-r", str(capture_fps),
                    "-i", "-",
                    *audio_input,
                    "-map", "0:v:0",
                    "-map", "1:a:0",
                    "-c:v", "libx264",
                    "-preset", "veryfast",
                    "-crf", "20",
                    "-r", str(output_fps),
                    "-pix_fmt", "yuv420p",
                    "-c:a", "aac",
                    "-b:a", "192k",
                    "-ar", "48000",
                    "-shortest",
                    "-movflags", "+faststart",
                    str(cfg["out"]),
                ]
                ffmpeg_proc = subprocess.Popen(
                    ffmpeg_cmd,
                    stdin=subprocess.PIPE,
                    stdout=subprocess.DEVNULL,
                    stderr=log_file,
                )

                t_start = time.time()
                for idx in range(total_frames):
                    t = idx / capture_fps
                    await cdp.send(
                        "Runtime.evaluate",
                        {"expression": f"window.__HYPERFRAMES_SEEK__({t:.4f})"},
                    )
                    shot = await cdp.send(
                        "Page.captureScreenshot",
                        {"format": "jpeg", "quality": 90},
                    )
                    ffmpeg_proc.stdin.write(base64.b64decode(shot["data"]))
                    if (idx + 1) % 450 == 0 or idx + 1 == total_frames:
                        elapsed = time.time() - t_start
                        rate = (idx + 1) / max(elapsed, 0.01)
                        print(
                            f"[{cfg['key']}] {idx + 1}/{total_frames} "
                            f"({100.0 * (idx + 1) / total_frames:.0f}%, {rate:.1f} fps)",
                            flush=True,
                        )

                ffmpeg_proc.stdin.close()
                rc = ffmpeg_proc.wait()
                if rc != 0:
                    raise RuntimeError(f"ffmpeg failed for {cfg['key']} (rc={rc}), see {log_path}")
                if cdp.exceptions:
                    raise RuntimeError(f"JS exceptions in {cfg['key']}: {cdp.exceptions[0]}")
                size_mb = cfg["out"].stat().st_size / (1024 * 1024)
                print(f"[{cfg['key']}] DONE -> {cfg['out'].name} ({size_mb:.2f} MB)", flush=True)
        finally:
            log_file.close()
            proc.terminate()
            try:
                proc.wait(timeout=3)
            except Exception:
                proc.kill()


async def main_async(args):
    selected = VIDEOS
    if args.only:
        want = set(args.only.split(","))
        selected = [v for v in VIDEOS if v["key"] in want]
    if args.previews_only:
        await asyncio.gather(*(capture_previews_for_video(v) for v in selected))
    else:
        sem = asyncio.Semaphore(args.concurrency)
        await asyncio.gather(*(render_mp4_for_video(v, args.capture_fps, args.output_fps, sem) for v in selected))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--previews-only", action="store_true")
    parser.add_argument("--only", type=str, default="")
    parser.add_argument("--capture-fps", type=int, default=30)
    parser.add_argument("--output-fps", type=int, default=60)
    parser.add_argument("--concurrency", type=int, default=3)
    asyncio.run(main_async(parser.parse_args()))
