"""Print each lecture walkthrough to an A4 landscape PDF: slide on the left, explanation on the right (EN and VI)."""
import base64, functools, http.server, pathlib, threading, time
from selenium import webdriver
from selenium.webdriver.common.print_page_options import PrintOptions

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "pdf"
CSS = """@media print{
 .lgrid{display:grid!important;grid-template-columns:44% minmax(0,1fr)!important;gap:10px;align-items:start;break-inside:auto!important}
 .lpic img{width:100%!important;max-height:none!important}
 .lslide{break-before:page} .lslide:first-of-type{break-before:auto}
 .refs,.crumbs,.pdflink{display:none!important}
}"""

class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass

def main():
    OUT.mkdir(parents=True, exist_ok=True)
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Quiet, directory=str(ROOT)))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    opt = webdriver.ChromeOptions(); opt.add_argument("--headless=new")
    d = webdriver.Chrome(options=opt)
    try:
        for lec in ("L1", "L2"):
            d.get(f"http://127.0.0.1:{srv.server_port}/lectures/{lec}.html")
            d.execute_script("""
              document.documentElement.removeAttribute('data-theme');
              document.documentElement.setAttribute('data-lec','both');
              document.querySelectorAll('details.sol').forEach(e=>e.open=true);
              document.querySelectorAll('img').forEach(i=>i.loading='eager');
              var s=document.createElement('style'); s.textContent=arguments[0]; document.head.appendChild(s);""", CSS)
            for _ in range(100):
                if d.execute_script("return [...document.images].every(i=>i.complete)"): break
                time.sleep(0.2)
            broken = d.execute_script("return [...document.images].filter(i=>!i.naturalWidth).length")
            assert broken == 0, f"{lec}: {broken} images failed to load"
            p = PrintOptions(); p.orientation = "landscape"; p.page_width, p.page_height = 21.0, 29.7
            p.margin_top = p.margin_bottom = p.margin_left = p.margin_right = 0.8
            p.background = True; p.shrink_to_fit = True
            out = OUT / f"BP311-{lec}-lecture-script.pdf"
            out.write_bytes(base64.b64decode(d.print_page(p)))
            print(out.name, out.stat().st_size // 1024, "KB")
    finally:
        d.quit(); srv.shutdown()

if __name__ == "__main__":
    main()
