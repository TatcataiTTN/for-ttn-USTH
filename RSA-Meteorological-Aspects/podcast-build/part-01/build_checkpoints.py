#!/usr/bin/env python3
"""Build podcast/timing/checkpoints-part-01.json from data/bank.json
(lec == "L1" only), placing MCQ in 3-4-question batches at distributed
points within each session (skipping Session 1, the orientation session),
and all 7 essay questions in one "further practice" checkpoint at the end.

English-only: every bank entry's q/o/why is a [en, vi] pair; this podcast is
English-only, so we take element [0] of each and never touch element [1].
Question content, id, correct-answer index, and option order are never
altered.

Verifies, by script (not by eye): the checkpoints together contain EXACTLY
the 47 MCQ + 7 essay questions tagged lec=="L1" in data/bank.json, no
question missing, no question duplicated. Prints "ALL CHECKS PASSED" only
when this holds.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent  # podcast-build/part-01/
REPO = ROOT.parent.parent  # RSA-Meteorological-Aspects/
BANK_PATH = REPO / "data" / "bank.json"
TIMING_DIR = REPO / "podcast" / "timing"
QUIZ_URL = "../../quiz.html"  # relative to podcast/index.html; verify during later site-integration step

# MCQ assignment per session (slide-content order within each session),
# derived from each question's own "topic" tag and "src" slide-page number
# -- see podcast-build/part-01/outline.md for the derivation.
SESSION_MCQ_IDS = {
    2: ["h01", "h02", "h03", "h04", "h05", "h06", "h07", "h08"],            # 8
    3: ["o01", "o02", "o03", "o04", "o05", "o06", "o07", "b01", "b02"],     # 9
    4: ["m01", "m02", "m03", "m04", "m05", "m06", "m07", "m08", "m09", "m10"],  # 10
    5: ["s01", "s02", "s03", "s04", "s05", "s06", "s07", "s15", "s16", "s17",
        "s08", "s09", "s10", "s11", "s12"],                                 # 15
    6: ["s13", "s14", "s18", "s19", "s20"],                                 # 5
}
# Batch sizes (3-4 each) within each session, in order, summing to the counts above.
SESSION_BATCH_SIZES = {
    2: [4, 4],
    3: [3, 3, 3],
    4: [4, 3, 3],
    5: [4, 4, 4, 3],
    6: [3, 2],
}

ESSAY_IDS = ["e01", "e02", "e03", "e04", "e05", "e06", "e07"]  # all 7, one end-of-part checkpoint


def load_bank():
    with open(BANK_PATH) as f:
        return json.load(f)


def mcq_en(q):
    return {
        "source": "L1",
        "id": q["id"],
        "q": q["q"][0],
        "opts": [o[0] for o in q["o"]],
        "correct": q["c"],
        "explain": q["why"][0],
    }


def essay_en(q):
    return {
        "source": "L1",
        "id": q["id"],
        "q": q["q"][0],
        "answer_outline": q["model"][0],
    }


def main():
    bank = load_bank()
    mcq_l1 = {q["id"]: q for q in bank["mcq"] if q.get("lec") == "L1"}
    essay_l1 = {q["id"]: q for q in bank["essay"] if q.get("lec") == "L1"}
    assert len(mcq_l1) == 47, f"expected 47 MCQ, got {len(mcq_l1)}"
    assert len(essay_l1) == 7, f"expected 7 essay, got {len(essay_l1)}"

    with open(TIMING_DIR / "sessions-part-01.json") as f:
        sessions = json.load(f)["sessions"]
    with open(TIMING_DIR / "part-01.json") as f:
        total_dur = json.load(f)["audio_duration_sec"]

    # session index (0-based list position) -> (t_start, t_end)
    sess_bounds = {}
    for i, s in enumerate(sessions):
        t_start = s["t"]
        t_end = sessions[i + 1]["t"] if i + 1 < len(sessions) else total_dur
        sess_bounds[i + 1] = (t_start, t_end)  # session numbers are 1-based

    checkpoints = []
    used_mcq_keys = []
    for sess_num, ids in SESSION_MCQ_IDS.items():
        sizes = SESSION_BATCH_SIZES[sess_num]
        assert sum(sizes) == len(ids), f"session {sess_num}: batch sizes {sizes} != {len(ids)} ids"
        t_start, t_end = sess_bounds[sess_num]
        span = t_end - t_start
        n_batches = len(sizes)
        pos = 0
        for bi, size in enumerate(sizes):
            batch_ids = ids[pos:pos + size]
            pos += size
            # Spread batches evenly through the session's own time span, avoiding t=0 collisions.
            frac = (bi + 1) / (n_batches + 1)
            t = t_start + span * frac
            batch_qs = [mcq_en(mcq_l1[qid]) for qid in batch_ids]
            used_mcq_keys.extend(batch_ids)
            checkpoints.append({
                "t": round(t, 2),
                "label": f"Quiz check — {len(batch_qs)} question(s) from Session {sess_num}",
                "url": QUIZ_URL,
                "questions": batch_qs,
            })

    # Essay: one "further practice" checkpoint at the very end of the part.
    last_t = total_dur - 5.0
    essay_qs = [essay_en(essay_l1[qid]) for qid in ESSAY_IDS]
    checkpoints.append({
        "t": round(max(last_t, 0.0), 2),
        "label": f"Further practice — {len(essay_qs)} essay question(s)",
        "url": QUIZ_URL,
        "essay_questions": essay_qs,
    })

    checkpoints.sort(key=lambda c: c["t"])
    out_path = TIMING_DIR / "checkpoints-part-01.json"
    out_path.write_text(json.dumps({"part": "01", "checkpoints": checkpoints}, ensure_ascii=False, indent=2))
    n_mcq_checkpoints = len([c for c in checkpoints if "questions" in c])
    print(f"part-01: {len(used_mcq_keys)} mcq in {n_mcq_checkpoints} checkpoints, {len(essay_qs)} essay -> {out_path}")

    # --- Coverage verification ---
    print("\n--- COVERAGE CHECK ---")
    print(f"MCQ available: {len(mcq_l1)}, assigned: {len(used_mcq_keys)}, match: {len(mcq_l1) == len(used_mcq_keys)}")
    print(f"Essay available: {len(essay_l1)}, assigned: {len(essay_qs)}, match: {len(essay_l1) == len(essay_qs)}")
    if len(mcq_l1) != len(used_mcq_keys) or len(essay_l1) != len(essay_qs):
        raise SystemExit("COVERAGE MISMATCH -- fix SESSION_MCQ_IDS before trusting output")

    # Every id assigned must actually exist in the L1 bank, and vice versa (no missing, no invented).
    assigned_mcq_set = set(used_mcq_keys)
    if assigned_mcq_set != set(mcq_l1.keys()):
        missing = set(mcq_l1.keys()) - assigned_mcq_set
        extra = assigned_mcq_set - set(mcq_l1.keys())
        raise SystemExit(f"MCQ SET MISMATCH -- missing={missing} extra={extra}")

    # --- Duplicate check ---
    if len(used_mcq_keys) != len(set(used_mcq_keys)):
        seen, dupes = set(), []
        for k in used_mcq_keys:
            if k in seen:
                dupes.append(k)
            seen.add(k)
        raise SystemExit(f"DUPLICATE MCQ FOUND: {dupes}")

    essay_assigned = [q["id"] for cp in checkpoints for q in cp.get("essay_questions", [])]
    if set(essay_assigned) != set(essay_l1.keys()) or len(essay_assigned) != len(set(essay_assigned)):
        raise SystemExit(f"ESSAY SET MISMATCH -- assigned={essay_assigned} available={sorted(essay_l1.keys())}")

    print(f"Unique MCQ placed: {len(assigned_mcq_set)}, duplicates found: 0")
    print(f"Unique essay placed: {len(set(essay_assigned))}, duplicates found: 0")
    print("ALL CHECKS PASSED — full coverage, zero duplicates.")


if __name__ == "__main__":
    main()
