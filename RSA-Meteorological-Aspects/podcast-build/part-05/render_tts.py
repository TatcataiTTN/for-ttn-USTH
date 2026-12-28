#!/usr/bin/env python3
"""Render podcast-build/part-05/script.md -> podcast/audio/part-05.mp3 via macOS `say` (Samantha, -r 120)
+ ffmpeg, and build all timing files: part-05.json (slide cues), sessions-part-05.json,
lyrics-part-05.json. Checkpoints are built separately by build_checkpoints.py.

Two-level timing, anchored to real ffprobe-measured chunk durations (see pitfalls.md #7):
outer boundary = real duration of each rendered TTS chunk; inner (lyric lines, slide-marker
positions, session-start positions) = word-count-ratio interpolation strictly WITHIN the chunk
that contains them, never across the whole part.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent          # podcast-build/part-05/
REPO = ROOT.parent.parent                        # RSA-Meteorological-Aspects/
SCRIPT_PATH = ROOT / "script.md"
CHUNK_DIR = REPO / "podcast" / "audio" / "chunks" / "part-05"
AUDIO_OUT = REPO / "podcast" / "audio" / "part-05.mp3"
TIMING_DIR = REPO / "podcast" / "timing"

VOICE = "Samantha"
RATE = "120"
MAX_CHARS = 1000
MIN_VALID_SECONDS = 0.05
MAX_LINE_WORDS = 18

SESSION_MARKER_RE = re.compile(r"^##\s*SESSION\s+(\d+):\s*(.+)$")
SLIDE_MARKER_RE = re.compile(r"\{\{SLIDE:(\d{3})\}\}\s*")


def load_raw():
    return SCRIPT_PATH.read_text(encoding="utf-8")


def strip_to_clean_with_markers(raw: str):
    """Walk the raw markdown line by line, stripping markdown syntax (headers, bullets,
    emphasis chars) for speech, but KEEP {{SLIDE:NNN}} markers and record session headers
    as separate marker events, anchored to the running word-count position in the cleaned
    text stream (so they can later be mapped to real chunk-relative time)."""
    session_events = []  # (word_index_in_clean_stream, session_num, title)
    slide_events = []    # (word_index_in_clean_stream, slide_num)
    clean_words = []     # list of words (for word-count accounting)
    clean_lines = []     # lines with markers still embedded, for sentence/chunk splitting later

    for raw_line in raw.splitlines():
        line = raw_line.strip()
        if not line:
            continue
        if line.startswith("---"):
            continue
        m = SESSION_MARKER_RE.match(line)
        if m:
            # Session header line: record event at current word position, then speak
            # the de-hashed text itself (so sessions are announced in the audio too).
            session_events.append((len(clean_words), int(m.group(1)), m.group(2).strip()))
            line = line.lstrip("#").strip()
        elif line.startswith("#"):
            line = line.lstrip("#").strip()

        line = re.sub(r"[*_`]", "", line)
        line = re.sub(r"^-\s+", "", line)

        # Extract slide markers in this line, recording word-position, then strip them
        # from the text that will actually be chunked/spoken. Handle markers by splitting
        # the line around them so the word index is measured at the marker's exact position.
        pos = 0
        line_parts = []
        for mo in SLIDE_MARKER_RE.finditer(line):
            before = line[pos:mo.start()]
            line_parts.append(before)
            word_idx = len(clean_words) + len(" ".join(line_parts).split())
            slide_events.append((word_idx, int(mo.group(1))))
            pos = mo.end()
        line_parts.append(line[pos:])
        line_wo_markers = "".join(line_parts)

        if line_wo_markers.strip():
            clean_lines.append(line_wo_markers.strip())
            clean_words.extend(line_wo_markers.split())

    clean_text = "\n".join(clean_lines)
    return clean_text, session_events, slide_events, len(clean_words)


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
    d = probe_duration(path)
    return d is not None and d >= MIN_VALID_SECONDS


def synth_one(text: str, out_path: Path) -> bool:
    aiff_path = out_path.with_suffix(".aiff")
    try:
        subprocess.run(
            ["say", "-v", VOICE, "-r", RATE, "-o", str(aiff_path), "--", text],
            check=True, capture_output=True, timeout=180,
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


def split_into_short_lines(chunk_text_str: str, max_words: int = MAX_LINE_WORDS):
    sentences = re.split(r"(?<=[.!?\u2026:])\s+", chunk_text_str.strip())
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
    return lines if lines else [chunk_text_str]


def main():
    raw = load_raw()
    clean_text, session_events, slide_events, total_words = strip_to_clean_with_markers(raw)
    print(f"Clean text: {total_words} words, {len(session_events)} sessions, {len(slide_events)} slide markers")

    chunks = chunk_text(clean_text)
    print(f"Chunked into {len(chunks)} TTS chunks (max {MAX_CHARS} chars each)")

    CHUNK_DIR.mkdir(parents=True, exist_ok=True)
    for i, c in enumerate(chunks):
        out_path = CHUNK_DIR / f"chunk-{i:04d}.mp3"
        if probe_ok(out_path):
            continue
        ok = synth_one(c, out_path)
        if not ok:
            ok = synth_one(c, out_path)
        if not ok:
            print(f"[FATAL] chunk {i} failed twice")
            sys.exit(1)
        if (i + 1) % 20 == 0:
            print(f"  rendered {i+1}/{len(chunks)}", flush=True)

    missing = [i for i in range(len(chunks)) if not probe_ok(CHUNK_DIR / f"chunk-{i:04d}.mp3")]
    if missing:
        print(f"[FATAL] {len(missing)} chunks missing/invalid: {missing[:10]}")
        sys.exit(1)

    # Real durations per chunk, and cumulative start time per chunk.
    durations = [probe_duration(CHUNK_DIR / f"chunk-{i:04d}.mp3") for i in range(len(chunks))]
    starts = []
    t = 0.0
    for d in durations:
        starts.append(t)
        t += d
    total_duration = t
    print(f"Total real audio duration: {total_duration:.2f}s = {total_duration/60:.2f} min = {total_duration/3600:.3f} h")

    # Concatenate chunks into final mp3.
    list_file = CHUNK_DIR / "list.txt"
    with open(list_file, "w") as f:
        for i in range(len(chunks)):
            p = (CHUNK_DIR / f"chunk-{i:04d}.mp3").resolve()
            f.write(f"file '{p}'\n")
    AUDIO_OUT.parent.mkdir(parents=True, exist_ok=True)
    result = subprocess.run(
        ["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(list_file),
         "-c:a", "libmp3lame", "-q:a", "4", str(AUDIO_OUT)],
        capture_output=True, text=True,
    )
    if result.returncode != 0:
        print(f"[FATAL] ffmpeg concat failed: {result.stderr[-800:]}")
        sys.exit(1)
    final_duration = probe_duration(AUDIO_OUT)
    print(f"Concatenated -> {AUDIO_OUT} ({final_duration/60:.2f} min, {final_duration/3600:.3f} h)")

    # --- Build word-index -> chunk-relative-time mapping ---
    # chunk_word_starts[i] = cumulative word count BEFORE chunk i begins (in the clean/chunked stream).
    chunk_word_counts = [len(c.split()) for c in chunks]
    chunk_word_starts = []
    acc = 0
    for wc in chunk_word_counts:
        chunk_word_starts.append(acc)
        acc += wc

    def word_index_to_time(word_idx):
        # find chunk containing this word index
        ci = 0
        for i in range(len(chunks)):
            lo = chunk_word_starts[i]
            hi = lo + chunk_word_counts[i]
            if lo <= word_idx < hi or i == len(chunks) - 1:
                ci = i
                break
        lo = chunk_word_starts[ci]
        wc = max(1, chunk_word_counts[ci])
        frac = min(1.0, max(0.0, (word_idx - lo) / wc))
        return starts[ci] + frac * durations[ci]

    # --- cues (part-05.json): slide markers ---
    cues = []
    for word_idx, slide_num in slide_events:
        tt = word_index_to_time(word_idx)
        cues.append({"t": round(tt, 2), "slide": f"L5/{slide_num:03d}.webp", "label": str(slide_num)})
    cues.sort(key=lambda c: c["t"])
    with open(TIMING_DIR / "part-05.json", "w") as f:
        json.dump({"part": "05", "audio_duration_sec": round(final_duration, 3), "cues": cues}, f,
                   ensure_ascii=False, indent=2)
    print(f"Wrote {len(cues)} slide cues -> timing/part-05.json")

    # --- sessions-part-05.json ---
    sessions = []
    for word_idx, sess_num, title in session_events:
        tt = word_index_to_time(word_idx)
        sessions.append({"t": round(tt, 2), "title": f"Session {sess_num} \u2014 {title}"})
    sessions.sort(key=lambda s: s["t"])
    with open(TIMING_DIR / "sessions-part-05.json", "w") as f:
        json.dump({"part": "05", "sessions": sessions}, f, ensure_ascii=False, indent=2)
    print(f"Wrote {len(sessions)} sessions -> timing/sessions-part-05.json")

    # --- lyrics-part-05.json: two-layer (real chunk boundary + within-chunk word-ratio) ---
    out_lines = []
    for chunk_str, start_t, dur in zip(chunks, starts, durations):
        sub_lines = split_into_short_lines(chunk_str)
        total_w = sum(len(l.split()) for l in sub_lines) or 1
        sub_t = start_t
        for sl in sub_lines:
            out_lines.append({"t": round(sub_t, 2), "text": sl})
            w = len(sl.split())
            sub_t += dur * (w / total_w)
    with open(TIMING_DIR / "lyrics-part-05.json", "w") as f:
        json.dump({"part": "05", "total_sec": round(final_duration, 2), "lines": out_lines}, f,
                   ensure_ascii=False, indent=2)
    print(f"Wrote {len(out_lines)} lyric lines -> timing/lyrics-part-05.json")


if __name__ == "__main__":
    main()
