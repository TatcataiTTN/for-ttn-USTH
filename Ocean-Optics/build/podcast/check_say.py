# -*- coding: utf-8 -*-
"""Checks build/podcast/say/*.json: every slide present in both languages, no symbols or editor-only phrases, sensible lengths, EN/VI length ratio.  python3 -I build/podcast/check_say.py"""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE)); sys.path.insert(0, os.path.join(os.path.dirname(HERE), 'lectures'))
import walk as W
BAD_CH = re.compile(r'[$^_=≈×∫Σµ√∝≥≤→αβγδεηθκλμνξπρστφχψωΩΔΦ]|\\')
BAD_PH = ['Message:', 'for the file', 'Why it matters', 'Thông điệp:', 'cho file', 'Giá trị.', 'Note for', 'Lưu ý cho', 'Sửa cho', 'Hỏi lớp', 'the slide does not define']
prob = 0; tot = {'en': 0, 'vi': 0}; n_sl = 0
for lid, deck, f, l, *_ in W.CATALOGUE:
    p = os.path.join(HERE, 'say', lid + '.json')
    if not os.path.exists(p): print(lid, 'MISSING FILE'); prob += 1; continue
    d = json.load(open(p))
    for n in range(f, l + 1):
        e = d.get(str(n)); n_sl += 1
        if not e or not e.get('en', '').strip() or not e.get('vi', '').strip(): print(lid, n, 'empty'); prob += 1; continue
        w = {k: len(e[k].split()) for k in ('en', 'vi')}
        for k in ('en', 'vi'):
            tot[k] += w[k]
            if BAD_CH.search(e[k]): print(lid, n, k, 'symbol:', BAD_CH.search(e[k]).group(0)); prob += 1
            for ph in BAD_PH:
                if ph.lower() in e[k].lower(): print(lid, n, k, 'phrase:', ph); prob += 1
            if w[k] < 25 or w[k] > 190: print(lid, n, k, 'length', w[k]); prob += 1
        r = w['vi'] / max(1, w['en'])
        if not 0.8 <= r <= 1.5: print(lid, n, 'EN/VI length ratio %.2f' % r); prob += 1
print('slides', n_sl, 'words en', tot['en'], 'vi', tot['vi'], 'hours en %.2f vi %.2f' % (tot['en'] / 150 / 60, tot['vi'] / 150 / 60), '| problems', prob)
sys.exit(1 if prob else 0)
