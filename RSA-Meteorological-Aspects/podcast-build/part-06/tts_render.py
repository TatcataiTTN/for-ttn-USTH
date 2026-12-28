#!/usr/bin/env python3
"""Render podcast-build/part-06/script.md -> podcast/audio/part-06.mp3 via macOS `say` + ffmpeg.

Local/offline TTS (macOS `say`, voice Samantha): no network, no rate limit,
safe to run alongside 5 other agents rendering their own parts in parallel
(see references/pitfalls.md #1, #2 and references/tts-tools.md).

Usage:
    python3 tts_render.py
"""
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent  # podcast-build/part-06/
SITE_ROOT = ROOT.parent.parent  # RSA-Meteorological-Aspects/
VOICE = "Samantha"
MAX_CHARS = 1000
MIN_VALID_SECONDS = 0.05


def strip_markdown(text: str) -> str:
    lines = []
    for line in text.splitlines():
        line = line.strip()
        if not line:
            continue
        if line.startswith("---"):
            continue
        if line.startswith("#"):
            line = line.lstrip("#").strip()
            line = re.sub(r"\(~?\d+\s*min\)", "", line, flags=re.IGNORECASE).strip()
        line = re.sub(r"[*_`]", "", line)
        line = re.sub(r"^-\s+", "", line)
        if line:
            lines.append(line)
    return "\n".join(lines)


def chunk_text(text: str, max_chars: int = MAX_CHARS):
    sentences = re.split(r"(?<=[.!?…:])\s+", text.replace("\n", " "))
    chunks, cur = [], ""
    for s in sentences:
        if not s.strip():
            continue
        if len(cur) + len(s) + 1 <= max_chars:
            cur = f"{cur} {s}".strip()
        else:
            if cur:
                chunks.append(cur)
            cur = s
    if cur:
        chunks.append(cur)
    return chunks


def probe_ok(path: Path) -> bool:
    if not path.exists() or path.stat().st_size < 200:
        return False
    r = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "default=noprint_wrappers=1:nokey=1", str(path)],
        capture_output=True, text=True,
    )
    try:
        return float(r.stdout.strip()) >= MIN_VALID_SECONDS
    except ValueError:
        return False


def synth_one(text: str, out_path: Path) -> bool:
    aiff_path = out_path.with_suffix(".aiff")
    try:
        subprocess.run(
            ["say", "-v", VOICE, "-o", str(aiff_path), "--", text],
            check=True, capture_output=True, timeout=120,
        )
        subprocess.run(
            ["ffmpeg", "-y", "-i", str(aiff_path), "-c:a", "libmp3lame", "-q:a", "4", str(out_path)],
            check=True, capture_output=True, timeout=60,
        )
        aiff_path.unlink(missing_ok=True)
        if probe_ok(out_path):
            return True
    except Exception as e:
        print(f"  [FAILED] {out_path.name}: {e}", flush=True)
    aiff_path.unlink(missing_ok=True)
    out_path.unlink(missing_ok=True)
    return False


def main():
    script_path = ROOT / "script.md"
    raw = script_path.read_text(encoding="utf-8")
    clean = strip_markdown(raw)
    chunks = chunk_text(clean)
    print(f"Part 06: {len(clean.split())} words, {len(chunks)} TTS chunks (say -v {VOICE}, local)", flush=True)

    chunk_dir = ROOT / "chunks"
    chunk_dir.mkdir(parents=True, exist_ok=True)

    for i, c in enumerate(chunks):
        out_path = chunk_dir / f"chunk-{i:04d}.mp3"
        if probe_ok(out_path):
            continue
        ok = synth_one(c, out_path)
        if not ok:
            synth_one(c, out_path)
        if (i + 1) % 20 == 0:
            print(f"  {i+1}/{len(chunks)} chunks done", flush=True)

    still_missing = [i for i in range(len(chunks)) if not probe_ok(chunk_dir / f"chunk-{i:04d}.mp3")]
    if still_missing:
        print(f"[FAILED] {len(still_missing)}/{len(chunks)} chunks still missing: {still_missing[:20]}", flush=True)
        sys.exit(1)

    list_file = chunk_dir / "list.txt"
    with open(list_file, "w") as f:
        for i in range(len(chunks)):
            p = (chunk_dir / f"chunk-{i:04d}.mp3").resolve()
            f.write(f"file '{p}'\n")

    audio_dir = SITE_ROOT / "podcast" / "audio"
    audio_dir.mkdir(parents=True, exist_ok=True)
    out_mp3 = audio_dir / "part-06.mp3"
    result = subprocess.run(
        ["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(list_file),
         "-c:a", "libmp3lame", "-q:a", "4", str(out_mp3)],
        capture_output=True, text=True,
    )
    if result.returncode != 0:
        print(f"[FAILED] ffmpeg concat error: {result.stderr[-800:]}", flush=True)
        sys.exit(1)

    dur = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "default=noprint_wrappers=1:nokey=1", str(out_mp3)],
        capture_output=True, text=True,
    ).stdout.strip()
    mins = float(dur) / 60
    print(f"[done] part-06.mp3 -> {out_mp3} ({mins:.1f} min, {float(dur):.1f} sec)", flush=True)


if __name__ == "__main__":
    main()
