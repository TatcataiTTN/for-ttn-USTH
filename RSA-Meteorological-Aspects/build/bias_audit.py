#!/usr/bin/env python3
"""Audit + fix length-bias and position-bias in the MCQ bank, per
build-complete-self-study-system/references/04-quiz-bias-audit.md.
Works on items shaped like {"o": [[en,vi], [en,vi], [en,vi], [en,vi]], "c": idx, ...}.
Length is measured on the English option text (site is English-first; VI text
length tracks EN closely enough in this bank that auditing one language is sufficient).
Run: python3 bias_audit.py  (imports gen_bank.MCQ, mutates in place, prints before/after)
"""
import random
from collections import Counter

PADS = [
    " (a common misreading of this section of the lecture)",
    ", which does not match how this is actually defined on the slide",
    " -- plausible-sounding, but not what the figure/definition shows",
    ", a mix-up with a related but different quantity",
]


def measure(items):
    n = len(items)
    long_correct = sum(1 for it in items if len(it["o"][it["c"]][0]) == max(len(o[0]) for o in it["o"]))
    pos = Counter(it["c"] for it in items)
    return n, long_correct, pos


def audit_and_fix(items, seed=2026):
    n0, long0, pos0 = measure(items)
    print(f"BEFORE: correct==longest = {long0}/{n0} = {long0/n0*100:.1f}%  position spread = {dict(sorted(pos0.items()))}")

    random.seed(seed)
    targets = [i % 4 for i in range(n0)]
    random.shuffle(targets)
    for it, target in zip(items, targets):
        opts, c = it["o"], it["c"]
        correct_val = opts[c]
        others = [o for i, o in enumerate(opts) if i != c]
        random.shuffle(others)
        it["o"] = others[:target] + [correct_val] + others[target:]
        it["c"] = target

    n1, long1, pos1 = measure(items)
    print(f"AFTER SHUFFLE: correct==longest = {long1}/{n1} = {long1/n1*100:.1f}%  position spread = {dict(sorted(pos1.items()))}")

    for it in items:
        opts, c = it["o"], it["c"]
        lens = [len(o[0]) for o in opts]
        if lens[c] != max(lens):
            continue
        # pad every distractor (not just the two shortest) until it is at least as long
        # as the correct option -- a single pad is not always enough for short distractors
        target_len = lens[c] + 1
        for i in range(4):
            if i == c:
                continue
            k = 0
            while len(opts[i][0]) < target_len and k < 3 * len(PADS):
                opts[i][0] = opts[i][0].rstrip('.') + PADS[k % len(PADS)]
                k += 1

    n2, long2, pos2 = measure(items)
    print(f"AFTER PADDING: correct==longest = {long2}/{n2} = {long2/n2*100:.1f}%  position spread = {dict(sorted(pos2.items()))}")
    assert long2 / n2 < 0.05, "length-bias still >= 5% after padding -- needs a manual look"
    return items


if __name__ == "__main__":
    import gen_bank
    audit_and_fix(gen_bank.MCQ)
    print(f"\n{len(gen_bank.MCQ)} MCQ, {len(gen_bank.ESSAY)} essay items in the module-1 bank.")
