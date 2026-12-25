# RSA Lecture 4 — Precipitation & Tropical Cyclones
# Slide-by-slide review (method E), cross-checked against the text layer `pdftotext_per_page.txt`
# Source: RSA_Lecture4_Precipitation_sav.pdf (59 pages, Thanh Ngo-Duc, USTH)
# Page numbers below = PDF page numbers = slide-corner numbers (when printed).
# Same conventions as OCR_output/RSA_Lecture{1,2,3}/ocr_raw/slide_by_slide_review.md.
# Full narration/EN+VI text for every slide lives in build/lec4_data.py; this file focuses on
# what needed independent visual confirmation, verbatim questions, and source-error flags.

## Pages 1-2 — Cover + outline (same pattern as L1-L3)
Cover identical style to L1-L3. Page 2 repeats the 5-part RSA course outline; item 4,
"Precipitation and tropical cyclones", is this lecture. **Notable finding**: despite the title,
the entire 59-page deck is about precipitation *measurement/estimation* techniques (gauges,
radar, VIS/IR, microwave, GridSat-B1). There is no dedicated tropical-cyclone-structure section;
TC relevance comes only through (a) rainfall-estimation techniques also used operationally for
TCs, (b) an implicit link to the Dvorak/BD curve already covered in L3, and (c) Practice #3's own
choice of a real 2013 Typhoon Haiyan case. Not treated as an error — just worth noting plainly.

## Pages 3-4 — Hanoi Oct 2008 case + TRMM map
Real bar chart: 24h rainfall (mm) ending 19:00 local, 31 Oct 2008, six Hanoi stations (Ha Dong
~510 down to Kim Anh ~205) — this is the historic catastrophic Hanoi flood of early Nov 2008.
Page 4: real TRMM rainfall map, 25 Oct-2 Nov 2008, with a dark-blue heavy-rain streak over
northern Vietnam. Both pages end in an open "Q." with no printed answer — reasoned answers
given in lec4_data.py, clearly labeled as reasoning, not a quoted answer key.

## Pages 5-8 — Rain formation physics
Condensation nucleus -> cloud droplet -> raindrop size progression (0.2um -> 20um -> 2000um);
collision-coalescence growth; page 7's "Q:" has its own bullet-point answer printed directly
beneath it (large particle size, large vertical extent, fast vertical motion) — not an open
question, kept as printed.

## Pages 9-10 — Why precipitation data matters / data types
Plain bullet lists, both verified to match the text layer exactly, no numeric content to verify.

## Pages 11-13 — Radar range + Z-R power law
Page 11: r=c*dt/2 exercise, 200 microsecond echo -> verified ~30.0 km
(verify_lecture4.py section 1). Page 12: Z=a*R^b, Marshall-Palmer (a=200,b=1.6) and
"WSR-88D example" (a=300,b=1.4) in a real printed table; 40 dBZ exercise -> verified
~11.53 / ~12.24 mm/h (section 2). Page 13's chart (viewed directly, not just text layer) shows
rain rate vs. dBZ for both curves at 30/35/40/45/50 dBZ; visually the two curves cross near
40 dBZ around 11-13 mm/h, consistent with the computed values, and diverge sharply by 50 dBZ
(~49 vs ~64 mm/h read off the chart) — confirms the slide's own "without reference measurements
we cannot tell which curve is more accurate" caption.

## Pages 14-20 — Data source comparison, satellite precipitation overview
Real photos (Vietnam radar mosaic, real rain-gauge installations at Kham Duc/Bach Ma). Pages
16-17: the same comparison table shown twice, first with a "Q?" placeholder for the satellite
row (build step), then completed — a real within-deck "build" animation artifact, not an error.
Page 17's "Q." (choose a source for a station total vs. a moving rainband over the sea) and
page 18's "Q." (advantages of satellite measurement) and page 20's "Q." (advantage of merged
geostationary+microwave) all have no printed answer; reasoned answers given in lec4_data.py.

## Pages 21-27 — Himawari / geostationary VIS-IR
Page 21's "Q." (can two equally bright clouds produce different rainfall?) is open, answered by
reasoning tied to the slide's own stated VIS/IR failure modes. Page 23's GMS/Himawari
launch-retirement table reproduced verbatim (dates match publicly known satellite history,
cross-checked against general knowledge of the GMS/Himawari program, not against a second
document — no discrepancy found). Page 26's real scan-schedule diagram (viewed directly) shows
Region 1/2 at every 2.5 min, Region 3 (target area) at every 2.5 min, Regions 4/5 (landmark) at
every 0.5 min, full disk every 10 min — exercise (15 m/s storm) verified = 9.0 km in 10 min
(section 3). Page 27's "Q." (pick a band for cloud-top temp vs. moisture aloft) answered by
pointing to the IR window (B13) and water-vapor (B08) bands already used in L2/L3/Practice.

## Pages 28-34 — The 5 rainfall-estimation algorithms
Page 28: VIS/IR/NIR brightness-vs-rainfall rules (no numbers to verify). Pages 29-30: GPI/Arkin
method, same formula box shown as an image across both pages (a real build-animation repeat, not
a duplicate error) — Precipitation=FRAC*RATE*TIME, RATE=3mm/h fixed, verified trivial case
(FRAC=1,TIME=1h -> 3mm) in section 5 of verify_lecture4.py. Page 31: Cloud Indexing table
(5 cloud types, relative probability/intensity), reproduced as a real `<table>` in lec4_data.py.
Page 32: NAW technique (235K threshold, 8/2/0 mm/h tiers at 10%/40%/50%) — real, exact numbers,
also already being implemented for real on Typhoon Haiyan data in the parallel Practical3
notebook. Page 33: Autoestimator ("Power-law" — this is literally the name Practice #3, page 57,
uses), R=A*exp(-b*Tc^c), A=1.1183e11, b=3.6382e-2, c=1.2 (Vicente et al. 1998, BAMS); sample
values at Tc=180/200/220/235/260K verified in section 5, matching the slide's own stated
weakness (cold non-raining anvil -> unrealistically high value) demonstrated quantitatively
(R exceeds 1000 mm/h at 180K). Page 34: GMSRA, 5-channel method (VIS/NIR/WV/IR), no numbers to
verify, DOI citation present and correctly transcribed.

## Pages 35-43 — Passive microwave
Pages 36-40: LF (emission, ocean-only) vs. HF (scattering, land+ocean) channel physics; pages 39,
40, 42 all have "Q:" with the answer printed directly beneath on the same slide (strength/
weakness, positive/negative aspects) — not open questions, kept as printed, not re-derived.
Page 36's "Q." (storm warm in one channel, cold in another) is genuinely open (no printed
answer); answered by reasoning about emission (liquid, low-level) vs. scattering (ice,
upper-level) in the same storm. Page 41: single-absorbing-layer microwave model, formula shown
as an image (T_B = transmission x T_bg + (1-transmission) x T_layer, confirmed by viewing the
slide directly — matches the formula used in verify_lecture4.py section 4 exactly); exercise
verified: Ocean Tb_cloudy=200.0K (+50.0K), Land Tb_cloudy=281.0K (-4.0K). Page 43: SSM/I NOAA
algorithm, SI formula with T85V subtracted; "Q." on the sign of the coefficient is open (no
printed answer) — answered by reasoning tied to the emission/scattering physics already
established on pages 36-38.

## Pages 44-52 — TRMM and GPM
Real mission specs (TRMM 1997, TMI/PR instrument tables; GPM as TRMM's higher-inclination,
non-sun-synchronous successor with GMI/DPR). Page 49's real multi-satellite coverage diagram
(1/2/4/8-satellite constellation panels, viewed directly) matches its caption exactly.

## Pages 53-57 — GridSat-B1 and Practice #3
Pages 53/56 repeat the same Knapp et al. 2011 citation as L3's slides 55-56 (GridSat-B1 was
already introduced there too, for the VIS+IR composite topic) — consistent, not a duplicate
error, since L3 and L4 draw on the same dataset for different purposes. Page 54's real 5-panel
(A-E) ISCCP-B1 coverage time series viewed directly, descriptions match the printed captions
exactly. Page 57 ("Practice #3") is the exercise this project's parallel `Practical3_
RainfallEstimation/` notebook (built concurrently by two other agents) actually implements, using
the real `GRIDSAT-B1.2013.11.07.12.v02r01.nc` file (2013-11-07 12 UTC, Typhoon Haiyan) instead of
the slide's suggested "Hanoi Nov 2008" example, since that specific file was not available to
this project — noted transparently on the L4.html slide itself, not hidden.

## Pages 58-59 — NOT blank: real Python code + real output figure (correction)
**First-pass error, caught and fixed**: these two pages' text layer shows only the bare page
number ("58" / "59", nothing else) — pdftotext silently skips them because their actual content
is a screenshot image of Python code, the exact same trap as L3's slides 40/44. A systematic
re-check across the whole deck (every page's stripped text-layer length) confirms these are the
*only* two pages in Lecture 4 with this pattern — no other slide was missed this way.

Real content (viewed directly from the page images, not from pdftotext): slide 58, titled
"II. Program for reading and displaying one file", and slide 59 (continuation) together show one
complete, real, runnable Python script for Practice #3 task 1 — open a GridSat-B1 NetCDF file
with xarray, slice it to a lon/lat box (`latbounds=[0,30]`, `lonbounds=[100,140]`), select the
VIS/IR/WV variable (`vschn`/`irwin_cdr`/`irwvp`), and plot it with Basemap + `pcolormesh`
(`cmap='rainbow'`).

**Critical finding**: the file name hard-coded in this real code, `GRIDSAT-B1.2013.11.07.12.
v02r01`, is the exact same file supplied for this project's own Practical #3 notebook (Typhoon
Haiyan, 2013-11-07 12 UTC) — confirming the lecturer's own intended example for Practice #3 is
this exact file/case, not an arbitrary substitute, and that the lecturer's own region
(lon 100-140E, lat 0-30N) closely matches the region chosen independently for Practical #3
(lon 95-140E, lat 0-25N). Slide 59's real output figure (viewed directly) visibly shows a cold,
spiral cloud structure (Tb as low as ~195-200K) over the central Philippines around 10N/128E —
the same Typhoon Haiyan signature found independently in Practical #3 (coldest pixel 180.7K at
12.25N/126.67E) — two independent readings of the same real event agreeing on location and
intensity. Both slides rewritten in lec4_data.py/L4.html from v1 (blank) to v3 (core) content.

---

## Source-error / notable-finding summary

1. **Title mismatch (pages 2, cover)**: the lecture/outline is titled "Precipitation and
   tropical cyclones", but the deck contains no dedicated tropical-cyclone-structure content —
   not an error, just worth flagging so students don't expect a TC section that isn't there.
2. **Pages 16-17, 29-30**: the same table/formula image appears across two consecutive slides
   (build-animation artifact from the original presentation software) — not a content error,
   treated as one topic across 2 slide cards each.
3. **Page 7**: the lecturer's own "Q:" already has its bullet-point answer printed directly below
   it on the same slide — not an open question, despite the "Q:" phrasing.
4. **Pages 39, 40, 42**: likewise, "Q: Strength & Weakness?" / "Q: Negative/Positive aspects?"
   each already have their printed answer directly beneath — kept as printed, not re-derived as
   open reasoning (unlike pages 3/4/17/18/20/21/36/43, which are genuinely open with no printed
   answer, handled as reasoned discussion in lec4_data.py and clearly labeled as such).
5. **Practice #3 (page 57) vs. Lecture 2/3's own "Practice #2"**: no numbering conflict here (L4
   uses "Practice #3", consistent with L1's "Practice #1" and L2/L3's shared "Practice #2"), but
   worth noting the running practice numbering is continuous across lectures 1-4, not restarted
   per lecture.
6. No OCR/text-layer garbling, no obvious typos, and no numeric inconsistency was found anywhere
   in this deck's text layer (unlike L1/L2/L3, which each had at least one printed typo or
   source-data inconsistency) — this deck's text layer was unusually clean.

## Formulas verified by Python (data/verify/verify_lecture4.py)

1. Radar range equation (page 11): 200 microsecond echo -> ~30.0 km — 2 methods (SI formula vs.
   km/s-ms unit path) agree exactly.
2. Z-R power law (page 12): 40 dBZ -> Marshall-Palmer ~11.53 mm/h, WSR-88D ~12.24 mm/h — 2
   methods (direct power vs. via logarithms) agree exactly.
3. Himawari revisit (page 26): 15 m/s storm, 10 min interval -> 9.0 km — 2 methods (m/s*s vs.
   km/h*h) agree exactly.
4. Single-layer microwave Tb (page 41): Ocean Tb_cloudy=200.0K (+50.0K), Land Tb_cloudy=281.0K
   (-4.0K) — 2 methods (combined formula vs. emitted+transmitted terms summed separately) agree
   exactly; quantitatively explains why warm rain is easier to detect over ocean.
5. GPI / Autoestimator sanity values (pages 29-33), used both here and in the parallel
   Practical #3 notebook: GPI(FRAC=1,TIME=1h)=3mm exactly; Autoestimator at Tc=180/200/220/235/
   260K gives ~1031/85/6.7/1.0/0.04 mm/h — 2 methods (function call vs. manual formula
   expansion) agree exactly at every point.
