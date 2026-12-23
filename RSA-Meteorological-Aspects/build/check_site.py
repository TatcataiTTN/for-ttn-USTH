#!/usr/bin/env python3
"""Site-wide smoke test: for every page, load it headless, check console SEVERE errors and
broken images (after forcing lazy->eager). Run against http://localhost:8743."""
import time
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

PAGES = [
    "index.html", "lectures/index.html", "lectures/L1.html", "lectures/L2.html", "lectures/L3.html",
    "quiz.html", "written.html", "sources.html",
    "practice/index.html", "practice/L1-01-skewt-hanoi-wyoming/index.html",
    "practice/L2-02-himawari-vis-ir/index.html", "practice/L2-03-image-enhancement/index.html",
]

opts = Options()
opts.add_argument("--headless=new")
opts.add_argument("--window-size=1400,1000")
driver = webdriver.Chrome(options=opts)
ok = True
try:
    for page in PAGES:
        url = f"http://localhost:8743/{page}"
        driver.get(url)
        time.sleep(1.0)
        driver.execute_script("document.querySelectorAll('img[loading=lazy]').forEach(i=>i.loading='eager')")
        time.sleep(1.2)
        logs = driver.get_log("browser")
        severe = [l for l in logs if l["level"] == "SEVERE" and "favicon" not in l["message"]]
        bad_imgs = driver.execute_script(
            "return [...document.querySelectorAll('img')].filter(i=>i.naturalWidth===0).map(i=>i.src)")
        status = "OK" if not severe and not bad_imgs else "FAIL"
        if severe or bad_imgs:
            ok = False
        print(f"[{status}] {page}: {len(severe)} severe console errors, {len(bad_imgs)} broken images")
        for l in severe[:3]:
            print("    console:", l["message"][:160])
        for b in bad_imgs[:3]:
            print("    broken img:", b)
finally:
    driver.quit()
print()
print("ALL OK" if ok else "SOME PAGES FAILED")
