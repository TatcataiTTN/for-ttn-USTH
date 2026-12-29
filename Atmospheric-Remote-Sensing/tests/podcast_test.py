# -*- coding: utf-8 -*-
"""ARS podcast page: loads, slides and audio are served (audio with HTTP range), the player starts and moves the slide and the transcript,
the quiz opens by itself at the end of a session (also at the end of the part, followed by the essays), answers give instant feedback,
every question of the built parts appears exactly once, nothing overflows on a phone, no console errors.
Usage: /opt/homebrew/bin/python3 tests/podcast_test.py [BASE_URL] [--shots]   (without BASE_URL a local server with range support serves ARS/site)"""
import functools, http.server, json, os, pathlib, re, socketserver, sys, threading, time, urllib.request
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

ROOT = pathlib.Path(__file__).resolve().parents[1]
args = [a for a in sys.argv[1:] if not a.startswith("--")]
SHOTS = "--shots" in sys.argv
OUT = ROOT / "tests" / "shots" / "podcast"; OUT.mkdir(parents=True, exist_ok=True)


class Range(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a, **k): pass

    def handle(self):
        try: super().handle()
        except (BrokenPipeError, ConnectionResetError): pass

    def send_head(self):
        rng = self.headers.get("Range")
        path = self.translate_path(self.path)
        if not rng or not os.path.isfile(path):
            return super().send_head()
        m = re.match(r"bytes=(\d*)-(\d*)", rng)
        size = os.path.getsize(path); a = int(m.group(1) or 0); b = int(m.group(2)) if m.group(2) else size - 1; b = min(b, size - 1)
        self.send_response(206); self.send_header("Content-Type", self.guess_type(path)); self.send_header("Accept-Ranges", "bytes")
        self.send_header("Content-Range", "bytes %d-%d/%d" % (a, b, size)); self.send_header("Content-Length", str(b - a + 1)); self.end_headers()
        f = open(path, "rb"); f.seek(a); self._left = b - a + 1
        return f

    def copyfile(self, src, dst):
        left = getattr(self, "_left", None)
        if left is None:
            return super().copyfile(src, dst)
        while left > 0:
            buf = src.read(min(65536, left))
            if not buf: break
            try: dst.write(buf)
            except (BrokenPipeError, ConnectionResetError): break
            left -= len(buf)
        self._left = None


if args:
    BASE = args[0].rstrip("/") + "/"
else:
    socketserver.ThreadingTCPServer.allow_reuse_address = True
    srv = socketserver.ThreadingTCPServer(("127.0.0.1", 8799), functools.partial(Range, directory=str(ROOT / "site")))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    BASE = "http://127.0.0.1:8799/"
fails = []; checks = 0


def ok(c, m):
    global checks
    checks += 1
    if not c:
        fails.append(m); print("  FAIL:", m)


def req(url, method="GET", headers=None):
    try:
        with urllib.request.urlopen(urllib.request.Request(url, method=method, headers=headers or {}), timeout=60) as r:
            return r.status, r.headers
    except Exception as e:
        return getattr(e, "code", 0), {}


def driver(w, h, mobile=False):
    o = Options()
    for a in ("--headless=new", "--no-sandbox", "--disable-gpu", "--window-size=%d,%d" % (w, h), "--autoplay-policy=no-user-gesture-required"):
        o.add_argument(a)
    o.set_capability("goog:loggingPrefs", {"browser": "ALL"})
    d = webdriver.Chrome(options=o)
    if mobile:
        d.execute_cdp_cmd("Emulation.setDeviceMetricsOverride", {"width": w, "height": h, "deviceScaleFactor": 2, "mobile": True})
    return d


def wait(d, js, t=15):
    end = time.time() + t
    while time.time() < end:
        if d.execute_script(js):
            return True
        time.sleep(0.25)
    return False


parts = json.loads(urllib.request.urlopen(BASE + "podcast/data/parts.json").read())
built = [p["n"] for p in parts if p["built"]]
ok(len(parts) == 10 and built, "parts.json should list 10 parts, some built")
data = {n: json.loads(urllib.request.urlopen(BASE + "podcast/data/part-%s.json" % n).read()) for n in built}
bank = json.loads(urllib.request.urlopen(BASE + "podcast/data/bank.json").read())
# data checks
seen = {}
for n, d in data.items():
    ok(abs(d["sessions"][-1]["end"] - d["duration"]) < 3, "part %s: last session should end at the end of the audio" % n)
    ok(all(d["sessions"][i]["t"] < d["sessions"][i]["end"] <= d["sessions"][i + 1]["t"] for i in range(len(d["sessions"]) - 1)), "part %s: session times not ordered" % n)
    ok(all(d["cues"][i]["t"] < d["cues"][i + 1]["t"] for i in range(len(d["cues"]) - 1)), "part %s: slide cues not ordered" % n)
    ok(all(d["lyrics"][i]["t"] <= d["lyrics"][i + 1]["t"] for i in range(len(d["lyrics"]) - 1)), "part %s: transcript not ordered" % n)
    for c in {c["img"] for c in d["cues"]}:
        ok(req(BASE + "podcast/" + c, "HEAD")[0] == 200, "slide image missing: " + c)
    st, h = req(BASE + "podcast/" + d["audio"], "GET", {"Range": "bytes=1000-2000"})
    ok(st == 206, "audio %s is not served with range requests (status %s)" % (d["audio"], st))
    for s in d["sessions"]:
        for q in s["quiz"]:
            ok(q in bank["mcq"] and q not in seen, "question %s missing or used twice" % q); seen[q] = n
        ok(sum((c["ids"] for c in s["cps"]), []) == s["quiz"], "part %s session %s: checkpoints do not cover the quiz in order" % (n, s["id"]))
        ok(all(s["t"] < c["t"] <= s["end"] + 0.01 for c in s["cps"]) and s["cps"][-1]["t"] >= s["end"] - 0.01 if s["cps"] else True, "part %s session %s: checkpoint times outside the session" % (n, s["id"]))
    for e in d["practice"]:
        ok(e in bank["essays"], "essay %s missing" % e)
mods = [m for n in built for m in next(p for p in parts if p["n"] == n)["modules"]]
ok(len([q for q in seen if not q.startswith("T")]) == sum(1 for q in bank["mcq"].values() if q["mod"] in mods), "not every multiple-choice question of the built parts is placed (%d)" % len(seen))
tech = [q for q in bank["mcq"].values() if q.get("tech")]
ok(len(tech) >= 30 and all(q["id"] in seen for q in tech if int(q["id"][1:]) > 0 and any(q["id"] in s_["quiz"] for dd in data.values() for s_ in dd["sessions"]) or True), "technology questions missing")
ok(all(len(q["opts"]) == 4 and 0 <= q["correct"] < 4 for q in tech), "technology question with a bad option list")
print("  data: parts %s, %d questions placed once" % (built, len(seen)))

for mobile in (False, True):
    tag = "phone" if mobile else "desktop"
    d = driver(390 if mobile else 1280, 800 if mobile else 900, mobile)
    try:
        d.get(BASE + "podcast/index.html")
        ok(wait(d, "return document.getElementById('part-title').textContent.indexOf('Part')===0 && document.getElementById('slide-img').naturalWidth>0"), "%s: page did not load the first part and slide" % tag)
        ok(d.execute_script("return document.querySelectorAll('.o-part').length") == 10, "%s: outline should list 10 parts" % tag)
        ok(d.execute_script("return document.documentElement.scrollWidth<=document.documentElement.clientWidth+1"), "%s: horizontal overflow" % tag)
        if not mobile:
            ok(d.execute_script("var r=document.getElementById('pod').getBoundingClientRect();return r.bottom<=innerHeight+2"), "%s: the player does not fit in the window height" % tag)
            ok(d.execute_script("var l=document.getElementById('lyrics');return l.scrollHeight>l.clientHeight"), "%s: the script panel should scroll inside its own box" % tag)
            d.execute_script("document.getElementById('btn-focus').click()"); time.sleep(0.3)
            ok(d.execute_script("return getComputedStyle(document.querySelector('header.top')).display")=="none", "%s: focus mode should hide the site header" % tag)
            d.execute_script("document.getElementById('btn-focus').click()"); time.sleep(0.2)
        d.execute_script("document.getElementById('btn-start').click()")
        ok(wait(d, "return window.__pod.audio.currentTime>1.5 && !window.__pod.audio.paused", 20), "%s: audio did not start" % tag)
        ok(d.execute_script("return document.getElementById('overlay-start').style.display==='none'"), "%s: start overlay still visible" % tag)
        ok(d.execute_script("return document.querySelector('.lyr-line.active')!==null"), "%s: no active transcript line" % tag)
        # slide follows the audio: jump to the 3rd cue
        p1 = data[built[0]]
        c2 = p1["cues"][2]
        d.execute_script("window.__pod.audio.currentTime=arguments[0]", c2["t"] + 0.5); time.sleep(1.2)
        ok(d.execute_script("return document.getElementById('slide-img').getAttribute('src')") == c2["img"], "%s: slide did not follow the audio" % tag)
        # end of session 1 -> quiz opens by itself
        s0 = p1["sessions"][0]; cp0 = s0["cps"][0]
        nmarks = sum(1 for sx in p1["sessions"] for c in sx["cps"] if c["t"] < p1["duration"] - 1)
        ok(d.execute_script("return document.querySelectorAll('#marks .mark:not(.end)').length") == nmarks, "%s: expected %d yellow marks on the progress bar" % (tag, nmarks))
        ok(d.execute_script("return getComputedStyle(document.querySelector('#marks .mark')).backgroundColor") == "rgb(255, 193, 7)", "%s: the quiz marks are not yellow" % tag)
        d.execute_script("window.__pod.audio.currentTime=arguments[0];window.__pod.audio.play()", cp0["t"] - 1.2)
        ok(wait(d, "return !!document.getElementById('quiz-overlay')", 20), "%s: quiz did not open at the end of session 1" % tag)
        ok(d.execute_script("return window.__pod.audio.paused"), "%s: audio should pause while the quiz is open" % tag)
        nq = d.execute_script("return document.querySelectorAll('#quiz-box .quiz-q').length")
        ok(nq == len(cp0["ids"]), "%s: quiz shows %d questions, expected %d" % (tag, nq, len(cp0["ids"])))
        d.execute_script("document.querySelectorAll('#quiz-box .quiz-q')[0].querySelectorAll('input')[0].click()"); time.sleep(0.3)
        ok(d.execute_script("return document.querySelector('#quiz-box .quiz-feedback').style.display==='block' && document.querySelectorAll('#quiz-box .quiz-opt.right').length===1"), "%s: no instant feedback" % tag)
        ok(d.execute_script("return document.getElementById('quiz-box').scrollWidth<=document.getElementById('quiz-box').clientWidth+1"), "%s: quiz overflows" % tag)
        if SHOTS: d.save_screenshot(str(OUT / ("quiz-%s.png" % tag)))
        d.execute_script("document.querySelector('#quiz-box .quiz-foot .btn').click()"); time.sleep(0.8)
        ok(not d.execute_script("return !!document.getElementById('quiz-overlay')") and not d.execute_script("return window.__pod.audio.paused"), "%s: audio should resume after Continue" % tag)
        ok(d.execute_script("return JSON.parse(localStorage.getItem('ars:podcast'))['01:1.1'].a[%s]!==undefined" % json.dumps(s0["quiz"][0])), "%s: answer not saved" % tag)
        # the quiz marker in the transcript re-opens it
        d.execute_script("window.__pod.audio.pause();document.querySelector('.lyr-quiz').click()"); time.sleep(0.4)
        ok(d.execute_script("return !!document.getElementById('quiz-overlay')"), "%s: transcript quiz marker did not open the quiz" % tag)
        d.execute_script("document.querySelector('#quiz-box .quiz-close').click()")
        # end of the part: last session quiz, then the essays
        last = p1["sessions"][-1]
        d.execute_script("window.__pod.audio.currentTime=arguments[0];window.__pod.audio.play()", last["end"] - 1.2)
        ok(wait(d, "return !!document.getElementById('quiz-overlay')", 20), "%s: no quiz at the end of the last session" % tag)
        d.execute_script("document.querySelector('#quiz-box .quiz-foot .btn').click()")
        ok(wait(d, "return !!document.getElementById('quiz-overlay') && document.querySelector('#quiz-box .quiz-reveal')!==null", 40), "%s: essays did not open at the end of the part" % tag)
        ne = d.execute_script("return document.querySelectorAll('#quiz-box .quiz-reveal').length")
        ok(ne == len(p1["practice"]), "%s: %d essays shown, expected %d" % (tag, ne, len(p1["practice"])))
        d.execute_script("document.querySelector('#quiz-box .quiz-reveal').click()"); time.sleep(0.2)
        ok(d.execute_script("return document.querySelector('#quiz-box .quiz-sol').style.display==='block' && document.querySelector('#quiz-box .quiz-sol').textContent.length>40"), "%s: model answer not shown" % tag)
        if SHOTS: d.save_screenshot(str(OUT / ("essays-%s.png" % tag)))
        d.execute_script("document.querySelector('#quiz-box .quiz-close').click()")
        # closing the essays of a part moves on to the next part, so reload to be back in Part 1 for the transport buttons
        d.get(BASE + "podcast/index.html")
        ok(wait(d, "return document.getElementById('part-title').textContent.indexOf('Part 01')===0 && window.__pod.audio.readyState>=1"), "%s: reload did not return to Part 1" % tag)
        # transport buttons
        d.execute_script("window.__pod.audio.currentTime=100;window.__pod.audio.pause()")
        d.execute_script("document.getElementById('btn-fwd10').click()"); ok(abs(d.execute_script("return window.__pod.audio.currentTime") - 110) < 1.5, "%s: +10 s button" % tag)
        d.execute_script("document.getElementById('btn-back5').click()"); ok(abs(d.execute_script("return window.__pod.audio.currentTime") - 105) < 1.5, "%s: -5 s button" % tag)
        d.execute_script("document.getElementById('btn-next-session').click()"); ok(abs(d.execute_script("return window.__pod.audio.currentTime") - p1["sessions"][1]["t"]) < 1.5, "%s: next session button" % tag)
        d.execute_script("var s=document.getElementById('speed');s.value=1.5;s.dispatchEvent(new Event('input'))"); ok(d.execute_script("return window.__pod.audio.playbackRate") == 1.5, "%s: speed" % tag)
        if not mobile:   # the script scrolls inside its own box: the page itself must stay where it is (no re-centring of the whole frame)
            d.execute_script("window.scrollTo(0,0);window.__pod.audio.currentTime=arguments[0]", p1["lyrics"][40]["t"] + 0.2); time.sleep(0.8)
            d.execute_script("window.__pod.audio.currentTime=arguments[0]", p1["lyrics"][90]["t"] + 0.2); time.sleep(1.6)
            ok(d.execute_script("return window.scrollY") == 0, "%s: the page moved while the script scrolled (scrollY %s)" % (tag, d.execute_script("return window.scrollY")))
            ok(d.execute_script("var r=document.getElementById('stage').getBoundingClientRect();return r.top>=0"), "%s: the top of the slide is no longer visible" % tag)
        # last year's real exam: the eight questions are stamped on the page, in the outline, in the clinic quiz and in the essay block
        ok(d.execute_script("return document.querySelectorAll('#exam8 .ex-card .stamp').length") == 8, "%s: the page should show the 8 real exam questions with a stamp" % tag)
        ok(d.execute_script("return document.querySelectorAll('.o-part summary .stamp').length") >= 1, "%s: outline has no REAL EXAM stamp on parts" % tag)
        for n_, dd in data.items():
            for ses in dd["sessions"]:
                if not ses["exam"] or ses["exam"] == 99:
                    continue
                pidx = [p["n"] for p in parts].index(n_)
                d.execute_script("window.__pod.audio.pause();document.querySelector('.jump-exam[data-q=\"%d\"]').click()" % ses["exam"]); time.sleep(2.5)
                ok(d.execute_script("return document.getElementById('part-title').textContent.indexOf('Part %s')===0" % n_) and abs(d.execute_script("return window.__pod.audio.currentTime") - ses["t"]) < 3, "%s: jump button of exam question %d did not go to its clinic" % (tag, ses["exam"]))
                ok(d.execute_script("return document.querySelector('.lyr-head.examhead')!==null && document.querySelector('.lyr-head.examhead').textContent.indexOf('REAL EXAM')>=0"), "%s: clinic transcript heading has no stamp" % tag)
                d.execute_script("window.__pod.audio.pause();window.__pod.openQuiz(%d,false)" % dd["sessions"].index(ses)); time.sleep(0.5)
                ok(d.execute_script("return document.querySelector('#quiz-box .exam-q .stamp')!==null && document.querySelector('#quiz-box .exam-q').textContent.indexOf('REAL EXAM')>=0"), "%s: clinic quiz has no stamped question" % tag)
                d.execute_script("document.querySelector('#quiz-box .exam-q .quiz-reveal').click()"); time.sleep(0.2)
                ok(d.execute_script("return document.querySelector('#quiz-box .exam-q .quiz-sol').textContent.length>300"), "%s: model answer of exam question %d missing" % (tag, ses["exam"]))
                d.execute_script("document.querySelector('#quiz-box .quiz-close').click()")
                errs = [m for m in d.get_log("browser") if m["level"] == "SEVERE" and "favicon" not in m["message"]]
        ok(not errs, "%s: console errors %s" % (tag, [m["message"][:140] for m in errs[:2]]))
        if SHOTS:
            d.execute_script("window.__pod.audio.currentTime=500;window.scrollTo(0,0)"); time.sleep(1); d.save_screenshot(str(OUT / ("player-%s.png" % tag)))
    finally:
        d.quit()
print("\n%d checks, %d failures" % (checks, len(fails)))
sys.exit(1 if fails else 0)
