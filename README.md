# for-ttn-USTH

Static, browser-only study material (no backend). Hosted on GitHub Pages.

## Methods-for-Astrophysics — lecture walkthrough, exercise banks and sample exam (USTH)

Live: **https://tatcataittn.github.io/for-ttn-USTH/Methods-for-Astrophysics/**

Bilingual (EN/VI) self-study site for "Methods for Astrophysics" — Pham Tuan Anh, Department of
Astrophysics, VNSC/VAST — plus one guest lecture by a different lecturer (Javier Álvarez-Márquez,
9th Vietnam School of Astrophysics). Lecture Walkthrough covers all 219 slides across 4 parts:
Part 1 (Introduction, Atmosphere, Telescopes, 65 slides), Part 2 (Detectors & Atmosphere, 83
slides), Part 3 (Imaging Observations, 48 slides) and Part 4 (DS9 image visualization & aperture
photometry on real JWST data of the z≈10.6 galaxy GNz11, 23 slides) — each slide with the original
image, bilingual narration, a value rating and 33 worked exercises in total. Four module pages
(Atmosphere, Optics, Detectors/CCD, Photometry) with interactive calculators; four exercise banks
(spherical astrometry; detectors/optics/atmosphere from Kitchin & Bradt; imaging/CCD data
reduction; aperture photometry) totalling 163 multiple-choice + 51 essay questions, answer-position-
bias audited; a real, independently-run Jupyter notebook (`Untitled folder 3/GNz11_Photom_allbands.ipynb`
in the project working copy, not deployed here) that reproduces the published GNz11 flux table to
within ~1 nJy on every NIRCam band; and a sample midterm exam (20 MCQ + 5 essay, 20 points).
Three confirmed source-slide inconsistencies (a plate-scale/FOV arithmetic slip in Part 3, two
formula mismatches in Part 2, and an SFR(UV) formula in Part 4 that doesn't reproduce its own
slide's quoted value) are flagged on the page, not silently corrected.
Every quantitative claim is recomputed independently in Python — see
`Methods-for-Astrophysics/data/verify/*.py` (`python3 -I`, except the Part 4 exercise-bank script
which needs plain `python3` due to an unrelated scipy/numpy version pin on the build machine).

## BP311 — molecular epidemiology self-study system (USTH)

Live: **https://tatcataittn.github.io/for-ttn-USTH/BP311/**

This is a bilingual (English and Vietnamese) self-study site for BP311 at USTH, Department of Life Sciences (lecturer: Nguyen Quang Huy, PhD). It covers two lectures: bacterial virulence and antibiotic resistance (87 slides) and *Mycobacterium tuberculosis* (47 slides). The site offers a slide-by-slide lecture walkthrough, 183 multiple-choice and 39 written questions, an Ultimate deck with a question map, and a podcast. The verification notes in `BP311/data/verify/` record the sources used and the claims that are still unverified.

## RSA-Meteorological-Aspects — lecture walkthrough and exam-prep system (USTH)

Live: **https://tatcataittn.github.io/for-ttn-USTH/RSA-Meteorological-Aspects/**

English-language self-study site for "RSA: Meteorological Aspects" (Remote Sensing of the Atmosphere, Thanh Ngo-Duc, Department of Space and Earth Sciences, USTH; 15h, 60-minute writing exam), built incrementally as the lecturer supplies each of the 5 lectures. So far: Lecture 1 (satellite-meteorology history 1959-1977, orbit types, humidity, Skew-T soundings, CAPE/CIN, adiabatic lifting), Lecture 2 (cloud classification, ISCCP diagram, VIS/IR/water-vapor/NIR 3.7µm channels, the Planck function and brightness temperature) and Lecture 3 (image enhancement: linear shifting/stretch, gamma correction, histogram equalization, the ZA/MB/BD-Dvorak enhancement curves, mean/median spatial filters, VIS+IR and Dust-RGB colour composites) — 167 slides in all, each with a bilingual (EN/VI) lecture-walkthrough card, a value rating and worked exercises; a 100-question multiple-choice quiz and 13 written exam-style questions with model answers and a self-marking rubric, all linked back to their source slide; and real, actually-run "Practice" exercises from the lecturer's own slides (a real Hanoi Skew-T sounding fetched from the University of Wyoming archive, real Himawari VIS/IR images fetched live from JMA, and a real colour-composite/DN-enhancement notebook implementing the lecturer's own phi(DN)/ZA/BD curves and linear-shift formula, each verified 2-3 independent ways).
Every quantitative claim is solved and cross-checked by two independent methods (a hand-written formula plus MetPy and/or astropy) — see `RSA-Meteorological-Aspects/data/verify/verify_lecture1.py`, `verify_lecture2.py` and `verify_lecture3.py`; one genuine, unresolved discrepancy on the source slides (a radiance-ratio figure for hot-spot detection) is reported rather than silently corrected. See `RSA-Meteorological-Aspects/sources.html`.

## Atmospheric-Remote-Sensing — study and exam-prep system (USTH)

Live: **https://tatcataittn.github.io/for-ttn-USTH/Atmospheric-Remote-Sensing/**

English-language site built from study guide v2 and the lecture master (J. Cuesta, UPEC). It opens with **the Big 12** (3 key points, 3 formulas, 3 concepts, 3 principles) to master before the modules and the exams, then 12 modules:
Part A core knowledge, Part B atmosphere and ozone chemistry, the eight theory chapters (sinks and lifetime, light–matter interaction, trace-gas retrieval, pointing geometries, averaging kernels, passive aerosol
sensing, scattering regimes, aerosol altitude), Part C satellite case studies and Part D lidar: lessons, 1280×720 slide decks (USTH-DSES theme), 260 multiple-choice questions and 36 essay questions with explanations,
16 in-browser calculators, 137 lecture pages and 11 class photos, five written mock papers (44 questions, self-graded, each part tagged with the Big-12 items it needs) and twelve 15-question practice exams.
Every number is recomputed in Python (`Atmospheric-Remote-Sensing/notebooks/verify_numbers.ipynb`) and the
JavaScript calculators are checked against it (`tests/test_calc.js`). See `Atmospheric-Remote-Sensing/README.md`.

## Space-Observation-Project/self-study-chi-Phuong — self-study site for the three lectures (USTH)

Live: **https://tatcataittn.github.io/for-ttn-USTH/Space-Observation-Project/self-study-chi-Phuong/**

Bilingual (EN | VI) study notes from the three lecture decks of Space Observation (L1 Multiwavelength Astronomy, L2 Star Formation, L3 Formation of the Solar System): the Big 12 with a self-test, three lessons with slide page numbers, formula sheet and six calculators, 91 questions with explanations, 14 formulas explained symbol by symbol with five interactive plots, every exercise of the lecturer's slides to redo with a short answer, a trainer of 126 similar problems, a mock exam, 12 essays with full solutions and 73 captioned slide pages. Numbers are computed by two independent methods (`build/verify_numbers.py`, `build/gen_problems.py`) and the calculators are tested against them (`tests/test_calc.js`, 389 comparisons). No sample exam was available; see the "Sources and limits" page and `Space-Observation-Project/self-study-chi-Phuong/README.md`.

## Ocean-Optics — self-study and exam-practice system (USTH)

Live: **https://tatcataittn.github.io/for-ttn-USTH/Ocean-Optics/**

English-language course site in five parts: I observing the ocean from space (remote-sensing physics, orbits and sensors, atmospheric correction, polarisation and altimetry), II inherent optical properties (lecture *Marine Optics*), III light field and reflectance, IV bio-optical algorithms and validation, V measuring at sea and new platforms (including a guide to the film *The Science of Ocean Colour*). It opens with **the Big 12**, then 17 modules: lessons, 1280×720 slide decks, 274 multiple-choice and 47 essay questions with sources, large interactive equations, 10 in-browser calculators, selected course-slide pages, seven written mock papers and twelve multiple-choice mock exams.
Computed numbers are checked by two independent methods (`Ocean-Optics/data/verified.json`, `Ocean-Optics/data/verified_course2.json`) and tested in the browser (`Ocean-Optics/tests/`). No sample exam from the lecturer was available; see `Ocean-Optics/README.md` and the "Sources and limits" page.

## GIS — GIS and Remote Sensing (ES3_02)

Live: **https://tatcataittn.github.io/for-ttn-USTH/GIS/**

Self-study and exam preparation for ES3_02 at USTH.

## QRC-Diff-Climate-Modelling

Live: **https://tatcataittn.github.io/for-ttn-USTH/QRC-Diff-Climate-Modelling/**

Hệ thống tự học QRC-Diff-Climate-Modelling, USTH Phenikaa.

## RegCM5-San-Thesis — RegCM5 Resolution Study

Live: **https://tatcataittn.github.io/for-ttn-USTH/RegCM5-San-Thesis/**

Site tự học về luận văn RegCM5 của Phạm Tuấn San.

## VSEO-6 — Satellite Altimetry for Continental Water Monitoring

Live: **https://tatcataittn.github.io/for-ttn-USTH/VSEO-6/**

VSEO6 study/practice site: satellite altimetry as a tool for continental water monitoring.

## Gia-Lam-Slides — farmland to urban heat (Space Applications and Services project)

Live: **https://tatcataittn.github.io/for-ttn-USTH/Gia-Lam-Slides/**

Project slide deck: farmland-to-built-up conversion and land surface temperature in Gia Lam and across Hanoi, 1999-2025 (Truong Tuan Nghia, Nguyen Minh Anh, Hoang Ha Dang; lecturers Yassine El Khanoussi and Erwin Bergsma).

## Space-Observation-Project-Group-2 (+ -VI, -Study, -Study-VI) — exoplanets with TESS

Live: **https://tatcataittn.github.io/for-ttn-USTH/Space-Observation-Project-Group-2/** (EN talk),
**.../Space-Observation-Project-Group-2-VI/** (VI talk),
**.../Space-Observation-Project-Group-2-Study/** (EN study deck),
**.../Space-Observation-Project-Group-2-Study-VI/** (VI study deck)

Measuring exoplanet radii and orbital periods with TESS — ten planets, one pipeline, grouped by size, orbit, star, distance and sky position (Space Observation Project 1, Group 2; lecturer Dr. Nguyen Thi Phuong). The talk decks present the pipeline and results; the study decks add plots in the style of Huang et al. 2018 for each planet against its discovery paper, plus a verified literature review of TESS transit photometry.

## Thesis-M1 — 360-question practice bank

Live: **https://tatcataittn.github.io/for-ttn-USTH/Thesis-M1/**

An interactive, self-grading multiple-choice quiz (360 questions across 11 professional
perspectives, from basic definitions to figure/video reading) for the M1 internship thesis
*"Weather-Aware Scheduling for Simultaneous Information and Key Distribution over Tropical
Satellite Free-Space Optical Channels"* (Trương Tuấn Nghĩa, 2540017, USTH Master Space).

- Pick an answer, get instant correct/incorrect grading plus the one-line **theory framework**.
- Progress is saved in the browser (`localStorage`) — no server, no account.
- A **Study resources** page links the full PDFs (formula guides, exercises, committee
  analysis, literature review, defense slides).

### Regenerating the question bank (never hand-type answers)

The correct answers are parsed programmatically from the source Markdown, then the option
order is shuffled deterministically (so the answer isn't always the same letter):

```bash
python3 build/parse_questions.py        # -> Thesis-M1/data/questions.json
```

### Testing

```bash
cd Thesis-M1 && python3 -m http.server 8731   # serve locally
node build/test_browser.js                     # Layer-2 browser test (needs Chrome + puppeteer-core)
```
