# -*- coding: utf-8 -*-
"""Render the 233 pages of the Cuesta lecture master to work/cuesta/slides/NNN.png (for the author, 144 dpi) and site/lectures/img/<W>/NNN.webp (1440 px wide, for the site);
copy the deck to site/lectures/pdf/. The page numbers are the deck's page numbers."""
import pathlib, shutil, subprocess
from PIL import Image
ROOT = pathlib.Path(__file__).resolve().parents[1]
SRC = ROOT.parent / "Lecture_Master_Space_Cuesta_2026_2027.pdf"
sys_path = str(ROOT / "build"); import sys; sys.path.insert(0, sys_path)
from lecture_walkthrough import CATALOGUE
png = ROOT / "work" / "cuesta" / "slides"; png.mkdir(parents=True, exist_ok=True)
if len(list(png.glob("*.png"))) < 233:
    subprocess.run(["pdftoppm", "-r", "144", "-png", str(SRC), str(png / "p")], check=True)
    for f in sorted(png.glob("p-*.png")):
        f.rename(png / ("%03d.png" % int(f.stem.split("-")[1])))
for lid, first, last, *_ in CATALOGUE:
    d = ROOT / "site" / "lectures" / "img" / lid; d.mkdir(parents=True, exist_ok=True)
    for n in range(first, last + 1):
        with Image.open(png / ("%03d.png" % n)) as im:
            im.convert("RGB").save(d / ("%03d.webp" % n), "WEBP", quality=80, method=6)
    print(lid, last - first + 1, "pages")
shutil.copy(SRC, ROOT / "site" / "lectures" / "pdf" / "Lecture_Master_Space_Cuesta_2026_2027.pdf")
