#!/usr/bin/env python3
"""Render podcast-build/part-01/script.md -> podcast/audio/part-01.mp3 via macOS `say` + ffmpeg.

Chunking is done PER SLIDE: each "### SLIDE N" section's text is split into
TTS-sized sub-chunks (<=MAX_CHARS), but a chunk never crosses a slide
boundary. That guarantees the FIRST chunk of each slide starts exactly at a
real, ffprobe-measurable chunk boundary, so part-01.json's slide cues can use
real measured start times instead of word-count estimates (see pitfalls.md
#7 and the task's explicit instruction to never estimate cue times).

Usage:
    python3 tts_render.py
"""
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent  # podcast-build/part-01/
REPO = ROOT.parent.parent  # RSA-Meteorological-Aspects/
SCRIPT_PATH = ROOT / "script.md"
CHUNK_DIR = REPO / "podcast" / "audio" / "chunks" / "part-01"
AUDIO_OUT = REPO / "podcast" / "audio" / "part-01.mp3"
MANIFEST_PATH = ROOT / "chunk_manifest.json"

VOICE = "Samantha"
RATE = "95"  # wpm-ish param to `say -r`; measured effective rate ~134-137 wpm (see render log)
MAX_CHARS = 900
MIN_VALID_SECONDS = 0.05


def strip_markdown(text: str) -> str:
    lines = []
    for line in text.splitlines():
        line = line.strip()
        if not line:
            continue
        line = re.sub(r"[*_`]", "", line)
        line = re.sub(r"^-\s+", "", line)
        if line:
            lines.append(line)
    return "\n".join(lines)


def chunk_text(text: str, max_chars: int = MAX_CHARS):
    sentences = re.split(r"(?<=[.!?])\s+", text.replace("\n", " "))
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


def parse_script(raw: str):
    """Returns list of dicts: {session, session_title, slide, text_chunks:[...]}"""
    session_pat = re.compile(r"^## SESSION (\d+): (.*)$", re.M)
    slide_pat = re.compile(r"^### SLIDE (\d+)\s*$", re.M)

    sessions = list(session_pat.finditer(raw))
    slides = list(slide_pat.finditer(raw))

    def session_for_pos(pos):
        cur = None
        for m in sessions:
            if m.start() <= pos:
                cur = m
            else:
                break
        return cur

    out = []
    for i, m in enumerate(slides):
        slide_n = int(m.group(1))
        start = m.end()
        end = slides[i + 1].start() if i + 1 < len(slides) else len(raw)
        body = raw[start:end]
        sess_m = session_for_pos(m.start())
        sess_n = int(sess_m.group(1))
        sess_title = sess_m.group(2).strip()
        clean = strip_markdown(body)
        chunks = chunk_text(clean)
        out.append({
            "session": sess_n,
            "session_title": sess_title,
            "slide": slide_n,
            "chunks": chunks,
        })
    return out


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


def duration(path: Path) -> float:
    r = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "default=noprint_wrappers=1:nokey=1", str(path)],
        capture_output=True, text=True,
    )
    return float(r.stdout.strip())


def synth_one(text: str, out_path: Path) -> bool:
    aiff_path = out_path.with_suffix(".aiff")
    try:
        subprocess.run(
            ["say", "-v", VOICE, "-r", RATE, "-o", str(aiff_path), "--", text],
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
    slide_records = parse_script(raw)
    assert len(slide_records) == 57, f"expected 57 slides, got {len(slide_records)}"
    assert [r["slide"] for r in slide_records] == list(range(1, 58))

    CHUNK_DIR.mkdir(parents=True, exist_ok=True)

    global_idx = 0
    manifest = []  # one entry per global chunk: {idx, session, slide, text, file}
    for rec in slide_records:
        for c in rec["chunks"]:
            manifest.append({
                "idx": global_idx,
                "session": rec["session"],
                "session_title": rec["session_title"],
                "slide": rec["slide"],
                "text": c,
            })
            global_idx += 1

    total_chars = sum(len(m["text"]) for m in manifest)
    print(f"Total chunks: {len(manifest)}, total chars: {total_chars}", flush=True)

    for m in manifest:
        out_path = CHUNK_DIR / f"chunk-{m['idx']:04d}.mp3"
        m["file"] = str(out_path)
        if probe_ok(out_path):
            continue
        ok = synth_one(m["text"], out_path)
        if not ok:
            ok = synth_one(m["text"], out_path)
        if not ok:
            print(f"[FATAL] chunk {m['idx']} (slide {m['slide']}) failed twice", flush=True)
            sys.exit(1)
        if (m["idx"] + 1) % 20 == 0:
            print(f"  rendered {m['idx']+1}/{len(manifest)}", flush=True)

    # Verify all chunks exist and are valid before concatenating / measuring.
    missing = [m["idx"] for m in manifest if not probe_ok(Path(m["file"]))]
    if missing:
        print(f"[FATAL] missing/invalid chunks: {missing}", flush=True)
        sys.exit(1)

    # Measure REAL durations via ffprobe (never estimated).
    for m in manifest:
        m["duration"] = duration(Path(m["file"]))

    # Cumulative start times.
    t = 0.0
    for m in manifest:
        m["t_start"] = round(t, 3)
        t += m["duration"]
        m["t_end"] = round(t, 3)
    total_dur = t

    MANIFEST_PATH.write_text(json.dumps(manifest, ensure_ascii=False, indent=2))
    print(f"Manifest written: {MANIFEST_PATH} ({len(manifest)} chunks, total {total_dur:.1f}s = {total_dur/60:.1f} min = {total_dur/3600:.2f} h)", flush=True)

    # Concatenate into final part-01.mp3
    list_file = CHUNK_DIR / "list.txt"
    with open(list_file, "w") as f:
        for m in manifest:
            p = Path(m["file"]).resolve()
            f.write(f"file '{p}'\n")

    AUDIO_OUT.parent.mkdir(parents=True, exist_ok=True)
    result = subprocess.run(
        ["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(list_file),
         "-c:a", "libmp3lame", "-q:a", "4", str(AUDIO_OUT)],
        capture_output=True, text=True,
    )
    if result.returncode != 0:
        print(f"[FATAL] ffmpeg concat failed: {result.stderr[-800:]}", flush=True)
        sys.exit(1)

    final_dur = duration(AUDIO_OUT)
    print(f"[done] {AUDIO_OUT} -> {final_dur:.1f}s = {final_dur/60:.2f} min = {final_dur/3600:.3f} h", flush=True)

    # Sanity: concatenated file duration should closely match sum of chunk durations.
    diff = abs(final_dur - total_dur)
    print(f"Sanity check: sum(chunk durations)={total_dur:.2f}s vs concatenated file={final_dur:.2f}s, diff={diff:.2f}s", flush=True)


if __name__ == "__main__":
    main()
