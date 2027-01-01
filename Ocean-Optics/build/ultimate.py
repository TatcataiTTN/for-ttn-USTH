# -*- coding: utf-8 -*-
"""Ultimate deck: all 16 lectures of the walkthrough in ONE page (ultimate/index.html), after a question map.
Toolbar: depth (Core / Important / Everything), view (scroll / one slide), language (EN, EN+VI, EN || VI, VI), all answers, deck map, previous / next.
Reuses the slide cards of walk.py (slide_card with uid) and the question banks kept by lib.write_bank (lib.BANK_DATA)."""
import re, collections, html
from lib import *
import walk as WK
bi = WK.bi
from walk_lib import LEVELS, fmt

STARS = {1: '★', 2: '★★', 3: '★★★'}
NAME = {3: 'Core', 2: 'Important', 1: 'Everything'}
TIER = {1: 'P1', 2: 'P2', 3: 'P3'}
DECK_OF = {'ma': 'mo', 'mb': 'mo', 'mc': 'mo', 'md': 'mo', 'me': 'mo', 'mf': 'mo', 'mh': 'mo', 'lt1': 'iop', 'lt2': 'iop', 'bo1': 'bio', 'bo2': 'bio', 'rs1': 'rsi', 'rs2': 'rsi', 'rs3': 'rsi', 'rs4': 'rsi'}
_NUM = re.compile(r'slides?\s+(\d+)(?:\s*[–-]\s*(\d+))?', re.I)


def cited(deck, src):
    """Slide numbers of a deck cited by a question's source label (only labels that name 'slide(s) N' or 'N–M')."""
    out = set()
    for m in _NUM.finditer(src or ''):
        a = int(m.group(1)); b = int(m.group(2) or a)
        if 1 <= a <= b <= DECKS_N[deck] and b - a < 8:
            out.update(range(a, b + 1))
    return sorted(out)


DECKS_N = {k: v[2] for k, v in WK.DECKS.items()}


def lecture_of(deck, n):
    return next((c[0] for c in WK.CATALOGUE if c[1] == deck and c[2] <= n <= c[3]), None)


def chip(lid, n, lv):
    v = lv.get((lid, n), 2)
    return '<a class="modchip v%d" href="#%s-s%d" title="Slide %d">%d <span class="st">%s</span></a>' % (v, lid, n, n, n, STARS[v])


def q_html(q, kind):
    tier = '<span class="tag tier%d">P%d</span>' % (q['tier'], q['tier'])
    head = '<div class="exh">%s <span class="tag">%s</span>%s <span class="muted">%s</span></div>' % (kind, q['id'], tier, esc(q['src']))
    if kind == 'Multiple choice':
        opts = '<ol type="A">%s</ol>' % ''.join('<li>%s</li>' % esc(o) for o in q['opts'])
        ans = '<details class="sol" open><summary>Answer</summary><p><b>%s.</b> %s</p><p>%s</p></details>' % ('ABCD'[q['correct']], esc(q['opts'][q['correct']]), esc(q['explain']))
        return '<div class="ex qitem" id="q-%s">%s<p>%s</p>%s%s</div>' % (q['id'], head, esc(q['q']), opts, ans)
    return '<div class="ex qitem" id="q-%s">%s<p>%s</p><details class="sol" open><summary>Model answer</summary><p>%s</p></details></div>' % (q['id'], head, esc(q['q']), esc(q['sol']))


def question_map(lv):
    secs = ''
    tot = collections.Counter()
    for mid, data in BANK_DATA.items():
        deck = DECK_OF.get(mid)
        chips = collections.OrderedDict()
        for q in data['items'] + data['essays']:
            tot[q['tier']] += 1
            if deck:
                for n in cited(deck, q['src']):
                    lid = lecture_of(deck, n)
                    if lid: chips[(lid, n)] = 1
        cnt = collections.Counter(q['tier'] for q in data['items'] + data['essays'])
        qs = ''.join(q_html(q, 'Multiple choice') for q in data['items']) + ''.join(q_html(q, 'Written question') for q in data['essays'])
        secs += ('<details class="qlecsec" id="qmap-%s"><summary><b>%s</b> · %s <span class="muted">· %d MCQ, %d written · <span class="tag tier1">P1 %d</span> <span class="tag tier2">P2 %d</span> <span class="tag tier3">P3 %d</span></span></summary>'
                 '<p class="chips"><b>Slides cited</b> %s</p><details class="qlist"><summary>All questions of this module</summary>%s</details></details>' % (
                     mid, mid.upper(), esc(next(m[2] for m in MODULES if m[0] == mid)), len(data['items']), len(data['essays']), cnt[1], cnt[2], cnt[3],
                     ''.join(chip(l, n, lv) for (l, n) in chips) or '–', qs))
    return ('<section class="item exmap" id="qmap" data-kind="map" data-v="3" data-sec="Question map"><div class="secnum">START HERE</div><h2>Question map</h2>'
            '<p>The question banks of the %d modules, grouped by module. Each question carries its source priority: <span class="tag tier1">P1</span> from the lecturers’ material, '
            '<span class="tag tier2">P2</span> from the textbook, <span class="tag tier3">P3</span> generated (%d, %d and %d questions). The slide chips link to the slides that the questions cite. '
            '<b>There is no exam from the lecturer:</b> this is a study map, not an exam map.</p>%s</section>' % (len(BANK_DATA), tot[1], tot[2], tot[3], secs))


def head_item(lid, title, built_slides, lv_counts, chapter):
    c = lv_counts
    return ('<section class="item sechead" id="%s" data-kind="head" data-v="3" data-sec="%s"><div class="secnum">%s</div><h2>%s</h2>'
            '<div class="secstat"><span class="lvl v3">★★★ %d</span> <span class="lvl v2">★★ %d</span> <span class="lvl v1">★ %d</span> · %d slides · %d exercises</div>'
            '<p class="secjump"><a href="#%s-s%d">First slide</a> · <a href="#qmap">↑ Question map</a> · <a href="%s.html">Walkthrough page ↗</a> · <a href="../lessons/%s/index.html">Lesson ↗</a></p></section>' % (
                lid, lid, esc(chapter), bi(esc(title[0]), esc(title[1]), False), c[3], c[2], c[1], len(built_slides), sum(len(s['ex']) for s in built_slides),
                lid, built_slides[0]['n'], lid, WK.MODSLUG[WK.LESSON_OF.get(lid, lid)]))


def build():
    built = WK.STATS['built']
    lv = {(b[0], s['n']): s['v'] for b in built for s in b[6].SLIDES}
    items = [question_map(lv)]; cells = []
    for lid, deck, first, last, title, chapter, mod in built:
        c = collections.Counter(s['v'] for s in mod.SLIDES)
        items.append(head_item(lid, title, mod.SLIDES, c, chapter))
        items += [WK.slide_card(lid, deck, s, uid='%s-s%d' % (lid, s['n'])) for s in mod.SLIDES]
        cells.append('<span class="mapsec"><a class="mapname" href="#%s">%s</a>%s</span>' % (lid, lid.upper(), ''.join(
            '<a class="cell v%d" data-v="%d" href="#%s-s%d" title="%s slide %d %s"></a>' % (s['v'], s['v'], lid, s['n'], lid, s['n'], STARS[s['v']]) for s in mod.SLIDES)))
    total = len(lv); tot = collections.Counter(lv.values()); cum = {3: tot[3], 2: tot[3] + tot[2], 1: total}
    n_ex = sum(len(s['ex']) for b in built for s in b[6].SLIDES)
    depth = ''.join('<button type="button" class="dbtn v%d" data-lvl="%d" title="%s: %d slides"><span class="dstar">%s</span> <span class="dname">%s</span> <span class="dn">%d</span></button>' % (v, v, NAME[v], cum[v], STARS[v], NAME[v], cum[v]) for v in (3, 2, 1))
    toolbar = ('<div id="tb" class="utb" role="toolbar" aria-label="Deck controls"><div class="grp g0"><a class="mapbtn" href="#qmap" title="Question map">★ <span class="wl">Question </span><span class="wm">map</span></a>'
               '<button type="button" id="tbtoggle" aria-expanded="true" aria-controls="tb" title="Show or hide the controls"><span class="tbh">▲ Hide</span><span class="tbs">▼<span class="wm"> More</span></span></button></div>'
               '<div class="grp g1"><span class="gl">DEPTH</span>%s</div>'
               '<div class="grp g2"><span class="gl">VIEW</span><button type="button" data-view="scroll">Scroll</button><button type="button" data-view="slide" title="One slide at a time, arrow keys ← →">One slide</button></div>'
               '<div class="grp g3"><span class="gl">LANGUAGE</span><button type="button" data-lang-set="en">EN</button><button type="button" data-lang-set="both">EN + VI</button>'
               '<button type="button" id="splitbtn" title="Side by side / one above the other">EN ‖ VI</button><button type="button" data-lang-set="vi">VI</button><button type="button" id="orderbtn" title="Vietnamese first / English first">⇄</button></div>'
               '<div class="grp g4"><button type="button" id="usolall" title="Open or close every answer">All answers</button></div>'
               '<div class="grp g6"><span class="gl">LOOK</span><button type="button" data-set-theme="light">Light</button><button type="button" data-set-theme="dark">Dark</button><button type="button" data-set-theme="sepia">Sepia</button>'
               '<button type="button" data-set-font="14px" title="Small text">A−</button><button type="button" data-set-font="16px" title="Medium text">A</button><button type="button" data-set-font="19px" title="Large text">A+</button></div>'
               '<div class="grp g5"><span id="shown" aria-live="polite"></span></div></div>' % depth)
    howto = ('<details class="howto"><summary>How to use this page</summary><ul>'
             '<li>The <b>Depth</b> buttons filter the slides: ★★★ Core keeps %d slides, ★★ Important keeps %d, ★ Everything shows all %d.</li>'
             '<li>The <b>View</b> buttons let you scroll through the whole deck or read one slide at a time with the ← and → keys.</li>'
             '<li>The <b>Language</b> buttons show English, both languages, both side by side, or Vietnamese; the lecture pages use the same choice. Answers are open by default; “All answers” closes or opens them all.</li>'
             '<li>The <b>Hide</b> button folds the toolbar into one line. The coloured strip is the whole deck: click a square to jump to that slide. Click a slide picture for the full-screen viewer.</li></ul></details>' % (cum[3], cum[2], total))
    minimap = '<div id="map" class="umap" aria-label="Deck map"><div class="maplegend"><span class="lvl v3">★★★</span> <span class="lvl v2">★★</span> <span class="lvl v1">★</span></div>%s</div>' % ''.join(cells)
    nav = ('<div id="unav" class="unav"><button type="button" id="uprev">◀ Previous</button><span id="upos"></span><input id="useek" type="range" min="0" max="0" value="0" aria-label="Position in the deck">'
           '<button type="button" id="unext">Next ▶</button></div>')
    body = ('<p class="crumbs"><a href="../index.html">Home</a> › <a href="../lecture-slides.html">Lectures</a> › Ultimate deck</p><h1>Ultimate deck</h1>'
            '<p class="lead">All %d lectures in one page: %d slides with the lecturers’ pictures, the script in English and Vietnamese, the equations and %d exercises with their solutions, after a question map.</p>%s%s%s<div id="stage">%s</div>%s' % (
                len(built), total, n_ex, howto, toolbar, minimap, ''.join(items), nav))
    head = WK.LANG_HEAD + '<link rel="stylesheet" href="../_shared/ultimate.css">'
    out = (page('Ultimate deck', body, 1, desc='All lectures of the Ocean Optics course in one deck with a depth filter and a question map', scripts=['walk.js', 'ultimate.js'], extra_head=head)).replace('<html lang="en">', '<html lang="en" class="ult">', 1)
    write('walk/ultimate.html', out)
    return dict(slides=total, exercises=n_ex, core=tot[3], important=tot[2], context=tot[1])
