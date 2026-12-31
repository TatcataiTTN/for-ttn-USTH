#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ULTIMATE DECK: all 6 lectures of "RSA: Meteorological Aspects" joined into ONE page / ONE
continuous deck, in lecture order (L1..L6, not split by module), modelled on the sibling ARS
project's ultimate deck (build-complete-self-study-system skill, templates/ultimate-deck/,
reference 24: https://tatcataittn.github.io/for-ttn-USTH/Atmospheric-Remote-Sensing/ultimate/).

Difference from the ARS template (project owner's explicit decision, see reference 24.8): RSA
keeps no archived real exam, so there is no "exam map" of 8 numbered questions with per-question
colours and a route filter. Instead the FIRST item of the deck is a "question map" grouped by
LECTURE then by TOPIC, built from the REAL in-slide questions the lecturer actually printed on
the slides (e.g. "Q: ..."), not from the MCQ/essay practice bank (data/bank.json -- untouched by
this script; that bank already has its own per-lecture map, lectures/L{n}-map.html, built by
question_map.py). Those real in-slide questions are extracted by a separate build step into
build/real_slide_questions.py (REAL_Q = [...]); until that file exists, a small, CLEARLY
fabricated stub below stands in for it so the rest of the deck can be built, tested and demoed
without blocking (search STUB_REAL_Q).

Run: python3 build/ultimate.py
"""
import collections
import html
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)

import question_map_lib as QML  # noqa: E402

LECS = ["L1", "L2", "L3", "L4", "L5", "L6"]
LVLN = {"v1": 1, "v2": 2, "v3": 3}
STARS = {1: "\u2605", 2: "\u2605\u2605", 3: "\u2605\u2605\u2605"}
LVL_NAME = {3: ("Core", "C\u1ed1t l\u00f5i"), 2: ("Important", "Quan tr\u1ecdng"), 1: ("Context", "B\u1ed5 tr\u1ee3")}

# Titles reused verbatim from lectures/index.html's own cards (already-vetted site content).
LEC_TITLE = {
    "L1": ("Satellite meteorology; Conventional Atmospheric soundings",
           "Kh\u00ed t\u01b0\u1ee3ng v\u1ec7 tinh; Th\u00e1m kh\u00f4ng kh\u00ed quy\u1ec3n quy \u01b0\u1edbc"),
    "L2": ("Cloud classification; Basic interpretation of satellite images",
           "Ph\u00e2n lo\u1ea1i m\u00e2y; Gi\u1ea3i \u0111o\u00e1n \u1ea3nh v\u1ec7 tinh c\u01a1 b\u1ea3n"),
    "L3": ("Image Enhancement", "T\u0103ng c\u01b0\u1eddng \u1ea3nh"),
    "L4": ("Precipitation & Tropical Cyclones", "Gi\u00e1ng th\u1ee7y & xo\u00e1y thu\u1eadn nhi\u1ec7t \u0111\u1edbi"),
    "L5": ("Tropical Cyclones", "Xo\u00e1y thu\u1eadn nhi\u1ec7t \u0111\u1edbi"),
    "L6": ("Satellite Soundings (Atmospheric Profile Retrievals)",
           "Vi\u1ec5n th\u00e1m th\u00e1m kh\u00f4ng (ph\u1ee5c h\u1ed3i h\u1ed3 s\u01a1 kh\u00ed quy\u1ec3n)"),
}
# One-line summaries authored for this deck (not slide content, just navigation labels), based
# on the English blurbs already shown on lectures/index.html's cards.
LEC_BLURB = {
    "L1": ("Satellite history (1959\u20131977), orbit types, humidity, the Skew-T diagram, CAPE/CIN.",
           "L\u1ecbch s\u1eed v\u1ec7 tinh (1959\u20131977), c\u00e1c lo\u1ea1i qu\u1ef9 \u0111\u1ea1o, \u0111\u1ed9 \u1ea9m, gi\u1ea3n \u0111\u1ed3 Skew-T, CAPE/CIN."),
    "L2": ("Cloud genera, the ISCCP diagram, VIS/IR/WV/NIR channels, the Planck function.",
           "C\u00e1c lo\u1ea1i m\u00e2y, gi\u1ea3n \u0111\u1ed3 ISCCP, c\u00e1c k\u00eanh VIS/IR/WV/NIR, h\u00e0m Planck."),
    "L3": ("Radiometric resolution, linear stretch, gamma correction, histogram equalization, "
           "ZA/MB/BD curves, color composites, mean/median filters.",
           "\u0110\u1ed9 ph\u00e2n gi\u1ea3i b\u1ee9c x\u1ea1, gi\u00e3n tuy\u1ebfn t\u00ednh, hi\u1ec7u ch\u1ec9nh gamma, c\u00e2n b\u1eb1ng histogram, "
           "\u0111\u01b0\u1eddng cong ZA/MB/BD, t\u1ed5 h\u1ee3p m\u00e0u, b\u1ed9 l\u1ecdc trung b\u00ecnh/trung v\u1ecb."),
    "L4": ("Rain formation, the radar Z\u2013R relation, VIS/IR and microwave rainfall algorithms "
           "(GPI, NAW, Autoestimator, GMSRA), TRMM/GPM, GridSat-B1.",
           "S\u1ef1 h\u00ecnh th\u00e0nh m\u01b0a, quan h\u1ec7 radar Z\u2013R, c\u00e1c thu\u1eadt to\u00e1n \u01b0\u1edbc l\u01b0\u1ee3ng m\u01b0a VIS/IR v\u00e0 "
           "vi ba (GPI, NAW, Autoestimator, GMSRA), TRMM/GPM, GridSat-B1."),
    "L5": ("Tropical-cyclone structure and dynamics, the Dvorak technique and T-number table, "
           "BD/Funktop/JSL2 enhancement curves, Practice #5 on real Typhoon Haiyan data.",
           "C\u1ea5u tr\u00fac v\u00e0 \u0111\u1ed9ng l\u1ef1c xo\u00e1y thu\u1eadn nhi\u1ec7t \u0111\u1edbi, k\u1ef9 thu\u1eadt Dvorak v\u00e0 b\u1ea3ng s\u1ed1 T, c\u00e1c "
           "\u0111\u01b0\u1eddng cong t\u0103ng c\u01b0\u1eddng BD/Funktop/JSL2, Th\u1ef1c h\u00e0nh #5 tr\u00ean s\u1ed1 li\u1ec7u th\u1eadt b\u00e3o Haiyan."),
    "L6": ("The Planck function and brightness temperature, the Beer\u2013Bouguer\u2013Lambert law, "
           "optical depth and transmittance, Schwarzschild's equation, weighting functions, the "
           "forward/inverse problem and optimal estimation.",
           "H\u00e0m Planck v\u00e0 nhi\u1ec7t \u0111\u1ed9 s\u00e1ng, \u0111\u1ecbnh lu\u1eadt Beer\u2013Bouguer\u2013Lambert, \u0111\u1ed9 d\u00e0y quang h\u1ecdc v\u00e0 "
           "\u0111\u1ed9 truy\u1ec1n qua, ph\u01b0\u01a1ng tr\u00ecnh Schwarzschild, h\u00e0m tr\u1ecdng s\u1ed1, b\u00e0i to\u00e1n thu\u1eadn/ngh\u1ecbch v\u00e0 \u01b0\u1edbc "
           "l\u01b0\u1ee3ng t\u1ed1i \u01b0u."),
}

# --------------------------------------------------------------------- the "real in-slide questions" source
# build/real_slide_questions.py is owned and populated by a separate, parallel build step that
# reads the slides and verifies which text is an actual printed question (e.g. "Q: ...",
# "Exercise #1:") -- see the schema sketch in its expected top-of-file comment once it exists:
#   REAL_Q = [{"id": "r001", "lec": "L1", "slide": 38, "topic": "soundings",
#              "q": ["EN", "VI"], "answer": ["EN", "VI"], "essential": [38], "supporting": [37]}, ...]
# Until it exists, STUB_REAL_Q below (CLEARLY marked fabricated, slide=1 of each lecture, so it
# is always a valid id) stands in, so the map section, the depth filter, both views, the toolbar
# and the language switch can all be built and tested now. Delete STUB_REAL_Q (or just let the
# try/except below prefer the real module) once build/real_slide_questions.py lands -- no other
# change to this file should be needed.
STUB_REAL_Q = [
    dict(id="r-STUB-%s" % lec, lec=lec, slide=1, topic="stub", essential=[1], supporting=[],
         q=("[PLACEHOLDER -- TODO: build/real_slide_questions.py] A real in-slide question of %s "
            "will appear here once that file exists." % lec,
            "[CH\u1ed6 TR\u1ed0NG -- TODO: build/real_slide_questions.py] M\u1ed9t c\u00e2u h\u1ecfi th\u1eadt in tr\u00ean "
            "slide c\u1ee7a %s s\u1ebd hi\u1ec7n \u1edf \u0111\u00e2y khi file \u0111\u00f3 t\u1ed3n t\u1ea1i." % lec),
         answer=("[PLACEHOLDER] Not a real question yet -- fabricated for testing only.",
                 "[CH\u1ed6 TR\u1ed0NG] Ch\u01b0a ph\u1ea3i c\u00e2u h\u1ecfi th\u1eadt -- ch\u1ec9 d\u1ef1ng \u0111\u1ec3 ki\u1ec3m th\u1eed."))
    for lec in LECS
]


def real_questions():
    """(items, is_stub). Prefers the real, verified build/real_slide_questions.py; falls back to
    the fabricated stub above so this script never blocks on that parallel build step."""
    try:
        import real_slide_questions as RQ  # noqa
        return list(RQ.REAL_Q), False
    except ImportError:
        return list(STUB_REAL_Q), True


def topic_label(topic):
    """(EN, VI) display name for a topic slug: the curated names in question_map_lib.TOPIC_NAMES
    when known (so far only L1's), else a humanised fallback (this is a navigation label, not
    slide content, so a same-text EN/VI fallback is acceptable)."""
    if topic in QML.TOPIC_NAMES:
        return QML.TOPIC_NAMES[topic]
    label = topic.replace("-", " ").replace("_", " ").strip()
    label = (label[:1].upper() + label[1:]) if label else label
    return (label, label)


def lec_data(lec):
    import importlib
    return importlib.import_module("lec%s_data" % lec[1:])


def bi(en, vi):
    return '<span class="l-en">%s</span><span class="l-sep"> &middot; </span><span class="l-vi">%s</span>' % (en, vi)


def esc(s):
    return html.escape(s, quote=False)


def scripts(en_html, vi_html):
    """One EN + VI pair, wrapped in .scp at BUILD time (not at page-load time like
    _shared/lectures.js's wrapScpPairs, since this page's full DOM is produced here) so the
    existing [data-lec=side] .scp CSS grid (lectures.css) lays them out side by side for free."""
    return ('<div class="scp"><div class="sc en" lang="en"><span class="lab">EN</span>%s</div>'
            '<div class="sc vi" lang="vi"><span class="lab">VI</span>%s</div></div>' % (en_html, vi_html))


MARK = "<div class='ex'>"


def split_ex(h):
    """Same convention as every gen_lectureN.py: an exercise is authored as a '<div class='ex'>
    ...</div>' suffix appended directly onto a slide's en/vi narration string."""
    i = h.find(MARK)
    return (h, None) if i == -1 else (h[:i], h[i:])


# --------------------------------------------------------------------- slide & head cards
def slide_item(lec, s, roles):
    n, v = s["n"], LVLN[s["lvl"]]
    title_en, title_vi = s["title"]
    img = "../lectures/img/%s/%03d.webp" % (lec, n)
    en_main, en_ex = split_ex(s["en"])
    vi_main, vi_ex = split_ex(s["vi"])
    star, (lvl_en, lvl_vi) = STARS[v], LVL_NAME[v]
    topics = sorted(roles.get((lec, n), []))
    qchip = ""
    if topics:
        links = " ".join(
            '<a class="modchip" href="#qmap-%s-%s" title="%s">%s<span class="l-sep"> / </span>'
            '<span class="l-vi">%s</span></a>' % (lec, t, esc(topic_label(t)[0]), esc(topic_label(t)[0]), esc(topic_label(t)[1]))
            for t in topics)
        qchip = '<p class="muted qlink">&#8618; %s %s</p>' % (bi("Question map:", "B\u1ea3n \u0111\u1ed3 c\u00e2u h\u1ecfi:"), links)
    head = ('<div class="lhead"><span class="num">Slide %d</span>'
            '<a class="perma" href="#%s-s%d" title="Permalink to this slide">#</a>'
            '<h3>%s</h3><span class="lvl v%d">%s %s</span>'
            '<a class="secchip" href="#%s" title="Section head">%s</a>'
            '<a class="mapback" href="#qmap" title="Back to the question map">&uarr; %s</a>'
            '<a class="wt" href="../lectures/%s.html#s%d" title="Open in the lecture walkthrough page">&#8599; %s</a></div>'
            % (n, lec, n, bi(esc(title_en), esc(title_vi)), v, star, bi(lvl_en, lvl_vi), lec, lec,
               bi("Question map", "B\u1ea3n \u0111\u1ed3 c\u00e2u h\u1ecfi"), lec, n, bi("Walkthrough", "Gi\u1ea3ng b\u00e0i")))
    pic = ('<a class="lpic" href="%s" target="_blank" rel="noopener" title="Open the picture in a new tab">'
           '<img loading="lazy" decoding="async" width="1280" height="960" src="%s" alt="%s"></a>'
           % (img, img, esc("Slide %d: %s" % (n, title_en))))
    text = '<div class="ltext">%s%s</div>' % (scripts(en_main, vi_main), qchip)
    ex_block = ""
    if en_ex and vi_ex:
        assert en_ex.endswith("</div>") and vi_ex.endswith("</div>"), (lec, n)
        en_inner, vi_inner = en_ex[len(MARK):-len("</div>")], vi_ex[len(MARK):-len("</div>")]
        ex_block = '<div class="ex">%s</div>' % scripts(en_inner, vi_inner)
    return ('<section class="item lslide" id="%s-s%d" data-kind="slide" data-v="%d" data-sec="%s" data-n="%d">'
            '%s<div class="lgrid">%s%s</div>%s</section>' % (lec, n, v, lec, n, head, pic, text, ex_block))


def head_item(lec, slides):
    counts = collections.Counter(LVLN[s["lvl"]] for s in slides)
    n_ex = sum(s["en"].count("class='ex'") for s in slides)
    title_en, title_vi = LEC_TITLE[lec]
    blurb_en, blurb_vi = LEC_BLURB[lec]
    first_n = slides[0]["n"]
    return ('<section class="item sechead" id="%s" data-kind="head" data-v="3" data-sec="%s">'
            '<div class="secnum">%s %s %s</div><h2>%s &middot; %s</h2>'
            '<div class="secstat"><span class="lvl v3">\u2605\u2605\u2605 %d</span> <span class="lvl v2">\u2605\u2605 %d</span> '
            '<span class="lvl v1">\u2605 %d</span> <span class="muted">%s &middot; %d %s</span></div>'
            '<p class="secjump"><a href="#%s-s%d">%s</a> &middot; <a href="../lectures/%s.html">%s &#8599;</a> &middot; '
            '<a href="#qmap-%s">%s</a> &middot; <a href="#qmap">&uarr; %s</a></p>'
            '<div class="sc en" lang="en"><span class="lab">EN</span><p>%s</p></div>'
            '<div class="sc vi" lang="vi"><span class="lab">VI</span><p>%s</p></div></section>'
            % (lec, lec, bi("Lecture", "B\u00e0i gi\u1ea3ng"), lec[1:], bi("of 6", "tr\u00ean 6"),
               lec, bi(esc(title_en), esc(title_vi)), counts[3], counts[2], counts[1],
               bi("slides", "slide"), n_ex, bi("exercises", "b\u00e0i t\u1eadp"),
               lec, first_n, bi("first slide", "slide \u0111\u1ea7u"), lec,
               bi("open the walkthrough page", "m\u1edf trang gi\u1ea3ng b\u00e0i"),
               lec, bi("this lecture in the question map", "b\u00e0i n\u00e0y trong b\u1ea3n \u0111\u1ed3 c\u00e2u h\u1ecfi"),
               bi("Question map", "B\u1ea3n \u0111\u1ed3 c\u00e2u h\u1ecfi"), esc(blurb_en), esc(blurb_vi)))


def slide_badge(lec, n, levels):
    v = levels.get((lec, n), 1)
    return ('<a class="modchip v%d" href="#%s-s%d" title="%s">%s%d</a>'
            % (v, lec, n, esc("p.%d %s" % (n, STARS[v])), STARS[v], n))


# --------------------------------------------------------------------- the question map (first item)
def real_q_html(it):
    ess = sorted(it.get("essential") or [it["slide"]])
    links = " ".join('<a class="modchip" href="#%s-s%d">slide %d</a>' % (it["lec"], n, n) for n in ess)
    return ('<div class="ex" id="rq-%s"><div class="exh">%s %s<span class="tag okt">%s</span></div>'
            '<p>%s</p><details class="sol"><summary>%s</summary>'
            '<div class="sc en" lang="en"><span class="lab">EN</span><p>%s</p></div>'
            '<div class="sc vi" lang="vi"><span class="lab">VI</span><p>%s</p></div>'
            '<p class="muted">%s %s</p></details></div>'
            % (it["id"], bi("In-slide question", "C\u00e2u h\u1ecfi trong slide"), it["id"], esc(it["topic"]),
               bi(it["q"][0], it["q"][1]), bi("Answer", "\u0110\u00e1p \u00e1n"), it["answer"][0], it["answer"][1],
               bi("Slide", "Slide"), links))


def map_item(levels):
    real_q, is_stub = real_questions()
    lec_sections = []
    for lec in LECS:
        its = [it for it in real_q if it["lec"] == lec]
        topics = sorted({it["topic"] for it in its}, key=lambda t: min(i["slide"] for i in its if i["topic"] == t))
        topic_html = []
        for t in topics:
            t_items = [i for i in its if i["topic"] == t]
            ess = sorted({n for i in t_items for n in (i.get("essential") or [i["slide"]])})
            sup = sorted({n for i in t_items for n in (i.get("supporting") or [])} - set(ess))
            name_en, name_vi = topic_label(t)
            q_html = "".join(real_q_html(i) for i in sorted(t_items, key=lambda i: i["id"]))
            topic_html.append(
                '<div class="qtopic" id="qmap-%s-%s"><h4>%s</h4>'
                '<p><b>%s</b> %s</p><p><b>%s</b> %s</p>%s</div>'
                % (lec, t, bi(esc(name_en), esc(name_vi)),
                   bi("Essential slides:", "Slide thi\u1ebft y\u1ebfu:"),
                   "".join(slide_badge(lec, n, levels) for n in ess) or "&ndash;",
                   bi("Supporting:", "H\u1ed7 tr\u1ee3:"),
                   "".join(slide_badge(lec, n, levels) for n in sup) or "&ndash;", q_html))
        title_en, title_vi = LEC_TITLE[lec]
        lec_sections.append(
            '<details class="qlecsec" id="qmap-%s" open><summary><b>%s</b> &middot; %s</summary>%s</details>'
            % (lec, lec, bi(esc(title_en), esc(title_vi)), "".join(topic_html) or '<p class="muted">(no topics)</p>'))
    stub_notice = ""
    if is_stub:
        stub_notice = (
            '<p class="stubnotice"><b>TODO</b> &middot; %s</p>'
            % bi("build/real_slide_questions.py does not exist yet: the questions below are "
                 "FABRICATED placeholders (slide 1 of each lecture) so the rest of the deck -- "
                 "depth filter, both views, toolbar, language switch -- could be built and "
                 "tested without waiting. They will be replaced automatically once that file is "
                 "built (no change needed here).",
                 "build/real_slide_questions.py ch\u01b0a t\u1ed3n t\u1ea1i: c\u00e1c c\u00e2u h\u1ecfi d\u01b0\u1edbi \u0111\u00e2y l\u00e0 "
                 "GI\u1ea2 \u0110\u1ecaNH (slide 1 c\u1ee7a m\u1ed7i b\u00e0i) \u0111\u1ec3 ph\u1ea7n c\u00f2n l\u1ea1i c\u1ee7a trang -- b\u1ed9 l\u1ecdc "
                 "\u0111\u1ed9 s\u00e2u, hai c\u00e1ch xem, thanh c\u00f4ng c\u1ee5, chuy\u1ec3n ng\u00f4n ng\u1eef -- c\u00f3 th\u1ec3 d\u1ef1ng v\u00e0 "
                 "ki\u1ec3m th\u1eed m\u00e0 kh\u00f4ng ph\u1ea3i ch\u1edd. Ch\u00fang s\u1ebd \u0111\u01b0\u1ee3c thay th\u1ebf t\u1ef1 \u0111\u1ed9ng khi file \u0111\u00f3 "
                 "\u0111\u01b0\u1ee3c d\u1ef1ng (kh\u00f4ng c\u1ea7n s\u1eeda g\u00ec \u1edf \u0111\u00e2y)."))
    return ('<section class="item exmap" id="qmap" data-kind="map" data-v="3" data-sec="map">'
            '<div class="secnum">%s</div><h2>%s</h2>'
            '<p>%s</p>%s<div class="mapgrid">%s</div></section>'
            % (bi("START HERE", "B\u1eaeT \u0110\u1ea6U T\u1eea \u0110\u00c2Y"),
               bi("Question map: the lecturer's own in-slide questions, by lecture and topic",
                  "B\u1ea3n \u0111\u1ed3 c\u00e2u h\u1ecfi: c\u00e2u h\u1ecfi gi\u1ea3ng vi\u00ean in tr\u00ean slide, theo b\u00e0i v\u00e0 ch\u1ee7 \u0111\u1ec1"),
               bi("This is not an exam map (RSA keeps no archived real exam, see written.html): it "
                  "groups the questions the lecturer printed directly on the slides (e.g. \u201cQ: ...\u201d), "
                  "by lecture then by topic, with links to the exact slide. This mapping was read by "
                  "the page's builder, not approved by the instructor -- spot-check it.",
                  "\u0110\u00e2y kh\u00f4ng ph\u1ea3i b\u1ea3n \u0111\u1ed3 \u0111\u1ec1 thi (RSA kh\u00f4ng l\u01b0u \u0111\u1ec1 thi th\u1eadt, xem written.html): "
                  "n\u00f3 nh\u00f3m c\u00e1c c\u00e2u h\u1ecfi gi\u1ea3ng vi\u00ean in tr\u1ef1c ti\u1ebfp tr\u00ean slide (vd \u201cQ: ...\u201d), theo b\u00e0i r\u1ed3i "
                  "theo ch\u1ee7 \u0111\u1ec1, k\u00e8m li\u00ean k\u1ebft t\u1edbi \u0111\u00fang slide. B\u1ea3n \u00e1nh x\u1ea1 n\u00e0y do ng\u01b0\u1eddi d\u1ef1ng trang \u0111\u1ecdc, "
                  "ch\u01b0a ph\u1ea3i gi\u1ea3ng vi\u00ean duy\u1ec7t -- h\u00e3y t\u1ef1 r\u00e0 l\u1ea1i."),
               stub_notice, "".join(lec_sections)))


# --------------------------------------------------------------------- toolbar, minimap, page shell
def btn(v, scum):
    en, vi = LVL_NAME[v]
    return ('<button type="button" class="dbtn v%d" data-lvl="%d" title="%d slides"><span class="dstar">%s</span> '
            '<b>%s</b><small>%d %s</small></button>' % (v, v, scum[v], STARS[v], bi(en, vi), scum[v], bi("slides", "slide")))


def build():
    mods = {lec: lec_data(lec) for lec in LECS}
    slides_by = {lec: mods[lec].SLIDES for lec in LECS}
    levels = {(lec, s["n"]): LVLN[s["lvl"]] for lec in LECS for s in slides_by[lec]}

    real_q, is_stub = real_questions()
    roles = collections.defaultdict(set)
    for it in real_q:
        for n in (it.get("essential") or [it["slide"]]):
            roles[(it["lec"], n)].add(it["topic"])

    items, cells = [map_item(levels)], []
    tot = collections.Counter()
    nslides = 0
    for lec in LECS:
        slides = slides_by[lec]
        items.append(head_item(lec, slides))
        cells.append('<span class="mapsec"><a class="mapname" href="#%s" title="Section %s">%s</a>' % (lec, lec, lec)
                      + "".join('<a class="cell v%d" data-v="%d" href="#%s-s%d" title="%s"></a>'
                                % (LVLN[s["lvl"]], LVLN[s["lvl"]], lec, s["n"], esc("%s p.%d %s %s" % (lec, s["n"], STARS[LVLN[s["lvl"]]], s["title"][0])))
                                for s in slides) + "</span>")
        for s in slides:
            items.append(slide_item(lec, s, roles))
            tot[LVLN[s["lvl"]]] += 1
            nslides += 1

    scum = {3: tot[3], 2: tot[3] + tot[2], 1: nslides}
    depth = "".join(btn(v, scum) for v in (3, 2, 1))
    toolbar = ('<div id="tb" class="utb">'
               '<div class="grp g0"><a class="mapbtn" href="#qmap" title="Jump to the question map, the first item of the deck">\u2605 %s</a>'
               '<button type="button" id="tbtoggle" class="tbtoggle" aria-expanded="true" aria-controls="tb" '
               'title="Hide or show the controls so that they do not cover the slide"><span class="tbh">\u25b2 %s</span><span class="tbs">\u25bc %s</span></button></div>'
               '<div class="grp g1"><span class="gl">\u2460 %s</span>%s</div>'
               '<div class="grp g2"><span class="gl">\u2461 %s</span><button type="button" data-view="scroll">%s</button>'
               '<button type="button" data-view="slide">%s (\u2190 \u2192)</button></div>'
               '<div class="grp g3"><span class="gl">\u2462 %s</span><button type="button" data-lang-set="en">EN</button>'
               '<button type="button" data-lang-set="both">EN + VI</button>'
               '<button type="button" data-lang-set="side" title="English on the left, Vietnamese on the right">EN \u2016 VI</button>'
               '<button type="button" data-lang-set="vi">VI</button></div>'
               '<div class="grp g4"><span class="gl">\u2463 %s</span><button type="button" id="usolall" title="Open or close every answer">%s</button></div>'
               '<div class="grp g5"><span id="shown" class="shown" aria-live="polite"></span></div></div>'
               % (bi("Question map", "B\u1ea3n \u0111\u1ed3 c\u00e2u h\u1ecfi"), bi("Hide controls", "\u1ea8n thanh \u0111i\u1ec1u khi\u1ec3n"),
                  bi("Show controls", "Hi\u1ec7n thanh \u0111i\u1ec1u khi\u1ec3n"), bi("DEPTH", "\u0110\u1ed8 S\u00c2U"), depth,
                  bi("VIEW", "C\u00c1CH XEM"), bi("Scroll all", "Cu\u1ed9n c\u1ea3 trang"), bi("One at a time", "T\u1eebng slide"),
                  bi("LANGUAGE", "NG\u00d4N NG\u1eef"), bi("ANSWERS", "\u0110\u00c1P \u00c1N"), bi("Answers", "L\u1eddi gi\u1ea3i")))
    howto = ('<div class="howto"><b class="t">%s</b><ol>'
             '<li><b>%s</b>: %s</li><li><b>%s</b>: %s</li><li><b>%s</b>: %s</li><li><b>%s</b>: %s</li></ol>'
             '<p class="muted">%s</p></div>'
             % (bi("How to use this page", "C\u00e1ch d\u00f9ng trang n\u00e0y"),
                bi("Depth", "\u0110\u1ed9 s\u00e2u"),
                bi(f"click <b>\u2605\u2605\u2605 Core</b> to keep only the {scum[3]} most important slides; "
                   f"<b>\u2605\u2605 Important</b> keeps {scum[2]}; <b>\u2605 Context</b> brings back all {nslides}.",
                   f"b\u1ea5m <b>\u2605\u2605\u2605 C\u1ed1t l\u00f5i</b> \u0111\u1ec3 ch\u1ec9 gi\u1eef {scum[3]} slide quan tr\u1ecdng nh\u1ea5t; "
                   f"<b>\u2605\u2605 Quan tr\u1ecdng</b> gi\u1eef {scum[2]}; <b>\u2605 B\u1ed5 tr\u1ee3</b> hi\u1ec7n l\u1ea1i c\u1ea3 {nslides}."),
                bi("View", "C\u00e1ch xem"),
                bi("<i>Scroll all</i> shows the whole deck on one page; <i>One at a time</i> shows one slide "
                   "with the arrow keys to move on.",
                   "<i>Cu\u1ed9n c\u1ea3 trang</i> hi\u1ec7n c\u1ea3 b\u1ed9 tr\u00ean m\u1ed9t trang; <i>T\u1eebng slide</i> hi\u1ec7n m\u1ed9t slide, "
                   "d\u00f9ng ph\u00edm m\u0169i t\u00ean \u0111\u1ec3 \u0111i ti\u1ebfp."),
                bi("Language", "Ng\u00f4n ng\u1eef"),
                bi("English, English + Vietnamese, <b>EN \u2016 VI side by side</b>, or Vietnamese -- the same "
                   "choice is remembered on the per-lecture walkthrough pages too.",
                   "Ti\u1ebfng Anh, ti\u1ebfng Anh + Vi\u1ec7t, <b>EN \u2016 VI c\u1ea1nh nhau</b>, ho\u1eb7c ti\u1ebfng Vi\u1ec7t -- l\u1ef1a "
                   "ch\u1ecdn n\u00e0y c\u0169ng \u0111\u01b0\u1ee3c nh\u1edb tr\u00ean c\u00e1c trang gi\u1ea3ng b\u00e0i t\u1eebng b\u00e0i."),
                bi("Answers", "\u0110\u00e1p \u00e1n"), bi("open every answer at once, or click one question at a time.",
                                                           "m\u1edf m\u1ecdi \u0111\u00e1p \u00e1n c\u00f9ng l\u00fac, ho\u1eb7c b\u1ea5m t\u1eebng c\u00e2u m\u1ed9t."),
                bi("The coloured strip below is a map of the whole deck: click a square to jump to that "
                   "slide, a section name for its head.",
                   "D\u1ea3i m\u00e0u b\u00ean d\u01b0\u1edbi l\u00e0 b\u1ea3n \u0111\u1ed3 c\u1ea3 b\u1ed9: b\u1ea5m m\u1ed9t \u00f4 \u0111\u1ec3 nh\u1ea3y t\u1edbi slide \u0111\u00f3, "
                   "t\u00ean ph\u1ea7n \u0111\u1ec3 t\u1edbi \u0111\u1ea7u ph\u1ea7n.")))
    minimap = ('<div id="map" class="umap" aria-label="Deck map"><div class="maplegend">'
               '<span class="lvl v3">\u2605\u2605\u2605</span> <span class="lvl v2">\u2605\u2605</span> <span class="lvl v1">\u2605</span> '
               '<span class="muted">%s</span></div>%s</div>'
               % (bi("click a square to jump", "b\u1ea5m m\u1ed9t \u00f4 \u0111\u1ec3 nh\u1ea3y t\u1edbi"), "".join(cells)))
    sect = ('<nav class="usec" aria-label="Sections"><b>%s:</b> <a class="chip m" href="#qmap">\u2605 %s</a>%s</nav>'
            % (bi("Lectures", "C\u00e1c b\u00e0i"), bi("Question map", "B\u1ea3n \u0111\u1ed3 c\u00e2u h\u1ecfi"),
               "".join('<a class="chip" href="#%s">%s</a>' % (lec, lec) for lec in LECS)))
    nav = ('<div id="unav" class="unav"><button type="button" id="uprev">\u25c0 %s</button><span id="upos">&ndash;</span>'
           '<input id="useek" type="range" min="0" max="0" value="0" aria-label="Position in the deck">'
           '<button type="button" id="unext">%s \u25b6</button></div>'
           '<a id="mapfab" class="mapfab" href="#qmap" title="Back to the question map">\u2605 <span class="fl">%s</span></a>'
           % (bi("Previous", "Tr\u01b0\u1edbc"), bi("Next", "Sau"), bi("Question map", "B\u1ea3n \u0111\u1ed3 c\u00e2u h\u1ecfi")))
    n_ex_all = sum(s["en"].count("class='ex'") for lec in LECS for s in slides_by[lec])
    body = ('<p class="crumbs"><a href="../index.html">Home</a> &rsaquo; <a href="../lectures/index.html">Lectures</a> &rsaquo; Ultimate deck</p>'
            '<h1>%s</h1><p class="lead">%s</p>%s%s%s%s<div id="stage">%s</div>%s'
            % (bi("Ultimate deck: all 6 lectures in one slide show", "B\u1ed9 ultimate: c\u1ea3 6 b\u00e0i gi\u1ea3ng trong m\u1ed9t b\u1ed9 slide"),
               bi(f"All {nslides} slides of the six RSA lectures with their bilingual walkthrough, joined "
                  f"in lecture order, plus {n_ex_all} exercises and a question map of the lecturer's own "
                  f"in-slide questions.",
                  f"C\u1ea3 {nslides} slide c\u1ee7a s\u00e1u b\u00e0i gi\u1ea3ng RSA k\u00e8m l\u1eddi gi\u1ea3ng song ng\u1eef, n\u1ed1i theo "
                  f"th\u1ee9 t\u1ef1 b\u00e0i gi\u1ea3ng, c\u00f9ng {n_ex_all} b\u00e0i t\u1eadp v\u00e0 b\u1ea3n \u0111\u1ed3 c\u00e2u h\u1ecfi gi\u1ea3ng vi\u00ean in "
                  f"tr\u00ean slide."),
               howto, toolbar, minimap, sect, "".join(items), nav))

    head = ('<link rel="icon" href="../assets/images/usth_logo.png">'
            '<script>(function(){try{var t=localStorage.getItem(\'site-theme\');if(t&&t!==\'light\')'
            'document.documentElement.setAttribute(\'data-theme\',t);var f=localStorage.getItem(\'site-font\');'
            'if(f)document.documentElement.style.fontSize=f}catch(e){}})();</script>'
            '<link rel="stylesheet" href="../_shared/common.css"><link rel="stylesheet" href="../_shared/usth_theme.css">'
            '<link rel="stylesheet" href="../_shared/rsa.css"><link rel="stylesheet" href="../_shared/vendor/katex/katex.min.css">'
            '<link rel="stylesheet" href="../_shared/lectures.css"><link rel="stylesheet" href="../_shared/ultimate.css">'
            '<script>(function(){try{var l=JSON.parse(localStorage.getItem(\'rsa:lec\')||\'null\');'
            'if(l===\'both\'||l===\'vi\'||l===\'side\')document.documentElement.setAttribute(\'data-lec\',l)}catch(e){}})();</script>')
    nav_html = ('<header class="top"><div class="wrap"><a class="brand" href="../index.html">'
                '<img src="../assets/images/usth_logo.png" alt="USTH"> RSA: Meteorological Aspects</a>'
                '<nav><a href="../index.html">Home</a><a href="../lectures/index.html">Lectures</a>'
                '<a href="../quiz.html">Quiz</a><a href="../written.html">Written</a><a href="../podcast/index.html">Podcast</a>'
                '<a href="../sources.html">Sources</a>'
                '<details class="menu"><summary>Appearance</summary><div class="pop">'
                '<button data-set-theme="light">Light</button><button data-set-theme="dark">Dark</button>'
                '<button data-set-theme="sepia">Sepia</button><hr>'
                '<button data-set-font="14px">Small text</button><button data-set-font="16px">Medium text</button>'
                '<button data-set-font="19px">Large text</button></div></details></nav></div></header>')
    html_out = ('<!doctype html><html lang="en"><head><meta charset="utf-8">'
                '<meta name="viewport" content="width=device-width,initial-scale=1">'
                '<title>Ultimate deck &middot; RSA: Meteorological Aspects &middot; USTH</title>'
                '<meta name="description" content="All 6 lectures, %d slides, in one deck with a depth filter, '
                'two view modes and a question map of the in-slide questions by lecture and topic">%s</head><body>%s'
                '<main class="wrap">%s</main>'
                '<footer class="foot"><div class="wrap">Self-study site for "RSA: Meteorological Aspects" '
                '(Remote Sensing of the Atmosphere), taught by Thanh Ngo-Duc, Department of Space and Earth '
                'Sciences, USTH. Slides belong to the lecturer and are shown here for study. Progress is '
                'stored only in this browser.</div></footer>'
                '<script src="../_shared/theme.js"></script><script src="../_shared/vendor/katex/katex.min.js"></script>'
                '<script src="../_shared/vendor/katex/auto-render.min.js"></script><script src="../_shared/lectures.js"></script>'
                '<script src="../_shared/ultimate.js"></script></body></html>'
                % (nslides, head, nav_html, body))

    out_dir = os.path.join(ROOT, "ultimate")
    os.makedirs(out_dir, exist_ok=True)
    out = os.path.join(out_dir, "index.html")
    with open(out, "w", encoding="utf-8") as f:
        f.write(html_out)
    print("ULTIMATE: wrote %s: %d bytes, %d slides (%d core, %d important, %d context), %d exercises, "
          "%d real in-slide questions%s"
          % (out, len(html_out), nslides, tot[3], tot[2], tot[1], n_ex_all, len(real_q),
             " (STUB -- build/real_slide_questions.py not found)" if is_stub else ""))
    return nslides


if __name__ == "__main__":
    build()
