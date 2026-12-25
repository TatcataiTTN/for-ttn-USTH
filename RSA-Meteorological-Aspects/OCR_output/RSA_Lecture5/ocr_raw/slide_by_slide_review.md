# RSA Lecture 5 — Tropical Cyclones
# Slide-by-slide review (method E), cross-checked against the text layer `pdftotext_per_page.txt`
# Source: RSA_Lecture5_TCs.pdf (51 pages, Thanh Ngo-Duc, USTH)
# Page numbers below = PDF page numbers = slide-corner numbers (when printed).
# Same conventions as OCR_output/RSA_Lecture{1,2,3,4}/ocr_raw/slide_by_slide_review.md.
# Full narration/EN+VI text for every slide lives in build/lec5_data.py; this file focuses on
# what needed independent visual confirmation, verbatim questions, and source-error flags.

## CRITICAL finding (same trap as L3 slides 40/44 and L4 slides 58/59)
**Slide 37's text layer contains only the bare number "37"** — it looked blank/filler at first,
exactly like the earlier lectures' hidden-content traps. Viewed directly: it is the **full,
real 1975/1984 Dvorak pattern-recognition chart** ("COMMON DEVELOPMENTAL PATTERNS"), showing the
actual hand-drawn cloud-pattern icons for T1.5 through T8 across 5 example variants each, with
their associated CF (curved-band)/BF (banding-feature) sub-codes, plus Dvorak's own 4 listed
"successive T-number" criteria (system center becomes rounder/tighter/more curved; dense overcast
and center become more associated; CDO becomes rounder/larger; more overcast banding encircles
the center). This is the single most load-bearing image in the whole deck — slides 39-46's
"Q: T?" quiz images are direct applications of this exact chart, and slide 3's open
"when was Haiyan strongest" question is answered using the same 4 criteria. Treated as v3 (core),
not v1.

## Pages 1-2 — Cover + outline (same pattern as L1-L4)
Cover: "Tropical Cyclones". Page 2 repeats the 5-part course outline; item 4 ("Precipitation and
tropical cyclones") is shared with L4 — this deck (L5) is entirely the TC half of that outline
item, with no precipitation-measurement content repeated from L4.

## Page 3 — "When was Haiyan strongest?"
Real enhanced-IR image (MTSAT RBTOP-IR, 2013-11-07 10:57 UTC) of Typhoon Haiyan, ~1h before the
timestamp of the real GridSat-B1 file used in the parallel Practical3 notebook (2013-11-07 12:00
UTC) — an independent, striking confirmation that Haiyan Nov 2013 is this course's own recurring
case study (also used on slides 26, 27, 29, and in Practice #5). Open "Q." (no printed answer):
answered in lec5_data.py using Dvorak's own slide-37 criteria (tighter/rounder eye, colder/more
tightly-wrapped eyewall, more symmetric curved banding = intensifying).

## Pages 4-8 — TC definition, formation factors, Coriolis
Page 5's "Q." has its own full bullet-point answer printed directly beneath it (SST>=26.5C,
deep thermocline, high humidity, instability, weak shear, Coriolis, a triggering disturbance) —
not an open question, kept as printed. Page 6's "Q." (why more TC in NH than SH) and page 7's
"Q." (why almost no TCs at the equator — f=0 there, no initial spin-up mechanism) are open,
answered by reasoning. Page 8's real zonal-SST chart + with/without-Coriolis explanation already
answers page 7 directly (zero Coriolis force -> no deflection -> air flows straight into the eye
-> pressure fills in -> dissipates within ~1 day) — cross-referenced rather than re-derived.

## Pages 9-20 — TC structure, dynamics, warm core, asymmetry, dropsonde
All real photos/diagrams viewed directly (eye/eyewall/spiral-bands composite from US DOC/NOAA/
AOML, NASA Johnson Spaceflight cirrus-shield photo, GOES 3-D Floyd rendering). Page 10's open
"sketch pressure/wind during eye passage" answered from the real reference chart shown on the
same slide (both pressure and surface wind trace a sharp V; pressure reaches its single minimum
exactly at eye-center passage; wind drops to near-calm inside the eye itself, flanked by two
maxima in the eyewalls on either side — the wind's "minimum" and the pressure's minimum coincide
in time at the eye center). Pages 13-14, 17: the 3 verified exercises (verify_lecture5.py
sections 1-3). Page 18: real Hurricane Hugo dropsonde (Willoughby 1995) — the T/Td traces visibly
converge (near-saturated) in roughly the 700-800 mb band, consistent with Willoughby's own
documented finding of a shallow eye stratocumulus deck at that level; answered as a reasoned,
literature-consistent read of the actual plot, explicitly hedged, not a certified transcription
of exact mb values. Page 20's open "Q." (where is destruction worst) answered from the real
Katrina-track diagram on the same slide (right-hand side of the track in the NH, where the
storm's forward motion vector adds to its rotational winds).

## Pages 21-32 — Monitoring, Dvorak overview, Haiyan multi-channel, forecasting
Page 22: real NHC "Tropical Cyclone Observational Platforms since 1900" timeline graphic
(ship logs -> radiosondes -> aircraft recon -> radar -> satellites -> dropsondes -> buoys ->
scatterometer -> SFMR), viewed directly, not just captioned by its URL. Page 23's two "Q."s
(what is a TC track; which variable identifies intensity) are effectively self-answered in the
same slide's own text/diagram (best-track data; wind speed vs. pressure) — the real named
example "Chanchu" is Typhoon Chanchu (2006). Page 24's forecast-lead-time figures (1954: 1 day;
1961: 2 days; 1964: 3 days; present: 5 days) and page 25's "no significant [intensity-forecast]
improvement since the 1990s" are reported as printed, not independently verified (historical
claims, not computable). Pages 26-27: real Haiyan Digital-Typhoon intro and a genuine 5-panel
VIS/IR1/IR2/IR3/IR4 channel comparison for Haiyan, 2013-11-09 03:00 UTC, MTSAT-1R(Himawari-6) —
a third real Haiyan dataset distinct from both the classroom-photo Practical2 case and the
Practical3 GridSat file, all three now cross-confirming the same storm. Page 28: a genuine
BD-Enhanced vs. NHC-Enhanced side-by-side of the same Haiyan scene, plus IR1-IR2 and IR4-IR1
band-difference images — directly the same BD curve already implemented for real in
`practice/L2-03-image-enhancement/`; linked there. Page 29: real NOAA MTSAT-FLOATER RBTOP-IR
Haiyan image (6 Nov 2013) plus a real parallax-displacement geometry diagram. Page 30: real
Tropical Storm Lee (2005) 10.7um-vs-3.9um comparison — the 3.9um (GOES ch.2) image visibly
reveals a weak low-level circulation center invisible in the plain 10.7um IR, illustrating the
slide's own point about needing multiple channels for eye-less storms. Page 31: real
multi-sensor Katrina views (GOES VIS, DMSP SSM/I 85GHz microwave, GOES IR-BD, QuikSCAT ocean
winds) from nrlmry.navy.mil.

## Pages 33-46 — The Dvorak technique, T-number table, pattern quiz
Page 34's T-number<->wind/MSLP table reproduced verbatim (verify_lecture5.py section 4). Pages
35-36: real Dvorak VIS pattern drawings (Curved Band, Shear, CDO, Eye, Banded Eye). **Page 37: see
the CRITICAL finding above.** Page 38: real T-number-vs-pattern-type scale bar (Curved Band
~T1-2.5, Shear ~T1.5-2.5, CDO ~T2-4, Eye ~T4.5-8, with TD/TS/Hurricane strength bands marked at
~T1.5/~T2.5/~T4 on the same 0-8 axis). Pages 39-46: 8 real "Q: T?" training images, each with its
own printed answer directly on the slide (T1.5, T4, T2, T3, T5, T6, T8, T7, in that page order) —
these are genuine Dvorak-training flashcards, not an error that the answer is pre-printed; all 8
viewed directly, cross-checked each against the slide-37/38 reference patterns (e.g. the T8 image
shows a very clean, round, well-defined eye with a tight CDO, consistent with slide 37's T8 row;
the T1.5 image shows a loose, poorly-curved band with no defined center, consistent with slide
37's T1.5 row). Page 32's intensity-forecasting bullet list matches the text layer exactly.

## Pages 47-51 — Enhancement breakpoint files, GridSat archives, Practice #5
**Three full, real breakpoint tables, all fully legible (no blur, unlike an earlier
classroom-photo transcription of a similar BD table used in `practice/L2-03-image-enhancement/`,
which had omitted one uncertain row for lack of confidence)**:
- Page 47: the **real, complete EU TABLE BD** (NOAA OSPO Dvorak/BD enhancement), 11 rows,
  0-58/59-67/68-96/97-174/175-187/188-198/199-208/209-214/215-220/221-225/226-255. **Important
  cross-check for the parent/other work in this project**: this slide's row "68-96 -> Blue/Green/
  Red 75-255" independently CONFIRMS the one row that an earlier classroom-photo transcription of
  this same table (used to build `practice/L2-03-image-enhancement/BD.txt`) had deliberately left
  out for being unconfirmable from a blurry photo — this official slide shows that omitted row is
  real and correct. (Not fixed here, since that practice folder is out of scope for this task —
  flagging for whoever next touches that folder.) All other 10 rows match exactly.
- Page 48: the real, complete **EU TABLE FUNKTOP** (Ted Funk, highlights intense precipitation
  areas), 9 rows, visibly different breakpoints/colors from BD (e.g. a wide 44-151 brightness
  band maps to a near-full 20-216 Blue/Green/Red ramp, unlike BD's narrower ramps).
- Page 49: the real, complete **EU TABLE JSL2** (Jim Lynch, brings out low- and high-level cloud
  in TCs), a much finer table (~35+ rows in 3-4-unit brightness steps) with asymmetric per-channel
  ramps (e.g. Red ramps down from 28 to 0 while Blue ramps up from 28 to 252 over the same early
  brightness range) — a genuinely more complex curve than BD or Funktop.
None of these 3 tables' exact numeric breakpoints are reproduced as interactive code on the
static HTML page (that is a notebook-level task, already done for BD in
`practice/L2-03-image-enhancement/`); the walkthrough instead faithfully describes what each
table is for and cites the real source URLs printed on the slides
(agora.ex.nii.ac.jp/digital-typhoon, ospo.noaa.gov/Organization/FAQ/enhancements.html).

Page 50: real GridSat-B1 TC archive sources. **Page 51: Practice #5** (read verbatim) explicitly
names Typhoon Haiyan, "starting from Nov 3, 2013, up until Nov 11, 2013" as its own suggested
case — the same storm already used real-for-real in the parallel Practical5_TyphoonHaiyan/
(Downloads project folder) and cross-confirmed by slides 3, 26, 27, 29 of this very deck.

## Source-error / open-question summary
- No outright factual errors found (unlike L1-L3, which each had a handful) — this is a clean,
  internally consistent deck. The only genuine omission was slide 37's content being invisible to
  the text layer (now fixed in this review/page).
- Several slides pose open "Q." questions with no printed answer (pages 3, 6, 7, 17 [partially,
  slide itself prints the answer], 18, 20, 23); all answered in lec5_data.py as clearly-labeled
  reasoning grounded in the lecture's own content or the specific real image shown, never
  presented as a quoted answer key.
- The Hugo dropsonde interpretation (page 18) is the one place where the answer required
  literature context (Willoughby 1995's documented eye-stratocumulus finding) beyond what's
  directly printed on the slide; flagged above as a reasoned, hedged interpretation.
