# -*- coding: utf-8 -*-
"""Screenshots of walkthrough cards for visual review: python3 tests/walk_shot.py <base_url> <page> <slide numbers...>  (images go to course2/walkshots/)"""
import sys, time, os
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
base, page = sys.argv[1], sys.argv[2]; slides = sys.argv[3:]
o = Options(); o.add_argument('--headless=new'); o.add_argument('--window-size=1400,1100')
d = webdriver.Chrome(options=o)
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'course2', 'walkshots'); os.makedirs(out, exist_ok=True)
d.get(base + 'walk/%s.html' % page); time.sleep(2.5)
if not slides:
    d.save_screenshot(os.path.join(out, '%s_top.png' % page))
for s in slides:
    el = d.find_element(By.ID, 's' + s)
    for det in el.find_elements(By.CSS_SELECTOR, 'details.sol'): d.execute_script('arguments[0].setAttribute("open","")', det)
    d.execute_script('arguments[0].scrollIntoView({block:"start"})', el); time.sleep(1.2)
    h = d.execute_script('return arguments[0].getBoundingClientRect().height', el)
    d.set_window_size(1400, int(min(h + 160, 3000))); time.sleep(0.8)
    d.execute_script('arguments[0].scrollIntoView({block:"start"})', el); time.sleep(0.8)
    el.screenshot(os.path.join(out, '%s_s%s.png' % (page, s))); d.set_window_size(1400, 1100)
d.quit()
