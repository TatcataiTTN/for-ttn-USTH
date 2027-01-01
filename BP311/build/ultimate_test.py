#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Headless Selenium test of ultimate/index.html. Expected numbers come from the data, never typed.
Starts its own web server on a free port.

    python3 build/ultimate.py --strict && python3 build/ultimate_test.py
    python3 build/ultimate_test.py --root DIR --shots OUTDIR
"""
import argparse
import collections
import functools
import http.server
import os
import re
import sys
import threading
import time

from selenium import webdriver
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import question_map as QM  # noqa: E402
import ultimate as U  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument('--root', default=str(U.ROOT))
ap.add_argument('--shots')
ARGS = ap.parse_args()
ROOT = os.path.abspath(ARGS.root)

data = U.load(ROOT)
up, kept, todo = QM.raises(data['levels'], data['bank'], data['sole'])
levels = dict(data['levels'])
for lec, n, *_ in up:
    levels[(lec, n)] = 3
tot = collections.Counter(levels.values())
TOTAL = len(levels)
CUM = {3: tot[3], 2: tot[3] + tot[2], 1: TOTAL}
def _order():
    out = ['qmap']
    bank = data['bank'] if 'data' in globals() else U.load(__import__('pathlib').Path(ROOT))['bank']
    topics = U.QM.build_map(bank, U.PAGES)[0]
    for lec, n in U.PAGES.items():
        out.append(lec)
        after = {}
        for g in topics[lec]:
            cited = list(g['essential']) + list(g['supporting'])
            after.setdefault(max(cited) if cited else n, []).append('test-' + U.anchor(lec, g['slug']))
        for i in range(1, n + 1):
            out += ['%s-s%d' % (lec, i)] + after.get(i, [])
    return out
ORDER = _order()
NQ = len(data['bank']['mcq']) + len(data['bank']['essay']) - len(data['problems'])

fails, checks = [], 0


def ok(c, m):
    global checks
    checks += 1
    if not c:
        fails.append(m)
        print('  FAIL:', m)


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(Quiet, directory=ROOT))
threading.Thread(target=srv.serve_forever, daemon=True).start()
URL = 'http://127.0.0.1:%d/ultimate/index.html' % srv.server_address[1]

opts = webdriver.ChromeOptions()
opts.add_argument('--headless=new')
opts.set_capability('goog:loggingPrefs', {'browser': 'ALL'})
d = webdriver.Chrome(options=opts)


def js(code, *a):
    return d.execute_script(code, *a)


def count(sel):
    return js('return document.querySelectorAll(arguments[0]).length', sel)


def click(sel):
    js('document.querySelector(arguments[0]).click()', sel)
    time.sleep(0.2)


def size(w, h):
    # real viewport, also below Chrome's minimum window width
    d.execute_cdp_cmd('Emulation.setDeviceMetricsOverride', {'width': w, 'height': h, 'deviceScaleFactor': 1, 'mobile': w < 500})


def load(hash_=''):
    d.get('about:blank')
    d.get(URL + hash_)
    time.sleep(1.2)


def rect(sel):
    return js('var r=document.querySelector(arguments[0]).getBoundingClientRect();return [r.left,r.top,r.right,r.bottom,r.width,r.height]', sel)


def key(k):
    ActionChains(d).send_keys(k).perform()
    time.sleep(0.15)


def cur_id():
    return js("var e=document.querySelector('#stage > .item.cur');return e&&e.id")


def landed(i, what):
    top, bar = rect('#' + i)[1], rect('#tb')
    under = bar[3] if bar[1] <= 1 else 0
    ok(under - 1 <= top < 420, '%s: #%s lands below the toolbar (top %d, toolbar bottom %d)' % (what, i, top, under))


def shot(name):
    if ARGS.shots:
        os.makedirs(ARGS.shots, exist_ok=True)
        d.save_screenshot(os.path.join(ARGS.shots, name + '.png'))


try:
    html = open(os.path.join(ROOT, 'ultimate', 'index.html'), encoding='utf-8').read()
    ok(not re.search(r'/Users/|for-ttn-USTH-work|[\w.]+@[\w-]+\.(?:com|edu|vn|org)\b|_data\.py|bank_parts', html),
       'no local path, e-mail or internal file name in the page')
    ok(not re.search(r'(?:href|src)="/', html), 'relative links only')

    size(1440, 900)
    load()
    js('localStorage.clear()')
    load()

    # content and order
    ids = js("return [].map.call(document.querySelectorAll('#stage > .item'),function(e){return e.id})")
    ok(ids == ORDER, 'question map first, then every lecture head and slide in order (%d items, expected %d)' % (len(ids), len(ORDER)))
    ok(count('#stage .lslide .lpic img') == TOTAL == count('#map .cell'), 'every slide has a picture and a map square')
    srcs = js("return [].map.call(document.querySelectorAll('.lpic img'),function(e){return e.getAttribute('src')})")
    ok(all(os.path.isfile(os.path.join(ROOT, 'ultimate', s)) for s in srcs), 'every picture file exists')
    ok(count('#qmap .qitem') == NQ, 'every usable bank question is in the map exactly once (%d, expected %d)' % (count('#qmap .qitem'), NQ))
    ok(count('#stage .lslide .ex') == sum(len(U.exercises(s)) for ss in data['slides'].values() for _, s in ss), 'all slide exercises')
    ok(js("var a=[].map.call(document.querySelectorAll('[id]'),function(e){return e.id});return a.length===new Set(a).size"), 'no duplicated id')
    bad = js("return [].filter.call(document.querySelectorAll('a[href^=\"#\"]'),function(a){var h=a.getAttribute('href').slice(1);return !h||!document.getElementById(h)}).length")
    ok(bad == 0, 'every #link resolves (%d broken)' % bad)

    # star raises
    ok(all(count('#%s-s%d[data-v="3"]' % (l, n)) == 1 and count('#%s-s%d .tag.raised' % (l, n)) == 1 for l, n, *_ in up), 'every raised slide is three stars and marked')
    ok(count('.uplog tr') == (len(up) + 1 if up else 0), 'one log row per raised slide (%d)' % len(up))
    ok(not todo, 'every candidate slide was reviewed (%s)' % todo)
    ok(count('.keptlog tr') == (len(kept) + 1 if kept else 0), 'one log row per candidate kept (%d)' % len(kept))
    ok(all(levels[(l, n)] < 3 for l, n, *_ in kept), 'kept candidates keep their level')

    # depth filter
    for v in (3, 2, 1):
        click('.dbtn[data-lvl="%d"]' % v)
        ok(count('#stage .lslide:not(.lvlhide)') == CUM[v], '%d stars shows %d slides' % (v, CUM[v]))
        ok(js("return document.querySelector('.dbtn[data-lvl=\"%d\"] .dn').textContent" % v) == str(CUM[v]), 'button %d carries the count from data' % v)
        ok(count('#map .cell.off') == TOTAL - CUM[v], 'map fades the hidden slides at %d stars' % v)
    click('.dbtn[data-lvl="3"]')
    load()
    ok(count('#stage .lslide:not(.lvlhide)') == CUM[3], 'depth is remembered after reload')
    hidden = [k for k in sorted(levels) if levels[k] < 3]
    if hidden:
        i = '%s-s%d' % hidden[0]
        click('#map .cell[href="#%s"]' % i)
        ok(js('return window.__ult.state().lvl') == levels[hidden[0]], 'a faded square lowers the depth')
        landed(i, 'faded square')
    click('.dbtn[data-lvl="1"]')

    load()
    y0 = js('return window.pageYOffset')
    time.sleep(0.6)
    ok(js('return window.pageYOffset') == y0 == 0, 'the page does not scroll by itself')
    shot('map-desktop')

    # jumps in scroll view
    for i in ('L1-s40', 'L2-s10', 'L2', 'qmap'):
        js('window.__ult.jump(arguments[0])', i)
        time.sleep(0.4)
        landed(i, 'jump')
    click('#map .cell[href="#L1-s60"]')
    landed('L1-s60', 'map square')
    shot('scroll-slide')
    click('#L1-s60 .mapback')
    landed('qmap', 'back link')
    for g_id in js("return [].map.call(document.querySelectorAll('#qmap .qtopic'),function(e){return e.id}).slice(0,1)"):
        js('window.__ult.jump(arguments[0])', g_id)
        time.sleep(0.2)
        landed(g_id, 'topic link')

    # toolbar: one line when folded, never on top of a slide, at three window sizes
    for w, h in ((1440, 900), (760, 700), (390, 760)):
        size(w, h)
        js('localStorage.clear()')
        load()
        if not count('#tb.min'):
            ok(rect('#tb')[5] <= min(120, h * 0.2) + 1, '%d: the open sticky toolbar is small (%d px)' % (w, rect('#tb')[5]))
            click('#tbtoggle')
        ok(rect('#tb')[5] < 48, '%d: folded toolbar is one line (%d px)' % (w, rect('#tb')[5]))
        ys = js("return [].filter.call(document.querySelectorAll('#tb button,#tb a'),function(e){return e.offsetParent}).map(function(e){var r=e.getBoundingClientRect();return r.top+r.height/2})")
        ok(max(ys) - min(ys) < 8, '%d: all folded controls share one row' % w)
        ok(js("var t=document.getElementById('tb');return t.scrollWidth-t.clientWidth") <= 1, '%d: every folded control is visible without sideways scrolling' % w)
        js("window.__ult.jump('L1-s50')")
        time.sleep(0.3)
        landed('L1-s50', '%d folded jump' % w)
        ok(rect('#L1-s50 .lpic')[1] >= rect('#tb')[3] - 1, '%d: the slide picture is clear of the toolbar' % w)
        ok(js('return document.documentElement.scrollWidth-window.innerWidth') <= 1, '%d: no horizontal overflow' % w)
        shot('folded-%d' % w)
        y = js('return window.pageYOffset')
        click('#tbtoggle')
        t = rect('#tb')
        ok(js("return getComputedStyle(document.getElementById('tb')).position") != 'sticky' or t[5] <= min(120, h * 0.2) + 1,
           '%d: an open toolbar that is tall does not stick over slides' % w)
        ok(t[1] >= -1 and t[3] <= h, '%d: the opened toolbar is on screen (top %d, bottom %d)' % (w, t[1], t[3]))
        if js("return getComputedStyle(document.getElementById('tb')).position") == 'sticky':
            ok(rect('#L1-s50')[1] >= t[3] - 1, '%d: opening the toolbar does not cover the slide (%d under %d)' % (w, rect('#L1-s50')[1], t[3]))
        shot('open-%d' % w)
        click('#tbtoggle')
        time.sleep(0.2)
        ok(abs(js('return window.pageYOffset') - y) <= 2, '%d: folding returns to the same place' % w)
        load()
        ok(count('#tb.min') == 1, '%d: folded state is remembered' % w)

    # one slide at a time
    size(1440, 900)
    js('localStorage.clear()')
    load()
    click('[data-view="slide"]')
    ok(cur_id() == 'qmap', 'one-slide view starts on the question map')
    js('document.activeElement.blur()')
    key(Keys.ARROW_RIGHT)
    ok(cur_id() == 'L1', 'right arrow goes forward')
    key(Keys.ARROW_RIGHT)
    ok(cur_id() == 'L1-s1', 'right arrow reaches the first slide')
    key(Keys.ARROW_LEFT)
    ok(cur_id() == 'L1', 'left arrow goes back')
    ok(js("return [].filter.call(document.querySelectorAll('#stage > .item'),function(e){return e.offsetParent}).length") == 1, 'exactly one item on screen')
    key(Keys.END)
    ok(cur_id() == ORDER[-1], 'End reaches the last item')
    for i in ('L1-s80', 'L1-s8', 'L2-s31'):
        js('window.__ult.jump(arguments[0])', i)
        time.sleep(0.5)
        img, bar, nav = rect('#%s .lpic img' % i), rect('#tb'), rect('#unav')
        ok(img[1] >= bar[3] - 1 and img[3] <= nav[1] + 1, '%s: the whole picture is between toolbar and bottom bar (%d-%d in %d-%d)' % (i, img[1], img[3], bar[3], nav[1]))
    shot('one-slide')
    click('.dbtn[data-lvl="3"]')
    seen = js("var u=window.__ult,o=[];for(var i=0;i<u.state().n;i++){u.go(i);o.push(document.querySelector('#stage>.item.cur').id)}return o")
    ok(seen == [x for x in ORDER if x.startswith('test-') or '-s' not in x or levels[(x.split('-s')[0], int(x.split('-s')[1]))] == 3], 'at three stars the arrows walk exactly the core slides, in order')
    click('.dbtn[data-lvl="1"]')
    load()
    ok(count('body.ult-slide') == 1, 'the view is remembered')
    click('[data-view="scroll"]')

    # topic tests, answer reset, topic route
    tests = [x for x in ORDER if x.startswith('test-')]
    ok(count('#stage .tq') == len(data['bank']['mcq']), 'every multiple-choice question is in exactly one topic test')
    t = tests[0]
    js("window.__ult.jump(arguments[0]); document.querySelector('#'+arguments[0]+' .testbox').open=true", t)
    time.sleep(0.3)
    right = js("return document.querySelector('#'+arguments[0]+' .tq').getAttribute('data-c')", t)
    js("document.getElementById(arguments[0]).querySelectorAll('.tq .opt')[+arguments[1]].click()", t, right)
    ok(count('#%s .tq[data-done="ok"]' % t) == 1 and '1 correct' in js("return document.querySelector('#'+arguments[0]+' .tscore').textContent", t), 'a right answer is marked and counted')
    load()
    ok(count('#%s .tq[data-done="ok"]' % t) == 1, 'the answer is remembered')
    js("document.getElementById('ureset').click()")
    ok(count('#stage .tq[data-done]') == 0, 'reset forgets every answer')
    key_ = t[len('test-'):]
    js("var k=arguments[0]; [].slice.call(document.querySelectorAll('#qmap .rbtn')).filter(function(b){return b.getAttribute('data-route')===k})[0].click()", key_)
    n_vis = js("return [].filter.call(document.querySelectorAll('#stage .lslide'),function(e){return e.offsetParent}).length")
    n_all = js("var k=arguments[0];return [].filter.call(document.querySelectorAll('#stage .lslide'),function(e){return e.getAttribute('data-r').split(' ').indexOf(k)>=0}).length", key_)
    ok(0 < n_vis == n_all < TOTAL, 'a topic route keeps only the slides of that topic (%d)' % n_vis)
    js("document.getElementById('uroute').click()")
    ok(count('#stage .rhide') == 0, 'show all slides leaves the route')

    # language modes
    js("window.__ult.jump('L1-s4')")
    time.sleep(0.3)
    shown = "return [].map.call(document.querySelectorAll('#L1-s4 .lgrid .ltext>.scp:first-child>.sc'),function(e){return e.offsetParent!==null})"
    for mode, want in (('en', [True, False]), ('vi', [False, True]), ('both', [True, True]), ('side', [True, True])):
        click('#tb [data-lang-set="%s"]' % mode)
        ok(js(shown) == want, 'language %s shows %s (got %s)' % (mode, want, js(shown)))
    if count('#L1-s4 .ltext>.scp'):
        en, vi = rect('#L1-s4 .ltext>.scp>.sc.en'), rect('#L1-s4 .ltext>.scp>.sc.vi')
        ok(vi[0] >= en[2] - 1 and abs(en[1] - vi[1]) < 3, 'EN || VI are two columns')
    ok(js('return document.documentElement.scrollWidth-window.innerWidth') <= 1, 'EN || VI: no horizontal overflow')
    shot('side-by-side')
    load()
    ok(js("return document.documentElement.getAttribute('data-lec')") == 'side', 'language is remembered')
    ok(js("return localStorage.getItem('bp311:lec')") == '"side"', 'language key shared with the lecture pages')
    click('#tb [data-lang-set="en"]')

    click('#usolall')
    ok(js("return [].every.call(document.querySelectorAll('#stage details.sol'),function(x){return x.open})"), 'All answers opens every answer')
    js("var e=document.querySelector('#qmap .qitem'); if(e) window.__ult.jump(e.id)")
    time.sleep(0.3)
    shot('map-question')
    click('#usolall')

    # every colour theme: text on the deck's own surfaces stays readable
    css = open(os.path.join(ROOT, '_shared', 'usth_theme.css'), encoding='utf-8').read()
    themes = [''] + sorted(set(re.findall(r'\[data-theme=([a-z]+)\]', css)))
    contrast = '''function lum(c){var m=c.match(/[\\d.]+/g).slice(0,3).map(function(v){v=v/255;return v<=0.03928?v/12.92:Math.pow((v+0.055)/1.055,2.4)});return 0.2126*m[0]+0.7152*m[1]+0.0722*m[2]}
    function bg(e){for(;e;e=e.parentElement){var c=getComputedStyle(e).backgroundColor;if(c!=='rgba(0, 0, 0, 0)')return c}return 'rgb(255,255,255)'}
    return ['.sechead h2','.sechead .secstat','.sechead .secjump a','.utb button.on','.utb button:not(.on)','.mapbtn','.unav button','.howto summary'].map(function(s){var e=document.querySelector(s);var a=lum(getComputedStyle(e).color),b=lum(bg(e));return [s,(Math.max(a,b)+0.05)/(Math.min(a,b)+0.05)]})'''
    for t in themes:
        js("if(arguments[0])document.documentElement.setAttribute('data-theme',arguments[0]);else document.documentElement.removeAttribute('data-theme')", t)
        low = [(s, round(r, 2)) for s, r in js(contrast) if r < 4.5]
        ok(not low, 'theme %s: low contrast %s' % (t or 'default', low))
        if t in ('dark', 'sepia'):
            js("window.__ult.jump('L2')")
            time.sleep(0.3)
            shot('theme-' + t)
    js("document.documentElement.removeAttribute('data-theme')")

    size(1440, 900)
    load('#L2-s20')
    time.sleep(1.5)
    landed('L2-s20', 'deep link')

    errs = [e['message'][:200] for e in d.get_log('browser') if e['level'] == 'SEVERE' and 'favicon' not in e['message']]
    ok(not errs, 'console errors: %s' % errs[:3])
finally:
    d.quit()
    srv.shutdown()

print('ultimate deck test: %d checks, %d failures%s' % (checks, len(fails), ' (data incomplete: %s)' % data['missing'] if data['missing'] else ''))
sys.exit(1 if fails else 0)
