#!/usr/bin/env python3
"""Headless Selenium sanity check for lectures/L1.html: no console errors, every image loads,
the exercise fix (one .ex per slide, not duplicated) actually renders correctly in EN+VI mode,
and the lightbox opens. Run against a local http.server (http://localhost:8743)."""
import time
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By

opts = Options()
opts.add_argument("--headless=new")
opts.add_argument("--window-size=1400,1000")
driver = webdriver.Chrome(options=opts)
try:
    driver.get("http://localhost:8743/lectures/L1.html")
    time.sleep(1.5)

    logs = driver.get_log("browser")
    severe = [l for l in logs if l["level"] == "SEVERE" and "favicon" not in l["message"]]
    print(f"console SEVERE entries (excl favicon): {len(severe)}")
    for l in severe[:10]:
        print("  ", l["message"][:200])

    # loading=lazy defers offscreen images -- force eager before judging naturalWidth (see
    # references/22-lecture-walkthrough-standard.md pitfalls: lazy images look "broken" to a
    # test that doesn't scroll through the whole page first).
    driver.execute_script(
        "document.querySelectorAll('img[loading=lazy]').forEach(i=>i.loading='eager')")
    time.sleep(1.5)
    imgs = driver.find_elements(By.CSS_SELECTOR, "img")
    bad = driver.execute_script(
        "return [...document.querySelectorAll('img')].filter(i=>i.naturalWidth===0).map(i=>i.src)")
    print(f"images total={len(imgs)} broken={len(bad)}")
    if bad:
        print("  broken:", bad[:5])

    n_ex = len(driver.find_elements(By.CSS_SELECTOR, "div.ex"))
    print(f".ex blocks found: {n_ex} (expected 19 -- 16 original + 3 added on slides 53/54/55 "
          f"when the real-case claims were cross-checked against news/NOAA data)")

    # switch to EN+VI and check slide 6's exercise appears exactly once, with both EN and VI text
    btn = driver.find_element(By.CSS_SELECTOR, "button[data-lang-set='both']")
    btn.click()
    time.sleep(0.3)
    s6 = driver.find_element(By.ID, "s6")
    ex_in_s6 = s6.find_elements(By.CSS_SELECTOR, "div.ex")
    print(f"slide 6: .ex count = {len(ex_in_s6)} (expected 1 -- was 2 before the fix)")
    details = s6.find_elements(By.CSS_SELECTOR, "details.sol")
    print(f"slide 6: details.sol count = {len(details)} (expected 2 in EN+VI mode: one inside "
          f".sc.en, one inside .sc.vi -- same stacked-both-languages pattern the rest of the "
          f"page already uses, not a duplication of the SAME language's content)")
    # open both solutions via JS (avoids a flaky real click on an element the floating langfab
    # button briefly overlaps at this scroll position) and check each is independently visible
    driver.execute_script("arguments[0].forEach(d=>d.open=true)", details)
    time.sleep(0.2)
    visible_sc = driver.execute_script(
        "var ex=document.querySelector('#s6 div.ex'); "
        "return [...ex.querySelectorAll('.sc')].map(e=>({cls:e.className, visible: !!e.offsetParent, "
        "text: e.textContent.slice(0,40)}))")
    for row in visible_sc:
        print("  ", row)

    # lightbox check
    pic = driver.find_element(By.CSS_SELECTOR, "#s6 a.lpic")
    driver.execute_script("arguments[0].scrollIntoView({block:'center'})", pic)
    time.sleep(0.2)
    # a real click here is flaky: the fixed-position langfab can end up overlapping this exact
    # viewport point depending on page height: dispatch a real MouseEvent at the element's own
    # center instead of trusting the pre-scroll coordinate, which is robust the same way.
    driver.execute_script(
        "var r=arguments[0].getBoundingClientRect();"
        "arguments[0].dispatchEvent(new MouseEvent('click',{bubbles:true,cancelable:true,"
        "clientX:r.x+r.width/2, clientY:r.y+r.height/2, button:0}))", pic)
    time.sleep(0.4)
    lbx = driver.find_elements(By.CSS_SELECTOR, ".lbx:not([hidden])")
    print(f"lightbox open: {len(lbx) == 1}")
    if lbx:
        img = driver.find_element(By.CSS_SELECTOR, ".lbx-img")
        print("lightbox image src:", img.get_attribute("src"))
        driver.find_element(By.TAG_NAME, "body").send_keys("\ue00c")  # Escape
    time.sleep(0.2)

    print("DONE")
finally:
    driver.quit()
