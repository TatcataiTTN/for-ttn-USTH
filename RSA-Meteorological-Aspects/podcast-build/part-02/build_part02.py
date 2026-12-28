#!/usr/bin/env python3
"""Render podcast/audio/part-02.mp3 from podcast-build/part-02/script.md using macOS `say`
(voice Samantha, local/offline, safe to run in parallel with the other 5 part-building
agents) + ffmpeg, then build timing/part-02.json (slide cues), timing/sessions-part-02.json,
and timing/lyrics-part-02.json, all anchored to REAL ffprobe-measured chunk durations
(never estimated) -- see pitfalls.md #7 for why.

Slide cues and session starts are derived from explicit markers recognized directly in the
script's own headers / "Question N:" lines (see HEADER_SLIDE / recognized at parse time),
mapped to real time using the same two-layer technique as the lyrics file: outer layer =
real per-chunk ffprobe duration, inner layer = word-count-ratio interpolation strictly
WITHIN one chunk's real time window (so drift can never accumulate across the whole part).
"""
import json
import re
import subprocess
import sys
from pathlib import Path

PART = "02"
VOICE = "Samantha"
MAX_CHARS = 1000
MIN_VALID_SECONDS = 0.05

BUILD_DIR = Path(__file__).resolve().parent                         # podcast-build/part-02
ROOT = BUILD_DIR.parent.parent                                      # RSA-Meteorological-Aspects
SCRIPT_MD = BUILD_DIR / "script.md"
PODCAST_DIR = ROOT / "podcast"
AUDIO_DIR = PODCAST_DIR / "audio"
CHUNK_DIR = AUDIO_DIR / "chunks" / f"part-{PART}"
TIMING_DIR = PODCAST_DIR / "timing"

NUM_WORD = {
    "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7, "eight": 8, "nine": 9, "ten": 10,
    "eleven": 11, "twelve": 12, "thirteen": 13, "fourteen": 14, "fifteen": 15, "sixteen": 16,
    "seventeen": 17, "eighteen": 18, "nineteen": 19, "twenty": 20,
}

# Session headers, in order, mapped to (session_title, first_slide_of_session) -- used for
# sessions-part-02.json. Must match the "## SESSION" lines in script.md exactly (prefix match).
SESSION_HEADERS = [
    ("## SESSION 1: Cloud definition and classification framework (slides 1-18)",
     "Session 1 — Cloud definition & classification framework (slides 1-18)"),
    ("## SESSION 2: Cloud identification gallery, eighteen real photographs (slides 19-36)",
     "Session 2 — Cloud identification gallery: 18 real photographs (slides 19-36)"),
    ("## SESSION 3: Satellite channels I", "Session 3 — Satellite channels I: VIS, Albedo, IR, Planck function (slides 37-52)"),
    ("## SESSION 4: Satellite channels II", "Session 4 — Satellite channels II: Water vapor & NIR 3.7 \u00b5m (slides 53-66)"),
]

# "### " subsection headers (prefix match) -> slide number to cue at that point.
SUBSECTION_SLIDE = [
    ("### What is a cloud? The WMO definition", 3),
    ("### Q1: what is the role of clouds?", 4),
    ("### Observing clouds: three methods", 5),
    ("### Three basic cloud shapes and three height bands", 6),
    ("### The ten-genus nomenclature table", 7),
    ("### The ISCCP cloud classification diagram", 8),
    ("### Cloud Atlas definitions: the first seven genus descriptions", 10),
    ("### The classic cloud-layer diagram: one picture, every cloud type", 16),
    ("### Four criteria for identifying cloud type", 17),
    ("### The VIS-versus-IR brightness positioning diagram", 18),
    ("### Let's make sure this sticks: a second pass through Session 1", 18),
    ("### Running the four criteria live", 36),
    ("### Why satellite channels sit where they sit on the spectrum", 37),
    ("### VIS channel characteristics", 38),
    ("### The albedo table and the thick-versus-thin worked exercise", 39),
    ("### VIS reading guide, and two satellites looking at the same typhoon", 40),
    ("### Two more albedo comparisons: droplet size, and water versus ice", 42),
    ("### Texture, visibility of thin Cirrus, and a real image from Vietnam", 44),
    ("### Three open discussion questions on VIS and albedo", 46),
    ("### IR channel characteristics and the negative-convention display", 47),
    ("### The Planck function and brightness temperature", 49),
    ("### Typhoon Kammuri and the brightness-temperature colour scale", 50),
    ("### The comma-shaped storm: a fully-answered VIS-IR cross comparison", 51),
    ('### Region "E": a reasoned call, not a printed answer', 52),
    ("### Let's make sure this sticks: a second pass through Session 3", 52),
    ("### The water-vapor channel: answering an open question from Lecture 1", 53),
    ("### WV brightness and moisture content", 54),
    ("### The physical mechanism: multi-layer absorption and re-emission", 55),
    ("### Dry, polar, and tropical atmospheres", 56),
    ("### Limits of the WV channel: a fully-answered Q&A", 57),
    ("### A satellite-label mismatch: GMS-5 versus MTSAT", 58),
    ("### Tracking the jet stream with water vapor", 59),
    ("### A real WV image over Vietnam, open question", 60),
    ("### The three-channel texture challenge", 61),
    ("### The NIR 3.7 micron channel: a hybrid character", 62),
    ("### Blackbody curves, hot spots, and a Planck-law recomputation", 63),
    ("### Real wildfire and typhoon images in NIR", 64),
    ("### Closing hands-on practice: real Himawari VIS and IR imagery with Python", 66),
    ("### Let's make sure this sticks: a second pass through Session 4", 66),
]

QUESTION_RE = re.compile(r"^Question (\w+):")


def strip_markdown_line(line: str) -> str:
    line = line.strip()
    if not line:
        return ""
    if line.startswith("#"):
        line = line.lstrip("#").strip()
        line = re.sub(r"\(slides?[^)]*\)", "", line, flags=re.IGNORECASE).strip()
    line = re.sub(r"[*_`]", "", line)
    return line


def parse_script():
    """Returns (cleaned_full_text, slide_markers, session_markers) where markers are lists
    of (word_offset, value) with word_offset = number of words in cleaned_full_text BEFORE
    that marker's line."""
    raw_lines = SCRIPT_MD.read_text(encoding="utf-8").splitlines()
    cleaned_lines = []
    slide_markers = []   # (word_offset, slide_number)
    session_markers = []  # (word_offset, session_title)
    running_words = 0

    for raw in raw_lines:
        stripped_raw = raw.strip()
        if not stripped_raw:
            continue

        matched_session = None
        for prefix, title in SESSION_HEADERS:
            if stripped_raw.startswith(prefix):
                matched_session = title
                break
        if matched_session:
            session_markers.append((running_words, matched_session))

        matched_slide = None
        for prefix, slide_n in SUBSECTION_SLIDE:
            if stripped_raw.startswith(prefix):
                matched_slide = slide_n
                break
        if matched_slide is None:
            qm = QUESTION_RE.match(stripped_raw)
            if qm and qm.group(1) in NUM_WORD:
                matched_slide = 19 + (NUM_WORD[qm.group(1)] - 3)
        if matched_slide is not None:
            slide_markers.append((running_words, matched_slide))

        cleaned = strip_markdown_line(raw)
        if not cleaned:
            continue
        cleaned_lines.append(cleaned)
        running_words += len(cleaned.split())

    full_text = "\n".join(cleaned_lines)
    assert len(full_text.split()) == running_words, "word-count bookkeeping mismatch"
    return full_text, slide_markers, session_markers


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


def probe_duration(path: Path) -> float:
    r = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "default=noprint_wrappers=1:nokey=1", str(path)],
        capture_output=True, text=True,
    )
    try:
        return float(r.stdout.strip())
    except ValueError:
        return 0.0


def probe_ok(path: Path) -> bool:
    if not path.exists() or path.stat().st_size < 200:
        return False
    return probe_duration(path) >= MIN_VALID_SECONDS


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


def render_audio(chunks):
    CHUNK_DIR.mkdir(parents=True, exist_ok=True)
    for i, c in enumerate(chunks):
        out_path = CHUNK_DIR / f"chunk-{i:04d}.mp3"
        if probe_ok(out_path):
            continue
        ok = synth_one(c, out_path)
        if not ok:
            synth_one(c, out_path)
        if (i + 1) % 20 == 0 or i == len(chunks) - 1:
            print(f"  rendered {i+1}/{len(chunks)} chunks", flush=True)

    missing = [i for i in range(len(chunks)) if not probe_ok(CHUNK_DIR / f"chunk-{i:04d}.mp3")]
    if missing:
        raise SystemExit(f"FAILED: {len(missing)} chunks never rendered: {missing[:20]}")

    list_file = CHUNK_DIR / "list.txt"
    with open(list_file, "w") as f:
        for i in range(len(chunks)):
            p = (CHUNK_DIR / f"chunk-{i:04d}.mp3").resolve()
            f.write(f"file '{p}'\n")

    AUDIO_DIR.mkdir(parents=True, exist_ok=True)
    out_mp3 = AUDIO_DIR / f"part-{PART}.mp3"
    result = subprocess.run(
        ["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(list_file),
         "-c:a", "libmp3lame", "-q:a", "4", str(out_mp3)],
        capture_output=True, text=True,
    )
    if result.returncode != 0:
        raise SystemExit(f"ffmpeg concat failed: {result.stderr[-1000:]}")
    dur = probe_duration(out_mp3)
    print(f"[done] {out_mp3} ({dur/60:.1f} min, {dur:.1f} s)", flush=True)
    return out_mp3, dur


def real_chunk_durations(n_chunks):
    return [probe_duration(CHUNK_DIR / f"chunk-{i:04d}.mp3") for i in range(n_chunks)]


def word_offset_to_time(word_offset, chunk_word_counts, chunk_durations, chunk_word_starts):
    """Map a word offset in the full cleaned text to a real time in seconds, anchored to
    real per-chunk ffprobe durations, interpolating by word fraction strictly within the
    one chunk the offset falls into."""
    t = 0.0
    for i, (wstart, wcount, dur) in enumerate(zip(chunk_word_starts, chunk_word_counts, chunk_durations)):
        wend = wstart + wcount
        if word_offset < wend or i == len(chunk_word_starts) - 1:
            frac = 0.0 if wcount == 0 else max(0.0, min(1.0, (word_offset - wstart) / wcount))
            return t + dur * frac
        t += dur
    return t


def main():
    full_text, slide_markers, session_markers = parse_script()
    chunks = chunk_text(full_text)
    print(f"Part {PART}: {len(full_text.split())} words, {len(chunks)} TTS chunks "
          f"(say, {VOICE}, local)", flush=True)
    print(f"  slide markers: {len(slide_markers)}, session markers: {len(session_markers)}", flush=True)

    render_audio(chunks)
    durations = real_chunk_durations(len(chunks))
    if any(d <= 0 for d in durations):
        raise SystemExit("some chunk durations are zero after render -- aborting timing build")

    chunk_word_counts = [len(c.split()) for c in chunks]
    chunk_word_starts = []
    running = 0
    for wc in chunk_word_counts:
        chunk_word_starts.append(running)
        running += wc
    assert running == len(full_text.split()), "chunk word counts don't sum to full text word count"

    def t_of(word_offset):
        return round(word_offset_to_time(word_offset, chunk_word_counts, durations, chunk_word_starts), 2)

    # --- cues (slide images) ---
    cues = []
    for word_offset, slide_n in slide_markers:
        cues.append({"t": t_of(word_offset), "slide": f"L2/{slide_n:03d}.webp",
                     "label": f"Slide {slide_n}"})
    cues.sort(key=lambda c: c["t"])
    deduped = []
    for c in cues:
        if deduped and deduped[-1]["slide"] == c["slide"]:
            continue
        deduped.append(c)
    cues = deduped
    total_sec = sum(durations)
    with open(TIMING_DIR / f"part-{PART}.json", "w") as f:
        json.dump({"part": PART, "audio_duration_sec": round(total_sec, 2), "cues": cues}, f,
                   ensure_ascii=False, indent=2)
    print(f"  wrote {len(cues)} cues", flush=True)

    # --- sessions ---
    sessions = [{"t": t_of(wo), "title": title} for wo, title in session_markers]
    sessions.sort(key=lambda s: s["t"])
    with open(TIMING_DIR / f"sessions-part-{PART}.json", "w") as f:
        json.dump({"part": PART, "sessions": sessions}, f, ensure_ascii=False, indent=2)
    print(f"  wrote {len(sessions)} sessions", flush=True)

    # --- lyrics (fine-grained, two-layer: real chunk duration outer, word-ratio inner) ---
    MAX_LINE_WORDS = 18

    def split_into_short_lines(chunk_str, max_words=MAX_LINE_WORDS):
        sentences = re.split(r"(?<=[.!?\u2026:])\s+", chunk_str.strip())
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
        return lines if lines else [chunk_str]

    out_lines = []
    t = 0.0
    for chunk_str, dur in zip(chunks, durations):
        sub_lines = split_into_short_lines(chunk_str)
        total_words = sum(len(l.split()) for l in sub_lines) or 1
        sub_t = t
        for sl in sub_lines:
            out_lines.append({"t": round(sub_t, 2), "text": sl})
            w = len(sl.split())
            sub_t += dur * (w / total_words)
        t += dur

    with open(TIMING_DIR / f"lyrics-part-{PART}.json", "w") as f:
        json.dump({"part": PART, "total_sec": round(t, 2), "lines": out_lines}, f,
                   ensure_ascii=False, indent=2)
    print(f"  wrote {len(out_lines)} lyric lines, total {t:.1f}s", flush=True)


if __name__ == "__main__":
    main()
