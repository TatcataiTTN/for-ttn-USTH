#!/usr/bin/env python3
"""Build podcast/timing/{part-01,sessions-part-01,lyrics-part-01}.json from
podcast-build/part-01/chunk_manifest.json (written by tts_render.py, which
measured every chunk's duration with real ffprobe calls).

- part-01.json: one cue per SLIDE, t = real measured start time of that
  slide's first TTS chunk (never estimated).
- sessions-part-01.json: one entry per SESSION, t = start time of that
  session's first slide's first chunk.
- lyrics-part-01.json: two-layer transcript. Outer layer = real per-chunk
  start time/duration (from ffprobe). Inner layer = short caption lines,
  split from each chunk's own text, with their start time interpolated by
  word-count ratio WITHIN that chunk's own [t_start, t_end] window only
  (never across chunk boundaries) -- see pitfalls.md #7.
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent  # podcast-build/part-01/
REPO = ROOT.parent.parent  # RSA-Meteorological-Aspects/
TIMING_DIR = REPO / "podcast" / "timing"
MANIFEST_PATH = ROOT / "chunk_manifest.json"

MAX_LINE_WORDS = 18


def split_into_short_lines(text: str, max_words: int = MAX_LINE_WORDS):
    sentences = re.split(r"(?<=[.!?])\s+", text.strip())
    lines = []
    for s in sentences:
        s = s.strip()
        if not s:
            continue
        words = s.split()
        if len(words) <= max_words:
            lines.append(s)
        else:
            parts = re.split(r"(?<=,)\s+", s)
            buf, buf_words = [], 0
            for p in parts:
                pw = len(p.split())
                if buf and buf_words + pw > max_words:
                    lines.append(" ".join(buf))
                    buf, buf_words = [p], pw
                else:
                    buf.append(p)
                    buf_words += pw
            if buf:
                lines.append(" ".join(buf))
    return lines if lines else [text]


SESSION_TITLES = {
    1: "Orientation — Course Overview",
    2: "History of Satellite Meteorology, 1959-1977",
    3: "Orbit Types and the Growing Role of Satellite Data",
    4: "Atmospheric Humidity",
    5: "Reading the Skew-T: Soundings, Stability, and CAPE/CIN",
    6: "Real Soundings in Practice: Case Studies and Hands-On Python",
}


def main():
    manifest = json.loads(MANIFEST_PATH.read_text())
    assert manifest, "empty manifest"

    # ---- part-01.json: one cue per slide, real chunk-boundary start time ----
    cues = []
    seen_slides = set()
    for m in manifest:
        slide = m["slide"]
        if slide in seen_slides:
            continue
        seen_slides.add(slide)
        cues.append({
            "t": m["t_start"],
            "slide": f"L1/{slide:03d}.webp",
            "label": f"Slide {slide:03d} — {SESSION_TITLES[m['session']]}",
        })
    assert len(cues) == 57, f"expected 57 slide cues, got {len(cues)}"
    assert [int(c['slide'].split('/')[1][:3]) for c in cues] == list(range(1, 58))

    total_dur = manifest[-1]["t_end"]
    part_json = {"part": "01", "audio_duration_sec": round(total_dur, 2), "cues": cues}
    (TIMING_DIR / "part-01.json").write_text(json.dumps(part_json, ensure_ascii=False, indent=2))

    # ---- sessions-part-01.json: one entry per session, real start time ----
    sessions = []
    seen_sessions = set()
    for m in manifest:
        sess = m["session"]
        if sess in seen_sessions:
            continue
        seen_sessions.add(sess)
        sessions.append({"t": m["t_start"], "title": f"SESSION {sess}: {SESSION_TITLES[sess]}"})
    assert len(sessions) == 6, f"expected 6 sessions, got {len(sessions)}"
    (TIMING_DIR / "sessions-part-01.json").write_text(
        json.dumps({"part": "01", "sessions": sessions}, ensure_ascii=False, indent=2))

    # ---- lyrics-part-01.json: two-layer transcript ----
    out_lines = []
    for m in manifest:
        chunk_dur = m["t_end"] - m["t_start"]
        sub_lines = split_into_short_lines(m["text"])
        total_words = sum(len(l.split()) for l in sub_lines) or 1
        sub_t = m["t_start"]
        for sl in sub_lines:
            out_lines.append({"t": round(sub_t, 2), "text": sl})
            w = len(sl.split())
            sub_t += chunk_dur * (w / total_words)
    (TIMING_DIR / "lyrics-part-01.json").write_text(
        json.dumps({"part": "01", "total_sec": round(total_dur, 2), "lines": out_lines}, ensure_ascii=False, indent=2))

    print(f"part-01.json: {len(cues)} slide cues, audio_duration_sec={total_dur:.2f}")
    print(f"sessions-part-01.json: {len(sessions)} sessions")
    print(f"lyrics-part-01.json: {len(out_lines)} lyric lines, total_sec={total_dur:.2f}")

    # ---- Sanity: every cue's slide image actually exists on disk ----
    img_dir = REPO / "lectures" / "img"
    missing = [c["slide"] for c in cues if not (img_dir / c["slide"]).exists()]
    if missing:
        print(f"[FATAL] missing slide images: {missing}")
        raise SystemExit(1)
    print("All 57 slide image paths verified to exist on disk.")


if __name__ == "__main__":
    main()
