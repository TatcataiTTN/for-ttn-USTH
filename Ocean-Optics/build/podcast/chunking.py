# -*- coding: utf-8 -*-
"""Splits a narration into chunks of whole sentences (at most ~330 characters) and names each chunk by the hash of voice + text.
Small requests succeed far more often than whole-slide ones with the Microsoft voices; finished chunks are never rendered twice."""
import re, hashlib


def split_chunks(text, limit=330):
    sents = re.split(r'(?<=[.!?;])\s+', text.strip())
    out, cur = [], ''
    for s in sents:
        if cur and len(cur) + 1 + len(s) > limit:
            out.append(cur); cur = s
        else:
            cur = (cur + ' ' + s).strip()
    if cur: out.append(cur)
    return out


def chunk_name(lang, text):
    return hashlib.sha1((lang + '|' + text).encode()).hexdigest()[:14]
