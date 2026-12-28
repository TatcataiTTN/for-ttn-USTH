# Part 04 — RSA Lecture 4: Precipitation Estimation (Gauges, Radar, VIS/IR, Microwave, GridSat-B1)

Source: `build/lec4_data.py` (`SLIDES`, 59 entries, slides 1-59). Quiz: `data/bank.json`,
entries with `"lec":"L4"` — 30 MCQ (`f01`-`f30`) + 3 essay (`ff01`-`ff03`).

No gaps: every slide 1-59 is covered by exactly one session below.

## Session 1 — The measurement problem, and radar fundamentals (slides 1-14)
Topic tags: intro, data-sources, radar. Target ~25-30 min.
- Slides 1-2: cover, course outline context (L4 = part 4/5, "precipitation & tropical cyclones"
  title, but content is entirely about precipitation measurement technique).
- Slides 3-4: the Hanoi Oct/Nov 2008 flood framing story — six gauges disagree, TRMM map can't
  settle it either. The scale-mismatch problem that motivates the whole lecture.
- Slides 5-8: cloud microphysics primer — condensation nuclei to raindrop, collision-coalescence,
  conditions for efficient warm rain.
- Slide 9: why precipitation data matters (applications).
- Slide 10: five families of precipitation data (gauge/radar/satellite/model/merged).
- Slides 11-13: radar fundamentals — range equation (r=c·Δt/2) with the 200 µs exercise; Z-R
  power law (Z=a·R^b, Marshall-Palmer vs WSR-88D) with the 40 dBZ exercise; sensitivity chart.
- Slide 14: Vietnam's real radar mosaic.
No checkpoint placed inside Session 1 (per spec); its 5 quiz items (f01, f04-f07) are recapped
in the first checkpoint of Session 2.

## Session 2 — Choosing a data source, and satellite VIS/IR basics (slides 15-28)
Topic tags: data-sources, vis-ir, himawari. Target ~35-40 min.
- Slide 15: Vietnam's >1000-station gauge network, two real field photos.
- Slides 16-18: the data-source comparison table (gauge/radar/satellite/model/merged), built in
  two steps, plus the "pick a source for a station total vs a moving rainband over the sea"
  exercise.
- Slides 19-20: traditional vs new/future satellite precipitation methods overview.
- Slide 21: VIS/IR from geostationary satellites — advantages/disadvantages, the "two equally
  bright clouds, different rainfall" exercise.
- Slide 22: temporal/spatial resolution, GOES vs Himawari-8/9 numbers.
- Slides 23-25: Himawari lineage (GMS→MTSAT→Himawari-8/9) and satellite specs.
- Slide 26: Himawari scan schedule, the "storm moving 15 m/s between images" exercise (9.0 km).
- Slide 27: AHI's 16 bands, picking B13 (IR window) and B08 (water vapor).
- Slide 28: the basic VIS/IR/NIR brightness-vs-rainfall rules that set up Session 3's algorithms.

Checkpoints inside/after Session 2 (3 groups, content ordered by slide number):
1. Recap of Session 1 (f01, f04, f05, f06, f07) — 5 items, placed early in Session 2.
2. f02, f03, f08, f12 — mid Session 2.
3. f11, f09, f10 — late Session 2 (end, right before Session 3 starts).

## Session 3 — Rainfall-estimation algorithms: GPI, Cloud Indexing, NAW, Autoestimator, GMSRA (slides 29-34)
Topic tag: algorithms. Target ~30-35 min.
- Slide 29: GPI/Arkin — Precip(mm)=FRAC(Tb<235K)×RATE(3 mm/h)×TIME(h), with the FRAC=1 exercise.
- Slide 30: GPI characteristics and its mid/high-latitude weakness.
- Slide 31: Cloud Indexing — relative rain probability/intensity table by cloud type.
- Slide 32: NAW (Negri-Adler-Wesley) three-tier scheme (8 mm/h top 10%, 2 mm/h next 40%, 0 the rest).
- Slide 33: Autoestimator/Power-Law — R=A·exp(-b·Tc^c), A=1.1183e11, b=3.6382e-2, c=1.2, with the
  Tc=220K exercise (≈6.69 mm/h) and the cold-anvil failure mode.
- Slide 34: GMSRA — 5-channel multi-spectral algorithm (VIS/NIR/WV/IR×2).

Checkpoints inside/after Session 3 (2 groups):
1. f13, f14, f15, f16 — mid Session 3.
2. f17, f18, f19 — end of Session 3.

## Session 4 — Microwave remote sensing: passive & active, TRMM and GPM (slides 35-52)
Topic tags: microwave, trmm-gpm. Target ~40-45 min.
- Slide 35: transition to microwave (observes the rain volume, not just cloud-top).
- Slides 36-38: LF (emission) vs HF (scattering) channels, physical mechanism, ocean Tb diagram.
- Slides 39-40: strength/weakness of LF and of HF, each as the lecturer's own Q&A.
- Slide 41: single-absorbing-layer model, ocean-vs-land brightness-temperature-change exercise
  (+50.0 K ocean vs -4.0 K land).
- Slide 42: overall passive-microwave positives/negatives (two Q&A).
- Slide 43: SSM/I and the NOAA scattering index (SI formula), sign-of-coefficient exercise.
- Slide 44: TRMM mission overview and instruments.
- Slide 45: TMI band table and the Precipitation Radar.
- Slide 46-47: TRMM instantaneous rain rate, data access.
- Slide 48: TRMM→GPM transition (orbit, inclination, GMI/DPR).
- Slides 49-50: satellite constellations, coverage-growth diagram.
- Slides 51-52: GMI and DPR specifications.

Checkpoints inside/after Session 4 (3 groups):
1. f20, f21, f22 — mid Session 4 (microwave channels).
2. f23, f24, f25 — later (ocean/land exercise, overall pos/neg).
3. f26, f28, f27 — end of Session 4 (TRMM/GPM, ordered by slide: p44, p45, p48).

## Session 5 — GridSat-B1, the real Python code example, and Practice #3 (slides 53-59)
Topic tag: gridsat. Target ~25-30 min.
- Slide 53: GridSat-B1 dataset description (0.07°×0.07°, 3-hourly since 1983, NetCDF).
- Slide 54: coverage through time, 5-panel figure.
- Slides 55-56: merged GridSat IR image with satellite ID, IR window channel example.
- Slide 57: Practice #3 assignment, and what was actually done with real 2013 Typhoon Haiyan
  GridSat-B1 data (3 algorithms implemented, 2 independent decodings).
- Slides 58-59: the REAL embedded Python/xarray/Basemap code (reading & plotting GridSat-B1,
  region selection, pcolormesh map) — explained conversationally line by line — plus the real
  output figure showing Haiyan's cold spiral core near 10°N/128°E.

Checkpoint inside/after Session 5 (1 small group, only 2 items available for this topic):
1. f29, f30 — end of Session 5.

Final checkpoint — "Further practice" (all 3 essays, end of part):
ff01 (radar, p.11-13), ff02 (algorithms, p.29-33), ff03 (microwave, p.36-41).
