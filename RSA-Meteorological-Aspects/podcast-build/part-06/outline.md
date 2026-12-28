# Part 06 outline — RSA Lecture 6: Satellite Soundings / Atmospheric Profile Retrievals

Source: `build/lec6_data.py` (18 slides, `lectures/img/L6/001.webp`..`018.webp`). Quiz bank: `data/bank.json`, `lec == "L6"` → 33 MCQ + 3 essay.

## SESSION 1 — Planck, brightness temperature, Beer-Bouguer-Lambert, optical depth, Exercise 1 (slides 1-8)
Topics: intro, planck, beer-lambert, optical-depth, exercise1
Target: ~35 min
- Slide 1-2: cover + outline (numbering note: site's L6 = lecturer's internal "Lecture 5", item 5 of his 5-part course)
- Slide 3: real GOES-16 sounding retrieval (Harvard Yard, 1 Jul 2024) — RH-reading exercise
- Slide 4: Level 1b (radiance) vs. Level 2 (retrieval)
- Slide 5: Planck's law, brightness temperature definition, "which layer's temperature" open question
- Slide 6: Beer-Bouguer-Lambert law — full derivation dI = -κ·ρ·I·ds → closed form
- Slide 7: optical depth τ, transmittance T=exp(-τ·secθ), thin/thick classification
- Slide 8: Exercise #1 — aerosol layer, 5 parts, verified numbers

## SESSION 2 — Schwarzschild's equation, Exercise 2, channels, emission in a layer, Exercise 3 (slides 9-12)
Topics: schwarzschild, exercise2, channels, emission, exercise3
Target: ~38 min
- Slide 9: Schwarzschild's equation derivation + "when does adding a layer increase outgoing radiance" open question
- Slide 10: Exercise #2 — upwelling IR through one layer, 7 parts, verified numbers, two limits + same-temperature invariance
- Slide 11: IR/microwave channel table (CO2, H2O, O2 bands) + channel-combination open question
- Slide 12: emission/absorption in one layer (Rayleigh-Jeans TB form) + Exercise #3 — microwave layer, verified numbers + cold-background sign flip

## SESSION 3 — Weighting functions, AMSU channels, microwave absorption spectrum (slides 13-16)
Topics: weighting-function, amsu, microwave-abs
Target: ~27 min
- Slide 13: "where does radiation come from" — 3-curve diagram, open question
- Slide 14: weighting function W(z)=dt/dz, contribution curve C(z)=B[T(z)]·W(z)
- Slide 15: AMSU 14-channel weighting functions, channel-pair-selection open question
- Slide 16: microwave absorption spectrum (H2O 22 GHz line, O2 60 GHz band)

## SESSION 4 — Forward/inverse problem, optimal estimation (slides 17-18)
Topics: forward-inverse, optimal-estimation
Target: ~20 min
- Slide 17: forward problem vs. inverse problem, y = F(x) + epsilon
- Slide 18: cost function J(x) = r^T Se^-1 r + delta^T Sa^-1 delta, "noisier observation" open question

All 18 slides covered, no gaps. Checkpoints: skip Session 1 boundary (insert after Session 1 end / start of Session 2, per template convention of skipping the very first session), spread 33 MCQ into checkpoints of 3-4 at Session 2/3/4 boundaries plus mid-session splits as needed; 3 essay questions as one "further practice" block at the end.
