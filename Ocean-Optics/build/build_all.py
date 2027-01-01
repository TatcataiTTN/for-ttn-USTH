# -*- coding: utf-8 -*-
import importlib
import tiers as TR, sys, os, json, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *
from qcore import rebalance, balance_positions, pad_wrong_en
import site_pages as SP
mods = [m[0] for m in MODULES]
stats, all_items, report = [], [], {}
for mid in mods:
    m = importlib.import_module(mid)
    mod, slides, B = m.build()
    import q_extra; q_extra.extend(mid, B)
    if mid != 'p0': slides.insert(0, cover(mod['title'], mod['en'], '<b>Ocean Optics</b> · USTH<br>' + (SRCLAB.get(mid) or 'Lecture: Marine Optics (H. Loisel)') + ' · textbook: oceanopticsbook.info'))
    rb = rebalance(B.items); pw = pad_wrong_en(B.items)
    balance_positions(B.items, seed=(sum(map(ord, mid))) * 17 + 3)
    st = finish(mod, slides, B, 'Multiple-choice questions have explanations and a source; essay questions have model answers. All questions were written for this site (no original exam questions existed).')
    stats.append(dict(slides=len(slides), mcq=len(B.items), ess=len(B.essays)))
    for k_, it in enumerate(B.items): all_items.append(dict(it, mod=mid, tier=TR.tier_of(f'{mid}-{k_+1:03d}', it['src'])))
    report[mid] = dict(slides=len(slides), mcq=len(B.items), essays=len(B.essays), rebalanced=rb, audit=st)
    print(mid, 'slides', len(slides), 'mcq', len(B.items), 'essay', len(B.essays), 'audit', st)
rk = collections.Counter(); ps = collections.Counter()
for it in all_items:
    L = [len(o) for o in it['opts']]; srt = sorted(L, reverse=True); rk[srt.index(L[it['correct']])] += 1; ps[it['correct']] += 1
n_ = len(all_items); SP.LENRANK = dict(longest=rk[0] / n_, shortest=rk[3] / n_, n=n_, pos=[ps[i] / n_ for i in range(4)])
report['_summary'] = SP.LENRANK
if not PUBLIC:
    import practical as PR; n_pr = PR.build_practical(); print('practical deck slides', n_pr)
else:
    print('public build: practical session pages are not generated')
import walk as WK; WKS = WK.build(); print('walkthrough', WKS['lectures'], 'lectures', WKS['slides'], 'slides', WKS['exercises'], 'exercises', WKS['checked'], 'checked')
import sample_exam_pages as SEP; SEP.build()
import ultimate as ULT; print('ultimate', ULT.build())
import importlib as _il; print('podcast', _il.import_module('podcast.build_site').build())
SP.lecture_gallery_page(); SP.calculators_page(); SP.exam_page(all_items); SP.reference_page(); SP.resources_page(); SP.index_page(stats)
json.dump(report, open(os.path.join(ROOT, 'data', 'build_report.json'), 'w'), ensure_ascii=False, indent=1)
print('TOTAL slides', sum(s['slides'] for s in stats), 'mcq', sum(s['mcq'] for s in stats), 'essays', sum(s['ess'] for s in stats))
