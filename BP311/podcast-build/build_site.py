#!/usr/bin/env python3
"""BP311 podcast page and checkpoint allocation.

  python3 podcast-build/build_site.py             strict: every item of data/bank.json placed exactly once
  python3 podcast-build/build_site.py --partial   tolerate lectures that have no scripts yet

Every MCQ goes to one session whose slides include its source page (src "L2 p.N-M"), balancing the
load; otherwise to the nearest session of that lecture. Every essay goes to the end of one part.
Writes podcast/index.html, podcast/data/parts.json and podcast/data/quiz.json."""
import collections, json, math, pathlib, random, re, runpy, sys

HERE = pathlib.Path(__file__).resolve().parent
SITE = HERE.parent
PDIR = SITE / "podcast"
sys.dont_write_bytecode = True
sys.path.insert(0, str(HERE))
import make_part as MP

PER_CHECKPOINT = 4


def src_pages(item):
    """(lecture, slide pages). Items without an "L2 p.N" source (e.g. textbook questions) keep
    their lecture and get no pages: they are spread over that lecture's sessions by load."""
    m = re.search(r"\b(L[12]) p\.(\d+)(?:-(\d+))?", item.get("src", ""))
    if not m:
        return item.get("lec"), range(0)
    a = int(m.group(2))
    return m.group(1), range(a, int(m.group(3) or a) + 1)


def pick(sessions, pages, load):
    """Key of the session that should take an item: overlap first, then distance to the first page."""
    if not pages:
        return min(sessions, key=lambda ks: load[ks[0]])[0]
    inside = [k for k, sl in sessions if pages[0] in sl] or [k for k, sl in sessions if set(pages) & set(sl)]
    if inside:
        return min(inside, key=lambda k: load[k])
    return min(sessions, key=lambda ks: (min(abs(pages[0] - n) for n in ks[1]), load[ks[0]]))[0]


def load_tech():
    out = collections.defaultdict(list)
    n = 0
    for f in sorted(SCRIPTS_DIR.glob("L[12]_tech*.py")):
        items = runpy.run_path(str(f)).get("TECH")
        try:
            for ses, q, opts, why in items:
                n += 1
                order = list(range(4))
                random.Random(3100 + n).shuffle(order)
                assert len(q) == 2 and len(opts) == 4 and len(why) == 2
                out[ses].append(dict(id=f"T{n:02d}", q=q, o=[opts[i] for i in order], c=order.index(0), why=why, tech=True))
        except (TypeError, ValueError, AssertionError):
            print(f"WARNING: {f.name} is not in the (session, q, options, why) format; skipped")
    return out


SCRIPTS_DIR = MP.SCRIPTS


def main(argv):
    partial = "--partial" in argv
    bank = json.loads((SITE / "data" / "bank.json").read_text(encoding="utf-8"))
    if not partial:
        assert bank["mcq"] and bank["essay"], "data/bank.json is empty; run python3 build/site.py after the bank parts exist"
    parts = []
    for stem in MP.stems("en"):
        en, vi = MP.parse(stem, "en"), MP.parse(stem, "vi")
        assert [(s["id"], s["slides"]) for s in en["sessions"]] == [(s["id"], s["slides"]) for s in vi["sessions"]], f"{stem}: EN/VI differ"
        parts.append((en, vi))
    tech = load_tech()

    sess = collections.defaultdict(list)     # lec -> [((part id, session index), slides)]
    for en, _ in parts:
        for i, s in enumerate(en["sessions"]):
            sess[en["lec"]].append(((en["id"], i), s["slides"]))
    quiz = {en["id"]: dict(sessions=[dict(ids=[]) for _ in en["sessions"]], essays=[]) for en, _ in parts}

    load = collections.Counter()
    eload = collections.Counter()
    unplaced = []
    for kind in ("mcq", "essay"):
        for it in sorted(bank[kind], key=lambda x: x["id"]):
            lec, pages = src_pages(it)
            if not sess.get(lec):
                unplaced.append(it["id"])
                continue
            if kind == "mcq":
                key = pick(sess[lec], pages, load)
                load[key] += 1
                quiz[key[0]]["sessions"][key[1]]["ids"].append(it["id"])
            else:
                key = pick(sess[lec], pages, {k: eload[k[0]] for k, _ in sess[lec]})
                eload[key[0]] += 1
                quiz[key[0]]["essays"].append(it["id"])

    ntech = 0
    for en, _ in parts:
        for i, s in enumerate(en["sessions"]):
            q = quiz[en["id"]]["sessions"][i]
            extra = tech.pop(f"{en['id']}/{s['id']}", [])
            ntech += len(extra)
            ids = q.pop("ids")
            allq = ids + [t["id"] for t in extra]
            k = math.ceil(len(allq) / PER_CHECKPOINT)
            base, rem = divmod(len(allq), k) if k else (0, 0)
            q["cps"], at = [], 0
            for j in range(k):
                size = base + (j < rem)
                q["cps"].append(allq[at:at + size]); at += size
            q["tech"] = extra
    assert not tech, f"technology questions point at unknown sessions: {list(tech)}"

    # ---- coverage check: exactly once
    placed = collections.Counter()
    for p in quiz.values():
        placed.update(p["essays"])
        for s in p["sessions"]:
            placed.update(i for g in s["cps"] for i in g if not re.fullmatch(r"T\d+", i))
    ids = [it["id"] for k in ("mcq", "essay") for it in bank[k]]
    assert len(ids) == len(set(ids)), "duplicate ids in the bank"
    dup = [i for i, n in placed.items() if n != 1]
    assert not dup, f"placed more than once: {dup[:10]}"
    assert set(placed) | set(unplaced) == set(ids) and not set(placed) & set(unplaced), "coverage mismatch"
    print(f"bank: {len(bank['mcq'])} MCQ + {len(bank['essay'])} essays; placed once: {len(placed)}; unplaced: {len(unplaced)}; technology: {ntech}")
    if unplaced and not partial:
        raise SystemExit(f"FAILED: {len(unplaced)} bank items have no podcast part (e.g. {unplaced[:5]}); write the scripts or use --partial")

    meta = []
    for en, vi in parts:
        ready = [l for l in ("en", "vi") if (PDIR / "audio" / f"{en['id']}.{l}.mp3").exists() and (PDIR / "data" / f"{en['id']}.{l}.json").exists()]
        for l in ready:   # published timing must match the current script
            d = json.loads((PDIR / "data" / f"{en['id']}.{l}.json").read_text(encoding="utf-8"))
            src = en if l == "en" else vi
            want = [x for s in src["sessions"] for p in s["paras"] for x in MP.sentences(p["text"])]
            assert [x["text"] for x in d["lyrics"]] == want, f"{en['id']}.{l}: audio is older than the script; run make_part.py --tts"
        if not partial:
            assert ready == ["en", "vi"], f"{en['id']}: audio missing for {set(['en', 'vi']) - set(ready)}"
        meta.append(dict(id=en["id"], lec=en["lec"], title=dict(en=en["title"], vi=vi["title"]), sub=dict(en=en["sub"], vi=vi["sub"]),
                         sessions=[dict(id=a["id"], title=dict(en=a["title"], vi=b["title"])) for a, b in zip(en["sessions"], vi["sessions"])],
                         langs=ready))
    (PDIR / "data").mkdir(parents=True, exist_ok=True)
    (PDIR / "data" / "parts.json").write_text(json.dumps(meta, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    (PDIR / "data" / "quiz.json").write_text(json.dumps(quiz, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    write_page(meta)
    print(("PARTIAL BUILD" if partial else "ALL CHECKS PASSED") + f": parts {[m['id'] for m in meta]}, with audio {[m['id'] for m in meta if m['langs']]}")


BODY = """<link rel="stylesheet" href="podcast.css">
<div id="pod">
 <section id="pod-left">
  <div id="stage"><img id="slide-img" alt="Lecture slide" src=""><div id="caption"></div>
   <div id="overlay-start"><h2>Press play to start</h2><p>The slides follow the voice. <b class="ylw">Amber marks</b> on the progress bar are quiz points: the podcast pauses there and asks.</p><button type="button" id="btn-start">&#9654; Start the podcast</button></div></div>
  <div id="controls">
   <div id="titlebar"><div><b id="part-title">Loading&hellip;</b> <span id="part-sub"></span></div>
    <div class="audiolang" role="group" aria-label="Audio language"><span>Audio</span><button type="button" data-audio="en">EN</button><button type="button" data-audio="vi">VI</button></div>
    <button type="button" id="btn-focus">&#9974; Focus</button></div>
   <div class="ctrl-row">
    <button type="button" id="btn-prev-part" title="Previous part">&#9198; Part</button><button type="button" id="btn-prev-session" title="Restart or previous session">&#9198; Session</button>
    <button type="button" id="btn-back10">&#10226; 10s</button><button type="button" id="btn-back5">&#10226; 5s</button>
    <button type="button" id="btn-playpause" title="Play / pause">&#9654;</button>
    <button type="button" id="btn-fwd5">5s &#10227;</button><button type="button" id="btn-fwd10">10s &#10227;</button>
    <button type="button" id="btn-next-session">Session &#9197;</button><button type="button" id="btn-next-part">Part &#9197;</button></div>
   <div class="ctrl-row" id="seek-row"><div id="seekwrap"><input id="seek" type="range" min="0" max="1000" value="0" aria-label="Position"><div id="marks"></div></div><span id="time">0:00 / 0:00</span></div>
   <div class="ctrl-row" id="speed-row"><label for="speed">Speed</label><input id="speed" type="range" min="0.5" max="3" step="0.05" value="1"><span id="speed-val">1.00&times;</span>
    <label class="auto"><input type="checkbox" id="autoquiz" checked> Quiz at the amber marks</label></div>
  </div>
 </section>
 <aside id="pod-right">
  <div class="tabs"><button type="button" data-tab="lyrics" class="on">Script</button><button type="button" data-tab="outline">Parts &amp; sessions</button><span class="grow"></span><button type="button" id="fs-minus" title="Smaller script">A&minus;</button><button type="button" id="fs-plus" title="Larger script">A+</button></div>
  <div id="lyrics" class="panel on"><div id="lyrics-inner"></div></div>
  <div id="outline" class="panel"><div id="outline-list"></div></div>
 </aside>
</div>
<details class="about"><summary>About this podcast</summary><p>English and Vietnamese narration synchronised with the lecturer's original slides, ordered by importance rather than slide order. The quiz points and the end-of-part essays together use the site's question bank; technology checks are extra. Voices are synthetic (Microsoft Edge TTS). Seeking needs a server that supports HTTP range requests.</p></details>"""


def write_page(meta):
    builder = runpy.run_path(str(SITE / "build" / "site.py"))
    html = builder["page"]("podcast/index.html", "Podcast", "Bilingual slideshow podcast with quizzes", BODY, katex=True, scripts=["podcast/podcast.js"])
    (PDIR / "index.html").write_text(html, encoding="utf-8")


if __name__ == "__main__":
    main(sys.argv[1:])
