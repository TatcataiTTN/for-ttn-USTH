# -*- coding: utf-8 -*-
"""Selenium test of the lecture walkthrough (local server or the real URL): python3 -u tests/walk_test.py <base_url_with_trailing_slash>
Counts come from data/walk_stats.json written by the build."""
import sys, time, json, urllib.request
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
BASE = sys.argv[1] if len(sys.argv) > 1 else 'http://localhost:8765/'
ST = json.load(urllib.request.urlopen(BASE + 'data/walk_stats.json'))
o = Options(); o.add_argument('--headless=new'); o.add_argument('--window-size=1400,1000'); o.set_capability('goog:loggingPrefs', {'browser': 'ALL'})
d = webdriver.Chrome(options=o)
n = bad = 0
def ck(name, ok, info=''):
    global n, bad; n += 1
    if not ok: bad += 1; print('FAIL', name, info)
def logs(): return [l for l in d.get_log('browser') if l['level'] == 'SEVERE' and 'favicon' not in l['message']]
def js(s, *a): return d.execute_script(s, *a)
for lid, c in ST['lectures'].items():
    d.get(BASE + 'walk/%s.html' % lid); time.sleep(1.8)
    ck('slides ' + lid, len(d.find_elements(By.CSS_SELECTOR, 'section.lslide')) == c['slides'], len(d.find_elements(By.CSS_SELECTOR, 'section.lslide')))
    ck('exercises ' + lid, len(d.find_elements(By.CSS_SELECTOR, '.lslide .ex')) == c['exercises'])
    ck('eq blocks ' + lid, len(d.find_elements(By.CSS_SELECTOR, '.lslide .eqbig')) == c['eq_blocks'])
    ck('checked tags ' + lid, len(d.find_elements(By.CSS_SELECTOR, '.lslide .tag.okt')) == c['checked'])
    ck('katex errors ' + lid, js("return document.querySelectorAll('.katex-error').length") == 0)
    ck('raw $ ' + lid, '$' not in js("return document.querySelector('main').innerText"))
    ck('kx rendered ' + lid, js("return [].filter.call(document.querySelectorAll('.kx'),function(e){return !e.querySelector('.katex')}).length") == 0)
    js("[].forEach.call(document.images,function(i){i.loading='eager'})"); time.sleep(1.2)
    ck('every slide shows its picture ' + lid, len(d.find_elements(By.CSS_SELECTOR, '.lslide a.lpic img')) == c['slides'] and not d.find_elements(By.CSS_SELECTOR, '.lpic.nopic'), len(d.find_elements(By.CSS_SELECTOR, '.lslide a.lpic img')))
    ck('slide credit ' + lid, len(d.find_elements(By.CSS_SELECTOR, '.lslide .lpic .cred')) == c['slides'])
    ck('images ' + lid, js("return [].filter.call(document.images,function(i){return i.complete&&i.naturalWidth===0}).length") == 0)
    ck('console ' + lid, not logs(), logs()[:1])
    ck('overflow ' + lid, js("return document.documentElement.scrollWidth<=window.innerWidth+2"))
# pages with all exercises and all formulas
d.get(BASE + 'walk/exercises.html'); time.sleep(1.5)
ck('all exercises', len(d.find_elements(By.CSS_SELECTOR, '.ex')) == ST['exercises'], len(d.find_elements(By.CSS_SELECTOR, '.ex')))
d.get(BASE + 'walk/formulas.html'); time.sleep(2)
ck('formulas page', len(d.find_elements(By.CSS_SELECTOR, '.eqbig')) >= 20)
ck('formulas console', not logs(), logs()[:1])
# behaviour on one lecture
d.get(BASE + 'walk/lt1.html'); time.sleep(1.8)
def vis(sel): return [e for e in d.find_elements(By.CSS_SELECTOR, sel) if e.is_displayed()]
d.find_element(By.CSS_SELECTOR, '[data-lang-set=en]').click(); time.sleep(.3)
ck('EN only', not vis('.lslide .sc.vi') and vis('.lslide .sc.en'))
d.find_element(By.CSS_SELECTOR, '[data-lang-set=vi]').click(); time.sleep(.3)
ck('VI only', not vis('.lslide .sc.en') and vis('.lslide .sc.vi'))
d.find_element(By.CSS_SELECTOR, '[data-lang-set=both]').click(); time.sleep(.3)
d.find_element(By.ID, 'splitbtn').click(); time.sleep(.4)
r = js("var s=document.querySelector('#s7 .ltext');var a=s.querySelector('.sc.en').getBoundingClientRect(),b=s.querySelector('.sc.vi').getBoundingClientRect();return [a.left,a.top,b.left,b.top]")
ck('side by side', r[0] < r[2] and abs(r[1] - r[3]) < 40, r)
d.find_element(By.ID, 'orderbtn').click(); time.sleep(.4)
r = js("var s=document.querySelector('#s7 .ltext');var a=s.querySelector('.sc.en').getBoundingClientRect(),b=s.querySelector('.sc.vi').getBoundingClientRect();return [a.left,b.left]")
ck('Vietnamese first', r[1] < r[0], r)
d.find_element(By.ID, 'splitbtn').click(); time.sleep(.3)
r = js("var s=document.querySelector('#s7 .ltext');var a=s.querySelector('.sc.en').getBoundingClientRect(),b=s.querySelector('.sc.vi').getBoundingClientRect();return [a.top,b.top]")
ck('stacked, VI above EN', r[1] < r[0], r)
d.find_element(By.ID, 'orderbtn').click(); time.sleep(.3)
ck('solutions open by default', js("return document.querySelectorAll('.lslide details.sol:not([open])').length") == 0)
d.find_element(By.ID, 'solall').click(); time.sleep(.3)
ck('close all solutions', js("return document.querySelectorAll('.lslide details.sol[open]').length") == 0)
d.find_element(By.ID, 'solall').click(); time.sleep(.3)
ck('open all solutions', js("return document.querySelectorAll('details.sol[open]').length") == js("return document.querySelectorAll('details.sol').length"))
pics = d.find_elements(By.CSS_SELECTOR, 'a.lpic')
if pics:
    js('arguments[0].click()', pics[0]); time.sleep(.6)
    ck('lightbox open', len(vis('.lbx')) == 1)
    d.switch_to.active_element.send_keys(Keys.ARROW_RIGHT); time.sleep(.4)
    ck('lightbox next', js("return document.querySelector('.lbx-cnt').textContent").startswith('2 /'))
    d.switch_to.active_element.send_keys(Keys.ESCAPE); time.sleep(.4)
    ck('lightbox closed', len(vis('.lbx')) == 0)
else:
    print('no slide pictures on this site (public build): lightbox not tested')
# phone width
d.set_window_size(390, 900); d.get(BASE + 'walk/rs4.html'); time.sleep(2)
ck('phone overflow', js("return document.documentElement.scrollWidth<=window.innerWidth+2"), js("return document.documentElement.scrollWidth"))
# hub
d.set_window_size(1400, 1000); d.get(BASE + 'lecture-slides.html'); time.sleep(1.5)
ck('hub cards', len(d.find_elements(By.CSS_SELECTOR, 'a.wcard')) == len(ST['lectures']))
print('walk_test.py: %d checks, %d FAIL' % (n, bad)); d.quit(); sys.exit(1 if bad else 0)
