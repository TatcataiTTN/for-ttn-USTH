#!/usr/bin/env python3
"""Render podcast-build/part-03/script.md -> podcast/audio/part-03.mp3 via macOS `say` (Samantha,
local/offline) + ffmpeg. Also writes podcast-build/part-03/chunks.json recording each chunk's
cleaned text and its real ffprobe-measured duration, used later to build the timing files.
"""
import json
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent  # podcast-build/part-03/
SITE_ROOT = ROOT.parent.parent  # RSA-Meteorological-Aspects/
SCRIPT_PATH = ROOT / "script.md"
CHUNK_DIR = SITE_ROOT / "podcast" / "audio" / "chunks" / "part-03"
AUDIO_DIR = SITE_ROOT / "podcast" / "audio"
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
        if re.match(r"^\[\[SLIDE:\d+\]\]$", line):
            continue  # invisible slide-alignment marker, contributes 0 chars/words to the
            # cleaned text so chunk boundaries (and cached chunk-*.mp3 files) stay unchanged
        if line.startswith("#"):
            line = line.lstrip("#").strip()
            line = re.sub(r"\(~?\d+\s*min\)", "", line, flags=re.IGNORECASE).strip()
        line = re.sub(r"[*_`]", "", line)
        line = re.sub(r"^-\s+", "", line)
        if line:
            lines.append(line)
    return "\n".join(lines)


def chunk_text(text: str, max_chars: int = MAX_CHARS):
    sentences = re.split(r"(?<=[.!?\u2026:])\s+", text.replace("\n", " "))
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


def probe_duration(path: Path):
    r = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "default=noprint_wrappers=1:nokey=1", str(path)],
        capture_output=True, text=True,
    )
    try:
        return float(r.stdout.strip())
    except ValueError:
        return None


def probe_ok(path: Path) -> bool:
    if not path.exists() or path.stat().st_size < 200:
        return False
    dur = probe_duration(path)
    return dur is not None and dur >= MIN_VALID_SECONDS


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
    raw = SCRIPT_PATH.read_text(encoding="utf-8")
    clean = strip_markdown(raw)
    chunks = chunk_text(clean)
    print(f"part-03: {len(clean.split())} words, {len(chunks)} TTS chunks (say -v {VOICE})", flush=True)

    CHUNK_DIR.mkdir(parents=True, exist_ok=True)

    for i, c in enumerate(chunks):
        out_path = CHUNK_DIR / f"chunk-{i:04d}.mp3"
        if probe_ok(out_path):
            continue
        ok = synth_one(c, out_path)
        if not ok:
            ok = synth_one(c, out_path)
        if not ok:
            print(f"  [STILL FAILED after retry] chunk {i}", flush=True)
        if (i + 1) % 20 == 0:
            print(f"  {i+1}/{len(chunks)} chunks done", flush=True)

    missing = [i for i in range(len(chunks)) if not probe_ok(CHUNK_DIR / f"chunk-{i:04d}.mp3")]
    if missing:
        print(f"[FAILED] {len(missing)}/{len(chunks)} chunks still invalid: {missing}", flush=True)
        raise SystemExit(1)

    chunk_records = []
    for i, c in enumerate(chunks):
        p = CHUNK_DIR / f"chunk-{i:04d}.mp3"
        chunk_records.append({"i": i, "text": c, "dur": round(probe_duration(p), 3)})
    with open(ROOT / "chunks.json", "w") as f:
        json.dump({"part": "03", "voice": VOICE, "chunks": chunk_records}, f, ensure_ascii=False, indent=2)

    list_file = CHUNK_DIR / "list.txt"
    with open(list_file, "w") as f:
        for i in range(len(chunks)):
            p = (CHUNK_DIR / f"chunk-{i:04d}.mp3").resolve()
            f.write(f"file '{p}'\n")

    AUDIO_DIR.mkdir(parents=True, exist_ok=True)
    out_mp3 = AUDIO_DIR / "part-03.mp3"
    result = subprocess.run(
        ["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(list_file),
         "-c:a", "libmp3lame", "-q:a", "4", str(out_mp3)],
        capture_output=True, text=True,
    )
    if result.returncode != 0:
        print(f"[FAILED] ffmpeg concat error: {result.stderr[-800:]}", flush=True)
        raise SystemExit(1)

    dur = probe_duration(out_mp3)
    print(f"[done] part-03 -> {out_mp3} ({dur/60:.1f} minutes, {dur:.1f} sec)", flush=True)


if __name__ == "__main__":
    main()
