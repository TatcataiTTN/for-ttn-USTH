# exam_types.md - catalogue of question types for Ocean Optics (our own material)

**Status.** This catalogue and the two sample papers (`sample_exams.json`) are OUR OWN practice material. The lecturer has not published an exam, so nothing here is knowledge of the real exam. The "likelihood" column is a **judgement** based on the way the course is taught (a 120-slide Marine Optics deck that is mostly figures taken from papers, about 20 slides with formulas, and 36 slides on platforms), not information about what will be asked.

Source priority used for every question: tier 1 = lecturers' slides, tier 2 = textbook pages downloaded in `textbook/text/*.txt` (oceanopticsbook.info, CC BY 2.0), tier 3 = self-generated.

## Overview

| Id | Type | Judged likelihood | Best slides / modules | Where in the sample papers |
|---|---|---|---|---|
| T1 | Definition / recall | **medium** | MO 5, 11, 14, 17-19, 31, 33, 63; LT 11-12, 16 (modules A, C) | A: I.2, I.5, II.4; B: I.1, II.4 |
| T2 | Formula use (plug in numbers) | **medium** | MO 5, 18, 20, 23, 33, 35, 38, 41, 49, 53, 62, 63, 65, 68, 74; LT 14, 18 | A: I.1, I.3, I.4, I.6, I.8, I.10, III.1a, III.2a, III.2b, III.2c; B: I.5, I.8, I.9, II.2, III.1a, III.1b, III.2a, III.2b, III.2c, III.3a, III.3b, III.3c |
| T3 | Unit and order of magnitude | **medium** | MO 17, 20, 24, 26, 32, 45, 58, 113, 115; LT 14 | A: I.7, V.b; B: V.b |
| T4 | Graph reading and interpretation | **high** | MO 22, 24, 25, 29, 32, 33, 42, 44, 45, 48, 58, 66, 68, 72, 74, 79-81, 84, 103, 104, 112 | A: IV.a, IV.b; B: I.4, IV.a |
| T5 | Compare two models or two data sets | **high** | MO 20-27 (pure water), 45 and 58 (Case 1 vs 2), 50-52, 57, 66, 75-77 | A: II.3, III.1b, III.1c; B: I.3, V.a, V.c |
| T6 | Explain a mechanism | **high** | MO 33, 44, 45, 60, 64, 71, 77, 79-81, 84, 102, 103 | A: II.2, IV.c, V.a; B: I.6, I.10, IV.c |
| T7 | Design or interpret a measurement | **medium** | MO 59-62, 86-92, 97-98 | A: II.1, III.3c, V.d; B: I.7 |
| T8 | Critique a slide or a result | **medium** | MO 7, 42, 53, 66, 71, 75, 76, 79, 80, 83, 105 | A: IV.d; B: II.3, III.1c, IV.b, IV.d, V.d |
| T9 | Platform and mission reasoning | **high** | MO 2, 4, 85, 93-120 (module H); RS 11-18 | A: I.9, III.3a, III.3b, V.c; B: I.2, II.1 |

**Reading the judgement.** "high" = types that a lecturer who shows many paper figures and ends with pictures of platforms can set with little effort and that test understanding: graph reading (T4), comparing two data sets or formulations (T5), explaining a mechanism (T6), platform reasoning (T9). "medium" = definitions, formula use, order of magnitude, measurement design and critique. These are guesses. Prepare all nine.

## T1 - Definition / recall

**What it tests.** Precise vocabulary: IOP vs AOP, a, beta, b, b_b, c, Case 1 vs Case 2, package effect Q*_a, a*_ph, non-photochemical quenching, R vs R_rs.

**Typical wording.**
- Define ... and give its unit.
- State the additivity principle for a, b and b_b.
- What is the difference between Case 1 and Case 2 waters?

**Example.** Define the irradiance reflectance R and the remote-sensing reflectance R_rs, with their units (Sample A, II.4).

**Marking hint.** Award the definition, the unit and one distinguishing property separately (about 2 + 1 + 1). A correct word without the unit loses one mark. Do not accept "Case 2 = coastal".

**Best sources.** Slides 5, 11, 14, 17, 18, 19 (module A); slides 31 and 33 (package effect); slide 63 (IOP = sum N Q S); IOP-AOP deck pages 11-12 and 16 (AOPs, R_rs). Textbook: inherent-optical-properties, reflectances, classification-schemes.

**Judged likelihood (not knowledge of the exam): medium.** Easy to set and to mark, so probably used as an opener or in MCQs, but a lecturer who teaches with figures may prefer questions that use the figures.

## T2 - Formula use (plug in numbers)

**What it tests.** Can the student apply a printed formula correctly with the right units and sign: exponential CDOM/NAP spectra, power laws for b_p, Beer-Lambert, IOP = N Q S, xi = gamma + 3, a = c - b, the Morel VSF.

**Typical wording.**
- Compute ... at 443 nm given ... at 412 nm.
- Using the regression of slide 65, find b_p for Chl = ...
- Find gamma from two attenuation values and then the Junge slope.

**Example.** Compute beta_w(90 deg) at 450 nm for S = 35 from the Morel formula of slide 20 (Sample A, III.1a).

**Marking hint.** Mark the set-up (formula with the right variables) 40 %, the arithmetic 40 %, unit and sanity comment 20 %. Accept carry-over errors once. Ask for one line of interpretation (is the value in the range of the slide?).

**Best sources.** Slides 5, 18, 20, 23, 33, 35, 38, 41, 49, 53, 62, 63, 65, 68, 74 (every slide whose exercise in the walkthrough has a number). IOP-AOP deck pages 14, 18, 19 (K_d, compact formula). Textbook: classic IOP model, Secchi disk.

**Judged likelihood (not knowledge of the exam): medium.** The Marine Optics deck has few formulas (about 20 of 120 slides), so calculations are probably short and simple.

## T3 - Unit and order of magnitude

**What it tests.** Sense of scale: m^-1 versus m^-1 sr^-1, typical a_w, b_w, c_p, Chl-specific absorption, floats per km2, time to ascend.

**Typical wording.**
- Which of these values is realistic for ...?
- Give the order of magnitude of ... and justify it.
- Why does the VSF carry a sr^-1 while a does not?

**Example.** A collimated beam crosses two layers of different c: what fraction is left? (Sample A, I.7) ; the Argo spacing in km (Sample A, III.3b).

**Marking hint.** Accept any value inside about a factor 2 if the argument is sound. Penalise a wrong power of ten heavily and a missing unit lightly.

**Best sources.** Slides 17, 20, 24, 26, 32, 45, 58, 113, 115; IOP-AOP deck page 14. Textbook: water (index of refraction), phytoplankton.

**Judged likelihood (not knowledge of the exam): medium.** Natural for a course with many log-axis plots; cheap to test in MCQs.

## T4 - Graph reading and interpretation

**What it tests.** Reading axes (log versus linear, different y scales in two panels), extracting approximate values with a hedge, identifying curves, and drawing the physical conclusion from a figure taken from a paper.

**Typical wording.**
- On slide N, read ... at ... and state what it shows.
- Compare the two panels; why must you not compare them by eye?
- What happens to ... when ... increases?

**Example.** Slide 45 (Case 1 versus Case 2 absorption, Sample A, IV) and slide 84 (bloom, front, nepheloid layer, Sample B, IV).

**Marking hint.** Give marks for the reading (within about 20 %), the axis warning (scale, log, units), the interpretation and the limit of the figure. Never require precision the figure cannot give; a range with a hedge earns full marks.

**Best sources.** Slides 22, 24, 25, 29, 32, 33, 42, 44, 45, 48, 58, 66, 68, 72, 74, 79, 80, 81, 84, 103, 104, 112. The 120 slides are largely figures from papers, so this is the richest source.

**Judged likelihood (not knowledge of the exam): high.** JUDGEMENT, not knowledge of the real exam: a lecturer who teaches with figure-heavy slides can test understanding directly from the figure with little effort.

## T5 - Compare two models or two data sets

**What it tests.** Can the student state what differs between two formulations or data sets, by how much, and why: Morel 1974 versus Buiteveld 1994, Smith and Baker versus Pope and Fry, Case 1 versus Case 2, Mie theory versus culture measurements, classic versus new Case 1 IOP model.

**Typical wording.**
- Compare ... and ...; give the size of the difference.
- Which data set would you use and why?
- What changed between the two versions of the formula?

**Example.** Buiteveld versus Morel constants at 450 nm (Sample A, III.1b); Smith and Baker versus Pope and Fry at 420 nm (Sample B, V.a).

**Marking hint.** Require one number for the size of the difference, one cause, and one consequence for a later quantity (reflectance, b_bp). Reward a justified choice even if the choice differs from the key.

**Best sources.** Slides 20-27 (three generations of pure-water IOPs), 45 and 58 (Case 1 versus Case 2 summaries), 50-52, 57 (power laws; Mie versus measured), 66 and 75-77 (regional relationships). Textbook: classic and new IOP models.

**Judged likelihood (not knowledge of the exam): high.** JUDGEMENT: the pure-water slides (23, 25, 26) are explicitly about revisions ("never finished"), which invites a comparison question.

## T6 - Explain a mechanism

**What it tests.** A causal chain in 3-5 steps: why Q*_a falls with Chl, why the open ocean is blue, why fluorescence is quenched at mid-day, why winter mixing raises surface Chl, why b_bp/b_p is high in a nepheloid layer, why a transmissometer underestimates c.

**Typical wording.**
- Explain why ...
- Explain in three steps how ... leads to ...
- Why does ... differ between ... and ...?

**Example.** Winter mixing and surface chlorophyll in the South Pacific gyre (Sample A, V.c); why the absorption minimum moves to 570 nm in Case 2 (Sample A, IV.c).

**Marking hint.** Mark each causal link separately (1 mark per link); a correct conclusion with a missing link gets at most 60 %. Accept a sketch.

**Best sources.** Slides 33, 44, 45, 60, 64, 71, 77, 79, 80, 81, 84, 102, 103. IOP-AOP deck pages 7, 15, 18.

**Judged likelihood (not knowledge of the exam): high.** JUDGEMENT: many slides end with an explicit message (for example s33, s71, s80, s103) that is easy to turn into a "why" question.

## T7 - Design or interpret a measurement

**What it tests.** How an IOP is measured and what can go wrong: two-tube ac instrument, 0.2 micrometre filter for CDOM, acceptance angle, 117 degree backscattering sensor and subtraction of water, HPLC versus fluorescence, filters on board.

**Typical wording.**
- How would you measure ... ?
- What does the instrument of slide 61 measure with reflecting walls?
- Why do you subtract beta_w(117 deg)?

**Example.** Transmissometer versus absorption tube, acceptance angle and filtered inlet (Sample A, II.1); the 117 degree sensor (Sample B, III.1).

**Marking hint.** Mark the principle (what the walls/filter/angle do), the equation used (b = c - a, b_bp = 2 pi chi beta_p), and one source of error with its direction.

**Best sources.** Slides 59-62, 86-92 (ship work), 97-98 (float and glider sensors). Textbook: measuring-iops, measurement-of-absorption.

**Judged likelihood (not knowledge of the exam): medium.** JUDGEMENT: only four slides (59-62) are about instruments, but they carry concrete statements that are easy to examine.

## T8 - Critique a slide or a result

**What it tests.** Scientific scepticism: what a regression can and cannot show (R2 = 0.42), what is not printed (units, y-label), extrapolation outside the data, a single region or day, printed formulas that look wrong, unsupported causal claims.

**Typical wording.**
- Is the conclusion justified by the figure? Give two limits.
- A student says ...; what is wrong?
- What would you need to check before using this relation elsewhere?

**Example.** Consistency check of b_bp, b_bp/b_p and c_p at the bloom of slide 84 with two limits of the figure (Sample B, IV.b and IV.d); the student who says "the sea looks grey, so ocean colour is grey" (slide 7).

**Marking hint.** Two specific, relevant limits earn full marks; generic statements ("more data needed") earn at most half. Reward a quantitative check.

**Best sources.** Slides 7, 42, 53, 66, 71, 75, 76, 79, 80, 83 (R2 = 0.42), 105. Textbook pages on IOP models ("good on average, wrong in a particular water body").

**Judged likelihood (not knowledge of the exam): medium.** JUDGEMENT: useful for a lecturer who wants to test understanding and not memory, but harder to mark, so perhaps one question only.

## T9 - Platform and mission reasoning

**What it tests.** Choosing and justifying a platform (ship, float, glider, satellite, seal) for a space-time scale or a problem (clouds, under-ice, interior processes); simple arithmetic on mission numbers; the seven contributions of slide 101.

**Typical wording.**
- Which platform would you use to ... and why?
- What does a float bring that a satellite cannot?
- Estimate the spacing of ... floats.

**Example.** Why a float detects a bloom that SeaWiFS and MODIS miss (slide 102); spacing of 4153 Argo and 788 BGC-Argo floats (Sample A, III.3b); seals in polar regions (Sample B, I.2); contributions of slide 101 illustrated by slides 104-105 (Sample B, II.1).

**Marking hint.** Require the limit of the satellite (first optical depth, clouds, surface only), the strength of the in-situ platform (vertical structure, high frequency, autonomy) and one number. Accept any of the seven contributions if argued.

**Best sources.** Slides 2, 4, 85, 93-120 (module H: slides 85-120). RS deck pages 11-18 for orbits, sensors and resolutions.

**Judged likelihood (not knowledge of the exam): high.** JUDGEMENT: module H is the largest block of slides (slides 85-120, about 30 % of the deck) and is almost entirely pictures and maps, which are natural exam material for someone who teaches with images.

## Practical advice for using the papers

- Take each sample paper under exam conditions (90 minutes), then mark with the `answer_key` and `marking` fields of `sample_exams.json`.
- Values read from graphs are approximate: a range with a hedge ("about", "read from the graph, +/- 20 %") is a full-mark answer, a precise claim that the figure cannot support is not.
- Where a printed formula looks odd (the "cos2θ" of slides 20 and 23, the exponent of gamma on slide 53, the cut-off line of slide 62) say so in the answer instead of hiding it.
