# -*- coding: utf-8 -*-
"""Lecture walkthrough pages: the lecturers' slides one by one with a bilingual teaching script, a value level, the slide's equations and exercises.
Lecture files live in build/lectures/<id>.py. This module checks them (every slide once, every exercise check true, no inline formula) and writes
walk/<id>.html, walk/exercises.html, walk/formulas.html and the cards of the hub (lecture-slides.html).
Images: the full-size pictures of the slides (site/assets/images/walk/<deck>/NNN.webp) are shown in the local AND in the public build, each with its credit
("Lecture slide N", file name). Decision of the project owner (ULTIMATE_PROMPT.md, section 0bis, 2027-01-01): these decks are exam material released for study use, like the other projects of the same hub.
If a picture is missing the page falls back to a gallery image or to a placeholder."""
import importlib, os, sys, html
from lib import *
import eqs, eqs_course2
from walk_lib import fmt, run_check, LEVELS, kxblock
import lecture2 as L2

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'lectures'))

DECKS = {
    'rsi': ('Introduction to remote sensing: principles and applications (H. Loisel)', 'Introduction à la télédétection · RS intro', 50),
    'mo': ('Marine Optics (H. Loisel, LOG; UBATUBA)', 'Marine Optics', 120),
    'iop': ('Link between IOPs and AOPs (course slides, UBATUBA)', 'IOP–AOP', 24),
    'bio': ('Bio-optical models (course slides)', 'Bio-optical', 18),
}
CREDIT = {'rsi': 'RSintro.pdf', 'iop': 'IOPvsAOP-UBATUBA', 'bio': 'Bioopticalmodels', 'mo': 'Optique-marine-English-UBATUBA.ppt'}
LESSON_OF = {'mo1': 'ma', 'mo2': 'mb', 'mo3': 'mc', 'mo4': 'md', 'mo5': 'me', 'mo6': 'mf', 'mo7': 'mh', 'mo8': 'mh'}
# id, deck, first slide, last slide, module id of the lesson page, English title, Vietnamese title, chapter
CATALOGUE = [
    ('rs1', 'rsi', 1, 10, 'Physics of remote sensing', 'Vật lý của viễn thám', 'Part I · RS intro pages 1–10'),
    ('rs2', 'rsi', 11, 18, 'Orbits and sensors', 'Quỹ đạo và cảm biến', 'Part I · RS intro pages 11–18'),
    ('rs3', 'rsi', 19, 32, 'Ocean colour from space', 'Màu đại dương từ vũ trụ', 'Part I · RS intro pages 19–32'),
    ('rs4', 'rsi', 33, 50, 'Polarisation and altimetry', 'Phân cực và đo cao vệ tinh', 'Part I · RS intro pages 33–50'),
    ('mo1', 'mo', 1, 19, 'Why marine optics, and the inherent optical properties', 'Vì sao cần quang học biển, và các tính chất quang học nội tại', 'Part II · Marine Optics slides 1–19'),
    ('mo2', 'mo', 20, 27, 'Pure sea water', 'Nước biển tinh khiết', 'Part II · Marine Optics slides 20–27'),
    ('mo3', 'mo', 28, 45, 'Absorption by phytoplankton, particles and CDOM', 'Hấp thụ bởi thực vật phù du, hạt và CDOM', 'Part II · Marine Optics slides 28–45'),
    ('mo4', 'mo', 46, 58, 'Scattering by particles', 'Tán xạ bởi hạt', 'Part II · Marine Optics slides 46–58'),
    ('mo5', 'mo', 59, 71, 'Measuring the IOPs, and IOPs versus biogeochemistry (1)', 'Đo IOP, và IOP với sinh địa hóa (1)', 'Part II · Marine Optics slides 59–71'),
    ('mo6', 'mo', 72, 84, 'IOPs versus biogeochemistry (2): absorption, fluorescence, diel cycles', 'IOP với sinh địa hóa (2): hấp thụ, huỳnh quang, chu kỳ ngày đêm', 'Part II · Marine Optics slides 72–84'),
    ('mo7', 'mo', 85, 104, 'New platforms: ships, profiling floats and gliders', 'Nền tảng mới: tàu, phao profiling và glider', 'Part II · Marine Optics slides 85–104'),
    ('mo8', 'mo', 105, 120, 'Gliders in practice, Argo and BGC-Argo', 'Glider trong thực tế, Argo và BGC-Argo', 'Part II · Marine Optics slides 105–120'),
    ('lt1', 'iop', 1, 15, 'Light field and apparent optical properties', 'Trường ánh sáng và tính chất quang học biểu kiến', 'Part III · IOP–AOP slides 1–15'),
    ('lt2', 'iop', 16, 24, 'Reflectance and the link with the IOPs', 'Hệ số phản xạ và mối liên hệ với IOP', 'Part III · IOP–AOP slides 16–24'),
    ('bo1', 'bio', 1, 13, 'Bio-optical algorithms', 'Thuật toán quang sinh học', 'Part IV · Bio-optical slides 1–13'),
    ('bo2', 'bio', 14, 18, 'Validation and practice', 'Kiểm định và thực hành', 'Part IV · Bio-optical slides 14–18'),
]
MODSLUG = {m[0]: m[1] for m in MODULES}

LANG_HEAD = ('<link rel="stylesheet" href="../_shared/walk.css"><script>(function(){var d=document.documentElement;try{var l=JSON.parse(localStorage.getItem("oo:lang")||"null");'
             'd.setAttribute("data-lang",(l==="en"||l==="vi")?l:"both");var s=localStorage.getItem("oo:split"),o=localStorage.getItem("oo:order");'
             'if(s==="side")d.setAttribute("data-split","side");if(o==="vi-en")d.setAttribute("data-order","vi-en")}catch(e){d.setAttribute("data-lang","both")}})();</script>')

HOWTO = ('Open a lecture, share your screen and walk down the page. Every card is one slide of the lecturers’ own deck, with what to say (English and Vietnamese), '
         'why the slide matters, the slide’s equations (click a symbol for its meaning) and exercises with hidden solutions that were checked by computer. '
         'The buttons at the bottom right switch between English, Vietnamese or both, side by side or one above the other.',
         'Mở một bài giảng, chia sẻ màn hình rồi đi từ trên xuống. Mỗi thẻ là một slide của bộ slide gốc, kèm lời giảng (tiếng Anh và tiếng Việt), '
         'giá trị của slide, công thức của slide (bấm vào ký hiệu để xem nghĩa) và bài tập có lời giải ẩn, đáp số đã được máy kiểm tra. '
         'Các nút ở góc dưới bên phải chuyển giữa tiếng Anh, tiếng Việt hoặc cả hai, xếp cạnh nhau hoặc trên dưới.')


def bi(en, vi, sep=True):
    return '<span class="l-en">%s</span>%s<span class="l-vi">%s</span>' % (en, '<span class="l-sep"> · </span>' if sep else '', vi)


def scripts(en, vi):
    return '<div class="sc en" lang="en"><span class="lab">EN</span>%s</div><div class="sc vi" lang="vi"><span class="lab">VI</span>%s</div>' % (fmt(en), fmt(vi))


def load(lid):
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'lectures', 'w_%s.py' % lid)
    if not os.path.exists(path):
        return None
    mod = importlib.import_module('w_%s' % lid)
    importlib.reload(mod)
    return mod


def pic(deck, n):
    """url relative to a page in walk/ (full-size picture, else a gallery picture) or None."""
    if os.path.exists(os.path.join(ROOT, 'assets', 'images', 'walk', deck, '%03d.webp' % n)):
        return '../assets/images/walk/%s/%03d.webp' % (deck, n)
    if (deck, n) in L2.PAGE_TITLE and os.path.exists(os.path.join(ROOT, 'assets', 'images', 'lecture2', deck, 'full', 'p%02d.jpg' % n)):
        return '../assets/images/lecture2/%s/full/p%02d.jpg' % (deck, n)
    return None


def check_lecture(lid, deck, first, last, mod):
    nums = [s['n'] for s in mod.SLIDES]; want = list(range(first, last + 1))
    assert nums == want, '%s: slides must be %d..%d once each, in order; got %s' % (lid, first, last, nums)
    done = todo = 0
    for s in mod.SLIDES:
        assert s['v'] in LEVELS and s['en'] and s['vi'] and all(s['t']), '%s slide %d: incomplete' % (lid, s['n'])
        for k in s['eq']:
            assert k in eqs.EQS, '%s slide %d: unknown equation %s' % (lid, s['n'], k)
        for k, e in enumerate(s['ex'], 1):
            if run_check(e, '%s slide %d exercise %d' % (lid, s['n'], k)):
                done += 1
            else:
                todo += 1
    return done, todo


def eq_block(keys):
    if not keys:
        return ''
    return '<div class="leq"><div class="leqh">%s</div>%s</div>' % (bi('Equations of this slide', 'Công thức của slide này'), ''.join(eqs.E(k) for k in keys))


def exercise_html(n, k, e, idp='', opened=False):
    ans = bi(html.escape(e['a'][0]), html.escape(e['a'][1])) if isinstance(e['a'], tuple) else kxblock(e['a'])
    mark = '<span class="tag okt">%s</span>' % bi('✓ checked by computer', '✓ đã kiểm tra bằng máy') if e['chk'] is not None else '<span class="tag cpt">%s</span>' % bi('concept', 'khái niệm')
    return ('<div class="ex" id="%sx%d-%d"><div class="exh">%s %d.%d %s</div>%s<details class="sol"%s><summary>%s</summary><div class="ans"><b>%s:</b>%s</div>%s</details></div>' % (
        idp, n, k, bi('Exercise', 'Bài tập'), n, k, mark, scripts(e['q'], e['qv']), ' open' if opened else '', bi('Answer and solution', 'Đáp án và lời giải'), bi('Answer', 'Đáp án'), ans, scripts(e['s'], e['sv'])))


def slide_card(lid, deck, s, uid=None):
    """One slide card. uid (e.g. 'mo3-s33') makes it an item of the Ultimate deck: unique ids, level attribute, solutions open."""
    n = s['n']; en, vi = s['t']; src = pic(deck, n)
    if src:
        left = ('<a class="lpic" href="%s" target="_blank" rel="noopener"><img loading="lazy" decoding="async" src="%s" alt="%s"><span class="cred">Lecture slide %d · %s · © its authors</span></a>' % (src, src, esc('Slide %d: %s' % (n, en)), n, CREDIT[deck]))
    else:
        left = ('<div class="lpic nopic"><b>%s %d</b><span>%s</span></div>' % (bi('Slide', 'Slide'), n, bi('This picture is not shown on the public site because the slides belong to their authors. Open page %d of the lecturers’ file; the script on the right still follows it.' % n,
                                                                                         'Ảnh này không đăng trên bản công khai vì slide thuộc về tác giả. Hãy mở trang %d trong file của giảng viên; lời giảng bên phải vẫn đi theo slide đó.' % n)))
    sid = uid or 's%d' % n
    out = ['<section class="%s" id="%s"%s><div class="lhead"><span class="num">%s %d</span><h3>%s</h3><span class="lvl v%d">%s %s</span>%s</div>' % ('lslide item' if uid else 'lslide', sid, (' data-kind="slide" data-v="%d" data-sec="%s"' % (s['v'], lid)) if uid else '', 'Slide', n, bi(esc(en), esc(vi)), s['v'], '★' * s['v'], bi(*LEVELS[s['v']]),
                   ('<a class="perma" href="#%s" title="Permalink">#</a><a class="wt" href="%s.html#s%d">Walkthrough ↗</a>' % (sid, lid, n)) if uid else '')]
    out.append('<div class="lgrid">%s<div class="ltext">%s' % (left, scripts(s['en'], s['vi'])))
    if s['why']:
        out.append('<div class="why"><b>%s:</b>%s</div>' % (bi('Why it matters', 'Giá trị'), scripts(*s['why'])))
    out.append('</div></div>')
    out.append(eq_block(s['eq']))
    for k, e in enumerate(s['ex'], 1):
        out.append(exercise_html(n, k, e, (lid + '-') if uid else '', opened=True))
    out.append('</section>')
    return ''.join(out)


def fab(extra=''):
    return ('<div class="langfab" role="group" aria-label="Language and layout"><button type="button" data-lang-set="en">EN</button><button type="button" data-lang-set="both">EN + VI</button>'
            '<button type="button" data-lang-set="vi">VI</button><button type="button" id="splitbtn" title="Side by side / one above the other · Cạnh nhau / trên dưới">⬌</button>'
            '<button type="button" id="orderbtn" title="Vietnamese first / English first · Việt trước / Anh trước">⇄</button>'
            '<button type="button" id="solall" title="Open / close all solutions · Mở / đóng mọi lời giải">%s</button>%s</div>' % (bi('Solutions', 'Lời giải'), extra))


def lecture_page(lid, deck, first, last, title, chapter, mod, prev, nxt):
    L = mod.LECTURE; en, vi = title
    toc = ''.join('<a class="v%d" href="#s%d"><b>%d</b> %s</a>' % (s['v'], s['n'], s['n'], bi(esc(s['t'][0]), esc(s['t'][1]))) for s in mod.SLIDES)
    nex = sum(len(s['ex']) for s in mod.SLIDES); neq = len({k for s in mod.SLIDES for k in s['eq']})
    nav = ''
    if prev: nav += '<a class="btn alt" href="%s.html">◀ %s</a> ' % (prev, LABELS[prev])
    if nxt: nav += '<a class="btn alt" href="%s.html">%s ▶</a>' % (nxt, LABELS[nxt])
    lesson = '../lessons/%s/index.html' % MODSLUG[LESSON_OF.get(lid, lid)]
    body = ('<p class="crumbs"><a href="../index.html">Home</a> › <a href="../lecture-slides.html">Lectures</a> › %s</p><h1>%s</h1>%s'
            '<div class="callout"><b>%s:</b> %s · %d %s.<br><b>%s:</b> <a href="%s">%s</a> · <a href="exercises.html#%s">%s</a> · <a href="formulas.html#%s">%s</a></div>'
            '<div class="legend"><span class="lvl v3">★★★ %s</span> <span class="lvl v2">★★ %s</span> <span class="lvl v1">★ %s</span> <span class="muted">· %d %s · %d %s</span></div>'
            '<details class="toc" open><summary>%s (%d)</summary><div class="tocgrid">%s</div></details>%s<div class="row">%s</div>%s') % (
        LABELS[lid], bi(esc(en), esc(vi), False), scripts(*L['intro']),
        bi('Original slides', 'Slide gốc'), esc(DECKS[deck][0]), last - first + 1, 'slides' if True else '', bi('Study', 'Học tiếp'), lesson, bi('Lesson, summary and quiz', 'Bài học, tóm tắt và câu hỏi'),
        lid, bi('all exercises', 'mọi bài tập'), lid, bi('all formulas', 'mọi công thức'),
        bi('Core', 'Cốt lõi'), bi('Important', 'Quan trọng'), bi('Context', 'Bổ trợ'), nex, 'exercises', neq, 'equations',
        bi('Slide list', 'Danh sách slide'), len(mod.SLIDES), toc, ''.join(slide_card(lid, deck, s) for s in mod.SLIDES), nav, fab())
    write('walk/%s.html' % lid, page('%s · %s' % (LABELS[lid], en), body, 1, desc='%s: %s' % (LABELS[lid], en), scripts=['walk.js'], extra_head=LANG_HEAD))


def exercises_page(built):
    secs = ''
    for lid, deck, first, last, (en, vi), chapter, mod in built:
        items = ''.join('<h3 class="exs">%s <a href="%s.html#s%d">%s</a></h3>%s' % ('%s · %s' % (esc(s['t'][0]), esc(s['t'][1])) if False else bi(esc(s['t'][0]), esc(s['t'][1])), lid, s['n'], bi('slide', 'slide') + ' %d' % s['n'],
                                                                                 ''.join(exercise_html(s['n'], k, e, lid + '-') for k, e in enumerate(s['ex'], 1))) for s in mod.SLIDES if s['ex'])
        secs += '<section id="%s"><h2>%s · %s</h2>%s</section>' % (lid, LABELS[lid], bi(esc(en), esc(vi), False), items)
    body = ('<p class="crumbs"><a href="../index.html">Home</a> › <a href="../lecture-slides.html">Lectures</a> › Exercises</p><h1>%s</h1>%s%s%s' % (
        bi('Exercises from the lectures', 'Bài tập theo bài giảng'),
        scripts('Every exercise of the walkthrough, grouped by lecture. Each answer was computed by the build; the solution is hidden until you open it. Try it on paper first.',
                'Mọi bài tập của phần giảng bài, xếp theo bài giảng. Đáp số do máy tính khi dựng trang; lời giải được ẩn cho tới khi bạn mở. Hãy làm nháp trước.'),
        ''.join('<a class="btn alt" href="#%s">%s</a> ' % (b[0], LABELS[b[0]]) for b in built), secs) + fab())
    write('walk/exercises.html', page('Exercises from the lectures', body, 1, desc='Exercises of the lecture walkthrough', scripts=['walk.js'], extra_head=LANG_HEAD))


def formulas_page(built):
    secs = ''; seen = set()
    for lid, deck, first, last, (en, vi), chapter, mod in built:
        rows = ''
        for s in mod.SLIDES:
            for k in s['eq']:
                tag = '' if k not in seen else ' <span class="muted">(shown above under an earlier lecture)</span>'
                rows += '<h3 class="exs">%s <a href="%s.html#s%d">%s %d</a>%s</h3>%s' % (esc(eqs.EQS[k]['label']), lid, s['n'], 'slide', s['n'], tag, eqs.E(k) if k not in seen else '')
                seen.add(k)
        secs += '<section id="%s"><h2>%s · %s</h2>%s</section>' % (lid, LABELS[lid], bi(esc(en), esc(vi), False), rows or '<p class="muted">%s</p>' % bi('No equation on these slides.', 'Các slide này không có công thức.'))
    body = ('<p class="crumbs"><a href="../index.html">Home</a> › <a href="../lecture-slides.html">Lectures</a> › Formulas</p><h1>%s</h1>%s%s%s' % (
        bi('Formulas of the lectures', 'Công thức theo bài giảng'),
        scripts('Every equation used in the walkthrough, grouped by lecture. Click a coloured symbol for its meaning, unit, implication and numbers.',
                'Mọi công thức dùng trong phần giảng bài, xếp theo bài giảng. Bấm vào ký hiệu có màu để xem nghĩa, đơn vị, hệ quả và các con số.'),
        ''.join('<a class="btn alt" href="#%s">%s</a> ' % (b[0], LABELS[b[0]]) for b in built), secs) + fab())
    write('walk/formulas.html', page('Formulas of the lectures', body, 1, desc='Equations of the lecture walkthrough', scripts=['walk.js'], extra_head=LANG_HEAD))


STATS = {}


def build():
    """Write all walkthrough pages; returns the statistics for the hub and the tests."""
    built = []; done = todo = nslides = 0; cards = {}
    for lid, deck, first, last, en, vi, chapter in CATALOGUE:
        mod = load(lid)
        if not mod:
            continue
        d, t = check_lecture(lid, deck, first, last, mod); done += d; todo += t; nslides += len(mod.SLIDES)
        built.append((lid, deck, first, last, (en, vi), chapter, mod))
    ids = [b[0] for b in built]
    for i, (lid, deck, first, last, title, chapter, mod) in enumerate(built):
        lecture_page(lid, deck, first, last, title, chapter, mod, ids[i - 1] if i else None, ids[i + 1] if i + 1 < len(ids) else None)
    if built:
        exercises_page(built); formulas_page(built)
    STATS.update(lectures=len(built), slides=nslides, checked=done, concept=todo, built=built,
                 exercises=sum(len(s['ex']) for b in built for s in b[6].SLIDES), equations=len({k for b in built for s in b[6].SLIDES for k in s['eq']}))
    import json
    json.dump(dict(lectures={b[0]: dict(slides=len(b[6].SLIDES), exercises=sum(len(s['ex']) for s in b[6].SLIDES), equations=len({k for s in b[6].SLIDES for k in s['eq']}),
                                        eq_blocks=sum(len(s['eq']) for s in b[6].SLIDES), checked=sum(1 for s in b[6].SLIDES for e in s['ex'] if e['chk'] is not None)) for b in built},
                    exercises=STATS['exercises'], checked=STATS['checked'], public=PUBLIC), open(os.path.join(ROOT, 'data', 'walk_stats.json'), 'w'), indent=1)
    return STATS


def hub_html():
    """Cards of the walkthrough for the top of lecture-slides.html."""
    if not STATS.get('built'):
        return ''
    out = ''
    for deck, (name, short, n) in DECKS.items():
        cards = ''
        for lid, d, first, last, (en, vi), chapter, mod in STATS['built']:
            if d != deck: continue
            cards += ('<a class="wcard" href="walk/%s.html"><b>%s · %s</b><span>%s</span><span class="wmeta">%d slides · %d exercises · %d equations</span></a>' % (
                lid, LABELS[lid], esc(en), esc(chapter), last - first + 1, sum(len(s['ex']) for s in mod.SLIDES), len({k for s in mod.SLIDES for k in s['eq']})))
        out += '<h3>%s <small class="muted">· %d pages</small></h3><div class="wcards">%s</div>' % (esc(name), n, cards)
    s = STATS
    return ('<h2>Lecture walkthrough</h2><p class="lead">Go through the lecturers’ slides one by one with what to say (English and Vietnamese), the equations and exercises. '
            '%d lectures, %d slides, %d exercises (%d answers computed and checked by the build), %d interactive equations.</p>'
            '<p><a class="btn" href="walk/ultimate.html">Ultimate deck: every lecture in one page</a> <a class="btn" href="podcast/index.html">Podcast: listen to the course</a> <a class="btn" href="walk/exercises.html">All exercises</a> <a class="btn" href="walk/formulas.html">All formulas</a></p>%s' % (s['lectures'], s['slides'], s['exercises'], s['checked'], s['equations'], out))
