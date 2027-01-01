# -*- coding: utf-8 -*-
"""Two sample exam papers (A, B) and the catalogue of question types: page sample-exams.html from build/sample_exams.json (own practice material)."""
import json, os, re, html
from lib import *
import walk as WK
from walk_lib import fmt as _fmt
import re as _re, html as _html
_OPS = _re.compile(r'=|\\approx|\\frac|\\int|\\sum|<|>|\\propto|\\to\b|\\le|\\ge|\\longrightarrow')


def fmt(text):
    """walk_lib.fmt, but a $$ block that holds no relation or operator (only a value with units, a symbol or a range) is set inline inside its sentence, not as a display block."""
    keep = []

    def sub(m):
        b = m.group(1)
        if _OPS.search(b):
            return '\n\n$$' + b + '$$\n\n'
        keep.append(b); return ' \x01%d\x01 ' % (len(keep) - 1)
    t = _re.sub(r'\s*\$\$(.+?)\$\$\s*', sub, text, flags=_re.S)
    t = _re.sub(r'[ \t]*\n\n(?=\x01)|(?<=\x01)\n\n', ' ', t)
    h = _fmt(t)
    h = _re.sub(r'\s*\x01(\d+)\x01\s*', lambda m: ' <span class="kx inl" data-tex="%s"></span> ' % _html.escape(keep[int(m.group(1))].strip(), quote=True), h)
    return h.replace(' </p>', '</p>').replace(' ,', ',').replace(' .', '.')
_H = os.path.dirname(os.path.abspath(__file__))
_J = json.load(open(os.path.join(_H, 'sample_exams.json')))
for _i, _e in enumerate(_J['exams']):          # display-equation versions (LaTeX in $$ blocks) replace the plain-text ones when present
    _f = os.path.join(_H, 'sample_exam_%s.tex.json' % _e['id'])
    if os.path.exists(_f):
        _J['exams'][_i] = json.load(open(_f))
_f = os.path.join(_H, 'sample_exam_types.tex.json')
if os.path.exists(_f):
    _J['types'] = json.load(open(_f))
TIERNAME = {1: 'Priority 1 · slides', 2: 'Priority 2 · textbook', 3: 'Priority 3 · generated'}


def slide_links(codes):
    out = []
    for c in codes:
        m = re.fullmatch(r'(MO|LT)(\d+)', c)
        if not m:
            out.append(esc(c)); continue
        n = int(m.group(2)); deck = 'mo' if m.group(1) == 'MO' else 'iop'
        lid = next((x[0] for x in WK.CATALOGUE if x[1] == deck and x[2] <= n <= x[3]), None)
        name = ('Marine Optics ' if deck == 'mo' else 'IOP–AOP ') + 'slide %d' % n
        out.append('<a href="walk/%s.html#s%d">%s</a>' % (lid, n, name) if lid else name)
    return ', '.join(out)


def tb_links(pages):
    return ', '.join('<a href="https://oceanopticsbook.info/view/%s" target="_blank" rel="noopener">%s</a>' % (p, esc(p.split('/')[-1].replace('-', ' '))) for p in pages)


def para(t):
    return fmt(t)


def part_html(p, stems):
    tier = int(p['tier'])
    meta = ('<span class="tag tier%d">P%d</span><span class="tag">%s</span><span class="tag">topic %s</span><span class="tag">level %s</span>' % (tier, tier, esc(p['points'] and '%g pts' % p['points']), esc(p['topic']), esc(p['level'])))
    srcs = ([slide_links(p['slides'])] if p.get('slides') else []) + (['textbook: ' + tb_links(p['textbook_pages'])] if p.get('textbook_pages') else [])
    src = '<div class="muted" style="font-size:.8rem">Source: %s</div>' % ' · '.join(srcs)
    stem = ''
    g = p.get('group')
    if p.get('stem') and g not in stems:
        stems.add(g); stem = '<div class="callout"><b class="t">Problem %s</b>%s</div>' % (esc(g), para(p['stem']))
    q = '<b>%s</b>%s' % (esc(p['n']), fmt(p['question']))
    body = ''
    if p.get('options'):
        opts = ''.join('<button type="button" class="opt" data-i="%d">%s. %s</button>' % (i, 'ABCD'[i], esc(o)) for i, o in enumerate(p['options']))
        ex = ''.join('<li><b>%s.</b> %s</li>' % ('ABCD'[i], fmt(x)) for i, x in enumerate(p.get('explanations', [])))
        body = '<div class="smcq" data-correct="%d">%s<div class="smfb" hidden><ul class="plain">%s</ul></div></div>' % (p['correct'], opts, ex)
    key = para(p['answer_key'])
    if p.get('marking'):
        key += '<p class="muted"><b>Marking:</b> ' + '; '.join('%s (%g)' % (esc(a), b) for a, b in p['marking']) + '</p>'
    if p.get('hedge'):
        key += '<p class="muted"><b>Note:</b> ' + esc(p['hedge'] if isinstance(p['hedge'], str) else str(p['hedge'])) + '</p>'
    return stem + '<div class="qitem" data-p="%s">%s<div>%s</div><div style="margin:4px 0">%s</div>%s%s<details class="ans"><summary>Answer key and marking</summary><div class="keyans">%s</div></details><label class="selfgrade">Self-grade (0–%g): <input type="number" min="0" max="%g" step="0.5" class="sg" data-q="%s%s" value=""></label></div>' % (
        esc(p['n']), '', q, meta, src, body, key, p['points'], p['points'], esc(p['n']), '')


def exam_html(e):
    stems = set(); secs = ''
    for s in e['sections']:
        pts = s.get('points') or sum(p['points'] for p in s['parts'])
        secs += '<h3>%s <span class="muted">· %g points</span></h3>%s' % (esc(s['name']), pts, ''.join(part_html(p, stems) for p in s['parts']))
    tp = {1: 0, 2: 0, 3: 0}
    for s in e['sections']:
        for p in s['parts']: tp[int(p['tier'])] += p['points']
    ins = ''.join('<li>%s</li>' % fmt(i) for i in e['instructions'])
    return ('<section class="paper" id="exam-%s" data-seconds="%d" data-key="sample:%s"><h2>%s</h2><div class="callout warn"><b class="t">Read first</b>%s</div>'
            '<div class="callout"><b class="t">Instructions · %d minutes, %g points</b><ul>%s</ul><p>Points by source: priority 1 (slides) <b>%g</b>, priority 2 (textbook) <b>%g</b>, priority 3 (generated) <b>%g</b>.</p></div>'
            '<div class="sim"><div class="simh">Clock</div><span class="quiz-score mk_timer">Time: %d:00</span> <button class="btn mk_start">Start</button> <button class="btn alt mk_stop">Stop</button> <button class="btn alt mk_reset">Reset</button> <span class="quiz-score mk_total" data-max="%g" style="margin-left:14px">Total: 0/%g</span></div>%s</section>' % (
                e['id'].lower(), e['minutes'] * 60, e['id'].lower(), esc(e['title']), fmt(e['disclaimer']), e['minutes'], e['total_points'], ins, tp[1], tp[2], tp[3], e['minutes'], e['total_points'], e['total_points'], secs))


def types_html():
    rows = ''
    for t in _J['types']:
        rows += '<tr><td><b>%s</b></td><td>%s</td><td>%s</td><td>%s</td></tr>' % (esc(t['name']), fmt(t['tests']), fmt('; '.join(t['typical_wording'][:2])), fmt(t.get('example', '')))
    return '<h2 id="types">Question types</h2><p>The types below are our reading of what a course with figure-heavy slides can ask. <b>It is a judgement, not knowledge of the real exam.</b></p><div class="tblwrap"><table><tr><th>Type</th><th>What it tests</th><th>Typical wording</th><th>Example</th></tr>%s</table></div>' % rows


def build():
    ex = _J['exams']
    chips = ''.join('<a href="#exam-%s">%s</a>' % (e['id'].lower(), esc(e['title'].split(' - ')[0])) for e in ex) + '<a href="#types">Question types</a>'
    body = ('<p class="crumbs"><a href="index.html">Home</a> › <a href="exam.html">Mock exams</a> › Sample exams</p><h1>Sample exams A and B</h1>'
            '<p class="lead">Two 90-minute papers of 100 points with the same structure: 10 multiple-choice, 4 short answers, 3 numerical problems, 1 graph reading and 1 synthesis question. '
            '<b>There is no exam from the lecturer:</b> these are our own practice papers and do not predict the real exam. Each part shows its source priority: <span class="tag tier1">P1</span> from the slides, <span class="tag tier2">P2</span> from the textbook, <span class="tag tier3">P3</span> generated.</p>'
            '<div class="paperhd">%s</div>%s%s' % (chips, ''.join(exam_html(e) for e in ex), types_html()))
    write('sample-exams.html', page('Sample exams', body, 0, desc='Two sample exam papers with answer keys and the catalogue of question types', scripts=['theme.js', 'mock.js', 'sexam.js'], extra_head='<link rel="stylesheet" href="_shared/walk.css">'))
