# Part 02 — RSA Lecture 2: Cloud Classification & Basic Satellite Image Interpretation

**Source**: `build/lec2_data.py` (66 slides). Quiz bank: `data/bank.json`, `"lec":"L2"` —
28 MCQ + 3 essay. Topic tags used as Session clusters: `clouds`, `bands`, `radiative`.

**Target length**: ~4-4.5 hours (this is the longest-slide-count lecture of the six parts,
66 slides vs ~40-50 for most others) — flexible, driven by real content density, not padding.

## Session boundaries (4 sessions, `clouds` split in two; `bands`+`radiative` merged in two)

### SESSION 1 — Cloud definition & classification framework (slides 1-18) — topic: clouds
Target: ~65-75 min.
- Cover/outline recap (slides 1-2, brief).
- WMO cloud definition, formation mechanism ~90%/~10% adiabatic/isobaric, stability link
  (slide 3).
- Q1: role of clouds — energy balance, precipitation, process indicator (slide 4).
- Observing clouds: ceilometer/satellite/human eye + the ceilometer-timing discrepancy and
  its worked exercise, t=2h/c (slide 5).
- 3 basic shapes (Cirrus/Stratus/Cumulus) + 3 height bands by pressure (slide 6).
- Full 10-genus nomenclature table, 3 criteria: height/shape/thickness (slide 7).
- ISCCP cloud classification diagram: cloud-top pressure x optical thickness, 9-cell table,
  thin/thick definition (slide 8).
- First four interleaved Cloud-Atlas genus definitions (Ci, Cc, Cs, Cb, Ac, As, Nb — slides
  9-14), since these establish vocabulary used throughout Session 2.
- Classic unlabelled -> fully labelled cloud-layer diagram, best single visual anchor
  (slides 15-16).
- 4 identification criteria: form/texture/movement/time-change (slide 17).
- VIS vs IR brightness positioning diagram for 7 cloud types — the bridge into Session 3's
  channel work (slide 18).

### SESSION 2 — Cloud identification gallery, Q3-Q20 (slides 19-36) — topic: clouds
Target: ~45-55 min.
- 18 real-photo identification items in sequence, each: Latin/English name, defining visual
  giveaway, one memorable detail (lenticular Ac, 22-degree halo + sun dogs, etc).
- Short recap of the 4 criteria applied live across the gallery.

### SESSION 3 — Satellite channels I: VIS, Albedo, IR, Planck/brightness temperature
(slides 37-52) — topic: bands + radiative
Target: ~70-80 min.
- Why channels sit at windows or deliberately inside absorption bands (slide 37).
- VIS characteristics + MTSAT time-of-day example (slide 38).
- Albedo table (8 surfaces/clouds), worked thick-vs-thin ratio exercise 92/36≈2.6 (slides
  39, 41).
- Albedo comparisons: droplet size, water vs ice (slides 42-43).
- Texture criterion revisited + why thin Ci is hard to see on VIS; real Vietnam VIS image,
  cloud-shadow reasoning for vertical growth; 3 open discussion questions (slides 44-46).
- IR characteristics, 10.5-12.5 µm, negative-convention rationale, 3 open questions (slide
  47); answered VIS/IR identification example (slide 48).
- Planck function & brightness temperature: the c1/c2-typo verification exercise, Tb -> T ->
  cloud-top height chain (slide 49) — core `radiative` content.
- Typhoon Kammuri Tb colour scale (slide 50); fully-answered comma-storm VIS/IR cross
  comparison (slide 51); reasoned (not printed) shallow-convection call at region "E"
  (slide 52).

### SESSION 4 — Satellite channels II: Water vapor & NIR 3.7 µm (slides 53-66) —
topic: bands + radiative
Target: ~55-65 min.
- Water-vapor channel at 6.2-7.3 µm, answers Lecture 1's open question (slide 53).
- WV brightness <-> moisture; real MTSAT WV texture (slide 54).
- Multi-layer absorption/re-emission mechanism — the core WV physics (slide 55).
- Dry/polar/tropical sensing-altitude effect; 6.2 vs 7.3 µm comparison (slide 56).
- WV limits of use Q&A (surface, <850 hPa) (slide 57).
- WV image with the GMS-5/MTSAT satellite-label mismatch flag (slide 58).
- WV jet-stream tracking; WV over Vietnam open question (slides 59-60).
- Three-channel (IR/VIS/WV) texture-only identification challenge (slide 61).
- NIR 3.7 µm: mixed VIS/IR character, spectral-curve crossing explanation (slide 62).
- Blackbody curves & the 880x/8.8x hot-spot claim — worked Planck-law recomputation showing
  the slide's numbers are NOT reproduced (≈2932x/≈18.6x instead) (slide 63) — core
  `radiative` content.
- Real Himawari-8 16-band wildfire image, Typhoon Goni NIR image (slides 64-65).
- Closing hands-on practice: Himawari VIS/IR download with Python (slide 66).

## Checkpoint plan (28 MCQ + 3 essay; skip Session 1, place from Session 2 onward)
- At start of Session 2 (reviewing Session 1's cloud-definition content): 3 batches of 3 —
  (c01,c02,c03), (c04,c05,c06), (c07,c08,c09).
- At start of Session 3 (reviewing VIS/Albedo/IR/Planck as it's covered): 3 batches —
  (v01,v02,v03,v04), (v05,i01,i02), (i03,i04,i05).
- At start of Session 4 (reviewing WV/NIR as it's covered): 3 batches of 3 —
  (w01,w02,w03), (w04,w05,w06), (n01,n02,n03).
- End of Session 4: one "further practice" essay block — ce01, ce02, ce03.
- Total MCQ: 9+10+9 = 28. Total essay: 3. Verified by `verify_checkpoints.py`.

## Content issues found in `lec2_data.py` (to flag, not silently fix)
- Slide 5: ceilometer printed travel times (13.3/23.3 µs) don't match physical round-trip
  time at light speed for the stated heights (should be ~2.7/4.7 µs) — internally
  consistent in ratio, so likely an uncalibrated stock illustration.
- Slide 49: printed c2 = 1.438769×10⁻¹ cm·K is a typo; CODATA-derived c2 = hc/k_B =
  1.438769 cm·K exactly (drop the ×10⁻¹).
- Slide 57/59: slide prints "WP" where context makes clear it means "WV" (water vapor) —
  likely an abbreviation typo in the original deck.
- Slide 58: in-image satellite label reads "GMS-5" but the caption date is 2011 — GMS-5 was
  retired in 2003, so this is almost certainly a reused older stock image with only the
  caption updated.
- Slide 63: the slide's headline claim ("880x at 3.7 µm, 8.8x at 10.8 µm for 300K→780K") is
  NOT reproduced by direct Planck-law calculation using the lecture's own (verified)
  constants — two independent formulations agree with each other at ≈2932x / ≈18.6x, not
  with the slide. The qualitative teaching point (3.7 µm channel vastly more sensitive to
  hot spots) still holds and is reported as such, without silently "fixing" the printed
  numbers.
