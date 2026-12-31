#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Render lectures/L6.html from lec6_data.SLIDES. Direct copy of gen_lecture1-5.py's
structure (slide_section() logic unchanged -- .ex must be a sibling of .lgrid,
not nested inside it or inside .sc.en/.sc.vi) with only the lecture-specific strings swapped.
Run: python3 gen_lecture6.py
"""
import os
from lec6_data import SLIDES

OUT = os.path.join(os.path.dirname(__file__), "..", "lectures", "L6.html")

LVL_LABEL = {
    "v3": ("&#9733;&#9733;&#9733;", "Core", "C&#7889;t l&#245;i"),
    "v2": ("&#9733;&#9733;", "Important", "Quan tr&#7885;ng"),
    "v1": ("&#9733;", "Context", "B&#7893; tr&#7907;"),
}

HEAD = """<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>L6 &middot; Satellite Soundings (Atmospheric Profile Retrievals) &middot; RSA: Meteorological Aspects &middot; USTH</title><meta name="description" content="Walkthrough of RSA Lecture 6: Planck function and brightness temperature, Beer-Bouguer-Lambert law, optical depth and transmittance, Schwarzschild's equation, weighting functions, forward/inverse problem, optimal estimation, slides 1-18">
<link rel="icon" href="../assets/images/usth_logo.png">
<script>(function(){try{var t=localStorage.getItem('site-theme');if(t&&t!=='light')document.documentElement.setAttribute('data-theme',t);var f=localStorage.getItem('site-font');if(f)document.documentElement.style.fontSize=f}catch(e){}})();</script>
<link rel="stylesheet" href="../_shared/common.css"><link rel="stylesheet" href="../_shared/usth_theme.css"><link rel="stylesheet" href="../_shared/rsa.css"><link rel="stylesheet" href="../_shared/vendor/katex/katex.min.css"><link rel="stylesheet" href="../_shared/lectures.css"><script>(function(){try{var l=JSON.parse(localStorage.getItem('rsa:lec')||'null');if(l==='both'||l==='vi'||l==='side')document.documentElement.setAttribute('data-lec',l)}catch(e){}})();</script></head><body>
<header class="top"><div class="wrap"><a class="brand" href="../index.html"><img src="../assets/images/usth_logo.png" alt="USTH"> RSA: Meteorological Aspects</a><nav><a href="../index.html">Home</a><a href="../lectures/index.html">Lectures</a><a href="../quiz.html">Quiz</a><a href="../written.html">Written</a><a href="../ultimate/index.html">Ultimate deck</a><a href="../sources.html">Sources</a>
<details class="menu"><summary>Appearance</summary><div class="pop"><button data-set-theme="light">Light</button><button data-set-theme="dark">Dark</button><button data-set-theme="sepia">Sepia</button><hr><button data-set-font="14px">Small text</button><button data-set-font="16px">Medium text</button><button data-set-font="19px">Large text</button></div></details></nav></div></header>
<main class="wrap"><p class="crumbs"><a href="../index.html">Home</a> &rsaquo; <a href="index.html">Lectures</a> &rsaquo; L6</p><h1>L6 &middot; <span class="l-en">Satellite Soundings (Atmospheric Profile Retrievals)</span><span class="l-sep"> &middot; </span><span class="l-vi">Vi&#7877;n th&#225;m th&#225;m kh&#244;ng (ph&#7909;c h&#7891;i h&#7891; s&#417; kh&#237; quy&#7875;n)</span></h1>"""

INTRO = """<div class="sc en" lang="en"><span class="lab">EN</span><p>A new topic not covered in <a href="L1.html">L1</a>-<a href="L5.html">L5</a>: the radiative-transfer theory behind satellite atmospheric soundings. Planck's law and brightness temperature, the Beer-Bouguer-Lambert law of extinction (derived from first principles), optical depth and transmittance (incl. an oblique-path aerosol-layer exercise), Schwarzschild's equation for emission and transfer (incl. a worked upwelling-IR exercise with optically-thin/-thick limits), infrared/microwave channel selection for temperature vs. moisture, a microwave brightness-temperature exercise, weighting functions and the "where does radiation come from" question, real AMSU/microwave absorption reference charts, and the forward/inverse problem with optimal estimation (cost function, observation vs. prior error covariances). Slide numbers are the page numbers of the original PDF (this deck's own cover slide prints the lecturer's internal "Lecture 5" numbering from his 5-part course outline -- this site numbers it L6 since it is the 6th PDF received; see <a href="../OCR_output/RSA_Lecture6/ocr_raw/slide_by_slide_review.md">slide_by_slide_review.md</a>). Use the buttons at the bottom right to switch between English, English + Vietnamese and Vietnamese. Click a slide picture to view it full screen (&larr; &rarr; to move, F full screen, Esc to close).</p></div><div class="sc vi" lang="vi"><span class="lab">VI</span><p>Chủ đề mới chưa giảng ở <a href="L1.html">L1</a>-<a href="L5.html">L5</a>: lý thuyết truyền bức xạ đằng sau phục hồi thám không khí quyển từ vệ tinh. Định luật Planck và nhiệt độ sáng, định luật tắt dần Beer-Bouguer-Lambert (dẫn xuất từ nguyên lý cơ bản), độ dày quang học và độ truyền qua (kèm bài tập lớp aerosol đường xiên), phương trình Schwarzschild cho phát xạ và truyền bức xạ (kèm bài tập IR đi lên có lời giải, giới hạn mỏng/dày quang học), chọn kênh hồng ngoại/vi sóng cho nhiệt độ so với độ ẩm, bài tập nhiệt độ sáng vi sóng, hàm trọng số và câu hỏi "bức xạ đến từ đâu", các biểu đồ tham khảo AMSU/hấp thụ vi sóng thật, và bài toán thuận/nghịch với ước lượng tối ưu (hàm chi phí, hiệp phương sai sai số quan trắc so với tiên nghiệm). Số slide là số trang của file PDF gốc (slide bìa của bài này in số nội bộ "Lecture 5" của giảng viên theo đề cương 5 phần của ông -- trang này đánh số L6 vì là file PDF thứ 6 nhận được; xem <a href="../OCR_output/RSA_Lecture6/ocr_raw/slide_by_slide_review.md">slide_by_slide_review.md</a>). Dùng các nút ở góc dưới bên phải để chuyển giữa tiếng Anh, tiếng Anh + Việt và tiếng Việt. Bấm vào ảnh slide để xem toàn màn hình (&larr; &rarr; để chuyển, F toàn màn hình, Esc để đóng).</p></div>
<details class="toc"><summary><span class="l-en">Table of contents (18 slides)</span><span class="l-sep"> &middot; </span><span class="l-vi">M&#7909;c l&#7909;c (18 slide)</span></summary><div class="tocgrid">{toc}</div></details>"""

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
    img = f'img/L6/{s["n"]:03d}.webp'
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
