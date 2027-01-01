# -*- coding: utf-8 -*-
"""Step 1 of the podcast build (system Python): one narration unit per slide and language -> work/podcast/units.json
Unit text = opening line ('Slide N. Title.'), the script, and the 'why it matters' note; equations are not read (speech.py)."""
import sys, os, json, hashlib
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(os.path.dirname(HERE), 'lectures'))
import walk as W
from speech import speech
ROOT = os.path.dirname(os.path.dirname(HERE))
OPEN = {'en': 'Slide %d. %s.', 'vi': 'Slide %d. %s.'}
WHY = {'en': 'Why it matters. %s', 'vi': 'Giá trị. %s'}
units = []
SAY = {}
for _f in os.listdir(os.path.join(HERE, 'say')) if os.path.isdir(os.path.join(HERE, 'say')) else []:
    if _f.endswith('.json'): SAY[_f[:-5]] = json.load(open(os.path.join(HERE, 'say', _f)))
nsay = 0
for lid, deck, first, last, title, chapter, in [(c[0], c[1], c[2], c[3], c[4:6], c[6]) for c in W.CATALOGUE]:
    mod = W.load(lid)
    for s in mod.SLIDES:
        for li, lang in enumerate(('en', 'vi')):
            sp = SAY.get(lid, {}).get(str(s['n']), {}).get(lang)
            if sp:
                text = ('Slide %d. ' % s['n']) + speech(sp, lang); nsay += 1
                units.append(dict(lid=lid, n=s['n'], lang=lang, text=text, h=hashlib.sha1((lang + text).encode()).hexdigest()[:12], words=len(text.split()), say=1))
                continue
            head = OPEN[lang] % (s['n'], speech(s['t'][li], lang).rstrip('.'))
            body = speech((s['en'], s['vi'])[li], lang)
            why = speech(s['why'][li], lang) if s['why'] else ''
            text = ' '.join(x for x in (head, body, (WHY[lang] % why) if why else '') if x)
            units.append(dict(lid=lid, n=s['n'], lang=lang, text=text, h=hashlib.sha1((lang + text).encode()).hexdigest()[:12], words=len(text.split())))
print('dedicated spoken texts used:', nsay, 'of', len(units))
os.makedirs(os.path.join(ROOT, 'work', 'podcast'), exist_ok=True)
json.dump(units, open(os.path.join(ROOT, 'work', 'podcast', 'units.json'), 'w'), ensure_ascii=False, indent=0)
for lang in ('en', 'vi'):
    w = sum(u['words'] for u in units if u['lang'] == lang); print(lang, len(units) // 2, 'units', w, 'words', round(w / 160 / 60, 2), 'h')
