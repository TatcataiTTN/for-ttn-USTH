# -*- coding: utf-8 -*-
"""Selenium test of the podcast page: python3 -u tests/podcast_test.py [base_url]   (without argument: a local server WITH Range support on site/ is started).
Range support matters: plain http.server breaks seeking in audio."""
import sys, os, time, json, threading, re, http.server, socketserver
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = sys.argv[1] if len(sys.argv) > 1 else None
srv = None
if not BASE:
    site = os.path.join(ROOT, 'site')
    class H(http.server.SimpleHTTPRequestHandler):
        def __init__(s, *a, **k): super().__init__(*a, directory=site, **k)
        def log_message(s, *a): pass
        def send_head(s):
            rng = s.headers.get('Range'); p = s.translate_path(s.path)
            if not rng or not os.path.isfile(p): return super().send_head()
            m = re.match(r'bytes=(\d*)-(\d*)', rng); size = os.path.getsize(p); a = int(m.group(1) or 0); b = int(m.group(2)) if m.group(2) else size - 1; b = min(b, size - 1)
            f = open(p, 'rb'); f.seek(a); s.send_response(206); s.send_header('Content-Type', s.guess_type(p)); s.send_header('Accept-Ranges', 'bytes')
            s.send_header('Content-Range', 'bytes %d-%d/%d' % (a, b, size)); s.send_header('Content-Length', str(b - a + 1)); s.end_headers(); s._left = b - a + 1; return f
        def copyfile(s, src, dst):
            n = getattr(s, '_left', None)
            if n is None: return super().copyfile(src, dst)
            while n > 0:
                d = src.read(min(65536, n))
                if not d: break
                dst.write(d); n -= len(d)
    socketserver.TCPServer.allow_reuse_address = True
    srv = socketserver.ThreadingTCPServer(('127.0.0.1', 8793), H); threading.Thread(target=srv.serve_forever, daemon=True).start(); BASE = 'http://127.0.0.1:8793/'
o = Options(); o.add_argument('--headless=new'); o.add_argument('--window-size=1400,1000'); o.add_argument('--autoplay-policy=no-user-gesture-required'); o.set_capability('goog:loggingPrefs', {'browser': 'ALL'})
d = webdriver.Chrome(options=o); js = d.execute_script; n = bad = 0
def ck(name, ok, info=''):
    global n, bad; n += 1
    if not ok: bad += 1; print('FAIL', name, info)
d.get(BASE + 'podcast/index.html'); time.sleep(3)
ck('page ready', js("return document.getElementById('pod').dataset.ready") == '1')
parts = json.load(open(os.path.join(ROOT, 'site', 'podcast', 'data', 'parts.json')))['parts']; bank = json.load(open(os.path.join(ROOT, 'site', 'podcast', 'data', 'bank.json')))
ck('parts in select', len(d.find_elements(By.CSS_SELECTOR, '.pd-sel option')) == len(parts), len(parts))
placed = [q for p in parts for s in p['sessions'] for q in s['quiz']] + [q for p in parts for q in p['essays']]
ck('every placed question exists once', len(placed) == len(set(placed)) and all(q in bank for q in placed))
ck('slide picture', js("return document.querySelector('.pd-img').naturalWidth") > 100)
ck('script lines', len(d.find_elements(By.CSS_SELECTOR, '.pd-line')) > 30)
js("document.getElementById('pd-play').scrollIntoView({block:'center'})"); d.find_element(By.ID, 'pd-play').click(); time.sleep(3.5)
st = js("return window.__pod.state()")
ck('plays', (not st['paused']) and st['t'] > 1.5, st)
js("document.getElementById('pd-play').click()"); time.sleep(.3)
ck('pauses', js("return window.__pod.state().paused"))
# seek to slide 3 of the first part and check the picture and the active line
tim = json.load(open(os.path.join(ROOT, 'site', 'podcast', 'data', '%s-en.json' % parts[0]['lid'])))
c3 = tim['cues'][2]
js("window.__pod.audio.currentTime=arguments[0]", c3['t'] + .5); time.sleep(1.2)
ck('picture follows the voice', js("return window.__pod.state().slide") == c3['n'], js("return window.__pod.state()"))
ck('active line', len(d.find_elements(By.CSS_SELECTOR, '.pd-line.on')) == 1)
# language switch keeps the slide
js("window.__pod.setLang('vi')"); time.sleep(2.5)
ck('language switch keeps slide', js("return window.__pod.state().slide") == c3['n'] and js("return window.__pod.state().lang") == 'vi', js("return window.__pod.state()"))
# checkpoint: first session of the part that has a quiz
s = next((x for x in parts[0]['sessions'] if x['quiz']), None)
if s:
    e = s['t']['vi'][1]
    js("window.__pod.audio.currentTime=arguments[0]", max(0, e - 3)); time.sleep(.5); js("window.__pod.audio.play()"); time.sleep(6)
    ck('checkpoint opens at the end of the session', js("return !document.querySelector('.pd-modal').hidden"))
    ck('audio paused at the checkpoint', js("return window.__pod.audio.paused"))
    qs = d.find_elements(By.CSS_SELECTOR, '.pd-modal .pd-q')
    ck('questions of the session', len(qs) == len(s['quiz']), (len(qs), len(s['quiz'])))
    js("arguments[0].click()", qs[0].find_elements(By.CSS_SELECTOR, '.pd-opt')[0]); time.sleep(.3)
    ck('feedback shown', 'Correct' in qs[0].find_element(By.CSS_SELECTOR, '.pd-fb').text or 'answer is' in qs[0].find_element(By.CSS_SELECTOR, '.pd-fb').text)
    js("[].forEach.call(document.querySelectorAll('.pd-modal .pd-q'),function(q){if(!q.dataset.done)q.querySelector('.pd-opt').click()})"); time.sleep(.3)
    js("document.querySelector('.pd-go').click()"); time.sleep(1.5)
    ck('continue resumes', js("return document.querySelector('.pd-modal').hidden") and not js("return window.__pod.audio.paused"))
# sessions tab and next session
js("document.querySelectorAll('.pd-tabs button')[1].click()"); time.sleep(.3)
ck('sessions listed', len(d.find_elements(By.CSS_SELECTOR, '.pd-sess')) == len(parts[0]['sessions']))
# last session of the last part ends with the written practice
js("window.__pod.goPart(arguments[0],0,false)", 1); time.sleep(2.5)
js("var a=window.__pod.audio;a.currentTime=a.duration-2;"); time.sleep(.3); js("window.__pod.audio.play()"); time.sleep(5)
ck('end of a part opens the last checkpoint', js("return !document.querySelector('.pd-modal').hidden"))
errs = [l for l in d.get_log('browser') if l['level'] == 'SEVERE' and 'favicon' not in l['message']]
ck('console clean', not errs, errs[:2])
d.set_window_size(390, 900); d.get(BASE + 'podcast/index.html'); time.sleep(3)
ck('phone overflow', js("return document.documentElement.scrollWidth<=window.innerWidth+2"), js("return document.documentElement.scrollWidth"))
print('podcast_test.py: %d checks, %d FAIL' % (n, bad)); d.quit(); sys.exit(1 if bad else 0)
