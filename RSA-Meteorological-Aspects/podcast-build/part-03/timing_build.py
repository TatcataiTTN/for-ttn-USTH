#!/usr/bin/env python3
"""Build podcast/timing/part-03.json (slide cues), sessions-part-03.json, and
lyrics-part-03.json for Part 03, anchored to the REAL ffprobe-measured chunk durations in
chunks.json (produced by render.py). Two-level timing, per pitfalls.md #7:
  - outer level: each TTS chunk's real start time = cumulative sum of real prior chunk durations.
  - inner level: a word's time within its chunk is interpolated by word-count ratio -- bounded
    by that chunk's real duration, so error can never accumulate across the whole part.

Slide markers ([[SLIDE:N]]) and "## SESSION n (slides ...)" headers in script.md are both
assigned a word-offset into the cleaned (flattened) text by replaying the exact same
strip_markdown line-processing used by render.py, then located inside the real chunk timeline
by the same word-offset method used for lyrics lines.
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent  # podcast-build/part-03/
SITE_ROOT = ROOT.parent.parent
TIMING_DIR = SITE_ROOT / "podcast" / "timing"
SCRIPT_PATH = ROOT / "script.md"
CHUNKS_PATH = ROOT / "chunks.json"
MAX_LINE_WORDS = 18

SESSION_TITLES = {
    1: "Session 1 — Digital images & radiometric resolution (slides 1-10)",
    2: "Session 2 — Point operations: stretch, gamma, histogram equalization (slides 11-17)",
    3: "Session 3 — User-defined curves: ZA, BD/Dvorak, and MB (slides 18-26)",
    4: "Session 4 — Color composites & band-math RGB products (slides 27-36)",
    5: "Session 5 — Spatial filters & Python practice (slides 37-44)",
}

# slide -> which session it belongs to, for cue captions
SESSION_OF_SLIDE = {}
for s, (lo, hi) in {1: (1, 10), 2: (11, 17), 3: (18, 26), 4: (27, 36), 5: (37, 44)}.items():
    for n in range(lo, hi + 1):
        SESSION_OF_SLIDE[n] = s


def strip_markdown_tracking(raw: str):
    """Same cleaning as render.py's strip_markdown, but also returns, for every
    [[SLIDE:N]] marker and every '## SESSION n' header, the word-offset into the cleaned
    text at which it occurs (i.e. how many cleaned words preceded it)."""
    out_lines = []
    word_count = 0
    slide_offsets = []     # (slide_n, word_offset)
    session_offsets = []   # (session_n, word_offset)

    for raw_line in raw.splitlines():
        line = raw_line.strip()
        if not line:
            continue
        if line.startswith("---"):
            continue
        m = re.match(r"^\[\[SLIDE:(\d+)\]\]$", line)
        if m:
            slide_offsets.append((int(m.group(1)), word_count))
            continue
        if line.startswith("#"):
            sm = re.match(r"^#+\s*SESSION\s+(\d+)\b", line)
            if sm:
                session_offsets.append((int(sm.group(1)), word_count))
            line = line.lstrip("#").strip()
            line = re.sub(r"\(~?\d+\s*min\)", "", line, flags=re.IGNORECASE).strip()
        line = re.sub(r"[*_`]", "", line)
        line = re.sub(r"^-\s+", "", line)
        if line:
            out_lines.append(line)
            word_count += len(line.split())

    return "\n".join(out_lines), slide_offsets, session_offsets


def chunk_text(text: str, max_chars: int = 1000):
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


def word_offset_to_time(offset, chunk_word_starts, chunk_starts, chunk_durs, chunk_word_counts):
    """chunk_word_starts[i] = cumulative word count before chunk i."""
    n = len(chunk_word_starts)
    idx = 0
    for i in range(n):
        if chunk_word_starts[i] <= offset:
            idx = i
        else:
            break
    local = offset - chunk_word_starts[idx]
    wc = chunk_word_counts[idx] or 1
    frac = min(max(local / wc, 0.0), 1.0)
    return chunk_starts[idx] + chunk_durs[idx] * frac


def main():
    raw = SCRIPT_PATH.read_text(encoding="utf-8")
    cleaned, slide_offsets, session_offsets = strip_markdown_tracking(raw)

    with open(CHUNKS_PATH) as f:
        chunk_records = json.load(f)["chunks"]
    chunk_texts = [c["text"] for c in chunk_records]
    chunk_durs = [c["dur"] for c in chunk_records]

    # sanity: re-chunking the cleaned text must reproduce the exact same chunk texts, since
    # that's what render.py actually synthesized -- if this ever drifts, timing would silently
    # misalign, so fail loudly instead.
    recomputed = chunk_text(cleaned)
    assert recomputed == chunk_texts, (
        f"chunk text mismatch: {len(recomputed)} recomputed vs {len(chunk_texts)} rendered -- "
        "script.md changed after render.py ran; re-run render.py first"
    )

    chunk_word_counts = [len(t.split()) for t in chunk_texts]
    chunk_word_starts = []
    acc = 0
    for wc in chunk_word_counts:
        chunk_word_starts.append(acc)
        acc += wc
    total_words = acc
    assert total_words == len(cleaned.split())

    chunk_starts = []
    acc_t = 0.0
    for d in chunk_durs:
        chunk_starts.append(acc_t)
        acc_t += d
    total_sec = acc_t

    def t_of(offset):
        return word_offset_to_time(offset, chunk_word_starts, chunk_starts, chunk_durs, chunk_word_counts)

    # ---- sessions-part-03.json ----
    session_offsets.sort(key=lambda x: x[1])
    session_times = [(s, t_of(off)) for s, off in session_offsets]
    sessions_out = []
    for i, (s, t) in enumerate(session_times):
        end_t = session_times[i + 1][1] if i + 1 < len(session_times) else total_sec
        minutes = round((end_t - t) / 60)
        title = f"{SESSION_TITLES[s]} (~{minutes} min)"
        sessions_out.append({"t": round(t, 2), "title": title})
    with open(TIMING_DIR / "sessions-part-03.json", "w") as f:
        json.dump({"part": "03", "sessions": sessions_out}, f, ensure_ascii=False, indent=2)
    print(f"sessions-part-03.json: {len(sessions_out)} sessions")

    # ---- part-03.json (slide cues) ----
    slide_offsets.sort(key=lambda x: x[1])
    cues_out = [{"t": 0.0, "slide": "L3/001.webp", "label": "Intro — " + SESSION_TITLES[1]}]
    for slide_n, off in slide_offsets:
        t = t_of(off)
        sess = SESSION_OF_SLIDE.get(slide_n, 1)
        cues_out.append({
            "t": round(t, 2),
            "slide": f"L3/{slide_n:03d}.webp",
            "label": SESSION_TITLES[sess],
        })
    with open(TIMING_DIR / "part-03.json", "w") as f:
        json.dump({"part": "03", "audio_duration_sec": round(total_sec, 2), "cues": cues_out}, f,
                   ensure_ascii=False, indent=2)
    print(f"part-03.json: {len(cues_out)} slide cues, duration {total_sec:.1f}s")

    # ---- lyrics-part-03.json (two-level: real chunk time + in-chunk word-ratio interpolation) ----
    out_lines = []
    t = 0.0
    for chunk_str, dur in zip(chunk_texts, chunk_durs):
        sub_lines = split_into_short_lines(chunk_str)
        total_w = sum(len(l.split()) for l in sub_lines) or 1
        sub_t = t
        for sl in sub_lines:
            out_lines.append({"t": round(sub_t, 2), "text": sl})
            w = len(sl.split())
            sub_t += dur * (w / total_w)
        t += dur
    with open(TIMING_DIR / "lyrics-part-03.json", "w") as f:
        json.dump({"part": "03", "total_sec": round(t, 2), "lines": out_lines}, f,
                   ensure_ascii=False, indent=2)
    print(f"lyrics-part-03.json: {len(out_lines)} short lyric lines, total {t:.1f}s")


if __name__ == "__main__":
    main()
