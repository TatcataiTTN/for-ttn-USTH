#!/usr/bin/env python3
"""Shared helpers for the per-lecture "question map" (slide <-> bank question), used by both
question_map.py (builds lectures/L{n}-map.html) and gen_lecture1.py (adds a small reverse-link
chip on each slide that is the essential source of at least one MCQ). One parser, one place:
everything here is computed from data/bank.json at build time, nothing hand-duplicated.
"""
import json
import os
import re

HERE = os.path.dirname(__file__)
BANK_PATH = os.path.join(HERE, "..", "data", "bank.json")

# Topic display names (EN, VI) -- only the ones actually present in the bank need entries here;
# add more as later lectures' maps are built.
TOPIC_NAMES = {
    "history": ("History of meteorological satellites", "Lịch sử vệ tinh khí tượng"),
    "orbits": ("Orbit types", "Các loại quỹ đạo"),
    "humidity": ("Humidity", "Độ ẩm"),
    "bands": ("Sensing bands", "Dải quan trắc"),
    "soundings": ("Soundings, Skew-T, CAPE/CIN", "Thám không, Skew-T, CAPE/CIN"),
}


def load_bank():
    with open(BANK_PATH, encoding="utf-8") as f:
        return json.load(f)


def parse_src(src, lec):
    """'L1 p.8, 11, 12' / 'L1 p.9, 13-19 verified' / 'L1 p.1' -> sorted [int] slide numbers for
    this lecture. Returns [] for non-numeric sources (e.g. 'Practice #1') or a different lecture."""
    if not src or not src.startswith(lec):
        return []
    body = src[len(lec):].strip()
    if "p." not in body:
        return []
    body = body.replace("p.", "")
    body = re.sub(r"verified", "", body)
    nums = set()
    for part in re.split(r"[, ]+", body):
        part = part.strip().strip(".")
        if not part:
            continue
        if "-" in part and all(x.isdigit() for x in part.split("-")):
            a, b = part.split("-")
            for n in range(int(a), int(b) + 1):
                nums.add(n)
        elif part.isdigit():
            nums.add(int(part))
    return sorted(nums)


def items_for_lecture(bank, lec):
    """All mcq+essay items for a lecture, each tagged with kind and parsed slide numbers."""
    out = []
    for kind, key in (("mcq", "mcq"), ("essay", "essay")):
        for it in bank[key]:
            if it["lec"] != lec:
                continue
            slides = parse_src(it.get("src", ""), lec)
            out.append({"kind": kind, "slides": slides, **it})
    return out


def essential_slides_by_topic(bank, lec):
    """{topic: sorted set of slide numbers that are the EXACT src of >=1 MCQ of that topic}.
    MCQ src = essential (the question's correct answer / distractor logic is grounded there);
    essay-only src = supporting (essays cite a whole span of slides, not one precise source)."""
    out = {}
    for it in items_for_lecture(bank, lec):
        if it["kind"] != "mcq":
            continue
        out.setdefault(it["topic"], set()).update(it["slides"])
    return {k: sorted(v) for k, v in out.items()}


def supporting_slides_by_topic(bank, lec):
    """{topic: sorted set of slide numbers cited only by an essay (broad span), minus any
    slide already essential for that topic via an MCQ}."""
    ess = essential_slides_by_topic(bank, lec)
    out = {}
    for it in items_for_lecture(bank, lec):
        if it["kind"] != "essay":
            continue
        s = set(it["slides"]) - set(ess.get(it["topic"], []))
        if s:
            out.setdefault(it["topic"], set()).update(s)
    return {k: sorted(v) for k, v in out.items()}


def essential_topics_for_slide(bank, lec, n):
    """Topics for which slide n is an essential (MCQ-sourced) slide -- used by gen_lectureN.py
    to add the small reverse-link chip on that slide."""
    ess = essential_slides_by_topic(bank, lec)
    return sorted(t for t, slides in ess.items() if n in slides)
