# Part 03 — RSA Lecture 3: Image Enhancement — Outline

Source: `build/lec3_data.py` (44 slides, `lectures/img/L3/001.webp`..`044.webp`).
Quiz bank: `data/bank.json`, all entries with `"lec":"L3"` — 25 MCQ (`e01`-`e25`) + 3 essay (`ee01`-`ee03`).

## Sessions (slide ranges, topic tag, target minutes)

1. **Session 1 — Digital images & radiometric resolution** (slides 1-10, topic `radiometric`)
   target ~25-30 min. Cover slide: course outline recap, analog vs digital image, bit depth /
   2^n gray shades (slide 6's 3-part exercise: 8/16/24-bit), the open question of how many shades
   the human eye distinguishes (slide 7), real Himawari AHI radiometric resolution across bands
   (slide 8's exercise), reading a histogram (slide 9), and the image-to-histogram matching quiz
   (slide 10, both Q1 visual-matching and Q2 the typhoon-vs-ocean dynamic-range reasoning question).

2. **Session 2 — Point operations: stretch, gamma, histogram equalization** (slides 11-17, topic
   `enhancement`) target ~35-40 min. Why enhance images at all (slide 11); the linear-stretch
   enhancement curve and its derivation (slide 12); the full f(30)/f(125)/f(180)/f(220) worked
   exercise (slide 13); the piecewise brightness-temperature stretch and its 6.25x contrast-ratio
   exercise (slide 14); gamma correction and the r=0.5 three-gamma worked exercise (slide 15);
   histogram equalization formula and its std-spread worked example (slide 16); the overview list
   of remaining techniques (slide 17).

3. **Session 3 — User-defined curves: ZA, BD/Dvorak, MB** (slides 18-26, topic `curves`) target
   ~30-35 min. Real linear-enhancement Himawari IR example and the meteorological temperature
   range (slides 18-19); blank transition slide (20); ZA curve (21); BD curve a.k.a. the Dvorak
   Hurricane Curve (22); BD breakpoint text-file format (23); the real 4-row BD lookup-table
   exercise (24); MB curve (25); the three-curve visual comparison (26).

4. **Session 4 — Color composites & band-math RGB products** (slides 27-36, topic `composite`)
   target ~30-35 min. RGB overview (27); color enhancement from 1 channel (28); IR vs color-
   enhanced IR (29); the 16 AHI bands grid (30); the VIS+IR yellow/blue composite already
   implemented in Practice, with its reading key (31-32); the 2 VIS + 1 IR alternate recipe (33);
   Dust RGB band math (34); Night Microphysics RGB band math (35); looping techniques (36).

5. **Session 5 — Spatial filters & Python practice** (slides 37-44, topics `filter` + `practice`)
   target ~35-40 min. Point vs. spatial operations (37); mean vs. median low-pass filters on real
   Himawari images (38); the full isolated-warm-error 3x3 mean/median worked exercise (39);
   loading a Himawari image in Python, Pillow-vs-NumPy axis order (40); Practice #2 recap and what
   is/isn't implemented yet (41-42); breakpoint files + the open homework prompt (43); the fully
   legible linear-shifting Python code, read and explained line by line (44).

Target overall: ~3-3.5 hours flexible; actual achieved length reported in the final build report
against the real, comparatively lean source-slide word count (raw `en` fields total only ~3,160
words — several slides are explicitly image-only/no-new-data) — expanded faithfully (definitions,
step-by-step derivations, restated numbers, cross-slide links already present in the text) without
inventing new facts or numbers beyond what `lec3_data.py` and `data/bank.json` state.

## Checkpoint plan (25 MCQ + 3 essay, groups of 3-4, skip Session 1 as an insertion point)

- CP1 @ start of Session 2 (reviews Session 1, `radiometric`): e01, e02, e03, e04 (4)
- CP2 @ start of Session 3 (reviews Session 2 part A — stretch/piecewise): e05, e06, e07, e08 (4)
- CP3 @ mid Session 3 (reviews Session 2 part B — gamma/histogram eq): e09, e10, e11, e12 (4)
- CP4 @ start of Session 4 (reviews Session 3 part A — ZA/BD breakpoints): e13, e14, e15 (3)
- CP5 @ mid Session 4 (reviews Session 3 part B — MB/comparison): e16, e17 (2)
- CP6 @ start of Session 5 (reviews Session 4, `composite`): e18, e19, e20 (3)
- CP7 @ later in Session 5, after filters covered (reviews `filter` + `practice`): e21, e22, e23,
  e24, e25 (5)
- Essay CP @ end of Session 5 (`practice more`): ee01, ee02, ee03 (3 essay)

Total MCQ placed: 4+4+4+3+2+3+5 = 25. Total essay placed: 3. Verified by
`podcast-build/part-03/verify_checkpoints.py` (must print `ALL CHECKS PASSED`).
