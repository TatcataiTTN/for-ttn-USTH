# Real slide questions -- extraction report

Source data: `build/real_slide_questions.py` (`REAL_Q`, `UPGRADES`, `CONSIDERED`). This is a
**separate dataset from `data/bank.json`**: every question here is something the lecturer
(Thanh Ngo-Duc) literally printed on an original slide ("Q:", "Qn:", "Exercise #n:", "Quizz
..."), found by reading `build/lec{1..6}_data.py`, the OCR text dumps under `OCR_output/`, and
the rendered slide images `lectures/img/L{n}/NNN.webp`, cross-checked against the already-vetted
bilingual narration in `lectures/L{n}.html`. `data/bank.json`'s 200 MCQ + 22 essay questions are
entirely self-generated and were not touched by this task.

**This mapping of question &rarr; essential slide was read by the site's builder, not approved
by the course lecturer.** Spot-check it; don't treat it as a guaranteed study shortcut (same
provenance caveat already used by `build/question_map.py` / `lectures/L1-map.html` for the
bank.json-driven question map).

Archived "Practice #1/#2/#3" Python/real-data coding assignments (already a separate site
feature under `practice/`) were excluded everywhere, as instructed -- they are not comprehension
questions quizzing the audience on a slide's own content.

## Final counts (actual, not forced to any target)

| Lecture | Genuine questions found | Lecturer's own answer | Site model answer | Star upgrades (essential slide promoted to v3) | Considered, not upgraded |
|---|---|---|---|---|---|
| L1 (57 slides) | 28 | 12 | 16 | 5 | 5 |
| L2 (66 slides) | 39 | 28 | 11 | 28 | 3 |
| L3 (44 slides) | 8 | 1 | 7 | 1 | 2 |
| L4 (59 slides) | 18 | 5 | 13 | 8 | 1 |
| L5 (51 slides) | 24 | 12 | 12 | 10 | 2 |
| L6 (18 slides) | 11 | 0 | 11 | 4 | 3 |
| **Total** | **128** | **58** | **70** | **56** | **16** |

(L2's 39 excludes 2 genuine lecturer-printed prompts with no determinate content answer --
slide 13/14's repeated "What is today's cloud type?" and slide 60's "What can you see?" -- both
real-time/open discussion prompts, not independently scoreable without inventing a specific
target answer. See the CONSIDERED table below for why no star action was forced by excluding
them. L5's 24 includes one question, slide 13's "Q. As r decreases, how does v change?", that
was found printed on the original slide via direct image inspection but is currently missing
from `build/lec5_data.py`'s narration -- see "Content-fidelity findings" below.)

L3 and L6 are short, honest counts, not padded: L3 (image enhancement/curves/filters) is mostly
factual exposition with few printed prompts; L6 (satellite soundings) is short (18 slides) and
its lecturer never prints an answer anywhere in the deck, so every one of its 11 questions needed
a site model answer.

## Star-level upgrade rule applied

Per this task's mandatory rule (and the project's existing convention in
`build/question_map.py` / `lectures/L1-map.html`, see
`~/.claude/skills/build-complete-self-study-system/references/24-ultimate-deck-and-exam-map.md`
24.4): **every slide tagged `essential` for a real question must be `lvl="v3"`** in its
`build/lec{n}_data.py` source. All 56 slides below were at `v1`/`v2` and have been edited
directly in `build/lec{n}_data.py` (never in the generated `lectures/L{n}.html`) and promoted to
`v3`. Verified programmatically after the edit: **every** `essential` slide cited by any of the
128 `REAL_Q` entries is now `v3`, with zero exceptions.

All six lectures were rebuilt after the edits with their own generator
(`python3 build/gen_lecture{1..6}.py`) -- all six completed with no exceptions and unchanged
slide counts (57/66/44/59/51/18):

```
Wrote .../L1.html: 146431 bytes, 57 lslide, 46 core (v3), 19 exercises.
Wrote .../L2.html: 128877 bytes, 66 lslide, 46 core (v3), 4 exercises.
Wrote .../L3.html: 95900 bytes, 44 lslide, 18 v3 / 13 v2 / 13 v1, 11 exercises, 1 tables.
Wrote .../L4.html: 133674 bytes, 59 lslide, 24 v3 / 19 v2 / 16 v1, 16 exercises, 2 tables.
Wrote .../L5.html: 117547 bytes, 51 lslide, 32 v3 / 15 v2 / 4 v1, 19 exercises, 1 tables.
Wrote .../L6.html: 70537 bytes, 18 lslide, 15 v3 / 1 v2 / 2 v1, 11 exercises, 0 tables.
```

L1's existing `build/check_L1.py`, L6's `build/check_L6.py`, and `build/check_qmap.py`
(the bank.json-driven question map, unrelated to this new dataset) were also re-run after the
edits as a regression check -- all passed with no console errors or broken images.

### UPGRADES (56 slides, v2 &rarr; v3)

Full list with per-slide EN/VI reasons: `UPGRADES` in `build/real_slide_questions.py`. Summary by
lecture (every reason given there is specific to why that slide is the *sole/unique* source of a
particular question's answer -- not a subjective "this is deep enough" judgment, per the
mandatory rule):

- **L1 (5):** slides 23, 28, 29, 51, 52 -- each is the sole source of one specific unanswered
  (or newly-identified) humidity/sounding question (L1-09, L1-15, L1-16, L1-23, L1-24).
- **L2 (28):** slide 4 (L2-01); all 18 cloud-identification slides 19-36 (each the sole source of
  its own distinct photo + genus answer, Q3-Q20); slides 38, 42, 43, 44, 45, 46, 48, 52, 61 (each
  the sole source of one further printed or open VIS/IR question). This is by far the largest
  group because L2's 18-slide "which cloud type?" series is structurally one slide = one
  question = one answer, repeated 18 times.
- **L3 (1):** slide 7 -- sole source of the open "how many grey shades can the eye see?"
  question, with a lecturer-provided 4-bar visual demo.
- **L4 (8):** slides 3, 4, 7, 18, 20, 39, 40, 42 -- each the sole source of one open or
  lecturer-answered precipitation/microwave question.
- **L5 (10):** slide 6 (NH vs. SH open question); slide 23 (both printed Q&As); slides 39-46
  (each of the 8 Dvorak "T?" quiz slides carries an answer that exists only on that one slide).
- **L6 (4):** slides 11, 13, 15, 16 -- each the sole source of one open radiative-transfer
  reasoning question feeding into the already-v3 weighting-function/forward-inverse core.

### CONSIDERED (16 slides, reviewed, not upgraded)

Full list with reasons: `CONSIDERED` in `build/real_slide_questions.py`. Two kinds of case:

1. **Demoted from "essential" to "supporting only"** because, on closer reading, the slide was
   not the *unique* source of an answer -- e.g. **L4 slide 16**: its own "Q?" is an unfinished
   table-building placeholder, not a real question; the complete table and the real printed
   question both live on slide 17 (already v3), which alone answers L4-06. No upgrade forced.
2. **The only question that cited the slide was excluded from `REAL_Q` entirely**, so the
   mandatory essential-slide rule never applies to it:
   - **L2 slides 13, 14, 60** -- hosted the two excluded "no determinate answer" discussion
     prompts (see above).
   - **L5 slide 34** -- its printed-looking "lookup" exercise was confirmed (via both OCR and
     image) to be site-authored, not on the original slide; already `v3` regardless (cited as
     supporting elsewhere).
   - **L5 slide 37** -- a reference chart, not itself phrased as a question; already `v3`.
3. A handful of **context-only slides** that were reviewed but never qualified as `essential` for
   any extracted question at all: L1 slides 7, 9, 15, 17, 19; L3 slides 8, 9; L6 slides 1, 2, 4.

## Lecturer's-own-answer vs. site-model-answer

- **58 of 128 (45%)** have the lecturer's own answer verified present on a slide (same slide or a
  later one) -- transcribed verbatim, with its slide number recorded as `answer_src =
  "lecturer_slide_N"`.
- **70 of 128 (55%)** have no answer anywhere in the deck; this site wrote its own model answer,
  reasoned strictly from that lecture's own content (narration already vetted in
  `lectures/L{n}.html`, never from outside trivia), recorded as `answer_src =
  "site_model_answer"`. Every numeric site model answer was computed and, where the lecture's own
  convention already does this (L1/L3/L4/L5/L6's `VCHK` pattern), cross-checked two independent
  ways before being recorded.
- L6 is the one lecture where the lecturer **never** prints an answer to any of its 11 questions
  -- confirmed by reading all 18 OCR pages and spot-checking two rendered slide images.

## Data-quality / content-fidelity findings (flagged during extraction, not acted on beyond this)

These were discovered while cross-checking OCR text, slide images, and the existing narration
against each other. None required touching `lectures/*.html` directly (forbidden by this task's
scope) or rewriting narration text (out of scope -- this task only edits `lvl` star levels); they
are logged here for a future narration-content pass:

1. **L1 slide 27** -- `build/lec1_data.py`'s existing narration states the answer to "Q: High
   dew point indicates high or low water vapor?" is "High." as if it were printed on the slide.
   The rendered image (`lectures/img/L1/027.webp`) confirms **no such answer text exists on the
   slide** -- it's a check-understanding question left for the student. Recorded in `REAL_Q` as
   `L1-13` with `answer_src = "site_model_answer"` (not the lecturer's own), with this correction
   noted in its `notes` field.
2. **L1 slides 52-55** -- all four carry the identical literal lecturer header **"Q: What should
   be the weather ?"** (red text, confirmed on `lectures/img/L1/052.webp`), which
   `build/lec1_data.py`'s narration paraphrases straight to "Slide's conclusion: ..." without
   ever quoting the question itself. Recorded as `L1-24..27`; narration text was not edited.
3. **L2 slide 63** -- the lecturer's printed claim ("temperature 300K&rarr;780K increases 3.7
   &mu;m emissivity 880x, 10.8 &mu;m emissivity 8.8x") does not match an independent Planck's-law
   recomputation using the same lecture's own (separately verified) c1/c2 constants, which gives
   &asymp;2932x / &asymp;18.6x instead. This discrepancy was already flagged inside
   `lec2_data.py`'s own narration; carried into `L2-40`'s `notes` field as an explicit caveat for
   whoever next turns this into a scored quiz item.
4. **L2 slide 35** -- OCR has a typo ("Cirrotratus"); the correct word, Cirrostratus, is used in
   `REAL_Q`.
5. **L2 slide 45** -- corrected a loose paraphrase: the slide's actual printed text is the
   sidebar bullet "vertical structure in the clouds?" with a bare "Q?" marker pointing at four
   arrows on a real VIS image, not a standalone "Q?" as the whole question.
6. **L4 slide 7** -- the lecturer's slide literally reads "Q: the needed conditions so that the
   formation of warm rain is more efficient?" (missing "What are"); kept verbatim as printed in
   `L4-03`, flagged as a likely typo/omission rather than corrected.
7. **L5 slide 13** -- confirmed via direct image inspection that the slide prints **two**
   questions in the same bold-red style ("Q. As r decreases, how does v change?" followed by a
   numeric exercise); only the numeric one was previously captured in `build/lec5_data.py`'s
   narration. The qualitative lead-in is now recorded as `L5-06`. No slide was already at
   `v1`/`v2` here (slide 13 is `v3`), so this finding required no star-level action, but is left
   here as a narration-content gap for a future pass.

## New topic tags introduced (beyond data/bank.json's existing per-lecture tags)

Only one new tag was needed across all six lectures -- every other question reused an existing
`data/bank.json` topic string for its lecture:

- **L4: `cloud-microphysics`** -- `L4-03` (and, contextually, the droplet-growth/collision-
  coalescence slides 5, 6, 8 it depends on) is pure cloud microphysics (warm-rain formation via
  collision-coalescence), which does not fit any of L4's existing 8 bank.json tags
  (`algorithms`, `data-sources`, `gridsat`, `himawari`, `microwave`, `radar`, `trmm-gpm`,
  `vis-ir`) -- all of which name an instrument/data family, not a physical process.

## Files produced by this task

- `build/real_slide_questions.py` -- `REAL_Q` (128 entries), `UPGRADES` (56 entries),
  `CONSIDERED` (16 entries). Field-by-field schema documented in the module's own docstring.
- `build/REAL_SLIDE_QUESTIONS_REPORT.md` -- this file.
- Star-level (`lvl`) edits applied directly to `build/lec1_data.py` (5 slides),
  `build/lec2_data.py` (28 slides, 18 of them via the shared `_ID_SERIES` loop's single
  `lvl="v2"` literal), `build/lec3_data.py` (1 slide), `build/lec4_data.py` (8 slides),
  `build/lec5_data.py` (10 slides), `build/lec6_data.py` (4 slides) -- 56 slides total, all
  verified `v3` after editing and all six lectures rebuilt cleanly.

**Not touched, per task scope:** `data/bank.json`, any `lectures/*.html` file (all six were only
*regenerated* by their own existing `build/gen_lecture{n}.py`, never hand-edited), and no git
commit/push was made.
