# -*- coding: utf-8 -*-
"""Step 4 (inside build_all): podcast/index.html, data/parts.json, data/bank.json and the timing files, from work/podcast/timing/*.json,
the walkthrough catalogue and the question banks (lib.BANK_DATA). Every multiple-choice question of the banks is placed exactly once, after the session
that discusses the slide it cites; written questions are listed at the end of the lecture. The build stops if a question is lost or used twice."""
import json, os, re, shutil, math
from lib import *
import walk as WK
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE)); TIM = os.path.join(ROOT, 'work', 'podcast', 'timing')
SESSION = 4
BANK_TO_LEC = {'rs1': ['rs1'], 'rs2': ['rs2'], 'rs3': ['rs3'], 'rs4': ['rs4'], 'ma': ['mo1'], 'mb': ['mo2'], 'mc': ['mo3'], 'md': ['mo4'], 'me': ['mo5'], 'mf': ['mo5', 'mo6'], 'mh': ['mo7', 'mo8'],
               'lt1': ['lt1'], 'lt2': ['lt2'], 'bo1': ['bo1'], 'bo2': ['bo2'], 'mg': ['lt2'], 'vf': ['bo2'], 'p0': ['rs1']}
_S = re.compile(r'slides?\s+(\d+)', re.I)


def cited(src):
    m = _S.search(src or '')
    return int(m.group(1)) if m else None


def build():
    from lib import BANK_DATA
    cat = {c[0]: c for c in WK.CATALOGUE}
    parts = []; ready = [lid for lid in cat if all(os.path.exists(os.path.join(TIM, '%s-%s.json' % (lid, l))) for l in ('en', 'vi'))]
    if not ready:
        print('podcast: no timing files yet, page not built'); return None
    os.makedirs(os.path.join(ROOT, 'site', 'podcast', 'data'), exist_ok=True)
    slides_of = {}
    for lid in ready:
        mod = WK.load(lid); slides_of[lid] = mod.SLIDES
        tim = {l: json.load(open(os.path.join(TIM, '%s-%s.json' % (lid, l)))) for l in ('en', 'vi')}
        for l in ('en', 'vi'):
            json.dump(tim[l], open(os.path.join(ROOT, 'site', 'podcast', 'data', '%s-%s.json' % (lid, l)), 'w'), ensure_ascii=False)
        ns = [s['n'] for s in mod.SLIDES]; sess = []
        for i in range(0, len(ns), SESSION):
            grp = ns[i:i + SESSION]
            t = {l: [next(c for c in tim[l]['cues'] if c['n'] == grp[0])['t'], next(c for c in tim[l]['cues'] if c['n'] == grp[-1])['end']] for l in ('en', 'vi')}
            first = next(s for s in mod.SLIDES if s['n'] == grp[0])
            sess.append(dict(i=len(sess), slides=grp, title=[first['t'][0], first['t'][1]], t=t, quiz=[]))
        parts.append(dict(lid=lid, deck=cat[lid][1], title=[cat[lid][4], cat[lid][5]], chapter=cat[lid][6], label=LABELS[lid], dur={l: tim[l]['duration'] for l in ('en', 'vi')}, sessions=sess, essays=[]))
    P = {p['lid']: p for p in parts}
    # ----- place every question exactly once
    bank = {}; placed = []
    rr = {}
    for mid, data in BANK_DATA.items():
        lecs = [l for l in BANK_TO_LEC.get(mid, []) if l in P]
        if not lecs: continue
        for q in data['items']:
            n = cited(q['src']); lid = None
            if n is not None:
                lid = next((l for l in lecs if cat[l][2] <= n <= cat[l][3]), None)
            if lid is None:
                lid = lecs[rr.get(mid, 0) % len(lecs)]; rr[mid] = rr.get(mid, 0) + 1
            sessions = P[lid]['sessions']
            if n is not None and cat[lid][2] <= n <= cat[lid][3]:
                k = next((s['i'] for s in sessions if n in s['slides']), len(sessions) - 1)
            else:
                k = rr.get('s' + lid, 0) % len(sessions); rr['s' + lid] = rr.get('s' + lid, 0) + 1
            sessions[k]['quiz'].append(q['id'])
            bank[q['id']] = dict(id=q['id'], q=q['q'], o=q['opts'], c=q['correct'], e=q['explain'], tier=q['tier'], src=q['src'], mod=mid)
            placed.append(q['id'])
        for q in data['essays']:
            lid = lecs[rr.get('e' + mid, 0) % len(lecs)]; rr['e' + mid] = rr.get('e' + mid, 0) + 1
            P[lid]['essays'].append(q['id'])
            bank[q['id']] = dict(id=q['id'], q=q['q'], sol=q['sol'], tier=q['tier'], src=q['src'], mod=mid, essay=1)
            placed.append(q['id'])
    # ----- balance: no session with more than 6 questions (spill into the next sessions of the same lecture)
    for p in parts:
        ss = p['sessions']
        for i, s in enumerate(ss):
            while len(s['quiz']) > 6 and i + 1 < len(ss):
                ss[i + 1]['quiz'].insert(0, s['quiz'].pop())
    want = sorted(q['id'] for mid, d in BANK_DATA.items() if BANK_TO_LEC.get(mid) and any(l in P for l in BANK_TO_LEC[mid]) for q in d['items'] + d['essays'])
    got = sorted(x for p in parts for s in p['sessions'] for x in s['quiz']) + sorted(x for p in parts for x in p['essays'])
    assert sorted(got) == want, 'questions lost or duplicated: %d placed of %d' % (len(got), len(want))
    json.dump(dict(parts=parts), open(os.path.join(ROOT, 'site', 'podcast', 'data', 'parts.json'), 'w'), ensure_ascii=False)
    json.dump(bank, open(os.path.join(ROOT, 'site', 'podcast', 'data', 'bank.json'), 'w'), ensure_ascii=False)
    pics = {lid: {s['n']: WK.pic(cat[lid][1], s['n']) for s in slides_of[lid]} for lid in ready}
    json.dump({lid: {n: (u or '').replace('../', '../') for n, u in d.items()} for lid, d in pics.items()}, open(os.path.join(ROOT, 'site', 'podcast', 'data', 'pics.json'), 'w'))
    nq = sum(len(s['quiz']) for p in parts for s in p['sessions']); ne = sum(len(p['essays']) for p in parts)
    hours = {l: sum(p['dur'][l] for p in parts) / 3600 for l in ('en', 'vi')}
    body = ('<p class="crumbs"><a href="../index.html">Home</a> › <a href="../lecture-slides.html">Lectures</a> › Podcast</p><h1>Podcast</h1>'
            '<p class="lead">Listen to the course: %d lectures, %d slides, %.1f hours in English and %.1f hours in Vietnamese. The picture follows the voice slide by slide; after each session of about four slides you can answer the questions of the question banks that cite those slides (%d multiple-choice, %d written in all). '
            'The equations are not read aloud: the equation of a slide is on the slide and on its walkthrough page.</p>'
            '<details class="howto"><summary>About the voices and the questions</summary><p>The voices are synthetic: English by the Microsoft neural voice Andrew, Vietnamese by the macOS voice Linh. They can mispronounce some technical terms. The checkpoint questions are in English.</p></details>'
            '<div id="pod" data-ready="0"></div><noscript>The podcast needs JavaScript.</noscript>' % (len(parts), sum(len(slides_of[l]) for l in ready), hours['en'], hours['vi'], nq, ne))
    head = '<link rel="stylesheet" href="../_shared/walk.css"><link rel="stylesheet" href="../_shared/podcast.css">'
    write('podcast/index.html', page('Podcast', body, 1, desc='Ocean Optics course as a podcast with synchronised slides and question checkpoints', scripts=['podcast.js'], extra_head=head))
    return dict(parts=len(parts), questions=nq, essays=ne, hours_en=round(hours['en'], 2), hours_vi=round(hours['vi'], 2))
