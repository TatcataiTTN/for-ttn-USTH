# -*- coding: utf-8 -*-
"""RSA podcast (player v2, ARS template): one Part = one lecture (L1..L6). Script
(podcast-build/scripts/part-NN.md) -> TTS chunks -> one mp3 -> timing json.

Usage:  python3 podcast-build/make_part.py 01            (parse + check only, no audio)
        python3 podcast-build/make_part.py 01 --tts      (render missing chunks with edge-tts,
                                                            assemble the mp3, write podcast/data/part-01.json)
Must run with the venv that has edge-tts 7.4.3: work/podcast/venv/bin/python3 podcast-build/make_part.py 01 --tts

Script format (see podcast-build/scripts/part-01.md):
  # Part 01 | Title | Subtitle
  ## 1.1 | Session title | modules: L1 | topics: history; orbits | exam: 0
  @4             <- from here on the slide shown is lecture page 4 of THIS part's lecture (until the next @)
  Paragraph text ...
Everything spoken is plain English words: numbers and symbols are written as they are said
(edge-tts handles digits/symbols reasonably, but spell out anything that reads wrong -- test a
sample chunk first if unsure).
"""
import asyncio, hashlib, json, os, pathlib, re, subprocess, sys

HERE = pathlib.Path(__file__).resolve().parent
SITE = HERE.parent                        # RSA-Meteorological-Aspects/
SCRIPTS = HERE / "scripts"                 # sources (not published)
PODCAST = SITE / "podcast"                 # published
CHUNKS = SITE / "work" / "podcast" / "chunks"
VOICE = "en-US-AndrewNeural"
RATE = "+0%"
GAP_PARA, GAP_SESSION = 0.35, 1.6          # seconds of silence between paragraphs / sessions
MAXCH = 650                                # characters per TTS chunk

# Part NN -> lecture id (L1..L6). One part = one lecture's own local page numbering (no
# global page offset needed, unlike ARS's combined-deck numbering).
PART_LECTURE = {"01": "L1", "02": "L2", "03": "L3", "04": "L4", "05": "L5", "06": "L6"}

GLOSSARY = [  # written form -> spoken form (TTS only; the transcript keeps the written form)
    (r"\bGOES-16\b", "G O E S sixteen"), (r"\bGOES\b", "G O E S"), (r"\bABI\b", "A B I"),
    (r"\bAHI\b", "A H I"), (r"\bHimawari-8\b", "Himawari eight"), (r"\bHimawari\b", "Himawari"),
    (r"\bTIROS-1\b", "Tyros one"), (r"\bTIROS\b", "Tyros"), (r"\bISCCP\b", "I S C C P"),
    (r"\bNOAA\b", "NOAA"), (r"\bGridSat-B1\b", "Grid Sat B one"), (r"\bGridSat\b", "Grid Sat"),
    (r"\bTRMM\b", "T R M M"), (r"\bGPM\b", "G P M"), (r"\bWSR-88D\b", "W S R eighty eight D"),
    (r"\bAMSU\b", "A M S U"), (r"\bCAPE\b", "cape"), (r"\bCIN\b", "sin"), (r"\bSkew-T\b", "skew tee"),
    (r"\bDvorak\b", "Dvorak"), (r"\bNAW\b", "N A W"), (r"\bGMSRA\b", "G M S R A"), (r"\bGPI\b", "G P I"),
    (r"\bZA\b curve", "Z A curve"), (r"\bBD\b curve", "B D curve"), (r"\bMB\b curve", "M B curve"),
    (r"\bJSL2\b", "J S L two"), (r"\bFunktop\b", "Funktop"), (r"\bZ-R\b", "Z R"),
    (r"\bdBZ\b", "decibels Z"), (r"\bhPa\b", "hecto pascals"), (r"\bkm\b", "kilometres"),
    (r"\bµm\b", "micrometres"), (r"\bum\b(?=\s)", "micrometres"), (r"\bK\b(?=[\s.,)])", "kelvin"),
    (r"\bUSTH\b", "U S T H"), (r"\bRH\b", "relative humidity"), (r"\bIR\b", "I R"),
    (r"\bVIS\b", "visible"), (r"\bWV\b", "water vapor"), (r"\bNIR\b", "N I R"),
    (r"\bCDR\b", "C D R"), (r"\bNESDIS\b", "N E S D I S"), (r"\bNCEI\b", "N C E I"),
    (r"\bTC\b", "tropical cyclone"), (r"\bTCs\b", "tropical cyclones"),
    (r"–", " to "), (r"—", ", "), (r"≈", " about "), (r"×", " times "), (r"%", " percent"),
]


def spoken(t):
    for a, b in GLOSSARY:
        t = re.sub(a, b, t)
    return re.sub(r"\s+", " ", t).strip()


def parse(n):
    src = (SCRIPTS / f"part-{n}.md").read_text(encoding="utf-8")
    part = dict(n=n, title="", sub="", sessions=[])
    cur = None
    slide = None
    for raw in src.splitlines():
        line = raw.rstrip()
        if not line.strip():
            continue
        if line.startswith("# "):
            bits = [b.strip() for b in line[2:].split("|")]
            part["title"] = bits[1] if len(bits) > 1 else bits[0]
            part["sub"] = bits[2] if len(bits) > 2 else ""
        elif line.startswith("## "):
            bits = [b.strip() for b in line[3:].split("|")]
            cur = dict(id=bits[0], title=bits[1], modules=[], topics=[], paras=[], exam=0)
            for b in bits[2:]:
                k, _, v = b.partition(":")
                if k.strip() == "modules":
                    cur["modules"] = [x.strip() for x in v.split(",") if x.strip()]
                elif k.strip() == "exam":
                    cur["exam"] = int(v)
                elif k.strip() == "topics":
                    cur["topics"] = [x.strip() for x in v.split(";") if x.strip()]
            part["sessions"].append(cur)
        elif line.startswith("@"):
            slide = int(line[1:].strip())
        else:
            assert cur is not None and slide is not None, f"text before a session or a slide marker: {line[:60]}"
            cur["paras"].append(dict(slide=slide, text=line.strip()))
    return part


def sentences(text):
    s = re.split(r"(?<=[.!?])\s+(?=[A-Z\u201c\"(0-9])", text)
    return [x.strip() for x in s if x.strip()]


def chunks_of(part):
    out = []
    for si, s in enumerate(part["sessions"]):
        for pi, p in enumerate(s["paras"]):
            cur = ""
            for sent in sentences(p["text"]):
                if cur and len(cur) + len(sent) + 1 > MAXCH:
                    out.append(dict(s=si, p=pi, slide=p["slide"], text=cur)); cur = ""
                cur = (cur + " " + sent).strip()
            if cur:
                out.append(dict(s=si, p=pi, slide=p["slide"], text=cur))
    return out


def chunk_path(n, i, text):
    h = hashlib.md5((VOICE + RATE + spoken(text)).encode()).hexdigest()[:8]
    return CHUNKS / f"part-{n}" / f"c{i:04d}-{h}.mp3"


def dur(path):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(path)], capture_output=True, text=True)
    try:
        return float(r.stdout.strip())
    except ValueError:
        return 0.0


async def render(n, chs, conc=2):
    sem = asyncio.Semaphore(conc)
    todo = [(i, c) for i, c in enumerate(chs) if not (chunk_path(n, i, c["text"]).exists() and dur(chunk_path(n, i, c["text"])) > 0.5)]
    print(f"part {n}: {len(chs)} chunks, {len(todo)} to render", flush=True)
    if not todo:
        return
    import edge_tts
    done = 0
    fails = []

    async def one(i, c):
        nonlocal done
        p = chunk_path(n, i, c["text"]); p.parent.mkdir(parents=True, exist_ok=True)
        tmp = p.with_suffix(".tmp.mp3")
        async with sem:
            for attempt in range(6):
                try:
                    await asyncio.wait_for(edge_tts.Communicate(spoken(c["text"]), VOICE, rate=RATE).save(str(tmp)), timeout=90)
                    if dur(tmp) > 0.5:
                        tmp.rename(p); done += 1
                        if done % 25 == 0: print(f"  {done}/{len(todo)}", flush=True)
                        return
                except Exception:
                    await asyncio.sleep(2 + attempt * 4)
            fails.append(i)
    await asyncio.gather(*[one(i, c) for i, c in todo])
    if fails:
        raise SystemExit(f"FAILED chunks {fails[:10]} (run again to retry)")


def silence(sec, path):
    if not path.exists():
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "lavfi", "-i", "anullsrc=r=24000:cl=mono", "-t", str(sec), "-c:a", "libmp3lame", "-b:a", "48k", str(path)], check=True)


def lecture_img(n, page):
    lid = PART_LECTURE[n]
    return f"../lectures/img/{lid}/{page:03d}.webp"


def assemble(part, chs):
    n = part["n"]
    sd = CHUNKS / f"part-{n}"
    g1, g2 = sd / "gap_p.mp3", sd / "gap_s.mp3"
    silence(GAP_PARA, g1); silence(GAP_SESSION, g2)
    t = 0.0
    files, cues, lyrics = [], [], []
    for s in part["sessions"]:
        s["t"] = None
    last_slide = None
    prev = None
    for i, c in enumerate(chs):
        p = chunk_path(n, i, c["text"])
        d = dur(p)
        if prev is not None:
            gap = g2 if c["s"] != prev["s"] else (g1 if c["p"] != prev["p"] else None)
            if gap:
                files.append(gap); t += dur(gap)
        s = part["sessions"][c["s"]]
        if s["t"] is None:
            s["t"] = round(t, 2)
        if c["slide"] != last_slide:
            cues.append(dict(t=round(t, 2), slide=c["slide"], img=lecture_img(n, c["slide"]))); last_slide = c["slide"]
        sents = sentences(c["text"]); words = [len(x.split()) for x in sents]; tw = sum(words) or 1
        acc = 0
        for sent, w in zip(sents, words):
            lyrics.append(dict(t=round(t + d * acc / tw, 2), s=c["s"], text=sent)); acc += w
        files.append(p); t += d; prev = c
    for k, s in enumerate(part["sessions"]):
        s["end"] = round(part["sessions"][k + 1]["t"] - GAP_SESSION, 2) if k + 1 < len(part["sessions"]) else round(t, 2)
    listf = sd / "list.txt"
    listf.write_text("".join(f"file '{f}'\n" for f in files))
    out = PODCAST / "audio" / f"part-{n}.mp3"; out.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(listf), "-c:a", "libmp3lame", "-b:a", "48k", "-ac", "1", "-ar", "24000", str(out)], check=True)
    real = dur(out)
    assert abs(real - t) < max(2.0, 0.003 * t), f"timing drift: computed {t:.1f}s, real {real:.1f}s"
    return out, real, cues, lyrics


def main():
    n = sys.argv[1].zfill(2)
    assert n in PART_LECTURE, f"unknown part {n}, add it to PART_LECTURE"
    part = parse(n)
    chs = chunks_of(part)
    words = sum(len(p["text"].split()) for s in part["sessions"] for p in s["paras"])
    print(f"Part {n} '{part['title']}' (lecture {PART_LECTURE[n]}): {len(part['sessions'])} sessions, {words} words (about {words / 160:.0f} min at 160 wpm), {len(chs)} chunks")
    for s in part["sessions"]:
        w = sum(len(p["text"].split()) for p in s["paras"])
        print(f"  {s['id']} {s['title'][:60]:60s} {w:5d} words  slides {sorted(set(p['slide'] for p in s['paras']))}  topics={s['topics']}")
    if "--tts" not in sys.argv:
        return
    asyncio.run(render(n, chs))
    out, real, cues, lyrics = assemble(part, chs)
    data = dict(n=n, title=part["title"], sub=part["sub"], audio=f"audio/part-{n}.mp3", duration=round(real, 2), cues=cues, lyrics=lyrics,
                sessions=[dict(id=s["id"], title=s["title"], t=s["t"], end=s["end"], modules=s["modules"], topics=s["topics"], exam=s["exam"],
                               slides=sorted(set(p["slide"] for p in s["paras"]))) for s in part["sessions"]])
    (PODCAST / "data").mkdir(parents=True, exist_ok=True)
    (PODCAST / "data" / f"part-{n}.json").write_text(json.dumps(data, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print(f"OK {out.name}: {real / 60:.1f} min, {out.stat().st_size / 1e6:.1f} MB, {len(cues)} slide cues, {len(lyrics)} transcript lines")


if __name__ == "__main__":
    main()
