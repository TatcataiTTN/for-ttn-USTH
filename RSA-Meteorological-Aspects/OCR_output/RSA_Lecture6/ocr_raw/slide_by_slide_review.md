# RSA Lecture 6 — Satellite Soundings (Atmospheric Profile Retrievals)
# Slide-by-slide review (method E), cross-checked against the text layer `pdftotext_page_NN.txt`
# Source: RSA_Lecture5_2_Soundings.pdf (18 pages, Thanh Ngo-Duc, USTH). File arrival order: 6th
# PDF received for this site, hence "Lecture 6" here, even though the title slide and outline
# slide (page 2) print the lecturer's own internal numbering "Lecture 5" / item "5. Satellite
# soundings" from his 5-part course outline. This is deliberately NOT renumbered to match the
# lecturer's internal scheme -- project convention is one PDF received = one lecture page,
# numbered by arrival (L1..L5 already cover that same 5-item outline across 5 decks; this 6th
# deck is new material -- radiative transfer / retrieval theory -- not previously covered).
# Page numbers below = PDF page numbers = slide-corner numbers (printed on every page but 1-2).
# Full narration/EN+VI text for every slide lives in build/lec6_data.py; this file focuses on
# what needed independent visual confirmation, verbatim questions, and source-error flags.

## CRITICAL finding (same trap as L3 slides 40/44, L4 slides 58/59, L5 slide 37)
**Slides 6, 7 and 9's text layers are thin/fragmentary** (pdftotext for slide 6 returns only the
two headings "Mathematical Derivation:" / "Integration over Path Length:" with no formulas at
all; slide 7 returns only "Optical depth & Transmittance"; slide 9 returns the explanatory
caption text but not the two boxed equations). All three looked like they might be near-empty or
caption-only slides from the text layer alone. **Viewed directly as rendered PNGs, all three
contain the actual embedded-image equations**, confirming this project's now-five-times-repeated
finding that a thin text layer is not evidence of thin content:
- Slide 6 (Beer-Bouguer-Lambert Law of Extinction): the real derivation box
  `dIλ = -κλ·ρ·Iλ·ds` (κλ = κλ,abs + κλ,scat), the integration
  `∫[Iλ(0)→Iλ(s)] dIλ/Iλ = -∫[0→s] κλ·ρ ds`, and the closed form
  `Iλ(s) = Iλ(0)·exp(-∫[0→s] κλ·ρ ds)`, plus the standard textbook extinction-column diagram
  (Iλ in at bottom, Iλ+dIλ out the top, κλ,abs/κλ,scat/ρ labelled on a thin slab of thickness ds).
- Slide 7 (Optical depth & Transmittance): the boxed definition
  `τλ(z1,z2) = ∫[z1→z2] κλ·ρ dz'`, the note that for an oblique path at zenith angle θ0,
  `ds = dz/cosθ0 = dz·secθ0`, the boxed transmittance `𝒯λ = Iλ(s)/Iλ(0) = exp(-τλ·secθ0)`, and
  the thin/thick classification (`τλ≪1`: `e^-τ ≈ 1-τ`; `τλ≫1`: `e^-τ → 0`) -- all present as
  real typeset equations, not placeholders.
- Slide 9 (Schwarzschild's Equation): the full derivation
  `dIλ = -κλ·ρ·Iλ·ds + κλ·ρ·Bλ(T)·ds` boxed, then the final boxed Schwarzschild form
  `dIλ/dτλ' = -Iλ + Bλ(T)` (with `dτλ' = κλ·ρ·ds`), each term hand-labelled with callout arrows
  ("the rate of change of spectral radiance Iλ per unit optical depth τλ' along the path of a
  radiation beam", "in-path thermal emission from local atmospheric gas at temperature T",
  "extinction of background radiation"), plus the lecturer's own printed question in red:
  "Q. When does adding an absorbing layer increase the outgoing radiance?"

No other slide had hidden content beyond what its text layer and/or visible chart already
showed -- all 18 pages were opened and viewed directly as rendered PNGs (not inferred from
pdftotext alone) specifically to rule this out, per this project's standing QA requirement.

## Page 1 — Cover
"Remote sensing of the atmosphere / Meteorological Aspects / Lecture 5. Atmospheric profile
retrievals", lecturer Thanh Ngo-Duc, Department of Space and Earth Sciences. (The lecturer's own
slide reads "Lecture 5" -- this is his internal numbering within a 5-part course outline, kept
verbatim in the narration as a direct quote; the site still calls this page L6.html / "Lecture 6"
per arrival-order convention -- see the CRITICAL-finding header note above.)

## Page 2 — Outline (same 5-item course outline as L1-L5, item 5 highlighted)
Identical outline text to the one repeated on L1-L5's own page 2/3: (1) satellite meteorology +
conventional soundings, (2) cloud classification, (3) image enhancement, (4) precipitation and
TCs, (5) satellite soundings (highlighted red on this slide, as this is the deck that covers it).
Confirms this deck is indeed the "satellite soundings" half of the shared course outline, not a
duplicate of any of L1-L5's own content -- genuinely new material (radiative transfer /
retrieval theory) not covered in any earlier deck.

## Page 3 — Vertical profile in the atmosphere (real NOAA GOES-16 ABI L2 retrieval)
Real two-panel chart, "Near Harvard Yard, GOES-16, 1 July 2024, 15 UTC archive hour": left panel
temperature (K) vs. pressure (hPa, 300-800 hPa, inverted axis), right panel relative humidity (%)
vs. pressure, same axis. Lecturer's own printed question (red): "? RH at 850 and 500 hPa". No
printed answer. **Read directly from the chart (approximate, as the lecturer's own slide gives
no digitized values)**: the RH curve is near its lowest-altitude peak around 80-85% close to
850 hPa, then falls sharply with a small local bump near ~550-600 hPa before dropping to roughly
10-15% near 500 hPa. Treated and labelled in build/lec6_data.py explicitly as an approximate
chart-reading exercise, not an exact transcription.

## Page 4 — What does the satellite measure? (Level 1b vs. Level 2)
Real GOES-16 spacecraft annotated photo (solar array, SUVI, magnetometer, EXIS, SEISS, GLM,
ABI labelled). Level 1b: ABI measures radiance in spectral bands. Level 2: a retrieval combines
infrared radiances with a forecast (background) to estimate temperature/humidity at many
pressures -- i.e., exactly the optimal-estimation machinery developed later on slide 18.

## Page 5 — Radiance and brightness temperature
Planck's law `Bν(T) = (2hν³/c²)·[1/(exp(hν/(kT))-1)]`, brightness-temperature definition
`Bν(TB) = Iν`. Bullet text: brightness temperature = temperature of a blackbody with the measured
radiance; inverse problem radiance→temperature; and the lecturer's own open question: "Several
layers can contribute to the same radiance. ? Temperature of which layer would you assign to
it?" No printed answer -- open/discussion question, treated as an essay exercise (no single
numeric answer exists; the real resolution is the weighting-function machinery of slides 13-14).

## Page 6 — Beer-Bouguer-Lambert Law of Extinction — SEE CRITICAL FINDING ABOVE
Full mathematical derivation, confirmed only by viewing the rendered image directly (text layer
has no equations at all). Real textbook-style 3-D extinction-column diagram present alongside.

## Page 7 — Optical depth & Transmittance — SEE CRITICAL FINDING ABOVE
Boxed optical-depth definition, oblique-path secant relation, boxed transmittance formula, and
optically-thin/-thick classification -- all equation content confirmed by direct image viewing.

## Page 8 — Exercise #1: Radiation passing through an aerosol layer
Full real exercise text with 5 numbered questions, I_λ(0)=100 W/m²/sr/μm, Δs=2 km,
ρ=5.0×10⁻⁵ kg/m³, κ_abs=1.5 m²/kg, κ_scat=3.5 m²/kg. Matches `data/verify/verify_lecture6.py`'s
"Exercise #1" section exactly (kappa_ext=5.0, tau=0.5, fraction=60.6531%, I_out=60.6531,
slant-at-60° optical depth=1.0 giving a smaller transmittance of 36.79% than the vertical
60.65%) -- 0 errors, verified two independent ways per the script's own output
(`data/verify/verify_lecture6_output.txt`).

## Page 9 — Schwarzschild's Equation for Emission & Transfer — SEE CRITICAL FINDING ABOVE
Full derivation and final boxed ODE form, callout-labelled, plus the lecturer's own printed
red question "Q. When does adding an absorbing layer increase the outgoing radiance?" (open
question, answered by reasoning from the Schwarzschild ODE / Exercise #2's own Q7 result: only
when the layer is warmer than the radiance it replaces, i.e. Bλ(T) > Iλ(0)).

## Page 10 — Exercise #2: Upwelling infrared radiation through an atmospheric layer
Full real exercise text with 7 numbered questions, I_λ(0)=Bλ(Ts)=10.0 W/m²/sr/μm (Ts≈300K),
Bλ(Ta)=6.0 W/m²/sr/μm (Ta≈265K), τλ=0.7. Matches verify_lecture6.py's "Exercise #2" section
exactly: T=0.4966, ε=0.5034, surface contribution at top=4.9659, layer's own emission=3.0205,
total measured (Schwarzschild solution, cross-checked by independent ODE step-integration)
=7.9863, τ→0 limit→≈10.0 (surface only), τ→∞ limit→≈6.0 (layer's own emission only), and the
same-temperature invariance (Ba==Iin ⇒ measured radiance == Iin for any τ, confirmed numerically
for τ=0.1/0.7/2/5) -- 0 errors.

## Page 11 — Infrared and microwave channels (real channel/gas/signal table)
Real 5-row table: ABI 10.3µm (water vapour, weak, surface-dominated); ABI 6.2/6.9/7.3µm (water
vapour, overlapping layers); IR near 15µm (CO2, constrains temperature); microwave near 60GHz
(O2, different opacities sample different depths); microwave near 183GHz (water vapour, line
wings vs. centre give different moisture sensitivities). Source credited: CIMSS ABI band guides,
NOAA STAR ATMS and Solheim et al. (1998). Lecturer's own printed question: "Which channels would
you combine to separate temperature from moisture?" -- open question, no printed answer; treated
as an essay exercise (answer: pair a temperature-sounding channel insensitive to moisture, e.g.
CO2 ~15µm or O2 ~60GHz, with a moisture-sensitive channel insensitive to temperature structure,
e.g. 183GHz or 6.7µm water vapour, so the two can be solved for independently).

## Page 12 — Emission and absorption in one layer + Exercise #3 (microwave)
Real boxed formula `I_out = t·I_in + (1-t)·Bν(T)` under LTE + negligible-scattering assumptions,
then the microwave Rayleigh-Jeans brightness-temperature form `TB,out = t·TB,in + (1-t)·T`.
Exercise #3 text: a layer at 260K above a background TB_in=290K, compute TB_out for t=0.7 and
t=0.2, plus the open follow-up "What if the background were colder than 260K?" (red, no printed
answer). Matches verify_lecture6.py's "Exercise #3" section exactly: t=0.7→TB_out=281.0K,
t=0.2→TB_out=266.0K; cold-background case (TB_in=240K, colder than the 260K layer) verified
numerically to flip the correction's direction -- the layer *warms* the apparent TB in that case
(246.0K at t=0.7, 256.0K at t=0.2) rather than cooling it -- 0 errors.

## Page 13 — Where does most radiation come from?
Real hand-drawn-style 3-curve diagram (height vs. contribution-to-emission-to-space), the classic
"dense low air emits strongly but is absorbed above; high air has too little gas to emit" argument,
credited J. R. Eyre, ECMWF, "Inversion methods for satellite sounding data", Fig. 2. Lecturer's
own printed question (red): "Which layer combines enough emission with enough transmission to
space?" -- open question, no printed answer; answered by reasoning (an intermediate layer,
neither surface-level (fully reabsorbed above) nor top-of-atmosphere (too little mass to emit)) --
this directly motivates the weighting-function definition on the next slide.

## Page 14 — From transmission to a weighting function
Real 2-panel reference chart (J. R. Eyre, ECMWF, Fig. 1; relabelled in the lecturer's own caption
as using K(z) for what this slide calls Wν(z)): transmission-to-space τ(z) on the left, weighting
function K(z)/Wν(z) on the right, 3 overlapping curves each, vs. pressure (mb) and scale-height z.
Boxed formulas `Wν(z) = dtν/dz = αν·tν` and `Cν(z) = Bν[T(z)]·Wν(z)` (contribution to radiance per
unit height).

## Page 15 — How much vertical detail can we see? (AMSU weighting functions)
Real reference figure (J. R. Eyre, ECMWF, Fig. 4, "Normalised AMSU weighting functions"): 14
labelled AMSU-channel curves (dashed/solid/dotted variants) peaking at different pressures from
~0.1 mb to ~1000 mb, heavily overlapping. Lecturer's own printed question (red): "Q. Choose two
curves that would help distinguish upper and lower warming." -- open question, no printed answer;
answered by reasoning (pick two channels whose weighting-function peaks are clearly separated in
altitude, e.g. one peaking near the surface/lower troposphere and one peaking in the upper
troposphere/lower stratosphere).

## Page 16 — Microwave absorption by H2O and O2 (real Solheim et al. 1998 chart)
Real log(absorption, dB/km) vs. frequency (10-80 GHz) chart, 2 pressure levels (500 mb, 1013 mb),
separate curves for water vapour, oxygen, cloud liquid water, and "total", plus the "radiometer
tuning ranges" thick-line overlay. Source credited: Solheim et al. (1998), Radio Science, Fig. 1
(same reference as the slide-11 table). Lecturer's own instruction (red, not phrased as a Q but
functionally an exercise): "Find the water vapour line near 22 GHz and the oxygen band near
60 GHz." -- a real, directly-readable find-the-feature task on the real chart (both features are
clearly visible local maxima at the stated frequencies).

## Page 17 — The forward and inverse problems
Boxed `y = F(x) + ε`. State x = temperatures and moisture at selected pressures (may include
surface properties); forward model F predicts channel observations; ε includes instrument noise
+ model limitations. Forward problem: "Given a profile, what would the instrument measure?"
Inverse problem: "Given the measurements, which profiles are plausible?" -- both definitions
printed directly on the slide, not open questions; kept verbatim.

## Page 18 — How optimal estimation balances errors
Boxed `r = y - F(x)`, `δ = x - xa`, and the cost function `J(x) = rᵀ·Se⁻¹·r + δᵀ·Sa⁻¹·δ`. Bullet
text: Se (observation-error covariance) sets the mismatch penalty; Sa (prior covariance) sets the
penalty for moving from the background profile xa. Lecturer's own printed question (red): "If an
observation becomes noisier, should its residual count more or less?" -- open question, no
printed answer; answered by reasoning (noisier ⇒ larger Se ⇒ smaller Se⁻¹ ⇒ that residual's
contribution to J shrinks ⇒ it counts for LESS; the optimal estimate down-weights noisy channels).

## Summary / discrepancies found
No transcription errors, truncated equations, or OCR-garbled formulas were found anywhere in
this 18-page deck once all pages were viewed directly as rendered images (not just their text
layers). The only "discrepancy" worth flagging is informational, not an error: the deck's own
cover/outline slides use the lecturer's internal "Lecture 5" / outline-item-5 numbering, which
this site deliberately does not follow (see the note after the page-count line at the top of
this file) -- this is documented, not corrected, since it is the lecturer's own authored text.
