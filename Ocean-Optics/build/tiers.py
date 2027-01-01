# -*- coding: utf-8 -*-
"""Source priority of every question: tier 1 = lecturers' slides, tier 2 = textbook (oceanopticsbook.info), tier 3 = self-generated.
build/question_tiers.json (from the audit of notes/question_tiers.json) overrides the rule used as a fallback: a 'slide' in the source label -> 1, else 'Textbook' -> 2, else 3."""
import json, os
_p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'question_tiers.json')
_MAP = {}
if os.path.exists(_p):
    for r in json.load(open(_p)):
        _MAP[r['id']] = int(r['tier'])
NAMES = {1: 'Slides', 2: 'Textbook', 3: 'Generated'}

def tier_of(qid, src):
    if qid in _MAP:
        return _MAP[qid]
    s = (src or '').lower()
    if 'slide' in s or 'film' in s and False:
        return 1
    if 'textbook' in s:
        return 2
    return 3
