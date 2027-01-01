# -*- coding: utf-8 -*-
"""Check one or all walkthrough lectures without writing the site:  python3 check_walk.py rs1 [rs2 ...]  (no argument = all).
Coverage of the slides, equation keys, every exercise check, no inline formula, bilingual text present, KaTeX-safe Vietnamese (no stacked-accent letters inside formulas)."""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import walk as W
from walk_lib import fmt

_VI = re.compile(r'[ạảãàáâậầấẩẫăặằắẳẵẹẻẽèéêệềếểễịỉĩìíọỏõòóôộồốổỗơợờớởỡụủũùúưựừứửữỵỷỹỳý]')


class _Bad:
    """search() is true when a single $$...$$ block contains a Vietnamese letter (prose between two blocks is fine)."""
    @staticmethod
    def search(txt):
        return any(_VI.search(m.group(1)) for m in re.finditer(r'\$\$(.+?)\$\$', txt, re.S))


bad_vi_math = _Bad()


def main(ids):
    problems = 0
    for lid, deck, first, last, en, vi, chapter in W.CATALOGUE:
        if ids and lid not in ids:
            continue
        mod = W.load(lid)
        if not mod:
            print(lid, ': no file yet'); continue
        try:
            d, t = W.check_lecture(lid, deck, first, last, mod)
            for s in mod.SLIDES:                       # formatting errors (inline formulas) surface here
                for txt in (s['en'], s['vi']) + (s['why'] or ()):
                    fmt(txt)
                    if bad_vi_math.search(txt):
                        print(lid, s['n'], 'Vietnamese letters inside a formula'); problems += 1
                for e in s['ex']:
                    for txt in (e['q'], e['qv'], e['s'], e['sv']):
                        fmt(txt)
                        if bad_vi_math.search(txt):
                            print(lid, s['n'], 'Vietnamese letters inside a formula (exercise)'); problems += 1
                    if isinstance(e['a'], str) and bad_vi_math.search('$$' + e['a'] + '$$'):
                        print(lid, s['n'], 'Vietnamese letters inside an answer formula'); problems += 1
            ex = sum(len(s['ex']) for s in mod.SLIDES)
            print('%s: %d slides, %d exercises (%d checked, %d concept), %d equations' % (lid, len(mod.SLIDES), ex, d, t, len({k for s in mod.SLIDES for k in s['eq']})))
        except Exception as err:
            print(lid, 'PROBLEM:', err); problems += 1
    print('%d problems' % problems)
    return problems


if __name__ == '__main__':
    sys.exit(1 if main(sys.argv[1:]) else 0)
