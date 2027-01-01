# -*- coding: utf-8 -*-
"""Step 3 (system Python + ffmpeg): chunks -> one mp3 per lecture and language (48 kbps mono 24 kHz) + timing json (slide cues and transcript lines).
   python3 build/podcast/assemble.py [lecture ids]   -> site/podcast/audio/<lid>-<lang>.mp3 and work/podcast/timing/<lid>-<lang>.json
Durations come from ffprobe of the real chunk files (not estimated); lines inside a chunk are timed by their share of the characters."""
import json, os, re, subprocess, sys, shutil
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from chunking import split_chunks, chunk_name
ROOT = os.path.dirname(os.path.dirname(HERE)); W = os.path.join(ROOT, 'work', 'podcast'); C = os.path.join(W, 'chunks')
OUT = os.path.join(ROOT, 'site', 'podcast', 'audio'); TIM = os.path.join(W, 'timing'); os.makedirs(OUT, exist_ok=True); os.makedirs(TIM, exist_ok=True)
GAP = 0.7
units = json.load(open(os.path.join(W, 'units.json')))


def dur(p):
    return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p]).decode().strip())


def silence():
    p = os.path.join(W, 'gap.mp3')
    if not os.path.exists(p):
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'lavfi', '-i', 'anullsrc=r=24000:cl=mono', '-t', str(GAP), '-b:a', '48k', p], check=True)
    return p


def lines(text):
    return [s for s in re.split(r'(?<=[.!?;:])\s+', text) if s.strip()]


def build(lid, lang):
    us = [u for u in units if u['lid'] == lid and u['lang'] == lang]
    gap = silence(); gd = dur(gap)
    files, cues, lyr, t = [], [], [], 0.0
    for u in us:
        t0 = t
        for c in split_chunks(u['text']):
            p = os.path.join(C, chunk_name(lang, c) + '.mp3')
            if not os.path.exists(p): raise SystemExit('missing chunk %s %s %s' % (lid, u['n'], lang))
            d = dur(p); files.append(p)
            ls = lines(c); tot = sum(len(x) for x in ls) or 1; x0 = t
            for s in ls:
                lyr.append(dict(t=round(x0, 2), n=u['n'], s=s)); x0 += d * len(s) / tot
            t += d
        cues.append(dict(n=u['n'], t=round(t0, 2), end=round(t, 2)))
        files.append(gap); t += gd
    lst = os.path.join(W, 'concat_%s_%s.txt' % (lid, lang))
    open(lst, 'w').write(''.join("file '%s'\n" % f.replace("'", "'\\''") for f in files))
    out = os.path.join(OUT, '%s-%s.mp3' % (lid, lang))
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-ac', '1', '-ar', '24000', '-b:a', '48k', out], check=True)
    real = dur(out); k = real / t if t else 1.0       # the encoder adds a few milliseconds: spread them over the timeline
    for c in cues: c['t'] = round(c['t'] * k, 2); c['end'] = round(c['end'] * k, 2)
    for l in lyr: l['t'] = round(l['t'] * k, 2)
    json.dump(dict(lid=lid, lang=lang, duration=round(real, 2), cues=cues, lines=lyr), open(os.path.join(TIM, '%s-%s.json' % (lid, lang)), 'w'), ensure_ascii=False)
    print(lid, lang, round(real / 60, 1), 'min', len(cues), 'slides', len(lyr), 'lines', round(os.path.getsize(out) / 1e6, 1), 'MB', flush=True)


if __name__ == '__main__':
    ids = sys.argv[1:] or sorted({u['lid'] for u in units}, key=lambda x: [u['lid'] for u in units].index(x))
    for lid in ids:
        for lang in ('en', 'vi'):
            build(lid, lang)
