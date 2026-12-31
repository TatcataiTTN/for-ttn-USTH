#!/usr/bin/env python3
"""BP311 site generator.

    python3 build/site.py               # build the site in place
    python3 build/site.py --root DIR    # build another tree (test fixtures kept outside the site)

Reads  build/lec{1a,1b,2}_data.py, data/bank_parts/*.json, assets/slides/L{1,2}/s{n}.jpg
Writes data/bank.json, index.html, lectures/{index,L1,L2}.html, quiz.html, written.html, sources.html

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
       ("written.html", "Written"), ("ultimate/index.html", "Ultimate deck"),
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
<footer class="foot"><div class="wrap">Self-study site for {COURSE}, {DEPT}. Lecturer: {LECTURER}. Slides belong to the lecturer and are shown here for study. The explanations and questions were written with AI assistance and can contain mistakes: when in doubt, check the slide, the cited sources and the lecturer. Progress is stored only in this browser.</div></footer>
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


def slide_card(root, lec, n, s):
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
        text = f'<div class="ltext"><p class="pending">{bi("Script in preparation", "Đang soạn lời giảng")}</p></div>'
        return f'<section class="lslide" id="s{n}">{head}<div class="lgrid">{pic}{text}</div></section>'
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
            f'<div class="ltext">{text}</div></div>{exs}</section>')


def stats(lec, slides):
    core = sum(1 for s in slides.values() if lvl_of(s) == "v3")
    nex = sum(len(s.get("ex") or []) for s in slides.values())
    return {"total": LECTURES[lec]["slides"], "done": len(slides), "core": core, "ex": nex}


def lecture_page(root, lec, slides):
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
            + sc(f"<p>{total} slides, one card each, numbered as the pages of the lecturer's PDF: the original slide, an explanation, "
                 f"its value for study and exercises with hidden solutions ({st['core']} core slides, {st['ex']} exercises). "
                 "Switch language with the buttons at the bottom right. Click a slide to view it full screen "
                 "(← → to move, F full screen, Esc to close).</p>",
                 f"<p>{total} slide, mỗi slide một thẻ, đánh số theo trang PDF của giảng viên: slide gốc, lời giảng, mức quan trọng "
                 f"và bài tập có lời giải ẩn ({st['core']} slide cốt lõi, {st['ex']} bài tập). Đổi ngôn ngữ bằng các nút ở góc "
                 "dưới bên phải. Bấm vào slide để xem toàn màn hình (← → để chuyển, F toàn màn hình, Esc để đóng).</p>")
            + f'<div class="legend">{legend}</div>'
            + f'<details class="toc"><summary>{bi(f"Table of contents ({total} slides)", f"Mục lục ({total} slide)")}</summary>'
              f'<div class="tocgrid">{toc}</div></details>'
            + "".join(slide_card(root, lec, n, slides.get(n)) for n in range(1, total + 1))
            + f'<div class="modnav"><a href="index.html">All lectures</a>{others}</div>' + LANGFAB)
    return page(f"lectures/{lec}.html", f"{lec} {ttl[0]}", f"Slide-by-slide walkthrough of {COURSE} {lec}",
                body, katex=True, lecture=True)


def lectures_index(data):
    cards = ""
    for lec, slides in data.items():
        st, t = stats(lec, slides), LECTURES[lec]["title"]
        info = bi(f'{st["total"]} slides · {st["core"]} core · {st["ex"]} exercises',
                  f'{st["total"]} slide · {st["core"]} cốt lõi · {st["ex"]} bài tập')
        if not st["done"]:
            info += " · " + bi("Script in preparation", "Đang soạn lời giảng")
        cards += f'<a class="mod-card" href="{lec}.html"><b>{lec} · {bi(t[0], t[1])}</b><span>{info}</span></a>'
    body = ('<p class="crumbs"><a href="../index.html">Home</a> › Lectures</p>'
            f'<h1>{bi("Lecture walkthrough", "Giảng bài theo slide gốc")}</h1>'
            + sc("<p>Each lecture follows one deck, slide by slide, with an explanation, a value rating and worked exercises.</p>",
                 "<p>Mỗi bài đi theo một bộ slide gốc, từng slide một, có lời giảng, mức quan trọng và bài tập kèm lời giải.</p>")
            + f'<div class="cards">{cards}</div>' + LANGFAB)
    return page("lectures/index.html", "Lectures", f"Slide-by-slide walkthrough of the {COURSE} lectures",
                body, katex=True, lecture=True)


# ---------------------------------------------------------------- other pages
def home(data, bank):
    slides = sum(v["slides"] for v in LECTURES.values())
    kpis = "".join(f'<div class="kpi"><b>{v}</b>{k}</div>' for v, k in [
        (len(LECTURES), "lectures"), (slides, "slides"), (len(bank["mcq"]), "quiz questions"),
        (len(bank["essay"]), "written questions")])
    cards = "".join(f'<a class="mod-card" href="{h}"><b>{t}</b><span>{d}</span></a>' for h, t, d in [
        ("lectures/index.html", "Lecture walkthrough", "Every slide in order, with a bilingual (EN/VI) explanation, a value rating and worked exercises."),
        ("quiz.html", "Multiple-choice quiz", "Explanations and a link back to the source slide after each answer."),
        ("written.html", "Written questions", "Write your answer, compare with the model answer, self-mark against the rubric."),
        ("ultimate/index.html", "Ultimate deck", "All lectures in one filterable deck with a question map."),
        ("podcast/index.html", "Podcast", "Listen with synchronised slides and question checkpoints."),
        ("sources.html", "Sources", "What this site is built from and which references were used to check it.")])
    body = (f"<h1>{SITE_NAME}</h1><p class=\"lead\">{LECTURES['L1']['title'][0]}</p>"
            f'<div class="callout hero"><b class="t">How to study</b><p>1. Read a lecture walkthrough, slide by slide. '
            "2. Drill the multiple-choice quiz by topic. 3. Write out an answer, then self-mark it against the rubric. "
            "4. Review with the Ultimate deck or the podcast.</p></div>"
            f'<div class="kpis">{kpis}</div><div class="cards">{cards}</div>')
    return page("index.html", "Home", f"Bilingual self-study for {COURSE} at USTH", body)


def bank_page(path, mode, title, intro, desc):
    body = f'<h1>{title}</h1><p>{intro}</p><div id="app" data-mode="{mode}"><p>Loading...</p></div>'
    return page(path, title, desc, body, katex=True, scripts=("_shared/bank.js",))


def norm_url(u):
    return u.strip().rstrip("/")


def sources_page(data):
    body = ("<h1>Sources and coverage</h1><h2>Course material</h2><ul>"
            + "".join(f'<li>{LECTURER}, "{v["title"][0]}", {v["slides"]} slides '
                      f'(<a href="lectures/{k}.html">{k} walkthrough</a>).</li>' for k, v in LECTURES.items())
            + "</ul><h2>How the content was checked</h2><p>The slides are the primary source. Claims added in the explanations "
              "were checked against the external references listed below (for example PubMed articles, WHO and CDC pages, and "
              "resistance or sequence databases). A statement that could not be verified is marked "
              f"“⚠️ {UNVERIFIED}” where it appears. The text was written with AI assistance and can contain mistakes.</p>")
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
            body += '<p class="muted">Script in preparation.</p>'
            continue
        items = []
        for url in sorted(refs, key=lambda u: (urlparse(u).netloc, u)):
            where = ", ".join(f'<a href="lectures/{lec}.html#s{n}">{n}</a>' for n in dict.fromkeys(refs[url]))
            items.append(f'<li><a href="{html.escape(url)}" target="_blank" rel="noopener">{html.escape(url)}</a> '
                         f'<span class="muted">(slide {where})</span></li>')
        body += f'<ol class="filelist">{"".join(items)}</ol>'
    return page("sources.html", "Sources", "Sources, coverage and how this site was checked", body)


def build(root):
    root = Path(root)
    data = {lec: load_lecture(root, lec) for lec in LECTURES}
    bank = load_bank(root)
    (root / "data").mkdir(parents=True, exist_ok=True)
    (root / "lectures").mkdir(exist_ok=True)
    out = {
        "data/bank.json": json.dumps(bank, ensure_ascii=False, separators=(",", ":")),
        "index.html": home(data, bank),
        "lectures/index.html": lectures_index(data),
        "quiz.html": bank_page("quiz.html", "quiz", "Multiple-choice quiz",
                               "One correct answer. Filter by lecture and topic; the explanation and a link to the source slide appear after each answer.",
                               "Bilingual multiple-choice practice"),
        "written.html": bank_page("written.html", "essay", "Written questions",
                                  "Write your own answer first, then open the model answer and tick the rubric points you covered.",
                                  "Written questions with model answers and a self-mark rubric"),
        "sources.html": sources_page(data),
    }
    for lec, slides in data.items():
        out[f"lectures/{lec}.html"] = lecture_page(root, lec, slides)
    for rel, text in out.items():
        (root / rel).write_text(text, encoding="utf-8")
    done = ", ".join(f"{k} {len(v)}/{LECTURES[k]['slides']} slides" for k, v in data.items())
    print(f"Built {len(out)} files: {done}; {len(bank['mcq'])} MCQ, {len(bank['essay'])} essay; {len(WARNINGS)} warnings.")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--root", default=ROOT, type=Path)
    build(ap.parse_args().root)
