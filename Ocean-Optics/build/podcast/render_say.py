# -*- coding: utf-8 -*-
"""Vietnamese narration with the macOS voice Linh (offline, no text leaves the machine): work/podcast/units.json -> work/podcast/chunks/<hash>.mp3
The Microsoft Vietnamese voices were too slow and too unreliable for 500 chunks (connection closed before audio on most tries)."""
import json, os, subprocess, sys, concurrent.futures as cf
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from chunking import split_chunks, chunk_name
ROOT = os.path.dirname(os.path.dirname(HERE)); W = os.path.join(ROOT, 'work', 'podcast'); C = os.path.join(W, 'chunks'); os.makedirs(C, exist_ok=True)
units = json.load(open(os.path.join(W, 'units.json')))
jobs = {}
for u in units:
    if u['lang'] != 'vi': continue
    for c in split_chunks(u['text']): jobs[chunk_name('vi', c)] = c
RATE = os.environ.get('RATE', '165')
if '--clean' in sys.argv:
    for h in jobs:
        p = os.path.join(C, h + '.mp3')
        if os.path.exists(p): os.remove(p)
    print('removed old Vietnamese chunks'); sys.exit()


def one(item):
    h, text = item; out = os.path.join(C, h + '.mp3')
    if os.path.exists(out) and os.path.getsize(out) > 1200: return 0
    aiff = os.path.join(W, 'tmp_%s.aiff' % h)
    subprocess.run(['say', '-v', 'Linh', '-r', RATE, '-o', aiff, text], check=True)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', aiff, '-ac', '1', '-ar', '24000', '-b:a', '48k', out], check=True); os.remove(aiff); return 1


with cf.ThreadPoolExecutor(4) as ex:
    n = sum(ex.map(one, jobs.items()))
print('rendered', n, 'of', len(jobs))
