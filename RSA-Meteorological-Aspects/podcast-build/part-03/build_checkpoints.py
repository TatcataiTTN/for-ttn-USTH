#!/usr/bin/env python3
"""Build podcast/timing/checkpoints-part-03.json from data/bank.json's L3 questions (25 MCQ +
3 essay), placed at the session boundaries recorded in podcast/timing/sessions-part-03.json,
per the plan in podcast-build/part-03/outline.md. Verifies exact coverage: every L3 MCQ/essay
question used exactly once, none invented, none dropped -- prints "ALL CHECKS PASSED" only if
every check holds.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SITE_ROOT = ROOT.parent.parent
BANK_PATH = SITE_ROOT / "data" / "bank.json"
TIMING_DIR = SITE_ROOT / "podcast" / "timing"

EXERCISE_URL = "https://tatcataittn.github.io/for-ttn-USTH/RSA-Meteorological-Aspects/practice/"

# checkpoint plan: (session_index_0based_for_t_anchor, seconds_into_that_session, [mcq ids], topic_label)
MCQ_PLAN = [
    (1, 8.0, ["e01", "e02", "e03", "e04"], "radiometric resolution (Session 1)"),
    (2, 8.0, ["e05", "e06", "e07", "e08"], "linear stretch & piecewise stretch (Session 2)"),
    (2, 400.0, ["e09", "e10", "e11", "e12"], "gamma & histogram equalization (Session 2)"),
    (3, 8.0, ["e13", "e14", "e15"], "the ZA curve & BD breakpoint table (Session 3)"),
    (3, 300.0, ["e16", "e17"], "the MB curve & 3-curve comparison (Session 3)"),
    (4, 8.0, ["e18", "e19", "e20"], "color composites & band math (Session 4)"),
    (4, 1300.0, ["e21", "e22", "e23", "e24", "e25"], "spatial filters & Python practice (Session 5)"),
]
ESSAY_IDS = ["ee01", "ee02", "ee03"]  # @ end of podcast, "further practice"


def main():
    with open(BANK_PATH) as f:
        bank = json.load(f)
    mcq_by_id = {q["id"]: q for q in bank["mcq"] if q.get("lec") == "L3"}
    essay_by_id = {q["id"]: q for q in bank["essay"] if q.get("lec") == "L3"}

    with open(TIMING_DIR / "sessions-part-03.json") as f:
        sessions = json.load(f)["sessions"]
    with open(TIMING_DIR / "part-03.json") as f:
        total_sec = json.load(f)["audio_duration_sec"]

    used_mcq_ids = []
    checkpoints = []
    for sess_idx, delay, ids, topic_label in MCQ_PLAN:
        t = sessions[sess_idx]["t"] + delay
        questions = []
        for qid in ids:
            q = mcq_by_id[qid]
            used_mcq_ids.append(qid)
            questions.append({
                "source": "L3", "id": qid,
                "q": q["q"][0], "opts": [o[0] for o in q["o"]],
                "correct": q["c"], "explain": q["why"][0],
            })
        checkpoints.append({
            "t": round(t, 2),
            "label": f"Quiz check — {len(ids)} question(s) on {topic_label}",
            "url": EXERCISE_URL,
            "questions": questions,
        })

    used_essay_ids = []
    essay_questions = []
    for qid in ESSAY_IDS:
        q = essay_by_id[qid]
        used_essay_ids.append(qid)
        essay_questions.append({
            "source": "L3", "id": qid,
            "q": q["q"][0], "answer_outline": q["model"][0],
        })
    checkpoints.append({
        "t": round(total_sec - 30.0, 2),
        "label": f"Further practice — {len(essay_questions)} essay question(s)",
        "url": EXERCISE_URL,
        "essay_questions": essay_questions,
    })

    checkpoints.sort(key=lambda c: c["t"])
    out_path = TIMING_DIR / "checkpoints-part-03.json"
    with open(out_path, "w") as f:
        json.dump({"part": "03", "checkpoints": checkpoints}, f, ensure_ascii=False, indent=2)
    print(f"checkpoints-part-03.json: {len(used_mcq_ids)} mcq across "
          f"{len([c for c in checkpoints if 'questions' in c])} checkpoints, "
          f"{len(used_essay_ids)} essay -> {out_path}")

    # ---- Coverage verification ----
    all_l3_mcq_ids = set(mcq_by_id.keys())
    all_l3_essay_ids = set(essay_by_id.keys())
    print("\n--- COVERAGE CHECK ---")
    print(f"MCQ available (lec=L3): {len(all_l3_mcq_ids)}, assigned: {len(used_mcq_ids)}")
    print(f"Essay available (lec=L3): {len(all_l3_essay_ids)}, assigned: {len(used_essay_ids)}")

    if len(all_l3_mcq_ids) != 25 or len(all_l3_essay_ids) != 3:
        raise SystemExit(f"UNEXPECTED BANK SIZE: expected 25 mcq + 3 essay for L3, "
                          f"found {len(all_l3_mcq_ids)} mcq + {len(all_l3_essay_ids)} essay")

    if set(used_mcq_ids) != all_l3_mcq_ids:
        missing = all_l3_mcq_ids - set(used_mcq_ids)
        extra = set(used_mcq_ids) - all_l3_mcq_ids
        raise SystemExit(f"MCQ COVERAGE MISMATCH -- missing: {missing}, invented/extra: {extra}")

    if set(used_essay_ids) != all_l3_essay_ids:
        missing = all_l3_essay_ids - set(used_essay_ids)
        extra = set(used_essay_ids) - all_l3_essay_ids
        raise SystemExit(f"ESSAY COVERAGE MISMATCH -- missing: {missing}, invented/extra: {extra}")

    # ---- Duplicate check ----
    dupes_mcq = [x for x in used_mcq_ids if used_mcq_ids.count(x) > 1]
    dupes_essay = [x for x in used_essay_ids if used_essay_ids.count(x) > 1]
    if dupes_mcq or dupes_essay:
        raise SystemExit(f"DUPLICATES FOUND: mcq={set(dupes_mcq)} essay={set(dupes_essay)}")

    print(f"Unique MCQ placed: {len(set(used_mcq_ids))} (expected 25), "
          f"unique essay placed: {len(set(used_essay_ids))} (expected 3), duplicates: 0")
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
