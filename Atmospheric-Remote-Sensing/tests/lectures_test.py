# -*- coding: utf-8 -*-
"""Lecture walkthrough pages of the ARS (Atmospheric Remote Sensing) self-study site: every slide image loads, the language switch (EN / EN + VI / VI) and the solution buttons work,
the slide list links resolve, the original PDFs are served, the slide viewer (lightbox) works with keys, buttons and swipe, nothing overflows on a phone, and no KaTeX or console errors appear.
Usage: /opt/homebrew/bin/python3 tests/lectures_test.py [BASE_URL] [--shots]    (without BASE_URL it serves ARS/site locally; --shots keeps screenshots in tests/shots/lectures/)"""
import functools, http.server, os, pathlib, socketserver, sys, threading, time, urllib.request
from selenium import webdriver
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.options import Options

ROOT = pathlib.Path(__file__).resolve().parents[1]
args = [a for a in sys.argv[1:] if not a.startswith("--")]
SHOTS = "--shots" in sys.argv
if args:
    BASE = args[0].rstrip("/") + "/"
else:
    class Quiet(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a, **k): pass
    socketserver.ThreadingTCPServer.allow_reuse_address = True
    srv = socketserver.ThreadingTCPServer(("127.0.0.1", 8798), functools.partial(Quiet, directory=str(ROOT / "site")))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    BASE = "http://127.0.0.1:8798/"
OUT = ROOT / "tests" / "shots" / "lectures"; OUT.mkdir(parents=True, exist_ok=True)
LECTURES = {"W1": 17, "W2": 18, "W3": 17, "W4": 27, "W5": 28, "W6": 17, "W7": 27, "W8": 34, "W9": 20, "W10": 28}
fails = []; checks = 0


def ok(c, m):
    global checks
    checks += 1
    if not c:
        fails.append(m); print("  FAIL:", m)


def status(url):
    try:
        with urllib.request.urlopen(urllib.request.Request(url, method="HEAD"), timeout=60) as r:
            return r.status
    except Exception as e:
        return getattr(e, "code", 0)


def driver(width, height, mobile=False):
    o = Options()
    for a in ("--headless=new", "--no-sandbox", "--disable-gpu", "--window-size=%d,%d" % (width, height)):
        o.add_argument(a)
    o.set_capability("goog:loggingPrefs", {"browser": "ALL"})
    d = webdriver.Chrome(options=o)
    if mobile:
        d.execute_cdp_cmd("Emulation.setDeviceMetricsOverride", {"width": width, "height": height, "deviceScaleFactor": 2, "mobile": True})
    return d


def vis(d, sel):
    return d.execute_script("var e=document.querySelector(arguments[0]);return !!e && e.offsetParent!==null && getComputedStyle(e).display!=='none'", sel)


def load(d, url):
    d.get(url); time.sleep(1.2)
    d.execute_script("document.querySelectorAll('img[loading=lazy]').forEach(function(i){i.loading='eager'})")
    for attempt in range(4):
        for _ in range(80):
            if d.execute_script("return [].every.call(document.querySelectorAll('.lpic img'),function(i){return i.complete})"):
                break
            time.sleep(0.5)
        broken = d.execute_script("var n=arguments[0];var b=[].filter.call(document.querySelectorAll('.lpic img'),function(i){return !(i.complete&&i.naturalWidth>0)});"
                                  "b.forEach(function(i){i.src=i.getAttribute('src').split('?')[0]+'?retry='+n});return b.length", attempt)
        if not broken:
            break
        time.sleep(1.5)


def check_viewer(d, tag):
    """A click on a slide picture opens it full screen; arrow keys, Home / End, the buttons and a swipe move between slides; Esc closes it and the page lands on the slide you stopped at."""
    N = d.execute_script("return document.querySelectorAll('a.lpic').length")
    if N < 2:
        return
    hrefs = d.execute_script("return [].map.call(document.querySelectorAll('a.lpic'),function(a){return a.getAttribute('href')})")

    def state():
        return d.execute_script("var b=document.querySelector('.lbx');if(!b)return null;var i=b.querySelector('.lbx-img'),r=i.getBoundingClientRect();"
            "return {open:!b.hidden&&getComputedStyle(b).display!=='none',src:i.getAttribute('src'),cnt:b.querySelector('.lbx-cnt').textContent,prev:b.querySelector('.lbx-prev').disabled,next:b.querySelector('.lbx-next').disabled,"
            "ok:i.complete&&i.naturalWidth>0,l:r.left,t:r.top,r:r.right,b:r.bottom,w:r.width,h:r.height,iw:innerWidth,ih:innerHeight,ov:document.body.style.overflow,sw:document.documentElement.scrollWidth,cw:document.documentElement.clientWidth,focus:b.contains(document.activeElement)}")

    def key(k):
        ActionChains(d).send_keys(k).perform(); time.sleep(0.25)

    def settle():
        for _ in range(40):
            s = state()
            if s and s["ok"]:
                return s
            time.sleep(0.25)
        return state()
    ok(state() is None, "%s viewer: should not exist before the first click" % tag)
    d.execute_script("document.querySelectorAll('a.lpic')[0].click()"); s = settle()
    ok(s and s["open"] and s["src"] == hrefs[0] and s["cnt"] == "1 / %d" % N, "%s viewer: first click did not open slide 1 (%s)" % (tag, s and (s["src"], s["cnt"])))
    ok(s and s["prev"] and not s["next"] and s["ov"] == "hidden" and s["focus"], "%s viewer: buttons / scroll lock / focus wrong %s" % (tag, s and (s["prev"], s["next"], s["ov"], s["focus"])))
    ok(s and s["ok"] and s["l"] >= -1 and s["r"] <= s["iw"] + 1 and s["t"] >= -1 and s["b"] <= s["ih"] + 1 and (s["w"] > 0.55 * s["iw"] or s["h"] > 0.55 * s["ih"]),
       "%s viewer: picture not shown big and inside the screen %s" % (tag, s and (round(s["l"]), round(s["r"]), round(s["t"]), round(s["b"]), s["iw"], s["ih"])))
    ok(s and s["sw"] <= s["cw"] + 1, "%s viewer: horizontal overflow while open" % tag)
    key(Keys.ARROW_RIGHT); s = settle(); ok(s["src"] == hrefs[1] and s["cnt"] == "2 / %d" % N and not s["prev"], "%s viewer: ArrowRight did not go to slide 2 (%s)" % (tag, (s["src"], s["cnt"])))
    key(Keys.ARROW_LEFT); s = settle(); ok(s["src"] == hrefs[0] and s["cnt"] == "1 / %d" % N, "%s viewer: ArrowLeft did not return to slide 1" % tag)
    key(Keys.ARROW_LEFT); s = state(); ok(s["cnt"] == "1 / %d" % N, "%s viewer: moved before the first slide" % tag)
    d.execute_script("document.querySelector('.lbx-next').click()"); s = settle(); ok(s["src"] == hrefs[1], "%s viewer: next button failed" % tag)
    d.execute_script("document.querySelector('.lbx-prev').click()"); s = settle(); ok(s["src"] == hrefs[0], "%s viewer: previous button failed" % tag)
    d.execute_script("document.querySelector('.lbx-stage').dispatchEvent(new TouchEvent('touchstart',{bubbles:true,changedTouches:[new Touch({identifier:1,target:document.querySelector('.lbx-stage'),clientX:300,clientY:200})]}));"
                     "document.querySelector('.lbx-stage').dispatchEvent(new TouchEvent('touchend',{bubbles:true,changedTouches:[new Touch({identifier:1,target:document.querySelector('.lbx-stage'),clientX:150,clientY:205})]}))")
    time.sleep(0.25); s = settle(); ok(s["src"] == hrefs[1], "%s viewer: swipe left did not show the next slide" % tag)
    key(Keys.END); s = settle(); ok(s["src"] == hrefs[-1] and s["cnt"] == "%d / %d" % (N, N) and s["next"] and not s["prev"], "%s viewer: End did not reach the last slide (%s)" % (tag, (s["src"], s["cnt"])))
    key(Keys.ARROW_RIGHT); ok(state()["cnt"] == "%d / %d" % (N, N), "%s viewer: moved past the last slide" % tag)
    key(Keys.HOME); s = settle(); ok(s["src"] == hrefs[0], "%s viewer: Home did not return to slide 1" % tag)
    key(Keys.END); settle(); key(Keys.ESCAPE); s = state()
    ok(not s["open"] and s["ov"] == "", "%s viewer: Esc did not close it / scroll still locked" % tag)
    ok(d.execute_script("var r=document.querySelectorAll('.lslide')[arguments[0]].getBoundingClientRect();return r.bottom>0&&r.top<innerHeight", N - 1), "%s viewer: page did not scroll to the last slide after closing" % tag)
    d.execute_script("window.scrollTo(0,0)"); time.sleep(0.2)
    d.execute_script("document.querySelectorAll('a.lpic')[0].click()"); settle(); d.execute_script("document.querySelector('.lbx-x').click()"); ok(not state()["open"], "%s viewer: close button failed" % tag)
    d.execute_script("window.scrollTo(0,0)")


def check_page(d, lid, mobile):
    url = BASE + "lectures/%s.html" % lid; tag = "%s %s" % (lid, "phone" if mobile else "desktop")
    d.get(BASE + "lectures/index.html"); d.execute_script("localStorage.removeItem('ars:lec')")
    load(d, url)
    n = d.execute_script("return document.querySelectorAll('.lslide').length")
    ok(n == LECTURES[lid], "%s: %d slide cards, expected %d" % (tag, n, LECTURES[lid]))
    bad = d.execute_script("return [].filter.call(document.querySelectorAll('.lpic img'),function(i){return !(i.complete&&i.naturalWidth>0)}).map(function(i){return i.getAttribute('src')})")
    ok(not bad, "%s: images not loaded: %s" % (tag, bad[:3]))
    ok(d.execute_script("return document.querySelectorAll('.katex-error').length") == 0, "%s: KaTeX errors" % tag)
    ok(d.execute_script("return document.querySelectorAll('.katex').length") > 0, "%s: no formula rendered" % tag)
    ids = d.execute_script("return [].map.call(document.querySelectorAll('.tocgrid a'),function(a){return a.getAttribute('href').slice(1)})")
    ok(len(ids) == n and all(d.execute_script("return !!document.getElementById(arguments[0])", i) for i in ids), "%s: slide list does not match the cards" % tag)
    ok(d.execute_script("return document.documentElement.scrollWidth<=document.documentElement.clientWidth+1"), "%s: horizontal overflow" % tag)
    errs = [m for m in d.get_log("browser") if m["level"] == "SEVERE"]
    ok(not errs, "%s: console errors %s" % (tag, [m["message"][:120] for m in errs[:2]]))
    # language: English at first (no mark), both on request, Vietnamese on request, each remembered after a reload; English again removes the mark
    ok(d.execute_script("return document.documentElement.getAttribute('data-lec')") is None and vis(d, ".sc.en") and not vis(d, ".sc.vi"), "%s: EN only expected at first" % tag)
    d.execute_script("document.querySelector('[data-lang-set=both]').click()")
    ok(vis(d, ".sc.en") and vis(d, ".sc.vi"), "%s: EN + VI should show both" % tag)
    d.get(url); time.sleep(1.0)
    ok(vis(d, ".sc.en") and vis(d, ".sc.vi") and d.execute_script("return document.documentElement.getAttribute('data-lec')") == "both", "%s: EN + VI not remembered" % tag)
    d.execute_script("document.querySelector('[data-lang-set=vi]').click()")
    ok(not vis(d, ".sc.en") and vis(d, ".sc.vi"), "%s: VI only" % tag)
    d.get(url); time.sleep(1.0)
    ok(d.execute_script("return document.documentElement.getAttribute('data-lec')") == "vi" and not vis(d, ".sc.en") and vis(d, ".sc.vi"), "%s: VI not remembered" % tag)
    d.execute_script("document.querySelector('[data-lang-set=en]').click()")
    ok(d.execute_script("return document.documentElement.getAttribute('data-lec')") is None and vis(d, ".sc.en") and not vis(d, ".sc.vi") and d.execute_script("return localStorage.getItem('ars:lec')") is None, "%s: EN only after clicking EN" % tag)
    # solutions: closed at first, one button opens and closes them all
    total = d.execute_script("return document.querySelectorAll('details.sol').length")
    ok(total > 0 and d.execute_script("return document.querySelectorAll('details.sol[open]').length") == 0, "%s: solutions should start closed" % tag)
    if total:
        d.execute_script("document.getElementById('solall').click()")
        ok(d.execute_script("return document.querySelectorAll('details.sol[open]').length") == total, "%s: open-all did not open every solution" % tag)
        d.execute_script("document.getElementById('solall').click()")
        ok(d.execute_script("return document.querySelectorAll('details.sol[open]').length") == 0, "%s: second click did not close them" % tag)
    for h in d.execute_script("return [].map.call(document.querySelectorAll('a[href^=\"pdf/\"]'),function(a){return a.getAttribute('href')})"):
        ok(status(BASE + "lectures/" + h) == 200, "%s: %s not served" % (tag, h))
    ok(d.execute_script("return document.querySelectorAll('a[href^=\"pdf/\"]').length") == 2, "%s: expected the original deck and the printable script" % tag)
    check_viewer(d, tag)
    if SHOTS:
        d.execute_script("document.querySelector('[data-lang-set=both]').click();document.getElementById('solall').click();document.querySelectorAll('.lslide')[%d].scrollIntoView()" % (8 if n >= 9 else 0)); time.sleep(0.8)
        d.save_screenshot(str(OUT / ("%s-%s.png" % (lid, "phone" if mobile else "desktop"))))
        d.execute_script("document.getElementById('solall').click()")
    return n


for mobile in (False, True):
    d = driver(390 if mobile else 1280, 800 if mobile else 900, mobile)
    try:
        load(d, BASE + "lectures/index.html")
        links = d.execute_script("return [].map.call(document.querySelectorAll('.cards a.mod-card'),function(a){return a.getAttribute('href')})")
        ok(sorted(links) == sorted("%s.html" % k for k in LECTURES), "index lists %s" % links)
        ok(d.execute_script("return document.documentElement.scrollWidth<=document.documentElement.clientWidth+1"), "index overflows")
        ok(d.execute_script("return [].some.call(document.querySelectorAll('nav a'),function(a){return a.getAttribute('href')==='../lectures/index.html'})"), "nav has no Lecture walkthrough link")
        ok(d.execute_script("return document.querySelectorAll('.katex-error').length") == 0, "index: KaTeX errors")
        for lid in LECTURES:
            n = check_page(d, lid, mobile)
            print("  ", lid, "phone" if mobile else "desktop", n, "slides")
    finally:
        d.quit()

# ---- integration with the rest of the site: home card, module pages link to the cards, every anchor exists, every PDF is served
def text(url):
    with urllib.request.urlopen(url, timeout=60) as r:
        return r.read().decode("utf-8", "replace")


home = text(BASE + "index.html")
ok('href="lectures/index.html"' in home, "home page does not link to the lecture walkthrough")
slugs = sorted(set(__import__("re").findall(r'href="(lessons/[^"/]+)/index.html"', home)))
ok(len(slugs) == 13, "home page: expected 13 module slugs, found %d" % len(slugs))
pages_html = {k: text(BASE + "lectures/%s.html" % k) for k in LECTURES}
linked = 0
for sl in slugs:
    html = text(BASE + sl + "/index.html")
    links = __import__("re").findall(r'href="\.\./\.\./lectures/(W\d+)\.html#s(\d+)"', html)
    if sl.endswith("start-here"):
        continue
    ok(len(links) > 0 and "wtlinks" in html, "%s: no walkthrough links on the module page" % sl)
    for w, n in links:
        linked += 1
        if 'id="s%s"' % n not in pages_html[w]:
            fails.append("%s: link to %s#s%s does not exist" % (sl, w, n)); print("  FAIL:", fails[-1])
print("  module pages link to the walkthrough: %d anchors checked" % linked)
for lid in LECTURES:
    ok(status(BASE + "lectures/pdf/%s-Lecture-script.pdf" % lid) == 200, "%s: printable script PDF missing" % lid)
ok(status(BASE + "lectures/pdf/Lecture_Master_Space_Cuesta_2026_2027.pdf") == 200, "lecture deck PDF missing")
total_cards = sum(h.count('class="lslide"') for h in pages_html.values())
ok(total_cards == 233, "all 10 lectures together should have 233 slide cards, found %d" % total_cards)
all_ids = sorted(int(n) for h in pages_html.values() for n in __import__("re").findall(r'class="lslide" id="s(\d+)"', h))
ok(all_ids == list(range(1, 234)), "slide numbers should be exactly 1..233")

print("\n%d checks, %d failures" % (checks, len(fails)))
sys.exit(1 if fails else 0)
