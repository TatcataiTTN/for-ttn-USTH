#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Question map of the BP311 Ultimate deck: the LIGHT variant (skill reference 24.8).

No slide of L1 (87) or L2 (47) prints a question or an exercise by the lecturer (slide-by-slide
record: data/verify/printed_questions.md), so the map groups the site's own question bank by the
slide each item cites ("src": "L1 p.N" or "L1 p.N-M") and by topic.

Essential slide (24.8): the single cited page of at least one multiple-choice question. Ranges
(two or more pages) do not name one slide, so their pages are only "supporting". An essential
slide is raised to 3 stars unless REVIEW below records why it is not; every raise is logged.
The mapping was made by the page builder, not approved by the lecturer.

    python3 build/question_map.py            print candidates and raises (nothing is written)
"""
import collections
import re
import sys

sys.dont_write_bytecode = True

SRC_RE = re.compile(r'^\s*(L\d+)\s*pp?\.\s*(\d+)(?:\s*[-\u2013\u2014]\s*(\d+))?\s*$')

# Candidates read again and deliberately NOT raised: {(lec, slide): (reason EN, reason VI)}.
REVIEW = {}

# Optional hand-written reason for a raise; otherwise the reason names the questions.
REASONS = {}


def parse_src(src):
    """'L1 p.4-6' -> ('L1', [4, 5, 6]); None when the string does not follow the contract."""
    m = SRC_RE.match(src or '')
    if not m:
        return None
    lec, a, b = m.group(1), int(m.group(2)), int(m.group(3) or m.group(2))
    if b < a:
        return None
    return lec, list(range(a, b + 1))


def topic_name(bank, slug):
    t = bank.get('topics', {}).get(slug)
    if t:
        return t[0], t[1]
    label = (slug or 'other').replace('-', ' ').replace('_', ' ')
    label = label[:1].upper() + label[1:]
    return label, label


def build_map(bank, pages):
    """pages = {'L1': 87, 'L2': 47}. Returns (topics, roles, sole, problems):
    topics[lec] = [{slug, mcq, essay, essential, supporting}] in slide order,
    roles[(lec, n)] = set of topic slugs citing that slide,
    sole[(lec, n)] = ids of the multiple-choice questions whose only cited page it is."""
    problems, roles, sole = [], collections.defaultdict(set), collections.defaultdict(list)
    groups = collections.OrderedDict()
    for kind in ('mcq', 'essay'):
        for q in bank[kind]:
            p = parse_src(q.get('src'))
            if not p or p[0] not in pages or p[1][0] < 1 or p[1][-1] > pages[p[0]]:
                problems.append('%s: unusable src %r' % (q.get('id'), q.get('src')))
                continue
            lec, ns = p
            slug = q.get('topic') or 'other'
            g = groups.setdefault((lec, slug), {'slug': slug, 'mcq': [], 'essay': [], 'exact': set(), 'wide': set()})
            g[kind].append(q)
            for n in ns:
                roles[(lec, n)].add(slug)
            if kind == 'mcq' and len(ns) == 1:
                g['exact'].add(ns[0])
                sole[(lec, ns[0])].append(q['id'])
            else:
                g['wide'].update(ns)
    topics = {lec: [] for lec in pages}
    for (lec, _), g in groups.items():
        g['essential'] = sorted(g.pop('exact'))
        g['supporting'] = sorted(g.pop('wide') - set(g['essential']))
        topics[lec].append(g)
    for lec in topics:
        topics[lec].sort(key=lambda g: (min(g['essential'] + g['supporting']), g['slug']))
    return topics, roles, dict(sole), problems


def reason_for(key, ids):
    if key in REASONS:
        return REASONS[key]
    shown = ', '.join(ids[:4]) + (' +%d' % (len(ids) - 4) if len(ids) > 4 else '')
    one = len(ids) == 1
    return ('Only cited source of %d multiple-choice question%s (%s).' % (len(ids), '' if one else 's', shown),
            'L\u00e0 ngu\u1ed3n tr\u00edch d\u1eabn duy nh\u1ea5t c\u1ee7a %d c\u00e2u tr\u1eafc nghi\u1ec7m (%s).' % (len(ids), shown))


def raises(levels, sole):
    """levels = {(lec, n): 1|2|3} from the lecture data. Returns (upgrades, considered) as lists
    of (lec, n, old_level, reason_en, reason_vi)."""
    up, kept = [], []
    for key in sorted(sole):
        old = levels[key]
        if old == 3:
            continue
        if key in REVIEW:
            kept.append(key + (old,) + tuple(REVIEW[key]))
        else:
            up.append(key + (old,) + tuple(reason_for(key, sole[key])))
    return up, kept


if __name__ == '__main__':
    import ultimate
    d = ultimate.load(ultimate.ROOT)
    up, kept = raises(d['levels'], d['sole'])
    print('%d single-page sources; %d raises, %d kept' % (len(d['sole']), len(up), len(kept)))
    for lec, n, old, en, _ in up:
        print('  raise %s s%d (%d -> 3) %s | %s' % (lec, n, old, d['titles'][(lec, n)], en))
    for p in d['problems']:
        print('  PROBLEM', p)
