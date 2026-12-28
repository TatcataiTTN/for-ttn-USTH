# Part 05 — RSA Lecture 5: Tropical Cyclones

Source: `build/lec5_data.py` (`SLIDES`, 51 slides, English `en` field). Images: `lectures/img/L5/001.webp`..`051.webp`.
Quiz bank: `data/bank.json`, `"lec":"L5"` → 31 MCQ (ids g01-g31) + 3 essay (ids gg01-gg03).
Verified numbers source: `data/verify/verify_lecture5.py`.

## Sessions (slide order of first appearance; topic tags from bank.json)

### Session 1 — TC Basics, Formation & Structure (slides 1-12)
Topics: `basics`, `formation`, `structure` (first half). Target ~40 min.
- Cover/outline (1-2), Haiyan teaser + open Dvorak-flavor question (3), TC definition/typhoon vs hurricane (4),
  6 formation factors (5), NH/SH annual cycle (6), equator question (7), Coriolis persistence answer (8),
  eye/eyewall/cloud-shield/spiral-band structure (9), pressure+wind trace across an eye (10),
  primary+secondary circulation (11), 3 wind components (12).

### Session 2 — TC Dynamics: Spin-up, Gradient Wind, Warm Core (slides 13-20)
Topics: `physics`, `structure` (second half), `eye-sounding`. Target ~48 min.
- Angular-momentum spin-up exercise, verified v≈27.44 m/s (13), gradient-wind balance exercise,
  verified Δp=944.2 Pa/9.44 hPa (14), inflow/outflow 3-layer schematic (15), warm core +1 to +11°C (16),
  hypsometric-thickness exercise, verified +152.3 m (17), real Hurricane Hugo eye dropsonde Q&A (18),
  TC asymmetries/Willoughby 1988 radar (19), worst-destruction quadrant question (20).

### Session 3 — Remote-Sensing Monitoring History (slides 21-32)
Topics: `monitoring`. Target ~38 min.
- RS applications in TC work (21), century of observing platforms timeline (22), best-track data /
  Chanchu example (23), track-forecasting progress 1954→today (24), intensity-forecasting stagnation (25),
  Digital Typhoon / Haiyan intro (26), Haiyan 5-channel comparison (27), BD vs NHC enhanced (28),
  eye vs no-eye tracking + parallax (29), 3.9 µm reveals hidden center, Tropical Storm Lee (30),
  Katrina 4-sensor multi-spectral view (31), why intensity forecasting is the harder problem (32).

### Session 4 — The Dvorak Technique & Enhancement Curves (slides 33-49)
Topics: `dvorak`, `enhancement`. Target ~60 min (densest session: full T-number table, 8 training
images, 3 verbatim breakpoint tables).
- Dvorak technique intro (33), full T-number↔wind↔MSLP table (34), 5 named cloud patterns (35),
  close-up pattern examples (36), the master pattern/T-number reference chart + 4 intensification
  criteria (37), pattern-to-T-number ranges (38), 8 "Q: T?" training exercises T1.5/T4/T2/T3/T5/T6/T8/T7
  (39-46), real BD breakpoint table, 11 rows verbatim (47), Funktop enhancement (48), JSL2 enhancement (49).

### Session 5 — Archives & Practice #5: the Real Haiyan Case (slides 50-51)
Topics: `practice5`. Target ~14 min.
- TC satellite data archives, GridSat-B1 (50), Practice #5 full task list + honest report of what was
  and was not actually completed on the real Haiyan GridSat-B1 file (51).

**Total target**: ~200 min (~3h20) of spoken English, flexible — actual measured length reported after
real TTS rendering, not padded or cut to hit this number.

## Checkpoint plan (31 MCQ + 3 essay, verified by script before trusting)
- After Session 1: batch of 4 MCQ (basics×2 + formation×2) — g01,g02,g03,g04.
- After Session 1 (end): batch of 4 MCQ (formation×1 + structure×3) — g05,g06,g07,g08.
- After Session 2 (early): batch of 4 MCQ (structure×1 + physics×3) — g09,g10,g11,g12.
- After Session 2 (mid): batch of 3 MCQ (physics×2 + eye-sounding×1) — g13,g14,g15.
- After Session 3 (early): batch of 4 MCQ (monitoring) — g16,g17,g18,g19.
- After Session 3 (end): batch of 1 MCQ (monitoring) — g20. (kept small; monitoring only has 5)
- After Session 4 (early): batch of 4 MCQ (dvorak) — g21,g22,g23,g24.
- After Session 4 (mid): batch of 4 MCQ (dvorak×1 + enhancement×3) — g25,g26,g27,g28.
- After Session 4 (end): batch of 3 MCQ (enhancement×1 + practice5×2) — g29,g30,g31.
- End of Part (Session 5, final): essay bonus block — gg01, gg02, gg03.

31 MCQ = 4+4+4+3+4+1+4+4+3 = 31. Matches exactly. 3 essay in one block. Verified by
`podcast-build/part-05/verify_checkpoints.py` (must print "ALL CHECKS PASSED").
