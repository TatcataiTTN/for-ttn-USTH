#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Render lectures/L1.html from lec1_data.SLIDES, following the markup conventions of the
sibling GIS site's lectures/GE1.html (lslide / lhead / lgrid / lpic / sc.en / sc.vi / why / ex /
details.sol / toc / langfab), adapted for the RSA: Meteorological Aspects site (brand, nav,
localStorage key rsa:lec, img/L1/NNN.webp, _shared/rsa.css instead of gis.css).
Run: python3 gen_lecture1.py
"""
import os
from lec1_data import SLIDES
from question_map_lib import TOPIC_NAMES, essential_topics_for_slide, load_bank

OUT = os.path.join(os.path.dirname(__file__), "..", "lectures", "L1.html")
BANK = load_bank()

LVL_LABEL = {
    "v3": ("&#9733;&#9733;&#9733;", "Core", "C&#7889;t l&#245;i"),
    "v2": ("&#9733;&#9733;", "Important", "Quan tr&#7885;ng"),
    "v1": ("&#9733;", "Context", "B&#7893; tr&#7907;"),
}

HEAD = """<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>L1 &middot; Satellite meteorology; Conventional Atmospheric soundings &middot; RSA: Meteorological Aspects &middot; USTH</title><meta name="description" content="Walkthrough of RSA Lecture 1: satellite meteorology history, orbit types, humidity, Skew-T soundings, CAPE/CIN, slides 1-57">
<link rel="icon" href="../assets/images/usth_logo.png">
<script>(function(){try{var t=localStorage.getItem('site-theme');if(t&&t!=='light')document.documentElement.setAttribute('data-theme',t);var f=localStorage.getItem('site-font');if(f)document.documentElement.style.fontSize=f}catch(e){}})();</script>
<link rel="stylesheet" href="../_shared/common.css"><link rel="stylesheet" href="../_shared/usth_theme.css"><link rel="stylesheet" href="../_shared/rsa.css"><link rel="stylesheet" href="../_shared/vendor/katex/katex.min.css"><link rel="stylesheet" href="../_shared/lectures.css"><script>(function(){try{var l=JSON.parse(localStorage.getItem('rsa:lec')||'null');if(l==='both'||l==='vi'||l==='side')document.documentElement.setAttribute('data-lec',l)}catch(e){}})();</script></head><body>
<header class="top"><div class="wrap"><a class="brand" href="../index.html"><img src="../assets/images/usth_logo.png" alt="USTH"> RSA: Meteorological Aspects</a><nav><a href="../index.html">Home</a><a href="../lectures/index.html">Lectures</a><a href="../quiz.html">Quiz</a><a href="../written.html">Written</a><a href="../ultimate/index.html">Ultimate deck</a><a href="../sources.html">Sources</a>
<details class="menu"><summary>Appearance</summary><div class="pop"><button data-set-theme="light">Light</button><button data-set-theme="dark">Dark</button><button data-set-theme="sepia">Sepia</button><hr><button data-set-font="14px">Small text</button><button data-set-font="16px">Medium text</button><button data-set-font="19px">Large text</button></div></details></nav></div></header>
<main class="wrap"><p class="crumbs"><a href="../index.html">Home</a> &rsaquo; <a href="index.html">Lectures</a> &rsaquo; L1</p><h1>L1 &middot; <span class="l-en">Satellite meteorology; Conventional Atmospheric soundings</span><span class="l-sep"> &middot; </span><span class="l-vi">Kh&iacute; t&#432;&#7907;ng v&#7879; tinh; Th&aacute;m kh&ocirc;ng kh&iacute; quy&#7875;n quy &#432;&#7899;c</span></h1>"""

INTRO = """<div class="sc en" lang="en"><span class="lab">EN</span><p>This deck opens the course: the history of meteorological satellites (1959-1977), the main orbit types used for weather observation, and conventional atmospheric soundings (humidity, the Skew-T chart, CAPE/CIN, stability, and adiabatic lifting). Slide numbers are the page numbers of the original PDF. Use the buttons at the bottom right to switch between English, English + Vietnamese and Vietnamese. Click a slide picture to view it full screen (&larr; &rarr; to move, F full screen, Esc to close).</p></div><div class="sc vi" lang="vi"><span class="lab">VI</span><p>B&agrave;i n&agrave;y m&#7903; &#273;&#7847;u m&ocirc;n h&#7885;c: l&#7883;ch s&#7917; v&#7879; tinh kh&iacute; t&#432;&#7907;ng (1959-1977), c&aacute;c lo&#7841;i qu&#7929; &#273;&#7841;o ch&iacute;nh d&ugrave;ng cho quan tr&#7855;c th&#7901;i ti&#7871;t, v&agrave; th&aacute;m kh&ocirc;ng kh&iacute; quy&#7875;n quy &#432;&#7899;c (&#273;&#7897; &#7849;m, gi&#7843;n &#273;&#7891; Skew-T, CAPE/CIN, &#7893;n &#273;&#7883;nh, v&agrave; n&acirc;ng &#273;o&#7841;n nhi&#7879;t). S&#7889; slide l&agrave; s&#7889; trang c&#7911;a file PDF g&#7889;c. D&ugrave;ng c&aacute;c n&uacute;t &#7903; g&oacute;c d&#432;&#7899;i b&ecirc;n ph&#7843;i &#273;&#7875; chuy&#7875;n gi&#7919;a ti&#7871;ng Anh, ti&#7871;ng Anh + Vi&#7879;t v&agrave; ti&#7871;ng Vi&#7879;t. B&#7845;m v&agrave;o &#7843;nh slide &#273;&#7875; xem to&agrave;n m&agrave;n h&igrave;nh (&larr; &rarr; &#273;&#7875; chuy&#7875;n, F to&agrave;n m&agrave;n h&igrave;nh, Esc &#273;&#7875; &#273;&oacute;ng).</p></div>
<p><a class="modchip" href="L1-map.html">&#8618; <span class="l-en">Question map: which slides feed which bank questions</span><span class="l-sep"> &middot; </span><span class="l-vi">B&#7843;n &#273;&#7891; c&acirc;u h&#7887;i: slide n&agrave;o d&#7851;n t&#7899;i c&acirc;u h&#7887;i n&agrave;o</span></a></p>
<details class="toc"><summary><span class="l-en">Table of contents (57 slides)</span><span class="l-sep"> &middot; </span><span class="l-vi">M&#7909;c l&#7909;c (57 slide)</span></summary><div class="tocgrid">{toc}</div></details>"""

FOOT = """<div class="langfab" role="group" aria-label="Language"><button type="button" data-lang-set="en">EN</button><button type="button" data-lang-set="both">EN + VI</button><button type="button" data-lang-set="side">EN &#8214; VI</button><button type="button" data-lang-set="vi">VI</button><button type="button" id="solall" title="Open / close all solutions"><span class="l-en">Solutions</span><span class="l-sep"> &middot; </span><span class="l-vi">L&#7901;i gi&#7843;i</span></button></div></main>
<footer class="foot"><div class="wrap">Self-study site for "RSA: Meteorological Aspects" (Remote Sensing of the Atmosphere), taught by Thanh Ngo-Duc, Department of Space and Earth Sciences, USTH. Slides belong to the lecturer and are shown here for study. Lecture scripts were written with AI assistance (Claude) from the slides; they can contain mistakes -- when in doubt, the slide and the lecturer are right. Progress is stored only in this browser.</div></footer>
<script src="../_shared/theme.js"></script><script src="../_shared/vendor/katex/katex.min.js"></script><script src="../_shared/vendor/katex/auto-render.min.js"></script><script src="../_shared/lectures.js"></script></body></html>"""


def esc(s):
    return s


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
    img = f'img/L1/{s["n"]:03d}.webp'
    pic = (f'<a class="lpic" href="{img}" target="_blank" rel="noopener">'
           f'<img loading="lazy" decoding="async" width="1280" height="960" src="{img}" '
           f'alt="Slide {s["n"]}: {s["title"][0]}"></a>')
    # Exercises were authored as a "<div class='ex'>...</div>" suffix appended directly onto
    # each language's narration string. Rendering them inline there would nest a SEPARATE copy
    # of .ex inside .sc.en and another inside .sc.vi -- which duplicates the exercise (both show
    # at once in EN+VI mode) instead of toggling language like every other bilingual block on
    # this site. Split the suffix off and render ONE .ex, sibling of .ltext, with its own
    # internal .sc.en/.sc.vi pair (matching how GE1.html nests .why the same way).
    MARK = "<div class='ex'>"
    def split_ex(html):
        i = html.find(MARK)
        return (html, None) if i == -1 else (html[:i], html[i:])
    en_main, en_ex = split_ex(s["en"])
    vi_main, vi_ex = split_ex(s["vi"])
    topics = essential_topics_for_slide(BANK, "L1", s["n"])
    qmap_chip = ""
    if topics:
        links = ", ".join(
            f'<a class="modchip" href="L1-map.html#t-{t}">{TOPIC_NAMES[t][0]}'
            f'<span class="l-sep"> / </span><span class="l-vi">{TOPIC_NAMES[t][1]}</span></a>'
            for t in topics)
        qmap_chip = (f'<p class="muted" style="margin-top:6px">&#8618; '
                     f'<span class="l-en">Question map:</span><span class="l-sep"> &middot; </span>'
                     f'<span class="l-vi">B&#7843;n &#273;&#7891; c&acirc;u h&#7887;i:</span> {links}</p>')
    text = (f'<div class="ltext"><div class="sc en" lang="en"><span class="lab">EN</span>{en_main}</div>'
            f'<div class="sc vi" lang="vi"><span class="lab">VI</span>{vi_main}</div>{qmap_chip}</div>')
    ex_block = ""
    if en_ex and vi_ex:
        assert en_ex.endswith("</div>") and vi_ex.endswith("</div>"), s["n"]
        en_inner, vi_inner = en_ex[len(MARK):-len("</div>")], vi_ex[len(MARK):-len("</div>")]
        ex_block = (f'<div class="ex"><div class="sc en" lang="en"><span class="lab">EN</span>{en_inner}</div>'
                    f'<div class="sc vi" lang="vi"><span class="lab">VI</span>{vi_inner}</div></div>')
    # .ex is a sibling of .lgrid (both direct children of .lslide), NOT a third item inside
    # .lgrid's 2-column grid -- confirmed from GE1.html's actual DOM (3 closing </div> after
    # .why takes you past .sc.en, .ltext AND .lgrid before .ex opens). Putting .ex inside
    # .lgrid instead made the grid auto-place it into column 1 only, under the slide picture,
    # leaving the text column blank beside it -- caught by screenshotting the rendered page.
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
