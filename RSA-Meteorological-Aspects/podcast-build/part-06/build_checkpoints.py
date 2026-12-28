#!/usr/bin/env python3
"""Build podcast/timing/checkpoints-part-06.json from data/bank.json's
lec=="L6" questions (33 mcq + 3 essay), placed at Session boundaries
(skipping Session 1, per spec) using the real sessions-part-06.json /
part-06.json timing already computed by build_timing.py.

Verifies EXACT coverage: every lec=="L6" mcq/essay question is used exactly
once, nothing invented, nothing duplicated -- prints "ALL CHECKS PASSED"
only when that is true (see references/pitfalls.md #8).
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SITE_ROOT = ROOT.parent.parent
TIMING_DIR = SITE_ROOT / "podcast" / "timing"
BANK_PATH = SITE_ROOT / "data" / "bank.json"

SESSION1_TOPICS = {"intro", "planck", "beer-lambert", "optical-depth", "exercise1"}
SESSION2_TOPICS = {"schwarzschild", "exercise2", "channels", "emission", "exercise3"}
SESSION3_TOPICS = {"weighting-function", "amsu", "microwave-abs"}
SESSION4_TOPICS = {"forward-inverse", "optimal-estimation"}

LECTURE_URL = "https://tatcataittn.github.io/for-ttn-USTH/RSA-Meteorological-Aspects/lectures/L6.html"


def batches(seq, sizes):
    """Split seq into consecutive batches of the given sizes (must sum to len(seq))."""
    assert sum(sizes) == len(seq), f"sizes {sizes} do not sum to {len(seq)}"
    out, i = [], 0
    for sz in sizes:
        out.append(seq[i:i + sz])
        i += sz
    return out


def mcq_to_checkpoint_question(q):
    return {
        "source": "bank.json",
        "id": q["id"],
        "q": q["q"][0],
        "opts": [o[0] for o in q["o"]],
        "correct": q["c"],
        "explain": q["why"][0],
    }


def essay_to_checkpoint_question(q):
    return {
        "source": "bank.json",
        "id": q["id"],
        "q": q["q"][0],
        "answer_outline": q["model"][0],
    }


def main():
    bank = json.loads(BANK_PATH.read_text(encoding="utf-8"))
    mcq_l6 = [q for q in bank["mcq"] if q.get("lec") == "L6"]
    essay_l6 = [q for q in bank["essay"] if q.get("lec") == "L6"]
    assert len(mcq_l6) == 33, f"expected 33 L6 mcq, found {len(mcq_l6)}"
    assert len(essay_l6) == 3, f"expected 3 L6 essay, found {len(essay_l6)}"

    pool1 = [q for q in mcq_l6 if q["topic"] in SESSION1_TOPICS]
    pool2 = [q for q in mcq_l6 if q["topic"] in SESSION2_TOPICS]
    pool3 = [q for q in mcq_l6 if q["topic"] in SESSION3_TOPICS]
    pool4 = [q for q in mcq_l6 if q["topic"] in SESSION4_TOPICS]
    assert len(pool1) + len(pool2) + len(pool3) + len(pool4) == 33

    with open(TIMING_DIR / "sessions-part-06.json") as f:
        sessions = json.load(f)["sessions"]
    with open(TIMING_DIR / "part-06.json") as f:
        audio_duration = json.load(f)["audio_duration_sec"]
    s1_t, s2_t, s3_t, s4_t = (s["t"] for s in sessions)

    checkpoints = []

    # --- Session 1's own 11 questions roll over to just after Session 2 begins
    # (checkpoints skip Session 1 itself, per spec) ---
    for i, batch in enumerate(batches(pool1, [4, 4, 3])):
        checkpoints.append({
            "t": round(s2_t + 8.0 + i * 15.0, 2),
            "label": f"Quiz check — Session 1 recap, {len(batch)} question(s)",
            "url": LECTURE_URL,
            "questions": [mcq_to_checkpoint_question(q) for q in batch],
        })

    # --- Session 2's own 13 questions, spread through Session 2's own content ---
    s2_times = [1700.0, 1970.0, 2410.0, 2670.0]
    for t, batch in zip(s2_times, batches(pool2, [4, 3, 3, 3])):
        checkpoints.append({
            "t": round(t, 2),
            "label": f"Quiz check — {len(batch)} question(s)",
            "url": LECTURE_URL,
            "questions": [mcq_to_checkpoint_question(q) for q in batch],
        })

    # --- Session 3's own 5 questions ---
    s3_times = [3350.0, 3670.0]
    for t, batch in zip(s3_times, batches(pool3, [3, 2])):
        checkpoints.append({
            "t": round(t, 2),
            "label": f"Quiz check — {len(batch)} question(s)",
            "url": LECTURE_URL,
            "questions": [mcq_to_checkpoint_question(q) for q in batch],
        })

    # --- Session 4's own 4 questions ---
    for t, batch in zip([4180.0], batches(pool4, [4])):
        checkpoints.append({
            "t": round(t, 2),
            "label": f"Quiz check — {len(batch)} question(s)",
            "url": LECTURE_URL,
            "questions": [mcq_to_checkpoint_question(q) for q in batch],
        })

    # --- essay bonus block at the very end ---
    checkpoints.append({
        "t": round(audio_duration - 10.0, 2),
        "label": f"Further practice — {len(essay_l6)} essay question(s)",
        "url": LECTURE_URL,
        "essay_questions": [essay_to_checkpoint_question(q) for q in essay_l6],
    })

    checkpoints.sort(key=lambda c: c["t"])
    out_path = TIMING_DIR / "checkpoints-part-06.json"
    with open(out_path, "w") as f:
        json.dump({"part": "06", "checkpoints": checkpoints}, f, ensure_ascii=False, indent=2)
    n_mcq_batches = len([c for c in checkpoints if "questions" in c])
    print(f"checkpoints-part-06.json: {n_mcq_batches} mcq checkpoints, 1 essay checkpoint -> {out_path}")

    # --- coverage verification ---
    used_mcq_keys = []
    used_essay_keys = []
    for cp in checkpoints:
        for q in cp.get("questions", []):
            used_mcq_keys.append(q["id"])
        for q in cp.get("essay_questions", []):
            used_essay_keys.append(q["id"])

    all_mcq_ids = {q["id"] for q in mcq_l6}
    all_essay_ids = {q["id"] for q in essay_l6}

    print(f"MCQ available: {len(mcq_l6)}, assigned: {len(used_mcq_keys)}")
    print(f"Essay available: {len(essay_l6)}, assigned: {len(used_essay_keys)}")
    if len(used_mcq_keys) != len(mcq_l6) or set(used_mcq_keys) != all_mcq_ids:
        missing = all_mcq_ids - set(used_mcq_keys)
        extra = set(used_mcq_keys) - all_mcq_ids
        raise SystemExit(f"MCQ COVERAGE MISMATCH: missing={missing} extra={extra} dup_count={len(used_mcq_keys)-len(set(used_mcq_keys))}")
    if len(used_essay_keys) != len(essay_l6) or set(used_essay_keys) != all_essay_ids:
        raise SystemExit("ESSAY COVERAGE MISMATCH")
    if len(set(used_mcq_keys)) != len(used_mcq_keys):
        raise SystemExit("DUPLICATE MCQ IDS FOUND")
    if len(set(used_essay_keys)) != len(used_essay_keys):
        raise SystemExit("DUPLICATE ESSAY IDS FOUND")

    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
