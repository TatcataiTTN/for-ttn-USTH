#!/usr/bin/env python3
"""Headless Selenium sanity check for lectures/L6.html and lectures/index.html: no console
errors, every image loads, KaTeX doesn't error (none of this deck's narration uses $...$ math --
consistent with L1-L5's own convention of HTML entities/sub/sup instead of KaTeX -- so this just
confirms the loaded library causes no errors), the .ex blocks render correctly in EN+VI mode (one
per slide, not duplicated), and the lightbox + language toggle work. Run against a local
http.server (http://localhost:8743)."""
import time
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By

opts = Options()
opts.add_argument("--headless=new")
opts.add_argument("--window-size=1400,1000")
driver = webdriver.Chrome(options=opts)
try:
    # --- lectures/index.html: check the new L6 card is present and links correctly ---
    driver.get("http://localhost:8743/lectures/index.html")
    time.sleep(1.0)
    logs = driver.get_log("browser")
    severe = [l for l in logs if l["level"] == "SEVERE" and "favicon" not in l["message"]]
    print(f"[index] console SEVERE entries (excl favicon): {len(severe)}")
    for l in severe[:10]:
        print("  ", l["message"][:200])
    cards = driver.find_elements(By.CSS_SELECTOR, "a.mod-card")
    print(f"[index] mod-card count: {len(cards)} (expected 6)")
    l6_card = driver.find_elements(By.CSS_SELECTOR, "a.mod-card[href='L6.html']")
    print(f"[index] L6 card present: {len(l6_card) == 1}")

    # --- lectures/L6.html ---
    driver.get("http://localhost:8743/lectures/L6.html")
    time.sleep(1.5)

    logs = driver.get_log("browser")
    severe = [l for l in logs if l["level"] == "SEVERE" and "favicon" not in l["message"]]
    print(f"[L6] console SEVERE entries (excl favicon): {len(severe)}")
    for l in severe[:10]:
        print("  ", l["message"][:200])

    driver.execute_script(
        "document.querySelectorAll('img[loading=lazy]').forEach(i=>i.loading='eager')")
    time.sleep(1.5)
    imgs = driver.find_elements(By.CSS_SELECTOR, "img")
    bad = driver.execute_script(
        "return [...document.querySelectorAll('img')].filter(i=>i.naturalWidth===0).map(i=>i.src)")
    print(f"[L6] images total={len(imgs)} broken={len(bad)}")
    if bad:
        print("  broken:", bad[:10])

    n_slides = len(driver.find_elements(By.CSS_SELECTOR, "section.lslide"))
    print(f"[L6] lslide sections found: {n_slides} (expected 18)")

    n_ex = len(driver.find_elements(By.CSS_SELECTOR, "div.ex"))
    print(f"[L6] .ex blocks found: {n_ex} (expected 11)")

    # KaTeX: confirm auto-render ran without throwing (no $...$ math in this deck's narration,
    # so this only checks the library itself loaded cleanly -- it does, since it's part of the
    # SEVERE-console-error count above).
    katex_loaded = driver.execute_script("return typeof window.renderMathInElement === 'function'")
    print(f"[L6] KaTeX auto-render function loaded: {katex_loaded}")

    # switch to EN+VI and check slide 9 (one of the hidden-content/thin-text-layer slides) has
    # exactly one .ex block, with both EN and VI solution text present
    btn = driver.find_element(By.CSS_SELECTOR, "button[data-lang-set='both']")
    btn.click()
    time.sleep(0.3)
    s9 = driver.find_element(By.ID, "s9")
    ex_in_s9 = s9.find_elements(By.CSS_SELECTOR, "div.ex")
    print(f"[L6] slide 9: .ex count = {len(ex_in_s9)} (expected 1)")
    details = s9.find_elements(By.CSS_SELECTOR, "details.sol")
    print(f"[L6] slide 9: details.sol count = {len(details)} (expected 2 -- EN + VI, same "
          f"stacked-both-languages pattern as L1/L5)")
    driver.execute_script("arguments[0].forEach(d=>d.open=true)", details)
    time.sleep(0.2)
    visible_sc = driver.execute_script(
        "var ex=document.querySelector('#s9 div.ex'); "
        "return [...ex.querySelectorAll('.sc')].map(e=>({cls:e.className, visible: !!e.offsetParent, "
        "text: e.textContent.slice(0,40)}))")
    for row in visible_sc:
        print("  ", row)

    # also check slide 8 (Exercise #1, a multi-question .ex block) renders as exactly one block
    s8 = driver.find_element(By.ID, "s8")
    ex_in_s8 = s8.find_elements(By.CSS_SELECTOR, "div.ex")
    print(f"[L6] slide 8 (Exercise #1): .ex count = {len(ex_in_s8)} (expected 1)")

    # lightbox check on slide 6 (one of the hidden-equation slides)
    pic = driver.find_element(By.CSS_SELECTOR, "#s6 a.lpic")
    driver.execute_script("arguments[0].scrollIntoView({block:'center'})", pic)
    time.sleep(0.2)
    driver.execute_script(
        "var r=arguments[0].getBoundingClientRect();"
        "arguments[0].dispatchEvent(new MouseEvent('click',{bubbles:true,cancelable:true,"
        "clientX:r.x+r.width/2, clientY:r.y+r.height/2, button:0}))", pic)
    time.sleep(0.4)
    lbx = driver.find_elements(By.CSS_SELECTOR, ".lbx:not([hidden])")
    print(f"[L6] lightbox open: {len(lbx) == 1}")
    if lbx:
        img = driver.find_element(By.CSS_SELECTOR, ".lbx-img")
        print("[L6] lightbox image src:", img.get_attribute("src"))
        driver.find_element(By.TAG_NAME, "body").send_keys("\ue00c")  # Escape
    time.sleep(0.2)

    # TOC count
    toc_links = driver.find_elements(By.CSS_SELECTOR, ".tocgrid a")
    print(f"[L6] TOC entries: {len(toc_links)} (expected 18)")

    print("DONE")
finally:
    driver.quit()
