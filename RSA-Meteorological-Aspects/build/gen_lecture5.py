#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Render lectures/L5.html from lec5_data.SLIDES. Direct copy of gen_lecture1/2/3.py's
structure (slide_section() logic unchanged -- .ex must be a sibling of .lgrid,
not nested inside it or inside .sc.en/.sc.vi) with only the lecture-specific strings swapped.
Run: python3 gen_lecture5.py
"""
import os
from lec5_data import SLIDES

OUT = os.path.join(os.path.dirname(__file__), "..", "lectures", "L5.html")

LVL_LABEL = {
    "v3": ("&#9733;&#9733;&#9733;", "Core", "C&#7889;t l&#245;i"),
    "v2": ("&#9733;&#9733;", "Important", "Quan tr&#7885;ng"),
    "v1": ("&#9733;", "Context", "B&#7893; tr&#7907;"),
}

HEAD = """<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>L5 &middot; Tropical Cyclones &middot; RSA: Meteorological Aspects &middot; USTH</title><meta name="description" content="Walkthrough of RSA Lecture 5: TC structure, dynamics, warm core, spin-up and gradient-wind exercises, the Dvorak technique and T-number table, BD/Funktop/JSL2 enhancement curves, Practice #5 on real Typhoon Haiyan data, slides 1-51">
<link rel="icon" href="../assets/images/usth_logo.png">
<script>(function(){try{var t=localStorage.getItem('site-theme');if(t&&t!=='light')document.documentElement.setAttribute('data-theme',t);var f=localStorage.getItem('site-font');if(f)document.documentElement.style.fontSize=f}catch(e){}})();</script>
<link rel="stylesheet" href="../_shared/common.css"><link rel="stylesheet" href="../_shared/usth_theme.css"><link rel="stylesheet" href="../_shared/rsa.css"><link rel="stylesheet" href="../_shared/vendor/katex/katex.min.css"><link rel="stylesheet" href="../_shared/lectures.css"><script>(function(){try{var l=JSON.parse(localStorage.getItem('rsa:lec')||'null');if(l==='both'||l==='vi'||l==='side')document.documentElement.setAttribute('data-lec',l)}catch(e){}})();</script></head><body>
<header class="top"><div class="wrap"><a class="brand" href="../index.html"><img src="../assets/images/usth_logo.png" alt="USTH"> RSA: Meteorological Aspects</a><nav><a href="../index.html">Home</a><a href="../lectures/index.html">Lectures</a><a href="../quiz.html">Quiz</a><a href="../written.html">Written</a><a href="../ultimate/index.html">Ultimate deck</a><a href="../sources.html">Sources</a>
<details class="menu"><summary>Appearance</summary><div class="pop"><button data-set-theme="light">Light</button><button data-set-theme="dark">Dark</button><button data-set-theme="sepia">Sepia</button><hr><button data-set-font="14px">Small text</button><button data-set-font="16px">Medium text</button><button data-set-font="19px">Large text</button></div></details></nav></div></header>
<main class="wrap"><p class="crumbs"><a href="../index.html">Home</a> &rsaquo; <a href="index.html">Lectures</a> &rsaquo; L5</p><h1>L5 &middot; <span class="l-en">Tropical Cyclones</span><span class="l-sep"> &middot; </span><span class="l-vi">Xo&#225;y thu&#7853;n nhi&#7879;t &#273;&#7899;i</span></h1>"""

INTRO = """<div class="sc en" lang="en"><span class="lab">EN</span><p>This is the LAST deck of the original 5-part course outline (part 5 of 5; a 6th lecture, <a href="L6.html">L6</a> on Satellite Soundings, was added afterward as new material from a later PDF): TC definition and formation factors, structure (eye/eyewall/spiral bands), the Coriolis-force reason TCs persist and barely form at the equator, the three wind components and the spin-up/gradient-wind/warm-core-thickness exercises, a real Hurricane Hugo eye dropsonde, TC asymmetry, monitoring history, the Dvorak technique with its real T-number table and full pattern-recognition chart (plus an 8-image "Q: T?" training quiz), the real BD/Funktop/JSL2 enhancement breakpoint files, and Practice #5 on real 2013 Typhoon Haiyan GridSat-B1 data. Slide numbers are the page numbers of the original PDF. Use the buttons at the bottom right to switch between English, English + Vietnamese and Vietnamese. Click a slide picture to view it full screen (&larr; &rarr; to move, F full screen, Esc to close).</p></div><div class="sc vi" lang="vi"><span class="lab">VI</span><p>Đây là bài giảng CUỐI CÙNG của đề cương 5 phần ban đầu (phần 5/5; một bài giảng thứ 6, <a href="L6.html">L6</a> về Viễn thám thám không, đã được bổ sung sau đó là nội dung mới từ một PDF đến sau): định nghĩa và điều kiện hình thành bão, cấu trúc (mắt/thành mắt/dải xoắn), lý do lực Coriolis khiến bão tồn tại lâu và gần như không hình thành ở xích đạo, ba thành phần gió và các bài tập xoáy tăng tốc/cân bằng gió gradient/độ dày lõi ấm, một bản thám không thả rơi thật trong mắt bão Hugo, bất đối xứng bão, lịch sử theo dõi bão, kỹ thuật Dvorak với bảng số T thật và bảng hình mẫu đầy đủ (cùng 8 ảnh đố "Q: T?"), các file breakpoint tăng cường BD/Funktop/JSL2 thật, và Practice #5 trên dữ liệu GridSat-B1 thật của siêu bão Haiyan 2013. Số slide là số trang của file PDF gốc. Dùng các nút ở góc dưới bên phải để chuyển giữa tiếng Anh, tiếng Anh + Việt và tiếng Việt. Bấm vào ảnh slide để xem toàn màn hình (&larr; &rarr; để chuyển, F toàn màn hình, Esc để đóng).</p></div>
<details class="toc"><summary><span class="l-en">Table of contents (51 slides)</span><span class="l-sep"> &middot; </span><span class="l-vi">M&#7909;c l&#7909;c (51 slide)</span></summary><div class="tocgrid">{toc}</div></details>"""

FOOT = """<div class="langfab" role="group" aria-label="Language"><button type="button" data-lang-set="en">EN</button><button type="button" data-lang-set="both">EN + VI</button><button type="button" data-lang-set="side">EN &#8214; VI</button><button type="button" data-lang-set="vi">VI</button><button type="button" id="solall" title="Open / close all solutions"><span class="l-en">Solutions</span><span class="l-sep"> &middot; </span><span class="l-vi">L&#7901;i gi&#7843;i</span></button></div></main>
<footer class="foot"><div class="wrap">Self-study site for "RSA: Meteorological Aspects" (Remote Sensing of the Atmosphere), taught by Thanh Ngo-Duc, Department of Space and Earth Sciences, USTH. Slides belong to the lecturer and are shown here for study. Lecture scripts were written with AI assistance (Claude) from the slides; they can contain mistakes -- when in doubt, the slide and the lecturer are right. Progress is stored only in this browser.</div></footer>
<script src="../_shared/theme.js"></script><script src="../_shared/vendor/katex/katex.min.js"></script><script src="../_shared/vendor/katex/auto-render.min.js"></script><script src="../_shared/lectures.js"></script></body></html>"""


def toc_entry(s):
    return (f'<a class="{s["lvl"]}" href="#s{s["n"]}"><b>{s["n"]}</b> '
            f'<span class="l-en">{s["title"][0]}</span><span class="l-sep"> &middot; </span>'
            f'<span class="l-vi">{s["title"][1]}</span></a>')


def slide_section(s):
    star, en_lvl, vi_lvl = LVL_LABEL[s["lvl"]]
    head = (f'<div class="lhead"><span class="num">Slide {s["n"]}</span>'
             f'<h3><span class="l-en">{s["title"][0]}</span><span class="l-sep"> &middot; </span>'
             f'<span class="l-vi">{s["title"][1]}</span></h3>'
             f'<span class="lvl {s["lvl"]}">{star} <span class="l-en">{en_lvl}</span>'
             f'<span class="l-sep"> &middot; </span><span class="l-vi">{vi_lvl}</span></span></div>')
    img = f'img/L5/{s["n"]:03d}.webp'
    pic = (f'<a class="lpic" href="{img}" target="_blank" rel="noopener">'
           f'<img loading="lazy" decoding="async" width="1280" height="960" src="{img}" '
           f'alt="Slide {s["n"]}: {s["title"][0]}"></a>')
    MARK = "<div class='ex'>"
    def split_ex(html):
        i = html.find(MARK)
        return (html, None) if i == -1 else (html[:i], html[i:])
    en_main, en_ex = split_ex(s["en"])
    vi_main, vi_ex = split_ex(s["vi"])
    text = (f'<div class="ltext"><div class="sc en" lang="en"><span class="lab">EN</span>{en_main}</div>'
            f'<div class="sc vi" lang="vi"><span class="lab">VI</span>{vi_main}</div></div>')
    ex_block = ""
    if en_ex and vi_ex:
        assert en_ex.endswith("</div>") and vi_ex.endswith("</div>"), s["n"]
        en_inner, vi_inner = en_ex[len(MARK):-len("</div>")], vi_ex[len(MARK):-len("</div>")]
        ex_block = (f'<div class="ex"><div class="sc en" lang="en"><span class="lab">EN</span>{en_inner}</div>'
                    f'<div class="sc vi" lang="vi"><span class="lab">VI</span>{vi_inner}</div></div>')
    return f'<section class="lslide" id="s{s["n"]}">{head}<div class="lgrid">{pic}{text}</div>{ex_block}</section>'


def build():
    toc = "".join(toc_entry(s) for s in SLIDES)
    body = "".join(slide_section(s) for s in SLIDES)
    html = HEAD + INTRO.format(toc=toc) + body + FOOT
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(html)
    n_core = sum(1 for s in SLIDES if s["lvl"] == "v3")
    n_imp = sum(1 for s in SLIDES if s["lvl"] == "v2")
    n_ctx = sum(1 for s in SLIDES if s["lvl"] == "v1")
    n_ex = sum(s["en"].count("class='ex'") for s in SLIDES)
    n_tbl = sum(s["en"].count("<table") for s in SLIDES)
    print(f"Wrote {OUT}: {len(html)} bytes, {len(SLIDES)} lslide, {n_core} v3 / {n_imp} v2 / {n_ctx} v1, {n_ex} exercises, {n_tbl} tables.")


if __name__ == "__main__":
    build()
