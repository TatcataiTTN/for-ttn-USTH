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


def essay_html(q, prefix='q'):
    def side(i, head):
        return para(q['model'][i]) + '<p><b>%s</b></p><ul>%s</ul>' % (head, ''.join('<li>%s</li>' % money(r[i]) for r in q['rubric']))

    return ('<div class="ex qitem" id="%s-%s">%s%s<details class="sol"><summary>Model answer</summary>%s</details></div>'
            % (prefix, q['id'], qhead('Written question', q), pair(para(q['q'][0]), para(q['q'][1])),
               pair(side(0, 'Self-check rubric'), side(1, 'Ti\u00eau ch\u00ed t\u1ef1 ch\u1ea5m'))))


def test_mcq(q):
    """A clickable copy of a bank question for the self-test that follows a topic."""
    opts = ''.join('<button type="button" class="opt" data-k="%d"><b>%s.</b> %s</button>' % (i, 'ABCD'[i], pair(para(o[0]), para(o[1])))
                   for i, o in enumerate(q['o']))
    return ('<div class="ex tq" id="t-%s" data-c="%d">%s%s<div class="opts">%s</div><div class="fb" hidden><p class="verdict" role="status"></p>%s</div></div>'
            % (q['id'], q['c'], qhead('Multiple choice', q), pair(para(q['q'][0]), para(q['q'][1])), opts,
               pair(para(q['why'][0]), para(q['why'][1]))))


def test_item(d, lec, g):
    key = anchor(lec, g['slug'])
    name = bi(*QM.topic_name(d['bank'], g['slug']))
    qs = ''.join(test_mcq(q) for q in g['mcq']) + ''.join(essay_html(q, 't') for q in g['essay'])
    return ('<section class="item sectest" id="test-%s" data-kind="test" data-v="3" data-r="%s" data-sec="Check: %s">'
            '<div class="secnum">CHECK YOURSELF &middot; %s</div><h2>%s</h2>'
            '<p class="muted">%d multiple choice, %d written <span class="tscore" aria-live="polite"></span></p>'
            '<details class="sol testbox"><summary>Take the test &middot; Làm bài kiểm tra</summary>%s</details></section>'
            % (key, key, SITE.html.escape(SITE.plain(QM.topic_name(d['bank'], g['slug'])[0])), lec, name, len(g['mcq']), len(g['essay']), qs))


def map_item(d, lv, up, kept):
    secs = []
    for lec in PAGES:
        blocks = []
        for g in d['topics'][lec]:
            qs = ''.join(mcq_html(q) for q in g['mcq']) + ''.join(essay_html(q) for q in g['essay'])
            blocks.append(
                '<div class="qtopic" id="%s"><h4>%s</h4>'
                '<p class="chips"><button type="button" class="rbtn" data-route="%s">Study only this topic &middot; Chỉ học chủ đề này</button> '
                '<a class="modchip" href="#test-%s">Take the test</a></p>'
                '<p class="chips"><b>Cited alone</b> %s</p><p class="chips"><b>Cited in a range</b> %s</p>'
                '<details class="qlist"><summary>Questions: %d multiple choice, %d written</summary>%s</details></div>'
                % (anchor(lec, g['slug']), bi(*QM.topic_name(d['bank'], g['slug'])), anchor(lec, g['slug']), anchor(lec, g['slug']),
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
        '<p>Neither lecture prints a question or an exercise on its slides, so this map is <b>not an exam map</b>. It groups '
        'the %d multiple-choice and %d written questions made for this site by lecture and topic, and it links each topic to '
        'the slides that the questions cite.</p>'
        '<p>A slide is raised to three stars only when at least two multiple-choice questions, or one written question, cite '
        'it alone and the page builder judged its content to be core knowledge. The tables at the end of this map give the '
        'reason for each decision. The lecturer has not approved this mapping.</p>' % (nm, ne),
        '<p>Cả hai bài giảng đều không in câu hỏi hay bài tập trên slide, nên đây <b>không phải bản đồ đề thi</b>. Bản đồ này '
        'nhóm %d câu trắc nghiệm và %d câu tự luận do trang web soạn theo bài giảng và chủ đề, đồng thời liên kết mỗi chủ đề '
        'đến các slide mà câu hỏi trích dẫn.</p>'
        '<p>Một slide chỉ được nâng lên ba sao khi có ít nhất hai câu trắc nghiệm hoặc một câu tự luận trích dẫn riêng slide đó '
        'và người dựng trang đánh giá nội dung của nó là kiến thức cốt lõi. Các bảng ở cuối bản đồ nêu lý do cho từng quyết định. '
        'Giảng viên chưa duyệt bản ánh xạ này.</p>' % (nm, ne))
    return ('<section class="item exmap" id="qmap" data-kind="map" data-v="3" data-sec="Question map">'
            '<div class="secnum">START HERE</div><h2>Question map</h2>%s<div class="mapgrid">%s%s%s</div></section>'
            % (intro, ''.join(secs), table('uplog', 'Slides raised to three stars by this map', up),
               table('keptlog', 'Candidate slides reviewed and not raised', kept)))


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
    keys = ' '.join(anchor(lec, t) for t in slugs)
    return ('<section class="item lslide" id="%s-s%d" data-kind="slide" data-v="%d" data-r="%s" data-sec="%s">%s'
            '<div class="lgrid">%s<div class="ltext">%s</div></div>%s</section>' % (lec, n, v, keys, lec, head, pic, body, ex))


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
    up, kept, todo = QM.raises(d['levels'], d['bank'], d['sole'])
    lv = dict(d['levels'])
    for lec, n, *_ in up:
        lv[(lec, n)] = 3
    raised = {(x[0], x[1]) for x in up}
    items, cells = [map_item(d, lv, up, kept)], []
    for lec, slides in d['slides'].items():
        items.append(head_item(lec, slides, lv))
        after = collections.defaultdict(list)          # each topic's test follows the last slide it cites
        for g in d['topics'][lec]:
            cited = list(g['essential']) + list(g['supporting'])
            after[max(cited) if cited else slides[-1][0]].append(g)
        for n, s in slides:
            items.append(slide_item(root, lec, n, s, d, lv, raised))
            items += [test_item(d, lec, g) for g in after[n]]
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
               '<div class="grp g4"><button type="button" id="usolall" title="Open or close every answer">All answers</button>'
               '<button type="button" id="ureset" title="Forget the answers you have chosen">Reset answers</button>'
               '<button type="button" id="uroute" hidden>Show all slides</button></div>'
               '<div class="grp g5"><span id="shown" aria-live="polite"></span></div></div>' % depth)
    n_ex = sum(len(exercises(s)) for ss in d['slides'].values() for _, s in ss)
    howto = ('<details class="howto"><summary>How to use this page</summary><ul>'
             '<li>The <b>Depth</b> buttons filter the slides: \u2605\u2605\u2605 Core keeps %d slides, \u2605\u2605 Important keeps %d, and \u2605 Everything shows all %d.</li>'
             '<li>The <b>View</b> buttons let you scroll through the whole deck or read one slide at a time and move with the \u2190 and \u2192 keys.</li>'
             '<li>The <b>Language</b> buttons show English, both languages, both side by side or Vietnamese, and the lecture pages use the same choice.</li>'
             '<li>The <b>Hide</b> button folds the toolbar into one line, and the <b>More</b> button opens it again.</li>'
             '<li>Each topic ends with a <b>Check yourself</b> test, and <b>Study only this topic</b> in the question map keeps just its slides and its test.</li>'
             '<li>The coloured strip represents the whole deck, and clicking a square takes you to that slide.</li></ul></details>' % (cum[3], cum[2], total))
    minimap = ('<div id="map" class="umap" aria-label="Deck map"><div class="maplegend"><span class="lvl v3">\u2605\u2605\u2605</span> '
               '<span class="lvl v2">\u2605\u2605</span> <span class="lvl v1">\u2605</span></div>%s</div>' % ''.join(cells))
    nav = ('<div id="unav" class="unav"><button type="button" id="uprev">\u25c0 Previous</button><span id="upos"></span>'
           '<input id="useek" type="range" min="0" max="0" value="0" aria-label="Position in the deck">'
           '<button type="button" id="unext">Next \u25b6</button></div>')
    body = ('<p class="crumbs"><a href="../index.html">Home</a> \u203a Ultimate deck</p><h1>Ultimate deck</h1>'
            '<p class="lead">This deck joins both BP311 lectures: it holds %d slides, %d slide exercises and a question map.</p>'
            '%s%s%s<div id="stage">%s</div>%s' % (total, n_ex, howto, toolbar, minimap, ''.join(items), nav))
    out = SITE.page('ultimate/index.html', 'Ultimate deck', 'Both BP311 lectures in one deck with a depth filter and a question map',
                    body, katex=True, lecture=True, scripts=('_shared/ultimate.js',))
    out = out.replace('<html lang="en">', '<html lang="en" class="ult">', 1)
    out = out.replace('</head>', '<link rel="stylesheet" href="../_shared/ultimate.css"></head>', 1)
    return out, up, kept, todo, tot, n_ex


def write_log(root, d, up, kept):
    path = Path(root) / 'data' / 'verify' / 'printed_questions.md'
    if not path.exists():
        return
    text = path.read_text(encoding='utf-8')
    if LOG_A not in text or LOG_B not in text:
        return
    lines = ['', 'Bank: %d MCQ, %d written. Lecture data missing: %s.'
             % (len(d['bank']['mcq']), len(d['bank']['essay']), '; '.join(d['missing']) or 'none'), '']
    lines += ['A slide is a candidate when at least two multiple-choice questions, or one written question, cite it alone. '
              'The builder read each candidate and raised it only when its content is core knowledge.', '']
    lines += ['### Raised to three stars (%d)' % len(up), '']
    lines += ['- %s slide %d was raised from %d to 3 stars. %s / %s' % (lec, n, old, en, vi) for lec, n, old, en, vi in up]
    lines += ['', '### Reviewed, not raised (%d)' % len(kept), '']
    lines += ['- %s slide %d stays at %d stars. %s / %s' % (lec, n, old, en, vi) for lec, n, old, en, vi in kept]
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
    out, up, kept, todo, tot, n_ex = page(root, d)
    if todo:
        msg = 'candidate slides not reviewed in question_map.py: %s' % ', '.join('%s s%d' % k for k in todo)
        if a.strict:
            sys.exit('ULTIMATE: not built, ' + msg)
        print('WARNING:', msg)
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
