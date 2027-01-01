# Critical review of the walkthrough exercises (mo1-mo8 in full; rs3, lt2, bo1 sampled)

Reviewer role: a demanding Ocean Optics lecturer. No lecture file was edited. Method: all 120 Marine Optics slides (186 exercises) were read in the .py sources; 10 slide images were opened to check "read from graph" claims (23, 34, 43, 45, 53, 58, 64, 66, 68, 74, 77 and IOP slides 18-19); about 40 numerical answers were recomputed independently in Python (not via `chk`). EN and VI were compared automatically for every number in every question and solution of the 11 lectures: no real mismatch (only one stray number "2.30" present in the EN text of mo2 S23 E3 and absent from the VI text).

## Tóm tắt tiếng Việt (10 dòng)
1. Toán số học nhìn chung ĐÚNG: gần 40 đáp số tính lại độc lập đều khớp, EN và VI khớp nhau về số liệu.
2. Có 3 lỗi thật: mo2 S23 bài 3 (đáp số 2,28 nhưng lời giải và phép tính đúng là 2,295); mo5 S68 bài 1 (đáp số in "3,5+0,5=3,98" vô nghĩa, lời giải là 3,999); mo3 S33 bài 1 (dùng a*sol của riêng chlorophyll a = 0,03 thay vì của toàn bộ sắc tố 0,05-0,09 nên kết quả thấp 2-3 lần).
3. Có 2 chỗ vật lý sai hoặc gây hiểu lầm: mo5 S68 bài 3 (nói hạt lớn chi phối diện tích khi dốc Junge 3,14 > 3; thực ra hạt nhỏ chi phối) và mo5 S64 bài 1 (đáp số 8 cho hạt nhỏ, trong khi Rayleigh thật là 64 trên mỗi hạt).
4. Khoảng 10 ghi chú "why" khẳng định "câu này hay thi / luôn thi" (mo1 S7, S14, S19; mo3; mo6; mo7; bo1; rs1...). Vì không có đề mẫu, phải xóa hoặc đổi sang "quan trọng vì...".
5. Mâu thuẫn nội bộ: mo3 S45 kịch bản nói "cực tiểu Case 1 do nước quyết định" nhưng bài tập chứng minh 83 % hấp thụ không phải nước; mo4 S58 dùng b_w(400)=0,005 trong khi mo2 đã tính 0,0076 (chia ra 4,2 % chứ không phải 2,8 %).
6. Thiếu dạng bài: gần như không có chứng minh/suy dẫn, không có bài nhiều bước ghép các slide (chỉ ~8/186), không có bài phê bình mô hình, vẽ phác phổ, so sánh hai nguồn số liệu.
7. Tỉ lệ bài "concept": mo1 71 %, mo7 63 %, mo3 55 %, mo8 48 %, còn mo2/mo4/mo5 chỉ 19-22 % (nặng tính toán). Tổng MO: 82/186 = 44 %.
8. Khoảng 25-30 bài số học quá dễ hoặc chỉ "đệm" (đổi ngày, đổi feet sang mét, đồng 1 euro, tổng 3 số bằng 7959, 1-R² ...), tập trung ở mo7, mo8.
9. Độ khó lệch về dễ: chỉ ~6 % bài từ 3 bước trở lên; gần như không có bài khó kiểu thi tự luận (suy ra, tính ngược, ước lượng sai số).
10. Đề xuất: sửa 3 lỗi, bỏ 10 câu "hay thi", thêm ~10 dạng bài mới (chuỗi Chl->a(lambda)->Rrs, suy dẫn Beer-Lambert từ RTE, so sánh mô hình nước tinh khiết, đọc đồ thị có ngưỡng sai số...).

---

## 0. Overall verdict

- Numerics are reliable. Every recomputed value matched (list in section 6). The main risk is not arithmetic but (a) three wrongly printed or wrongly conceived answers, (b) exercises that teach a physically questionable statement copied from the slide without a warning, (c) "exam prediction" sentences, (d) an exercise bank that is too easy and too conceptual for an exam of this level, with almost no multi-step problems that combine slides.
- Honest features worth keeping: most "read from graph" exercises say "values read from the graph, +/-30 %"; invented numbers are mostly labelled "ours"; the file flags the RTE 2 pi factor and the Rayleigh D^6 issue. That honesty is good.

---

## 1. ERRORS (must fix)

### E-1. mo2 slide 23, exercise 3: printed answer disagrees with solution and with the correct value
- Answer shows `(550/450)^4.32 = 2.38 -> (550/450)^4.14 = 2.28`. Recomputed: (550/450)^4.14 = 2.2951. The solution text and the chk say 2.295 (ratio 2.30, change -3.6 %). So the displayed answer "2.28" is wrong.
- Fix: replace `2.28` by `2.30` (or `2.295`) in the answer formula. Also the VI solution lacks the "(ratio 2.30)" fragment, harmless.

### E-2. mo5 slide 68, exercise 1: garbled answer for the refined Junge relation
- Answer prints `xi = 4.00 and 3.5+0.5 = 3.98`. The solution and chk give 4.00 - 0.5 exp(-6) = 3.9988 (about 3.999). "3.5+0.5=3.98" is meaningless and not equal to 3.98 either.
- Fix: answer `\xi = \gamma+3 = 4.00\ \text{and}\ \xi=\gamma+3-0.5e^{-6\gamma}=3.999`. (The slide indeed prints xi = gamma + 3 - 0.5 exp(-6 gamma); also note the slide prints Mie "xi = gamma + 3" in blurred type that can be misread as "+2"; the site reads it as +3, which is the Boss et al. result and is consistent with the plot.)

### E-3. mo3 slide 33, exercise 1: wrong solvent-specific absorption, and a circular check
- The exercise takes a*_sol = 0.03 m2 mg-1 "the level marked on slide 34". On slide 34 (checked on the image) the arrow labelled "a*_sol, chl a" is the value of chlorophyll a alone. The quantity needed in slide 33 eq. (4), a_sol = sum C_i a*_sol,i, includes all pigments and is a*_pigm = 0.05 to 0.09 m2 mg-1 (the scatter plot on the same slide).
- With a*_pigm about 0.07: a_sol = 0.70 m-1, a_phi = 0.4 x 0.70 = 0.28 m-1, a*_phi = 0.028 m2 mg-1 (not 0.012). The solution then says "inside the 0.01-0.02 range of slide 32", a circular justification of a number that was already too low. (Bricaud 1995 at Chl = 10 gives about 0.02 to 0.03.)
- Fix: use a*_pigm = 0.07 (read on slide 34) and obtain a_phi = 0.28 m-1, a*_phi = 0.028; or keep 0.03 but say explicitly "chlorophyll a alone; accessory pigments ignored, so the result is a lower bound". Better: add a second part "why is the result too low if accessory pigments are ignored".

### E-4. mo5 slide 68, exercise 3: false physical statement
- Solution: "small particles are far more numerous than large ones, while the large ones dominate the area and the volume" for N(D) = 6542 D^-3.14. For a Junge slope xi, the projected area per log-diameter scales as D^(3-xi) and the volume as D^(4-xi). With xi = 3.14 the area is dominated by the SMALL particles (xi > 3) and the volume is dominated by the large ones only because xi < 4 (and barely). Claim about area is wrong.
- Fix: "the small particles dominate the area (xi > 3) and, since xi < 4, the volume is dominated by the large end; the fraction depends on the upper size cut-off." Could turn this into a numerical exercise (ratio of area contributions of the 1-2 micron and 10-20 micron classes: 2^(-0.14)... ) which is a much better question.

### E-5. About 10 "why it matters" notes claim the exam content
The brief says the site must not claim to predict the exam. These sentences do:
- w_mo1 S7 "A typical exam trap", S14 "an exam question on it is very likely", S19 "appears in most exam problems"
- w_mo3 S45 "natural question for an oral exam"
- w_mo6 S80 "a standard exam topic"
- w_mo7 S101 "A typical exam question: give three contributions..."
- w_bo1 S11 "it is asked in every exam" (the strongest claim, and not verifiable)
- w_bo2 (quoting matchup limits "is a typical exam answer"), w_lt1 (Exam questions often ask ...), w_rs1 (Exam questions ask you to match...), plus the rs4 / rs3 / mo8 occurrences counted by grep.
- Fix: rewrite as "important because ..." (content reason), never "exam". Command to find them: `grep -n -i "exam" build/lectures/w_*.py`.

---

## 2. WEAK (physics/consistency/fit problems that should be repaired)

### W-1. mo5 S64 E1 teaches a factor (x8 for small particles) that a lecturer could mark wrong
The slide does say "small particles: response proportional to the particle's volume". The solution admits that strict Rayleigh gives D^6 (x64) per particle. Exercise answer keeps 2^3 = 8 as the "answer". For an exam answer this is risky. Proposed rewrite: ask two things: per particle (large: x4; small Rayleigh: x64) and per unit volume of material (large: x1/2; small: x8). Then the slide statement "proportional to the volume" is explained as "per unit mass of particles" rather than "per particle". Also S64 E2 applies "large ~ area" to 2 and 20 micron cells; 2 micron cells are not "large" in the slide's classification (x of about 15 at 550 nm is intermediate). State the assumption or use 5 and 50 micron.

### W-2. mo3 S45: script message contradicts exercise E1
- Script: "in Case 1 waters the blue-green minimum is set by water". Exercise E1 computes that 83 % of the Case 1 minimum (0.03 versus 0.005 for water) is not water and concludes "water alone does not set the minimum". Both cannot stand. The curve on the image: total minimum 0.029 near 410 nm with water about 0.005; the minimum is set by the balance between the rising water absorption beyond 500 nm and the falling CDOM/Chl absorption. Fix the script message (e.g. "the red side of the minimum is set by water, the blue side by CDOM and chlorophyll").

### W-3. mo4 S58: water value inconsistent with mo2, and "less than 5 %" is not on the slide
- E1 takes b_w(400) = 0.005, but the course formula (mo2 S24, recomputed 7.56e-3) and the dotted curve on the image (about 0.008 at 400) give 0.0076. Share is 0.0076/0.18 = 4.2 %, not 2.8 %: this is close to the 5 % limit, so the claim "below 5 %" is only marginally true at 400 nm. The slide image has no text at all ("summury for scattering" figure only); "water contributes less than 5 %" is the file's own message, not the lecturer's.
- E2 solution says Case 2 has "n close to 0" but the image shows the total falling from 2.5 to 1.7 (n about -0.7 between 400 and 700). Fix: use b_w(400) = 0.0076, give 4.2 %, say "about 4 %, not negligible in the blue"; correct the n for Case 2 or say "flatter".

### W-4. mo4 S53 E2 (concept answer) mixes two different effects; S53 E1 uses an undefined gamma
- The answer says measured scattering is "attenuation minus absorption" and is "also affected by absorption inside the particles". The slide is about the anomalous-dispersion type effect of particulate absorption on b_p(lambda), not about the c - a subtraction error. The two explanations are not distinguished and the second is not on the slide.
- Script itself says "the slide does not define gamma"; the exercise then assigns gamma = 0.5, 1, 2 and computes a "Delta b_p". Acceptable as a formula exercise but not a reading of the slide. Better exercise: read Delta b_p (about 0.6 m-1) and a_p(440) (about 1.3 m-1) from the graph, solve gamma = sqrt(2 atanh(1 - Delta b_p/a_p)) and compare with the text "5 to 30 %".

### W-5. mo5 S66 E1/E2: unit and physical-meaning problem left open
- c(555) = 5.38 x^0.90 with x "particle surface concentration (m-1)" gives c/x = 6.8 to 8.5. Attenuation cannot exceed about Q_c x with Q_c about 2 to 4 if x is a projected-area concentration. So either the axis units differ from m-1 or a different normalisation is used. The solution honestly says "we draw no further conclusion", but an exam-grade exercise should put this in a question: "Show that c/x must be about 2 for large particles; what does the measured value 7 suggest about the units on the slide?". As it is, E1 is a plain power-law evaluation.
- E2 speaks of "b_p" while the relation on the top-right is for c; the factor 2-3 belongs to the bottom-right b_p-SPM panel. Mixing panels: specify the panel.

### W-6. mo2 S22 E2 and S21 E1: a useful consistency is missed and an unstated assumption exists
The three values read on S22 (6.5, 2.2, 0.95 x 1e-4) correspond to the Morel formula at S = 0 (1.38e-4 x (lambda/500)^-4.32: 6.5 at 350, 2.18 at 450, 0.92 at 550), not at S = 37 (8.4, 2.8, 1.2 x 1e-4). The exercise compares only the exponent (fine) but the graph is evidently fresh/pure water; say so, and ask the student to check it. Good teaching gain, small fix.

### W-7. mo6 S74 E1: one of three inputs lies outside the data
The regression POC/SPM = 0.0133 exp(1.27 r) was fitted on r between about 0.6 and 2.8 (image). E1 evaluates r = 0.5, fine for arithmetic, but the solution should flag r = 0.5 as an extrapolation. E2 says "Imperial Beach, n = 44" correct (image).

### W-8. mo6 S84 E1: numbers outside the panel range
The solution notes the panel range of b_bp is 5-15 x 1e-3 m-1 but the exercise gives 0.012 and 0.030 (the latter is twice the panel maximum). Use b_p = 1.0 m-1 (0.006 and 0.015 in the panel range).

### W-9. mo6 S81 E1: growth rate from attenuation is not a growth rate
The "e-folding growth rate" is computed from the daytime rise of beam attenuation 0.030 -> 0.045. That rise includes the physiological change of the specific attenuation, and the solution itself admits the numbers are illustrative. It shows the wrong thing to a student (attenuation is not number of cells). Either drop the "growth rate" or state "apparent rate, upper bound" and ask what else could increase c_p.

### W-10. Trivial exercises dressed as calculations (padding)
Roughly 25-30 of 186. List:
- mo1 S4 E1 (500000/500000 x 30 s), mo1 S15 E1 (mean of 4 numbers).
- mo4 S52 E1 (f x 1.08), mo4 S56 E1 (ratio of two printed numbers), mo4 S57 E1 (50 % of 0.002).
- mo5 S70 E1 (0.8 + 3), mo5 S71 E1 (products of two numbers).
- mo6 S73 E1, S83 E1 (1 - 0.42).
- mo7 S86 (ship speed), S91 (feet to m), S94 E1 (2000/0.1), S102 E2 (toy probability "not from the slide"), S104 E2 (10^-3.5).
- mo8 S108 (range of a colour bar), S109 E1 (range of colour bars), S111 E1 (day-of-year to date), S119 (1-euro coin: a "factor 2" visual estimate), S120 E1, S113 (area per float, fine as an estimate but not optics).
- bo1 S12 (7959 = 3060 + 1951 + 2948) and bo1 S5 (70/30 of 2000).
- These do no harm but inflate the counts. Recommend deleting or merging into one "orders of magnitude of platforms" exercise. Several of them (mo7, mo8) involve slides without scientific content.

### W-11. Concept answers that are not answerable from the slide
- mo5 S67 E2 ("why is the maximum more marked near day-night boundaries?"): the answer says the slide only shows the pattern and points to slides 81-83; the question cannot be answered from its slide. Move the question to S82 or S83, or drop.
- mo5 S70 E2 ("why is the gamma axis reversed?"): pure speculation ("our interpretation").
- mo5 S69 E1: "hypothetical use" of an exponent whose coefficient the slide does not name; acceptable as arithmetic but of no conceptual value.
- mo6 S77: works; but note the unit of salinity is "ppt" on the slide, "PSU/unitless" is more standard.

### W-12. lt2 S18 E2 and S18/S19 prefactor
- S18 E2 says Case 2 spectra (a, b, c, e) are higher than Case 1 (d, f). On the image, curve d (Case 1, clear water) is higher than b, c and e at 400-450 nm (0.0045 vs 0.003). The statement is only true in the green and red. Fix: "at 550 nm" / "in the green".
- S18 uses Rrs = 0.54 (f/Q) bb/a with f/Q = 0.10 (prefactor 0.054) while S19 uses f'/Q = 0.09 with no 0.54. The two prefactors differ by 1.7 for the same water. The slide 19 quotes "0.085-0.1" for f'/Q and slide 18 writes 0.54 f/Q. Add a note (or an exercise) on what f' includes (the interface factor), otherwise students will mix the two forms in a numerical answer.

### W-13. rs3 (sample)
- 10 of 14 exercises are concepts; two slides (20, 32) have none. Calculations present are fine: S21 E1 (0.56 %) recomputed = 0.0056; S25 E2 (OC4, Chl = 0.41 mg m-3) recomputed = 0.4086; S25 E1 correct. S29 E1 is a table lookup.
- S25 E2 uses Rrs(555) = 0.0030 and Rrs(443) = 0.0060, a ratio of 2 (mesotrophic) - realistic.
- Missing in rs3: an atmospheric-correction computation beyond the 0.56 % example (e.g. Rayleigh + aerosol budget, epsilon ratio extrapolation, NIR black pixel with a given aerosol type).

### W-14. bo1 (sample) and lt2 (sample)
- bo1: S5 (70/30 split) and S12 (sum 7959) are pure arithmetic; S2, S3, S4, S13 are lists; S11 E1 (OC4 ratio 5 gives 0.1005) and S6, S7 are real exercises and correct. No exercise asks the student to explain why OC4 uses max(443, 490, 510)/555 in quantitative terms, nor to propagate an error in Rrs to Chl.
- lt2: S16 E1 says "the slide rounds 0.5452 to 0.54": 0.5452 rounds to 0.55; say "the slide uses 0.54". S16 E2 gives Rrs = 0.0072 sr-1, which is high for the open ocean (typical 0.001-0.005 at 490-555); say "coastal".

---

## 3. Recomputation log (independent, not via `chk`)

| Slide | Quantity | Printed | Recomputed |
|---|---|---|---|
| mo1 S5 | exp(-1.5) | 0.2231 | 0.22313 |
| mo1 S18 | 4 pi beta, 2 pi beta (beta = 0.003) | 0.0377, 0.0188 | 0.037699, 0.018850 (scipy quad of the backward half also 0.018850) |
| mo2 S20 | beta_w(90, 500, S=37) | 1.794e-4 | 1.794e-4 |
| mo2 S23 E3 | (550/450)^4.14 | **2.28 (answer)** / 2.295 (solution) | 2.2951 |
| mo2 S24 | b_w 400, 435, 700 nm | 7.6e-3, 5.3e-3, 6.7e-4 | 7.556e-3, 5.259e-3, 6.736e-4 |
| mo3 S33 | Q*(0.1, 1, 5) | 0.963, 0.707, 0.277 | 0.9635, 0.7073, 0.2770 |
| mo3 S41-42 | exp(-0.014x31), (443/412)^-6.92, exp(90 x 0.014), exp(90 x 0.0234) | 0.0648, 0.0605, 3.53, 8.22 | 0.06479, 0.06053, 3.525, 8.215 |
| mo4 S47 | size parameter | 0.77, 7.6, 76 | 0.765, 7.65, 76.5 |
| mo4 S53 | 1 - tanh(0.5 g^2) | 0.876, 0.538, 0.036 | 0.8756, 0.5379, 0.0360 |
| mo4 S58 | b_w(400)/0.18 | 2.8 % (uses 0.005) | 4.2 % with 0.0076 |
| mo5 S62 | beta_w(117), b_bp | 2.10e-4, 6.2e-4 | 2.103e-4, 6.2e-4 |
| mo5 S63 | N Q S; N for c_p = 0.1 | 6.3e-3; 7.1e9 | 6.283e-3; 7.07e9 |
| mo5 S65, S66 | 0.3 Chl^0.7; 5.38 x^0.9 | 0.060, 1.50; 0.0853, 0.677 | 0.0599, 1.5036; 0.08527, 0.6773 |
| mo5 S68 | xi (refined) | "3.98" | 3.9988 |
| mo6 S74 | 0.0133 exp(1.27 r) | 0.0251, 0.0474, 0.169, 0.179 | 0.02510, 0.04736, 0.16864, 0.17874 |
| mo6 S77 | S for a = 1 | 32.7 | 32.73 |
| mo8 S107, S112, S113 | distance, b_bw(715), area per float | 54.3 km, 3.07e-4, 86 900 km2 | 54.28 km, 3.073e-4, 86 925 km2 |
| rs3 S25 | OC4, ratio 2 | 0.41 | 0.4086 |
| lt2 S16, S19, S21 | Tr, Rrs, Z_eu | 0.545, 0.00673, 76.8 m | verified |

All other printed numbers in the files that were inspected are consistent with their `chk` and with the solution text, except E-1, E-2.

---

## 4. Completeness: what types of questions are present or missing

Counts for Marine Optics (186 exercises): concept 82 (44 %), numerical 104 (56 %). Types (approximate, by keyword and reading): "why / explain" about 40; "compare" 13; "read graph" 8; multi-slide combination about 8; derivations 0; sketch/qualitative plotting 0; error or sensitivity analysis about 10; model critique about 5.

Concept share by lecture (from the build sources): mo1 71 %, mo2 19 %, mo3 55 %, mo4 20 %, mo5 22 %, mo6 41 %, mo7 63 %, mo8 48 %; rs3 71 %, lt2 36 %, bo1 64 % (other decks: rs1 38, rs2 54, rs4 56, lt1 41, bo2 50).
Slides without exercise: mo7 has 7 of 20 (87, 88, 90, 95, 96, 99, 100: pure photographs: acceptable), mo8 1 (116). rs3: 2, bo1: 2, lt2: 1.

### What is well covered
- Pure water (mo2): derive beta_w, compare Morel/Buiteveld, b_w spectrum, compare absorption data sets: the best part of the bank. Four independent calculations that agree with each other.
- Exponential spectral models (S35, S41, S42, S49-51, S68): many small power-law/exponent exercises.
- Beer-Lambert, transmissometer, c = a + b.

### Under-tested or absent (ranked)
1. **Derivations** (none): Beer-Lambert from the RTE; b_b/b = 1/2 for isotropic beta and ~0.5 for Rayleigh (phase function 1 + k cos^2); b_w from beta_w(90) (done only as a given formula); spectral slope ratio from an exponential; Q* small-rho limit = 1.
2. **Chains that combine slides** (8 of 186). No exercise builds a(lambda) from the component models of slides 28-45 at two or three wavelengths, no exercise goes Chl -> b_p (S65) -> b_bp (S71) -> Rrs (lt2 S19), no exercise goes from a measured c_p(440), c_p(660) to Junge slope and to a particle size statement, no exercise links S24 (b_w) to S62 (subtract water) to S57 (share of phytoplankton).
3. **Case 1 / Case 2 comparison**: only one interpretive exercise each on S45 and S58. Missing: "given these two total spectra, which is Case 1, and which constituent dominates at 412, 443, 555?" with numbers; "which bands of a sensor do you choose for Chl in Case 1 vs a CDOM-dominated Case 2 and why"; bloom vs nepheloid (done at S84 and S71 E2 in words only).
4. **Model/assumption critique**: the lecturer will likely ask "give the limits of ..." (transmissometer acceptance angle is covered; missing: limits of Case 1 assumption, of a single power law for b_p, of NAP+CDOM merging, of fluorescence as Chl proxy, of the Mie model for phytoplankton backscatter).
5. **Error and uncertainty propagation**: only a few (S25 rs3 x1.5, S79 E2, S42 E2). Missing: propagate +/-10 % on a_w into R; effect of an ambiguous S' on a_cdom at 412; effect of wrong Tr.
6. **Graph sketching**: "sketch the absorption spectra of Case 1 and Case 2 with components", "sketch ln b_p versus ln lambda for three n", "sketch the VSF of pure water and of particles". No exercise asks for a sketch (a typical oral/written request).
7. **Definitions and units** as short answers: only a few (S17 unit question is a good model). Missing: units of a*, Q, sigma, beta, b_b/b, attenuation cross-section; "define IOP and AOP and give two of each"; "difference between c_p and b_p".
8. **Light field (part III, AOP)**: MO file has no part 3; the IOP-AOP and rs decks carry it but mo exercises never call Kd, Rrs. Only lt2 does it. Cross-linking exercises (IOP -> Rrs) are missing in mo.
9. **Measurement methods**: only transmissometer, ac-9 and the 117 degree backscattering sensor; missing: filter-pad (Kishino) quantitative correction (beta factor), CDOM measurement absorption by 0.2 micron filtration beyond S61 E2, integrating-cavity measurement.
10. **Uncertainty in satellite and in situ sampling (mo1 S4, mo7)**: only arithmetic. A more serious exercise: Nyquist-like argument for the scales of S2 (which platform resolves a process of scale 10 km and 1 day?).

---

## 5. Realism and fit with a lecturer's habits

- Realistic values: Chl 0.02-20, a_p 0.01-0.3, b_p 0.05-1.5, S' 0.014-0.023, Rrs 0.002-0.007 (coastal in lt2 S16), float 0.1 m/s, ship 10 knots. Unrealistic or extreme ones: mo3 S33 E1 result (see E-3), mo4 S58 water value, mo6 S84 (0.030 m-1 outside the panel), lt2 S16 E2 Rrs 0.0072 for "water" (coastal).
- Difficulty balance (my estimate over 186): trivial 25 %, easy 35 %, medium 33 %, hard (3 or more linked steps or an interpretation) 7 %. A typical lecture exam (written or oral) would likely have at least one "hard" multi-step question per lecture part. The bank is too easy and leans towards recall of what a slide says.
- The bank is strong on "what is on the slide" (good for an oral on the slides), weak on "use the model in a new situation" (good for a written exam). Because no sample exam exists, both forms should be present; neither claimed as "the exam".
- Several exercises rely on invented numbers ("ours") that are fine, but 10-15 of them re-use slide numbers read to +/-30 %, and then quote three significant figures in the answer (e.g., mo3 S32, mo4 S48, mo6 S79). Suggest showing answers to two significant figures and tolerance bands in the checker text ("about 13 000, i.e. 1.3 x 10^4 +/- 30 %").
- The "v" levels (3 = core) look plausible. The ternary exercise of S14 is purely conceptual with a made-up composition; since the slide does not give the band boundaries in percent the exercise is correctly hedged.
- The "why" boxes claiming exam relevance must go (E-5).

---

## 6. Exact exercise fixes (lecture id, slide, exercise, what to change)

| # | Where | Problem | Proposed correction |
|---|---|---|---|
| 1 | mo2 S23 E3 | answer 2.28, true 2.295 | answer `... \to (550/450)^{4.14}=2.30` |
| 2 | mo5 S68 E1 | answer "3.5+0.5=3.98" | `\xi=\gamma+3=4.00` and `\xi=\gamma+3-0.5e^{-6\gamma}=3.999` |
| 3 | mo5 S68 E3 | large particles dominate area: false for xi = 3.14 | "Small ones dominate area (xi > 3); volume is carried by the large end because xi < 4". Add numeric area ratio |
| 4 | mo3 S33 E1 | a*_sol = 0.03 is Chl a alone | use a*_pigm about 0.07: a_phi = 0.28, a*_phi = 0.028; or state lower-bound |
| 5 | mo5 S64 E1 | x8 "small particle" claimed as answer | two-part answer: per particle (x4 / x64) and per unit volume of material (x0.5 / x8) |
| 6 | mo5 S64 E2 | 2 micron cells are not "large" | use 5 and 50 micron or state the assumption |
| 7 | mo3 S45 script message and E1 | contradictory | rewrite message: "the blue side of the minimum is set by CDOM and Chl, the red side by water" |
| 8 | mo4 S58 E1 | b_w(400) = 0.005, should be 0.0076; claim "<5 %" not on slide | 0.0076/0.18 = 4.2 %; label the "below 5 %" as our inference |
| 9 | mo4 S58 E2 | Case 2 "n close to 0" | Case 2: n = ln(1.7/2.5)/ln(1.75) = -0.7: "flatter, not flat" |
| 10 | mo4 S53 E2 | mixes measurement subtraction and absorption effect | answer: "particle absorption inside the particle lowers b_p in the absorption bands (blue); cause not explained on the slide" |
| 11 | mo5 S66 E1/E2 | c/x = 7-8 unphysical for x in m-1; panel mixing | add the check "c <= Q_c x, Q_c about 2 - 4" and specify the SPM panel in E2 |
| 12 | mo6 S84 E1 | 0.030 m-1 outside the panel range | use b_p = 1.0 m-1 (0.006 and 0.015) |
| 13 | mo6 S81 E1 | "growth rate" of attenuation | rename as "apparent e-folding rate", ask what else explains the rise |
| 14 | mo6 S74 E1 | r = 0.5 outside data (0.6-2.8) | flag as extrapolation or use 0.8, 1.5, 2.5 |
| 15 | mo5 S67 E2, S70 E2, S69 E1 | unanswerable or speculative | delete or move |
| 16 | lt2 S18 E2 | "higher" is false in the blue for curve d | "in the green (550-600 nm)" |
| 17 | lt2 S16 E1 | rounding 0.5452 to "0.54" | "the slide uses 0.54" |
| 18 | lt2 S18/S19 | two different prefactors (0.054 and 0.09) | add a note or a comparison question |
| 19 | mo2 S22 E2 | graph values belong to S = 0 | add one line: "they equal the Morel formula at S = 0" |
| 20 | mo1..mo8, bo1, bo2, lt1, rs1, rs3, rs4 "why" notes | exam-prediction phrases | replace by content reasons (see E-5) |
| 21 | padding list in W-10 | trivial | delete 10-12 of them, merge the rest |

---

## 7. New exercise types to add (with one-line examples)

1. **Component build-up of a(lambda)** (mo3 combined with mo1 S19): "Chl = 0.5, CDOM a(412) = 0.05 m-1 with S' = 0.014, NAP a(412) = 0.02 m-1 with S = 0.011, a_w(412) = 0.0046: find a(412) and a(443) and the wavelength of the minimum; which component is the largest at 443?"
2. **Full forward chain** (mo4 S65 + S71 + lt2 S19): "Chl = 1 mg m-3: b_p(550), b_bp with ratio 0.01, a from components, then Rrs(550) with f'/Q = 0.09."
3. **Derivation**: "Start from the RTE without gain or source and derive Beer-Lambert; then show that the diffuse attenuation would differ from c."
4. **Two-model comparison**: "Morel 1974 versus Buiteveld 1994 versus Zhang et al. (book): compute b_w(450) and the effect on Rrs in clear water (Rrs ~ bb/a)" (mo2 extends naturally).
5. **Sensitivity / error propagation**: "a_w(440) differs by a factor of about 1.5 between two published data sets (as in the slide 25 discussion); by how much does the predicted Rrs of clear water change?" (a factor of about 1.3, a better version of S25 E1).
6. **Graph reading with tolerance**: "From the Case 1 and Case 2 panels read a(443) and b(550); compute b/c and the single-scattering albedo for each."
7. **Decision questions**: "Which of a transmissometer, an ac-9, a BB9, a fluorometer and a glider would you choose to track (i) a bloom, (ii) a nepheloid layer, (iii) a CDOM plume; justify."
8. **Case identification**: "A water has a(443) = 0.03, a_cdom = 0.01, b_p(550) = 0.15, Chl = 0.3; Case 1 or 2? Test with a_ph/a_total and the slope of b_p."
9. **Unit and order-of-magnitude checks**: "Check that b_bp/b_p = 0.01 and b_p = 0.3 m-1 give b_bp = 0.003 m-1; what is the unit of sigma_c N?"
10. **Interpretation of a time series**: "Fluorescence falls from 0.7 to 0.4 at midday while beam-c is constant; is the chlorophyll changing? Give two independent checks" (extends mo6 S80).
11. **Matching/true-false** with corrections: "True or false: IOPs depend on the Sun angle; correct it if false" (fast, cheap, covers definitions).
12. **Sketch**: "Sketch a_w, a_ph, a_cdom, a_nap and the total for Case 1 and Case 2 between 400 and 700 nm and mark the minimum."
13. **Case 1 vs Case 2 measurement design**: "Which wavelengths would you pick to separate CDOM from phytoplankton? Use S41 and S29 spectra."
14. **Platform scale question** (mo1 S2 + mo7): "A 20 km eddy lives for 2 weeks; which of the platforms of the scale diagram can resolve it, which cannot?"

---

## 8. Things that are fine

- EN/VI alignment is excellent; VI solutions mirror the EN numbers.
- Units: all units checked are correct (m-1, m-1 sr-1, m2 mg-1, m2 g-1). The answer to mo1 S17 E3 on the sr is good.
- Pure-water block (mo2), OC4/Kd (bo1, rs3, lt2), 117 degree backscattering (mo5 S62), Junge relation (except E-2, E-4), conservative mixing (mo6 S77), BGC-Argo stats (mo8 S115) are solid.
- The RTE slide note that the textbook drops the 2 pi factor (mo1 S5) is a correct and useful warning. Keep it.
- "Read from the graph" exercises always state the approximate nature; only the 3-significant-figure answers should be softened.
