#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""BP311 Ultimate deck: both lectures in ONE page (ultimate/index.html). First item: the question
map (build/question_map.py); then each lecture's head and every slide in lecture order. Data
loading and the page shell are reused from build/site.py.

    python3 build/ultimate.py              build from this project
    python3 build/ultimate.py --strict     fail if any lecture slide or a lecture's bank is missing
    python3 build/ultimate.py --root DIR   build from/into another tree (fixtures, outside the site)

A missing slide entry does not stop the build: the slide shows its picture and a "not built yet"
line, and a warning is printed. Run again (with --strict) when the data is in.
Also refreshes the star-raise log section of data/verify/printed_questions.md.
"""
import argparse
import collections
import importlib.util
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))

import question_map as QM  # noqa: E402

# build/site.py, loaded by path: "import site" would give the standard library module.
_spec = importlib.util.spec_from_file_location('bp311_site', HERE / 'site.py')
SITE = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(SITE)

PAGES = {lec: v['slides'] for lec, v in SITE.LECTURES.items()}
LVLN = {'v1': 1, 'v2': 2, 'v3': 3}
STARS = {1: '\u2605', 2: '\u2605\u2605', 3: '\u2605\u2605\u2605'}
NAME = {3: 'Core', 2: 'Important', 1: 'Everything'}
TAG = {1: 'Context', 2: 'Important', 3: 'Core'}
LOG_A, LOG_B = '<!-- star-raise-log:begin (written by build/ultimate.py) -->', '<!-- star-raise-log:end -->'
bi, sc, money = SITE.bi, SITE.sc, SITE.money


# ------------------------------------------------------------------------------------ data
def load(root):
    slides, missing = {}, []
    for lec, total in PAGES.items():
        got = SITE.load_lecture(root, lec)
        gap = [n for n in range(1, total + 1) if n not in got]
        if gap:
            missing.append('%s slides %s' % (lec, ', '.join(map(str, gap[:6])) + (' ... (%d)' % len(gap) if len(gap) > 6 else '')))
        slides[lec] = [(n, got.get(n)) for n in range(1, total + 1)]
    bank = SITE.load_bank(root)
    topics, roles, sole, problems = QM.build_map(bank, PAGES)
    return {'slides': slides, 'missing': missing, 'bank': bank, 'topics': topics, 'roles': roles,
            'sole': sole, 'problems': problems,
            'levels': {(lec, n): LVLN[SITE.lvl_of(s)] for lec in slides for n, s in slides[lec]},
            'titles': {(lec, n): (s['title'][0] if s else 'Slide %d' % n) for lec in slides for n, s in slides[lec]}}


def exercises(s):
    return [e for e in (s or {}).get('ex') or [] if isinstance(e, dict) and SITE.is_pair(e.get('q')) and SITE.is_pair(e.get('sol'))]


# ------------------------------------------------------------------------------------ html helpers
def pair(en_html, vi_html):
    """EN + VI blocks, wrapped in .scp at build time so that the 'side' mode lays them in columns."""
    return '<div class="scp">%s</div>' % sc(en_html, vi_html)


def para(s):
    s = money(str(s))
    return s if s.lstrip().startswith(('<p', '<ul', '<ol', '<div', '<table')) else '<p>%s</p>' % s


def chip(lec, n, lv):
    return ('<a class="modchip v%d" href="#%s-s%d" title="%s slide %d, %s">%s <span class="st">%s</span></a>'
            % (lv[(lec, n)], lec, n, lec, n, TAG[lv[(lec, n)]], n, STARS[lv[(lec, n)]]))


def anchor(lec, slug):
    return 'qmap-%s-%s' % (lec, re.sub(r'[^A-Za-z0-9_-]', '-', slug))


# ------------------------------------------------------------------------------------ question map
def qhead(kind, q):
    return '<div class="exh">%s <span class="tag">%s</span><span class="tag">%s</span></div>' % (kind, q['id'], q['src'])


def mcq_html(q):
    def side(i):
        return para(q['q'][i]) + '<ol type="A">%s</ol>' % ''.join('<li>%s</li>' % money(o[i]) for o in q['o'])

    def ans(i, word):
        return '<p><b>%s %s.</b> %s</p>%s' % (word, 'ABCD'[q['c']], money(q['o'][q['c']][i]), para(q['why'][i]))

    return ('<div class="ex qitem" id="q-%s">%s%s<details class="sol"><summary>Answer</summary>%s</details></div>'
            % (q['id'], qhead('Multiple choice', q), pair(side(0), side(1)), pair(ans(0, 'Answer'), ans(1, '\u0110\u00e1p \u00e1n'))))


def essay_html(q):
    def side(i, head):
        return para(q['model'][i]) + '<p><b>%s</b></p><ul>%s</ul>' % (head, ''.join('<li>%s</li>' % money(r[i]) for r in q['rubric']))

    return ('<div class="ex qitem" id="q-%s">%s%s<details class="sol"><summary>Model answer</summary>%s</details></div>'
            % (q['id'], qhead('Written question', q), pair(para(q['q'][0]), para(q['q'][1])),
               pair(side(0, 'Self-check rubric'), side(1, 'Ti\u00eau ch\u00ed t\u1ef1 ch\u1ea5m'))))


def map_item(d, lv, up, kept):
    secs = []
    for lec in PAGES:
        blocks = []
        for g in d['topics'][lec]:
            qs = ''.join(mcq_html(q) for q in g['mcq']) + ''.join(essay_html(q) for q in g['essay'])
            blocks.append(
                '<div class="qtopic" id="%s"><h4>%s</h4>'
                '<p class="chips"><b>Essential slides</b> %s</p><p class="chips"><b>Supporting</b> %s</p>'
                '<details class="qlist"><summary>Questions: %d multiple choice, %d written</summary>%s</details></div>'
                % (anchor(lec, g['slug']), bi(*QM.topic_name(d['bank'], g['slug'])),
                   ''.join(chip(lec, n, lv) for n in g['essential']) or '&ndash;',
                   ''.join(chip(lec, n, lv) for n in g['supporting']) or '&ndash;',
                   len(g['mcq']), len(g['essay']), qs))
        secs.append('<details class="qlecsec" id="qmap-%s" open><summary><b>%s</b> &middot; %s</summary>%s</details>'
                    % (lec, lec, bi(*SITE.LECTURES[lec]['title']), ''.join(blocks) or '<p class="muted">No questions for this lecture yet.</p>'))

    def table(cls, title, items):
        if not items:
            return ''
        rows = ''.join('<tr><td>%s</td><td>%s</td><td>%s &rarr; %s</td><td>%s</td></tr>'
                       % (lec, chip(lec, n, lv), STARS[old], STARS[lv[(lec, n)]], bi(en, vi)) for lec, n, old, en, vi in items)
        return ('<details class="qlecsec %s"><summary><b>%s (%d)</b></summary><div class="scroll"><table class="t left">'
                '<tr><th>Lecture</th><th>Slide</th><th>Stars</th><th>Reason</th></tr>%s</table></div></details>'
                % (cls, title, len(items), rows))

    nm, ne = len(d['bank']['mcq']), len(d['bank']['essay'])
    intro = pair(
        '<p>No slide of either lecture prints a question or an exercise, so this map is <b>not an exam map</b>: it groups '
        'the %d multiple-choice and %d written questions made for this site by lecture and topic, and links each topic to '
        'the slides it comes from. An <b>essential</b> slide is the only cited source of at least one multiple-choice '
        'question. The mapping was made by the page builder and has not been approved by the lecturer.</p>' % (nm, ne),
        '<p>Kh\u00f4ng slide n\u00e0o c\u1ee7a hai b\u00e0i in s\u1eb5n c\u00e2u h\u1ecfi hay b\u00e0i t\u1eadp, n\u00ean \u0111\u00e2y <b>kh\u00f4ng ph\u1ea3i b\u1ea3n \u0111\u1ed3 \u0111\u1ec1 thi</b>: '
        'trang n\u00e0y nh\u00f3m %d c\u00e2u tr\u1eafc nghi\u1ec7m v\u00e0 %d c\u00e2u t\u1ef1 lu\u1eadn do trang web so\u1ea1n theo b\u00e0i v\u00e0 ch\u1ee7 \u0111\u1ec1, k\u00e8m li\u00ean k\u1ebft '
        't\u1edbi slide ngu\u1ed3n. Slide <b>thi\u1ebft y\u1ebfu</b> l\u00e0 ngu\u1ed3n tr\u00edch d\u1eabn duy nh\u1ea5t c\u1ee7a \u00edt nh\u1ea5t m\u1ed9t c\u00e2u tr\u1eafc nghi\u1ec7m. '
        'B\u1ea3n \u00e1nh x\u1ea1 do ng\u01b0\u1eddi d\u1ef1ng trang th\u1ef1c hi\u1ec7n, ch\u01b0a \u0111\u01b0\u1ee3c gi\u1ea3ng vi\u00ean duy\u1ec7t.</p>' % (nm, ne))
    return ('<section class="item exmap" id="qmap" data-kind="map" data-v="3" data-sec="Question map">'
            '<div class="secnum">START HERE</div><h2>Question map</h2>%s<div class="mapgrid">%s%s%s</div></section>'
            % (intro, ''.join(secs), table('uplog', 'Slides raised to three stars by this map', up),
               table('keptlog', 'Essential candidates reviewed and not raised', kept)))


# ------------------------------------------------------------------------------------ cards
def slide_item(root, lec, n, s, d, lv, raised):
    v = lv[(lec, n)]
    img = '../assets/slides/%s/s%d.jpg' % (lec, n)
    size = SITE.jpeg_size(Path(root) / 'assets' / 'slides' / lec / ('s%d.jpg' % n))
    dims = ' width="%d" height="%d"' % size if size else ''
    title = s['title'] if s else ['Slide %d' % n, 'Slide %d' % n]
    head = ('<div class="lhead"><span class="num">%s &middot; Slide %d</span><a class="perma" href="#%s-s%d" title="Permalink">#</a>'
            '<h3>%s</h3><span class="lvl v%d">%s %s</span>%s<a class="mapback" href="#qmap">&uarr; Question map</a>'
            '<a class="wt" href="../lectures/%s.html#s%d">Walkthrough &#8599;</a></div>'
            % (lec, n, lec, n, bi(*title), v, STARS[v], TAG[v],
               '<span class="tag raised" title="Raised by the question map">raised</span>' if (lec, n) in raised else '', lec, n))
    pic = ('<a class="lpic" href="%s" target="_blank" rel="noopener"><img loading="lazy" decoding="async"%s src="%s" alt="%s"></a>'
           % (img, dims, img, '%s slide %d: %s' % (lec, n, SITE.plain(title[0]))))
    body = ex = ''
    if s:
        body = pair(money(s['en']), money(s['vi']))
        if SITE.is_pair(s.get('why')):
            body += '<div class="why"><b>Why it matters</b>%s</div>' % pair(para(s['why'][0]), para(s['why'][1]))
        ex = ''.join('<div class="ex"><div class="exh">Exercise</div>%s<details class="sol"><summary>Solution</summary>%s</details></div>'
                     % (pair(para(e['q'][0]), para(e['q'][1])), pair(para(e['sol'][0]), para(e['sol'][1]))) for e in exercises(s))
    else:
        body = '<p class="muted pending">The narration for this slide has not been built yet.</p>'
    slugs = sorted(d['roles'].get((lec, n), ()))
    if slugs:
        body += '<p class="muted qlink">Questions on this slide: %s</p>' % ''.join(
            '<a class="modchip" href="#%s">%s</a>' % (anchor(lec, t), bi(*QM.topic_name(d['bank'], t))) for t in slugs)
    refs = [r for r in (s or {}).get('refs') or [] if isinstance(r, str) and r.startswith('http')]
    if refs:
        body += '<p class="muted refs">Sources checked: %s</p>' % ' '.join(
            '<a href="%s" target="_blank" rel="noopener">[%d]</a>' % (SITE.html.escape(u), i) for i, u in enumerate(refs, 1))
    return ('<section class="item lslide" id="%s-s%d" data-kind="slide" data-v="%d" data-sec="%s">%s'
            '<div class="lgrid">%s<div class="ltext">%s</div></div>%s</section>' % (lec, n, v, lec, head, pic, body, ex))


def head_item(lec, slides, lv):
    c = collections.Counter(lv[(lec, n)] for n, _ in slides)
    return ('<section class="item sechead" id="%s" data-kind="head" data-v="3" data-sec="%s">'
            '<div class="secnum">Lecture %s of %d</div><h2>%s</h2>'
            '<div class="secstat"><span class="lvl v3">\u2605\u2605\u2605 %d</span> <span class="lvl v2">\u2605\u2605 %d</span> '
            '<span class="lvl v1">\u2605 %d</span> &middot; %d slides &middot; %d exercises</div>'
            '<p class="secjump"><a href="#%s-s1">First slide</a> &middot; <a href="#qmap-%s">Questions of this lecture</a> &middot; '
            '<a href="#qmap">&uarr; Question map</a> &middot; <a href="../lectures/%s.html">Walkthrough page &#8599;</a></p></section>'
            % (lec, lec, lec[1:], len(PAGES), bi(*SITE.LECTURES[lec]['title']), c[3], c[2], c[1], len(slides),
               sum(len(exercises(s)) for _, s in slides), lec, lec, lec))


def page(root, d):
    up, kept = QM.raises(d['levels'], d['sole'])
    lv = dict(d['levels'])
    for lec, n, *_ in up:
        lv[(lec, n)] = 3
    raised = {(x[0], x[1]) for x in up}
    items, cells = [map_item(d, lv, up, kept)], []
    for lec, slides in d['slides'].items():
        items.append(head_item(lec, slides, lv))
        items += [slide_item(root, lec, n, s, d, lv, raised) for n, s in slides]
        cells.append('<span class="mapsec"><a class="mapname" href="#%s">%s</a>%s</span>' % (lec, lec, ''.join(
            '<a class="cell v%d" data-v="%d" href="#%s-s%d" title="%s"></a>'
            % (lv[(lec, n)], lv[(lec, n)], lec, n, '%s slide %d %s %s' % (lec, n, STARS[lv[(lec, n)]], SITE.plain(d['titles'][(lec, n)])))
            for n, _ in slides)))
    total = len(lv)
    tot = collections.Counter(lv.values())
    cum = {3: tot[3], 2: tot[3] + tot[2], 1: total}
    depth = ''.join('<button type="button" class="dbtn v%d" data-lvl="%d" title="%s: %d slides"><span class="dstar">%s</span> '
                    '<span class="dname">%s</span> <span class="dn">%d</span></button>' % (v, v, NAME[v], cum[v], STARS[v], NAME[v], cum[v])
                    for v in (3, 2, 1))
    toolbar = ('<div id="tb" class="utb" role="toolbar" aria-label="Deck controls">'
               '<div class="grp g0"><a class="mapbtn" href="#qmap" title="Question map">\u2605 <span class="wl">Question </span><span class="wm">map</span></a>'
               '<button type="button" id="tbtoggle" aria-expanded="true" aria-controls="tb" title="Show or hide the controls">'
               '<span class="tbh">\u25b2 Hide</span><span class="tbs">\u25bc<span class="wm"> More</span></span></button></div>'
               '<div class="grp g1"><span class="gl">DEPTH</span>%s</div>'
               '<div class="grp g2"><span class="gl">VIEW</span><button type="button" data-view="scroll">Scroll</button>'
               '<button type="button" data-view="slide" title="One slide at a time, arrow keys \u2190 \u2192">One slide</button></div>'
               '<div class="grp g3"><span class="gl">LANGUAGE</span><button type="button" data-lang-set="en">EN</button>'
               '<button type="button" data-lang-set="both">EN + VI</button><button type="button" data-lang-set="side">EN \u2016 VI</button>'
               '<button type="button" data-lang-set="vi">VI</button></div>'
               '<div class="grp g4"><button type="button" id="usolall" title="Open or close every answer">All answers</button></div>'
               '<div class="grp g5"><span id="shown" aria-live="polite"></span></div></div>' % depth)
    n_ex = sum(len(exercises(s)) for ss in d['slides'].values() for _, s in ss)
    howto = ('<details class="howto"><summary>How to use this page</summary><ul>'
             '<li><b>Depth</b>: \u2605\u2605\u2605 Core keeps %d slides, \u2605\u2605 Important keeps %d, \u2605 Everything shows all %d.</li>'
             '<li><b>View</b>: scroll the whole deck, or one slide at a time with the \u2190 \u2192 keys.</li>'
             '<li><b>Language</b>: EN, EN + VI, EN \u2016 VI side by side, or VI. The choice is shared with the lecture pages.</li>'
             '<li><b>Hide / More</b>: fold the toolbar to one line.</li>'
             '<li>The coloured strip is the whole deck: click a square to jump.</li></ul></details>' % (cum[3], cum[2], total))
    minimap = ('<div id="map" class="umap" aria-label="Deck map"><div class="maplegend"><span class="lvl v3">\u2605\u2605\u2605</span> '
               '<span class="lvl v2">\u2605\u2605</span> <span class="lvl v1">\u2605</span></div>%s</div>' % ''.join(cells))
    nav = ('<div id="unav" class="unav"><button type="button" id="uprev">\u25c0 Previous</button><span id="upos"></span>'
           '<input id="useek" type="range" min="0" max="0" value="0" aria-label="Position in the deck">'
           '<button type="button" id="unext">Next \u25b6</button></div>')
    body = ('<p class="crumbs"><a href="../index.html">Home</a> \u203a Ultimate deck</p><h1>Ultimate deck</h1>'
            '<p class="lead">Both BP311 lectures in one deck: %d slides, %d slide exercises and a question map.</p>'
            '%s%s%s<div id="stage">%s</div>%s' % (total, n_ex, howto, toolbar, minimap, ''.join(items), nav))
    out = SITE.page('ultimate/index.html', 'Ultimate deck', 'Both BP311 lectures in one deck with a depth filter and a question map',
                    body, katex=True, lecture=True, scripts=('_shared/ultimate.js',))
    out = out.replace('<html lang="en">', '<html lang="en" class="ult">', 1)
    out = out.replace('</head>', '<link rel="stylesheet" href="../_shared/ultimate.css"></head>', 1)
    return out, up, kept, tot, n_ex


def write_log(root, d, up, kept):
    path = Path(root) / 'data' / 'verify' / 'printed_questions.md'
    if not path.exists():
        return
    text = path.read_text(encoding='utf-8')
    if LOG_A not in text or LOG_B not in text:
        return
    lines = ['', 'Bank: %d MCQ, %d written. Lecture data missing: %s.'
             % (len(d['bank']['mcq']), len(d['bank']['essay']), '; '.join(d['missing']) or 'none'), '']
    lines += ['### Raised to three stars (%d)' % len(up), '']
    lines += ['- %s slide %d (%d -> 3 stars): %s' % (lec, n, old, en) for lec, n, old, en, _ in up]
    lines += ['', '### Reviewed, not raised (%d)' % len(kept), '']
    lines += ['- %s slide %d (stays at %d): %s' % (lec, n, old, en) for lec, n, old, en, _ in kept]
    lines += ['', '### Bank items with an unusable src (%d)' % len(d['problems']), ''] + ['- ' + p for p in d['problems']] + ['']
    a, rest = text.split(LOG_A, 1)
    path.write_text(a + LOG_A + '\n'.join(lines) + '\n' + LOG_B + rest.split(LOG_B, 1)[1], encoding='utf-8')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--root', default=ROOT, type=Path)
    ap.add_argument('--strict', action='store_true')
    a = ap.parse_args()
    root = a.root.resolve()
    d = load(root)
    bank_lecs = {p[0] for p in (QM.parse_src(q.get('src')) for q in d['bank']['mcq']) if p}
    gaps = d['missing'] + ['bank of ' + lec for lec in PAGES if lec not in bank_lecs]
    if a.strict and (gaps or d['problems']):
        sys.exit('ULTIMATE: not built. Missing: %s. Bad src: %s' % (gaps, d['problems'][:10]))
    out, up, kept, tot, n_ex = page(root, d)
    (root / 'ultimate').mkdir(parents=True, exist_ok=True)
    (root / 'ultimate' / 'index.html').write_text(out, encoding='utf-8')
    write_log(root, d, up, kept)
    print('ULTIMATE: %d slides (%d core, %d important, %d context), %d exercises, %d MCQ, %d written, %d raised, %d kept, %d bytes'
          % (sum(tot.values()), tot[3], tot[2], tot[1], n_ex, len(d['bank']['mcq']), len(d['bank']['essay']), len(up), len(kept), len(out)))
    if gaps:
        print('WARNING: not final, missing: %s' % '; '.join(gaps))
    for p in d['problems']:
        print('WARNING:', p)


if __name__ == '__main__':
    main()
