# Part 01 outline — RSA Lecture 1 (History, Orbits, Humidity, Soundings)

Source: `build/lec1_data.py` (57 slides), quiz bank `data/bank.json` filtered to `"lec":"L1"`
(47 MCQ + 7 essay, confirmed by script).

All 57 slides are covered, contiguous, no gaps:

| # | Session title | Slides | Topic tag(s) | Target length |
|---|---|---|---|---|
| 1 | Orientation — Course Overview | 1-3 | (intro, no quiz topic) | ~4-6 min |
| 2 | History of Satellite Meteorology, 1959-1977 | 4-12 | history (+bands h05,h06) | ~30-40 min |
| 3 | Orbit Types and the Growing Role of Satellite Data | 13-19 | orbits (+bands b01,b02) | ~25-35 min |
| 4 | Atmospheric Humidity | 20-30 | humidity | ~45-60 min |
| 5 | Reading the Skew-T: Soundings, Stability, CAPE/CIN | 31-50 | soundings (part 1) | ~70-95 min |
| 6 | Real Soundings in Practice: Case Studies & Python | 51-57 | soundings (part 2) | ~35-50 min |

Checkpoint placement: Session 1 is orientation, skipped for quizzes. Sessions 2-6 each get one
or more MCQ-checkpoint batches of 3-4 questions (one exception: Session 6's small remainder of 5
MCQ is kept as a single batch), spread across that session's real running time. All 7 essay
questions are collected into one "further practice" checkpoint at the very end of the part.

MCQ assignment by session (verified by `podcast-build/part-01/build_checkpoints.py`, must equal
47 total, 0 duplicates, 0 missing against `data/bank.json` lec=="L1"):
- Session 2 (History): h01,h02,h03,h04,h07,h08 (topic=history) + h05,h06 (topic=bands, sourced
  from slides 8 and 11, inside the history narrative) = 8 MCQ.
- Session 3 (Orbits): o01-o07 (topic=orbits) + b01,b02 (topic=bands, sourced from slide 18) = 9 MCQ.
- Session 4 (Humidity): m01-m10 (topic=humidity) = 10 MCQ.
- Session 5 (Soundings, slides 31-50): s01,s02,s03,s04,s05,s06,s07,s15,s16,s17 (src pages ≤40)
  + s08,s09,s10,s11,s12 (src pages 42-49) = 15 MCQ.
- Session 6 (Soundings, slides 51-57): s13,s14,s18,s19,s20 (src pages 52-56) = 5 MCQ.
- Total: 8+9+10+15+5 = 47. Matches bank exactly.

Essay (all 7, one end-of-part checkpoint, no split): e01 (history), e02 (orbits), e03 (humidity),
e04 (soundings), e05 (bands), e06 (soundings), e07 (soundings).

Narration source: every slide's `en` field in `lec1_data.py` is expanded into spoken-lecturer
prose (define terms before use, restate numbers, keep every verified numeric result from the
source file verbatim — never invent new numbers). Every lecturer "Q:"/exercise in the source is
narrated in full with its worked solution.
