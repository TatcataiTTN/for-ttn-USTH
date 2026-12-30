#!/usr/bin/env python3
"""One-off Selenium sanity check for lectures/L1-map.html and the new EN||VI 'side' language
mode on L1.html. Run against http://localhost:8743 (python3 -m http.server 8743 from the
site root). Not part of the permanent test suite -- a scratch check for this feature."""
import time
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By

opts = Options()
opts.add_argument("--headless=new")
opts.add_argument("--window-size=1400,1000")
driver = webdriver.Chrome(options=opts)
try:
    # --- L1-map.html ---
    driver.get("http://localhost:8743/lectures/L1-map.html")
    time.sleep(1.2)
    logs = [l for l in driver.get_log("browser") if l["level"] == "SEVERE" and "favicon" not in l["message"]]
    print("map page console SEVERE:", len(logs))
    for l in logs[:5]:
        print("  ", l["message"][:200])
    cards = driver.find_elements(By.CSS_SELECTOR, ".cards a.mod-card")
    print("outline cards:", len(cards))
    exboxes = driver.find_elements(By.CSS_SELECTOR, "div.ex")
    print("question boxes on map page:", len(exboxes), "(expect 60 = 53 mcq + 7 essay)")
    chips = driver.find_elements(By.CSS_SELECTOR, "a.modchip")
    print("slide-badge/source chips:", len(chips))
    # click first essential-slide badge, confirm it navigates (href resolves) -- just check href
    bad_hrefs = [c.get_attribute("href") for c in chips if not c.get_attribute("href")]
    print("chips with empty href:", len(bad_hrefs))

    # --- L1.html reverse-link chip + EN||VI side mode ---
    driver.get("http://localhost:8743/lectures/L1.html")
    time.sleep(1.0)
    qmap_links = driver.find_elements(By.CSS_SELECTOR, "a[href*='L1-map.html']")
    print("L1.html links pointing at L1-map.html (TOC + 38 slide chips + ... ):", len(qmap_links))

    side_btn = driver.find_element(By.CSS_SELECTOR, "button[data-lang-set='side']")
    side_btn.click()
    time.sleep(0.4)
    html_el = driver.find_element(By.TAG_NAME, "html")
    print("data-lec after clicking side:", html_el.get_attribute("data-lec"))
    scp = driver.find_elements(By.CSS_SELECTOR, ".scp")
    print(".scp wrapped pairs found:", len(scp))
    # layout check: in a pair, .sc.en and .sc.vi should sit side by side (different x, same-ish y)
    if scp:
        en = scp[0].find_element(By.CSS_SELECTOR, ".sc.en")
        vi = scp[0].find_element(By.CSS_SELECTOR, ".sc.vi")
        en_box, vi_box = en.rect, vi.rect
        print("first pair EN box:", en_box, "VI box:", vi_box)
        print("side-by-side (VI.x > EN.x, similar y):", vi_box["x"] > en_box["x"] + 50,
              abs(vi_box["y"] - en_box["y"]) < 30)
    # mobile width check: no horizontal overflow
    driver.set_window_size(390, 844)
    time.sleep(0.4)
    overflow = driver.execute_script("return document.documentElement.scrollWidth - document.documentElement.clientWidth")
    print("mobile (390px) horizontal overflow px (expect ~0):", overflow)

    # reload check: does 'side' persist?
    driver.set_window_size(1400, 1000)
    driver.get("http://localhost:8743/lectures/L1.html")
    time.sleep(0.8)
    print("data-lec after reload (expect side, was broken before the gis:lec/rsa:lec key fix):",
          driver.find_element(By.TAG_NAME, "html").get_attribute("data-lec"))
finally:
    driver.quit()
print("DONE")
