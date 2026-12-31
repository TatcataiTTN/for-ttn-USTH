# -*- coding: utf-8 -*-
"""ULTIMATE DECK: the ten lectures of the walkthrough (233 slides of the lecture master) joined into ONE page / ONE deck, in the order of the lecture.
- every slide card keeps its picture, bilingual script, "why it matters" note and exercises with solutions;
- every slide carries its value level (3 stars core, 2 important, 1 context); the toolbar keeps only the slides at or above the chosen level;
- after the slides of each section come that section's tests: the real exam questions of last year (stamped), the multiple-choice questions of the question banks,
  and essays with model answers; every question is placed exactly once (checked here) and carries its own level, so the same filter applies;
- two views of the same sequence: scroll (everything on one page) and one item at a time (arrow keys).
Run by build_all.py after the lecture walkthrough:  python3 build/ultimate.py"""
import collections
import html
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent / "site"
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE / "podcast"))
import lecture_walkthrough as LW  # noqa: E402
import exam_map as X  # noqa: E402
import lecture_pages as LP  # noqa: E402
import tex_lines as TX  # noqa: E402
from lec_lib import LEVELS, fmt  # noqa: E402

E, bi, inline = LW.E, LW.bi, LW.inline


def scripts(en, vi):
    """English and Vietnamese script of the lecture pages, wrapped in a pair so that the side-by-side language mode can put them in two columns."""
    return '<div class="scp">' + LW.scripts(en, vi) + "</div>"


QCOL = {1: "#2e7d32", 2: "#1558c0", 3: "#6a1b9a", 4: "#c25400", 5: "#00838f", 6: "#c2185b", 7: "#7a6a00", 8: "#37474f"}   # one colour per exam question, white text >= 4.5:1


def qc(q, label=None, href=None, tip="", cls=""):
    """Coloured chip of exam question q (the same colour everywhere)."""
    return f'<a class="qc q{q} {cls}" href="{href or "#exam%d" % q}" title="{E(tip)}">{label or "Q%d" % q}</a>'


def sref(n, titles, levels, cls=""):
    return f'<a class="sref v{levels[n]} {cls}" href="#s{n}" title="{E(f"p.{n} {stars(levels[n])} {titles[n]}")}">{n}<span class="st">{stars(levels[n])}</span></a>'

FIN = "W11"
CHUNK = 6                                   # multiple-choice questions per item in the one-at-a-time view

# ------------------------------------------------------------------ where each question of the banks goes
MOD_SECTION = {"m1": "W3", "m2": "W5", "m3": "W6", "m4": "W4", "m5": "W6", "m6": "W8", "m7": "W5", "m8": "W9", "pl": "W10", "p0": FIN, "pa": "W5", "pb": "W1", "pc": "W7"}
TOPIC_SECTION = {
    ("pb", "Hydrostatic law"): "W1", ("pb", "Layers"): "W1", ("pb", "Units"): "W1", ("pb", "Key species"): "W1",
    ("pb", "Ozone chemistry"): "W2", ("pb", "Stratospheric ozone"): "W2",
    ("pb", "Sinks"): "W3", ("pb", "Lifetime"): "W3", ("pb", "Budget"): "W3",
    ("pa", "DOAS"): "W6",
    ("pc", "AAI"): "W8", ("pc", "AOD retrieval"): "W8", ("pc", "AOD"): "W8", ("pc", "Polarisation"): "W8",
    ("pc", "AEROIASI"): "W9", ("pc", "AEROS5P"): "W9",
}
ESSAY_SECTION = {"pb-E01": "W1", "pb-E03": "W2", "pb-E02": "W3", "pc-E01": "W7", "pc-E02": "W8", "pc-E03": "W9"}
EXAM_SECTION = {1: "W3", 2: "W5", 3: "W6", 4: "W4", 5: "W6", 6: "W8", 7: "W5", 8: "W9"}     # the section whose lecture answers each real question
STAMP = "REAL EXAM · LAST YEAR"
QLEVEL_NAME = {3: ("Exam level", "Mức đề thi"), 2: ("Standard", "Tiêu chuẩn"), 1: ("Basic", "Cơ bản")}
FINALE = (("Finale: the whole course", "Phần cuối: toàn bộ khóa học"),
          ("The Big Twelve (key points, formulas, concepts, principles) tie the ten lectures together, and the eight real exam questions of last year are listed here with a link to the section that answers each one.",
           "Big 12 (điểm chính, công thức, khái niệm, nguyên lý) nối mười bài giảng lại với nhau, và tám câu hỏi thi thật năm ngoái được liệt kê ở đây kèm liên kết tới phần trả lời từng câu."))


def section_of(mod, topic):
    return TOPIC_SECTION.get((mod, topic)) or MOD_SECTION[mod]


def load_banks():
    mcq, ess = [], {}
    for f in sorted((ROOT / "lessons").glob("*/bank.html")):
        d = json.loads(re.search(r'id="bank-data" type="application/json">(.*?)</script>', f.read_text(encoding="utf-8"), re.S).group(1))
        for it in d["items"]:
            mcq.append(dict(it, mod=d["module"]))
        for e in d.get("essays", []):
            ess[e["id"]] = dict(e, mod=d["module"])
    return mcq, ess


def load_exam():
    import build_site as BS
    return BS.EXAM, BS.STAMP


def stars(v):
    return "★" * v


def lvl_chip(v, names=LEVELS):
    return f'<span class="lvl v{v}" title="{E(names[v][0])}">{stars(v)}</span>'


def subs(t):
    """k_a -> k<sub>a</sub> in running text (already HTML-escaped)."""
    return re.sub(r"(?<![\w])([A-Za-zα-ωΑ-Ω])_([A-Za-z0-9]{1,5})\b", r"\1<sub>\2</sub>", t)


def rich(text):
    t = subs(html.escape(text.strip(), quote=False)).replace("\n", "<br>")
    return re.sub(r"(^|<br>)(\([a-z]\))", r"\1<b>\2</b>", t)



TEXQ = []
SUP = str.maketrans("0123456789+-", "⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻")
ABBR = ("e.g", "i.e", "vs", "Fig", "approx")


def sci(t):
    """5.0e+11 -> 5.0×10¹¹ (display only)."""
    return re.sub(r"(?<![\w.])(\d+(?:\.\d+)?)e([+-]\d+)(?!\w)", lambda m: f"{m.group(1)}×10{str(int(m.group(2))).translate(SUP)}", t)


def sentences(text):
    """Split at '. ' before a capital letter or digit, outside brackets and not after an abbreviation."""
    res, depth, start = [], 0, 0
    for i, ch in enumerate(text):
        if ch in "([{":
            depth += 1
        elif ch in ")]}":
            depth = max(0, depth - 1)
        elif ch == "." and depth == 0 and text[i + 1:i + 2] == " " and re.match(r"[A-ZΑ-Ω0-9(]", text[i + 2:i + 3] or ""):
            before = text[start:i]
            if any(before.endswith(a) for a in ABBR) or (re.search(r"\d$", before) and text[i + 2:i + 3].isdigit()):
                continue
            res.append(text[start:i + 1].strip())
            start = i + 2
    if text[start:].strip():
        res.append(text[start:].strip())
    return res


def split_semi(text):
    """Split at '; ' outside brackets."""
    out, depth, cur = [], 0, ""
    for i, ch in enumerate(text):
        if ch in "([{":
            depth += 1
        elif ch in ")]}":
            depth = max(0, depth - 1)
        if ch == ";" and depth == 0:
            out.append(cur.strip())
            cur = ""
        else:
            cur += ch
    if cur.strip():
        out.append(cur.strip())
    return [o for o in out if o]


def is_formula(t):
    """A short line made of symbols and numbers rather than words."""
    if not re.search(r"[=≈⇒→]", t) or len(t) > 130:
        return False
    return len(re.findall(r"[A-Za-z]{5,}", re.sub(r"\([^)]*\)", "", t))) <= 1


def head_split(t):
    """'Label: rest' -> (label, rest); the label is a short noun phrase, never a formula or a sentence."""
    depth = 0
    for i, ch in enumerate(t[:80]):
        if ch in "([{":
            depth += 1
        elif ch in ")]}":
            depth = max(0, depth - 1)
        elif ch == ":" and depth == 0 and t[i + 1:i + 2] == " ":
            lab = t[:i]
            plain = re.sub(r"\([^)]*\)", "", lab)
            if re.search(r"[=≈→⇒;]", plain) or len(plain.split()) > 6 or not plain.strip():
                return "", t
            return lab, t[i + 2:]
    return "", t


def formula_split(t):
    """'dI/ds = … : explanation' -> (formula, explanation) when the part before the colon is a formula."""
    depth = 0
    for i, ch in enumerate(t):
        if ch in "([{":
            depth += 1
        elif ch in ")]}":
            depth = max(0, depth - 1)
        elif ch == ":" and depth == 0 and t[i + 1:i + 2] == " ":
            if is_formula(t[:i]) and re.search(r"[A-Za-z]{4,}", t[i + 2:]):
                return t[:i], t[i + 2:]
            break
    return t, ""


def li(text, extra=""):
    """One line: formula lines are set apart; '+ ' and '− ' mark advantages and limits; an inline label is bold."""
    t = sci(text.strip().rstrip(";"))
    cls = []
    m = re.match(r"^([+−])\s+(.*)$", t)
    if m:
        cls.append("pro" if m.group(1) == "+" else "con")
        t = m.group(2)
    lab, rest = head_split(t)
    pre = f'<b class="ah">{html.escape(lab)}</b> ' if lab else ""
    t2 = rest if lab else t
    body = subs(html.escape(t2, quote=False))
    if is_formula(t2):
        cls.append("fx")
        t2 = t2.rstrip(".")
        TEXQ.append(TX.to_tex(t2))
        body = f'<span class="tx" data-t="{len(TEXQ) - 1}">{html.escape(t2, quote=False)}</span>'
    return f'<li class="{" ".join(cls + ([extra] if extra else []))}">{pre}{body}</li>'.replace(' class=""', "")


def tex_finalize(page):
    """Replace the plain formula of every .tx span by its KaTeX rendering (build time, node); keep plain text if KaTeX refuses."""
    done = TX.render_all(TEXQ)
    ok = sum(1 for d in done if d)

    def put(m):
        h = done[int(m.group(1))]
        return f'<span class="tx">{h}</span>' if h else m.group(0)
    out = re.sub(r'<span class="tx" data-t="(\d+)">(.*?)</span>', put, page)
    print("FORMULAS: %d of %d answer formulas typeset with KaTeX" % (ok, len(TEXQ)))
    return out


def block_html(text):
    """One part of an answer, as lines: every sentence is a line, '; ' makes steps, 'Label:' becomes a heading, numbers make a list."""
    nodes = []                     # (kind, html)
    for sent in sentences(text.strip()):
        sent = sci(sent)
        num = re.match(r"^\(?(\d)\)\s+(.*)$", sent)
        if num:                    # '1) …' sentences form a numbered list
            nodes.append(("ol", li(num.group(2))))
            continue
        marks = list(re.finditer(r"(?:(?<=\s)|^)\(?(\d)\)\s", sent))
        if len(marks) >= 2:        # 'Heading: (1) … ; (2) …' inside one sentence
            pre = sent[:marks[0].start()].strip()
            if pre:
                nodes.append(("ul", f'<li class="lead">{html.escape(pre, quote=False)}</li>' if pre.endswith(":") else li(pre)))
            for k, mk in enumerate(marks):
                end = marks[k + 1].start() if k + 1 < len(marks) else len(sent)
                steps = split_semi(sent[mk.end():end])
                nodes.append(("ol", li(steps[0])))
                if k + 1 == len(marks):          # what follows the last number is a separate point
                    nodes.extend(("ul", li(x)) for x in steps[1:])
            continue
        if sent.endswith(":") and len(sent) < 60:     # a line that only introduces what follows
            nodes.append(("ul", f'<li class="lead">{html.escape(sent[:-1], quote=False)}:</li>'))
            continue
        lab, rest = head_split(sent)
        steps = split_semi(rest if lab else sent)
        if lab and (len(steps) > 1 or len(rest) > 60 or is_formula(steps[0])):
            nodes.append(("grp", f'<li class="grp"><b class="ah">{html.escape(lab)}</b><ul>{"".join(li(x) for x in steps)}</ul></li>'))
            continue
        if lab:
            nodes.append(("ul", li(sent)))
            continue
        flat = []
        for x in steps:                                  # a derivation 'a ⇒ b ⇒ c' is one line per step
            parts = x.split(" ⇒ ")
            flat += [parts[0]] + ["⇒ " + q for q in parts[1:]] if len(parts) >= 3 else [x]
        for x in flat:
            f, ex = formula_split(x)
            if ex:
                nodes.append(("ul", li(f)))
                nodes.append(("ul", li(ex)))
            else:
                nodes.append(("ul", li(x)))
    # the last formula line of a calculation is the result
    fx = [i for i, (k, h) in enumerate(nodes) if k == "ul" and 'class="fx' in h]
    if len(fx) >= 2 and re.search(r"[=≈⇒]\s*[^=≈⇒]*\d", re.sub(r"<[^>]+>", "", nodes[fx[-1]][1])) and fx[-1] == len(nodes) - 1:
        k, h = nodes[fx[-1]]
        nodes[fx[-1]] = (k, h.replace('class="fx', 'class="fx res', 1))
    out, i = [], 0
    while i < len(nodes):
        k = nodes[i][0]
        if k == "grp":
            out.append(nodes[i][1]); i += 1
            continue
        j = i
        while j < len(nodes) and nodes[j][0] == k:
            j += 1
        out.append(f'<{k} class="ans{" num" if k == "ol" else ""}">' + "".join(h for _, h in nodes[i:j]) + f"</{k}>")
        i = j
    return "".join(out)


def answer_html(sol):
    """Model answer as labelled parts (a) (b) (c) each with its own lines of reasoning and formulas."""
    parts, cur = [], None
    for line in [l.strip() for l in sol.strip().split("\n") if l.strip()]:
        pieces = re.split(r"(?<=[.)\]])\s+(?=\([a-z]\)(?:\([ivx]+\))?\s)", line)
        for piece in pieces:
            m = re.match(r"^\(([a-z])\)((?:\([ivx]+\))?)\s*(.*)$", piece, re.S)
            if m:
                cur = [f"({m.group(1)}){m.group(2)}", m.group(3)]
                parts.append(cur)
            elif cur is not None and not re.match(r"^[A-Z][\w’' /–&-]{0,38}:\s", piece) and not re.match(r"^[A-Z]", piece):
                cur[1] += " " + piece
            else:
                cur = ["", piece]
                parts.append(cur)
    out = []
    for lab, txt in parts:
        chip = f'<span class="pl">{html.escape(lab)}</span>' if lab else '<span class="pl none"></span>'
        out.append(f'<div class="apart">{chip}<div class="pb">{block_html(txt)}</div></div>')
    return "".join(out)


# ------------------------------------------------------------------ cards
LV, TT, ROLES, ALL3 = {}, {}, {}, []
SEC_OF_PAGE = {}


def slide_item(lid, s):
    n = s["n"]
    img = f"../lectures/img/{lid}/{n:03d}.webp"
    from PIL import Image
    with Image.open(ROOT / "lectures" / "img" / lid / f"{n:03d}.webp") as im:
        w, h = im.size
    en, vi = s["t"]
    chips = LW.module_chips(n)
    eq, sq = ROLES.get(n, (set(), set()))
    qchips = "".join(qc(q, f"Exam Q{q}", tip=f"Essential for exam question {q}: {X.QUESTIONS[q][0][0]}. Click to open the real question.") for q in sorted(eq))
    qchips += "".join(qc(q, f"Q{q} support", tip=f"Supporting slide for exam question {q}", cls="sup") for q in sorted(sq))
    upg = ""
    if n in X.UPGRADES:
        qs_, why_en, why_vi = X.UPGRADES[n]
        upg = f'<span class="upg" title="{E(why_en)}">↑ {bi("raised to ★★★", "nâng lên ★★★")} · Q{",".join(map(str, qs_))}</span>'
    p3 = [k for k in ALL3 if k < n]; n3 = [k for k in ALL3 if k > n]
    pn = ""
    if p3:
        pn += f'<a class="pn" href="#s{p3[-1]}" title="{E(TT[p3[-1]])}">◀ {bi("previous", "trước")} ★★★ p.{p3[-1]}</a>'
    if n3:
        pn += f'<a class="pn" href="#s{n3[0]}" title="{E(TT[n3[0]])}">{bi("next", "sau")} ★★★ p.{n3[0]} ▶</a>'
    o = [f'<section class="item lslide" id="s{n}" data-kind="slide" data-v="{s["v"]}" data-sec="{lid}" data-qe="{" ".join(map(str, sorted(eq)))}" data-qs="{" ".join(map(str, sorted(sq)))}">'
         f'<div class="lhead"><span class="num">Slide {n}</span><a class="perma" href="#s{n}" title="Permalink to this slide">#</a><h3>{bi(E(en), E(vi))}</h3>'
         f'<span class="lvl v{s["v"]}">{stars(s["v"])} {bi(*LEVELS[s["v"]])}</span>{upg}{qchips}'
         f'<a class="secchip" href="#{lid}" title="Section head">{lid}</a><a class="mapback" href="#exammap" title="Back to the exam map">↑ {bi("Exam map", "Bản đồ đề thi")}</a>{chips}</div>']
    o.append(f'<div class="lgrid"><a class="lpic" href="{img}" target="_blank" rel="noopener" title="Open the picture in a new tab"><img loading="lazy" decoding="async" width="{w}" height="{h}" src="{img}" alt="{E(f"Slide {n}: {en}")}"></a>'
             f'<div class="ltext">{scripts(s["en"], s["vi"])}')
    if s["why"]:
        o.append(f'<div class="fbw"><b>{bi("Why it matters", "Giá trị")}:</b>{scripts(*s["why"])}</div>')
    o.append("</div></div>")
    for k, e in enumerate(s["ex"], 1):
        ans = bi(inline(e["a"][0]), inline(e["a"][1])) if isinstance(e["a"], tuple) else inline(e["a"])
        mark = f'<span class="tag okt">{bi("✓ checked by computer algebra", "✓ đã kiểm tra bằng máy")}</span>' if e["chk"] is not None else ""
        o.append(f'<div class="ex"><div class="exh">{bi("Exercise", "Bài tập")} {n}.{k} {mark}</div>{scripts(e["q"], e["qv"])}'
                 f'<details class="sol"><summary>{bi("Answer and solution", "Đáp án và lời giải")}</summary><p><b>{bi("Answer", "Đáp án")}:</b> {ans}</p>{scripts(e["s"], e["sv"])}</details></div>')
    o.append(f'<div class="lnav">{pn}</div></section>')
    return "".join(o)


def head_item(lid, mod, counts, exn, first_test):
    _, first, last, en, vi, mids = LW.entry(lid)
    L = mod.LECTURE
    info = LW.modules_info()
    modlinks = " ".join(f'<a class="modchip" href="../lessons/{info[m][1]}/index.html">{E(info[m][2])}</a>' for m in mids)
    c3, c2, c1 = counts[3], counts[2], counts[1]
    exq = [n for n, s_ in EXAM_SECTION.items() if s_ == lid]
    exlinks = " ".join(qc(n, f"Q{n}", tip=f"Real exam question {n} is answered in this section") for n in exq)
    jump_links = (f'<a href="#s{first}">{bi("first slide", "slide đầu")} (p.{first})</a> · '
                  + (f'<a href="#{first_test}">{bi("this section’s test", "bài kiểm tra của phần")}</a> · ' if first_test else "")
                  + (f'{bi("real exam questions here", "câu hỏi thi thật ở đây")}: {exlinks} · ' if exq else "")
                  + f'<a href="#exammap">↑ {bi("Exam map", "Bản đồ đề thi")}</a>')
    return (f'<section class="item sechead" id="{lid}" data-kind="head" data-v="3" data-sec="{lid}"><div class="secnum">{bi("Section", "Phần")} {lid[1:]} {bi("of 10", "trên 10")} · {bi("pages", "trang")} {first}–{last}</div>'
            f'<h2>{lid} · {bi(E(en), E(vi))}</h2>'
            f'<div class="secstat"><span class="lvl v3">★★★ {c3}</span> <span class="lvl v2">★★ {c2}</span> <span class="lvl v1">★ {c1}</span> <span class="muted">{bi("slides", "slide")} · {exn} {bi("exercises", "bài tập")}</span></div>'
            f'<p class="secjump">{jump_links}</p>'
            f'<details class="secintro" open><summary>{bi("Overview of this section", "Tổng quan phần này")}</summary>{scripts(*L["intro"])}</details>'
            f'<p class="secmeta"><a href="../lectures/pdf/{lid}-Lecture-script.pdf">{bi("Printable script (PDF)", "Bản in lời giảng (PDF)")}</a> · <b>{bi("Modules", "Module")}:</b> {modlinks}</p></section>')


def mcq_html(m):
    names = QLEVEL_NAME
    opts = "".join(f'<li><button type="button" data-i="{i}"><b>{"ABCD"[i]}.</b> {E(o)}</button></li>' for i, o in enumerate(m["opts"]))
    src = m.get("src", "")
    tag = (f'<span class="orig" title="{E(src)}">{bi("from the course material", "từ tài liệu khóa học")}</span>' if m.get("origin") == "goc"
           else f'<span class="orig add" title="{E(src)}">{bi("added for practice", "bổ sung luyện tập")}</span>')
    return (f'<div class="q" id="q-{m["id"]}" data-v="{m["level"]}" data-id="{m["id"]}" data-c="{m["correct"]}"><div class="qh"><span class="qid">{m["id"]}</span> {lvl_chip(m["level"], names)} '
            f'<span class="topic">{E(m["topic"])}</span> {tag}</div><p class="qt">{E(m["q"])}</p><ol class="opts">{opts}</ol>'
            f'<div class="fb" hidden><div class="fbv"></div><div class="fbw"><b>{bi("Why", "Giải thích")}:</b> {E(m["explain"])}</div><span class="muted src">{E(src)}</span></div></div>')


def essay_html(e, key=None):
    return (f'<details class="sol essay" data-v="{e["level"]}" id="e-{e["id"]}"><summary>{lvl_chip(e["level"], QLEVEL_NAME)} <b>{E(e["id"])}</b> · {E(e["topic"])} — {bi("question and model answer", "đề và đáp án mẫu")}</summary>'
            f'<div class="aq"><b class="alab">{bi("Question", "Đề bài")}</b>{rich(e["q"])}</div>'
            f'<div class="aa"><b class="alab">{bi("Model answer", "Đáp án mẫu")}</b>{answer_html(e["sol"])}</div></details>')


def related(sec, mods):
    """Links to the slides behind a test: the lecture strip of each module (lecture_pages.MODPAGES) inside the section."""
    if sec == FIN:
        lo, hi = 1, 233
    else:
        _, lo, hi, *_ = LW.entry(sec)
    pages = sorted({p for m in mods for p in LP.MODPAGES.get(m, []) if lo <= p <= hi and p in LV})
    if not pages:
        return ""
    return (f'<p class="rel"><b>{bi("Slides behind these questions", "Slide liên quan")}:</b> ' + "".join(sref(p, TT, LV) for p in pages[:14])
            + f' <span class="muted">({bi("module lecture strips", "dải bài giảng của module")})</span></p>')


def anchor_test(sec, state):
    if state.get(sec):
        return ""
    state[sec] = True
    return f'<span id="test-{sec}" class="tanchor"></span>'


def exam_item(sec, n, text, essays_for, state):
    body = "".join(essay_html(e) for e in essays_for)
    eq = X.essential(n)
    sq = X.supporting(n)
    studs = "".join(sref(k, TT, LV, "e") for k in eq)
    studs_s = "".join(sref(k, TT, LV, "s") for k in sq)
    parts = "".join(f'<li><b>{bi(E(p[0][0]), E(p[0][1]))}</b>: ' + "".join(sref(k, TT, LV, "e") for k in p[1]) + "</li>" for p in X.QUESTIONS[n][1])
    return (f'<section class="item testitem exam" id="exam{n}" data-kind="exam" data-q="{n}" data-v="3" data-sec="{sec}" style="--qcol:{QCOL[n]}">{anchor_test(sec, state)}'
            f'<div class="thead"><span class="stamp">{STAMP}</span> {qc(n, f"Q{n}", "#exam%d" % n, "Exam question %d" % n)} <b>{bi("Exam question", "Câu hỏi thi")} {n}</b> {lvl_chip(3, QLEVEL_NAME)}'
            f' <a class="mapback" href="#exammap">↑ {bi("Exam map", "Bản đồ đề thi")}</a> <button type="button" class="routebtn" data-route="{n}">{bi(f"Study only the route for Q{n}", f"Chỉ học lộ trình Q{n}")}</button></div>'
            f'<p class="examq">{E(text)}</p>'
            f'<div class="study"><b>{bi("Slides to study", "Slide cần học")} ({len(eq)} ★★★):</b> {studs}<ul class="partlist">{parts}</ul>'
            f'<span class="muted">{bi("supporting", "hỗ trợ")}:</span> {studs_s}</div>'
            f'<p class="muted">{bi("Answer it yourself first, then open the model answers below.", "Hãy tự trả lời trước, rồi mở đáp án mẫu bên dưới.")}</p>{body}</section>')


def quiz_item(sec, k, total, chunk, state):
    v = max(m["level"] for m in chunk)
    return (f'<section class="item testitem quiz" data-kind="quiz" data-v="{v}" data-sec="{sec}">{anchor_test(sec, state)}<div class="thead"><b>{bi("Check yourself", "Tự kiểm tra")} · {sec}</b> '
            f'<span class="muted">{bi("multiple choice", "trắc nghiệm")} {k}/{total}</span> <span class="score"></span> <a class="mapback" href="#exammap">↑ {bi("Exam map", "Bản đồ đề thi")}</a></div>'
            f'{related(sec, sorted({m["mod"] for m in chunk}))}{"".join(mcq_html(m) for m in chunk)}</section>')


def essay_item(sec, essays, state):
    v = max(e["level"] for e in essays)
    return (f'<section class="item testitem essays" data-kind="essay" data-v="{v}" data-sec="{sec}">{anchor_test(sec, state)}<div class="thead"><b>{bi("Practice essays with model answers", "Bài tự luận luyện tập kèm đáp án mẫu")} · {sec}</b> '
            f'<a class="mapback" href="#exammap">↑ {bi("Exam map", "Bản đồ đề thi")}</a></div>{related(sec, sorted({e["mod"] for e in essays}))}'
            f'{"".join(essay_html(e) for e in essays)}</section>')


def finale_items(exams):
    rows = "".join(f'<li>{qc(n, f"Q{n}", tip="Open the real exam question")} <span class="stamp">{STAMP}</span> {E(text[:150])}… <a class="btn alt" href="#exam{n}">{bi("go to the answer", "tới đáp án")} → {EXAM_SECTION[n]}</a></li>' for n, _, text, _ in exams)
    head = (f'<section class="item sechead" id="{FIN}" data-kind="head" data-v="3" data-sec="{FIN}"><div class="secnum">{bi("Finale", "Phần cuối")}</div><h2>{bi(E(FINALE[0][0]), E(FINALE[0][1]))}</h2>'
            f'<p class="secjump"><a href="#examindex">{bi("the eight exam questions", "tám câu hỏi thi")}</a> · <a href="#test-{FIN}">{bi("Big 12 test", "bài kiểm tra Big 12")}</a> · <a href="#exammap">↑ {bi("Exam map", "Bản đồ đề thi")}</a></p>'
            f'{scripts(*FINALE[1])}</section>')
    idx = (f'<section class="item testitem" id="examindex" data-kind="exam" data-v="3" data-sec="{FIN}"><div class="thead"><b>{bi("The eight real exam questions of last year", "Tám câu hỏi thi thật năm ngoái")}</b> '
           f'<a class="mapback" href="#exammap">↑ {bi("Exam map", "Bản đồ đề thi")}</a></div><ol class="exlist">{rows}</ol></section>')
    return head, idx


# ------------------------------------------------------------------ the exam map item (first item of the deck)
def node_counts(a, b):
    c = collections.Counter(LV[n] for n in range(a, b + 1))
    return c


def qgroup(q, nums, leaf):
    first = nums[0]
    tip = f"Q{q} ({X.QUESTIONS[q][0][0]}) is answered here by slide{'s' if len(nums) > 1 else ''} " + ", ".join(f"{n} ({TT[n]})" for n in nums)
    g = qc(q, f"Q{q}", f"#s{first}", tip)
    if leaf:
        g += "".join(f'<a class="qs q{q}" href="#s{n}" title="{E(f"p.{n} {TT[n]}")}">{n}</a>' for n in nums)
    g += f'<a class="qx q{q}" href="#exam{q}" title="Open the real exam question {q} with its model answer">↪</a>'
    return f'<span class="qg">{g}</span>'


def outline_html(nodes, depth=0):
    out = ['<ul class="otree">']
    for nid, en, vi, a, b, kids in nodes:
        c = node_counts(a, b)
        secs = sorted({SEC_OF_PAGE[n] for n in range(a, b + 1)}, key=lambda x: int(x[1:]))
        sc = "".join(f'<a class="secchip" href="#{x}" title="Section head {x}">{x}</a>' for x in secs[:3]) + ('<span class="muted">…</span>' if len(secs) > 3 else "")
        qs_ = []
        for q in sorted(X.QUESTIONS):
            nums = [n for n in X.essential(q) if a <= n <= b]
            if nums:
                qs_.append(qgroup(q, nums, not kids))
        out.append(f'<li class="onode d{depth}" id="onode-{nid.replace('.', '-')}"><div class="orow"><a class="otitle" href="#s{a}" title="Jump to slide {a}">{bi(E(en), E(vi))}</a> '
                   f'<span class="opg">p.{a}–{b}</span> <span class="ost"><span class="lvl v3">★★★ {c[3]}</span><span class="lvl v2">★★ {c[2]}</span><span class="lvl v1">★ {c[1]}</span></span> {sc} {"".join(qs_)}</div>')
        if kids:
            out.append(outline_html(kids, depth + 1))
        out.append("</li>")
    out.append("</ul>")
    return "".join(out)


def qcards_html():
    out = []
    for q in sorted(X.QUESTIONS):
        title, parts = X.QUESTIONS[q]
        rows = ""
        for p in parts:
            rows += (f'<tr><td class="pt">{bi(E(p[0][0]), E(p[0][1]))}</td><td>' + "".join(sref(n, TT, LV, "e") for n in p[1]) + '</td><td class="sup">'
                     + "".join(sref(n, TT, LV, "s") for n in p[2]) + "</td></tr>")
        ne = len(X.essential(q))
        out.append(f'<div class="qcard" id="qcard{q}" style="--qcol:{QCOL[q]}"><div class="qch">{qc(q, f"Q{q}", tip="Open the real question and its model answer")} <b>{bi(E(title[0]), E(title[1]))}</b> '
                   f'<a class="qx q{q}" href="#exam{q}" title="Open the real exam question {q}">↪ {bi("real question", "câu hỏi thật")}</a> '
                   f'<button type="button" class="routebtn" data-route="{q}">{bi(f"Study only the route for Q{q}", f"Chỉ học lộ trình Q{q}")} ({ne} ★★★)</button></div>'
                   f'<table class="qt2"><thead><tr><th>{bi("Required part of the answer", "Phần cần trả lời")}</th><th>{bi("★★★ essential slides", "slide ★★★ thiết yếu")}</th><th>{bi("supporting", "hỗ trợ")}</th></tr></thead><tbody>{rows}</tbody></table></div>')
    return "".join(out)


def map_item(exams):
    legend = "".join('<span class="lg">' + qc(n, f"Q{n}", "#exam%d" % n, f"Exam question {n}: {X.QUESTIONS[n][0][0]}") + f'<span class="qlt">{E(X.QUESTIONS[n][0][0])}</span></span>' for n in sorted(X.QUESTIONS))
    ups = "".join(f'<li>{sref(n, TT, LV)} {qc(X.UPGRADES[n][0][0], "Q%d" % X.UPGRADES[n][0][0], "#exam%d" % X.UPGRADES[n][0][0])} {bi(E(X.UPGRADES[n][1]), E(X.UPGRADES[n][2]))}</li>' for n in sorted(X.UPGRADES))
    nroute = len({n for q in X.QUESTIONS for n in X.essential(q)})
    return (f'<section class="item exmap" id="exammap" data-kind="map" data-v="3" data-sec="Exam map"><div class="secnum">{bi("START HERE", "BẮT ĐẦU TỪ ĐÂY")}</div>'
            f'<h2>★ {bi("Exam map and outline: which slides answer the eight real exam questions", "Bản đồ đề thi và dàn ý: slide nào trả lời tám câu hỏi thi thật")}</h2>'
            f'<p>{bi("Every slide that carries a piece of an answer is rated three stars. The outline below is the outline of the lecture (slide 4), split finer. <b>Click a node</b> to open its first slide; <b>click a coloured Q chip</b> beside a node to open the slide of that node that answers the question (the small numbers are all of its essential slides); <b>click ↪</b> to open the real question of last year with its model answer. The same colour marks the question everywhere: on its slides, on its test and in the table.", "Mỗi slide mang một phần của câu trả lời đều được xếp ba sao. Dàn ý bên dưới là dàn ý của bài giảng (slide 4), chia nhỏ hơn. <b>Bấm vào một nút</b> để mở slide đầu của nó; <b>bấm chip Q có màu</b> cạnh nút để mở slide của nút đó trả lời câu hỏi (các số nhỏ là mọi slide thiết yếu); <b>bấm ↪</b> để mở câu hỏi thật năm ngoái kèm đáp án mẫu. Cùng một màu đánh dấu câu hỏi ở mọi nơi: trên slide, trong bài kiểm tra và trong bảng.")}</p>'
            f'<div class="qlegend">{legend}</div>'
            f'<p class="routebar"><button type="button" class="routebtn all" data-route="0">{bi("Show all slides again", "Hiện lại mọi slide")}</button> '
            f'<span class="muted">{bi(f"Route filter: each Q button studies only that question’s ★★★ slides ({nroute} different slides in all).", f"Bộ lọc lộ trình: mỗi nút Q chỉ học slide ★★★ của câu đó (tổng cộng {nroute} slide khác nhau).")}</span></p>'
            f'<div class="mapgrid"><div class="mapcol"><h3>{bi("① The outline of the lecture, with the questions it feeds", "① Dàn ý bài giảng, kèm các câu hỏi mà nó phục vụ")}</h3>'
            f'<p class="muted">{bi("★★★ / ★★ / ★ = number of slides of the node at each level. W# = lecture section.", "★★★ / ★★ / ★ = số slide của nút ở mỗi mức. W# = phần bài giảng.")}</p>{outline_html(X.OUTLINE)}</div>'
            f'<div class="mapcol"><h3>{bi("② Questions × required parts × slides", "② Câu hỏi × phần cần trả lời × slide")}</h3>{qcards_html()}'
            f'<details class="upglist" open><summary><b>{bi(f"{len(X.UPGRADES)} slides raised to three stars because an answer needs them", f"{len(X.UPGRADES)} slide được nâng lên ba sao vì câu trả lời cần đến chúng")}</b></summary><ul>{ups}</ul></details></div></div></section>')


# ------------------------------------------------------------------ the page
def build():
    TEXQ.clear()
    import lib
    mcq, ess = load_banks()
    exams, _ = load_exam()
    mods = {e[0]: LW.load(e[0]) for e in LW.CATALOGUE}
    assert all(mods.values()), "every lecture script must exist"
    secs = [e[0] for e in LW.CATALOGUE] + [FIN]
    LV.clear(); TT.clear(); ALL3.clear(); SEC_OF_PAGE.clear(); ROLES.clear()
    for lid, mod in mods.items():
        for s in mod.SLIDES:
            LV[s["n"]] = s["v"]; TT[s["n"]] = s["t"][0]; SEC_OF_PAGE[s["n"]] = lid
            if s["v"] == 3:
                ALL3.append(s["n"])
    ALL3.sort()
    ROLES.update(X.slide_roles())
    X.check(LV)
    # every slide belongs to exactly one leaf of the outline
    leaves = []

    def walk(nodes):
        for nid, _, _, a, b, kids in nodes:
            if kids:
                kc = [(k[3], k[4]) for k in kids]
                assert kc[0][0] == a and kc[-1][1] == b and all(kc[i][1] + 1 == kc[i + 1][0] for i in range(len(kc) - 1)), f"outline node {nid}: children do not tile its pages"
                walk(kids)
            else:
                leaves.append((a, b))
    walk(X.OUTLINE)
    assert sorted(n for a, b in leaves for n in range(a, b + 1)) == list(range(1, 234)), "the outline must cover the 233 pages once"

    by_sec = collections.defaultdict(list)
    for m in mcq:
        by_sec[section_of(m["mod"], m["topic"])].append(m)
    exam_essays = {}
    used_e = set()
    for n, part, text, ids in exams:
        exam_essays[n] = [ess[i] for i in ids]
        used_e.update(ids)
    ess_by = collections.defaultdict(list)
    for eid, e in ess.items():
        if eid not in used_e:
            ess_by[ESSAY_SECTION.get(eid) or MOD_SECTION[e["mod"]]].append(e)

    items, cells, tocs = [map_item(exams)], [], []
    tot = collections.Counter(); qtot = collections.Counter(); exn_all = 0
    placed = []
    for sec in secs:
        state = {}
        first_test = None
        has_exam = [n for n, s_ in EXAM_SECTION.items() if s_ == sec]
        qs = sorted(by_sec.get(sec, []), key=lambda m: (m["mod"], m["id"]))
        chunks = [qs[i:i + CHUNK] for i in range(0, len(qs), CHUNK)]
        has_test = bool(has_exam or chunks or ess_by.get(sec))
        first_test = f"test-{sec}" if has_test else None
        if sec == FIN:
            head, idx = finale_items(exams)
            items += [head, idx]
        else:
            mod = mods[sec]
            cnt = collections.Counter(s["v"] for s in mod.SLIDES)
            exn = sum(len(s["ex"]) for s in mod.SLIDES); exn_all += exn
            items.append(head_item(sec, mod, cnt, exn, first_test))
            cells.append(f'<span class="mapsec"><a class="mapname" href="#{sec}" title="Section {sec}">{sec}</a>' + "".join(
                f'<a class="cell v{s["v"]}" href="#s{s["n"]}" data-v="{s["v"]}" data-n="{s["n"]}" title="{E(f"p.{s["n"]} {stars(s["v"])} {s["t"][0]}")}"></a>' for s in mod.SLIDES)
                + (f'<a class="maptest" href="#{first_test}" title="Test of {sec}">✎</a>' if first_test else "") + "</span>")
            for s in mod.SLIDES:
                items.append(slide_item(sec, s)); tot[s["v"]] += 1
        for n, _, text, _ in exams:
            if EXAM_SECTION[n] == sec:
                items.append(exam_item(sec, n, text, exam_essays[n], state))
        for m in qs:
            qtot[m["level"]] += 1; placed.append(m["id"])
        for k, ch in enumerate(chunks, 1):
            items.append(quiz_item(sec, k, len(chunks), ch, state))
        if ess_by.get(sec):
            items.append(essay_item(sec, sorted(ess_by[sec], key=lambda e: e["id"]), state))
        if first_test and sec == FIN:
            pass
        tocs.append(f'<a class="chip" href="#{sec}">{sec}</a>' + (f'<a class="chip t" href="#{first_test}" title="Test of {sec}">✎</a>' if first_test else ""))
    # checks: every question and essay exactly once
    assert sorted(placed) == sorted(m["id"] for m in mcq) and len(set(placed)) == len(mcq), "a multiple-choice question is missing or placed twice"
    shown_e = set(re.findall(r'id="e-([^"]+)"', "".join(items)))
    assert shown_e == set(ess), f"essays missing: {set(ess) - shown_e}; unknown: {shown_e - set(ess)}"
    assert len(re.findall(r'id="e-', "".join(items))) == len(ess), "an essay is shown twice"
    nslides = sum(tot.values())
    assert nslides == 233, nslides
    qcum = {3: qtot[3], 2: qtot[3] + qtot[2], 1: sum(qtot.values())}
    scum = {3: tot[3], 2: tot[3] + tot[2], 1: nslides}

    def btn(v, en, vi):
        return (f'<button type="button" class="dbtn v{v}" data-lvl="{v}"><span class="dstar">{stars(v)}</span> <b>{bi(en, vi)}</b>'
                f'<small>{scum[v]} {bi("slides", "slide")}</small></button>').replace('<button ', f'<button title="{scum[v]} slides · {qcum[v]} questions (multiple choice and essays)" ', 1)
    depth = btn(3, "Core only", "Chỉ cốt lõi") + btn(2, "Important and up", "Quan trọng trở lên") + btn(1, "Everything", "Tất cả")
    routebtns = "".join(f'<button type="button" class="rq q{q}" data-route="{q}" title="Study only the ★★★ slides of exam question {q}: {E(X.QUESTIONS[q][0][0])}">Q{q}</button>' for q in sorted(X.QUESTIONS))
    toolbar = (f'<div id="tb" class="utb"><div class="grp g0"><a class="mapbtn" href="#exammap" title="Jump to the exam map, the first item of the deck">★ {bi("Exam map", "Bản đồ đề thi")}</a>'
               f'<button type="button" id="tbtoggle" class="tbtoggle" aria-expanded="true" aria-controls="tb" title="Hide or show the controls so that they do not cover the slide"><span class="tbh">▲ {bi("Hide controls", "Ẩn thanh điều khiển")}</span><span class="tbs">▼ {bi("Show controls", "Hiện thanh điều khiển")}</span></button></div>'
               f'<div class="grp g1"><span class="gl">① {bi("DEPTH", "ĐỘ SÂU")}</span>{depth}</div>'
               f'<div class="grp g6"><span class="gl">② {bi("EXAM ROUTE", "LỘ TRÌNH THI")}</span><button type="button" class="rq all" data-route="0">{bi("All", "Tất cả")}</button>{routebtns}'
               f'<label class="rsup"><input type="checkbox" id="routesup"> {bi("+ supporting", "+ hỗ trợ")}</label></div>'
               f'<div class="grp g2"><span class="gl">③ {bi("VIEW", "CÁCH XEM")}</span><button type="button" data-view="scroll">{bi("Scroll all", "Cuộn cả trang")}</button>'
               f'<button type="button" data-view="slide">{bi("One at a time", "Từng slide")} (← →)</button></div>'
               f'<div class="grp g3"><span class="gl">④ {bi("LANGUAGE", "NGÔN NGỮ")}</span><button type="button" data-lang-set="en">EN</button><button type="button" data-lang-set="both">EN + VI</button>'
               f'<button type="button" data-lang-set="side" title="English on the left, Vietnamese on the right">EN ‖ VI</button><button type="button" data-lang-set="vi">VI</button></div>'
               f'<div class="grp g4"><span class="gl">⑤ {bi("ANSWERS", "ĐÁP ÁN")}</span><button type="button" id="solall" title="Open or close every solution">{bi("Solutions", "Lời giải")}</button><button type="button" id="resetq" title="Clear the multiple-choice answers saved in this browser">{bi("Reset answers", "Xóa câu đã trả lời")}</button></div>'
               f'<div class="grp g5"><span id="shown" class="shown" aria-live="polite"></span></div></div>')
    howto = (f'<div class="howto"><b class="t">{bi("How to use this page: the clicks that matter", "Cách dùng trang này: những chỗ cần bấm")}</b>'
             f'<ol><li><b>{bi("Depth", "Độ sâu")}</b> (<span class="lvl v3">★★★</span> / <span class="lvl v2">★★</span> / <span class="lvl v1">★</span>): '
             f'{bi(f"click <b>★★★ Core only</b> and only the {scum[3]} slides rated three stars stay (the ones to learn first); click <b>★★ Important and up</b> to keep {scum[2]} slides (three and two stars); click <b>★ Everything</b> to bring back all {nslides}", f"bấm <b>★★★ Chỉ cốt lõi</b> thì chỉ còn {scum[3]} slide ba sao (những slide học trước); bấm <b>★★ Quan trọng trở lên</b> thì còn {scum[2]} slide (ba và hai sao); bấm <b>★ Tất cả</b> để hiện đủ {nslides}")}. '
             f'{bi("Exercises and test questions follow the same filter.", "Bài tập và câu hỏi kiểm tra cũng lọc theo cùng mức.")}</li>'
             f'<li><b>{bi("Exam route", "Lộ trình thi")}</b>: {bi("click <b>Q3</b> (or any Q) in the toolbar to keep only the slides that answer that real exam question; click <b>All</b> to leave. The <b>★ Exam map</b> button, always on screen, takes you back to the map of questions, outline and slides.", "bấm <b>Q3</b> (hoặc Q bất kỳ) trên thanh công cụ để chỉ giữ các slide trả lời câu hỏi thi thật đó; bấm <b>Tất cả</b> để thoát. Nút <b>★ Bản đồ đề thi</b>, luôn hiện trên màn hình, đưa bạn về bản đồ câu hỏi, dàn ý và slide.")}</li>'
             f'<li><b>{bi("View", "Cách xem")}</b>: {bi("<i>Scroll all</i> shows the whole deck on one page; <i>One at a time</i> shows one slide with its script and exercises, and the arrow keys move on", "<i>Cuộn cả trang</i> hiện cả bộ trên một trang; <i>Từng slide</i> hiện một slide kèm lời giảng và bài tập, phím mũi tên để đi tiếp")}.</li>'
             f'<li><b>{bi("Language", "Ngôn ngữ")}</b>: {bi("English, English + Vietnamese, <b>EN ‖ VI side by side</b>, or Vietnamese", "tiếng Anh, tiếng Anh + tiếng Việt, <b>EN ‖ VI cạnh nhau</b>, hoặc tiếng Việt")}.</li>'
             f'<li><b>{bi("Answers", "Đáp án")}</b>: {bi("open all solutions at once, or click a question to answer it", "mở mọi lời giải cùng lúc, hoặc bấm vào câu hỏi để trả lời")}.</li></ol>'
             f'<p class="muted">{bi("After the slides of each section you find that section’s test: the real exam questions of last year (red stamp), multiple-choice questions and essays with model answers. The coloured strip below is a map of the whole deck: click a square to jump to that slide, a section name for its head, ✎ for its test.", "Sau các slide của mỗi phần là bài kiểm tra của phần đó: các câu hỏi thi thật năm ngoái (tem đỏ), câu trắc nghiệm và bài tự luận kèm đáp án mẫu. Dải màu bên dưới là bản đồ cả bộ: bấm một ô để nhảy tới slide đó, tên phần để tới đầu phần, ✎ để tới bài kiểm tra.")}</p></div>')
    minimap = (f'<div id="map" class="umap" aria-label="Deck map"><div class="maplegend"><span class="lvl v3">★★★</span> <span class="lvl v2">★★</span> <span class="lvl v1">★</span> '
               f'<span class="muted">{bi("click a square to jump", "bấm một ô để nhảy tới")}</span></div>{"".join(cells)}</div>')
    sect = f'<nav class="usec" aria-label="Sections"><b>{bi("Sections", "Các phần")}:</b> <a class="chip m" href="#exammap">★ {bi("Exam map", "Bản đồ đề thi")}</a>{"".join(tocs)}</nav>'
    nav = (f'<div id="unav" class="unav"><button type="button" id="uprev">◀ {bi("Previous", "Trước")}</button><span id="upos">–</span><input id="useek" type="range" min="0" max="0" value="0" aria-label="Position in the deck">'
           f'<button type="button" id="unext">{bi("Next", "Sau")} ▶</button></div>'
           f'<a id="mapfab" class="mapfab" href="#exammap" title="Back to the exam map (questions, outline, slides)">★ <span class="fl">{bi("Exam map", "Bản đồ đề thi")}</span></a>')
    body = (f'<p class="crumbs"><a href="../index.html">Home</a> › Ultimate deck</p>'
            f'<h1>{bi("Ultimate deck: the whole course in one slide show", "Bộ ultimate: cả khóa học trong một bộ slide")}</h1>'
            f'<p class="lead">{bi(f"All {nslides} slides of the lecture master of J. Cuesta (UPEC) with their walkthrough, joined in lecture order with no module split, plus {exn_all} exercises, {len(mcq)} multiple-choice questions, {len(ess)} essays and the eight real exam questions, each in the section where it is taught.", f"Cả {nslides} slide của bài giảng master của J. Cuesta (UPEC) kèm lời giảng, nối theo thứ tự bài giảng, không chia theo module, cùng {exn_all} bài tập, {len(mcq)} câu trắc nghiệm, {len(ess)} bài tự luận và tám câu hỏi thi thật, mỗi câu nằm ở phần dạy nó.")}</p>'
            f'{howto}{toolbar}{minimap}{sect}<div id="stage">{"".join(items)}</div>{nav}')
    body = tex_finalize(body)
    qcss = "".join(f"--q{q}:{c};" for q, c in QCOL.items())
    head = (f'<link rel="stylesheet" href="../_shared/vendor/katex/katex.min.css"><link rel="stylesheet" href="../_shared/lectures.css"><link rel="stylesheet" href="../_shared/ultimate.css"><style>:root{{{qcss}}}header.top{{position:static!important}}</style>'
            "<script>(function(){try{var l=JSON.parse(localStorage.getItem('ars:lec')||'null');if(l==='both'||l==='vi'||l==='side')document.documentElement.setAttribute('data-lec',l)}catch(e){}})();</script>")
    lib.write("ultimate/index.html", lib.page("Ultimate deck", body, 1,
              desc="All 233 lecture slides with walkthrough in one deck, exam map of the 8 real questions, filter by 3 / 2 / 1 stars, section tests and model answers",
              scripts=["vendor/katex/katex.min.js", "vendor/katex/auto-render.min.js", "ultimate.js"], extra_head=head))
    nup = len(X.UPGRADES)
    print("ULTIMATE: %d slides (%d core, %d important, %d context; %d raised to core for the exam map), %d exercises, %d multiple-choice, %d essays, 8 real exam questions; ALL CHECKS PASSED" % (nslides, tot[3], tot[2], tot[1], nup, exn_all, len(mcq), len(ess)))
    return nslides


if __name__ == "__main__":
    build()
