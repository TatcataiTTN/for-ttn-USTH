# -*- coding: utf-8 -*-
"""Selenium test of the Ultimate deck: python3 -u tests/ultimate_test.py <base_url_with_trailing_slash>"""
import sys, time
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
BASE = sys.argv[1] if len(sys.argv) > 1 else 'http://localhost:8791/'
o = Options(); o.add_argument('--headless=new'); o.add_argument('--window-size=1400,1000'); o.set_capability('goog:loggingPrefs', {'browser': 'ALL'})
d = webdriver.Chrome(options=o); n = bad = 0
def ck(name, ok, info=''):
    global n, bad; n += 1
    if not ok: bad += 1; print('FAIL', name, info)
js = d.execute_script
d.get(BASE + 'walk/ultimate.html'); time.sleep(4)
S = js("return document.querySelectorAll('#stage .lslide').length")
ck('212 slide cards', S == 212, S)
ck('unique ids', js("var ids={};var dup=0;[].forEach.call(document.querySelectorAll('[id]'),function(e){if(ids[e.id])dup++;ids[e.id]=1});return dup") == 0)
ck('minimap cells', js("return document.querySelectorAll('#map .cell').length") == 212)
ck('katex rendered', js("return [].filter.call(document.querySelectorAll('.kx'),function(e){return !e.querySelector('.katex')}).length") == 0)
ck('katex errors', js("return document.querySelectorAll('.katex-error').length") == 0)
ck('solutions open by default', js("return document.querySelectorAll('#stage .lslide details.sol:not([open])').length") == 0)
ck('question map first', js("return document.querySelector('#stage > .item').id") == 'qmap')
ck('question tiers shown', js("return document.querySelectorAll('#qmap .tag.tier1').length") > 5)
def shown(): return js("return document.querySelectorAll('#stage .lslide:not(.lvlhide)').length")
d.find_element(By.CSS_SELECTOR, '.dbtn[data-lvl="3"]').click(); time.sleep(.4)
ck('depth core', shown() == 112, shown())
d.find_element(By.CSS_SELECTOR, '.dbtn[data-lvl="2"]').click(); time.sleep(.4)
ck('depth important', shown() == 189, shown())
d.find_element(By.CSS_SELECTOR, '.dbtn[data-lvl="1"]').click(); time.sleep(.4)
ck('depth everything', shown() == 212, shown())
d.find_element(By.CSS_SELECTOR, '[data-view="slide"]').click(); time.sleep(.6)
ck('one slide: one visible item', js("return [].filter.call(document.querySelectorAll('#stage > .item'),function(e){return e.offsetParent!==null}).length") == 1)
d.find_element(By.TAG_NAME, 'body').send_keys(Keys.ARROW_RIGHT); time.sleep(.4)
ck('arrow key moves', js("return window.__ult.state().cur") == 1, js("return window.__ult.state().cur"))
js("window.__ult.jump('mo3-s33')"); time.sleep(.5)
ck('jump to a slide', js("return document.querySelector('#mo3-s33').classList.contains('cur')"))
d.find_element(By.CSS_SELECTOR, '[data-view="scroll"]').click(); time.sleep(.4)
ck('scroll view shows all', js("return document.body.classList.contains('ult-slide')") is False)
d.find_element(By.CSS_SELECTOR, '[data-lang-set="en"]').click(); time.sleep(.3)
ck('EN only', js("return getComputedStyle(document.querySelector('#mo3-s33 .sc.vi')).display") == 'none')
d.find_element(By.CSS_SELECTOR, '[data-lang-set="both"]').click(); d.find_element(By.ID, 'splitbtn').click(); time.sleep(.3)
ck('side by side', js("var s=document.querySelector('#mo3-s33 .ltext');var a=s.querySelector('.sc.en').getBoundingClientRect(),b=s.querySelector('.sc.vi').getBoundingClientRect();return a.left<b.left&&Math.abs(a.top-b.top)<40"))
d.find_element(By.ID, 'splitbtn').click()
d.find_element(By.ID, 'usolall').click(); time.sleep(.3)
ck('all answers close', js("return document.querySelectorAll('#stage .lslide details.sol[open]').length") == 0)
d.find_element(By.ID, 'tbtoggle').click(); time.sleep(.3)
ck('toolbar folds', js("return document.getElementById('tb').classList.contains('min')"))
errs = [l for l in d.get_log('browser') if l['level'] == 'SEVERE' and 'favicon' not in l['message']]
ck('console clean', not errs, errs[:1])
ck('no horizontal overflow', js("return document.documentElement.scrollWidth<=window.innerWidth+2"))
d.set_window_size(390, 900); d.get(BASE + 'walk/ultimate.html'); time.sleep(3)
ck('phone overflow', js("return document.documentElement.scrollWidth<=window.innerWidth+2"), js("return document.documentElement.scrollWidth"))
print('ultimate_test.py: %d checks, %d FAIL' % (n, bad)); d.quit(); sys.exit(1 if bad else 0)
