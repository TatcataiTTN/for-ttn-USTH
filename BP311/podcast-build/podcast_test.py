#!/usr/bin/env python3
"""Selenium check of the built podcast (needs selenium, Chrome, built audio).
  python3 podcast-build/podcast_test.py [site root]      screenshots go to $BP311_SHOTS if set
Serves the site with HTTP range support, then drives desktop and phone layouts."""
import functools, http.server, json, os, pathlib, re, sys, threading, time
from selenium import webdriver
from selenium.webdriver.common.by import By

ROOT = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else pathlib.Path(__file__).resolve().parent.parent)


class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def do_GET(self):
        m = re.match(r"bytes=(\d+)-(\d*)", self.headers.get("Range", ""))
        path = self.translate_path(self.path)
        if not m or not os.path.isfile(path):
            return super().do_GET()
        size = os.path.getsize(path)
        a = int(m.group(1)); b = min(int(m.group(2) or size - 1), size - 1)
        self.send_response(206)
        self.send_header("Content-Type", self.guess_type(path))
        self.send_header("Content-Range", f"bytes {a}-{b}/{size}")
        self.send_header("Content-Length", str(b - a + 1))
        self.send_header("Accept-Ranges", "bytes")
        self.end_headers()
        with open(path, "rb") as f:
            f.seek(a)
            try:
                self.wfile.write(f.read(b - a + 1))
            except (BrokenPipeError, ConnectionResetError):
                pass


srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(H, directory=str(ROOT)))
srv.handle_error = lambda *a: None
threading.Thread(target=srv.serve_forever, daemon=True).start()
URL = f"http://127.0.0.1:{srv.server_port}/podcast/index.html"
fails, n = [], 0


def ok(cond, what):
    global n
    n += 1
    if not cond:
        fails.append(what); print("FAIL", what)


parts = json.loads((ROOT / "podcast/data/parts.json").read_text())
quiz = json.loads((ROOT / "podcast/data/quiz.json").read_text())
bank = json.loads((ROOT / "data/bank.json").read_text())
want = sorted(i["id"] for k in ("mcq", "essay") for i in bank[k])
got = sorted([e for p in quiz.values() for e in p["essays"]] + [i for p in quiz.values() for s in p["sessions"] for g in s["cps"] for i in g if not re.fullmatch(r"T\d+", i)])
ok(got == want, f"every bank item placed exactly once ({len(got)} placed, {len(want)} in bank)")
for p in parts:
    for l in p["langs"]:
        d = json.loads((ROOT / f"podcast/data/{p['id']}.{l}.json").read_text())
        ok((ROOT / "podcast" / d["audio"]).stat().st_size > 100000, f"audio {p['id']}.{l}")
        ok(all(a["t"] <= b["t"] for a, b in zip(d["lyrics"], d["lyrics"][1:])), f"lyrics ordered {p['id']}.{l}")
        ok(all((ROOT / f"assets/slides/{p['lec']}/s{c['slide']}.jpg").exists() for c in d["cues"]), f"slide images {p['id']}.{l}")

o = webdriver.ChromeOptions()
for a in ("--headless=new", "--autoplay-policy=no-user-gesture-required", "--mute-audio", "--window-size=1440,900"):
    o.add_argument(a)
o.set_capability("goog:loggingPrefs", {"browser": "ALL"})
dr = webdriver.Chrome(options=o)
js = dr.execute_script
S = lambda c: dr.find_elements(By.CSS_SELECTOR, c)
shots = os.environ.get("BP311_SHOTS")
shot = lambda name: shots and dr.save_screenshot(f"{shots}/{name}.png")


def until(expr, sec=15):
    end = time.time() + sec
    while time.time() < end:
        if js("return " + expr):
            return True
        time.sleep(0.2)
    return False


try:
    dr.get(URL); js("localStorage.clear()"); dr.get(URL)
    ok(until("window.__pod && __pod.state().part"), "page loads first part")
    first = next(p for p in parts if p["langs"])
    ok(js("return __pod.state().part") == first["id"], "first ready part shown")
    ok(until("document.querySelector('#slide-img').naturalWidth>0"), "slide image loads")
    marks = js("return __pod.state().marks")
    d = js("return __pod.audio.duration") if until("__pod.audio.readyState>=1") else 0
    ok(d > 60, "audio metadata")
    ok(len(S(".mark")) == sum(1 for m in marks if m["t"] < d - 1), "yellow marks drawn")
    ok(js("return document.documentElement.scrollHeight") < 1700 and js("return document.querySelector('#lyrics').scrollHeight>document.querySelector('#lyrics').clientHeight"), "script scrolls in its own box")
    shot("desktop-start")
    S("#btn-start")[0].click()
    ok(until("!__pod.audio.paused && __pod.audio.currentTime>1"), "plays")
    if marks:
        m = marks[0]
        js(f"__pod.audio.currentTime={m['t'] - 1.5}")
        ok(until("!!document.querySelector('#quiz-overlay')"), "quiz opens at the first mark")
        ok(js("return __pod.audio.paused"), "audio pauses for the quiz")
        ok(len(S("#quiz-box .quiz-q")) == m["n"], "quiz has the questions of the mark")
        S("#quiz-box .quiz-opt input")[0].click()
        ok(until("!!document.querySelector('#quiz-box .quiz-feedback:not([hidden])')"), "feedback on answer")
        shot("desktop-quiz")
        S(".quiz-foot .btn")[0].click()
        ok(until("!__pod.audio.paused && !document.querySelector('#quiz-overlay')"), "continue resumes")
        ok(js("return Object.keys(JSON.parse(localStorage.getItem('bp311:podcast'))).length") == 1, "progress saved under bp311:")
    js("document.querySelector('#autoquiz').checked=false")
    S("#btn-next-session")[0].click(); time.sleep(1)
    ok(js("return __pod.state().sess") == 1, "next session")
    slide = js("return document.querySelector('#slide-img').getAttribute('src')")
    ok(slide.startswith("../assets/slides/"), "slide path relative")
    frac = js("return __pod.audio.currentTime")
    S("[data-audio=vi]")[0].click()
    ok(until("__pod.state().lang=='vi' && __pod.audio.readyState>=1"), "switch to Vietnamese")
    time.sleep(1)
    ok(js("return __pod.state().sess") == 1 and until("!__pod.audio.paused"), "same session after language switch, still playing")
    ok(js("return /[ăâđêôơư]/.test(document.querySelector('#lyrics-inner').textContent)"), "Vietnamese script shown")
    S("[data-audio=en]")[0].click(); until("__pod.state().lang=='en'")
    S("[data-tab=outline]")[0].click()
    ok(len(S(".o-part")) == len(parts), "outline lists parts")
    ess = [e for e in S(".o-part[open] .o-ess")]
    if ess:
        js("__pod.audio.pause()"); time.sleep(1)  # the outline is redrawn while audio settles
        S(".o-part[open] .o-ess")[0].click()
        ok(until("!!document.querySelector('#quiz-box textarea')"), "essay modal with answer box")
        S("#quiz-box .quiz-reveal")[0].click()
        ok(len(S("#quiz-box .quiz-sol:not([hidden]) input[type=checkbox]")) > 0, "model answer and rubric")
        shot("desktop-essay")
        S(".quiz-close")[0].click()
    # end of a part: remaining quiz, then essays, then next part
    js("localStorage.removeItem('bp311:podcast');document.querySelector('#autoquiz').checked=true;__pod.audio.currentTime=__pod.audio.duration-1.2;__pod.audio.play()")
    ok(until("!!document.querySelector('#quiz-overlay')"), "quiz or essays at the end of the part")
    severe = [e for e in dr.get_log("browser") if e["level"] == "SEVERE" and "favicon" not in e["message"]]
    ok(not severe, f"no console errors {severe[:3]}")
    dr.execute_cdp_cmd("Emulation.setDeviceMetricsOverride", dict(width=390, height=844, deviceScaleFactor=2, mobile=True))
    dr.get(URL); until("window.__pod && __pod.state().part"); time.sleep(1)
    ok(js("return document.documentElement.scrollWidth") <= 392, f"no horizontal overflow on phone ({js('return document.documentElement.scrollWidth')})")
    shot("phone")
finally:
    dr.quit(); srv.shutdown()
print(f"{n - len(fails)}/{n} checks passed")
sys.exit(1 if fails else 0)
