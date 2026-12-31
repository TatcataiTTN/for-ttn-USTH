#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Render lectures/L2.html from lec2_data.SLIDES. Direct copy of gen_lecture1.py's structure
(slide_section() logic unchanged -- see its comments for why .ex must be a sibling of .lgrid,
not nested inside it or inside .sc.en/.sc.vi) with only the lecture-specific strings swapped.
Run: python3 gen_lecture2.py
"""
import os
from lec2_data import SLIDES

OUT = os.path.join(os.path.dirname(__file__), "..", "lectures", "L2.html")

LVL_LABEL = {
    "v3": ("&#9733;&#9733;&#9733;", "Core", "C&#7889;t l&#245;i"),
    "v2": ("&#9733;&#9733;", "Important", "Quan tr&#7885;ng"),
    "v1": ("&#9733;", "Context", "B&#7893; tr&#7907;"),
}

HEAD = """<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>L2 &middot; Cloud classification; Basic interpretation of satellite images &middot; RSA: Meteorological Aspects &middot; USTH</title><meta name="description" content="Walkthrough of RSA Lecture 2: cloud classification, VIS/IR/WV/NIR channels, Planck function, brightness temperature, slides 1-66">
<link rel="icon" href="../assets/images/usth_logo.png">
<script>(function(){try{var t=localStorage.getItem('site-theme');if(t&&t!=='light')document.documentElement.setAttribute('data-theme',t);var f=localStorage.getItem('site-font');if(f)document.documentElement.style.fontSize=f}catch(e){}})();</script>
<link rel="stylesheet" href="../_shared/common.css"><link rel="stylesheet" href="../_shared/usth_theme.css"><link rel="stylesheet" href="../_shared/rsa.css"><link rel="stylesheet" href="../_shared/vendor/katex/katex.min.css"><link rel="stylesheet" href="../_shared/lectures.css"><script>(function(){try{var l=JSON.parse(localStorage.getItem('rsa:lec')||'null');if(l==='both'||l==='vi'||l==='side')document.documentElement.setAttribute('data-lec',l)}catch(e){}})();</script></head><body>
<header class="top"><div class="wrap"><a class="brand" href="../index.html"><img src="../assets/images/usth_logo.png" alt="USTH"> RSA: Meteorological Aspects</a><nav><a href="../index.html">Home</a><a href="../lectures/index.html">Lectures</a><a href="../quiz.html">Quiz</a><a href="../written.html">Written</a><a href="../ultimate/index.html">Ultimate deck</a><a href="../sources.html">Sources</a>
<details class="menu"><summary>Appearance</summary><div class="pop"><button data-set-theme="light">Light</button><button data-set-theme="dark">Dark</button><button data-set-theme="sepia">Sepia</button><hr><button data-set-font="14px">Small text</button><button data-set-font="16px">Medium text</button><button data-set-font="19px">Large text</button></div></details></nav></div></header>
<main class="wrap"><p class="crumbs"><a href="../index.html">Home</a> &rsaquo; <a href="index.html">Lectures</a> &rsaquo; L2</p><h1>L2 &middot; <span class="l-en">Cloud classification; Basic interpretation of satellite images</span><span class="l-sep"> &middot; </span><span class="l-vi">Ph&acirc;n lo&#7841;i m&acirc;y; Gi&#7843;i &#273;o&aacute;n &#7843;nh v&#7879; tinh c&#417; b&#7843;n</span></h1>"""

INTRO = """<div class="sc en" lang="en"><span class="lab">EN</span><p>This deck covers part 2 of the course: cloud shapes and the 10-genus nomenclature, the ISCCP classification diagram, an 18-image cloud-identification series, then basic interpretation of VIS, IR, water-vapor and NIR (3.7 &mu;m) satellite channels, including the Planck function / brightness temperature and real hot-spot detection. Slide numbers are the page numbers of the original PDF. Use the buttons at the bottom right to switch between English, English + Vietnamese and Vietnamese. Click a slide picture to view it full screen (&larr; &rarr; to move, F full screen, Esc to close).</p></div><div class="sc vi" lang="vi"><span class="lab">VI</span><p>B&agrave;i n&agrave;y l&agrave; ph&#7847;n 2 c&#7911;a m&ocirc;n h&#7885;c: h&igrave;nh d&#7841;ng m&acirc;y v&agrave; danh ph&aacute;p 10 chi, gi&#7843;n &#273;&#7891; ph&acirc;n lo&#7841;i ISCCP, chu&#7895;i 18 &#7843;nh nh&#7853;n di&#7879;n m&acirc;y, r&#7891;i gi&#7843;i &#273;o&aacute;n c&#417; b&#7843;n c&aacute;c k&ecirc;nh VIS, IR, h&#417;i n&#432;&#7899;c v&agrave; NIR (3,7 &mu;m), k&#7875; c&#7843; h&agrave;m Planck / nhi&#7879;t &#273;&#7897; s&aacute;ng v&agrave; ph&aacute;t hi&#7879;n &#273;i&#7875;m n&oacute;ng th&#7853;t. S&#7889; slide l&agrave; s&#7889; trang c&#7911;a file PDF g&#7889;c. D&ugrave;ng c&aacute;c n&uacute;t &#7903; g&oacute;c d&#432;&#7899;i b&ecirc;n ph&#7843;i &#273;&#7875; chuy&#7875;n gi&#7919;a ti&#7871;ng Anh, ti&#7871;ng Anh + Vi&#7879;t v&agrave; ti&#7871;ng Vi&#7879;t. B&#7845;m v&agrave;o &#7843;nh slide &#273;&#7875; xem to&agrave;n m&agrave;n h&igrave;nh (&larr; &rarr; &#273;&#7875; chuy&#7875;n, F to&agrave;n m&agrave;n h&igrave;nh, Esc &#273;&#7875; &#273;&oacute;ng).</p></div>
<details class="toc"><summary><span class="l-en">Table of contents (66 slides)</span><span class="l-sep"> &middot; </span><span class="l-vi">M&#7909;c l&#7909;c (66 slide)</span></summary><div class="tocgrid">{toc}</div></details>"""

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
    img = f'img/L2/{s["n"]:03d}.webp'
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
    n_ex = sum(s["en"].count("class='ex'") for s in SLIDES)
    print(f"Wrote {OUT}: {len(html)} bytes, {len(SLIDES)} lslide, {n_core} core (v3), {n_ex} exercises.")


if __name__ == "__main__":
    build()
