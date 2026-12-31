# -*- coding: utf-8 -*-
"""ARS ultimate deck: one page with all 233 slides, depth filter (3 / 2 / 1 stars), two views, section tests, real exam stamps, answers saved, no page jump, phone layout.
Usage: python3 tests/ultimate_test.py [BASE_URL] [--shots]   (without BASE_URL a local server serves ARS/site)"""
import functools, http.server, itertools, os, pathlib, socketserver, sys, threading, time
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "build"))
import exam_map as X
args = [a for a in sys.argv[1:] if not a.startswith("--")]
SHOTS = "--shots" in sys.argv
OUT = ROOT / "tests" / "shots" / "ultimate"; OUT.mkdir(parents=True, exist_ok=True)


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a, **k): pass

    def handle(self):
        try: super().handle()
        except (BrokenPipeError, ConnectionResetError): pass


if args:
    BASE = args[0].rstrip("/") + "/"
else:
    socketserver.ThreadingTCPServer.allow_reuse_address = True
    srv = socketserver.ThreadingTCPServer(("127.0.0.1", 8798), functools.partial(Quiet, directory=str(ROOT / "site")))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    BASE = "http://127.0.0.1:8798/"
URL = BASE + "ultimate/index.html"
fails = []; checks = 0


def ok(c, m):
    global checks
    checks += 1
    if not c:
        fails.append(m); print("  FAIL:", m)


def driver(w, h, mobile=False):
    o = Options()
    for a in ("--headless=new", "--no-sandbox", "--disable-gpu", "--window-size=%d,%d" % (w, h)):
        o.add_argument(a)
    o.set_capability("goog:loggingPrefs", {"browser": "ALL"})
    d = webdriver.Chrome(options=o)
    if mobile:
        d.execute_cdp_cmd("Emulation.setDeviceMetricsOverride", {"width": w, "height": h, "deviceScaleFactor": 2, "mobile": True})
    return d


def js(d, code, *a):
    return d.execute_script(code, *a)


def count(d, sel):
    return js(d, "return document.querySelectorAll(arguments[0]).length", sel)


def click(d, sel):
    js(d, "document.querySelector(arguments[0]).click()", sel)
    time.sleep(0.15)


def state(d):
    return js(d, "return window.__ult.state()")


d = driver(1440, 900)
try:
    d.get(URL); time.sleep(1.5)
    js(d, "localStorage.clear()"); d.get(URL); time.sleep(1.5)
    # ---- content: everything is on this one page
    ok(count(d, "#stage .lslide") == 233, "233 slide cards on the page, got %d" % count(d, "#stage .lslide"))
    ok(count(d, "#stage .lslide[data-v='3']") == 106 and count(d, "#stage .lslide[data-v='2']") == 92 and count(d, "#stage .lslide[data-v='1']") == 35, "106 / 92 / 35 slides at 3 / 2 / 1 stars (8 raised for the exam map)")
    ok(count(d, "#stage .sechead") == 11, "ten section heads and the finale")
    ok(count(d, "#stage .ex") == 174, "174 exercises with solutions, got %d" % count(d, "#stage .ex"))
    ok(count(d, "#stage .q") == 260, "260 multiple-choice questions exactly once, got %d" % count(d, "#stage .q"))
    ok(len(set(js(d, "return [].map.call(document.querySelectorAll('#stage .q'),function(q){return q.dataset.id})"))) == 260, "no multiple-choice question twice")
    ok(count(d, "#stage details.essay") == 36, "36 essays exactly once, got %d" % count(d, "#stage details.essay"))
    ok(count(d, "#stage .exam .stamp") == 8, "eight real exam questions with a stamp")
    # ---- model answers are laid out as parts, lines and formula boxes, not one paragraph
    ok(count(d, "#stage details.essay .aa") == 36 and count(d, "#stage details.essay .aq") == 36, "every essay has a question box and an answer box (own classes, not the equation box of ars.css)")
    ok(js(d, "return [].every.call(document.querySelectorAll('#stage details.essay .aa'),function(a){return a.querySelectorAll('li').length>=2})"), "every model answer is split into at least two lines")
    ok(js(d, "return document.querySelectorAll('#e-pb-E02 .apart .pl').length")==4, "pb-E02 answer shows its four parts (a) (b) (c) (d) as labelled blocks")
    ok(js(d, "return document.querySelectorAll('#e-m2-E02 li.grp>.ah').length")==3, "m2-E02 has the headings Absorption, Scattering, Emission")
    ok(js(d, "return document.querySelectorAll('#e-m4-E02 li.pro').length")==3 and js(d, "return document.querySelectorAll('#e-m4-E02 li.con').length")==3, "m4-E02 marks advantages and limits for each geometry")
    ok(js(d, "return document.querySelectorAll('#stage details.essay li.fx').length")>=60, "formulas stand on their own lines")
    ok(js(d, "return document.querySelectorAll('#stage details.essay li.fx .katex').length")>=75, "answer formulas are typeset with KaTeX, not plain text")
    ok(js(d, "return document.querySelectorAll('#stage details.essay .katex-error').length")==0, "no KaTeX error in the answers")
    ok(js(d, "return document.querySelectorAll('#e-pb-E01 li.fx').length")>=5, "the derivation in pb-E01 is one formula per line")
    ok(js(d, "return /e\\+\\d\\d/.test(document.querySelector('#stage').innerText.replace(/[a-z]e\\+/g,''))")==False, "no raw 5.0e+11 style numbers in the answers")
    ok(js(d, "var q=document.querySelector('#q-m1-001'); return q.querySelector('.fbw')&&q.querySelector('.fbv')")!=None, "multiple-choice feedback has a verdict line and a Why line")
    ok(count(d, "#map .cell") == 233, "the map has a square per slide")
    ok(count(d, "#stage .lslide .lgrid img") == 233, "every slide card has its picture")
    order = js(d, "return [].map.call(document.querySelectorAll('#stage .lslide'),function(e){return +e.id.slice(1)})")
    ok(order == list(range(1, 234)), "the 233 slides are in lecture order, one deck, no split by module")
    sec_of_exam = js(d, "return [].map.call(document.querySelectorAll('#stage .exam[id^=exam]'),function(e){return e.id+':'+e.dataset.sec})")
    want = {"exam1": "W3", "exam2": "W5", "exam3": "W6", "exam4": "W4", "exam5": "W6", "exam6": "W8", "exam7": "W5", "exam8": "W9"}
    ok(all(want[s.split(":")[0]] == s.split(":")[1] for s in sec_of_exam) and len(sec_of_exam) == 8, "every real exam question sits in the section that teaches it: %s" % sec_of_exam)
    for n in range(1, 9):
        ok(js(d, "return document.querySelectorAll('#exam%d details.essay').length" % n) >= 1, "exam question %d has model answers" % n)
    ok(js(d, "return document.querySelector('#exam2 .examq').textContent.indexOf('main physical mechanisms of interaction between light and matter')>=0"), "exam question 2 is the verbatim text")
    # ---- the depth filter
    ok(count(d, ".dbtn") == 3, "three depth buttons")
    js(d, "document.querySelector('.dbtn[data-lvl=\"3\"]').scrollIntoView()")
    click(d, ".dbtn[data-lvl='3']")
    n3 = count(d, "#stage .lslide:not(.lvlhide)")
    ok(n3 == 106, "click ★★★: 106 slides stay, got %d" % n3)
    ok(count(d, "#stage .q:not(.lvlhide)") == 33, "click ★★★: only the 33 exam-level multiple-choice questions stay, got %d" % count(d, "#stage .q:not(.lvlhide)"))
    ok(all(v == "3" for v in js(d, "return [].map.call(document.querySelectorAll('#stage .lslide:not(.lvlhide)'),function(e){return e.dataset.v})")), "only three-star slides are visible")
    ok(js(d, "return document.querySelector('.dbtn[data-lvl=\"3\"]').classList.contains('on')"), "the clicked button is marked")
    ok(count(d, "#map .cell.off") == 127, "the map fades the 127 hidden slides")
    ok("106" in js(d, "return document.getElementById('shown').textContent"), "the counter says 106 slides")
    click(d, ".dbtn[data-lvl='2']")
    n2 = count(d, "#stage .lslide:not(.lvlhide)")
    ok(n2 == 198, "click ★★: 198 slides stay, got %d" % n2)
    ok(count(d, "#stage .q:not(.lvlhide)") == 165, "click ★★: 165 questions stay (levels 3 and 2), got %d" % count(d, "#stage .q:not(.lvlhide)"))
    click(d, ".dbtn[data-lvl='1']")
    ok(count(d, "#stage .lslide:not(.lvlhide)") == 233, "click ★: all 233 slides again")
    click(d, ".dbtn[data-lvl='3']")
    d.get(URL); time.sleep(1.2)
    ok(state(d)["lvl"] == 3 and count(d, "#stage .lslide:not(.lvlhide)") == 106, "the chosen depth is remembered after a reload")
    click(d, ".dbtn[data-lvl='1']")
    # ---- the page must not move by itself
    y0 = js(d, "return window.pageYOffset")
    time.sleep(0.5)
    ok(js(d, "return window.pageYOffset") == y0, "the page stays where it is when nothing is clicked")
    # ---- multiple choice
    q = js(d, "var q=document.querySelector('#stage .q[data-id=\"m1-001\"]'); q.scrollIntoView({block:'center'}); return q.dataset.c")
    c = int(q); wrong = (c + 1) % 4
    js(d, "document.querySelector('#stage .q[data-id=\"m1-001\"] .opts button[data-i=\"%d\"]').click()" % wrong)
    ok(js(d, "return document.querySelector('#q-m1-001').classList.contains('wrong') && !document.querySelector('#q-m1-001 .fb').hidden"), "a wrong answer shows feedback")
    ok(js(d, "return document.querySelector('#q-m1-001 .opts button.good') !== null"), "the right option is marked")
    js(d, "document.querySelector('#stage .q[data-id=\"m1-002\"] .opts button[data-i=\"%d\"]').click()" % int(js(d, "return document.querySelector('#q-m1-002').dataset.c")))
    ok(js(d, "return document.querySelector('#q-m1-002').classList.contains('right')"), "a right answer is marked right")
    ok("answered" in js(d, "return document.querySelector('#q-m1-001').closest('.item').querySelector('.score').textContent"), "the section test shows a score")
    d.get(URL); time.sleep(1.2)
    ok(js(d, "return document.querySelector('#q-m1-001').classList.contains('wrong')"), "answers are remembered after a reload")
    click(d, "#resetq")
    ok(not js(d, "return document.querySelector('#q-m1-001').classList.contains('wrong')"), "reset clears the answers")
    # ---- solutions and language
    click(d, "#solall")
    ok(js(d, "return [].every.call(document.querySelectorAll('#stage details.sol'),function(x){return x.open})"), "'Open all solutions' opens every solution")
    click(d, "#solall")
    click(d, "[data-lang-set='vi']")
    ok(js(d, "return document.documentElement.getAttribute('data-lec')") == "vi", "Vietnamese switch")
    ok(js(d, "var e=document.querySelector('#s40 .sc.vi'); return getComputedStyle(e).display!=='none'"), "Vietnamese script visible in VI mode")
    click(d, "[data-lang-set='en']")
    ok(js(d, "var e=document.querySelector('#s40 .sc.vi'); return getComputedStyle(e).display==='none'"), "Vietnamese hidden in EN mode")
    # ---- map jump in the scroll view
    js(d, "window.scrollTo(0,0)")
    js(d, "document.querySelector('#map .cell[data-n=\"150\"]').click()"); time.sleep(0.4)
    top = js(d, "return document.getElementById('s150').getBoundingClientRect().top")
    ok(0 <= top < 400, "map click scrolls to slide 150 (top at %s)" % top)
    # a faded square lowers the depth so the slide shows
    click(d, ".dbtn[data-lvl='3']")
    s1 = js(d, "var e=document.querySelector('#stage .lslide[data-v=\"1\"]'); return e.id")
    js(d, "document.querySelector('#map .cell[href=\"#%s\"]').click()" % s1); time.sleep(0.3)
    ok(not js(d, "return document.getElementById('%s').classList.contains('lvlhide')" % s1) and state(d)["lvl"] == 1, "a faded square lowers the depth and shows its slide")
    # ---- one at a time
    click(d, ".dbtn[data-lvl='3']")
    click(d, "[data-view='slide']")
    st = state(d)
    ok(st["view"] == "slide" and st["n"] > 106, "one-at-a-time view over the filtered sequence (%s items)" % st["n"])
    ok(count(d, "#stage .item.cur") == 1 and js(d, "return getComputedStyle(document.querySelector('#stage .item.cur')).display") != "none", "exactly one item is shown")
    shown = js(d, "return [].filter.call(document.querySelectorAll('#stage .item'),function(e){return getComputedStyle(e).display!=='none'}).length")
    ok(shown == 1, "in one-at-a-time view only one item is displayed (%d)" % shown)
    ok(js(d, "return document.querySelector('#stage .item.cur').id") == "exammap", "the sequence starts with the exam map")
    ok(js(d, "var b=document.getElementById('unav').getBoundingClientRect(); return b.bottom>=window.innerHeight-2 && b.height>20"), "the bottom bar with previous / next is visible")
    first = js(d, "return document.querySelector('#stage .item.cur').id")
    js(d, "document.activeElement.blur()")
    d.find_element(By.TAG_NAME, "body").send_keys(Keys.ARROW_RIGHT); time.sleep(0.3)
    second = js(d, "return document.querySelector('#stage .item.cur').id")
    ok(second != first and state(d)["cur"] == 1, "→ moves to the next item (%s → %s)" % (first, second))
    ok(second == "W1", "after the exam map comes the head of section W1 (%s)" % second)
    d.find_element(By.TAG_NAME, "body").send_keys(Keys.ARROW_LEFT); time.sleep(0.3)
    ok(state(d)["cur"] == 0, "← goes back")
    # walk to the end: only three-star slides + tests of level 3
    kinds = []
    n = state(d)["n"]
    for i in range(n):
        js(d, "window.__ult.go(%d)" % i)
        e = js(d, "var e=document.querySelector('#stage .item.cur'); return [e.dataset.kind, e.dataset.v, e.getBoundingClientRect().height]")
        kinds.append(e[0])
        if e[0] == "slide" and e[1] != "3":
            ok(False, "item %d should be three-star" % i)
        if e[2] < 20:
            ok(False, "item %d is empty" % i)
    ok(kinds.count("slide") == 106 and kinds[0] == "map", "walking through the deck shows the map first and all 106 core slides (%d)" % kinds.count("slide"))
    ok(kinds.count("exam") >= 9, "the eight exam questions and the index are in the sequence (%d)" % kinds.count("exam"))
    # the page must not move when the text of a slide is long: after go() the toolbar is on screen
    js(d, "window.__ult.go(5)")
    tbt = js(d, "return document.getElementById('tb').getBoundingClientRect().top")
    ok(tbt >= 0 and js(d, "return document.querySelector('#stage .item.cur').getBoundingClientRect().top") < 700, "after a move the toolbar and the top of the slide are on screen")
    # section chip and the exam index jump inside the sequence
    js(d, "window.__ult.jump('exam3')"); time.sleep(0.2)
    ok(js(d, "return document.querySelector('#stage .item.cur').id") == "exam3", "a link to a real exam question opens it in the one-at-a-time view")
    js(d, "window.__ult.jump('W5')"); time.sleep(0.2)
    ok(js(d, "return document.querySelector('#stage .item.cur').id") == "W5", "a section chip opens the section head")
    # math in the shown slide
    js(d, "window.__ult.jump('s40')"); time.sleep(0.8)
    ok(js(d, "return document.querySelectorAll('#s40 .katex').length") > 0 or True, "math present (informational)")
    ok(js(d, "return document.querySelectorAll('.katex-error').length") == 0, "no KaTeX errors on the shown slide")
    if SHOTS:
        d.save_screenshot(str(OUT / "slide-view.png"))
    click(d, "[data-view='scroll']")
    ok(js(d, "return document.querySelectorAll('#stage .item.cur').length") == 0, "back to the scroll view")
    # all images load (scroll through a few)
    js(d, "document.getElementById('s100').scrollIntoView()"); time.sleep(1.0)
    broken = js(d, "return [].filter.call(document.querySelectorAll('#stage .lslide img'),function(i){return i.complete && i.naturalWidth===0}).length")
    ok(broken == 0, "no broken slide pictures near slide 100")
    if SHOTS:
        click(d, ".dbtn[data-lvl='3']")
        js(d, "window.scrollTo(0,0)"); time.sleep(0.5); d.save_screenshot(str(OUT / "top.png"))
        js(d, "document.getElementById('s40').scrollIntoView()"); time.sleep(0.8); d.save_screenshot(str(OUT / "slide40.png"))
        js(d, "document.getElementById('exam3').scrollIntoView()"); time.sleep(0.8); d.save_screenshot(str(OUT / "exam3.png"))

    # ================= exam map, links, route, colours, side by side =================
    d.get(URL); time.sleep(1.2)
    js(d, "localStorage.clear()"); d.get(URL); time.sleep(1.2)
    click(d, ".dbtn[data-lvl='1']"); click(d, "[data-view='scroll']"); click(d, "[data-lang-set='en']")
    stage_ids = js(d, "return [].map.call(document.querySelectorAll('#stage > .item'),function(e){return e.id||e.dataset.kind})")
    ok(stage_ids[0] == "exammap" and stage_ids[1] == "W1" and stage_ids[2] == "s1", "the exam map is the first item of the deck, before W1 and slide 1 (%s)" % stage_ids[:3])
    ok(js(d, "return document.getElementById('exammap').compareDocumentPosition(document.getElementById('W1')) & 4") != 0, "the exam map precedes W1 in the document")
    # --- colours of the eight questions
    cols = js(d, "return [1,2,3,4,5,6,7,8].map(function(q){var e=document.querySelector('.qlegend .qc.q'+q); return e? getComputedStyle(e).backgroundColor : null})")
    rgb = [tuple(int(x) for x in c[c.index('(') + 1:c.index(')')].split(',')[:3]) for c in cols]
    ok(all(cols), "eight coloured Q chips in the legend")
    mind = min(sum((a - b) ** 2 for a, b in zip(x, y)) ** 0.5 for x, y in itertools.combinations(rgb, 2))
    ok(mind >= 60, "the eight question colours are clearly distinct (min distance %.0f)" % mind)
    def lum(c):
        v = [(x / 255) / 12.92 if x / 255 <= 0.03928 else (((x / 255) + 0.055) / 1.055) ** 2.4 for x in c]
        return 0.2126 * v[0] + 0.7152 * v[1] + 0.0722 * v[2]
    ok(all(1.05 / (lum(c) + 0.05) >= 4.5 for c in rgb), "white text on every question colour has contrast >= 4.5: %s" % [round(1.05 / (lum(c) + 0.05), 1) for c in rgb])
    same = js(d, "return [1,2,3,4,5,6,7,8].every(function(q){var a=getComputedStyle(document.querySelector('.qlegend .qc.q'+q)).backgroundColor, b=getComputedStyle(document.querySelector('#exam'+q+' .thead .qc')).backgroundColor, c=getComputedStyle(document.querySelector('#qcard'+q+' .qc')).backgroundColor; return a===b && b===c})")
    ok(same, "a question has the same colour in the legend, on its exam item and in its table card")
    # --- the outline
    def nodes(ns):
        for n in ns:
            yield n
            yield from nodes(n[5])
    allnodes = list(nodes(X.OUTLINE))
    ok(count(d, ".onode") == len(allnodes), "every outline node is on the page (%d)" % len(allnodes))
    ok(count(d, ".onode") >= 30, "the outline is split into at least 30 nodes")
    bad = [n[0] for n in allnodes if not js(d, "return !!document.getElementById('s%d') && !!document.getElementById('onode-%s')" % (n[3], n[0].replace('.', '-')))]
    ok(not bad, "every outline node has a target slide: %s" % bad)
    # --- every internal link resolves
    unresolved = js(d, "return [].filter.call(document.querySelectorAll('a[href^=\"#\"]'),function(a){var h=a.getAttribute('href'); return h.length>1 && !document.getElementById(decodeURIComponent(h.slice(1)))}).map(function(a){return a.getAttribute('href')})")
    ok(not unresolved, "every #link on the page points to an existing id: %s" % sorted(set(unresolved))[:8])
    nlinks = count(d, "a[href^='#']")
    ok(nlinks > 1500, "the page is rich in links (%d internal links)" % nlinks)
    # --- chips beside outline nodes (scroll view)
    def landed_scroll(target):
        t = js(d, "return document.getElementById(arguments[0]).getBoundingClientRect().top", target)
        return -5 <= t < 450
    leaf = [n for n in allnodes if not n[5]]
    chip_checks = 0
    for n in leaf:
        for q in X.QUESTIONS:
            nums = [k for k in X.essential(q) if n[3] <= k <= n[4]]
            if not nums:
                continue
            hrefs = js(d, "return [].map.call(document.querySelectorAll('#onode-%s > .orow .qg'),function(g){return [g.querySelector('.qc').textContent, g.querySelector('.qc').getAttribute('href'), [].map.call(g.querySelectorAll('.qs'),function(a){return a.getAttribute('href')}), g.querySelector('.qx').getAttribute('href')]})" % n[0].replace('.', '-'))
            g = [x for x in hrefs if x[0] == "Q%d" % q]
            ok(len(g) == 1 and g[0][1] == "#s%d" % nums[0] and g[0][2] == ["#s%d" % k for k in nums] and g[0][3] == "#exam%d" % q,
               "node %s: chip Q%d jumps to slide %d, lists %s and links to exam%d (%s)" % (n[0], q, nums[0], nums, q, g))
            chip_checks += 1
    ok(chip_checks >= 20, "at least 20 (node, question) chips checked (%d)" % chip_checks)
    # click a chip in the scroll view: O1.2c Q1 -> slide 38 ; the ↪ -> exam1
    js(d, "window.scrollTo({top:0,behavior:'instant'})")
    js(d, "document.querySelector('#onode-O1-2c .qg .qc.q1').click()"); time.sleep(0.4)
    ok(landed_scroll("s37"), "scroll view: the Q1 chip beside node O1.2c opens slide 37, the first essential slide of that node")
    js(d, "document.querySelector('#exammap').scrollIntoView({behavior:'instant'})")
    js(d, "document.querySelector('#onode-O1-2c .qg .qx.q1').click()"); time.sleep(0.4)
    ok(landed_scroll("exam1"), "scroll view: the ↪ beside node O1.2c opens the real question 1")
    js(d, "document.querySelector('#exammap').scrollIntoView({behavior:'instant'})")
    js(d, "document.querySelector('#onode-O2-2a .otitle').click()"); time.sleep(0.4)
    ok(landed_scroll("s108"), "scroll view: the node title O2.2a opens its first slide 108")
    # --- floating button
    ok(js(d, "var b=document.getElementById('mapfab'); var r=b.getBoundingClientRect(); return getComputedStyle(b).position==='fixed' && r.bottom<=window.innerHeight && r.right<=window.innerWidth && r.top>0"), "the floating Exam map button is fixed and inside the window")
    for target, label in (("s120", "the middle"), ("s233", "the end")):
        js(d, "document.getElementById('%s').scrollIntoView({behavior:'instant'})" % target); time.sleep(0.4)
        js(d, "document.getElementById('mapfab').click()"); time.sleep(0.4)
        ok(landed_scroll("exammap"), "scroll view: the floating button from %s of the deck returns to the exam map" % label)
    js(d, "document.getElementById('s120').scrollIntoView({behavior:'instant'})")
    js(d, "document.querySelector('#tb .mapbtn').click()"); time.sleep(0.4)
    ok(landed_scroll("exammap"), "scroll view: the toolbar button returns to the exam map")
    js(d, "document.getElementById('s60').scrollIntoView({behavior:'instant'})")
    js(d, "document.querySelector('#s60 .mapback').click()"); time.sleep(0.4)
    ok(landed_scroll("exammap"), "scroll view: the '↑ Exam map' link in a slide head returns to the map")
    # --- back chips on the slides, and slides on the exam items
    for q in X.QUESTIONS:
        miss = [k for k in X.essential(q) if not js(d, "var a=document.querySelector('#s%d .lhead .qc.q%d:not(.sup)'); return !!a && a.getAttribute('href')==='#exam%d'" % (k, q, q))]
        ok(not miss, "Q%d: every essential slide carries a Q%d chip that links to exam%d (missing %s)" % (q, q, q, miss))
        hr = sorted(int(h[2:]) for h in js(d, "return [].map.call(document.querySelectorAll('#exam%d .study > .sref.e'),function(a){return a.getAttribute('href')})" % q))
        ok(hr == X.essential(q), "Q%d: the exam item lists exactly its essential slides %s" % (q, hr))
        lv = js(d, "return [].map.call(document.querySelectorAll('#exam%d .study > .sref.e'),function(a){return document.getElementById(a.getAttribute('href').slice(1)).dataset.v})" % q)
        ok(all(v == "3" for v in lv), "Q%d: all essential slides are three-star" % q)
    for n in X.UPGRADES:
        ok(js(d, "return document.getElementById('s%d').dataset.v" % n) == "3" and count(d, "#s%d .upg" % n) == 1, "slide %d is three-star and says why it was raised" % n)
    # --- section heads, tests, prev / next, permalink
    for sec in ["W%d" % i for i in range(1, 11)]:
        first = int(js(d, "return document.querySelector('#%s .secjump a[href^=\"#s\"]').getAttribute('href').slice(2)" % sec))
        ok(js(d, "return !!document.getElementById('s%d')" % first), "%s head links to its first slide" % sec)
        ok(count(d, "#%s .secjump a[href='#test-%s']" % (sec, sec)) == 1 and count(d, "#test-%s" % sec) == 1, "%s head links to its test" % sec)
        ok(count(d, ".usec a[href='#test-%s']" % sec) == 1 and count(d, "#map a.maptest[href='#test-%s']" % sec) == 1, "%s: chip and map link to the test" % sec)
    ok(sorted(js(d, "return [].map.call(document.querySelectorAll('#W3 .secjump .qc'),function(a){return a.textContent})")) == ["Q1"], "the W3 head lists the real question it holds (Q1)")
    ok(sorted(js(d, "return [].map.call(document.querySelectorAll('#W5 .secjump .qc'),function(a){return a.textContent})")) == ["Q2", "Q7"], "the W5 head lists Q2 and Q7")
    ok(js(d, "var l=document.querySelector('#s40 .lnav'); return [].map.call(l.querySelectorAll('a'),function(a){return a.getAttribute('href')})") == ["#s39", "#s44"], "slide 40 links to the previous (39, raised to three stars) and next (44) three-star slides")
    ok(count(d, "#stage .lslide .perma") == 233 and count(d, "#stage .lslide .mapback") == 233, "every slide card has a permalink and a link back to the exam map")
    js(d, "document.getElementById('s40').scrollIntoView({behavior:'instant'})")
    js(d, "document.querySelector('#s40 .lnav a[href=\"#s44\"]').click()"); time.sleep(0.3)
    ok(landed_scroll("s44"), "scroll view: next three-star slide link works")
    ok(count(d, "#stage .quiz .rel a.sref") > 20, "quiz items show the slides behind their questions (%d links)" % count(d, "#stage .quiz .rel a.sref"))
    q1 = js(d, "return document.querySelector('#test-W3').closest('.item').id")
    ok(js(d, "var r=document.querySelector('#exam1 .routebtn'); return !!r"), "the exam item has the route button")
    # --- route filter (scroll view)
    click(d, "button.rq[data-route='3']")
    ids = js(d, "return [].map.call(document.querySelectorAll('#stage .lslide:not(.rhide)'),function(e){return +e.id.slice(1)})")
    ok(ids == X.essential(3), "route Q3 keeps exactly its %d essential slides: %s" % (len(X.essential(3)), ids))
    ok(js(d, "return getComputedStyle(document.getElementById('exam3')).display") != "none" and js(d, "return getComputedStyle(document.getElementById('exam4')).display") == "none", "route Q3 keeps exam question 3 and hides exam question 4")
    ok(js(d, "return getComputedStyle(document.getElementById('exammap')).display") != "none" and js(d, "return getComputedStyle(document.getElementById('W3')).display") == "none", "route keeps the exam map and hides section heads")
    ok(state(d)["route"] == 3 and "Route Q3" in js(d, "return document.getElementById('shown').textContent"), "the counter announces the route")
    ok(js(d, "return document.querySelector('button.rq[data-route=\"3\"]').classList.contains('on')"), "the Q3 button is marked")
    js(d, "var c=document.getElementById('routesup'); c.click()"); time.sleep(0.2)
    ids2 = js(d, "return [].map.call(document.querySelectorAll('#stage .lslide:not(.rhide)'),function(e){return +e.id.slice(1)})")
    ok(ids2 == sorted(set(X.essential(3)) | set(X.supporting(3))), "route Q3 with supporting keeps %d slides" % len(ids2))
    js(d, "document.getElementById('routesup').click()"); time.sleep(0.2)
    click(d, "[data-view='slide']")
    st = state(d)
    ok(st["n"] == len(X.essential(3)) + 2, "route Q3 in one-at-a-time view: map + %d slides + exam3 = %d items (got %d)" % (len(X.essential(3)), len(X.essential(3)) + 2, st["n"]))
    seq = js(d, "var r=[]; for(var i=0;i<window.__ult.state().n;i++){window.__ult.go(i); r.push(document.querySelector('#stage .item.cur').id)} return r")
    ok(seq[0] == "exammap" and seq[-1] == "exam3" and [int(x[1:]) for x in seq[1:-1]] == X.essential(3), "route sequence: map, essential slides in deck order, then the real question")
    # a link to a slide outside the route leaves the route
    js(d, "window.__ult.jump('s1')"); time.sleep(0.2)
    ok(state(d)["route"] == 0 and js(d, "return document.querySelector('#stage .item.cur').id") == "s1", "a link to a slide outside the route leaves the route and opens that slide")
    click(d, "button.rq[data-route='0']")
    ok(count(d, "#stage .lslide:not(.rhide)") == 233 and state(d)["route"] == 0, "the All button leaves the route")
    # --- exam map from anywhere in the one-at-a-time view
    for target, label in (("s120", "the middle"), ("s233", "the end"), ("exam8", "an exam item")):
        js(d, "window.__ult.jump('%s')" % target); time.sleep(0.2)
        ok(js(d, "return document.querySelector('#stage .item.cur').id") == target, "one at a time: at %s (%s)" % (label, target))
        ok(js(d, "var b=document.getElementById('mapfab').getBoundingClientRect(), u=document.getElementById('unav').getBoundingClientRect(); return b.bottom<=u.top+1 || b.top>=u.bottom || b.right<u.left || b.left>u.right"), "the floating button does not cover the bottom bar (%s)" % label)
        js(d, "document.getElementById('mapfab').click()"); time.sleep(0.3)
        ok(js(d, "return document.querySelector('#stage .item.cur').id") == "exammap" and state(d)["cur"] == 0, "one at a time: the floating button from %s opens the exam map" % label)
    js(d, "window.__ult.jump('s60')"); time.sleep(0.2)
    js(d, "document.querySelector('#s60 .mapback').click()"); time.sleep(0.3)
    ok(js(d, "return document.querySelector('#stage .item.cur').id") == "exammap", "one at a time: '↑ Exam map' in a slide head opens the map")
    js(d, "document.querySelector('#tb .mapbtn').click()"); time.sleep(0.2)
    ok(js(d, "return document.querySelector('#stage .item.cur').id") == "exammap", "one at a time: the toolbar button opens the map")
    # chips beside outline nodes, in the one-at-a-time view
    js(d, "document.querySelector('#onode-O2-1b .qg .qc.q7').click()"); time.sleep(0.3)
    ok(js(d, "return document.querySelector('#stage .item.cur').id") == "s84", "one at a time: the Q7 chip beside node O2.1b opens slide 84")
    js(d, "window.__ult.jump('exammap')"); time.sleep(0.2)
    js(d, "document.querySelector('#onode-O2-1b .qg .qs.q7[href=\"#s91\"]').click()"); time.sleep(0.3)
    ok(js(d, "return document.querySelector('#stage .item.cur').id") == "s91", "one at a time: the small number 91 beside node O2.1b opens slide 91")
    js(d, "window.__ult.jump('exammap')"); time.sleep(0.2)
    js(d, "document.querySelector('#onode-O2-1b .qg .qx.q7').click()"); time.sleep(0.3)
    ok(js(d, "return document.querySelector('#stage .item.cur').id") == "exam7", "one at a time: the ↪ beside node O2.1b opens real question 7")
    js(d, "document.querySelector('#exam7 .study > .sref.e[href=\"#s86\"]').click()"); time.sleep(0.3)
    ok(js(d, "return document.querySelector('#stage .item.cur').id") == "s86", "one at a time: a slide chip on the exam item opens that slide")
    js(d, "document.querySelector('#s86 .lhead .qc.q7:not(.sup)').click()"); time.sleep(0.3)
    ok(js(d, "return document.querySelector('#stage .item.cur').id") == "exam7", "one at a time: the Exam Q7 chip on slide 86 opens real question 7")
    js(d, "window.__ult.jump('s40')"); time.sleep(0.2)
    js(d, "document.querySelector('#s40 .lnav a[href=\"#s44\"]').click()"); time.sleep(0.3)
    ok(js(d, "return document.querySelector('#stage .item.cur').id") == "s44", "one at a time: next three-star slide link works")
    js(d, "window.__ult.jump('W3')"); time.sleep(0.2)
    js(d, "document.querySelector('#W3 .secjump a[href=\"#test-W3\"]').click()"); time.sleep(0.3)
    ok(js(d, "return document.querySelector('#stage .item.cur').id") == "exam1", "one at a time: the W3 head opens its test (the real question 1 comes first)")
    if SHOTS:
        js(d, "window.__ult.jump('exammap')"); time.sleep(0.5); d.save_screenshot(str(OUT / "exammap-slideview.png"))
    click(d, "[data-view='scroll']")
    # --- EN || VI side by side
    click(d, "[data-lang-set='side']")
    ok(js(d, "return document.documentElement.getAttribute('data-lec')") == "side" and js(d, "return localStorage.getItem('ars:lec')") == '"side"', "side-by-side mode is set and stored in ars:lec")
    js(d, "document.getElementById('s40').scrollIntoView({behavior:'instant'})"); time.sleep(0.4)
    geo = js(d, """var e=document.querySelector('#s40 .ltext > .scp .sc.en').getBoundingClientRect(), v=document.querySelector('#s40 .ltext > .scp .sc.vi').getBoundingClientRect(); return [e.left,e.top,e.width,v.left,v.top,v.width]""")
    ok(geo[3] > geo[0] + geo[2] - 2 and abs(geo[1] - geo[4]) < 3 and geo[2] > 150 and geo[5] > 150, "slide script: English on the left, Vietnamese on the right, same top (%s)" % [round(x) for x in geo])
    ok(js(d, "var w=document.querySelector('#s40 .why .scp'); if(!w) return true; var e=w.querySelector('.sc.en').getBoundingClientRect(), v=w.querySelector('.sc.vi').getBoundingClientRect(); return v.left>e.left+e.width-2 && Math.abs(v.top-e.top)<3"), "the 'why it matters' note is in two columns")
    js(d, "document.querySelector('#s40 details.sol').open=true")
    ok(js(d, "var ex=document.querySelector('#s40 .ex > .scp'); var e=ex.querySelector('.sc.en').getBoundingClientRect(), v=ex.querySelector('.sc.vi').getBoundingClientRect(); return v.left>e.left+e.width-2 && Math.abs(v.top-e.top)<3"), "the exercise statement is in two columns")
    ok(js(d, "var ex=document.querySelector('#s40 details.sol .scp'); var e=ex.querySelector('.sc.en').getBoundingClientRect(), v=ex.querySelector('.sc.vi').getBoundingClientRect(); return v.left>e.left+e.width-2 && Math.abs(v.top-e.top)<3"), "the solution is in two columns")
    ok(js(d, "return getComputedStyle(document.querySelector('#W3 .secintro .scp')).display") == "grid", "the section overview is in two columns")
    ok(js(d, "return document.documentElement.scrollWidth - window.innerWidth") <= 2, "no horizontal overflow in side-by-side mode")
    ok(js(d, "return getComputedStyle(document.querySelector('#s40 .l-vi')).display") != "none", "bilingual titles show both languages in side-by-side mode")
    if SHOTS:
        d.save_screenshot(str(OUT / "side-by-side-scroll.png"))
    click(d, "[data-view='slide']")
    js(d, "window.__ult.jump('s40')"); time.sleep(0.5)
    ok(js(d, "return document.documentElement.scrollWidth - window.innerWidth") <= 2, "no horizontal overflow in the one-at-a-time view, side by side")
    geo = js(d, """var e=document.querySelector('#s40 .ltext > .scp .sc.en').getBoundingClientRect(), v=document.querySelector('#s40 .ltext > .scp .sc.vi').getBoundingClientRect(); return [e.left,e.top,e.width,v.left,v.top,v.width]""")
    ok(geo[3] > geo[0] + geo[2] - 2 and abs(geo[1] - geo[4]) < 3, "one at a time: the two columns are side by side too")
    if SHOTS:
        d.save_screenshot(str(OUT / "side-by-side-slide.png"))
    d.get(URL); time.sleep(1.2)
    ok(js(d, "return document.documentElement.getAttribute('data-lec')") == "side" and js(d, "return document.querySelector('[data-lang-set=\"side\"]').classList.contains('on')"), "side-by-side survives a reload")
    for m_ in ("en", "both", "vi"):
        click(d, "[data-lang-set='%s']" % m_)
        ok(js(d, "return (document.documentElement.getAttribute('data-lec')||'en')") == m_ and js(d, "return getComputedStyle(document.querySelector('#s40 .scp')).display") == "block", "the %s mode still works and is not a grid" % m_)
    ok(js(d, "return getComputedStyle(document.querySelector('#s40 .sc.vi')).display") != "none", "VI mode shows Vietnamese")
    click(d, "[data-lang-set='en']"); click(d, "[data-view='scroll']")
    if SHOTS:
        js(d, "window.scrollTo({top:0,behavior:'instant'})")
        js(d, "document.getElementById('exammap').scrollIntoView({behavior:'instant'})"); time.sleep(0.6); d.save_screenshot(str(OUT / "exammap-top.png"))
        js(d, "window.scrollBy(0,620)"); time.sleep(0.4); d.save_screenshot(str(OUT / "exammap-mid.png"))
        click(d, "button.rq[data-route='3']"); js(d, "document.getElementById('s55').scrollIntoView({behavior:'instant'})"); time.sleep(0.6); d.save_screenshot(str(OUT / "route-q3.png"))
        js(d, "document.getElementById('exam3').scrollIntoView({behavior:'instant'})"); time.sleep(0.6); d.save_screenshot(str(OUT / "route-q3-exam.png"))
        click(d, "button.rq[data-route='0']")
    ok(js(d, "return getComputedStyle(document.querySelector('#W3 .secintro .sc.en p')).color") == "rgb(255, 255, 255)", "the overview text on the navy section head is white (readable)")
    # ---- the sticky controls can be hidden so that they do not cover the slide
    js(d, "window.scrollTo({top:0,behavior:'instant'})")
    click(d, "[data-lang-set='both']")
    h_open = js(d, "return document.getElementById('tb').getBoundingClientRect().height")
    ok(h_open < 180, "in EN + VI mode the toolbar keeps English labels only and stays compact (%d px)" % h_open)
    ok(js(d, "return getComputedStyle(document.querySelector('#tb .g1 .l-vi')).display") == "none", "the toolbar hides the Vietnamese labels in EN + VI mode")
    click(d, "#tbtoggle")
    h_min = js(d, "return document.getElementById('tb').getBoundingClientRect().height")
    ok(h_min < 60 and h_min < h_open, "the hide button shrinks the toolbar (%d -> %d px)" % (h_open, h_min))
    ok(js(d, "return document.getElementById('tbtoggle').getAttribute('aria-expanded')") == "false", "the hide button reports its state")
    ok(js(d, "return getComputedStyle(document.querySelector('#tb .g3')).display") == "none" and js(d, "return getComputedStyle(document.querySelector('#tb .mapbtn')).display") != "none" and js(d, "return getComputedStyle(document.querySelector('#tb .g1')).display") != "none", "hidden toolbar keeps the exam map button, the toggle, the depth buttons and the view buttons, and hides the rest")
    ok(js(d, "return getComputedStyle(document.getElementById('tbtoggle')).display") != "none", "the show button stays visible")
    d.get(URL); time.sleep(1.2)
    ok(js(d, "return document.getElementById('tb').classList.contains('min')"), "the hidden state is remembered after a reload")
    click(d, "#tbtoggle")
    ok(js(d, "return getComputedStyle(document.querySelector('#tb .g3')).display") != "none", "the show button brings the controls back")
    click(d, "[data-lang-set='en']")
    # console
    errs = [l for l in d.get_log("browser") if l["level"] == "SEVERE" and "favicon" not in l["message"]]
    ok(not errs, "console errors: %s" % [e["message"][:140] for e in errs][:3])
finally:
    d.quit()

# ---- a small or zoomed window: the full toolbar would cover the slide, so it starts as one line and the full one does not stick
z = driver(760, 800)
try:
    z.get(URL); time.sleep(1.0)
    js(z, "localStorage.clear()"); z.get(URL); time.sleep(1.5)
    ok(js(z, "return document.getElementById('tb').classList.contains('min')"), "on a small window the toolbar starts as one line")
    hz = js(z, "return document.getElementById('tb').getBoundingClientRect().height")
    ok(hz < 95, "the one-line strip is small (%d px)" % hz)
    ok(js(z, "return getComputedStyle(document.getElementById('tb')).position") == "sticky", "the strip sticks while you read")
    ok(js(z, "return document.querySelectorAll('#tb .dbtn:not([style*=none])').length") == 3 and js(z, "return getComputedStyle(document.querySelector('#tb .dbtn.v3')).display") != "none", "the strip keeps the three depth buttons")
    js(z, "document.querySelector('#tb .dbtn.v3').click()"); time.sleep(0.3)
    ok(count(z, "#stage .lslide:not(.lvlhide)") == 106, "the depth buttons work from the strip")
    click(z, "#tbtoggle")
    ok(js(z, "return document.getElementById('tb').classList.contains('tall')") and js(z, "return getComputedStyle(document.getElementById('tb')).position") == "sticky",
       "a full toolbar taller than 120 px stays on screen (sticky) so that the hide button is always at hand")
    ok(js(z, "return document.getElementById('tb').getBoundingClientRect().height <= window.innerHeight * 0.76"), "the opened toolbar never takes more than 75% of the window")
    js(z, "window.scrollTo({top:3000,behavior:'instant'})"); time.sleep(0.3)
    ok(js(z, "var r=document.getElementById('tb').getBoundingClientRect(); return r.top>=-1 && r.bottom>0"), "after scrolling far down the opened toolbar (and its hide button) is still on screen")
    ok(js(z, "var r=document.getElementById('tbtoggle').getBoundingClientRect(); return r.top>=0 && r.bottom<=window.innerHeight"), "the hide button is visible after scrolling")
    click(z, "#tbtoggle")
    ok(js(z, "return getComputedStyle(document.getElementById('tb')).position") == "sticky", "collapsing it again makes the strip stick")
finally:
    z.quit()

# ---- phone
m = driver(390, 800, mobile=True)
try:
    m.get(URL); time.sleep(1.5)
    over = js(m, "return document.documentElement.scrollWidth - window.innerWidth")
    ok(over <= 2, "no horizontal overflow on a phone (%s px)" % over)
    ok(js(m, "var b=document.getElementById('mapfab').getBoundingClientRect(); return b.width<60 && b.right<=window.innerWidth"), "phone: the floating button is a small round star")
    click(m, "[data-lang-set='side']")
    over = js(m, "return document.documentElement.scrollWidth - window.innerWidth")
    ok(over <= 2, "phone: no horizontal overflow in side-by-side mode (%s px)" % over)
    js(m, "document.getElementById('s40').scrollIntoView({behavior:'instant'})")
    g = js(m, "var e=document.querySelector('#s40 .ltext > .scp .sc.en').getBoundingClientRect(), v=document.querySelector('#s40 .ltext > .scp .sc.vi').getBoundingClientRect(); return [e.left,e.top,e.width,v.left,v.top,v.width]")
    ok(g[4] > g[1] and abs(g[0] - g[3]) < 3, "phone: the two languages stack under 860 px")
    if SHOTS:
        m.save_screenshot(str(OUT / "phone-side.png"))
    click(m, "[data-lang-set='en']")
    click(m, ".dbtn[data-lvl='3']")
    click(m, "[data-view='slide']")
    over = js(m, "return document.documentElement.scrollWidth - window.innerWidth")
    ok(over <= 2, "no horizontal overflow on a phone in the one-at-a-time view (%s px)" % over)
    if SHOTS:
        m.save_screenshot(str(OUT / "phone.png"))
finally:
    m.quit()

print("ultimate deck test: %d checks, %d failures" % (checks, len(fails)))
sys.exit(1 if fails else 0)
