#!/usr/bin/env python3
"""Build podcast/timing/checkpoints-part-02.json from data/bank.json's L2 questions (English
first element of each q/o/why pair), and verify exact coverage: every L2 MCQ + essay question
used exactly once, none invented, none dropped. Run AFTER sessions-part-02.json exists (needs
real session start times to place checkpoints at session boundaries).

Checkpoint plan (see podcast-build/part-02/outline.md):
- Skip Session 1 (per spec: "skip the first Session").
- Session 2 boundary: 3 batches of 3 reviewing Session 1's clouds MCQ (c01-c09).
- Session 3 boundary: 3 batches (4,3,3) reviewing VIS/Albedo/IR/Planck MCQ (v01-v05,i01-i05).
- Session 4 boundary: 3 batches of 3 reviewing WV/NIR MCQ (w01-w06,n01-n03).
- End of Session 4: one "further practice" essay block (ce01, ce02, ce03).
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent  # RSA-Meteorological-Aspects
BANK_PATH = ROOT / "data" / "bank.json"
TIMING_DIR = ROOT / "podcast" / "timing"
PART = "02"

EXERCISE_URL = "https://tatcataittn.github.io/for-ttn-USTH/RSA-Meteorological-Aspects/lectures/L2.html"

BATCH_IDS = [
    ["c01", "c02", "c03"],
    ["c04", "c05", "c06"],
    ["c07", "c08", "c09"],
    ["v01", "v02", "v03", "v04"],
    ["v05", "i01", "i02"],
    ["i03", "i04", "i05"],
    ["w01", "w02", "w03"],
    ["w04", "w05", "w06"],
    ["n01", "n02", "n03"],
]
ESSAY_IDS = ["ce01", "ce02", "ce03"]

# Which session-start index (0-based into sessions list) each batch should be placed a few
# seconds after. sessions-part-02.json has 4 entries: Session 1,2,3,4 (0-indexed 0..3).
BATCH_SESSION_IDX = [1, 1, 1, 2, 2, 2, 3, 3, 3]
BATCH_OFFSET_SEC = [8.0, 60.0, 120.0, 8.0, 70.0, 140.0, 8.0, 60.0, 110.0]


def main():
    bank = json.loads(BANK_PATH.read_text())
    mcq_by_id = {q["id"]: q for q in bank["mcq"] if q.get("lec") == "L2"}
    essay_by_id = {q["id"]: q for q in bank["essay"] if q.get("lec") == "L2"}

    total_mcq_available = len(mcq_by_id)
    total_essay_available = len(essay_by_id)

    with open(TIMING_DIR / f"sessions-part-{PART}.json") as f:
        sessions = json.load(f)["sessions"]
    assert len(sessions) == 4, f"expected 4 sessions, got {len(sessions)}"

    with open(TIMING_DIR / f"part-{PART}.json") as f:
        audio_duration_sec = json.load(f)["audio_duration_sec"]

    checkpoints = []
    used_mcq = []
    for batch_ids, sess_idx, offset in zip(BATCH_IDS, BATCH_SESSION_IDX, BATCH_OFFSET_SEC):
        t = sessions[sess_idx]["t"] + offset
        batch_qs = []
        for qid in batch_ids:
            q = mcq_by_id[qid]
            used_mcq.append(qid)
            batch_qs.append({
                "source": "L2", "id": qid,
                "q": q["q"][0],
                "opts": [o[0] for o in q["o"]],
                "correct": q["c"],
                "explain": q["why"][0],
            })
        checkpoints.append({
            "t": round(t, 2),
            "label": f"Quiz check — {len(batch_qs)} question(s) from Lecture 2",
            "url": EXERCISE_URL,
            "questions": batch_qs,
        })

    used_essay = []
    essay_qs = []
    # Place the essay block near the very end of the audio, safely after the last MCQ
    # batch's own timestamp (sessions[-1]["t"] + max(BATCH_OFFSET_SEC) for session 3).
    last_mcq_t = max(
        sessions[sess_idx]["t"] + offset
        for sess_idx, offset in zip(BATCH_SESSION_IDX, BATCH_OFFSET_SEC)
    )
    last_t = max(last_mcq_t + 30.0, audio_duration_sec - 90.0)
    assert last_t < audio_duration_sec, "essay checkpoint must land before audio ends"
    for qid in ESSAY_IDS:
        q = essay_by_id[qid]
        used_essay.append(qid)
        essay_qs.append({
            "source": "L2", "id": qid,
            "q": q["q"][0],
            "answer_outline": q["model"][0],
        })
    checkpoints.append({
        "t": round(last_t, 2),
        "label": f"Further practice — {len(essay_qs)} essay question(s)",
        "url": EXERCISE_URL,
        "essay_questions": essay_qs,
    })

    checkpoints.sort(key=lambda c: c["t"])
    out_path = TIMING_DIR / f"checkpoints-part-{PART}.json"
    with open(out_path, "w") as f:
        json.dump({"part": PART, "checkpoints": checkpoints}, f, ensure_ascii=False, indent=2)
    print(f"part-{PART}: {len(used_mcq)} mcq in "
          f"{len([c for c in checkpoints if 'questions' in c])} checkpoints, "
          f"{len(used_essay)} essay -> {out_path}")

    # --- Coverage verification ---
    print("\n--- COVERAGE CHECK ---")
    print(f"MCQ available: {total_mcq_available}, assigned: {len(used_mcq)}, "
          f"match: {total_mcq_available == len(used_mcq)}")
    print(f"Essay available: {total_essay_available}, assigned: {len(used_essay)}, "
          f"match: {total_essay_available == len(used_essay)}")
    if total_mcq_available != len(used_mcq) or total_essay_available != len(used_essay):
        raise SystemExit("COVERAGE MISMATCH")

    missing_mcq = set(mcq_by_id) - set(used_mcq)
    missing_essay = set(essay_by_id) - set(used_essay)
    if missing_mcq or missing_essay:
        raise SystemExit(f"MISSING: mcq={missing_mcq} essay={missing_essay}")

    dupes_mcq = [x for x in used_mcq if used_mcq.count(x) > 1]
    dupes_essay = [x for x in used_essay if used_essay.count(x) > 1]
    print(f"Unique MCQ placed: {len(set(used_mcq))}, duplicates: {sorted(set(dupes_mcq))}")
    print(f"Unique essay placed: {len(set(used_essay))}, duplicates: {sorted(set(dupes_essay))}")
    if dupes_mcq or dupes_essay:
        raise SystemExit(f"DUPLICATES FOUND: mcq={dupes_mcq} essay={dupes_essay}")

    print(f"ALL CHECKS PASSED — exactly {total_mcq_available} MCQ + {total_essay_available} "
          f"essay, full coverage, zero duplicates.")


if __name__ == "__main__":
    main()
