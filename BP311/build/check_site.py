#!/usr/bin/env python3
"""Strict release check for the BP311 site. Run after build/site.py (and the ultimate/podcast builders).

    python3 build/check_site.py [--root DIR] [--partial]

--partial: while other parts are still being written, report "not there yet" problems
(missing data files, slides, ultimate/podcast pages) as warnings instead of errors.
Exit code 0 only when there is no error.
"""
import argparse
import json
import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlparse

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import bias_audit  # noqa: E402
import importlib.util  # noqa: E402

_spec = importlib.util.spec_from_file_location("bp311_site", Path(__file__).resolve().parent / "site.py")
gen = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(gen)

TARGETS = {"L1": {"mcq": 130, "essay": 25}, "L2": {"mcq": 70, "essay": 14}}
ROOT_PAGES = ["index.html", "quiz.html", "written.html", "books.html", "sources.html"]
PUBLISHED_DIRS = ["lectures", "ultimate", "podcast", "_shared"]
TEXT_EXT = {".html", ".js", ".json", ".css", ".svg", ".txt", ".md", ".vtt", ".srt", ".xml"}
VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"}
VI_CHARS = re.compile("[àáảãạăằắẳẵặâầấẩẫậèéẻẽẹêềếểễệìíỉĩịòóỏõọôồốổỗộơờớởỡợùúủũụưừứửữựỳýỷỹỵđ]", re.I)
LEAKS = [
    ("local path", re.compile(r"/Users/|/home/[a-z]|/private/(?:tmp|var)|/tmp/|file://|\b[A-Z]:\\\\?(?:Users|Documents)|scratchpad", re.I)),
    ("email address", re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}")),
    ("download site or unrelated book", re.compile(r"z-lib|z-library|1lib\.|libgen|\bicke\b|stowaway renegade", re.I)),
    ("internal file name", re.compile(r"CONTRACT\.md|PROMPT\.md|BOOKS\.md|_work/|SKILL\.md|bank_parts|lec(?:1a|1b|2)_data|data/verify|\bwork/(?:text|L[12]\.pdf)")),
]

errors, warnings = [], []
PARTIAL = False


def err(m):
    errors.append(m)


def warn(m):
    warnings.append(m)


def pending(m):
    (warn if PARTIAL else err)(m)


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links, self.ids, self.stack, self.bad = [], [], [], []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if a.get("id"):
            self.ids.append(a["id"])
        for k in ("href", "src", "poster", "data-src"):
            if a.get(k) == "" and tag in ("img", "audio", "source") and a.get("id"):
                continue  # placeholder that a script fills in
            if a.get(k) is not None:
                self.links.append(a[k])
        if tag not in VOID:
            self.stack.append(tag)

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag not in VOID:
            self.stack.pop()

    def handle_endtag(self, tag):
        if tag in VOID:
            return
        if self.stack and self.stack[-1] == tag:
            self.stack.pop()
        else:
            self.bad.append(f"</{tag}> near line {self.getpos()[0]}" + (f" (open: <{self.stack[-1]}>)" if self.stack else ""))


def parse(text):
    p = Page()
    p.feed(text)
    p.close()
    return p


def check_fragment(where, s):
    if re.search(r"<\s*(script|style|iframe)\b|\son\w+\s*=", s, re.I):
        err(f"{where}: script/style/iframe or event handler in content")
    p = parse(s)
    loose = [t for t in p.stack if t not in ("p", "li")]
    if p.bad or loose:
        err(f"{where}: unbalanced HTML ({(p.bad or loose)[:2]})")
    if len(re.findall(r"(?<!\\)(?<!US)\$", s)) % 2:
        warn(f"{where}: odd number of '$' (KaTeX delimiter); write money as US$")


def check_pair(where, p):
    if not gen.is_pair(p):
        err(f"{where}: must be a non-empty [EN, VI] pair")
        return
    for s in p:
        check_fragment(where, s)
    # identical EN and VI without English function words is a list of names (drugs, genes), not untranslated prose
    names_only = p[0] == p[1] and not re.search(r"\b(the|of|and|is|are|with|to|in)\b", p[0], re.I)
    if len(p[1]) > 40 and not VI_CHARS.search(p[1]) and not names_only:
        err(f"{where}: Vietnamese text has no diacritics")


def check_lectures(root):
    for lec, meta in gen.LECTURES.items():
        total = meta["slides"]
        missing_files = [f for f in meta["files"] if not (root / "build" / f).exists()]
        for f in missing_files:
            pending(f"build/{f}: missing")
        before = len(gen.WARNINGS)
        slides = gen.load_lecture(root, lec)
        for w in gen.WARNINGS[before:]:
            if "not there yet" not in w:
                err(w)
        gone = [n for n in range(1, total + 1) if n not in slides]
        if gone:
            (pending if missing_files else err)(f"{lec}: {len(gone)}/{total} slides have no data: {gone[:15]}")
        v3 = v3_noex = 0
        for n, s in sorted(slides.items()):
            w = f"{lec} slide {n}"
            check_pair(f"{w} title", s.get("title"))
            if s.get("lvl") not in gen.LEVELS:
                err(f"{w}: lvl must be v1, v2 or v3")
            for k in ("en", "vi"):
                if not s[k].strip():
                    err(f"{w}: empty {k}")
                check_fragment(f"{w} {k}", s[k])
            if s["vi"].strip() and not VI_CHARS.search(s["vi"]):
                err(f"{w}: Vietnamese narration has no diacritics")
            if "why" in s and s["why"]:
                check_pair(f"{w} why", s["why"])
            ex = s.get("ex")
            if not isinstance(ex, list):
                err(f"{w}: ex must be a list")
                ex = []
            for i, e in enumerate(ex):
                e = e if isinstance(e, dict) else {}
                check_pair(f"{w} ex{i} q", e.get("q"))
                check_pair(f"{w} ex{i} sol", e.get("sol"))
            refs = s.get("refs")
            if not isinstance(refs, list):
                err(f"{w}: refs must be a list")
                refs = []
            for r in refs:
                if not (isinstance(r, str) and urlparse(r).scheme in ("http", "https") and urlparse(r).netloc):
                    err(f"{w}: bad ref URL {r!r}")
            if s.get("lvl") == "v3":
                v3 += 1
                v3_noex += not ex
                if not refs:
                    warn(f"{w}: core slide without refs")
        if v3 and v3_noex:
            (err if v3_noex > v3 / 2 else warn)(f"{lec}: {v3_noex} of {v3} core slides have no exercise")
        for n in range(1, total + 1):
            img = root / "assets" / "slides" / lec / f"s{n}.jpg"
            if not img.is_file() or gen.jpeg_size(img) is None:
                err(f"missing or unreadable image assets/slides/{lec}/s{n}.jpg")
        yield lec, slides


def check_bank(root, lectures):
    ids, items = set(), {"mcq": [], "essay": []}
    topics, covered = {}, {lec: set() for lec in gen.LECTURES}
    for lec in gen.LECTURES:
        path = root / "data" / "bank_parts" / f"{lec}.json"
        if not path.exists():
            pending(f"data/bank_parts/{lec}.json: missing")
            continue
        try:
            d = json.loads(path.read_text(encoding="utf-8"))
        except ValueError as e:
            err(f"{path.name}: invalid JSON: {e}")
            continue
        if not isinstance(d.get("topics"), dict) or not d["topics"]:
            err(f"{path.name}: missing top-level topics")
        for slug, name in (d.get("topics") or {}).items():
            check_pair(f"topic {slug}", name)
            topics[slug] = name
        for kind in ("mcq", "essay"):
            got = d.get(kind)
            if not isinstance(got, list):
                err(f"{path.name}: {kind} must be a list")
                continue
            target = TARGETS[lec][kind]
            if len(got) < 0.8 * target:
                warn(f"{lec}: only {len(got)} {kind}, target about {target}")
            elif len(got) < 0.95 * target:
                warn(f"{lec}: {len(got)} {kind}, target about {target}")
            for it in got:
                iid = it.get("id", "?")
                if not gen.valid_item(kind, it):
                    err(f"{path.name}: {kind} item {iid} does not match the schema")
                    continue
                items[kind].append(it)
                if iid in ids:
                    err(f"duplicate id {iid}")
                ids.add(iid)
                if not re.fullmatch(rf"{lec}-{'m' if kind == 'mcq' else 'e'}\d{{3}}", iid):
                    err(f"{iid}: id format must be {lec}-{'m' if kind == 'mcq' else 'e'}NNN")
                if it["lec"] != lec:
                    err(f"{iid}: lec is {it['lec']!r}")
                if it["topic"] not in (d.get("topics") or {}):
                    err(f"{iid}: topic {it['topic']!r} not listed in topics")
                m = re.fullmatch(rf"{lec} p\.(\d+)(?:-(\d+))?", it["src"])
                if not m:
                    err(f"{iid}: src {it['src']!r} must be '{lec} p.N' or '{lec} p.N-M'")
                else:
                    a, b = int(m[1]), int(m[2] or m[1])
                    if not 1 <= a <= b <= gen.LECTURES[lec]["slides"]:
                        err(f"{iid}: src {it['src']} out of range")
                    else:
                        covered[lec].update(range(a, b + 1))
                check_pair(f"{iid} q", it["q"])
                if kind == "mcq":
                    for o in it["o"]:
                        check_pair(f"{iid} option", o)
                    if len({o[0].strip().lower() for o in it["o"]}) < 4 or len({o[1].strip().lower() for o in it["o"]}) < 4:
                        err(f"{iid}: duplicate options")
                    check_pair(f"{iid} why", it["why"])
                else:
                    check_pair(f"{iid} model", it["model"])
                    for r in it["rubric"]:
                        check_pair(f"{iid} rubric", r)
        if d.get("mcq") or d.get("essay"):
            for lvl, fn in (("v3", warn), ("v2", warn)):
                un = [n for n, s in sorted(lectures.get(lec, {}).items()) if s.get("lvl") == lvl and n not in covered[lec]]
                if un:
                    fn(f"{lec}: {len(un)} {lvl} slides are the source of no question: {un[:20]}")
    if items["mcq"]:
        e, report = bias_audit.audit(items["mcq"])
        print("\n".join(report))
        for m in e:
            err("bias: " + m)
    merged = root / "data" / "bank.json"
    if not merged.exists():
        err("data/bank.json missing: run build/site.py")
    else:
        b = json.loads(merged.read_text(encoding="utf-8"))
        before = len(gen.WARNINGS)
        if b != gen.load_bank(root) and ids:
            err("data/bank.json is stale or differs from data/bank_parts: run build/site.py")
        del gen.WARNINGS[before:]


def check_books(root):
    base = root / "data" / "books"
    for key in gen.BOOK_KEYS:
        for name in (f"{key}.json", f"{key}_map.json"):
            if not (base / name).is_file():
                pending(f"data/books/{name}: missing")
    for p in sorted(base.glob("*")):
        if p.suffix != ".json" and p.name != ".DS_Store":
            err(f"data/books/{p.name}: only JSON data may be published here")
    before = len(gen.WARNINGS)
    books = gen.load_books(root)
    for w in gen.WARNINGS[before:]:
        if "not there yet" not in w:
            err(w)
    bank_file = root / "data" / "bank.json"
    bank = json.loads(bank_file.read_text(encoding="utf-8")) if bank_file.is_file() else {"mcq": [], "essay": []}
    bank_ids = {i["id"] for i in bank["mcq"] + bank["essay"]}
    for b in books:
        key = b["key"]
        for k in ("title", "authors", "year"):
            if not b["book"].get(k):
                err(f"data/books/{key}.json: book.{k} is missing")
        if not 2 <= len(b["chapters"]) <= 3:
            warn(f"{key}: {len(b['chapters'])} chapters, expected 2 or 3")
        for ch in b["chapters"]:
            w = f"{key} chapter {ch['n']}"
            check_pair(f"{w} title", ch["title"])
            check_pair(f"{w} why", ch.get("why"))
            if not ch.get("pages"):
                err(f"{w}: pages is missing")
            if not ch.get("slides"):
                warn(f"{w}: no related lecture slides")
            for r in ch.get("slides") or []:
                m = re.fullmatch(r"(L[12]) p\.(\d+)(?:-(\d+))?", str(r))
                if not (m and 1 <= int(m[2]) <= int(m[3] or m[2]) <= gen.LECTURES[m[1]]["slides"]):
                    err(f"{w}: bad slide reference {r!r}")
            mcq = [i for i in b["mcq"] if i["ch"] == ch["n"]]
            extra = sum(1 for i in mcq if i["kind"] == "supplementary")
            if not 8 <= extra <= 15:
                warn(f"{w}: {extra} supplementary MCQ, expected 8 to 15")
            if not mcq and not any(i["ch"] == ch["n"] for i in b["open"]):
                warn(f"{w}: no questions")
        for it in b["mcq"] + b["open"]:
            iid = it["id"]
            check_pair(f"{iid} q", it["q"])
            for o in it.get("o", []):
                # options may be bare names or numbers, so only the pair itself and its HTML are checked
                if o[0] == o[1]:
                    check_fragment(f"{iid} option", o[0])
                else:
                    check_pair(f"{iid} option", o)
            for k in ("why", "model"):
                if k in it:
                    check_pair(f"{iid} {k}", it[k])
            for r in it.get("rubric", []):
                check_pair(f"{iid} rubric", r)
            if "rubric" in it and not it["rubric"]:
                warn(f"{iid}: empty rubric")
        for iid, m in b["map"].items():
            if bank_ids and iid not in bank_ids:
                err(f"data/books/{key}_map.json: {iid} is not in data/bank.json")
            check_pair(f"{key}_map {iid} note", m["note"])
            if not str(m.get("page") or "").strip():
                err(f"data/books/{key}_map.json: {iid} has no page")
    check_placement(root, books)
    # printed questions keep the book's options, so only our own four-option questions are audited
    own = [dict(i, lec=b["key"]) for b in books for i in b["mcq"]
           if i["kind"] == "supplementary" and len(i["o"]) == 4 and type(i["c"]) is int]
    if own:
        e, report = bias_audit.audit(own)
        print("Textbook supplementary MCQ:\n" + "\n".join(report))
        for m in e:
            err("book bias: " + m)


def check_placement(root, books):
    path = root / "data" / "review" / "book_slides.json"
    if not path.is_file():
        pending("data/review/book_slides.json: missing")
        return
    before = len(gen.WARNINGS)
    placement = gen.load_placement(root)
    for w in gen.WARNINGS[before:]:
        err(w)
    if not placement:
        return
    raw = json.loads(path.read_text(encoding="utf-8"))
    ids = {i["id"] for b in books for i in b["mcq"] + b["open"]}
    unknown = sorted(set(raw) - ids)
    if unknown:
        warn(f"data/review/book_slides.json: {len(unknown)} ids are not in data/books: {unknown[:10]}")
    unrated = sorted(ids - set(raw))
    if unrated:
        warn(f"data/review/book_slides.json: {len(unrated)} textbook items have no entry: {unrated[:10]}")
    # every placed question must really be under its slide in the built page
    pages = {lec: (root / "lectures" / f"{lec}.html") for lec in gen.LECTURES}
    pages = {k: p.read_text(encoding="utf-8") for k, p in pages.items() if p.is_file()}
    for iid, (lec, n) in placement.items():
        if iid in ids and lec in pages:
            card = pages[lec].split(f'id="s{n}"', 1)[-1].split('<section class="lslide"', 1)[0]
            if f'data-id="{iid}"' not in card:
                err(f"{iid}: not shown under {lec} slide {n}: run build/site.py")


def published_files(root):
    files = [root / p for p in ROOT_PAGES if (root / p).is_file()]
    files += sorted((root / "data").glob("bank*.json")) + sorted((root / "data" / "bank_parts").glob("*.json"))
    files += sorted(p for p in (root / "data" / "books").rglob("*") if p.is_file())
    files += sorted((root / "data" / "review").glob("*.json"))
    for d in PUBLISHED_DIRS:
        files += sorted(p for p in (root / d).rglob("*") if p.is_file() and "vendor" not in p.relative_to(root).parts)
    return files


def check_published(root):
    for p in ROOT_PAGES + ["lectures/index.html", "lectures/L1.html", "lectures/L2.html"]:
        if not (root / p).is_file():
            err(f"{p}: not built")
    for p in ("ultimate/index.html", "podcast/index.html"):
        if not (root / p).is_file():
            pending(f"{p}: missing (it is linked from the navigation)")
    rroot = root.resolve()
    cache = {}

    def page_of(path):
        if path not in cache:
            cache[path] = parse(path.read_text(encoding="utf-8"))
        return cache[path]

    for f in published_files(root):
        rel = f.relative_to(root).as_posix()
        if f.suffix.lower() not in TEXT_EXT:
            continue
        text = f.read_text(encoding="utf-8", errors="replace")
        for label, rx in LEAKS:
            # JSON may escape "/" as "\/"
            hit = rx.search(text.replace("\\/", "/"))
            if hit:
                err(f"{rel}: {label} in published file: {hit[0]!r}")
        if f.suffix == ".json":
            try:
                json.loads(text)
            except ValueError as e:
                err(f"{rel}: invalid JSON: {e}")
        links = []
        if f.suffix == ".html":
            pg = page_of(f)
            if pg.bad or pg.stack:
                err(f"{rel}: unbalanced HTML ({(pg.bad or pg.stack)[:3]})")
            dup = sorted({i for i in pg.ids if pg.ids.count(i) > 1}) if len(set(pg.ids)) != len(pg.ids) else []
            if dup:
                err(f"{rel}: duplicate ids {dup[:5]}")
            links = pg.links
        elif f.suffix == ".css":
            links = re.findall(r"url\(\s*['\"]?([^'\")]+)", text)
        for link in links:
            u = urlparse(link)
            if u.scheme in ("http", "https", "mailto", "data", "javascript", "blob"):
                if u.scheme == "http" and u.netloc.startswith(("localhost", "127.")):
                    err(f"{rel}: localhost link {link}")
                continue
            if link.startswith("/"):
                err(f"{rel}: absolute link {link} (use relative links)")
                continue
            if not link:
                err(f"{rel}: empty href/src")
                continue
            target = (f.parent / unquote(u.path)).resolve() if u.path else f.resolve()
            if target.is_dir():
                target = target / "index.html"
            if rroot not in target.parents:
                if not (target.name == "index.html" and target.parent == rroot.parent):  # link up to the hub
                    err(f"{rel}: link leaves the site: {link}")
                continue
            if not target.is_file():
                nav = target.relative_to(rroot).as_posix() in ("ultimate/index.html", "podcast/index.html")
                (pending if nav else err)(f"{rel}: broken link {link}")
            elif u.fragment and target.suffix == ".html":
                pg = page_of(target)
                # #sN must be a real anchor; other fragments may be created by scripts
                if re.fullmatch(r"s\d+", u.fragment) and u.fragment not in pg.ids:
                    err(f"{rel}: missing anchor {link}")


def main():
    global PARTIAL
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--root", default=gen.ROOT, type=Path)
    ap.add_argument("--partial", action="store_true")
    a = ap.parse_args()
    PARTIAL = a.partial
    gen.warn = lambda m: gen.WARNINGS.append(m)
    lectures = dict(check_lectures(a.root))
    check_bank(a.root, lectures)
    check_books(a.root)
    check_published(a.root)
    for label, lst in (("WARN", warnings), ("ERROR", errors)):
        shown = list(dict.fromkeys(lst))
        for m in shown[:150]:
            print(label, m)
        if len(shown) > 150:
            print(label, f"... and {len(shown) - 150} more")
    print(f"check_site: {len(set(errors))} errors, {len(set(warnings))} warnings ->",
          "FAILED" if errors else "OK")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
