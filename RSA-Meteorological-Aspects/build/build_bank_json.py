#!/usr/bin/env python3
"""Build data/bank.json from the authored content in gen_bank.py, after running the
length-bias / position-bias audit (bias_audit.py) on a COPY of the MCQ list -- gen_bank.py
itself stays human-readable (correct answer listed first) as the authored source.
Run: python3 build_bank_json.py
"""
import copy
import json
import os

import bias_audit
import gen_bank
import gen_bank2
import gen_bank3
import gen_bank4
import gen_bank5
import gen_bank6

OUT = os.path.join(os.path.dirname(__file__), "..", "data", "bank.json")

mcq = (copy.deepcopy(gen_bank.MCQ) + copy.deepcopy(gen_bank2.MCQ) + copy.deepcopy(gen_bank3.MCQ)
       + copy.deepcopy(gen_bank4.MCQ) + copy.deepcopy(gen_bank5.MCQ) + copy.deepcopy(gen_bank6.MCQ))
bias_audit.audit_and_fix(mcq)

bank = {
    "mcq": mcq,
    "essay": gen_bank.ESSAY + gen_bank2.ESSAY + gen_bank3.ESSAY + gen_bank4.ESSAY + gen_bank5.ESSAY + gen_bank6.ESSAY,
    "lecmap": gen_bank.LECMAP + gen_bank2.LECMAP + gen_bank3.LECMAP + gen_bank4.LECMAP + gen_bank5.LECMAP + gen_bank6.LECMAP,
}

with open(OUT, "w", encoding="utf-8") as f:
    json.dump(bank, f, ensure_ascii=False, separators=(",", ":"))

n_essay = (len(gen_bank.ESSAY) + len(gen_bank2.ESSAY) + len(gen_bank3.ESSAY) + len(gen_bank4.ESSAY)
           + len(gen_bank5.ESSAY) + len(gen_bank6.ESSAY))
n_lecmap = (len(gen_bank.LECMAP) + len(gen_bank2.LECMAP) + len(gen_bank3.LECMAP) + len(gen_bank4.LECMAP)
            + len(gen_bank5.LECMAP) + len(gen_bank6.LECMAP))
print(f"Wrote {OUT}: {len(mcq)} mcq, {n_essay} essay, {n_lecmap} lecmap rows.")
