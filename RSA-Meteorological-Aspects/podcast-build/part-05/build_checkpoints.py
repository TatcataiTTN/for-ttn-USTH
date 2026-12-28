#!/usr/bin/env python3
"""Build podcast/timing/checkpoints-part-05.json: distribute the 31 MCQ + 3 essay questions
tagged "lec":"L5" in data/bank.json into checkpoint batches placed at session boundaries of
part-05's own sessions-part-05.json (written by render_tts.py).

Verifies exact coverage: every L5 MCQ and essay question used exactly once, none invented,
none missing, none duplicated. Prints "ALL CHECKS PASSED" only when every check holds.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent            # podcast-build/part-05/
REPO = ROOT.parent.parent                          # RSA-Meteorological-Aspects/
BANK_PATH = REPO / "data" / "bank.json"
TIMING_DIR = REPO / "podcast" / "timing"

EXERCISE_URL = "https://tatcataittn.github.io/for-ttn-USTH/RSA-Meteorological-Aspects/lectures/L5.html"

# Ordered batches of MCQ ids, grouped to land just after a session start (skip the very
# first session; essay bonus goes at the very end). Must union to exactly the 31 ids in
# data/bank.json tagged lec=L5, with no id repeated.
BATCHES = [
    (1, 8.0,  ["g01", "g02", "g03", "g04"]),   # Session 1, early (basics x2, formation x2)
    (1, None, ["g05", "g06", "g07", "g08"]),   # Session 1, late  (formation x1, structure x3) -- placed near session 1 end via offset below
    (2, 8.0,  ["g09", "g10", "g11", "g12"]),   # Session 2, early (structure x1, physics x3)
    (2, None, ["g13", "g14", "g15"]),          # Session 2, mid/late (physics x2, eye-sounding x1)
    (3, 8.0,  ["g16", "g17", "g18", "g19"]),   # Session 3, early (monitoring x4)
    (3, None, ["g20"]),                        # Session 3, late (monitoring x1)
    (4, 8.0,  ["g21", "g22", "g23", "g24"]),   # Session 4, early (dvorak x4)
    (4, None, ["g25", "g26", "g27", "g28"]),   # Session 4, mid (dvorak x1, enhancement x3)
    (4, None, ["g29", "g30", "g31"]),          # Session 4, late (enhancement x1, practice5 x2)
]
ESSAY_IDS = ["gg01", "gg02", "gg03"]


def main():
    bank = json.loads(BANK_PATH.read_text(encoding="utf-8"))
    mcq_by_id = {q["id"]: q for q in bank["mcq"] if q.get("lec") == "L5"}
    essay_by_id = {q["id"]: q for q in bank["essay"] if q.get("lec") == "L5"}
    print(f"Bank L5: {len(mcq_by_id)} MCQ, {len(essay_by_id)} essay")

    sessions = json.loads((TIMING_DIR / "sessions-part-05.json").read_text(encoding="utf-8"))["sessions"]
    if len(sessions) != 5:
        raise SystemExit(f"expected 5 sessions, found {len(sessions)}")
    # sessions sorted by t ascending; index 0..4 correspond to Session 1..5
    session_start = {i + 1: s["t"] for i, s in enumerate(sessions)}
    session_end = {}
    for i in range(5):
        session_end[i + 1] = sessions[i + 1]["t"] if i + 1 < 5 else None

    checkpoints = []
    used_mcq_ids = []
    # track how many batches already placed in this session, to space "late" ones out
    late_counter = {}
    for sess_num, offset, ids in BATCHES:
        if offset is not None:
            t = session_start[sess_num] + offset
        else:
            late_counter[sess_num] = late_counter.get(sess_num, 0) + 1
            start = session_start[sess_num]
            end = session_end[sess_num]
            span = (end - start) if end else 400.0  # generous fallback for the final session
            # place "late" batches at increasing fractions of the session's span
            frac = 0.35 * late_counter[sess_num] + 0.25
            t = start + min(span * frac, span - 10.0 if span > 20 else span * 0.9)

        batch_questions = []
        for qid in ids:
            if qid not in mcq_by_id:
                raise SystemExit(f"MCQ id {qid} not found in bank (or not lec L5)")
            q = mcq_by_id[qid]
            batch_questions.append({
                "source": "L5",
                "id": qid,
                "q": q["q"][0],
                "opts": [o[0] for o in q["o"]],
                "correct": q["c"],
                "explain": q["why"][0],
            })
            used_mcq_ids.append(qid)
        checkpoints.append({
            "t": round(t, 2),
            "label": f"Quiz check \u2014 {len(batch_questions)} question(s) on Tropical Cyclones (Session {sess_num})",
            "url": EXERCISE_URL,
            "questions": batch_questions,
        })

    # Essay bonus block at the very end of the part.
    last_t = sessions[-1]["t"] + 60.0
    essay_questions = []
    for qid in ESSAY_IDS:
        if qid not in essay_by_id:
            raise SystemExit(f"essay id {qid} not found in bank (or not lec L5)")
        q = essay_by_id[qid]
        essay_questions.append({
            "source": "L5",
            "id": qid,
            "q": q["q"][0],
            "answer_outline": q["why"][0] if "why" in q else "",
        })
    checkpoints.append({
        "t": round(last_t, 2),
        "label": f"Further practice \u2014 {len(essay_questions)} essay question(s)",
        "url": EXERCISE_URL,
        "essay_questions": essay_questions,
    })

    checkpoints.sort(key=lambda c: c["t"])
    out_path = TIMING_DIR / "checkpoints-part-05.json"
    with open(out_path, "w") as f:
        json.dump({"part": "05", "checkpoints": checkpoints}, f, ensure_ascii=False, indent=2)
    print(f"Wrote {len(checkpoints)} checkpoint blocks -> {out_path}")

    # --- Coverage verification ---
    print("\n--- COVERAGE CHECK ---")
    expected_mcq = set(mcq_by_id.keys())
    got_mcq = set(used_mcq_ids)
    print(f"MCQ available: {len(expected_mcq)}, assigned: {len(used_mcq_ids)} (unique: {len(got_mcq)})")
    missing_mcq = expected_mcq - got_mcq
    extra_mcq = got_mcq - expected_mcq
    dup_mcq = [i for i in used_mcq_ids if used_mcq_ids.count(i) > 1]
    if missing_mcq:
        raise SystemExit(f"MISSING MCQ: {sorted(missing_mcq)}")
    if extra_mcq:
        raise SystemExit(f"UNEXPECTED/INVENTED MCQ ids: {sorted(extra_mcq)}")
    if dup_mcq:
        raise SystemExit(f"DUPLICATE MCQ ids: {sorted(set(dup_mcq))}")
    if len(used_mcq_ids) != 31:
        raise SystemExit(f"Expected exactly 31 MCQ assigned, got {len(used_mcq_ids)}")

    expected_essay = set(essay_by_id.keys())
    got_essay = set(ESSAY_IDS)
    if expected_essay != got_essay:
        raise SystemExit(f"ESSAY MISMATCH: expected {sorted(expected_essay)}, got {sorted(got_essay)}")
    if len(ESSAY_IDS) != 3:
        raise SystemExit(f"Expected exactly 3 essay assigned, got {len(ESSAY_IDS)}")

    print(f"Essay available: {len(expected_essay)}, assigned: {len(got_essay)}, match: True")
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
