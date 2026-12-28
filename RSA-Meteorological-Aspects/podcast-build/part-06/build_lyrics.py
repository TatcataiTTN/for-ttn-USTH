#!/usr/bin/env python3
"""Build podcast/timing/lyrics-part-06.json: fine-grained text-to-time captions.

Two-level timing: the outer boundary (start time of each TTS chunk, chunk
duration) is exact, measured directly from the real rendered chunk mp3 files
(podcast-build/part-06/chunks/chunk-XXXX.mp3) -- the same chunks concatenated
into podcast/audio/part-06.mp3. Each chunk's text is split into short
sentence-level lines, and time WITHIN the chunk is distributed across those
lines proportionally by word count -- bounded by the exact chunk start/end,
so drift cannot accumulate across the whole part, only within one ~1000-char
chunk (a few seconds at most). See references/pitfalls.md #7.
"""
import json
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SITE_ROOT = ROOT.parent.parent
TIMING_DIR = SITE_ROOT / "podcast" / "timing"
CHUNK_DIR = ROOT / "chunks"
MAX_LINE_WORDS = 18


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


def split_into_short_lines(chunk_text_str: str, max_words: int = MAX_LINE_WORDS):
    sentences = re.split(r"(?<=[.!?…:])\s+", chunk_text_str.strip())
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


def duration(path: Path) -> float:
    r = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "default=noprint_wrappers=1:nokey=1", str(path)],
        capture_output=True, text=True,
    )
    return float(r.stdout.strip())


def main():
    raw = (ROOT / "script.md").read_text(encoding="utf-8")
    texts = chunk_text(strip_markdown(raw))
    chunk_files = sorted(CHUNK_DIR.glob("chunk-*.mp3"))
    assert len(chunk_files) == len(texts), f"mismatch: {len(texts)} text chunks vs {len(chunk_files)} audio files"

    out_lines = []
    t = 0.0
    for chunk_str, f in zip(texts, chunk_files):
        chunk_dur = duration(f)
        sub_lines = split_into_short_lines(chunk_str)
        total_words = sum(len(l.split()) for l in sub_lines) or 1
        sub_t = t
        for sl in sub_lines:
            out_lines.append({"t": round(sub_t, 2), "text": sl})
            w = len(sl.split())
            sub_t += chunk_dur * (w / total_words)
        t += chunk_dur

    out_path = TIMING_DIR / "lyrics-part-06.json"
    with open(out_path, "w") as f:
        json.dump({"part": "06", "total_sec": round(t, 2), "lines": out_lines}, f, ensure_ascii=False, indent=2)
    print(f"part-06: {len(out_lines)} short lyric lines, total {t:.1f}s -> {out_path}")


if __name__ == "__main__":
    main()
