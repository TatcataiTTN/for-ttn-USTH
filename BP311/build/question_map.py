#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Question map of the BP311 Ultimate deck: the LIGHT variant (skill reference 24.8).

No slide of L1 (87) or L2 (47) prints a question or an exercise by the lecturer (slide-by-slide
record: data/verify/printed_questions.md), so the map groups the site's own question bank by the
slide each item cites ("src": "L1 p.N" or "L1 p.N-M") and by topic.

Star raises (rule tightened after the first real build put 119 of 134 slides at three stars):
a slide below three stars is a CANDIDATE only if it is the single cited page of at least two
multiple-choice questions or of one written question. A candidate is raised only when it was read
and judged to be core knowledge of the course (RAISE); otherwise it is recorded in KEEP. Both tables
carry an EN and VI reason. A candidate found in neither table is reported and stops --strict.
The mapping and the judgements were made by the page builder, not approved by the lecturer.

    python3 build/question_map.py            print candidates and raises (nothing is written)
"""
import collections
import re
import sys

sys.dont_write_bytecode = True

SRC_RE = re.compile(r'^\s*(L\d+)\s*pp?\.\s*(\d+)(?:\s*[-\u2013\u2014]\s*(\d+))?\s*$')

# Reviewed candidates that are core knowledge and are raised to three stars.
RAISE = {
    ('L1', 49): ('The slide defines the mobile genetic elements on which all horizontal spread of resistance depends.',
                 'Slide này định nghĩa các yếu tố di truyền di động, là nền tảng của mọi sự lan truyền ngang của tính kháng thuốc.'),
    ('L1', 50): ('The slide explains how plasmids carry and spread resistance genes, which is a central mechanism of the course.',
                 'Slide này giải thích cách plasmid mang và phát tán gen kháng thuốc, một cơ chế trọng tâm của môn học.'),
    ('L1', 75): ('The slide is the main overview of virulence determinants, and virulence is one of the two themes of the lecture.',
                 'Slide này là phần tổng quan chính về các yếu tố độc lực, mà độc lực là một trong hai chủ đề của bài giảng.'),
    ('L2', 12): ('The slide sets out the first-line and second-line drugs that every discussion of resistant tuberculosis relies on.',
                 'Slide này trình bày thuốc hàng một và hàng hai, là cơ sở cho mọi nội dung về lao kháng thuốc.'),
    ('L2', 31): ('The drug history shows why resistance emerges and why combination therapy is used, and a written question rests on it alone.',
                 'Lịch sử thuốc chống lao cho thấy vì sao kháng thuốc xuất hiện và vì sao phải phối hợp thuốc, và một câu tự luận chỉ dựa vào slide này.'),
}

# Reviewed candidates that keep their original level.
_CASE = ('The slide is one worked example or study result, and the principle behind it is taught on other slides.',
         'Slide này là một ví dụ hoặc kết quả nghiên cứu cụ thể, còn nguyên lý của nó được dạy ở các slide khác.')
_LIST = ('The slide is a reference list of tools or databases, which students consult and do not need to memorise.',
         'Slide này là danh sách tra cứu công cụ hoặc cơ sở dữ liệu, người học tra khi cần và không phải học thuộc.')
_BACK = ('The slide gives historical, statistical or clinical background and not a method or mechanism of the course.',
         'Slide này cung cấp bối cảnh lịch sử, số liệu hoặc lâm sàng, không phải phương pháp hay cơ chế của môn học.')
KEEP = {
    ('L1', 38): _BACK, ('L1', 39): _BACK,
    ('L1', 60): _LIST, ('L1', 61): _LIST, ('L1', 62): _LIST,
    ('L1', 69): _CASE, ('L1', 70): _CASE, ('L1', 71): _CASE, ('L1', 73): _CASE, ('L1', 82): _CASE,
    ('L1', 76): ('The slide applies the general mobile genetic elements of slides 48 and 49 to one species.',
                 'Slide này áp dụng các yếu tố di truyền di động chung ở slide 48 và 49 cho một loài cụ thể.'),
    ('L1', 86): ('The slide is an outlook on future therapies and is outside the core of molecular epidemiology.',
                 'Slide này là phần triển vọng về các liệu pháp tương lai, nằm ngoài trọng tâm dịch tễ học phân tử.'),
    ('L2', 8): _BACK, ('L2', 10): _BACK,
    ('L2', 29): _CASE,
}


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


def candidates(levels, bank, sole):
    """Slides below three stars that are alone cited by >= 2 multiple-choice or >= 1 written question."""
    essay = set()
    for q in bank['essay']:
        p = parse_src(q.get('src'))
        if p and len(p[1]) == 1:
            essay.add((p[0], p[1][0]))
    keys = {k for k, ids in sole.items() if len(ids) >= 2} | essay
    return sorted(k for k in keys if k in levels and levels[k] < 3)


def raises(levels, bank, sole):
    """levels = {(lec, n): 1|2|3} from the lecture data. Returns (upgrades, considered, unreviewed);
    the first two are lists of (lec, n, old_level, reason_en, reason_vi), the last a list of keys."""
    up, kept, todo = [], [], []
    for key in candidates(levels, bank, sole):
        if key in RAISE:
            up.append(key + (levels[key],) + RAISE[key])
        elif key in KEEP:
            kept.append(key + (levels[key],) + KEEP[key])
        else:
            todo.append(key)
    return up, kept, todo


if __name__ == '__main__':
    import ultimate
    d = ultimate.load(ultimate.ROOT)
    up, kept, todo = raises(d['levels'], d['bank'], d['sole'])
    print('%d candidates: %d raised, %d kept, %d not reviewed' % (len(up) + len(kept) + len(todo), len(up), len(kept), len(todo)))
    for lec, n, old, en, _ in up:
        print('  raise %s s%d (%d -> 3) %s | %s' % (lec, n, old, d['titles'][(lec, n)], en))
    for lec, n in todo:
        print('  NOT REVIEWED %s s%d %s' % (lec, n, d['titles'][(lec, n)]))
    for p in d['problems']:
        print('  PROBLEM', p)
