# -*- coding: utf-8 -*-
"""RSA podcast (player v2, ARS template): bank + quiz allocation + the player page.
Run after make_part.py has produced podcast/data/part-0N.json for every part:
    python3 podcast-build/build_site.py
- reads the existing site-wide bank at data/bank.json (mcq + essay, English q[0]/o[i][0]/why[0]/model[0])
- gives every multiple-choice question to exactly one session (lecture + topic match from the
  session header; a topic listed in several sessions is shared out evenly; leftovers go to the
  session of the same lecture with the shortest quiz so far)
- the essays of a part's lecture form the "Written practice" block at the end of the part (RSA has
  no archived real past-exam paper to stamp, unlike the ARS project this template comes from -- do
  not fabricate an "real exam" label for these; they are the site's own self-authored exam-style
  practice questions, already labelled that way on written.html)
- writes podcast/index.html (podcast.css / podcast.js are static files already in podcast/)
- checks: no MCQ used twice; every MCQ of every built part's lecture is placed exactly once."""
import json, pathlib, random, re, sys, collections

HERE = pathlib.Path(__file__).resolve().parent
SITE = HERE.parent
PDIR = SITE / "podcast"

PARTS = [  # number, title, subtitle, lecture id (== "modules" list of one element, matches bank.json "lec")
    ("01", "Satellite Meteorology: History, Orbits, Humidity, Soundings", "Lecture 1 \u00b7 1959\u20131977, orbit types, Skew-T, CAPE/CIN", ["L1"]),
    ("02", "Cloud Classification and Satellite Image Interpretation", "Lecture 2 \u00b7 ISCCP, VIS/IR/WV/NIR channels, Planck function", ["L2"]),
    ("03", "Enhancement of Meteorological Satellite Images", "Lecture 3 \u00b7 stretch, gamma, ZA/BD/MB curves, filters, composites", ["L3"]),
    ("04", "Precipitation Estimation", "Lecture 4 \u00b7 GPI, Autoestimator, NAW, GMSRA, Z-R radar, microwave", ["L4"]),
    ("05", "Tropical Cyclones", "Lecture 5 \u00b7 dynamics, Dvorak technique, BD/Funktop/JSL2 curves", ["L5"]),
    ("06", "Satellite Soundings: Atmospheric Profile Retrievals", "Lecture 6 \u00b7 Beer-Lambert, Schwarzschild, weighting functions", ["L6"]),
]


def load_bank():
    d = json.loads((SITE / "data" / "bank.json").read_text(encoding="utf-8"))
    mcq, ess = {}, {}
    for it in d["mcq"]:
        mcq[it["id"]] = dict(id=it["id"], mod=it["lec"], q=it["q"][0], opts=[o[0] for o in it["o"]],
                              correct=it["c"], explain=it["why"][0], topic=it["topic"])
    for e in d["essay"]:
        ess[e["id"]] = dict(id=e["id"], mod=e["lec"], q=e["q"][0], sol=e["model"][0], topic=e["topic"])
    return mcq, ess


def load_tech(mcq):
    """Technology-check questions (podcast-build/tech_questions.py): the correct option is shuffled
    with a fixed seed; returns {session id: [question ids]} and fills mcq."""
    sys.path.insert(0, str(HERE))
    import tech_questions as TQ
    at = collections.defaultdict(list)
    longest = 0
    for k, (ses, q, good, bad, expl) in enumerate(TQ.TECH, 1):
        opts = [good] + list(bad)
        rng = random.Random(2000 + k)
        order = list(range(4)); rng.shuffle(order)
        o2 = [opts[i] for i in order]
        longest += max(o2, key=len) == good
        qid = "T%02d" % k
        mcq[qid] = dict(id=qid, mod="tech", q=q, opts=o2, correct=order.index(0), explain=expl, topic="Technology", tech=True)
        at[ses].append(qid)
    print("technology checks: %d questions, the correct option is the longest in %d%%" % (len(TQ.TECH), round(100 * longest / len(TQ.TECH))))
    return at


def main():
    mcq, ess = load_bank()
    tech_at = load_tech(mcq)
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
            if cands:
                min(cands, key=lambda s: len(s["quiz"]))["quiz"].append(i); used[i] = n
        rest = [i for i in sorted(pool) if i not in used]
        for i in rest:
            cands = [s for s in sess if pool[i]["mod"] in s["modules"]] or sess
            s = min(cands, key=lambda s: len(s["quiz"])); s["quiz"].append(i); used[i] = n
        for s_ in sess:
            s_["quiz"] += tech_at.get(s_["id"], [])
            used.update({q: n for q in tech_at.get(s_["id"], [])})
        placed_tech = {q for s_ in sess for q in s_["quiz"] if q.startswith("T")}
        assert all(q in placed_tech for sid, qs in tech_at.items() if sid.split(".")[0].zfill(2) == n for q in qs), "a technology question has no session in part " + n
        # checkpoints (Coursera style): a session with four or more questions asks the first half
        # in the middle of the session and the rest at its end
        for s_ in sess:
            ids = s_["quiz"]
            if not ids:
                s_["cps"] = []; continue
            lines_ = [l_["t"] for l_ in d["lyrics"] if l_["s"] == sess.index(s_)]
            mid_target = s_["t"] + 0.5 * (s_["end"] - s_["t"])
            mid = next((t_ for t_ in lines_ if t_ >= mid_target), None)
            if len(ids) >= 4 and mid is not None and mid < s_["end"] - 20:
                h = (len(ids) + 1) // 2
                s_["cps"] = [dict(t=round(mid, 2), ids=ids[:h]), dict(t=s_["end"], ids=ids[h:])]
            else:
                s_["cps"] = [dict(t=s_["end"], ids=ids)]
        d["practice"] = sorted(e for e, v in ess.items() if v["mod"] in mods)
        d["modules"] = mods
        pf.write_text(json.dumps(d, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
        built.append(n)
        print(f"part {n}: {sum(len(s['quiz']) for s in sess)} questions (incl. technology) in {len(sess)} sessions {[len(s['quiz']) for s in sess]}, {len(d['practice'])} essays")
        assert sum(1 for s in sess for q in s["quiz"] if not q.startswith("T")) == len(pool), "some multiple-choice question was lost in part " + n
    cnt = collections.Counter()
    for n in built:
        d = json.loads((PDIR / "data" / f"part-{n}.json").read_text(encoding="utf-8"))
        for s in d["sessions"]:
            cnt.update(s["quiz"])
    assert all(v == 1 for v in cnt.values()), "a question is used twice"
    total_mcq_non_tech = sum(1 for k in cnt if not k.startswith("T"))
    assert total_mcq_non_tech == len(mcq) - sum(1 for k in mcq if k.startswith("T")), \
        f"coverage mismatch: placed {total_mcq_non_tech}, bank has {len(mcq) - sum(1 for k in mcq if k.startswith('T'))}"
    (PDIR / "data").mkdir(parents=True, exist_ok=True)
    (PDIR / "data" / "bank.json").write_text(json.dumps(dict(mcq=mcq, essays=ess), ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    meta = [dict(n=n, title=t, sub=s, modules=m, built=n in built) for n, t, s, m in PARTS]
    (PDIR / "data" / "parts.json").write_text(json.dumps(meta, ensure_ascii=False), encoding="utf-8")
    print(f"ALL CHECKS PASSED: {len(cnt)} questions placed once ({total_mcq_non_tech} real MCQ + {len(cnt) - total_mcq_non_tech} technology), parts built: {built}")
    write_page(meta, built)


def write_page(meta, built):
    hours = 0.0
    for n in built:
        hours += json.loads((PDIR / "data" / f"part-{n}.json").read_text(encoding="utf-8"))["duration"] / 3600
    body = f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Podcast \u00b7 RSA: Meteorological Aspects</title>
<meta name="description" content="Slideshow podcast with quizzes for RSA: Meteorological Aspects (USTH)">
<link rel="icon" href="../assets/images/usth_logo.png">
<script>(function(){{try{{var t=localStorage.getItem('site-theme');if(t&&t!=='light')document.documentElement.setAttribute('data-theme',t);var f=localStorage.getItem('site-font');if(f)document.documentElement.style.fontSize=f}}catch(e){{}}}})();</script>
<link rel="stylesheet" href="../_shared/common.css"><link rel="stylesheet" href="../_shared/usth_theme.css"><link rel="stylesheet" href="../_shared/rsa.css">
<link rel="stylesheet" href="podcast.css"></head><body>
<header class="top"><div class="wrap"><a class="brand" href="../index.html"><img src="../assets/images/usth_logo.png" alt="USTH"> RSA: Meteorological Aspects</a><nav><a href="../index.html">Home</a><a href="../lectures/index.html">Lectures</a><a href="../quiz.html">Quiz</a><a href="../written.html">Written</a><a href="index.html">Podcast</a><a href="../sources.html">Sources</a>
<details class="menu"><summary>Appearance</summary><div class="pop"><button data-set-theme="light">Light</button><button data-set-theme="dark">Dark</button><button data-set-theme="sepia">Sepia</button><hr><button data-set-font="14px">Small text</button><button data-set-font="16px">Medium text</button><button data-set-font="19px">Large text</button></div></details></nav></div></header>
<main class="wrap"><p class="crumbs"><a href="../index.html">Home</a> &rsaquo; Podcast</p>
<div id="pod" data-built="{','.join(built)}">
 <section id="pod-left">
  <div id="stage"><img id="slide-img" alt="Lecture slide" src=""><div id="caption"></div>
   <div id="overlay-start"><h2>Press play to start</h2><p>The slides change by themselves as the voice goes on. <b style="color:#FFC107">Yellow marks</b> on the progress bar are quiz points: the podcast pauses there and asks. Nothing to scroll: the script follows the voice on the right.</p><button id="btn-start" class="btn">\u25b6 Start the podcast</button></div></div>
  <div id="controls">
   <div id="titlebar"><div><b id="part-title">Loading\u2026</b> <span id="part-sub"></span></div><button type="button" id="btn-focus" title="Hide the site header">\u26f6 Focus</button></div>
   <div class="ctrl-row" id="row-transport">
    <button id="btn-prev-part" title="Previous part">\u23ee Part</button><button id="btn-prev-session" title="Restart this session / previous session">\u23ee Session</button>
    <button id="btn-back10" class="skip-btn">\u27f2 10s</button><button id="btn-back5" class="skip-btn">\u27f2 5s</button>
    <button id="btn-playpause" title="Play / pause">\u25b6</button>
    <button id="btn-fwd5" class="skip-btn">5s \u27f3</button><button id="btn-fwd10" class="skip-btn">10s \u27f3</button>
    <button id="btn-next-session" title="Next session">Session \u23ed</button><button id="btn-next-part" title="Next part">Part \u23ed</button></div>
   <div class="ctrl-row" id="seek-row"><div id="seekwrap"><div id="marks"></div><input id="seek" type="range" min="0" max="1000" value="0" aria-label="Position"></div><span id="time">0:00 / 0:00</span></div>
   <div class="ctrl-row" id="speed-row"><label for="speed">Speed</label><input id="speed" type="range" min="0.5" max="3" step="0.05" value="1"><span id="speed-val">1.00\u00d7</span>
    <label class="auto"><input type="checkbox" id="autoquiz" checked> Quiz at the yellow marks</label></div>
  </div>
 </section>
 <aside id="pod-right">
  <div class="tabs"><button type="button" data-tab="lyrics" class="on">Script</button><button type="button" data-tab="outline">Parts &amp; sessions</button><span class="grow"></span><button type="button" id="fs-minus" title="Smaller script">A\u2212</button><button type="button" id="fs-plus" title="Larger script">A+</button></div>
  <div id="lyrics" class="panel on" aria-live="off"><div id="lyrics-inner"></div></div>
  <div id="outline" class="panel"><div id="outline-list"></div></div>
 </aside>
</div>
<details class="about"><summary>About this podcast</summary>
<p>English narration synchronised with the lecturer's original slides, in six parts (one per lecture) and short sessions. <b>Built: {len(built)} of 6 parts, {hours:.1f} hours.</b> The progress bar carries <b style="color:#b8860b">yellow marks</b>: when the playback reaches one, the podcast pauses and asks the questions of that point (from the site's own 194-question MCQ bank, with instant explanations, plus short <i>technology checks</i> on the instruments and missions); at the end of each part the written practice questions with model answers appear (the same self-authored, exam-style questions as <a href="../written.html">written.html</a> -- not an archived real past exam paper). Voice: synthetic neural voice (Microsoft Edge TTS, en-US Andrew). Slides: the lecturer's own original slides (Thanh Ngo-Duc, USTH), shown for private study; the script is the student's/AI's own writing. Seeking in the audio needs a server with HTTP range support (GitHub Pages has it).</p></details>
<link rel="stylesheet" href="../_shared/vendor/katex/katex.min.css"></main>
<footer class="foot"><div class="wrap">Self-study site for "RSA: Meteorological Aspects" (Remote Sensing of the Atmosphere), taught by Thanh Ngo-Duc, Department of Space and Earth Sciences, USTH. Slides belong to the lecturer and are shown here for study. Progress is stored only in this browser.</div></footer>
<script src="../_shared/theme.js"></script><script src="podcast.js"></script></body></html>'''
    (PDIR / "index.html").write_text(body, encoding="utf-8")


if __name__ == "__main__":
    main()
