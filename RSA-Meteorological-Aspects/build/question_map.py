#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build lectures/L{n}-map.html: a "question map" for one lecture -- every MCQ/essay question
in data/bank.json for that lecture, grouped by topic, together with the slides that are its
real source (parsed from the bank's own `src` field -- see question_map_lib.py). This is the
RSA-sized answer to "exam map" (build-complete-self-study-system skill, 24.4): RSA has no
archived real exam, so instead of (exam question -> slide) this maps (topic -> slides ->
every bank question of that topic), grouped the way the bank itself already is.

Run: python3 question_map.py --lec L1   (only L1 has curated UPGRADES/CONSIDERED notes so far;
other lectures will render with those two tables saying "not reviewed yet for this lecture").
"""
import argparse
import os

from question_map_lib import TOPIC_NAMES, essential_slides_by_topic, items_for_lecture, load_bank, \
    supporting_slides_by_topic

HERE = os.path.dirname(__file__)
LEC_TITLE = {
    "L1": ("Satellite meteorology; Conventional Atmospheric soundings",
           "Khí tượng vệ tinh; Thám không khí quyển quy ước"),
}

LVL_LABEL = {
    "v3": ("&#9733;&#9733;&#9733;", "Core", "C&#7889;t l&#245;i"),
    "v2": ("&#9733;&#9733;", "Important", "Quan tr&#7885;ng"),
    "v1": ("&#9733;", "Context", "B&#7893; tr&#7907;"),
}

# Curated, human-read star-upgrade review (see references/24-ultimate-deck-and-exam-map.md 24.8
# in the build-complete-self-study-system skill for the general pattern). Each entry: lecture ->
# list of (slide, reason_en, reason_vi). Only L1 has been reviewed so far.
UPGRADES = {
    "L1": [
        (4, "Sole source of h01's correct answer (first satellite, Vanguard 2, 1959) -- a "
            "directly-tested fact, not background.",
            "Nguồn duy nhất cho đáp án đúng của h01 (vệ tinh đầu tiên, Vanguard 2, 1959) -- một "
            "sự kiện được hỏi trực tiếp, không chỉ là bối cảnh."),
        (5, "Sole source of h02 (Explorer VII, first radiation-budget measurement).",
            "Nguồn duy nhất cho h02 (Explorer VII, phép đo ngân sách bức xạ đầu tiên)."),
        (8, "Sole source of h05 (Nimbus-1 day/night mapping) and one of 3 slides e05's model "
            "answer depends on.",
            "Nguồn duy nhất cho h05 (bản đồ ngày/đêm Nimbus-1) và là 1 trong 3 slide đáp án mẫu "
            "của e05 phụ thuộc vào."),
        (10, "Sole source of h07 (Nimbus-3 SIRS, first temperature-profile retrieval).",
             "Nguồn duy nhất cho h07 (SIRS trên Nimbus-3, phép dò hồ sơ nhiệt độ đầu tiên)."),
        (16, "o03's quoted fact (\"one orbit in about 100 min\") is stated word-for-word on this "
             "slide, not slide 14 or 15 of the same p.14-16 range.",
             "Câu chữ o03 trích dẫn (\"một vòng quỹ đạo trong khoảng 100 phút\") nằm đúng nguyên "
             "văn ở slide này, không phải slide 14 hay 15 trong cùng khoảng p.14-16."),
        (25, "Sole source of m06 (RH~100% at high latitude despite low specific humidity) -- the "
             "slide even flags its own chart/question mismatch, which the MCQ's `why` discusses.",
             "Nguồn duy nhất cho m06 (RH~100% ở vĩ độ cao dù độ ẩm riêng thấp) -- slide còn tự "
             "nêu điểm lệch giữa biểu đồ và câu hỏi, chính là điều `why` của MCQ bàn tới."),
        (31, "Sole source of s01 (Lang station launch times) -- a literal fact stated on the "
             "slide, directly tested.",
             "Nguồn duy nhất cho s01 (giờ thả bóng trạm Láng) -- một sự kiện nêu thẳng trên "
             "slide, được hỏi trực tiếp."),
        (32, "Sole source of s02 (Stuve diagram, 1927, Georg Stuve).",
             "Nguồn duy nhất cho s02 (giản đồ Stuve, 1927, Georg Stuve)."),
        (55, "Sole source of TWO separate MCQs (s14, s22) about diagnosing this exact sounding's "
             "shallow-fog signature; the case now also has a real plotted Skew-T in "
             "practice/L1-01-skewt-hanoi-wyoming/.",
             "Nguồn duy nhất cho HAI MCQ riêng biệt (s14, s22) về chẩn đoán đặc trưng sương mù "
             "nông của chính sounding này; ca này nay còn có giản đồ Skew-T thật đã vẽ trong "
             "practice/L1-01-skewt-hanoi-wyoming/."),
    ],
}
CONSIDERED = {
    "L1": [
        (15, "Part of o03's p.14-16 range, but the exact quoted fact lives on slide 16 -- this "
             "slide (global GEO coverage map) is context for the same question, not its "
             "precise source. Left at Important.",
             "Nằm trong khoảng p.14-16 của o03, nhưng câu chữ trích dẫn chính xác nằm ở slide "
             "16 -- slide này (bản đồ phủ sóng GEO toàn cầu) là bối cảnh cho cùng câu hỏi, "
             "không phải nguồn chính xác. Giữ nguyên Important."),
        (52, "Source for s13, but s13 is explicitly a 3-way comparison across slides 52/53/54 "
             "(Fort Worth vs. Hanoi flood vs. Tucson) -- no single one of the three is uniquely "
             "essential. Left at Important.",
             "Nguồn cho s13, nhưng s13 là câu hỏi so sánh rõ ràng giữa 3 slide 52/53/54 (Fort "
             "Worth, Hà Nội ngập, Tucson) -- không slide nào trong 3 slide là thiết yếu riêng "
             "lẻ. Giữ nguyên Important."),
        (7, "Only inside e01's broad p.4-12 essay range (6 history milestones); essays cite a "
            "whole span, not one precise fact, so this alone is weak evidence for upgrading. "
            "Left at Context.",
            "Chỉ nằm trong khoảng essay rộng p.4-12 của e01 (6 mốc lịch sử); essay trích cả một "
            "khoảng, không chỉ đích danh 1 sự kiện, nên bằng chứng để nâng sao là yếu. Giữ "
            "nguyên Context."),
        (19, "Only inside e02's broad p.9,13-19 essay range; same reasoning as slide 7. Left at "
             "Context.",
             "Chỉ nằm trong khoảng essay rộng p.9,13-19 của e02; lý do như slide 7. Giữ nguyên "
             "Context."),
        (1, "FOUND TO BE A DATA BUG, not an upgrade candidate: o01/o04 used to cite 'L1 p.1' "
            "(the cover slide, which has no Kepler/TIROS/GEO content at all). Fixed at the "
            "source (build/gen_bank.py) to the slides that actually state these facts: o01 -> "
            "slide 6 (TIROS-1, 648 km, 98.76 min), o04 -> slide 13 (GEO altitude tied to "
            "matching Earth's rotation period). Both corrected slides were already Core.",
            "PHÁT HIỆN LÀ LỖI DỮ LIỆU, không phải ứng viên nâng sao: o01/o04 trước đây ghi "
            "nguồn 'L1 p.1' (slide bìa, không có nội dung Kepler/TIROS/GEO nào). Đã sửa tại "
            "nguồn (build/gen_bank.py) về đúng slide nêu các sự kiện này: o01 -> slide 6 "
            "(TIROS-1, 648 km, 98,76 phút), o04 -> slide 13 (độ cao GEO gắn với khớp chu kỳ "
            "quay Trái Đất). Cả hai slide sau khi sửa đều đã sẵn ★★★."),
    ],
}


def esc(s):
    return s


def slide_badge(lec, n, levels):
    lvl = levels.get(n, "v1")
    star, en_lvl, vi_lvl = LVL_LABEL[lvl]
    return (f'<a class="modchip {lvl}" href="{lec}.html#s{n}">{star} {n}. '
            f'<span class="l-en">{en_lvl}</span><span class="l-sep">/</span>'
            f'<span class="l-vi">{vi_lvl}</span></a>')


def render_mcq(it, lec):
    opts = "".join(
        f'<li{" class=\'right\'" if i == it["c"] else ""}>{esc(o[0])}'
        f'<span class="l-sep"> &middot; </span><span class="l-vi">{esc(o[1])}</span></li>'
        for i, o in enumerate(it["o"]))
    src_links = "".join(
        f'<a class="modchip" href="{lec}.html#s{n}">slide {n}</a> ' for n in it["slides"]
    ) if it["slides"] else '<a class="modchip" href="../practice/L1-01-skewt-hanoi-wyoming/index.html">practice page</a>'
    return (
        f'<div class="ex" id="q-{it["id"]}"><div class="exh">MCQ {it["id"]}'
        f'<span class="tag okt">{esc(it["topic"])}</span></div>'
        f'<p>{esc(it["q"][0])}<span class="l-sep"> &middot; </span><span class="l-vi">{esc(it["q"][1])}</span></p>'
        f'<ol style="margin:6px 0 6px 1.2em;padding:0">{opts}</ol>'
        f'<details class="sol"><summary>Answer and explanation <span class="l-sep"> &middot; </span>'
        f'<span class="l-vi">Đáp án và giải thích</span></summary>'
        f'<div class="sc en" lang="en"><span class="lab">EN</span><p>{esc(it["why"][0])}</p></div>'
        f'<div class="sc vi" lang="vi"><span class="lab">VI</span><p>{esc(it["why"][1])}</p></div>'
        f'<p class="muted">Source <span class="l-sep">/</span> Nguồn: {it.get("src","")} -- {src_links}</p>'
        f'</details></div>'
    )


def render_essay(it, lec):
    src_links = "".join(f'<a class="modchip" href="{lec}.html#s{n}">slide {n}</a> ' for n in it["slides"])
    return (
        f'<div class="ex" id="q-{it["id"]}"><div class="exh">Essay {it["id"]} ({it.get("pts","?")} pt)'
        f'<span class="tag okt">{esc(it["topic"])}</span></div>'
        f'<p>{esc(it["q"][0])}<span class="l-sep"> &middot; </span><span class="l-vi">{esc(it["q"][1])}</span></p>'
        f'<details class="sol"><summary>Model answer <span class="l-sep"> &middot; </span>'
        f'<span class="l-vi">Đáp án mẫu</span></summary>'
        f'<div class="sc en" lang="en"><span class="lab">EN</span>{it["model"][0]}</div>'
        f'<div class="sc vi" lang="vi"><span class="lab">VI</span>{it["model"][1]}</div>'
        f'<p class="muted">Source <span class="l-sep">/</span> Nguồn: {it.get("src","")} -- {src_links}</p>'
        f'</details></div>'
    )


def slide_levels(lec):
    n = int(lec[1:])
    mod = __import__(f"lec{n}_data")
    return {s["n"]: s["lvl"] for s in mod.SLIDES}


def build(lec):
    bank = load_bank()
    levels = slide_levels(lec)
    items = items_for_lecture(bank, lec)
    ess = essential_slides_by_topic(bank, lec)
    sup = supporting_slides_by_topic(bank, lec)
    topics = sorted(set(i["topic"] for i in items), key=lambda t: min(
        (i["slides"][0] if i["slides"] else 9999) for i in items if i["topic"] == t))

    seen_ids = set()
    sections = []
    outline_cards = []
    for t in topics:
        t_items = [i for i in items if i["topic"] == t]
        t_mcq = [i for i in t_items if i["kind"] == "mcq"]
        t_essay = [i for i in t_items if i["kind"] == "essay"]
        e_slides = ess.get(t, [])
        s_slides = sup.get(t, [])
        all_slides = sorted(set(e_slides) | set(s_slides))
        counts = {"v3": 0, "v2": 0, "v1": 0}
        for n in all_slides:
            counts[levels.get(n, "v1")] += 1
        name_en, name_vi = TOPIC_NAMES.get(t, (t, t))

        outline_cards.append(
            f'<a class="mod-card" href="#t-{t}">'
            f'<b><span class="l-en">{name_en}</span><span class="l-sep"> &middot; </span>'
            f'<span class="l-vi">{name_vi}</span></b>'
            f'<span>{len(t_mcq)} MCQ, {len(t_essay)} essay -- '
            f'{counts["v3"]}&#9733;&#9733;&#9733; / {counts["v2"]}&#9733;&#9733; / {counts["v1"]}&#9733; slides</span>'
            f'</a>')

        ess_badges = "".join(slide_badge(lec, n, levels) for n in e_slides) or "(none)"
        sup_badges = "".join(slide_badge(lec, n, levels) for n in s_slides) or "(none)"

        q_html = []
        for it in sorted(t_mcq, key=lambda i: i["id"]):
            q_html.append(render_mcq(it, lec))
            seen_ids.add((lec, "mcq", it["id"]))
        for it in sorted(t_essay, key=lambda i: i["id"]):
            q_html.append(render_essay(it, lec))
            seen_ids.add((lec, "essay", it["id"]))

        sections.append(f"""
<section class="lslide" id="t-{t}">
<div class="lhead"><h3><span class="l-en">{name_en}</span><span class="l-sep"> &middot; </span><span class="l-vi">{name_vi}</span></h3></div>
<p><b>Essential slides <span class="l-sep">/</span> Slide thiết yếu</b> (source of >=1 MCQ's exact answer): {ess_badges}</p>
<p><b>Supporting slides <span class="l-sep">/</span> Slide hỗ trợ</b> (only inside a broader essay range): {sup_badges}</p>
{"".join(q_html)}
</section>""")

    # anything with a non-numeric src (e.g. "Practice #1") still needs to be accounted for and
    # shown -- it was already rendered above inside its topic's loop (slides == [] -> practice
    # link), so just confirm coverage here.
    expected_ids = {(lec, "mcq", i["id"]) for i in bank["mcq"] if i["lec"] == lec} | \
                   {(lec, "essay", i["id"]) for i in bank["essay"] if i["lec"] == lec}
    missing = expected_ids - seen_ids
    extra = seen_ids - expected_ids
    assert not missing, f"question map is missing: {missing}"
    assert not extra, f"question map has extra/duplicate ids: {extra}"

    up_rows = "".join(
        f'<tr><td>{slide_badge(lec, n, levels)}</td>'
        f'<td><span class="l-en">{en}</span><span class="l-sep"><br></span><span class="l-vi">{vi}</span></td></tr>'
        for n, en, vi in UPGRADES.get(lec, [])) or '<tr><td colspan="2">(none)</td></tr>'
    con_rows = "".join(
        f'<tr><td>{slide_badge(lec, n, levels)}</td>'
        f'<td><span class="l-en">{en}</span><span class="l-sep"><br></span><span class="l-vi">{vi}</span></td></tr>'
        for n, en, vi in CONSIDERED.get(lec, [])) or '<tr><td colspan="2">(none)</td></tr>'

    title_en, title_vi = LEC_TITLE.get(lec, (lec, lec))
    html = f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{lec} question map &middot; RSA: Meteorological Aspects &middot; USTH</title><meta name="description" content="Which slides of {lec} are the real source of which bank question, grouped by topic">
<link rel="icon" href="../assets/images/usth_logo.png">
<script>(function(){{try{{var t=localStorage.getItem('site-theme');if(t&&t!=='light')document.documentElement.setAttribute('data-theme',t);var f=localStorage.getItem('site-font');if(f)document.documentElement.style.fontSize=f}}catch(e){{}}}})();</script>
<link rel="stylesheet" href="../_shared/common.css"><link rel="stylesheet" href="../_shared/usth_theme.css"><link rel="stylesheet" href="../_shared/rsa.css"><link rel="stylesheet" href="../_shared/lectures.css"><script>(function(){{try{{var l=JSON.parse(localStorage.getItem('rsa:lec')||'null');if(l==='both'||l==='vi'||l==='side')document.documentElement.setAttribute('data-lec',l)}}catch(e){{}}}})();</script></head><body>
<header class="top"><div class="wrap"><a class="brand" href="../index.html"><img src="../assets/images/usth_logo.png" alt="USTH"> RSA: Meteorological Aspects</a><nav><a href="../index.html">Home</a><a href="../lectures/index.html">Lectures</a><a href="../quiz.html">Quiz</a><a href="../written.html">Written</a><a href="../sources.html">Sources</a>
<details class="menu"><summary>Appearance</summary><div class="pop"><button data-set-theme="light">Light</button><button data-set-theme="dark">Dark</button><button data-set-theme="sepia">Sepia</button><hr><button data-set-font="14px">Small text</button><button data-set-font="16px">Medium text</button><button data-set-font="19px">Large text</button></div></details></nav></div></header>
<main class="wrap"><p class="crumbs"><a href="../index.html">Home</a> &rsaquo; <a href="index.html">Lectures</a> &rsaquo; {lec} &rsaquo; Question map</p>
<h1>{lec} <span class="l-en">question map</span><span class="l-sep"> &middot; </span><span class="l-vi">b&#7843;n &#273;&#7891; c&acirc;u h&#7887;i</span> &middot; <span class="l-en">{title_en}</span><span class="l-sep"> &middot; </span><span class="l-vi">{title_vi}</span></h1>
<div class="sc en" lang="en"><span class="lab">EN</span><p>This page is <b>not</b> an exam map (RSA keeps no archived real past exam, see <a href="../written.html">written.html</a>). It is a read of <a href="../data/bank.json">the question bank's own <code>src</code> field</a>, computer-grouped by topic: which slides are the exact source of which question, and which slides got promoted to &#9733;&#9733;&#9733; Core because they turned out to be the sole source of a specific fact a question tests. <b>This mapping was read by the page's builder, not approved by the instructor</b> -- spot-check it, don't take it as a guaranteed study shortcut.</p></div>
<div class="sc vi" lang="vi"><span class="lab">VI</span><p>Trang này <b>không phải</b> bản đồ đề thi (RSA không lưu đề thi thật năm trước, xem <a href="../written.html">written.html</a>). Đây là cách đọc <a href="../data/bank.json">field <code>src</code> sẵn có của ngân hàng câu hỏi</a>, máy nhóm theo chủ đề: slide nào là nguồn chính xác của câu hỏi nào, và slide nào được nâng lên &#9733;&#9733;&#9733; Core vì hoá ra là nguồn duy nhất của một sự kiện cụ thể mà một câu hỏi kiểm tra. <b>Bản ánh xạ này do người dựng trang đọc, chưa phải giảng viên duyệt</b> -- hãy tự rà lại, đừng coi là đường tắt ôn thi chắc chắn.</p></div>
<h2><span class="l-en">Outline</span><span class="l-sep"> &middot; </span><span class="l-vi">D&agrave;n &yacute;</span></h2>
<div class="cards">{"".join(outline_cards)}</div>
{"".join(sections)}
<h2><span class="l-en">Slides promoted to Core</span><span class="l-sep"> &middot; </span><span class="l-vi">Slide &#273;&#432;&#7907;c n&acirc;ng l&ecirc;n Core</span></h2>
<table class="tbl"><tbody>{up_rows}</tbody></table>
<h2><span class="l-en">Considered, kept as-is</span><span class="l-sep"> &middot; </span><span class="l-vi">&#272;&atilde; c&acirc;n nh&#7855;c, gi&#7919; nguy&ecirc;n</span></h2>
<table class="tbl"><tbody>{con_rows}</tbody></table>
</main>
<footer class="foot"><div class="wrap">Self-study site for "RSA: Meteorological Aspects" (Remote Sensing of the Atmosphere), taught by Thanh Ngo-Duc, Department of Space and Earth Sciences, USTH. This question map is generated from data/bank.json's own `src` field by build/question_map.py -- not instructor-approved, spot-check before relying on it.</div></footer>
<script src="../_shared/theme.js"></script><script src="../_shared/lectures.js"></script></body></html>"""

    out = os.path.join(HERE, "..", "lectures", f"{lec}-map.html")
    with open(out, "w", encoding="utf-8") as f:
        f.write(html)
    n_mcq = sum(1 for _, k, _ in seen_ids if k == "mcq")
    n_essay = sum(1 for _, k, _ in seen_ids if k == "essay")
    print(f"Wrote {out}: {len(html)} bytes, {len(topics)} topics, {n_mcq} mcq + {n_essay} essay "
          f"covered exactly once, {len(UPGRADES.get(lec, []))} upgrades, "
          f"{len(CONSIDERED.get(lec, []))} considered.")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--lec", default="L1")
    args = ap.parse_args()
    build(args.lec)
