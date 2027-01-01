# -*- coding: utf-8 -*-
"""Step 2 (run with the venv that has edge-tts >= 7.4.3): work/podcast/units.json -> work/podcast/chunks/<hash>.mp3.
Voices: en-US-AndrewNeural (rate +0%), vi-VN-NamMinhNeural. Four parallel connections, 90 s timeout, six tries; finished chunks are skipped."""
import asyncio, json, os, sys, time
import edge_tts
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
W = os.path.join(ROOT, 'work', 'podcast'); C = os.path.join(W, 'chunks'); os.makedirs(C, exist_ok=True)
VOICE = {'en': 'en-US-AndrewNeural', 'vi': 'vi-VN-NamMinhNeural'}
units = json.load(open(os.path.join(W, 'units.json')))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from chunking import split_chunks, chunk_name
only = set(sys.argv[1:])
jobs = {}
for u in units:
    if only and u['lid'] not in only: continue
    if os.environ.get('LANGS') and u['lang'] not in os.environ['LANGS'].split(','): continue
    for c in split_chunks(u['text']):
        jobs[chunk_name(u['lang'], c)] = (u['lang'], c)
def have(h): p = os.path.join(C, h + '.mp3'); return os.path.exists(p) and os.path.getsize(p) > 1200
todo = [(h, v) for h, v in jobs.items() if not have(h)]
print(len(jobs), 'chunks,', len(todo), 'to render', flush=True)
sem = asyncio.Semaphore(int(os.environ.get("CONC", "3"))); done = [0]; failed = []


async def one(h, lang, text):
    out = os.path.join(C, h + '.mp3')
    async with sem:
        for k in range(8):
            try:
                await asyncio.wait_for(edge_tts.Communicate(text, VOICE[lang], rate='+0%').save(out + '.part'), 60)
                if os.path.getsize(out + '.part') > 1200:
                    os.replace(out + '.part', out); done[0] += 1
                    if done[0] % 25 == 0: print(done[0], '/', len(todo), time.strftime('%H:%M:%S'), flush=True)
                    return
            except Exception as e:
                await asyncio.sleep(1.5 + 2 * k)
        failed.append(h)


async def main():
    await asyncio.gather(*(one(h, l, c) for h, (l, c) in todo))
    print('DONE', done[0], 'failed', len(failed), failed[:5], flush=True)
asyncio.run(main())
