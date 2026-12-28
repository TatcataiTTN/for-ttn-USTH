# -*- coding: utf-8 -*-
"""ARS podcast: bank + quiz allocation + the player page.  Run after make_part.py:  python3 build/podcast/build_site.py
- reads every question of the site banks (lessons/*/bank.html) -> site/podcast/data/bank.json
- gives every multiple-choice question to exactly one session (module + topic match from the session header, leftovers spread over the sessions of the same part)
- the essays of a part's modules form the practice block at the end of the part; the eight key exam questions are tagged KEY
- writes site/podcast/index.html (+ podcast.css / podcast.js are static files in site/podcast/)
- checks: no question twice; for every built part all multiple-choice questions of its modules are used."""
import json, pathlib, re, sys, collections

HERE = pathlib.Path(__file__).resolve().parent
ARS = HERE.parents[1]
SITE = ARS / "site"
PDIR = SITE / "podcast"
sys.path.insert(0, str(ARS / "build"))

PARTS = [  # number, title, subtitle, modules of the question bank
    ("01", "The Big Twelve and the core toolbox", "Start here · key points, formulas, concepts, principles", ["p0", "pa"]),
    ("02", "Atmosphere and ozone", "Pressure, layers, composition, ozone chemistry", ["pb"]),
    ("03", "Sinks and lifetime", "Key question 1 · pollutants, sinks, lifetimes", ["m1"]),
    ("04", "Light–matter interaction and scattering regimes", "Key questions 2 and 7", ["m2", "m7"]),
    ("05", "Trace-gas retrieval and pointing geometries", "Key questions 3 and 4", ["m3", "m4"]),
    ("06", "Sensitivity: averaging kernels", "Key question 5 · DOFS, ideal and realistic kernels", ["m5"]),
    ("07", "Satellite case studies: ozone from space", "IASI, GOME-2, multispectral retrieval", ["pc"]),
    ("08", "Passive aerosol sensing", "Key question 6 · AOD, Ångström, AAI, polarisation", ["m6"]),
    ("09", "Aerosol altitude", "Key question 8 · thermal infrared and O₂ A band", ["m8"]),
    ("10", "Lidar and exam clinic", "Active sensing, conclusions, the eight key questions", ["pl"]),
]
KEY = {"m1-E01": 1, "m1-E02": 1, "m2-E02": 2, "m3-E02": 3, "m4-E01": 4, "m4-E02": 4, "m5-E01": 5, "m5-E02": 5, "m6-E02": 6, "m7-E02": 7, "m8-E01": 8, "m8-E02": 8}

# The eight questions of last year's real exam (verbatim from the lecturer's list; the typos of the original are kept) and the essays whose model answers answer them
EXAM = [
 (1, 3, "What are possible sinks of air pollutants in the atmosphere? How do we understand the typical lifetime of an air pollutant by inspecting its spatial distribution from space? Provide examples of typical lifetime (orders of magnitudes) of air pollutants.", ["m1-E02", "m1-E01", "m1-E03"]),
 (2, 4, "Describe the main physical mechanisms of interaction between light and matter that modify the intensity of radiation reaching a radiometric sensor. Provide a clear description, the main equations, and schematics of each of these mechanisms.", ["m2-E02", "m2-E03", "m2-E01"]),
 (3, 5, "What is the quantity directly measured by passive satellite sensors for remote sensing of atmospheric trace gases? In this case (passive remote sensing), explain the principle to derive the abondance of a trace gas in terms of i) integrated concentration over the atmospheric column and (ii) vertical profile of gas concentration. Where is the information on the vertical distribution of the gas coming from?", ["m3-E02", "m3-E01"]),
 (4, 5, "What are the possible pointing geometries of spaceborne sensors for sounding the atmospheric composition? What are the advantages and disadvantages of each case?", ["m4-E01", "m4-E02"]),
 (5, 6, "Which magnitude is used to quantify the sensitivity of passive remote sensing methods for retrieving the concentration of trace gases? Explain the general concept and illustrate with drawings a case of ideally perfect sensitivity? and a realistic case (such as the retrieval of the ozone profiles using satellite spectral measurement in nadir pointing geometry)?", ["m5-E01", "m5-E02"]),
 (6, 8, "What properties of aerosols can be measured from passive satellite sensors (mention at least 3 aerosol properties)? Explain the principal of passive remote sensing of aerosols, including the quantity directly measured and how aerosol properties are derived. What are the advantages and limitations of this active approach as compared to active methods?", ["m6-E02", "m6-E01"]),
 (7, 4, "What are the different regimes of scattering of light by particles? Explain each of them and under which conditions they are encountered? What is the regime for coarse aerosols scattering visible light?", ["m7-E02", "m7-E01"]),
 (8, 9, "Explain the principle to derive the altitude of aerosols employing passive remote sensing from space: (i) in the thermal infrared and ii) in the near infrared", ["m8-E01", "m8-E02"]),
]
STAMP = "REAL EXAM · LAST YEAR"


def load_bank():
    mcq, ess = {}, {}
    for f in sorted((SITE / "lessons").glob("*/bank.html")):
        d = json.loads(re.search(r'id="bank-data" type="application/json">(.*?)</script>', f.read_text(encoding="utf-8"), re.S).group(1))
        for it in d["items"]:
            mcq[it["id"]] = dict(id=it["id"], mod=d["module"], q=it["q"], opts=it["opts"], correct=it["correct"], explain=it["explain"], topic=it["topic"])
        for e in d.get("essays", []):
            ess[e["id"]] = dict(id=e["id"], mod=d["module"], q=e["q"], sol=e["sol"], key=KEY.get(e["id"], 0))
    return mcq, ess


def main():
    mcq, ess = load_bank()
    used = {}
    built = []
    for n, title, sub, mods in PARTS:
        pf = PDIR / "data" / f"part-{n}.json"
        if not pf.exists():
            continue
        d = json.loads(pf.read_text(encoding="utf-8"))
        sess = d["sessions"]
        pool = {i: m for i, m in mcq.items() if m["mod"] in mods}
        for s in sess:
            s["quiz"] = []
        for i, m in sorted(pool.items()):
            cands = [s for s in sess if m["mod"] in s["modules"] and m["topic"] in s["topics"]]
            if cands:  # a topic listed in several sessions is shared out evenly
                min(cands, key=lambda s: len(s["quiz"]))["quiz"].append(i); used[i] = n
        rest = [i for i in sorted(pool) if i not in used]
        for i in rest:  # leftovers: the session of the same module with the shortest quiz
            cands = [s for s in sess if pool[i]["mod"] in s["modules"]] or sess
            s = min(cands, key=lambda s: len(s["quiz"])); s["quiz"].append(i); used[i] = n
        mine = [x for x in EXAM if x[1] == int(n)]
        merged = {e for x in EXAM for e in x[3]}
        d["practice"] = ["EX%d" % x[0] for x in (EXAM if n == "10" else mine)] + sorted(e for e, v in ess.items() if v["mod"] in mods and e not in merged)
        d["exam"] = [x[0] for x in mine]
        d["modules"] = mods
        pf.write_text(json.dumps(d, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
        built.append(n)
        print(f"part {n}: {sum(len(s['quiz']) for s in sess)} multiple-choice in {len(sess)} sessions {[len(s['quiz']) for s in sess]}, {len(d['practice'])} essays")
        assert sum(len(s["quiz"]) for s in sess) == len(pool), "some multiple-choice question was lost"
    cnt = collections.Counter()
    for n in built:
        d = json.loads((PDIR / "data" / f"part-{n}.json").read_text(encoding="utf-8"))
        for s in d["sessions"]:
            cnt.update(s["quiz"])
    assert all(v == 1 for v in cnt.values()), "a question is used twice"
    (PDIR / "data").mkdir(parents=True, exist_ok=True)
    for n_, part_n, q, ids in EXAM:  # the real questions become essay items with the model answers of the matching essays
        sol = "\n\n".join(("— Model answer from the study guide (%s) —\n" % i) + ess[i]["sol"] for i in ids)
        ess["EX%d" % n_] = dict(id="EX%d" % n_, mod="exam", q=q, sol=sol, key=n_, exam=n_, stamp=STAMP)
    (PDIR / "data" / "exam.json").write_text(json.dumps([dict(n=n_, part="%02d" % pn, q=q) for n_, pn, q, _ in EXAM], ensure_ascii=False), encoding="utf-8")
    (PDIR / "data" / "bank.json").write_text(json.dumps(dict(mcq=mcq, essays=ess), ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    meta = [dict(n=n, title=t, sub=s, modules=m, built=n in built, exam=[x[0] for x in EXAM if "%02d" % x[1] == n]) for n, t, s, m in PARTS]
    (PDIR / "data" / "parts.json").write_text(json.dumps(meta, ensure_ascii=False), encoding="utf-8")
    print(f"ALL CHECKS PASSED: {len(cnt)} of {len(mcq)} multiple-choice questions placed once, parts built: {built}")
    write_page(meta, built)


def write_page(meta, built):
    import lib
    hours = 0.0
    for n in built:
        hours += json.loads((PDIR / "data" / f"part-{n}.json").read_text(encoding="utf-8"))["duration"] / 3600
    body = f'''<p class="crumbs"><a href="../index.html">Home</a> › Podcast</p>
<h1>Atmospheric Remote Sensing — slideshow podcast</h1>
<p class="lead">English narration synchronised with the lecturer’s original slides, in ten parts and short sessions. At the end of every session the player stops and asks a few questions from the question bank (instant explanations); at the end of each part you get the essay questions with model answers, including the eight key exam questions. <b>Built so far: {len(built)} of 10 parts, {hours:.1f} hours.</b></p>
<div id="pod" data-built="{','.join(built)}">
 <div class="pod-main">
  <div id="stage"><img id="slide-img" alt="Lecture slide" src=""><div id="caption"></div>
   <div id="overlay-start"><h2>Press play to start</h2><p>The slides change by themselves as the voice goes on. At the end of each session the player pauses and shows a short quiz.</p><button id="btn-start" class="btn">▶ Start the podcast</button></div></div>
  <div id="controls">
   <div id="part-title">Loading…</div><div id="part-sub"></div>
   <div class="ctrl-row" id="row-transport">
    <button id="btn-prev-part" title="Previous part">⏮ Part</button><button id="btn-prev-session" title="Restart this session / previous session">⏮ Session</button>
    <button id="btn-back10" class="skip-btn">⟲ 10s</button><button id="btn-back5" class="skip-btn">⟲ 5s</button>
    <button id="btn-playpause" title="Play / pause">▶</button>
    <button id="btn-fwd5" class="skip-btn">5s ⟳</button><button id="btn-fwd10" class="skip-btn">10s ⟳</button>
    <button id="btn-next-session" title="Next session">Session ⏭</button><button id="btn-next-part" title="Next part">Part ⏭</button></div>
   <div class="ctrl-row" id="seek-row"><input id="seek" type="range" min="0" max="1000" value="0" aria-label="Position"><span id="time">0:00 / 0:00</span></div>
   <div class="ctrl-row" id="speed-row"><label for="speed">Speed</label><input id="speed" type="range" min="0.5" max="3" step="0.05" value="1"><span id="speed-val">1.00×</span>
    <label class="auto"><input type="checkbox" id="autoquiz" checked> Quiz at the end of each session</label></div>
  </div>
  <div id="lyrics" aria-live="off"><div id="lyrics-inner"></div></div>
 </div>
 <aside id="outline"><h2>Parts and sessions</h2><div id="outline-list"></div></aside>
</div>
<section id="exam8"><h2><span class="stamp">REAL EXAM · LAST YEAR</span> The eight questions of last year’s exam</h2>
<p>These are the real questions, word for word. Each one has its own “exam clinic” session at the end of the part that teaches it: the model answer is read aloud in the order of the skeleton, then you can reveal the written answer. Press a button to jump to the clinic.</p>
<div class="ex-grid">{{EXCARDS}}</div></section>
<link rel="stylesheet" href="podcast.css"><script src="podcast.js"></script>
<p style="font-size:.85rem;color:var(--muted)">Voice: synthetic neural voice (Microsoft Edge TTS, en-US Andrew). Slides: the lecture master of J. Cuesta (UPEC), shown for private study with credit; the script is the student’s own writing. Seeking in the audio needs a server with HTTP range support (GitHub Pages has it).</p>'''
    cards = "".join('<div class="ex-card"><span class="stamp">REAL EXAM · Q%d</span><p>%s</p><button type="button" class="jump-exam" data-q="%d" data-part="%02d">Part %02d · exam clinic ▶</button></div>' % (n_, q.replace("<", "&lt;"), n_, pn, pn) for n_, pn, q, _ in EXAM)
    body = body.replace("{EXCARDS}", cards)
    lib.write("podcast/index.html", lib.page("Podcast", body, 1, desc="Slideshow podcast with quizzes for Atmospheric Remote Sensing", scripts=["theme.js"]))


if __name__ == "__main__":
    main()
