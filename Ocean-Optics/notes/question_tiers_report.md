# Question tier audit — report

Companion to `question_tiers.json` (321 items = 274 MCQ + 47 essays, 18 question banks). Produced 2027-01-01 by reading every question, its explanation and `src`, and checking each claim against the evidence: `notes/figures_notes.md` and the OCR text of the 120-slide Marine Optics deck (`../OCR_output/optique/text/clean.txt`), slide images (`course2/mo_render/s-NNN.png`) and deck renders (`course2/render/rsi|iop|bio/s-NN.png`), the extracted text of the RS-intro / IOP-AOP / bio-optical decks (`course2/text/*.txt`), the film transcripts (`course2/video/part*.txt`), the lecturer-supplied O'Reilly & Werdell (2019) paper, and `textbook/text/*.txt` (48 pages after this audit).

## 1. Rules used

- **Tier 1** = the fact, formula or figure the question tests is printed or shown on a lecturer deck page. Numeric drills whose formula is on a slide stay tier 1 but are flagged `calc: true` (35 items; the numbers are invented, the formula is the slide's). Each item has a `basis` field: `slides` (274), `film` (18, module V: lecturer-provided film, not slides), `paper` (3, O'Reilly & Werdell 2019 Table 6: bo1-009, bo1-010, bo1-E02). If you want a strict "slides only" tier 1, filter `basis == "slides"`.
- **Tier 2** = only the textbook passage supports the answer (a short quote is in `evidence`).
- **Tier 3** = own derivation, own computation (Mie code), external knowledge, or not exam content.
- Upgrades: an item wins the lowest tier number for which real support exists (a textbook-labelled item whose content is also on a slide is tier 1).
- Item ids follow `write_bank`: `<module>-NNN` (1-based order in the bank) and `<module>-ENN`.
- The `origin` field is `bo_sung` for all 321 items (no `goc`), so it carries no information; the only provenance is the free-text `src`.

## 2. Counts per tier per module

Columns: MCQ+essays; tier 1 / 2 / 3; "slides" = tier-1 items whose basis is slides; "calc" = tier-1 applied-calculation items; T3% = share of tier 3.

| id | module | items | T1 | T2 | T3 | T1 slides | T1 calc | T3% |
|---|---|---|---|---|---|---|---|---|
| p0 | Big 12 | 14+2 | 14 | 1 | 1 | 14 | 2 | 6% |
| rs1 | RS1 | 15+3 | 18 | 0 | 0 | 18 | 2 | 0% |
| rs2 | RS2 | 15+3 | 17 | 0 | 1 | 17 | 3 | 6% |
| rs3 | RS3 | 15+3 | 18 | 0 | 0 | 18 | 1 | 0% |
| rs4 | RS4 | 16+3 | 19 | 0 | 0 | 19 | 0 | 0% |
| ma | A Light & IOPs | 19+3 | 20 | 2 | 0 | 20 | 2 | 0% |
| mb | B Pure water | 15+2 | 15 | 2 | 0 | 15 | 4 | 0% |
| mc | C Absorption | 16+2 | 17 | 0 | 1 | 17 | 3 | 6% |
| md | D Particle scattering | 15+2 | 14 | 1 | 2 | 14 | 2 | 12% |
| me | E Measuring IOPs | 10+2 | 9 | 3 | 0 | 9 | 1 | 0% |
| mf | F IOPs & biogeochem | 18+3 | 21 | 0 | 0 | 21 | 4 | 0% |
| lt1 | L1 Light field | 16+3 | 19 | 0 | 0 | 19 | 3 | 0% |
| lt2 | L2 Reflectance | 14+3 | 16 | 0 | 1 | 16 | 1 | 6% |
| mg | G Textbook light field | 14+2 | 7 | 9 | 0 | 7 | 2 | 0% |
| bo1 | BO1 Algorithms | 16+3 | 17 | 0 | 2 | 14 | 2 | 11% |
| bo2 | BO2 Validation | 14+3 | 17 | 0 | 0 | 17 | 2 | 0% |
| vf | V Film guide | 15+3 | 18 | 0 | 0 | 0 | 0 | 0% |
| mh | H Platforms | 17+2 | 19 | 0 | 0 | 19 | 1 | 0% |
| **all** | | 274+47 | **295** | **18** | **8** | 274 | 35 | 2% |

Overall: **295 tier 1 (92 %), 18 tier 2 (6 %), 8 tier 3 (2 %)**. By kind: MCQ 252 / 15 / 7, essays 43 / 3 / 1.

Tier 3 items: mc-006, md-007, md-013, rs2-010, lt2-004, bo1-008, bo1-011, p0-E02.
Tier 2 items: ma-011, ma-E02, mb-014, mb-015, md-012, me-007, me-008, me-E02, mg-002, mg-006, mg-007, mg-009, mg-010, mg-011, mg-012, mg-013, mg-E02, p0-014.

## 3. Wrong, over-credited or unsupported source labels

| # | Item(s) | Problem | Action |
|---|---|---|---|
| 1 | all 321 | `origin` is `bo_sung` everywhere; no `goc` item exists. Not usable to tell who wrote what. | use `question_tiers.json` instead |
| 2 | mg-014 | Labelled "classical result, NOT on the crawled textbook pages" (=> generated). But R_rs ∝ b_b/(a+b_b) is on IOP-AOP slides 18-19 (R_rs = 0.54 (f/Q) b_b/a; R_rs = f'/Q · b_b/(a+b_b)) and bio-optical p2, p7 ("R_rs ~ b_b/a"). | 3 -> 1 |
| 3 | mg-001, mg-003, mg-004, mg-005, mg-008, mg-E01 | Labelled textbook-only, but the AOP definition (IOP-AOP p12), K_d = (1/E_d) dE_d/dz and Lambert-Beer (p14), R = E_u/E_d (p11, p16) and R_rs in sr⁻¹ (p16) are on the lecturer's slides. Note slide 14 prints K_d without the minus sign. | 2 -> 1 |
| 4 | ma-011 | "Lecture slide 14; Textbook". Slide 14 only draws the P-Y-S triangle (Morel & Prieur 1977); the tested definition (Gordon & Morel 1983) is textbook-only. | 1 -> 2 |
| 5 | ma-E02 | Second half (why E_d is a poor AOP, cloud changes E_d by an order of magnitude) is textbook-only. | 1 -> 2 |
| 6 | me-007, me-008, me-E02, p0-014 | T = e^(-cL) / c = -ln T / L is attributed to "slide 60 (principle)", "slides 5, 60" and "Big 12 F1". No slide prints it (slide 60 shows only the C-star drawing; slide 5 is the RTE). It is textbook measuring-iops Eq. 3. p0-014 has no slide anchor at all. | 1 -> 2 |
| 7 | mf-016 | Explanation says "13 Mar 2008 data"; slide 80 is titled MARCH 16, 2008 (checked on the image). | fix text |
| 8 | rs2-010 | Answer "thermal emission or microwaves" contradicts the cited page 15 ("Some PS can operate at night (in the NIR)"); the explanation admits it. | 1 -> 3 |
| 9 | mc-006, md-007, md-013 | Answers are numbers from our own code (sphere closed form Q*_a; Mie exponent -1.01; b_bp/b_p 0.0024 / 0.0152 / 0.0367) under labels that also cite slides 33, 49/68, 71. The slides give only the concept or the trend. Labels mention "home-made", so they are honest, but the items are not slide questions. | tier 3 |
| 10 | lt2-004 | Slide 16 shows Tr = (1-ρ)/n_w² = 0.54 but not why (refraction widens the solid angle; n² law). | tier 3 |
| 11 | bo1-008 | "Why OC4 uses the maximum ratio": page 12 shows which band wins, not the signal-to-noise motivation (explanation says "standard motivation"). | tier 3 |
| 12 | bo1-011 | Gohin et al. (2002) OC5 is in no supplied file; only the O'Reilly & Werdell half is verifiable. | tier 3 |
| 13 | p0-E02 | Meta question about this site's own coverage table. | tier 3 |
| 14 | mg-011 | Second label "Lecture slide 4" is tangential: slide 4 only mentions Secchi-depth data, the formula is textbook. | tier 2, note |
| 15 | ma-017 | "Why does the lecture say ..." over-claims: no sentence on slides 14/65 says it; it is an inference from the triangle and slide 65. | tier 1, note |
| 16 | mh-003 | "flips to a vertical position" is visible in the two photos of slide 91, the caption does not say it. | tier 1, note |
| 17 | rs2-009, rs2-003, rs4-012, rs1-E03 | Small external inputs: the ocean-colour radiometer is not named on p15 (inference from the p14 tree); Kepler numbers need Earth radius/GM; 1/f² ionospheric ratio; Sun 5778 K (the last one is now backed by the new textbook page `blackbody-radiation`: 5,782 K). | tier 1, note |
| 18 | p0 (all 16) | `src` is "Big 12 · K1 ..." with no slide number; slide numbers exist only in the explanation. Hard to audit. | add slide numbers to `src` |
| 19 | bo1-009, bo1-010, bo1-E02 | Coefficients come from the supplied paper, not from a slide page. | tier 1, basis `paper` |
| 20 | module V (18 items) | Source is the film, not slides. | tier 1, basis `film` |

Everything else checked out: all other slide/page numbers cited in `src` match the slide content (including the numeric values read from graphs, spot-checked on the images for slides 35, 80, 91 and on RS p4, 8, 13, 14, 21, 25, 27, 37, IOP-AOP p3, 9, 11, 14, 16, 19, 20, 22, bio-optical p4, 6, 7, 11, 12, 13, 14, 15, 17). All numeric answers were recomputed and agree.

## 4. Over-reliance on tier 3 (and tier 2)

- No module is over-reliant on tier 3. Highest share: D Particle scattering 2/17 (12 %, own Mie numbers), BO1 2/19 (11 %); C, RS2, L2, Big 12 have 1 item (6 %).
- Tier 2 is concentrated in **G Textbook light field (9 of 16, 56 %)**, which is by design, and in E Measuring IOPs (3 of 12: the Beer-Lambert items). After the upgrades G keeps only the textbook-only items (AOP stability, a ≤ K_d μ_d ≤ c, penetration depth, Secchi, Case 1/2 spectra).
- Tier-1 calc drills (35) are a risk of inflating "slide-derived" counts: B Pure water and F IOPs have 4 each.

## 5. Where tier 1 is thin: slides with no question yet

Coverage = slides cited in `src` (or named in `evidence` for Big 12) of tier-1 slide-based items. "No question" = not cited anywhere; "narrow" = not the target of any MCQ citing <= 3 slides.

| Deck | slides/pages | cited by a tier-1 item | no question at all | no narrow MCQ (only essays/ranges or nothing) |
|---|---|---|---|---|
| Marine Optics | 120 | 99 | 1, 6, 13, 27, 67, 69-70, 86-90, 92-93, 95-96, 99-100, 116-118 (21 slides) | add 3, 8-9, 30-31, 36-37, 39-40, 50, 55-56, 73, 79, 106, 112 |
| RS intro | 50 | 36 (+5 only in explanations) | 5, 10, 14, 20, 23-24, 26, 32-33 (plus 29, 38, 41-43 only in an explanation) | add 49 |
| IOP-AOP | 24 | 17 | 1, 8, 15, 23-24 (plus 4, 10 only in an explanation) | add 5 |
| Bio-optical | 18 | 13 | 2, 9-10, 13 (plus 8 only in an explanation) | — |

### Prioritized topics needing new slide-based questions

**Priority A: science content of the main lecture (most likely exam material), missing or only in essays**

1. Particle size and spectral slope, MO slides **50** (Babin et al. 2003: measured b_p spectrum flatter than λ⁻¹), **69-70** (η versus median volume diameter; attenuation slope γ, mean diameter and Junge exponent versus depth at UPW/DYF/MIO), **67** (c_p tracks particle number: ac-9 vs HIAC counter), **55-56** (culture tables: b_bp/b_p 0.0035-0.029, not set by size alone).
2. **Slide 79** (Loisel & Morel 1998: c_p vs Chl, photo-adaptation, c_p* lines, Chl-c_p link not unique across depth) and **slide 73** (a_p, a_phy relations; image only).
3. Absorption spectra slides **30-31** (taxa: Synechococcus phycoerythrin shoulder near 550 nm, Prochlorococcus, diatoms), **36-37** (a*_nap spectra, mineral a*_m), **39-40** (CDOM photos, colour analogy), **27** (clearest waters vs Crater Lake; R about 0.1 near 400 nm).
4. Introduction slides **1, 3, 6, 8, 9, 13** (why ocean optics matters; ocean colour as an Essential Climate Variable; biological pump; the course outline and that part 3 "light field" has no slides). Cheap, safe marks.

**Priority B: platform slides (module H has 19 items but none on these)**

5. **86-90, 92-93, 95-96, 99-100** (ship sampling, CTD-rosette, shipboard filtration, COOL coastal observatory, float deployment, gliders in the field), **106** (river-mouth observing system with geostationary ocean colour + gliders), **112** (glider b_bp section, saw-tooth sampling), **116-118** (BGC-Argo web viewer: variables shown).

**Priority C: RS-intro deck (module RS1-RS4 has 15-16 MCQ each but misses these pages)**

6. RS **5** (RTE, as MO slide 5), **10** (aerosol/cloud crystal diversity), **14** (sensor classification tree), **20** (noise-equivalent radiance per sensor and band), **23-24** (bio-optical algorithm approaches: empirical vs semi-analytical; a and b_bp from R_rs), **26** (products 1979-2008; why they multiplied: R_rs ~ b_b/a), **29** (POC validation ratios 1.13 / 1.22 / 0.94, ΔPOC/POC about 40 %), **32-33** (PHYSAT dominant-group maps; polarisation introduction), **38, 41-43** (POLDER over ocean: Rio de la Plata and Barents Sea maps of R_rs, polarised R_rs, P at 670 nm), **49** (altimetry applications: only an essay).

**Priority D: IOP-AOP and bio-optical decks**

7. IOP-AOP **1, 4-5** (colour story: only in essay lt1-E03), **8, 10** (radiometry elements and RTE repeated), **15** (IOCCG schematic of E_d absorbed/scattered, b_b leading to L_u), **23-24** (practical session questions 1.1-1.4: effect of NAP 1 -> 100 g m⁻³ on a, b_b, R; Chl raising the wavelength of maximum reflectance).
8. Bio-optical **2** (products timeline), **8** (two-step POC), **9-10** (SeaWiFS Chl maps, "historical product"), **13** (OC3 formula; neural-network alternatives: R_rs → NN → Chl; IOP + R_rs → NN → Chl, trained on NOMAD).

## 6. New textbook pages (task 3)

14 pages kept (`textbook/raw/*.html`, `textbook/text/*.txt`, listed in `textbook/map.md` and `LICENSE_NOTES.md`; `robots.txt` allows `/view/`; 15 requests, >= 1.3 s apart, User-Agent `study-notes-bot`):

1. `light-and-radiometry/geometrical-radiometry` (E_d = π L_o isotropic)
2. `light-and-radiometry/level-2/blackbody-radiation` (σT⁴, Sun 5,782 K)
3. `atmospheric-correction/the-atmospheric-correction-problem`
4. `atmospheric-correction/problem-formulation`
5. `atmospheric-correction/level-2/algorithm-introduction`
6. `atmospheric-correction/level-2/whitecaps`
7. `atmospheric-correction/level-2/sun-glint`
8. `atmospheric-correction/level-2/aerosols`
9. `remote-sensing/inverse-problems`
10. `optical-constituents-of-the-ocean/level-2/commonly-used-models-for-iops-and-biogeochemistry`
11. `optical-constituents-of-the-ocean/level-2/optical-properties-of-shelf-seas-and-estuaries`
12. `optical-constituents-of-the-ocean/air-bubbles`
13. `remote-sensing/level-3/surface-reflectance-factors`
14. `scattering/level-2/cdom-fluorescence`

Discarded after download: `radiative-transfer-theory/level-3/surface-transmission-factors` (links to data files only). The textbook has no page on floats, gliders or other platforms, so Priority B has to be built from the slides alone.
