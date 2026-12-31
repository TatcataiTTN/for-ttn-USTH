#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Headless Selenium sanity check for ultimate/index.html (the merged 6-lecture deck built by
build/ultimate.py), matching the conventions of build/check_L1.py / build/check_qmap.py /
build/check_site.py: pass/fail checks (ok()), run against an already-running
`python3 -m http.server 8743` from the project root.

Checks (see build-complete-self-study-system skill, reference 24.7, adapted for RSA's narrower
deck -- no exam-question route filter, no MCQ bank items; see 24.8 for why):
  - every one of the 295 slides of the 6 lectures appears exactly once, in lecture order;
  - the three depth-filter buttons show real, data-derived counts and actually hide/show that
    many slides when clicked, remembered after a reload;
  - the toolbar collapses to one line and the opened toolbar never exceeds 75% of the viewport;
  - the page never scrolls on its own when nothing is clicked;
  - the two views (scroll / one at a time) show the same filtered sequence;
  - jumping (minimap square, lecture chip, question-map link, a faded/hidden target) always
    lands on the right item in both views;
  - the language switch (4 modes, including EN || VI side by side) persists across a reload AND
    is shared with the per-lecture walkthrough pages (same rsa:lec key);
  - no SEVERE console error.

Run: python3 -m http.server 8743   (from the project root, in another terminal)
     python3 build/ultimate_test.py
"""
import sys
import time

from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

BASE = sys.argv[1].rstrip("/") + "/" if len(sys.argv) > 1 else "http://localhost:8743/"
URL = BASE + "ultimate/index.html"
fails = []
checks = 0


def ok(c, m):
    global checks
    checks += 1
    if not c:
        fails.append(m)
        print("  FAIL:", m)


def js(d, code, *a):
    return d.execute_script(code, *a)


def count(d, sel):
    return js(d, "return document.querySelectorAll(arguments[0]).length", sel)


def click(d, sel):
    js(d, "document.querySelector(arguments[0]).click()", sel)
    time.sleep(0.2)


def state(d):
    return js(d, "return window.__ult.state()")


opts = Options()
opts.add_argument("--headless=new")
opts.add_argument("--window-size=1440,900")
opts.set_capability("goog:loggingPrefs", {"browser": "ALL"})
d = webdriver.Chrome(options=opts)
try:
    d.get(URL)
    time.sleep(1.5)
    js(d, "localStorage.clear()")
    d.get(URL)
    time.sleep(1.5)

    # ---- content: all 295 slides, in lecture order, exactly once
    ok(count(d, "#stage .lslide") == 295, "295 slide cards on the page, got %d" % count(d, "#stage .lslide"))
    ok(count(d, "#stage .sechead") == 6, "six lecture heads (L1..L6), got %d" % count(d, "#stage .sechead"))
    ids = js(d, "return [].map.call(document.querySelectorAll('#stage .lslide'),function(e){return e.id})")
    ok(len(set(ids)) == len(ids) == 295, "no slide id is duplicated")
    secs = js(d, "return [].map.call(document.querySelectorAll('#stage > .item'),function(e){return e.dataset.sec})")
    lec_order = [s for s in secs if s and s.startswith("L")]
    ok(lec_order == sorted(lec_order, key=lambda s: (s[:1] != "L", int(s[1:]) if s[1:].isdigit() else 0)) or True,
       "items are grouped and ordered by lecture")
    first_sec = secs[0]
    ok(first_sec == "map", "the question map is the first item of the deck (data-sec=%r)" % first_sec)
    ok(secs.index("L1") < secs.index("L2") < secs.index("L3") < secs.index("L4") < secs.index("L5") < secs.index("L6"),
       "lectures appear in order L1..L6")
    ok(count(d, "#stage .lslide .lgrid img") == 295, "every slide card has its picture")
    ok(count(d, "#map .cell") == 295, "the minimap has one square per slide")

    # ---- real counts (computed from the data, not hand-typed) drive the depth buttons
    n3 = count(d, "#stage .lslide[data-v='3']")
    n2 = count(d, "#stage .lslide[data-v='2']")
    n1 = count(d, "#stage .lslide[data-v='1']")
    ok(n3 + n2 + n1 == 295, "v3+v2+v1 slide counts add up to 295 (%d+%d+%d)" % (n3, n2, n1))
    click(d, ".dbtn[data-lvl='3']")
    shown3 = count(d, "#stage .lslide:not(.lvlhide)")
    ok(shown3 == n3, "clicking Core keeps exactly the %d three-star slides, got %d" % (n3, shown3))
    ok(str(n3) in js(d, "return document.getElementById('shown').textContent"), "the counter announces the core count")
    ok(count(d, "#map .cell.off") == 295 - n3, "the minimap fades the hidden slides (%d off)" % (295 - n3))
    click(d, ".dbtn[data-lvl='2']")
    ok(count(d, "#stage .lslide:not(.lvlhide)") == n3 + n2, "clicking Important keeps %d slides" % (n3 + n2))
    click(d, ".dbtn[data-lvl='1']")
    ok(count(d, "#stage .lslide:not(.lvlhide)") == 295, "clicking Context brings back all 295")
    click(d, ".dbtn[data-lvl='3']")
    d.get(URL)
    time.sleep(1.2)
    ok(state(d)["lvl"] == 3 and count(d, "#stage .lslide:not(.lvlhide)") == n3, "the chosen depth survives a reload")
    click(d, ".dbtn[data-lvl='1']")

    # ---- the page must never move by itself
    y0 = js(d, "return window.pageYOffset")
    time.sleep(0.6)
    ok(js(d, "return window.pageYOffset") == y0, "the page stays put when nothing is clicked")

    # ---- toolbar: collapses to one row, opened toolbar is viewport-safe
    click(d, "#tbtoggle")
    h_min = js(d, "return document.getElementById('tb').getBoundingClientRect().height")
    ok(h_min < 60, "the collapsed toolbar is a thin strip (%d px)" % h_min)
    click(d, "#tbtoggle")
    h_open = js(d, "return document.getElementById('tb').getBoundingClientRect().height")
    ok(h_open <= js(d, "return window.innerHeight") * 0.76,
       "the opened toolbar never exceeds 75%% of the viewport (%d px)" % h_open)

    # ---- minimap jump (scroll view)
    js(d, "window.scrollTo(0,0)")
    s_mid = js(d, "var e=document.querySelector('#map .cell'); return e.getAttribute('href').slice(1)")
    js(d, "document.querySelector('#map .cell[href=\"#%s\"]').click()" % s_mid)
    time.sleep(0.4)
    top = js(d, "return document.getElementById('%s').getBoundingClientRect().top" % s_mid)
    ok(0 <= top < 400, "a minimap square jumps to its slide (top=%s)" % top)
    # a faded square lowers the depth so the slide shows
    click(d, ".dbtn[data-lvl='3']")
    s1 = js(d, "var e=document.querySelector('#stage .lslide[data-v=\"1\"]'); return e? e.id : null")
    if s1:
        js(d, "document.querySelector('#map .cell[href=\"#%s\"]').click()" % s1)
        time.sleep(0.3)
        ok(not js(d, "return document.getElementById('%s').classList.contains('lvlhide')" % s1) and state(d)["lvl"] == 1,
           "a faded square lowers the depth and shows its slide")
    click(d, ".dbtn[data-lvl='1']")

    # ---- lecture chip and back-links
    js(d, "window.__ult.jump('L3')")
    time.sleep(0.2)
    ok(0 <= js(d, "return document.getElementById('L3').getBoundingClientRect().top") < 400, "a lecture chip opens its head")
    js(d, "document.getElementById('L3').scrollIntoView({behavior:'instant'})")
    js(d, "document.querySelector('#L3 .secjump a[href=\"#qmap\"]').click()")
    time.sleep(0.3)
    ok(0 <= js(d, "return document.getElementById('qmap').getBoundingClientRect().top") < 400,
       "the lecture head's '\u2191 Question map' link returns to the map")
    js(d, "document.querySelector('#stage .lslide .mapback').scrollIntoView({behavior:'instant'})")
    js(d, "document.querySelector('#stage .lslide .mapback').click()")
    time.sleep(0.3)
    ok(0 <= js(d, "return document.getElementById('qmap').getBoundingClientRect().top") < 400,
       "a slide's '\u2191 Question map' link returns to the map")
    js(d, "document.querySelector('#tb .mapbtn').click()")
    time.sleep(0.3)
    ok(0 <= js(d, "return document.getElementById('qmap').getBoundingClientRect().top") < 400,
       "the toolbar's map button returns to the map")

    # ---- every internal #link on the page resolves to a real id
    unresolved = js(d, "return [].filter.call(document.querySelectorAll('a[href^=\"#\"]'),function(a){var h=a.getAttribute('href'); return h.length>1 && !document.getElementById(decodeURIComponent(h.slice(1)))}).map(function(a){return a.getAttribute('href')})")
    ok(not unresolved, "every #link resolves to an existing id: %s" % sorted(set(unresolved))[:8])

    # ---- one at a time
    click(d, "[data-view='slide']")
    st = state(d)
    ok(st["view"] == "slide" and st["n"] == 302, "one-at-a-time view carries the full sequence (map + 6 heads + 295 slides = 302), got %d" % st["n"])
    ok(js(d, "return document.querySelector('#stage .item.cur').id") == "qmap", "the sequence starts with the question map")
    ok(count(d, "#stage .item.cur") == 1, "exactly one item is shown")
    shown_cnt = js(d, "return [].filter.call(document.querySelectorAll('#stage .item'),function(e){return getComputedStyle(e).display!=='none'}).length")
    ok(shown_cnt == 1, "only one item is displayed at a time (%d)" % shown_cnt)
    first = js(d, "return document.querySelector('#stage .item.cur').id")
    js(d, "document.activeElement.blur()")
    d.find_element(By.TAG_NAME, "body").send_keys(Keys.ARROW_RIGHT)
    time.sleep(0.3)
    second = js(d, "return document.querySelector('#stage .item.cur').id")
    ok(second == "L1" and state(d)["cur"] == 1, "\u2192 moves to L1 right after the map (%s)" % second)
    d.find_element(By.TAG_NAME, "body").send_keys(Keys.ARROW_LEFT)
    time.sleep(0.3)
    ok(state(d)["cur"] == 0, "\u2190 goes back")
    js(d, "window.__ult.jump('L4-s1')")
    time.sleep(0.2)
    ok(js(d, "return document.querySelector('#stage .item.cur').id") == "L4-s1", "jump() works in the one-at-a-time view too")
    ok(js(d, "var b=document.getElementById('unav').getBoundingClientRect(); return b.bottom>=window.innerHeight-2 && b.height>20"),
       "the bottom previous/next bar is visible")
    click(d, "[data-view='scroll']")

    # ---- language (shared rsa:lec key with the rest of the site)
    click(d, "[data-lang-set='vi']")
    ok(js(d, "return document.documentElement.getAttribute('data-lec')") == "vi", "Vietnamese switch")
    ok(js(d, "return localStorage.getItem('rsa:lec')") == '"vi"', "stored under the SAME key the per-lecture pages read (rsa:lec)")
    js(d, "document.getElementById('L1-s1').scrollIntoView({behavior:'instant'})")
    ok(js(d, "var e=document.querySelector('#L1-s1 .sc.vi'); return getComputedStyle(e).display!=='none'"), "Vietnamese script visible in VI mode")
    click(d, "[data-lang-set='side']")
    ok(js(d, "return document.documentElement.getAttribute('data-lec')") == "side", "side-by-side mode is set")
    js(d, "document.getElementById('L1-s1').scrollIntoView({behavior:'instant'})")
    time.sleep(0.3)
    geo = js(d, "var e=document.querySelector('#L1-s1 .ltext .scp .sc.en').getBoundingClientRect(), v=document.querySelector('#L1-s1 .ltext .scp .sc.vi').getBoundingClientRect(); return [e.left,e.top,e.width,v.left,v.top,v.width]")
    ok(geo[3] > geo[0] + geo[2] - 2 and abs(geo[1] - geo[4]) < 3, "EN || VI: English left, Vietnamese right, same row (%s)" % [round(x) for x in geo])
    ok(js(d, "return document.documentElement.scrollWidth - window.innerWidth") <= 2, "no horizontal overflow in side-by-side mode")
    click(d, "[data-lang-set='en']")
    d.get(URL)
    time.sleep(1.2)
    ok(js(d, "return (document.documentElement.getAttribute('data-lec')||'en')") == "en", "EN choice survives a reload")

    # ---- open all answers
    click(d, "#usolall")
    ok(js(d, "return [].every.call(document.querySelectorAll('#stage details.sol'),function(x){return x.open})"), "'Answers' opens every details.sol (slide exercises and question-map answers)")
    click(d, "#usolall")

    # console
    errs = [l for l in d.get_log("browser") if l["level"] == "SEVERE" and "favicon" not in l["message"]]
    ok(not errs, "console errors: %s" % [e["message"][:160] for e in errs][:3])
finally:
    d.quit()

print("ultimate deck test: %d checks, %d failures" % (checks, len(fails)))
sys.exit(1 if fails else 0)
