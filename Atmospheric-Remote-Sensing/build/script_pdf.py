# -*- coding: utf-8 -*-
"""Print the ARS lecture walkthrough pages to PDF (A4 landscape, light theme, English and Vietnamese together, every solution open): site/lectures/pdf/<W>-Lecture-script.pdf.
The pages are printed from the built site, served locally. Usage: /opt/homebrew/bin/python3 build/script_pdf.py [W1 W2 ... W10]"""
import base64, functools, http.server, pathlib, socketserver, subprocess, sys, threading, time
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

ROOT = pathlib.Path(__file__).resolve().parents[1]
FOOT = '<div style="font:8px Arial;width:100%;text-align:center;color:#666"><span class="title"></span> &nbsp;·&nbsp; <span class="pageNumber"></span> / <span class="totalPages"></span></div>'


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a, **k): pass


socketserver.ThreadingTCPServer.allow_reuse_address = True
srv = socketserver.ThreadingTCPServer(("127.0.0.1", 8797), functools.partial(Quiet, directory=str(ROOT / "site")))
threading.Thread(target=srv.serve_forever, daemon=True).start()
BASE = "http://127.0.0.1:8797/"
ids = sys.argv[1:] or ["W%d" % i for i in range(1, 11)]
o = Options()
for a in ("--headless=new", "--no-sandbox", "--disable-gpu", "--window-size=1400,1000"):
    o.add_argument(a)
d = webdriver.Chrome(options=o)
try:
    d.get(BASE + "lectures/index.html")
    d.execute_script("localStorage.removeItem('site-theme');localStorage.setItem('ars:lec','\"both\"')")
    for lid in ids:
        d.get(BASE + "lectures/%s.html" % lid); time.sleep(1.5)
        d.execute_script("document.documentElement.removeAttribute('data-theme');document.documentElement.setAttribute('data-lec','both');document.querySelectorAll('img[loading=lazy]').forEach(function(i){i.loading='eager'});document.querySelectorAll('details').forEach(function(x){x.open=true})")
        for _ in range(80):
            if d.execute_script("return [].every.call(document.querySelectorAll('.lpic img'),function(i){return i.complete&&i.naturalWidth>0})"):
                break
            time.sleep(0.5)
        r = d.execute_cdp_cmd("Page.printToPDF", dict(landscape=False, printBackground=True, paperWidth=11.69, paperHeight=8.27, marginTop=0.35, marginBottom=0.5, marginLeft=0.4, marginRight=0.4,
                                                      displayHeaderFooter=True, headerTemplate="<span></span>", footerTemplate=FOOT))
        out = ROOT / "site" / "lectures" / "pdf" / ("%s-Lecture-script.pdf" % lid)
        raw = out.with_suffix(".raw.pdf")
        raw.write_bytes(base64.b64decode(r["data"]))
        subprocess.run(["gs", "-sDEVICE=pdfwrite", "-dPDFSETTINGS=/ebook", "-dNOPAUSE", "-dQUIET", "-dBATCH", "-sOutputFile=%s" % out, str(raw)], check=True)   # images to 150 dpi: the raw print is 17-26 MB
        raw.unlink()
        print(lid, "->", out.name, round(out.stat().st_size / 1e6, 1), "MB")
finally:
    d.quit()
