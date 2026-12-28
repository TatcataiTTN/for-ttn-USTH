#!/usr/bin/env python3
"""Build podcast/timing/part-06.json (slide cues) and sessions-part-06.json
from script.md + the REAL ffprobe-measured durations of the already-rendered
chunks/chunk-XXXX.mp3 files (see pitfalls.md #7: anchor to real measured
durations, not estimates).

Method: re-derive the exact same (strip_markdown -> chunk_text) pipeline used
by tts_render.py, so chunk boundaries here match the actual rendered audio
chunks exactly. Then locate each slide-transition anchor phrase and each
"SESSION N" header by its character offset in the flattened text, convert
that offset into a global word-index, map the global word-index onto
(chunk_index, word_offset_within_chunk), and interpolate time within that
chunk's REAL measured duration by word-count ratio -- the same two-level
technique build_lyrics.py uses, just applied to find single timestamps
instead of caption lines.
"""
import json
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent  # podcast-build/part-06/
SITE_ROOT = ROOT.parent.parent
TIMING_DIR = SITE_ROOT / "podcast" / "timing"
CHUNK_DIR = ROOT / "chunks"

SLIDE_ANCHORS = [
    (1, None),  # slide 1: start of audio, t=0
    (2, "Now, the outline slide itself."),
    (3, "Let's start with something concrete"),
    (4, "That's slide four."),
    (5, "Planck's law — slide five."),
    (6, "This is slide six, the Beer-Bouguer-Lambert law"),
    (7, "slide seven: optical depth"),
    (8, "Slide eight is Exercise number one"),
    (9, "Slide nine, Schwarzschild's equation"),
    (10, "slide ten, Exercise two"),
    (11, "That's slide eleven."),
    (12, "That's slide twelve."),
    (13, "Slide thirteen has a real reference diagram"),
    (14, "Slide fourteen turns that bell-shaped"),
    (15, "slide fifteen: if every channel"),
    (16, "Slide sixteen rounds out this session"),
    (17, "Slide seventeen is where all of that physics"),
    (18, "Slide eighteen answers the inverse problem"),
]

SLIDE_LABELS = {
    1: "Cover",
    2: "Outline: item 5, satellite soundings",
    3: "A real sounding retrieval: Harvard Yard, 1 Jul 2024",
    4: "Level 1b vs. Level 2",
    5: "Radiance and brightness temperature: Planck's law",
    6: "Beer-Bouguer-Lambert law of extinction",
    7: "Optical depth & transmittance",
    8: "Exercise #1: radiation through an aerosol layer",
    9: "Schwarzschild's equation for emission & transfer",
    10: "Exercise #2: upwelling IR through one layer",
    11: "Infrared and microwave channels",
    12: "Emission and absorption in one layer; Exercise #3",
    13: "Where does most radiation come from?",
    14: "From transmission to a weighting function",
    15: "AMSU weighting functions",
    16: "Microwave absorption by H2O and O2",
    17: "The forward and inverse problems",
    18: "How optimal estimation balances errors",
}

SESSION_HEADERS = [
    "SESSION 1 —",
    "SESSION 2 —",
    "SESSION 3 —",
    "SESSION 4 —",
]
SESSION_TITLES = {
    "SESSION 1 —": "Session 1 — Planck's law, Beer-Bouguer-Lambert, optical depth, Exercise 1 (slides 1-8)",
    "SESSION 2 —": "Session 2 — Schwarzschild's equation, Exercise 2, channels, Exercise 3 (slides 9-12)",
    "SESSION 3 —": "Session 3 — Weighting functions, AMSU, microwave absorption (slides 13-16)",
    "SESSION 4 —": "Session 4 — Forward/inverse problem, optimal estimation (slides 17-18)",
}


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


def chunk_text(text: str, max_chars: int = 1000):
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


def duration(path: Path) -> float:
    r = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "default=noprint_wrappers=1:nokey=1", str(path)],
        capture_output=True, text=True,
    )
    return float(r.stdout.strip())


def main():
    raw = (ROOT / "script.md").read_text(encoding="utf-8")
    clean = strip_markdown(raw)
    flat = clean.replace("\n", " ")
    chunks = chunk_text(clean)

    chunk_files = sorted(CHUNK_DIR.glob("chunk-*.mp3"))
    assert len(chunk_files) == len(chunks), f"chunk count mismatch: {len(chunk_files)} audio vs {len(chunks)} text"

    chunk_durs = [duration(f) for f in chunk_files]
    chunk_word_counts = [len(c.split()) for c in chunks]
    total_duration = sum(chunk_durs)

    # cumulative word count at the START of each chunk, and cumulative time at the START of each chunk
    cum_words = [0]
    cum_time = [0.0]
    for wc, d in zip(chunk_word_counts, chunk_durs):
        cum_words.append(cum_words[-1] + wc)
        cum_time.append(cum_time[-1] + d)

    def word_index_to_time(word_idx: int) -> float:
        for i in range(len(chunks)):
            if cum_words[i] <= word_idx < cum_words[i + 1]:
                offset_in_chunk = word_idx - cum_words[i]
                frac = offset_in_chunk / max(1, chunk_word_counts[i])
                return cum_time[i] + chunk_durs[i] * frac
        return cum_time[-1]  # past the end -> clamp to total

    def char_offset_to_word_index(char_idx: int) -> int:
        return len(flat[:char_idx].split())

    # --- slide cues ---
    cues = []
    for n, anchor in SLIDE_ANCHORS:
        if anchor is None:
            t = 0.0
        else:
            idx = flat.find(anchor)
            assert idx != -1, f"slide {n} anchor not found: {anchor!r}"
            t = word_index_to_time(char_offset_to_word_index(idx))
        cues.append({"t": round(t, 2), "slide": f"lectures/img/L6/{n:03d}.webp", "label": SLIDE_LABELS[n]})

    cues.sort(key=lambda c: c["t"])
    part_out = {"part": "06", "audio_duration_sec": round(total_duration, 2), "cues": cues}
    with open(TIMING_DIR / "part-06.json", "w") as f:
        json.dump(part_out, f, ensure_ascii=False, indent=2)
    print(f"part-06.json: {len(cues)} slide cues, audio {total_duration:.1f}s -> {TIMING_DIR / 'part-06.json'}")

    # --- sessions ---
    sessions = []
    for hdr in SESSION_HEADERS:
        idx = flat.find(hdr)
        assert idx != -1, f"session header not found: {hdr!r}"
        t = word_index_to_time(char_offset_to_word_index(idx))
        sessions.append({"t": round(t, 2), "title": SESSION_TITLES[hdr]})
    sessions.sort(key=lambda s: s["t"])
    with open(TIMING_DIR / "sessions-part-06.json", "w") as f:
        json.dump({"part": "06", "sessions": sessions}, f, ensure_ascii=False, indent=2)
    print(f"sessions-part-06.json: {len(sessions)} sessions -> {TIMING_DIR / 'sessions-part-06.json'}")

    for s in sessions:
        print(f"  {s['t']:8.1f}s  {s['title']}")
    for c in cues:
        print(f"  {c['t']:8.1f}s  slide {c['slide']}  {c['label']}")


if __name__ == "__main__":
    main()
