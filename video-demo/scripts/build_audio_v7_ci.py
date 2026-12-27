#!/usr/bin/env python3
"""Generate aligned Indonesian VO audio tracks for POS-Syifa V7 episodes in CI using edge-tts + ffmpeg."""
import argparse
import asyncio
import json
import subprocess
import tempfile
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
TIMINGS_PATH = BASE_DIR / "assets" / "timings_v7.json"
VOICE = "id-ID-GadisNeural"
VOICE_RATE = "+4%"
TTS_MAX_RETRIES = 3
SILENCE_FILTER = "anullsrc=channel_layout=stereo:sample_rate=48000"


async def _synth_scene_mp3(text: str, out_mp3: Path) -> bool:
    import edge_tts

    for attempt in range(1, TTS_MAX_RETRIES + 1):
        try:
            comm = edge_tts.Communicate(text, VOICE, rate=VOICE_RATE)
            await comm.save(str(out_mp3))
            if out_mp3.is_file() and out_mp3.stat().st_size > 0:
                return True
        except Exception as exc:
            print(f"[audio-ci] edge-tts attempt {attempt}/{TTS_MAX_RETRIES} failed: {exc}", flush=True)
            if attempt < TTS_MAX_RETRIES:
                await asyncio.sleep(1.5 * attempt)
    return False


def _probe_duration(path: Path) -> float:
    out = subprocess.check_output(
        [
            "ffprobe",
            "-v",
            "error",
            "-show_entries",
            "format=duration",
            "-of",
            "default=noprint_wrappers=1:nokey=1",
            str(path),
        ],
        text=True,
    ).strip()
    return float(out)


async def build_episode_audio(ep_key: str, cfg: dict) -> None:
    out_wav = BASE_DIR / cfg["audio"]
    if out_wav.is_file() and out_wav.stat().st_size > 0:
        print(f"[{ep_key}] audio already exists: {out_wav.name}", flush=True)
        return
    out_wav.parent.mkdir(parents=True, exist_ok=True)
    duration = float(cfg["duration"])
    scenes = list(cfg.get("scenes") or [])

    with tempfile.TemporaryDirectory(prefix=f"syifa_audio_{ep_key}_") as td:
        tmp = Path(td)
        scene_clips: list[tuple[float, Path]] = []
        for scene in scenes:
            idx = int(scene["idx"])
            start = float(scene["start"])
            end = float(scene["end"])
            slot = max(0.5, end - start - 0.15)
            text = str(scene.get("text") or "").strip()
            if not text:
                continue
            mp3_path = tmp / f"s{idx}.mp3"
            ok = await _synth_scene_mp3(text, mp3_path)
            if not ok:
                scene_clips = []
                break
            clip_dur = _probe_duration(mp3_path)
            wav_path = tmp / f"s{idx}.wav"
            af_parts = []
            if clip_dur > slot:
                tempo = min(1.5, clip_dur / slot)
                af_parts.append(f"atempo={tempo:.4f}")
            af_parts.append("aresample=48000")
            subprocess.run(
                [
                    "ffmpeg",
                    "-y",
                    "-v",
                    "error",
                    "-i",
                    str(mp3_path),
                    "-af",
                    ",".join(af_parts),
                    "-ac",
                    "2",
                    str(wav_path),
                ],
                check=True,
            )
            scene_clips.append((start, wav_path))

        if not scene_clips:
            subprocess.run(
                [
                    "ffmpeg",
                    "-y",
                    "-v",
                    "error",
                    "-f",
                    "lavfi",
                    "-i",
                    SILENCE_FILTER,
                    "-t",
                    f"{duration:.3f}",
                    str(out_wav),
                ],
                check=True,
            )
            print(f"[{ep_key}] generated silent fallback audio ({duration:.2f}s)", flush=True)
            return

        inputs = [
            "-f",
            "lavfi",
            "-t",
            f"{duration:.3f}",
            "-i",
            SILENCE_FILTER,
        ]
        filter_lines = []
        mix_labels = ["[0:a]"]
        for i, (start_sec, clip_path) in enumerate(scene_clips, start=1):
            inputs.extend(["-i", str(clip_path)])
            delay_ms = max(0, int(round(start_sec * 1000)))
            filter_lines.append(f"[{i}:a]adelay={delay_ms}|{delay_ms}[a{i}]")
            mix_labels.append(f"[a{i}]")
        filter_lines.append(
            f"{''.join(mix_labels)}amix=inputs={len(mix_labels)}:duration=first:normalize=0[out]"
        )
        subprocess.run(
            [
                "ffmpeg",
                "-y",
                "-v",
                "error",
                *inputs,
                "-filter_complex",
                ";".join(filter_lines),
                "-map",
                "[out]",
                "-ar",
                "48000",
                "-ac",
                "2",
                str(out_wav),
            ],
            check=True,
        )
        print(f"[{ep_key}] built VO audio -> {out_wav.name} ({duration:.2f}s)", flush=True)


async def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--only", type=str, default="")
    args = parser.parse_args()
    timings = json.loads(TIMINGS_PATH.read_text(encoding="utf-8"))
    want = {k.strip() for k in args.only.split(",") if k.strip()} if args.only else set(timings.keys())
    for ep_key, cfg in timings.items():
        if ep_key in want:
            await build_episode_audio(ep_key, cfg)


if __name__ == "__main__":
    asyncio.run(main())
