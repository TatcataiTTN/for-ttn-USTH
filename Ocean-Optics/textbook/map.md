# map.md — lecture sections → textbook pages (all under https://oceanopticsbook.info/view/)

| Lecture slides | Topic | Textbook page(s) used | What we took from it |
|---|---|---|---|
| 5, 17–19 | RTE, a, β, b, c, additivity | `radiative-transfer-theory/radiative-transfer-equations`, `…/level-2/the-scalar-radiative-transfer-equation`, `inherent-and-apparent-optical-properties/inherent-optical-properties` | Definitions of IOPs; the RTE in standard form (no 2π factor in front of the in-scattering integral) |
| 14–16 | Case 1 / Case 2, optical classes | `inherent-and-apparent-optical-properties/classification-schemes` | Morel & Prieur 1977 quote; modern Case 1/Case 2 definitions; Jerlov and Forel–Ule types |
| 20–27 | Pure water | `optical-constituents-of-the-ocean/water`, `scattering/physics-scattering` (Einstein–Smoluchowski section), `absorption/absorption-by-oceanic-constituents` | n(S,T,λ) of Quan & Fry; Einstein–Smoluchowski VSF; β(90°, 546 nm) = 0.869×10⁻⁴ m⁻¹ sr⁻¹ (ρ = 0.031) vs Morel 1974 ≈ 0.83×10⁻⁴ |
| 28–34 | Phytoplankton absorption | `optical-constituents-of-the-ocean/phytoplankton`, `absorption/absorption-overview` | pigments, in-vivo spectra, package effect (text only) |
| 35–38 | NAP | `optical-constituents-of-the-ocean/non-algal-particles-nap` | exponential NAP spectrum |
| 39–45 | CDOM | `optical-constituents-of-the-ocean/colored-dissolved-organic-matter` | a_g(λ) = a_g(λ_ref)·exp(−S_g(λ−λ_ref)), S_g ≈ 0.014 nm⁻¹ (0.007–0.026) |
| 46–58 | Particle scattering | `scattering/scattering-overview`, `scattering/physics-scattering`, `optical-constituents-of-the-ocean/level-2/particle-size-distributions`, `scattering/petzolds-measurements` | Mie/Rayleigh regimes; Junge distribution (dN/dlogD ∝ D⁻³ ⇔ n(D) ∝ D⁻⁴); refractive-index ranges (phytoplankton 1.01–1.09, detritus/inorganic 1.15–1.20) |
| 59–62 | Measuring IOPs | `inherent-and-apparent-optical-properties/measuring-iops`, `absorption/measurement-of-absorption` | instrument families |
| 63–84 | IOP ↔ biogeochemistry | `optical-constituents-of-the-ocean/level-2/classic-iop-model-case-1-water`, `…/new-iop-model-case-1-water`, `scattering/level-2/chlorophyll-fluorescence` | Case-1 IOP models as a function of Chl; fluorescence |
| — (not in slides) | Light field, AOPs | `inherent-and-apparent-optical-properties/apparent-optical-properties`, `…/reflectances`, `…/k-functions`, `remote-sensing/measures-of-reflectance`, `remote-sensing/ocean-color`, `remote-sensing/terminology`, `photometry-and-visibility/level-2/the-secchi-disk` | K_d ≡ −d ln E_d/dz; E_d(z) = E_d(0)exp(−∫K_d dz′); R = E_u/E_d; R_rs = L_w/E_d (sr⁻¹); Secchi depth z_SD = Γ/(K_dv + c_v) (Γ ≈ 6–9, 8 default), Lee et al. (2015) z_SD = γ/(2.5 K_d(λ_min)); c > K_d |
| 85–120 | Platforms | none (course material only) | not covered by the textbook crawl |

Pages that did not give what their URL suggested: `scattering/level-2/mie-theory-*` (three URLs) all returned the Henyey–Greenstein page, so we did not use them.
Not found in the pages we crawled: an explicit "R ≈ f·b_b/(a+b_b)" statement. We therefore label that relation "classical result (Gordon et al. 1975; Morel & Prieur 1977), not verified on the crawled textbook pages".

## Additional pages (added 2027-01-01 for the question-tier audit; all under https://oceanopticsbook.info/view/)

Downloaded because the tier audit (`notes/question_tiers_report.md`) found topics where lecture-based questions are thin or where an answer needed a textbook anchor. Raw HTML in `raw/`, text in `text/`, same `view_<path with underscores>` naming.

| Lecture / deck pages | Topic | New textbook page | What it can support |
|---|---|---|---|
| RS intro p3, IOP–AOP p8–9 | radiance, irradiance, cosine weighting | `light-and-radiometry/geometrical-radiometry` | E_d = πL_o for isotropic radiance (rs1-E01, lt1-007) |
| RS intro p7 | Planck, Wien, Stefan–Boltzmann; Sun | `light-and-radiometry/level-2/blackbody-radiation` | σT⁴ and the Sun's equivalent temperature T = 5,782 K (rs1-E03) |
| RS intro p19–22 | atmospheric correction problem, terms L_t, L_atm, L_surf, L_w | `atmospheric-correction/the-atmospheric-correction-problem`, `atmospheric-correction/problem-formulation` | decomposition of the TOA signal (RS3 questions) |
| RS intro p21–22 | algorithm steps, whitecaps, glint, aerosol type | `atmospheric-correction/level-2/algorithm-introduction`, `…/whitecaps`, `…/sun-glint`, `…/aerosols` | whitecap and glint terms, aerosol models, why the black-pixel step needs aerosol type |
| Bio-optical p1–4, 7, 13; RS intro p23–24 | forward vs inverse problem, algorithm families | `remote-sensing/inverse-problems` | why inversion is non-unique; empirical vs semi-analytical |
| Marine Optics 63–84; Bio-optical p3–7 | Chl–IOP models | `optical-constituents-of-the-ocean/level-2/commonly-used-models-for-iops-and-biogeochemistry` | list of published IOP/AOP models and their limits |
| Marine Optics 14–16, 45, 58 | Case 2 / shelf-sea optics | `optical-constituents-of-the-ocean/level-2/optical-properties-of-shelf-seas-and-estuaries` | minerals + CDOM + phytoplankton in shelf seas |
| Marine Optics 12 | air bubbles as optical constituent | `optical-constituents-of-the-ocean/air-bubbles` | bubble clouds under breaking waves; effect on scattering |
| Marine Optics 75–80, 97–98 | CDOM fluorescence (sensors on floats, gliders) | `scattering/level-2/cdom-fluorescence` | CDOM fluorescence scattering coefficient and its use |
| IOP–AOP p17 | above-water measurement, removing sky reflection | `remote-sensing/level-3/surface-reflectance-factors` | ρ factors for R_rs = (L_t − ρL_sky)/E_d |

Fetched but discarded: `radiative-transfer-theory/level-3/surface-transmission-factors` (only links to data files, no teaching text; removed from `raw/` and `text/`). The hoped-for anchor for the IOP–AOP p16 transfer factor (1−ρ)/n_w² is therefore still missing from the textbook pages we hold.
