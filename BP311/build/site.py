#!/usr/bin/env python3
"""BP311 site generator.

    python3 build/site.py               # build the site in place
    python3 build/site.py --root DIR    # build another tree (test fixtures kept outside the site)

Reads  build/lec{1a,1b,2}_data.py, data/bank_parts/*.json, data/books/*.json, data/review/book_slides.json, assets/slides/L{1,2}/s{n}.jpg
Writes data/bank.json, index.html, lectures/{index,L1,L2}.html, quiz.html, written.html, books.html, sources.html

Missing or broken input files only produce warnings (other parts may still be in progress);
build/check_site.py is the strict gate. Importing this module has no side effects, so other
builders may reuse page(), bi(), load_lecture() and load_bank().
"""
import argparse
import html
import json
import re
import runpy
import sys
from pathlib import Path
from urllib.parse import urlparse

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parent.parent

COURSE = "BP311"
SITE_NAME = "BP311: Molecular Epidemiology"
LECTURER = "Nguyen Quang Huy, PhD"
DEPT = "Department of Life Sciences, University of Science and Technology of Hanoi (USTH)"
UNVERIFIED = "CHƯA XÁC MINH"

LECTURES = {
    "L1": {
        "files": ["lec1a_data.py", "lec1b_data.py"], "slides": 87,
        "title": ["Molecular biology for studying molecular epidemiology of bacterial virulence and antibiotic resistance",
                  "Sinh học phân tử trong nghiên cứu dịch tễ học phân tử về độc lực và tính kháng kháng sinh của vi khuẩn"],
    },
    "L2": {
        "files": ["lec2_data.py"], "slides": 47,
        "title": ["Molecular epidemiology and evolution of antibiotic resistance in Mycobacterium tuberculosis",
                  "Dịch tễ học phân tử và tiến hoá tính kháng kháng sinh ở Mycobacterium tuberculosis"],
    },
}

NAV = [("index.html", "Home"), ("lectures/index.html", "Lectures"), ("quiz.html", "Quiz"),
       ("exam.html", "Mock exam"),
       ("written.html", "Written"), ("books.html", "Books"), ("ultimate/index.html", "Ultimate deck"),
       ("podcast/index.html", "Podcast"), ("sources.html", "Sources")]

LEVELS = {"v3": ("★★★", "Core", "Cốt lõi"), "v2": ("★★", "Important", "Quan trọng"),
          "v1": ("★", "Context", "Bổ trợ")}

WARNINGS = []


def warn(msg):
    WARNINGS.append(msg)
    print("WARN", msg, file=sys.stderr)


# ---------------------------------------------------------------- loading
def is_pair(x):
    return isinstance(x, (list, tuple)) and len(x) == 2 and all(isinstance(s, str) and s.strip() for s in x)


def load_lecture(root, lec):
    """-> {n: slide dict} for every slide the data files provide (invalid entries skipped)."""
    out = {}
    bdir = Path(root) / "build"
    for name in LECTURES[lec]["files"]:
        path = bdir / name
        if not path.exists():
            warn(f"{name}: not there yet")
            continue
        sys.path.insert(0, str(bdir))
        try:
            slides = runpy.run_path(str(path))["SLIDES"]
            for s in slides:
                n = s.get("n") if isinstance(s, dict) else None
                if not (isinstance(n, int) and 1 <= n <= LECTURES[lec]["slides"]):
                    warn(f"{name}: entry with bad slide number {n!r}")
                elif n in out:
                    warn(f"{name}: duplicate slide {n}")
                elif not (is_pair(s.get("title")) and isinstance(s.get("en"), str) and isinstance(s.get("vi"), str)):
                    warn(f"{name}: slide {n} lacks title/en/vi")
                else:
                    out[n] = s
        except Exception as e:  # a file that is still being written must not stop the build
            warn(f"{name}: cannot load ({type(e).__name__}: {e})")
        finally:
            sys.path.remove(str(bdir))
    return out


def valid_item(kind, it):
    if not isinstance(it, dict) or not all(isinstance(it.get(k), str) and it[k] for k in ("id", "lec", "topic", "src")):
        return False
    if not is_pair(it.get("q")):
        return False
    if kind == "mcq":
        o = it.get("o")
        return (isinstance(o, list) and len(o) == 4 and all(is_pair(x) for x in o)
                and type(it.get("c")) is int and 0 <= it["c"] <= 3 and is_pair(it.get("why")))
    r = it.get("rubric")
    return is_pair(it.get("model")) and isinstance(r, list) and bool(r) and all(is_pair(x) for x in r)


def load_bank(root):
    """Merge data/bank_parts/*.json -> {"topics":{}, "mcq":[], "essay":[]}."""
    bank = {"topics": {}, "mcq": [], "essay": []}
    seen = set()
    parts = sorted((Path(root) / "data" / "bank_parts").glob("*.json"))
    if not parts:
        warn("data/bank_parts: no part files yet")
    for p in parts:
        try:
            d = json.loads(p.read_text(encoding="utf-8"))
            for slug, name in d.get("topics", {}).items():
                if is_pair(name):
                    bank["topics"][slug] = list(name)
            for kind in ("mcq", "essay"):
                for it in d.get(kind, []):
                    if not valid_item(kind, it):
                        warn(f"{p.name}: invalid {kind} item {it.get('id') if isinstance(it, dict) else it!r}")
                    elif it["id"] in seen:
                        warn(f"{p.name}: duplicate id {it['id']}")
                    else:
                        seen.add(it["id"])
                        bank[kind].append(it)
        except Exception as e:
            warn(f"{p.name}: cannot load ({type(e).__name__}: {e})")
    return bank


# ---------------------------------------------------------------- html helpers
def bi(en, vi, sep=True):
    s = '<span class="l-sep"> &middot; </span>' if sep else ""
    return f'<span class="l-en">{en}</span>{s}<span class="l-vi" lang="vi">{vi}</span>'


def sc(en, vi):
    return (f'<div class="sc en" lang="en"><span class="lab">EN</span>{en}</div>'
            f'<div class="sc vi" lang="vi"><span class="lab">VI</span>{vi}</div>')


def plain(s):
    return html.escape(html.unescape(re.sub(r"<[^>]+>", "", s)), quote=True)


def money(s):
    """Keep currency such as US$ from being read as a KaTeX delimiter."""
    return s.replace("US$", "US<span>$</span>")


def page(path, title, desc, body, *, katex=False, lecture=False, scripts=()):
    """Full HTML document. path = site-relative output path (sets the ../ prefix)."""
    up = "../" * path.count("/")
    nav = "".join(f'<a href="{up}{h}"{" aria-current=" + chr(34) + "page" + chr(34) if h == path else ""}>{t}</a>'
                  for h, t in NAV)
    css = ["_shared/common.css", "_shared/usth_theme.css", "_shared/site.css"]
    js = ["_shared/theme.js"]
    if katex:
        css.append("_shared/vendor/katex/katex.min.css")
        js += ["_shared/vendor/katex/katex.min.js", "_shared/vendor/katex/auto-render.min.js"]
    early = ("<script>(function(){try{var d=document.documentElement,t=localStorage.getItem('bp311:theme'),"
             "f=localStorage.getItem('bp311:font');if(t&&t!=='light')d.setAttribute('data-theme',t);if(f)d.style.fontSize=f}"
             "catch(e){}})();</script>")
    if lecture:
        css.append("_shared/lectures.css")
        js.append("_shared/lectures.js")
        early += ("<script>(function(){try{var l=JSON.parse(localStorage.getItem('bp311:lec')||'null');"
                  "if(l==='both'||l==='vi'||l==='side')document.documentElement.setAttribute('data-lec',l)}catch(e){}})();</script>")
    js += list(scripts)
    links = "".join(f'<link rel="stylesheet" href="{up}{c}">' for c in css)
    tags = "".join(f'<script src="{up}{j}"></script>' for j in js)
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{plain(title)} · {SITE_NAME}</title><meta name="description" content="{plain(desc)}"><meta name="robots" content="noindex">
<link rel="icon" href="{up}assets/images/usth_logo.png">
{early}
{links}</head><body>
<header class="top"><div class="wrap"><a class="brand" href="{up}index.html"><img src="{up}assets/images/usth_logo.png" alt="USTH"> {SITE_NAME}</a><nav>{nav}
<details class="menu"><summary>Appearance</summary><div class="pop"><button data-set-theme="light">Light</button><button data-set-theme="dark">Dark</button><button data-set-theme="sepia">Sepia</button><hr><button data-set-font="14px">Small text</button><button data-set-font="16px">Medium text</button><button data-set-font="19px">Large text</button></div></details></nav></div></header>
<main class="wrap">
{body}
</main>
<footer class="foot"><div class="wrap">This is a self-study site for the {COURSE} course of the {DEPT}. The course is taught by {LECTURER}. The slides belong to the lecturer, and they are shown here so that you can study them. The explanations and questions were written with AI assistance, so they can contain mistakes; if you are in doubt, please check the slide and the cited sources, or ask the lecturer. Your progress is stored only in this browser.</div></footer>
{tags}</body></html>
"""


LANGFAB = ('<div class="langfab" role="group" aria-label="Language"><button type="button" data-lang-set="en">EN</button>'
           '<button type="button" data-lang-set="both">EN + VI</button>'
           '<button type="button" data-lang-set="side">EN ‖ VI</button>'
           '<button type="button" data-lang-set="vi">VI</button>'
           '<button type="button" id="solall" title="Open / close all solutions">' + bi("Solutions", "Lời giải") + "</button></div>")


def jpeg_size(path):
    try:
        b = path.read_bytes()
        i = 2
        while i + 9 < len(b) and b[i] == 0xFF:
            marker, size = b[i + 1], int.from_bytes(b[i + 2:i + 4], "big")
            if 0xC0 <= marker <= 0xCF and marker not in (0xC4, 0xC8, 0xCC):
                return int.from_bytes(b[i + 7:i + 9], "big"), int.from_bytes(b[i + 5:i + 7], "big")
            i += 2 + size
    except OSError:
        pass
    return None


# ---------------------------------------------------------------- lecture pages
def lvl_of(s):
    return s.get("lvl") if s and s.get("lvl") in LEVELS else "v1"


def slide_card(root, lec, n, s, textbook=()):
    img = f"assets/slides/{lec}/s{n}.jpg"
    size = jpeg_size(Path(root) / img)
    if size is None:
        warn(f"{img}: missing or unreadable")
    dims = f' width="{size[0]}" height="{size[1]}"' if size else ""
    title = s["title"] if s else [f"Slide {n}", f"Slide {n}"]
    head = f'<div class="lhead"><span class="num">Slide {n}</span><h3>{bi(*title)}</h3>'
    if s:
        star, en, vi = LEVELS[lvl_of(s)]
        head += f'<span class="lvl {lvl_of(s)}">{star} {bi(en, vi)}</span>'
    head += "</div>"
    pic = (f'<a class="lpic" href="../{img}" target="_blank" rel="noopener"><img loading="lazy" decoding="async"{dims} '
           f'src="../{img}" alt="Slide {n}: {plain(title[0])}"></a>')
    if not s:
        text = f'<div class="ltext"><p class="pending">{bi("The explanation for this slide is still being written.", "Lời giảng cho slide này đang được soạn.")}</p></div>'
        return f'<section class="lslide" id="s{n}">{head}<div class="lgrid">{pic}{text}</div>{slide_books(textbook)}</section>'
    text = sc(money(s["en"]), money(s["vi"]))
    if is_pair(s.get("why")):
        text += (f'<div class="why"><b>{bi("Why it matters", "Vì sao quan trọng")}</b>'
                 + sc(f'<p>{money(s["why"][0])}</p>', f'<p>{money(s["why"][1])}</p>') + "</div>")
    refs = [r for r in s.get("refs") or [] if isinstance(r, str) and r.startswith("http")]
    if refs:
        items = "".join(f'<li><a href="{html.escape(r)}" target="_blank" rel="noopener">{html.escape(r)}</a></li>' for r in refs)
        text += f'<details class="refs"><summary>Sources checked ({len(refs)})</summary><ol>{items}</ol></details>'
    exs = ""
    good = [e for e in s.get("ex") or [] if isinstance(e, dict) and is_pair(e.get("q")) and is_pair(e.get("sol"))]
    if len(good) != len(s.get("ex") or []):
        warn(f"{lec} slide {n}: malformed exercise skipped")
    for i, e in enumerate(good, 1):
        num = f" {i}" if len(good) > 1 else ""
        exs += (f'<div class="ex"><div class="exh">{bi("Exercise" + num, "Bài tập" + num)}</div>'
                + sc(f'<p>{money(e["q"][0])}</p>', f'<p>{money(e["q"][1])}</p>')
                + f'<details class="sol"><summary>{bi("Solution", "Lời giải")}</summary>'
                + sc(f'<div>{money(e["sol"][0])}</div>', f'<div>{money(e["sol"][1])}</div>') + "</details></div>")
    return (f'<section class="lslide" id="s{n}" data-lvl="{lvl_of(s)}">{head}<div class="lgrid">{pic}'
            f'<div class="ltext">{text}</div></div>{exs}{slide_books(textbook)}</section>')


def stats(lec, slides):
    core = sum(1 for s in slides.values() if lvl_of(s) == "v3")
    nex = sum(len(s.get("ex") or []) for s in slides.values())
    return {"total": LECTURES[lec]["slides"], "done": len(slides), "core": core, "ex": nex}


def lecture_page(root, lec, slides, textbook=None):
    textbook = textbook or {}
    meta, st = LECTURES[lec], stats(lec, slides)
    total = st["total"]
    ttl = meta["title"]
    toc = "".join(
        f'<a class="{lvl_of(slides.get(n))}" href="#s{n}"><b>{n}</b> '
        f'{bi(*(slides[n]["title"] if n in slides else ["Slide", "Slide"]))}</a>' for n in range(1, total + 1))
    others = "".join(f'<a href="{k}.html">{k}: {v["title"][0]}</a>' for k, v in LECTURES.items() if k != lec)
    legend = "".join(f'<span class="lvl {k}">{v[0]} {bi(v[1], v[2])}</span>' for k, v in LEVELS.items())
    body = (f'<p class="crumbs"><a href="../index.html">Home</a> › <a href="index.html">Lectures</a> › {lec}</p>'
            f'<h1>{lec} · {bi(ttl[0], ttl[1])}</h1>'
            + sc(f"<p>This lecture has {total} slides, and each of them has its own card. The slide numbers are the same as the page "
                 "numbers in the lecturer's PDF. Each card shows the original slide, explains it, and tells you how important it is. "
                 f"In this lecture, {st['core']} slides are marked as core, and there are {st['ex']} exercises whose solutions stay hidden "
                 "until you open them. You can change the language with the buttons at the bottom right. If you click a slide, it opens "
                 "in full screen, where the arrow keys move between slides, the F key switches full screen, and the Esc key closes the view. "
                 "Where a textbook question matches a slide, you will find it directly under that slide, together with the name of the book it comes from.</p>",
                 f"<p>Bài giảng này có {total} slide, và mỗi slide có một thẻ riêng. Số slide trùng với số trang trong file PDF của giảng viên. "
                 "Mỗi thẻ cho bạn xem slide gốc, giải thích nội dung và cho biết slide đó quan trọng đến mức nào. "
                 f"Trong bài này có {st['core']} slide được đánh dấu cốt lõi và {st['ex']} bài tập, lời giải được ẩn cho đến khi bạn mở ra. "
                 "Bạn có thể đổi ngôn ngữ bằng các nút ở góc dưới bên phải. Khi bạn bấm vào một slide, nó mở toàn màn hình; "
                 "bạn dùng phím mũi tên để chuyển slide, phím F để bật hoặc tắt toàn màn hình và phím Esc để đóng. "
                 "Nếu có câu hỏi giáo trình phù hợp với một slide, bạn sẽ thấy câu đó ngay dưới slide, kèm tên sách trích dẫn.</p>")
            + f'<p class="pdflink"><a class="btn" href="../assets/pdf/BP311-{lec}-lecture-script.pdf">'
              f'{bi("Download the printable PDF (slides with explanations)", "Tải bản PDF để in (slide kèm lời giảng)")}</a></p>'
            + f'<div class="legend">{legend}</div>'
            + f'<details class="toc"><summary>{bi(f"Table of contents ({total} slides)", f"Mục lục ({total} slide)")}</summary>'
              f'<div class="tocgrid">{toc}</div></details>'
            + "".join(slide_card(root, lec, n, slides.get(n), textbook.get((lec, n), ())) for n in range(1, total + 1))
            + f'<div class="modnav"><a href="index.html">All lectures</a>{others}</div>' + LANGFAB)
    return page(f"lectures/{lec}.html", f"{lec} {ttl[0]}", f"This page explains {COURSE} {lec} slide by slide.",
                body, katex=True, lecture=True,
                scripts=("_shared/books.js",) if any(k[0] == lec for k in textbook) else ())


def lectures_index(data):
    cards = ""
    for lec, slides in data.items():
        st, t = stats(lec, slides), LECTURES[lec]["title"]
        info = bi(f'This lecture has {st["total"]} slides, of which {st["core"]} are core slides, and it includes {st["ex"]} exercises.',
                  f'Bài này có {st["total"]} slide, trong đó có {st["core"]} slide cốt lõi, và kèm theo {st["ex"]} bài tập.')
        if not st["done"]:
            info = bi("The explanations for this lecture are still being written.", "Lời giảng của bài này đang được soạn.")
        cards += f'<a class="mod-card" href="{lec}.html"><b>{lec} · {bi(t[0], t[1])}</b><span>{info}</span></a>'
    body = ('<p class="crumbs"><a href="../index.html">Home</a> › Lectures</p>'
            f'<h1>{bi("Lecture walkthrough", "Giảng bài theo slide gốc")}</h1>'
            + sc("<p>Each walkthrough follows one of the lecturer's slide decks from the first slide to the last. For every slide, it gives an explanation and shows how important the slide is, and many slides also have a worked exercise.</p>",
                 "<p>Mỗi bài giảng đi theo một bộ slide của giảng viên, từ slide đầu đến slide cuối. Với mỗi slide, trang đưa ra lời giải thích và cho biết mức quan trọng, và nhiều slide còn có bài tập kèm lời giải.</p>")
            + f'<div class="cards">{cards}</div>' + LANGFAB)
    return page("lectures/index.html", "Lectures", f"These pages explain the {COURSE} lectures slide by slide.",
                body, katex=True, lecture=True)


# ---------------------------------------------------------------- textbook questions
BOOK_KEYS = ["wilson", "hatfull", "flint"]
STATUSES = {"contradicts": ("Contradicts", "Mâu thuẫn"), "partly": ("Partly supports", "Ủng hộ một phần"),
            "supports": ("Supports", "Ủng hộ")}
KINDS = {"original": ("Printed in the book", "In trong sách"), "supplementary": ("Supplementary", "Câu bổ sung")}


def valid_book_item(group, it):
    """group: 'mcq' or 'open'. Multiple-choice items have two or more options; c is one index or a list of indexes."""
    if not isinstance(it, dict) or not (isinstance(it.get("id"), str) and it["id"] and type(it.get("ch")) is int
                                        and str(it.get("page") or "").strip() and it.get("kind") in KINDS
                                        and is_pair(it.get("q"))):
        return False
    if group == "mcq":
        o, c = it.get("o"), it.get("c")
        if not (isinstance(o, list) and 2 <= len(o) <= 26 and all(is_pair(x) for x in o) and is_pair(it.get("why"))):
            return False
        cs = c if isinstance(c, list) else [c]
        return bool(cs) and all(type(i) is int and 0 <= i < len(o) for i in cs) and len(set(cs)) == len(cs)
    r = it.get("rubric")
    return is_pair(it.get("model")) and isinstance(r, list) and all(is_pair(x) for x in r)


def load_books(root):
    """-> list of {"key","book","chapters","mcq","open","map"} for the data/books files that can be used."""
    out, seen = [], set()
    for key in BOOK_KEYS:
        base = Path(root) / "data" / "books"
        raw = {}
        for name in (f"{key}.json", f"{key}_map.json"):
            try:
                data = json.loads((base / name).read_text(encoding="utf-8"))
                if not isinstance(data, dict):
                    raise ValueError("top level must be an object")
                raw[name] = data
            except FileNotFoundError:
                warn(f"data/books/{name}: not there yet")
            except Exception as e:
                warn(f"data/books/{name}: cannot load ({type(e).__name__}: {e})")
        d = raw.get(f"{key}.json")
        if d is None:
            continue
        meta = d.get("book") if isinstance(d.get("book"), dict) else {}
        if not meta.get("title"):
            warn(f"data/books/{key}.json: book.title is missing")
        book = {"key": key, "book": meta, "chapters": [], "mcq": [], "open": [], "map": {}}
        for ch in d.get("chapters") or []:
            if isinstance(ch, dict) and type(ch.get("n")) is int and is_pair(ch.get("title")):
                book["chapters"].append(ch)
            else:
                warn(f"data/books/{key}.json: invalid chapter entry")
        numbers = {ch["n"] for ch in book["chapters"]}
        for group in ("mcq", "open"):
            for it in d.get(group) or []:
                iid = it.get("id") if isinstance(it, dict) else it
                if not valid_book_item(group, it) or it["ch"] not in numbers:
                    warn(f"data/books/{key}.json: invalid {group} item {iid!r}")
                elif iid in seen:
                    warn(f"data/books/{key}.json: duplicate id {iid}")
                else:
                    seen.add(iid)
                    book[group].append(it)
        for iid, m in (raw.get(f"{key}_map.json") or {}).items():
            if isinstance(m, dict) and m.get("ch") in numbers and m.get("status") in STATUSES and is_pair(m.get("note")):
                book["map"][iid] = m
            else:
                warn(f"data/books/{key}_map.json: invalid entry {iid}")
        out.append(book)
    return out


def book_facts(meta):
    authors = meta.get("authors") or ""
    authors = ", ".join(map(str, authors)) if isinstance(authors, list) else str(authors)
    return ", ".join(html.escape(str(x)) for x in (authors, meta.get("edition"), meta.get("publisher"), meta.get("year")) if x)


def load_placement(root):
    """data/review/book_slides.json {item id: "L1 p.38" or null} -> {item id: (lecture, slide)}."""
    path = Path(root) / "data" / "review" / "book_slides.json"
    try:
        raw = json.loads(path.read_text(encoding="utf-8"))
        items = raw.items()
    except FileNotFoundError:
        warn("data/review/book_slides.json: not there yet")
        return {}
    except Exception as e:
        warn(f"data/review/book_slides.json: cannot load ({type(e).__name__}: {e})")
        return {}
    out = {}
    for iid, ref in items:
        if ref is None:
            continue
        m = re.fullmatch(r"(L[12]) p\.(\d+)(?:-(\d+))?", str(ref))
        if m and 1 <= int(m[2]) <= LECTURES[m[1]]["slides"]:
            out[iid] = (m[1], int(m[2]))
        else:
            warn(f"data/review/book_slides.json: bad slide reference for {iid}: {ref!r}")
    return out


def by_slide(books, placement):
    """-> {(lecture, slide): [(book, item), ...]} with the printed questions first."""
    out = {}
    for book in books:
        for it in book["mcq"] + book["open"]:
            where = placement.get(it["id"])
            if where:
                out.setdefault(where, []).append((book, it))
    for lst in out.values():
        lst.sort(key=lambda x: x[1]["kind"] != "original")
    return out


def slide_books(entries):
    if not entries:
        return ""
    body = ""
    for number, (book, it) in enumerate(entries, 1):
        title = str(book["book"].get("title") or book["key"])
        body += (book_mcq if "o" in it else book_open)(it, number, source=title)
    return f'<div class="slidebooks"><h4>{bi("Textbook questions for this slide", "Câu hỏi giáo trình cho slide này")}</h4>{body}</div>'


def slide_links(refs):
    out = []
    for r in refs or []:
        m = re.fullmatch(r"(L[12]) p\.(\d+)(?:-(\d+))?", str(r))
        if m:
            label = f"{m[1]} slide {m[2]}" + (f" to {m[3]}" if m[3] else "")
            out.append(f'<a href="lectures/{m[1]}.html#s{m[2]}">{label}</a>')
    return ", ".join(out)


def pair_p(p):
    return sc(f"<p>{money(p[0])}</p>", f"<p>{money(p[1])}</p>")


def origin(it, source=None, shown=None):
    ch, where = it["ch"], html.escape(str(it["page"]))
    ref = bi(f"Chapter {ch}, page {where}", f"Chương {ch}, trang {where}")
    if source:
        ref = f"<i>{html.escape(source)}</i>, " + bi(f"chapter {ch}, page {where}", f"chương {ch}, trang {where}")
    under = ""
    if shown:
        lec, n = shown
        under = f' · <a href="lectures/{lec}.html#s{n}">{bi(f"Also shown under {lec} slide {n}", f"Câu này cũng nằm dưới {lec} slide {n}")}</a>'
    return (f'<div class="bmeta"><span class="tag kind-{it["kind"]}">{bi(*KINDS[it["kind"]])}</span> '
            f'<span class="muted">{ref}</span>{under}</div>')


def book_mcq(it, number, source=None, shown=None):
    correct = it["c"] if isinstance(it["c"], list) else [it["c"]]
    opts = "".join(f'<button type="button" class="opt" data-k="{i}">{pair_p(o)}</button>' for i, o in enumerate(it["o"]))
    many = ""
    if len(correct) > 1:
        many = ('<p class="muted">' + bi("This question has more than one correct answer. Select all of them, and then check your answer.",
                                         "Câu này có nhiều hơn một đáp án đúng. Bạn hãy chọn tất cả rồi kiểm tra đáp án.")
                + '</p><button type="button" class="btn check">Check my answer</button>')
    answer = ", ".join(chr(65 + i) for i in sorted(correct))
    return (f'<div class="ex bq" data-id="{html.escape(it["id"])}" data-kind="{it["kind"]}" data-c="{",".join(map(str, correct))}">'
            f'<div class="exh">{bi(f"Multiple choice {number}", f"Trắc nghiệm {number}")}</div>{origin(it, source, shown)}{pair_p(it["q"])}'
            f'<div class="opts">{opts}</div>{many}<details class="sol"><summary>{bi("Answer and explanation", "Đáp án và giải thích")}</summary>'
            f'<p><b>{bi(f"The correct answer is {answer}.", f"Đáp án đúng là {answer}.")}</b></p>{pair_p(it["why"])}</details></div>')


def book_open(it, number, label="Open question", label_vi="Câu tự luận", source=None, shown=None):
    rubric = "".join(f'<li><label><input type="checkbox" data-r="{i}"> <span>{bi(money(r[0]), money(r[1]))}</span></label></li>'
                     for i, r in enumerate(it["rubric"]))
    if rubric:
        rubric = ('<p><b>' + bi("Tick the points that your own answer covered.", "Bạn hãy đánh dấu những ý mà câu trả lời của bạn đã nêu được.")
                  + f'</b></p><ul class="rub">{rubric}</ul>')
    return (f'<div class="ex bq" data-id="{html.escape(it["id"])}" data-kind="{it["kind"]}">'
            f'<div class="exh">{bi(f"{label} {number}", f"{label_vi} {number}")}</div>{origin(it, source, shown)}{pair_p(it["q"])}'
            f'<details class="sol"><summary>{bi("Model answer and self-check", "Đáp án mẫu và tự chấm")}</summary>'
            + sc(f'<div>{money(it["model"][0])}</div>', f'<div>{money(it["model"][1])}</div>') + rubric + "</details></div>")


def is_crossword(it):
    return it["q"][0].lstrip().lower().startswith("crossword clue")


def open_block(items, placed):
    """Open questions of one chapter; crossword clues get their own sub-heading after the rest."""
    plain_items = [i for i in items if not is_crossword(i)]
    clues = [i for i in items if is_crossword(i)]
    out = ""
    if plain_items:
        out += f'<h4>{bi("Open questions", "Câu hỏi tự luận")}</h4>' + "".join(book_open(i, k, shown=placed.get(i["id"])) for k, i in enumerate(plain_items, 1))
    if clues:
        out += (f'<h4>{bi("Crossword clues", "Gợi ý ô chữ")}</h4><p>'
                + bi("The book prints these clues as part of a crossword puzzle. Try to name the answer to each clue before you open the model answer.",
                     "Sách in các gợi ý này trong một trò chơi ô chữ. Bạn hãy thử nêu đáp án cho từng gợi ý trước khi mở đáp án mẫu.")
                + "</p>" + "".join(book_open(i, k, "Clue", "Gợi ý", shown=placed.get(i["id"])) for k, i in enumerate(clues, 1)))
    return out


def support_table(book, ch, items):
    rows = [(iid, m) for iid, m in book["map"].items() if m["ch"] == ch]
    if not rows:
        return ('<p class="muted">' + bi("No existing question of this site has been checked against this chapter yet.",
                                         "Chưa có câu hỏi nào của trang được đối chiếu với chương này.") + "</p>")
    order = list(STATUSES)
    rows.sort(key=lambda r: (order.index(r[1]["status"]), r[0]))
    count = {s: sum(1 for _, m in rows if m["status"] == s) for s in order}
    body = ""
    for iid, m in rows:
        it = items.get(iid)
        q = bi(money(it["q"][0]), money(it["q"][1])) if it else bi("This question is not in the current bank.", "Câu hỏi này không có trong ngân hàng hiện tại.")
        src = f'<div class="muted">{slide_links([it["src"]])}</div>' if it else ""
        pg = html.escape(str(m.get("page") or "?"))
        body += (f'<tr class="st-{m["status"]}"><td><code>{html.escape(iid)}</code>{src}</td><td>{q}</td>'
                 f'<td><span class="tag st">{bi(*STATUSES[m["status"]])}</span><div class="muted">{bi("Page " + pg, "Trang " + pg)}</div></td>'
                 f'<td>{bi(money(m["note"][0]), money(m["note"][1]))}</td></tr>')
    summary = bi(f'The questions of this site were compared with this chapter: it supports {count["supports"]} of them, partly supports {count["partly"]} and contradicts {count["contradicts"]}.',
                 f'Khi đối chiếu câu hỏi của trang với chương này, chương ủng hộ {count["supports"]} câu, ủng hộ một phần {count["partly"]} câu và mâu thuẫn với {count["contradicts"]} câu.')
    return (f'<details class="support"><summary>{summary}</summary><div class="scroll"><table class="tbl"><thead><tr>'
            f'<th>Question ID</th><th>Question</th><th>Result</th><th>Note</th></tr></thead><tbody>{body}</tbody></table></div></details>')


def books_page(books, bank, placed):
    items = {i["id"]: i for i in bank["mcq"] + bank["essay"]}
    toc, sections = "", ""
    for book in books:
        key = book["key"]
        title = html.escape(str(book["book"].get("title") or key))
        links, chapters = "", ""
        for ch in sorted(book["chapters"], key=lambda c: c["n"]):
            n, anchor = ch["n"], f"{key}-ch{ch['n']}"
            mcq = sorted((i for i in book["mcq"] if i["ch"] == n), key=lambda i: i["kind"] != "original")
            opn = sorted((i for i in book["open"] if i["ch"] == n), key=lambda i: i["kind"] != "original")
            name = bi(f"Chapter {n}: {ch['title'][0]}", f"Chương {n}: {ch['title'][1]}")
            links += f'<li><a href="#{anchor}">{name}</a></li>'
            body = f"<h3>{name}</h3>"
            pages = html.escape(str(ch.get("pages") or ""))
            if pages:
                body += "<p>" + bi(f"This chapter covers pages {pages} of the book.", f"Chương này nằm ở các trang {pages} của sách.") + "</p>"
            related = slide_links(ch.get("slides")) or ", ".join(
                f'<a href="lectures/{x}.html">{x}</a>' for x in ch.get("lectures") or [] if x in LECTURES)
            if related:
                body += "<p>" + bi(f"It is related to the following parts of the course: {related}.",
                                   f"Chương này liên quan đến các phần sau của môn học: {related}.") + "</p>"
            body += (pair_p(ch["why"]) if is_pair(ch.get("why")) else "") + support_table(book, n, items)
            if mcq:
                body += f'<h4>{bi("Multiple-choice practice", "Luyện trắc nghiệm")}</h4>' + "".join(book_mcq(i, k, shown=placed.get(i["id"])) for k, i in enumerate(mcq, 1))
            body += open_block(opn, placed)
            if not mcq and not opn:
                body += f'<p class="pending">{bi("The questions for this chapter are still being written.", "Câu hỏi cho chương này đang được soạn.")}</p>'
            chapters += f'<section class="lslide chapter" id="{anchor}">{body}</section>'
        toc += f"<li><b><i>{title}</i></b><ul>{links}</ul></li>"
        sections += f'<h2 id="{key}"><i>{title}</i></h2><p class="muted">{book_facts(book["book"])}</p>{chapters}'
    intro = sc("<p>This page connects textbook chapters to the two lectures. For each chapter, you can practise multiple-choice "
               "questions and answer open questions. A question marked “Printed in the book” is printed in the textbook, and a question "
               "marked “Supplementary” was written for this site from the content of the chapter. All model answers and explanations "
               "were written for this site, so they are not official answers from the authors.</p>",
               "<p>Trang này liên hệ các chương sách giáo trình với hai bài giảng. Với mỗi chương, bạn có thể luyện câu trắc nghiệm "
               "và trả lời câu hỏi tự luận. Câu được gắn nhãn “In trong sách” là câu in trong giáo trình, còn câu gắn nhãn “Câu bổ sung” "
               "được soạn cho trang này dựa trên nội dung của chương. Mọi đáp án mẫu và lời giải thích đều do trang này soạn, nên "
               "chúng không phải đáp án chính thức của các tác giả.</p>")
    body = f'<h1>{bi("Textbook questions", "Câu hỏi từ sách giáo trình")}</h1>{intro}'
    if books:
        body += (f'<ul class="booktoc">{toc}</ul><div class="controls"><label>Show <select id="kindfilter">'
                 '<option value="all">all questions</option><option value="original">questions from the book</option>'
                 '<option value="supplementary">supplementary questions</option></select></label> '
                 '<span id="bookscore" class="muted" aria-live="polite"></span></div>' + sections)
    else:
        body += ('<p class="pending">' + bi("The textbook questions are still being prepared, so please come back later.",
                                            "Câu hỏi từ sách đang được chuẩn bị, bạn hãy quay lại sau.") + "</p>")
    return page("books.html", "Textbook questions", "This page offers textbook questions that are linked to the lectures.",
                body + LANGFAB, katex=True, lecture=True, scripts=("_shared/books.js",))


# ---------------------------------------------------------------- other pages
def home(data, bank):
    slides = sum(v["slides"] for v in LECTURES.values())
    kpis = "".join(f'<div class="kpi"><b>{v}</b>{k}</div>' for v, k in [
        (len(LECTURES), "lectures"), (slides, "slides"), (len(bank["mcq"]), "quiz questions"),
        (len(bank["essay"]), "written questions")])
    cards = "".join(f'<a class="mod-card" href="{h}"><b>{t}</b><span>{d}</span></a>' for h, t, d in [
        ("lectures/index.html", "Lecture walkthrough", "This section takes you through every slide in order. Each slide has an explanation in English and Vietnamese, a rating of how important it is, and, where useful, a worked exercise."),
        ("quiz.html", "Multiple-choice quiz", "The quiz asks you one question at a time. After you answer, it explains the correct choice and links you back to the slide that the question comes from."),
        ("written.html", "Written questions", "You write your own answer to each question first. You can then compare it with a model answer and tick the points of the marking rubric that you covered."),
        ("books.html", "Textbook questions", "This section links chapters of three textbooks to the lectures. It lets you practise the questions printed in those books, together with supplementary questions written from the same chapters."),
        ("ultimate/index.html", "Ultimate deck", "The Ultimate deck brings both lectures together in one place. You can filter the slides by importance and use the question map to see which slides each question tests."),
        ("podcast/index.html", "Podcast", "The podcast explains the material aloud while the matching slides change on screen. It pauses at marked points so that you can check your understanding with questions."),
        ("sources.html", "Sources", "This page tells you what the site is built from. It also lists the references that were used to check the explanations.")])
    steps = "".join(f"<li>{s}</li>" for s in [
        "First, read a lecture walkthrough slide by slide, and try each exercise before you open its solution.",
        "Next, practise with the multiple-choice quiz one topic at a time, and return to the source slide whenever you make a mistake.",
        "Then write out an answer to a written question, and mark it yourself against the rubric.",
        "Finally, review the whole course with the Ultimate deck, or listen to the podcast."])
    body = (f"<h1>{SITE_NAME}</h1>"
            f'<p class="lead">This site helps you study the {COURSE} course in English and Vietnamese. It covers two lectures: '
            "the first one explains how molecular biology is used to study the epidemiology of bacterial virulence and antibiotic "
            "resistance, and the second one looks at how resistance spreads and evolves in <i>Mycobacterium tuberculosis</i>.</p>"
            f'<div class="callout hero"><b class="t">How to study</b><ol>{steps}</ol></div>'
            f'<div class="kpis">{kpis}</div><div class="cards">{cards}</div>')
    return page("index.html", "Home", f"This site helps you study {COURSE} at USTH in English and Vietnamese.", body)


def bank_page(path, mode, title, intro, desc):
    body = f'<h1>{title}</h1><p>{intro}</p><div id="app" data-mode="{mode}"><p>Loading...</p></div>'
    return page(path, title, desc, body, katex=True, scripts=("_shared/bank.js",))


def exam_page(bank):
    body = ('<p class="crumbs"><a href="index.html">Home</a> › Mock exam</p><h1>Mock exam</h1>'
            + pair_p(["Each paper draws 15 multiple-choice questions and 3 written questions from the site question bank, spread over the topics you choose. "
                      "You have 30 minutes for the multiple-choice part. These are practice papers made for this site, and they are not past exams of the course.",
                      "Mỗi đề rút 15 câu trắc nghiệm và 3 câu tự luận từ ngân hàng câu hỏi của trang, trải đều trên các chủ đề bạn chọn. "
                      "Bạn có 30 phút cho phần trắc nghiệm. Đây là đề luyện tập do trang web soạn, không phải đề thi các năm trước của môn."])
            + '<p class="exbar"><label>Lectures <select id="exlec"><option value="">L1 and L2</option><option value="L1">L1 only</option><option value="L2">L2 only</option></select></label> '
              '<button type="button" class="btn" id="exnew">Start a new paper</button> <button type="button" class="btn" id="exsub" hidden>Submit</button> '
              '<b id="extime" aria-live="off"></b></p><p id="exres" class="verdict" role="status"></p><div id="exam"></div>'
            + '<script type="application/json" id="exdata">' + json.dumps({"mcq": bank["mcq"], "essay": bank["essay"]}, ensure_ascii=False).replace("</", "<\\/") + '</script>'
            + LANGFAB)
    return page("exam.html", "Mock exam", "This page builds timed practice papers from the question bank.", body, lecture=True, scripts=("_shared/exam.js",))


def norm_url(u):
    return u.strip().rstrip("/")


def textbook_list(books):
    if not books:
        return ""
    rows = ""
    for b in books:
        chs = ", ".join(str(c["n"]) for c in sorted(b["chapters"], key=lambda c: c["n"]))
        rows += (f'<li><i>{html.escape(str(b["book"].get("title") or b["key"]))}</i> ({book_facts(b["book"])}). '
                 f'The <a href="books.html#{b["key"]}">textbook questions page</a> uses chapters {chs} of this book.</li>')
    return f"<h2>Textbooks</h2><ul>{rows}</ul>"


def sources_page(data, books=()):
    body = ("<h1>Sources and coverage</h1><h2>Course material</h2><ul>"
            + "".join(f'<li>{LECTURER} gave the lecture "{v["title"][0]}", which has {v["slides"]} slides. '
                      f'You can read it in the <a href="lectures/{k}.html">{k} walkthrough</a>.</li>' for k, v in LECTURES.items())
            + "</ul>" + textbook_list(books) + "<h2>How the content was checked</h2><p>The lecturer's slides are the main source of this site. When an explanation adds a claim that is not on a slide, "
              "we checked that claim against the external references listed below, such as PubMed articles, pages from the WHO and the CDC, "
              f"and databases of resistance genes or sequences. If a statement could not be verified, it is marked “⚠️ {UNVERIFIED}” "
              "at the place where it appears. The text was written with AI assistance, so it can still contain mistakes.</p>")
    flagged = []
    for lec, slides in data.items():
        for n, s in sorted(slides.items()):
            if UNVERIFIED in json.dumps(s, ensure_ascii=False):
                flagged.append(f'<a href="lectures/{lec}.html#s{n}">{lec} slide {n}</a>')
    if flagged:
        body += f"<h2>Slides with unverified statements</h2><p>{', '.join(flagged)}</p>"
    body += "<h2>References by lecture</h2>"
    for lec, slides in data.items():
        refs = {}
        for n, s in sorted(slides.items()):
            for r in s.get("refs") or []:
                if isinstance(r, str) and r.startswith("http"):
                    refs.setdefault(norm_url(r), []).append(n)
        body += f"<h3>{lec}: {len(refs)} references</h3>"
        if not refs:
            body += '<p class="muted">The explanations for this lecture are still being written.</p>'
            continue
        items = []
        for url in sorted(refs, key=lambda u: (urlparse(u).netloc, u)):
            where = ", ".join(f'<a href="lectures/{lec}.html#s{n}">{n}</a>' for n in dict.fromkeys(refs[url]))
            items.append(f'<li><a href="{html.escape(url)}" target="_blank" rel="noopener">{html.escape(url)}</a> '
                         f'<span class="muted">(slide {where})</span></li>')
        body += f'<ol class="filelist">{"".join(items)}</ol>'
    return page("sources.html", "Sources", "This page lists the sources of the site and explains how it was checked.", body)


def build(root):
    root = Path(root)
    data = {lec: load_lecture(root, lec) for lec in LECTURES}
    bank = load_bank(root)
    books = load_books(root)
    placement = load_placement(root)
    textbook = by_slide(books, placement)
    placed = {it["id"]: where for where, lst in textbook.items() for _, it in lst}
    (root / "data").mkdir(parents=True, exist_ok=True)
    (root / "lectures").mkdir(exist_ok=True)
    out = {
        "data/bank.json": json.dumps(bank, ensure_ascii=False, separators=(",", ":")),
        "index.html": home(data, bank),
        "lectures/index.html": lectures_index(data),
        "quiz.html": bank_page("quiz.html", "quiz", "Multiple-choice quiz",
                               "Each question has exactly one correct answer. You can choose which lecture and topic you want to practise. After you answer, the page explains the correct choice and gives you a link to the slide it comes from.",
                               "This page lets you practise multiple-choice questions in English and Vietnamese."),
        "written.html": bank_page("written.html", "essay", "Written questions",
                                  "Write your own answer to a question before you look at anything else. When you have finished, open the model answer and tick the rubric points that your answer covered.",
                                  "This page offers written questions with model answers and a rubric for marking yourself."),
        "books.html": books_page(books, bank, placed),
        "sources.html": sources_page(data, books),
        "exam.html": exam_page(bank),
    }
    for lec, slides in data.items():
        out[f"lectures/{lec}.html"] = lecture_page(root, lec, slides, textbook)
    for rel, text in out.items():
        (root / rel).write_text(text, encoding="utf-8")
    done = ", ".join(f"{k} {len(v)}/{LECTURES[k]['slides']} slides" for k, v in data.items())
    print(f"Built {len(out)} files: {done}; {len(bank['mcq'])} MCQ, {len(bank['essay'])} essay; {len(WARNINGS)} warnings.")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--root", default=ROOT, type=Path)
    build(ap.parse_args().root)
