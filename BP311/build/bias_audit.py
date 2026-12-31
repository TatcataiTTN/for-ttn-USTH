#!/usr/bin/env python3
"""MCQ bias audit. Read-only: it never edits or pads the bank. Exit 1 when a threshold is broken.

    python3 build/bias_audit.py [--root DIR] [bank_part.json ...]

Checked for all items together and per lecture, in EN and in VI:
  * correct option strictly the longest in <= 35% of items
  * correct option at each position A-D in 15%..35% of items (groups of 20 or more)
Also fails on a distractor ending that is repeated many times (a sign of filler padding).
To fix a failure, rewrite the listed items by hand.
"""
import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path

MAX_LONGEST = 0.35
POS_RANGE = (0.15, 0.35)
MIN_FOR_POSITION = 20
ROOT = Path(__file__).resolve().parent.parent


def visible(s):
    return re.sub(r"<[^>]+>", "", s).strip()


def strictly_longest(it, lang):
    lens = [len(visible(o[lang])) for o in it["o"]]
    c = lens[it["c"]]
    return all(c > n for i, n in enumerate(lens) if i != it["c"])


def audit(items):
    """-> (errors, report lines). items: MCQ dicts with o (4 [en,vi]) and c."""
    errors, report = [], []
    if not items:
        return ["no MCQ items to audit"], report
    groups = {"all": items}
    for it in items:
        groups.setdefault(it.get("lec", "?"), []).append(it)
    for name, g in groups.items():
        n = len(g)
        pos = Counter(it["c"] for it in g)
        line = f"{name}: {n} MCQ, positions " + " ".join(f"{'ABCD'[i]}={pos[i] / n:.0%}" for i in range(4))
        for lang, tag in ((0, "EN"), (1, "VI")):
            bad = [it for it in g if strictly_longest(it, lang)]
            line += f", correct-longest {tag}={len(bad) / n:.1%}"
            if len(bad) / n > MAX_LONGEST:
                errors.append(f"{name}: correct option strictly longest in {len(bad) / n:.1%} of items ({tag}), "
                              f"limit {MAX_LONGEST:.0%}; e.g. {', '.join(it.get('id', '?') for it in bad[:12])}")
        if n >= MIN_FOR_POSITION:
            for i in range(4):
                if not POS_RANGE[0] <= pos[i] / n <= POS_RANGE[1]:
                    errors.append(f"{name}: position {'ABCD'[i]} holds the answer in {pos[i] / n:.1%} of items, "
                                  f"allowed {POS_RANGE[0]:.0%}-{POS_RANGE[1]:.0%}")
        report.append(line)
    for lang, tag in ((0, "EN"), (1, "VI")):
        tails = Counter()
        for it in items:
            for i, o in enumerate(it["o"]):
                words = visible(o[lang]).rstrip(".").lower().split()
                if i != it["c"] and len(words) >= 9:
                    tails[" ".join(words[-6:])] += 1
        limit = max(6, len(items) // 20)
        for tail, k in tails.most_common(5):
            if k > limit:
                errors.append(f"{k} distractors ({tag}) end with the same words '{tail}': looks like filler padding")
    return errors, report


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--root", default=ROOT, type=Path)
    ap.add_argument("parts", nargs="*", type=Path, help="default: data/bank_parts/*.json")
    a = ap.parse_args()
    items = []
    for p in a.parts or sorted((a.root / "data" / "bank_parts").glob("*.json")):
        items += json.loads(p.read_text(encoding="utf-8")).get("mcq", [])
    errors, report = audit(items)
    for line in report:
        print(line)
    for e in errors:
        print("FAIL", e)
    print("bias audit:", "FAILED" if errors else "OK")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
