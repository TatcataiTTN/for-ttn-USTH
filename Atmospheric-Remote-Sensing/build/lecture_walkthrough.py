# -*- coding: utf-8 -*-
"""Lecture walkthrough · Giảng bài theo slide gốc, for the lecture master of J. Cuesta (UPEC, Master Space 2026-2027, 233 pages) on the ARS site.
Standard: build-complete-self-study-system/references/22-lecture-walkthrough-standard.md.
The 233 pages are split into ten lectures (W1 ... W10) that follow the modules of the site; slide numbers are the page numbers of the deck.
Lecture files: build/lectures/ars_W1.py ... ars_W10.py (S = one slide, E = one exercise). This module checks them (every slide once, every image and the deck present,
every exercise check true) and writes site/lectures/index.html and site/lectures/W*.html with the site's own header and footer.
build_all.py calls build(); check_lecture.py checks one lecture without building anything."""
import html
import importlib
import os
import pathlib
import re
import sys

from PIL import Image

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent / "site"
sys.path.insert(0, str(HERE))
from lec_lib import fmt, run_check, LEVELS  # noqa: E402

DECK = "Lecture_Master_Space_Cuesta_2026_2027.pdf"
# lecture id, first page, last page, English title, Vietnamese title, ARS modules it feeds (ids of lib.MODULES)
CATALOGUE = [
    ("W1", 1, 17, "Atmosphere: pressure, layers, composition", "Khí quyển: áp suất, các lớp, thành phần", ["pb"]),
    ("W2", 18, 35, "Ozone and climate", "Ozone và khí hậu", ["pb"]),
    ("W3", 36, 52, "Troposphere and air quality: sinks and lifetimes", "Tầng đối lưu và chất lượng không khí: bể hấp thụ và thời gian sống", ["m1", "pb"]),
    ("W4", 53, 79, "Principle of remote sensing: spectra, orbits, geometries", "Nguyên lý viễn thám: phổ, quỹ đạo, hình học quan sát", ["m4", "m2"]),
    ("W5", 80, 107, "Radiative transfer, scattering and line profiles", "Truyền bức xạ, tán xạ và dạng vạch phổ", ["pa", "m2", "m7"]),
    ("W6", 108, 124, "Retrieval: DOAS, least squares and averaging kernels", "Phép lấy lại: DOAS, bình phương tối thiểu và hạt nhân trung bình", ["m3", "m5", "pa"]),
    ("W7", 125, 151, "Ozone from space: IASI and GOME-2", "Ozone từ không gian: IASI và GOME-2", ["pc", "m5"]),
    ("W8", 152, 185, "Aerosols: optical properties and passive sensing in the UV-visible", "Aerosol: tính chất quang học và quan sát thụ động ở UV-khả kiến", ["m6", "pc"]),
    ("W9", 186, 205, "Aerosols in the thermal infrared and the O₂ A band", "Aerosol ở hồng ngoại nhiệt và dải A của O₂", ["m8", "pc"]),
    ("W10", 206, 233, "Active sensing: lidar, applications, conclusions and exercises", "Viễn thám chủ động: lidar, ứng dụng, kết luận và bài tập", ["pl"]),
]

HOWTO = ("Open a lecture, share your screen and walk down the page: every card is one page of the lecture master of J. Cuesta (Master Space, UPEC), with what to say (English and Vietnamese), "
         "why the slide matters and exercises with hidden solutions. The ten lectures follow the modules of this site: each card names the module that uses the slide, and each module page links back "
         "to the cards. The buttons at the bottom right switch between English, English + Vietnamese and Vietnamese, and open every solution. Click a slide picture to view the deck full screen "
         "(← → to move, F for full screen, Esc to close). Slide numbers are the page numbers of the lecture PDF.",
         "Mở một bài giảng, chia sẻ màn hình rồi đi từ trên xuống: mỗi thẻ là một trang trong bài giảng master của J. Cuesta (Master Space, UPEC), kèm lời giảng (tiếng Anh và tiếng Việt), "
         "giá trị của slide và bài tập có lời giải ẩn. Mười bài giảng bám theo các module của site này: mỗi thẻ nêu module dùng slide đó, và mỗi trang module có liên kết ngược về các thẻ. "
         "Các nút ở góc dưới bên phải chuyển giữa tiếng Anh, tiếng Anh + tiếng Việt và tiếng Việt, và mở mọi lời giải. Bấm vào ảnh slide để xem cả bộ ở chế độ toàn màn hình "
         "(← → để chuyển, F toàn màn hình, Esc để đóng). Số slide là số trang của file PDF bài giảng.")

E = lambda s: html.escape(s, quote=False)


def bi(en, vi):
    return f'<span class="l-en">{en}</span><span class="l-sep"> · </span><span class="l-vi">{vi}</span>'


def F(text):
    """Light markdown (blank line = paragraph, '- ' = list, **bold**, *italic*); $...$ and $$...$$ are kept for KaTeX."""
    return fmt(text)


def inline(text):
    return re.sub(r"^<p>|</p>$", "", F(text))


def scripts(en, vi):
    return f'<div class="sc en" lang="en"><span class="lab">EN</span>{F(en)}</div><div class="sc vi" lang="vi"><span class="lab">VI</span>{F(vi)}</div>'


def entry(lid):
    return next(e for e in CATALOGUE if e[0] == lid)


def load(lid):
    path = HERE / "lectures" / f"ars_{lid}.py"
    if not path.exists():
        return None
    return importlib.import_module(f"lectures.ars_{lid}")


def lecture_of_page(n):
    return next(e[0] for e in CATALOGUE if e[1] <= n <= e[2])


def modules_info():
    import lib
    return {m[0]: m for m in lib.MODULES}


def module_chips(n, prefix="../"):
    """Chips for the modules whose lecture strip uses page n (lecture_pages.MODPAGES): the link from a slide to the module and back."""
    import lecture_pages as LP
    info = modules_info()
    out = []
    for mid, pages in LP.MODPAGES.items():
        if n in pages and mid != "p0":
            m = info[mid]
            out.append(f'<a class="modchip" href="{prefix}lessons/{m[1]}/index.html#lecpages" title="{E(m[3])}">{E(m[2].split(" · ")[0])}</a>')
    return "".join(out)


def walkthrough_links(mid, pages, prefix="../../"):
    """For a module page: links from its lecture pages to the cards of the walkthrough."""
    items = "".join(f'<a href="{prefix}lectures/{lecture_of_page(p)}.html#s{p}">p.{p}</a>' for p in pages)
    return (f'<p class="wtlinks"><b>Walkthrough of these slides</b> (script, why it matters, exercises): {items}</p>')


def check_lecture(lid, mod):
    """Coverage, images, deck and exercise checks. Returns (checked, conceptual) exercise counts."""
    _, first, last, *_ = entry(lid)
    pages = last - first + 1
    nums = [s["n"] for s in mod.SLIDES]
    assert nums == sorted(set(nums)), f"{lid}: list every slide once, in order"
    want = set(range(first, last + 1))
    assert not (want - set(nums)) and not (set(nums) - want), f"{lid}: missing slides {sorted(want - set(nums))}, unknown slides {sorted(set(nums) - want)}"
    assert mod.LECTURE["pages"] == pages, f"{lid}: LECTURE pages differ from the catalogue"
    for n in nums:
        assert (ROOT / "lectures" / "img" / lid / f"{n:03d}.webp").exists(), f"{lid}: image {n} missing"
    assert (ROOT / "lectures" / "pdf" / DECK).exists(), "deck PDF missing"
    done = todo = 0
    for s in mod.SLIDES:
        assert s["v"] in LEVELS and s["en"] and s["vi"] and all(s["t"]), f"{lid} slide {s['n']}: incomplete"
        for k, e in enumerate(s["ex"], 1):
            if run_check(e, f"{lid} slide {s['n']} exercise {k}"):
                done += 1
            else:
                todo += 1
    return done, todo


def slide_card(lid, s):
    n = s["n"]
    img = f"img/{lid}/{n:03d}.webp"
    with Image.open(ROOT / "lectures" / img) as im:
        w, h = im.size
    en, vi = s["t"]
    chips = module_chips(n)
    out = [f'<section class="lslide" id="s{n}"><div class="lhead"><span class="num">Slide {n}</span><h3>{bi(E(en), E(vi))}</h3><span class="lvl v{s["v"]}">{"★" * s["v"]} {bi(*LEVELS[s["v"]])}</span>{chips}</div>']
    out.append(f'<div class="lgrid"><a class="lpic" href="{img}" target="_blank" rel="noopener"><img loading="lazy" decoding="async" width="{w}" height="{h}" src="{img}" alt="{E(f"Slide {n}: {en}")}"></a><div class="ltext">{scripts(s["en"], s["vi"])}')
    if s["why"]:
        out.append(f'<div class="why"><b>{bi("Why it matters", "Giá trị")}:</b>{scripts(*s["why"])}</div>')
    out.append("</div></div>")
    for k, e in enumerate(s["ex"], 1):
        ans = bi(inline(e["a"][0]), inline(e["a"][1])) if isinstance(e["a"], tuple) else inline(e["a"])
        mark = f'<span class="tag okt">{bi("✓ checked by computer algebra", "✓ đã kiểm tra bằng máy")}</span>' if e["chk"] is not None else ""
        out.append(f'<div class="ex"><div class="exh">{bi("Exercise", "Bài tập")} {n}.{k} {mark}</div>{scripts(e["q"], e["qv"])}'
                   f'<details class="sol"><summary>{bi("Answer and solution", "Đáp án và lời giải")}</summary><p><b>{bi("Answer", "Đáp án")}:</b> {ans}</p>{scripts(e["s"], e["sv"])}</details></div>')
    out.append("</section>")
    return "".join(out)


LEC_HEAD = ('<link rel="stylesheet" href="../_shared/vendor/katex/katex.min.css"><link rel="stylesheet" href="../_shared/lectures.css">'
            "<script>(function(){try{var l=JSON.parse(localStorage.getItem('ars:lec')||'null');if(l==='both'||l==='vi')document.documentElement.setAttribute('data-lec',l)}catch(e){}})();</script>")
LEC_SCRIPTS = ["vendor/katex/katex.min.js", "vendor/katex/auto-render.min.js", "lectures.js"]


def lec_page(title, body, desc=""):
    import lib
    return lib.page(title, body, 1, desc=desc, scripts=LEC_SCRIPTS, extra_head=LEC_HEAD)


def lecture_page(lid, mod, prev, nxt):
    import lib
    L = mod.LECTURE
    en, vi = L["title"]
    _, first, last, _, _, mids = entry(lid)
    pages = last - first + 1
    info = modules_info()
    toc = "".join(f'<a class="v{s["v"]}" href="#s{s["n"]}"><b>{s["n"]}</b> {bi(E(s["t"][0]), E(s["t"][1]))}</a>' for s in mod.SLIDES)
    nex = sum(len(s["ex"]) for s in mod.SLIDES)
    links = (f'<a class="btn alt" href="{prev}.html">◀ {prev}</a>' if prev else "") + (f'<a class="btn alt" href="{nxt}.html">{nxt} ▶</a>' if nxt else "")
    fab = ('<div class="langfab" role="group" aria-label="Language"><button type="button" data-lang-set="en">EN</button><button type="button" data-lang-set="both">EN + VI</button>'
           f'<button type="button" data-lang-set="vi">VI</button><button type="button" id="solall" title="Open / close all solutions · Mở / đóng mọi lời giải">{bi("Solutions", "Lời giải")}</button></div>')
    modlinks = " ".join(f'<a class="modchip" href="../lessons/{info[m][1]}/index.html">{E(info[m][2])}</a>' for m in mids)
    body = (f'<p class="crumbs"><a href="../index.html">Home</a> › <a href="index.html">Lecture walkthrough</a> › {lid}</p>'
            f'<h1>{lid} · {bi(E(en), E(vi))}</h1>{scripts(*L["intro"])}'
            f'<div class="callout"><b class="t">{bi("Original slides", "Slide gốc")}</b><a href="pdf/{DECK}">{bi("Lecture master PDF (J. Cuesta, UPEC)", "PDF bài giảng master (J. Cuesta, UPEC)")}</a> · '
            f'<a href="pdf/{lid}-Lecture-script.pdf">{bi("Printable script (PDF, A4, EN + VI)", "Bản in lời giảng (PDF, A4, EN + VI)")}</a> · {bi("pages", "trang")} {first}–{last} ({pages} {bi("slides", "slide")})<br>'
            f'<b>{bi("Modules of this site", "Module của site này")}:</b> {modlinks}</div>'
            f'<div class="legend"><span class="lvl v3">★★★ {bi("Core", "Cốt lõi")}</span> <span class="lvl v2">★★ {bi("Important", "Quan trọng")}</span> <span class="lvl v1">★ {bi("Context", "Bổ trợ")}</span> '
            f'<span class="muted">· {nex} {bi("exercises attached", "bài tập kèm theo")}</span></div>'
            f'<details class="toc" open><summary>{bi("Slide list", "Danh sách slide")} ({pages})</summary><div class="tocgrid">{toc}</div></details>'
            f'{"".join(slide_card(lid, s) for s in mod.SLIDES)}<div class="row">{links}</div>{fab}')
    lib.write(f"lectures/{lid}.html", lec_page(f"{lid} · {en}", body, desc=f"Slide-by-slide walkthrough of pages {first}-{last} of the Cuesta lecture master: {en}"))


def build():
    """Write the lecture pages; returns (lectures built, exercises checked, exercises without a check)."""
    import lib
    mods = [(e[0], load(e[0])) for e in CATALOGUE]
    ids = [lid for lid, m in mods if m]
    if not ids:
        return 0, 0, 0
    info = modules_info()
    done = todo = 0
    cards = ""
    for lid, mod in mods:
        _, first, last, en, vi, mids = entry(lid)
        if not mod:
            cards += f'<div class="mod-card" style="opacity:.6"><b>{lid} · {bi(E(en), E(vi))}</b><span>{bi("Script in preparation", "Đang soạn lời giảng")}</span></div>'
            continue
        d, t = check_lecture(lid, mod)
        done += d
        todo += t
        i = ids.index(lid)
        lecture_page(lid, mod, ids[i - 1] if i else None, ids[i + 1] if i + 1 < len(ids) else None)
        nex = sum(len(s["ex"]) for s in mod.SLIDES)
        chips = " ".join(f'<span class="modchip">{E(info[m][2].split(" · ")[0])}</span>' for m in mids)
        cards += (f'<a class="mod-card" href="{lid}.html"><b>{lid} · {bi(E(en), E(vi))}</b><span>{bi("pages", "trang")} {first}–{last} · {last - first + 1} {bi("slides", "slide")} · {nex} {bi("exercises", "bài tập")}</span>'
                  f'<span>{chips}</span></a>')
    body = (f'<p class="crumbs"><a href="../index.html">Home</a> › Lecture walkthrough</p><h1>{bi("Lecture walkthrough", "Giảng bài theo slide gốc")}</h1>{scripts(*HOWTO)}'
            f'<div class="cards">{cards}</div>')
    lib.write("lectures/index.html", lec_page("Lecture walkthrough", body, desc="Every page of the Cuesta lecture master with a script, value level and exercises"))
    return len(ids), done, todo
