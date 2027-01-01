#!/usr/bin/env python3
"""BP311 podcast: script -> TTS chunks -> one mp3 per part and language -> timing json.

  python3 podcast-build/make_part.py            parse and check every script (no audio)
  python3 podcast-build/make_part.py --tts [L2_01 ...] [--lang en|vi]
                                                render (needs edge-tts >= 7.4.3 and ffmpeg)

Scripts: podcast-build/scripts/L{1,2}_NN.{en,vi}.md
  # id | Title | Subtitle
  ## 1.1 | Session title
  @11          <- lecture slide shown from here on
  one paragraph per line
TTS chunks are cached outside the site (env BP311_CHUNKS, default <project>/_work/podcast-L2/chunks);
a chunk is re-rendered only when its spoken text changes."""
import asyncio, hashlib, json, os, pathlib, re, subprocess, sys

HERE = pathlib.Path(__file__).resolve().parent
SITE = HERE.parent
SCRIPTS = HERE / "scripts"
PODCAST = SITE / "podcast"
CHUNKS = pathlib.Path(os.environ.get("BP311_CHUNKS") or SITE.parents[1] / "_work" / "podcast-L2" / "chunks")
VOICES = {"en": "en-US-AndrewNeural", "vi": "vi-VN-NamMinhNeural"}
SLIDES = {"L1": 87, "L2": 47}
GAP_PARA, GAP_SESSION = 0.35, 1.4
MAXCH = 650

COMMON = [(r"\bkatG\b", "kat G"), (r"\brpoB\b", "R P O B"), (r"\brpoA\b", "R P O A"), (r"\brpoC\b", "R P O C"),
          (r"\bembB\b", "emb B"), (r"\bpncA\b", "P N C A"), (r"\bgyrA\b", "gyr A"), (r"\bgyrB\b", "gyr B"),
          (r"\binhA\b", "inh A"), (r"\bgidB\b", "gid B"), (r"\brpsL\b", "R P S L"), (r"\brrs\b", "R R S"),
          (r"\bXDR\b", "X D R"), (r"\bMDR\b", "M D R"), (r"\bRR\b", "R R"), (r"\bDS-TB\b", "D S T B"),
          (r"\bMTBDRplus\b", "M T B D R plus"), (r"\bMTBDRsl\b", "M T B D R S L"), (r"\bUSTH\b", "U S T H")]
GLOSSARY = {
    "en": [(r"\bIS6110\b", "I S sixty one ten"), (r"\bIS1081\b", "I S ten eighty one"), (r"\bPvuII\b", "P V U two"),
           (r"\bH37Rv\b", "H thirty seven R V"), (r"\bEAI4-VNM\b", "E A I four V N M")] + COMMON,
    "vi": [(r"\bIS6110\b", "I S sáu một một không"), (r"\bIS1081\b", "I S một không tám một"),
           (r"\bPvuII\b", "P v u hai"), (r"\bH37Rv\b", "H ba bảy R v"), (r"\bEAI4-VNM\b", "E A I bốn V N M"),
           (r"\bWHO\b", "vê kép hát ô")] + COMMON,
}


def spoken(t, lang):
    for a, b in GLOSSARY[lang]:
        t = re.sub(a, b, t)
    return re.sub(r"\s+", " ", t).strip()


def stems(lang=None):
    """Script stems such as L1_01 that have a script in the given language (or any)."""
    found = {f.name.split(".")[0] for f in SCRIPTS.glob(f"L[12]_*.{lang or '*'}.md")}
    return sorted(found)


def parse(stem, lang):
    lec = stem.split("_")[0]
    f = SCRIPTS / f"{stem}.{lang}.md"
    part = dict(id=stem.replace("_", "-"), lec=lec, title="", sub="", sessions=[])
    cur = slide = None
    for raw in f.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line:
            continue
        if line.startswith("## "):
            bits = [b.strip() for b in line[3:].split("|")]
            cur = dict(id=bits[0], title=bits[1], paras=[])
            part["sessions"].append(cur)
        elif line.startswith("# "):
            bits = [b.strip() for b in line[2:].split("|")]
            part["title"] = bits[1] if len(bits) > 1 else bits[0]
            part["sub"] = bits[2] if len(bits) > 2 else ""
        elif re.fullmatch(r"@\d+", line):
            slide = int(line[1:])
            assert 1 <= slide <= SLIDES[lec], f"{f.name}: slide {slide} out of range"
        else:
            assert cur is not None and slide is not None, f"{f.name}: text before a session or slide marker: {line[:60]}"
            cur["paras"].append(dict(slide=slide, text=line))
    assert part["sessions"] and all(s["paras"] for s in part["sessions"]), f"{f.name}: empty part or session"
    for s in part["sessions"]:
        s["slides"] = sorted({p["slide"] for p in s["paras"]})
    return part


def sentences(text):
    out = []
    for piece in re.split(r"(?<=[.!?])\s+", text):
        if out and piece[:1].islower():
            out[-1] += " " + piece
        elif piece.strip():
            out.append(piece.strip())
    return out


def chunks_of(part):
    out = []
    for si, s in enumerate(part["sessions"]):
        for pi, p in enumerate(s["paras"]):
            cur = ""
            for sent in sentences(p["text"]):
                if cur and len(cur) + len(sent) + 1 > MAXCH:
                    out.append(dict(s=si, p=pi, slide=p["slide"], text=cur))
                    cur = ""
                cur = (cur + " " + sent).strip()
            if cur:
                out.append(dict(s=si, p=pi, slide=p["slide"], text=cur))
    return out


def chunk_path(stem, lang, text):
    h = hashlib.md5((VOICES[lang] + spoken(text, lang)).encode()).hexdigest()[:12]
    return CHUNKS / f"{stem}.{lang}" / f"{h}.mp3"


def dur(path):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(path)],
                       capture_output=True, text=True)
    try:
        return float(r.stdout.strip())
    except ValueError:
        return 0.0


async def render(stem, lang, chs):
    todo = {}
    for c in chs:
        p = chunk_path(stem, lang, c["text"])
        if not (p.exists() and dur(p) > 0.5):
            todo[p] = spoken(c["text"], lang)
    print(f"{stem}.{lang}: {len(chs)} chunks, {len(todo)} to render", flush=True)
    if not todo:
        return
    import edge_tts
    sem = asyncio.Semaphore(2)
    fails = []

    async def one(p, text):
        p.parent.mkdir(parents=True, exist_ok=True)
        tmp = p.with_suffix(".tmp.mp3")
        async with sem:
            for attempt in range(10):
                try:
                    await asyncio.wait_for(edge_tts.Communicate(text, VOICES[lang]).save(str(tmp)), timeout=60)
                    if dur(tmp) > 0.5:
                        tmp.rename(p)
                        return
                except Exception as e:
                    print(f"  retry {attempt + 1} {p.name}: {type(e).__name__}", flush=True)
                await asyncio.sleep(min(2 + attempt * 4, 20))
            fails.append(p.name)

    await asyncio.gather(*[one(p, t) for p, t in todo.items()])
    if fails:
        raise SystemExit(f"{stem}.{lang}: FAILED chunks {fails} (run again to retry)")


def silence(sec, path):
    if not path.exists():
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "lavfi", "-i", "anullsrc=r=24000:cl=mono",
                        "-t", str(sec), "-c:a", "libmp3lame", "-b:a", "48k", str(path)], check=True)


def assemble(stem, lang, part, chs):
    sd = CHUNKS / f"{stem}.{lang}"
    g1, g2 = sd / "gap_p.mp3", sd / "gap_s.mp3"
    silence(GAP_PARA, g1)
    silence(GAP_SESSION, g2)
    d1, d2 = dur(g1), dur(g2)
    t, files, cues, lyrics, starts, ends = 0.0, [], [], [], {}, {}
    prev = last = None
    for c in chs:
        p = chunk_path(stem, lang, c["text"])
        d = dur(p)
        assert d > 0.5, f"missing chunk {p}"
        if prev is not None:
            if c["s"] != prev["s"]:
                files.append(g2); t += d2
            elif c["p"] != prev["p"]:
                files.append(g1); t += d1
        starts.setdefault(c["s"], round(t, 2))
        if c["slide"] != last:
            cues.append(dict(t=round(t, 2), slide=c["slide"])); last = c["slide"]
        sents = sentences(c["text"])
        total = sum(len(x.split()) for x in sents) or 1
        acc = 0
        for sent in sents:
            lyrics.append(dict(t=round(t + d * acc / total, 2), s=c["s"], text=sent))
            acc += len(sent.split())
        files.append(p); t += d; prev = c
        ends[c["s"]] = round(t, 2)
    listf = sd / "list.txt"
    listf.write_text("".join("file '%s'\n" % str(f).replace("'", "'\\''") for f in files), encoding="utf-8")
    out = PODCAST / "audio" / f"{part['id']}.{lang}.mp3"
    out.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(listf),
                    "-c:a", "libmp3lame", "-b:a", "48k", "-ac", "1", "-ar", "24000", str(out)], check=True)
    real = dur(out)
    assert abs(real - t) < max(2.0, 0.004 * t), f"timing drift in {out.name}: computed {t:.1f}s, real {real:.1f}s"
    data = dict(id=part["id"], lang=lang, audio=f"audio/{out.name}", duration=round(real, 2), cues=cues, lyrics=lyrics,
                sessions=[dict(id=s["id"], title=s["title"], t=starts[i], end=ends[i], slides=s["slides"])
                          for i, s in enumerate(part["sessions"])])
    (PODCAST / "data").mkdir(parents=True, exist_ok=True)
    (PODCAST / "data" / f"{part['id']}.{lang}.json").write_text(json.dumps(data, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print(f"OK {out.name}: {real / 60:.1f} min, {out.stat().st_size / 1e6:.1f} MB, {len(cues)} slide cues, {len(lyrics)} lines", flush=True)


def main(argv):
    langs = [argv[argv.index("--lang") + 1]] if "--lang" in argv else ["en", "vi"]
    wanted = [a for a in argv if re.fullmatch(r"L[12]_\w+", a)]
    failed = []   # keep going past a part whose chunks fail, report all of them at the end
    for stem in wanted or stems():
        parts = {l: parse(stem, l) for l in ("en", "vi")}   # both languages must exist
        shape = lambda p: [(s["id"], s["slides"]) for s in p["sessions"]]
        assert shape(parts["en"]) == shape(parts["vi"]), f"{stem}: EN and VI sessions/slides differ: {shape(parts['en'])} vs {shape(parts['vi'])}"
        for lang in langs:
            part = parts[lang]
            chs = chunks_of(part)
            words = sum(len(p["text"].split()) for s in part["sessions"] for p in s["paras"])
            print(f"{stem}.{lang}: {len(part['sessions'])} sessions, {words} words, {len(chs)} chunks")
            if "--tts" in argv:
                try:
                    asyncio.run(render(stem, lang, chs))
                except SystemExit as e:
                    print(e, flush=True)
                    failed.append(f"{stem}.{lang}")
                    continue
                assemble(stem, lang, part, chs)
    if failed:
        raise SystemExit(f"FAILED parts (run again to retry): {failed}")


if __name__ == "__main__":
    main(sys.argv[1:])
