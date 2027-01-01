# sample_exams_summary.md

## Tóm tắt (tiếng Việt)

1. Hai đề mẫu (A và B), mỗi đề 90 phút, 100 điểm, là tài liệu luyện tập TỰ TẠO; giảng viên chưa công bố đề thật nên các đề này KHÔNG dự đoán đề thi thật.
2. Cấu trúc mỗi đề: I. 10 câu trắc nghiệm (20 điểm), II. 4 câu ngắn/định nghĩa (20), III. 3 bài tính nhiều bước (30), IV. 1 câu đọc đồ thị của một slide cụ thể (15), V. 1 câu tổng hợp/phê bình (15).
3. Thứ tự nguồn: ưu tiên 1 = slide của giảng viên (Marine Optics 120 slide + các bộ IOP-AOP, RS, bio-optical); ưu tiên 2 = các trang sách giáo khoa đã tải (oceanopticsbook.info, CC BY 2.0), có gắn nhãn; ưu tiên 3 = tự sinh.
4. Điểm theo nguồn: đề A = 73 (slide) / 20 (sách) / 7 (tự sinh); đề B = 75 / 20 / 5. Cả hai đều đạt yêu cầu: slide ≥ 70 %, sách khoảng 20 %, tự sinh ≤ 10 %.
5. Hai đề dùng các slide khác nhau và cùng nhau phủ đủ các module A (IOP), B (nước tinh khiết), C (hấp thụ), D (tán xạ), E (phép đo), F (IOP và sinh-địa-hóa), H (nền tảng) và phần AOP/phản xạ.
6. Mọi đáp số đều được tính lại bằng Python theo hai cách độc lập (91 đại lượng) trong notes/sample_exams_check.py; chạy bằng `python3 -I notes/sample_exams_check.py` sẽ in các dòng OK và báo lỗi nếu sai.
7. Vị trí đáp án đúng của trắc nghiệm được cân bằng (5-5-5-5 trên 20 câu) và độ dài đáp án đúng không thiên lệch (kiểm tra tự động).
8. Giá trị đọc từ đồ thị luôn kèm lưu ý "xấp xỉ"; các chỗ không chắc (ví dụ đơn vị b_bp trên slide 84, hàm cos²θ trên slide 20, số mũ γ² trên slide 53) được ghi rõ trong đáp án.
9. notes/exam_types.md mô tả 9 dạng câu hỏi (định nghĩa, dùng công thức, đơn vị/bậc độ lớn, đọc đồ thị, so sánh, giải thích cơ chế, thiết kế phép đo, phê bình, lập luận nền tảng) kèm đánh giá khả năng xuất hiện (chỉ là NHẬN ĐỊNH, không phải thông tin thật).
10. Các slide quan trọng (mức "Cốt lõi") chưa được phủ bởi hai đề được liệt kê ở mục 6 của file này để tạo thêm đề C nếu cần.

## 1. Source tiers and what counts

- **Tier 1** = the question is anchored on a statement, formula or figure of a specific lecturer slide (Marine Optics = `MO`, IOP-AOP deck = `LT`). When the slide gives no numbers, the numbers are ours (flagged in the question).
- **Tier 2** = anchored on a textbook page in `textbook/text/*.txt`; the page is named in `textbook_pages`.
- **Tier 3** = self-generated (not anchored on a slide or page: error propagation, a two-layer Beer-Lambert case, open design and critique questions).
- Targets: tier 1 at least 70 %, tier 2 about 20 %, tier 3 at most 10 % of the 100 points of each paper (enforced by the check script).

## 2. Points per tier

| Paper | Tier 1 (slides) | Tier 2 (textbook) | Tier 3 (self) | Total |
|---|---|---|---|---|
| A | 73 | 20 | 7 | 100 |
| B | 75 | 20 | 5 | 100 |

Points per section: I = 20, II = 20, III = 30, IV = 15, V = 15 in both papers.

## 3. Points per module and tier

**Paper A** - Sample Exam A - Light, IOPs and ocean observations

| Module | Tier 1 | Tier 2 | Tier 3 | Total |
|---|---|---|---|---|
| A intro, RTE, IOPs | 4 | 0 | 0 | **4** |
| B pure water | 8 | 4 | 0 | **12** |
| C absorption | 29 | 3 | 0 | **32** |
| D scattering | 7 | 2 | 0 | **9** |
| E measurements | 5 | 0 | 5 | **10** |
| F IOPs vs biogeochemistry | 7 | 4 | 2 | **13** |
| H platforms | 13 | 0 | 0 | **13** |
| AOP reflectance, K_d, Secchi, algorithms | 0 | 7 | 0 | **7** |

**Paper B** - Sample Exam B - Particles, size, measurements and the light field

| Module | Tier 1 | Tier 2 | Tier 3 | Total |
|---|---|---|---|---|
| A intro, RTE, IOPs | 2 | 0 | 0 | **2** |
| B pure water | 12 | 4 | 3 | **19** |
| C absorption | 9 | 0 | 0 | **9** |
| D scattering | 5 | 7 | 0 | **12** |
| E measurements | 7 | 0 | 2 | **9** |
| F IOPs vs biogeochemistry | 27 | 3 | 0 | **30** |
| H platforms | 7 | 0 | 0 | **7** |
| AOP reflectance, K_d, Secchi, algorithms | 6 | 6 | 0 | **12** |

Combined (A + B) module totals: A 6, B 31, C 41, D 21, E 19, F 43, H 20, AOP 19.

Note: paper A leans on module C (absorption, graph of slide 45) and paper B on module F (particles and biogeochemistry, graph of slide 84). The module in the table is the one assigned to each part; the two papers balance each other.

## 4. Points per question type (see exam_types.md)

| Type | A | B |
|---|---|---|
| T1 Definition / recall | 9 | 7 |
| T2 Formula use (plug in numbers) | 25 | 38 |
| T3 Unit and order of magnitude | 6 | 4 |
| T4 Graph reading and interpretation | 7 | 5 |
| T5 Compare two models or two data sets | 12 | 10 |
| T6 Explain a mechanism | 14 | 8 |
| T7 Design or interpret a measurement | 10 | 2 |
| T8 Critique a slide or a result | 4 | 19 |
| T9 Platform and mission reasoning | 13 | 7 |

## 5. Tier-1 slides used (Marine Optics, MO) and where

| Slide | Title (walkthrough) | Value | Paper A parts | Paper B parts |
|---|---|---|---|---|
| 5 | The radiative transfer equation | core | - | I.1 |
| 14 | Case 1 and Case 2 waters | core | I.2, IV.d | - |
| 18 | The other IOPs derived from a and the VSF | core | I.1 | - |
| 19 | Additivity of the IOPs | core | III.2c | - |
| 20 | Volume scattering function of pure sea water (Morel, 1974) | core | I.3, III.1a | III.1a |
| 21 | Effect of temperature and salinity on pure-water backscattering | important | I.3 | - |
| 22 | The scattering phase function of pure sea water | core | III.1a | - |
| 23 | Twenty years later: Buiteveld et al. (1994) | core | III.1b | I.3 |
| 24 | Absorption and scattering spectra of pure sea water | core | - | I.4 |
| 25 | New changes in 1994: the absorption of pure water | core | - | I.4, V.a |
| 26 | It is never finished: new absorption values in 2007 | core | - | V.c |
| 27 | The clearest waters on Earth | important | - | V.a, V.c |
| 29 | Absorption spectra of the pigments | core | II.2 | - |
| 31 | Chlorophyll-specific absorption of different taxa | important | III.2a | - |
| 32 | Variability of the specific absorption (a factor of 4) | core | II.2 | - |
| 33 | The discretisation (package) effect | core | II.2, III.2a | I.6 |
| 34 | Pigment composition and photoadaptation | core | II.2 | - |
| 38 | Mineral absorption and iron content | core | - | I.5 |
| 41 | Absorption by CDOM | core | I.4, IV.c | II.2 |
| 42 | Spectral slope of CDOM: values and variability | core | - | II.2 |
| 43 | Coloured detrital matter a_cdm | core | IV.c | - |
| 44 | a_cdm in the global ocean | core | - | II.2 |
| 45 | Summary for absorption: Case 1 and Case 2 | core | III.2c, IV.a, IV.b, IV.c, IV.d | - |
| 49 | Spectral dependence of particle scattering: b_p ∝ λ^n | core | I.6 | II.3 |
| 50 | Babin et al. (2003): measured spectral dependence of b_p | core | - | II.3 |
| 51 | Snyder et al. (2008): exponents of b_p and b_bp | core | - | II.3 |
| 53 | Effect of particle absorption on the scattering spectrum | core | - | II.3 |
| 54 | Phytoplankton backscattering: the big question | important | II.3 | - |
| 55 | Phytoplankton cultures: species, sizes and backscattering (table 1) | context | II.3 | - |
| 56 | Backscattering ratio and efficiency factors of the cultures (table 2) | important | II.3 | - |
| 57 | Contribution of phytoplankton to b_bp | core | II.3 | - |
| 59 | The attenuation coefficient: definition and Beer–Lambert law | core | II.1 | - |
| 60 | A transmissometer and the acceptance angle problem | core | II.1 | - |
| 61 | Measuring absorption and attenuation with two tubes | core | II.1 | III.1c, IV.b |
| 62 | Measuring the backscattering: the 117° sensor of Boss and Pegau | core | - | III.1a, III.1b |
| 63 | Part II: from particles to IOPs: IOP = Σ (N/V) Q S | core | - | III.2a |
| 64 | Large and small particles: diffraction, refraction, Rayleigh | core | - | III.2a |
| 65 | Particle scattering versus chlorophyll | core | I.8 | - |
| 68 | Particle size distribution: Junge law and the attenuation slope | core | - | I.9, III.2b |
| 71 | The backscattering ratio depends on refractive index first and size second | core | - | III.1c, IV.b, IV.c, IV.d |
| 72 | Absorption versus chlorophyll (Bricaud et al., 1995) | core | III.2a | - |
| 78 | The three factors that influence fluorescence | core | V.a | - |
| 80 | Non-photochemical quenching of fluorescence | core | V.a | - |
| 84 | A bloom, a front and a nepheloid layer (Boss et al., 2004) | core | - | IV.a, IV.b, IV.c, IV.d |
| 94 | The profiling float cycle | core | III.3a | - |
| 101 | Seven contributions of autonomous platforms | core | V.c | II.1 |
| 102 | Sampling areas with intense cloud coverage | core | V.c | - |
| 103 | The winter bloom of the South Pacific gyre (Claustre et al., 2011) | core | V.c | - |
| 104 | Backscattering at depth: the signature of an eddy (Boss et al., 2008) | core | - | II.1 |
| 105 | Obtaining POC from the beam-c at 660 nm: the SOLO carbon explorer | core | - | II.1 |
| 113 | The Argo floats | core | III.3b | - |
| 115 | BGC-Argo: the biogeochemical floats | core | I.9, III.3b | - |
| 119 | Other platforms: the elephant seal | context | - | I.2 |
| 120 | Seal-borne profiles of temperature and chlorophyll | important | - | I.2 |

IOP-AOP deck pages used (tier 1): p.14 The diffuse attenuation coefficient Kd, p.18 The compact formula: backscattering over absorption.

Slides only in A: [14, 18, 19, 21, 22, 29, 31, 32, 34, 43, 45, 54, 55, 56, 57, 59, 60, 65, 72, 78, 80, 94, 102, 103, 113, 115].  Only in B: [5, 24, 25, 26, 27, 38, 42, 44, 50, 51, 53, 62, 63, 64, 68, 71, 84, 104, 105, 119, 120].  In both: [20, 23, 33, 41, 49, 61, 101].

## 6. Coverage of the most important slides

- Marine Optics slides rated "core" in the walkthrough: 69; used as tier-1 sources in A or B: 46 (67 %). Slides rated "important": 33, used: 6.
- Core slides **not** used by either paper (candidates for a paper C or for the catalogue): 4 Undersampling: field data versus a satellite; 7 What is ocean colour radiometry?; 8 Marine optics links components, IOPs and the light field; 11 Definition of IOPs: independent of illumination and additive; 16 Optical water classes; 17 The two main IOPs: a and the volume scattering function; 28 What controls absorption by phytoplankton; 35 Absorption by non-algal particles; 37 Mineral particles: absorption spectra; 47 Rayleigh scattering and Mie scattering; 48 Measured versus Mie volume scattering function of particles; 58 Summary for scattering: Case 1 and Case 2; 66 Scattering versus particle load: POC, calcite, surface area, SPM; 69 Spectral exponent versus median particle size; 74 The red-to-green particulate absorption ratio as an index of organic content; 75 CDOM versus chlorophyll and versus DOC; 77 CDOM and salinity: conservative mixing; 79 Photoadaptation seen in c_p versus chlorophyll (Loisel and Morel, 1998); 81 Diurnal cycles of attenuation and fluorescence; 97 The bio-optical profiling float; 98 The bio-optical glider; 109 Glider sections across the front; 111 Quenching visible in the near-surface glider data.
- Use of tier-2 pages (textbook): absorption/absorption-overview, inherent-and-apparent-optical-properties/k-functions, inherent-and-apparent-optical-properties/reflectances, optical-constituents-of-the-ocean/level-2/classic-iop-model-case-1-water, optical-constituents-of-the-ocean/level-2/particle-size-distributions, optical-constituents-of-the-ocean/water, photometry-and-visibility/level-2/the-secchi-disk, scattering/level-2/chlorophyll-fluorescence, scattering/petzolds-measurements, scattering/physics-scattering.

## 7. Things we are unsure about (flagged in the answer keys)

- Slide 20 and 23 print the angular term of the Morel formula as "cos2θ"; we read it as cos²θ (standard). Slide 53: the exponent 2 of gamma in tanh(0.5 gamma^2) was read from the image; the meaning of gamma is the spectral exponent of b_p.
- Slide 84: the unit of the b_bp colour bar (5 to 15) is not printed; we assume 10^-3 m^-1 and say so. Readings of all contour labels are approximate.
- Slide 45, 25, 26, 80, 103: values are read from graphs (10 to 30 %). The key always gives the reading as "about".
- Slide 105 is mapped to the seven contributions of slide 101 by interpretation; the slide does not number them (accept any argued match).
- Textbook tier-2 content: the Mie example on the "Physics of scattering" page states a phase-shift delta = 6.3 for x = 67.3, which does not agree with our recomputation (about 6.0); we use only the size parameter x = 2 pi r n_m / lambda, which checks out (x = 67.3 for the book example).
- Values that are our own assumptions (ice-free area 3.6e8 km2, ascent speed 0.08 m/s, a_w(440) = 0.0064 m^-1, Q*_a = 0.55, drift 0.1 % per year) are stated in the questions.

## 8. Part-by-part source list

**Paper A**

| Part | Pts | Tier | Module | Type | Level | Source |
|---|---|---|---|---|---|---|
| I.1 | 2 | 1 | A | T2 | A | Slide 18 (Marine Optics) |
| I.2 | 2 | 1 | A | T1 | A | Slide 14 (Marine Optics) |
| I.3 | 2 | 1 | B | T2 | A | Slides 20 and 21 (Marine Optics) |
| I.4 | 2 | 1 | C | T2 | A | Slide 41 (Marine Optics) |
| I.5 | 2 | 2 | D | T1 | B | Textbook (Ocean Optics Web Book, oceanopticsbook.info, CC BY 2.0): scattering/petzolds-measurements |
| I.6 | 2 | 1 | D | T2 | A | Slide 49 (Marine Optics) |
| I.7 | 2 | 3 | E | T3 | A | Self-generated (exponential law of slides 5 and 59 applied to two layers) |
| I.8 | 2 | 1 | F | T2 | B | Slide 65 (Marine Optics) |
| I.9 | 2 | 1 | H | T9 | A | Slide 115 (Marine Optics) |
| I.10 | 2 | 2 | AOP | T2 | B | Textbook (Ocean Optics Web Book, oceanopticsbook.info, CC BY 2.0): photometry-and-visibility/level-2/the-secchi-disk |
| II.1 | 5 | 1 | E | T7 | B | Slides 59, 60 and 61 (Marine Optics) |
| II.2 | 5 | 1 | C | T6 | B | Slides 29 to 34 (Marine Optics) |
| II.3 | 5 | 1 | D | T5 | C | Slides 54 to 57 (Marine Optics) |
| II.4 | 5 | 2 | AOP | T1 | B | Textbook (Ocean Optics Web Book, oceanopticsbook.info, CC BY 2.0): inherent-and-apparent-optical-properties/reflectances |
| III.1a | 3 | 1 | B | T2 | A | Slides 20 and 22 (Marine Optics) |
| III.1b | 3 | 1 | B | T5 | B | Slide 23 (Marine Optics) |
| III.1c | 4 | 2 | B | T5 | B | Textbook (Ocean Optics Web Book, oceanopticsbook.info, CC BY 2.0): scattering/physics-scattering (depolarisation 0.031), with the slide-23 closed form |
| III.2a | 4 | 1 | C | T2 | B | Slides 31, 33 and 72 (Marine Optics) |
| III.2b | 3 | 2 | C | T2 | B | Textbook (Ocean Optics Web Book, oceanopticsbook.info, CC BY 2.0): optical-constituents-of-the-ocean/level-2/classic-iop-model-case-1-water |
| III.2c | 3 | 1 | C | T2 | A | Slides 19 and 45 (Marine Optics) |
| III.3a | 3 | 1 | H | T9 | A | Slide 94 (Marine Optics) |
| III.3b | 4 | 1 | H | T9 | B | Slides 113 and 115 (Marine Optics) |
| III.3c | 3 | 3 | E | T7 | C | Self-generated (extends the transmissometer numbers of slides 59 and 97) |
| IV.a | 3 | 1 | C | T4 | A | Slide 45 (Marine Optics) |
| IV.b | 4 | 1 | C | T4 | B | Slide 45 (Marine Optics) |
| IV.c | 4 | 1 | C | T6 | C | Slides 41, 43 and 45 (Marine Optics) |
| IV.d | 4 | 1 | C | T8 | C | Slides 14 and 45 (Marine Optics) |
| V.a | 5 | 1 | F | T6 | B | Slides 78 and 80 (Marine Optics) |
| V.b | 4 | 2 | F | T3 | C | Textbook (Ocean Optics Web Book, oceanopticsbook.info, CC BY 2.0): scattering/level-2/chlorophyll-fluorescence |
| V.c | 4 | 1 | H | T9 | B | Slides 101, 102 and 103 (Marine Optics) |
| V.d | 2 | 3 | F | T7 | C | Self-generated (open design question, based on slides 80 and 111) |

**Paper B**

| Part | Pts | Tier | Module | Type | Level | Source |
|---|---|---|---|---|---|---|
| I.1 | 2 | 1 | A | T1 | A | Slide 5 (Marine Optics) |
| I.2 | 2 | 1 | H | T9 | A | Slides 119 and 120 (Marine Optics) |
| I.3 | 2 | 1 | B | T5 | B | Slide 23 (Marine Optics) |
| I.4 | 2 | 1 | B | T4 | B | Slides 24, 25 (Marine Optics) |
| I.5 | 2 | 1 | C | T2 | A | Slide 38 (Marine Optics) |
| I.6 | 2 | 1 | C | T6 | B | Slide 33 (Marine Optics) |
| I.7 | 2 | 3 | E | T7 | B | Self-generated (error propagation for b = c - a of slide 61) |
| I.8 | 2 | 2 | D | T2 | B | Textbook (Ocean Optics Web Book, oceanopticsbook.info, CC BY 2.0): scattering/physics-scattering |
| I.9 | 2 | 1 | F | T2 | B | Slide 68 (Marine Optics) |
| I.10 | 2 | 2 | AOP | T6 | B | Textbook (Ocean Optics Web Book, oceanopticsbook.info, CC BY 2.0): inherent-and-apparent-optical-properties/k-functions |
| II.1 | 5 | 1 | H | T9 | B | Slides 101, 104 and 105 (Marine Optics) |
| II.2 | 5 | 1 | C | T2 | B | Slides 41, 42 and 44 (Marine Optics) |
| II.3 | 5 | 1 | D | T8 | C | Slides 49, 50, 51 and 53 (Marine Optics) |
| II.4 | 5 | 2 | D | T1 | B | Textbook (Ocean Optics Web Book, oceanopticsbook.info, CC BY 2.0): optical-constituents-of-the-ocean/level-2/particle-size-distributions |
| III.1a | 4 | 1 | E | T2 | B | Slides 20 and 62 (Marine Optics) |
| III.1b | 3 | 1 | E | T2 | B | Slide 62 (Marine Optics) |
| III.1c | 3 | 1 | F | T8 | B | Slides 61 and 71 (Marine Optics) |
| III.2a | 4 | 1 | F | T2 | A | Slides 63 and 64 (Marine Optics) |
| III.2b | 3 | 1 | F | T2 | B | Slide 68 (Marine Optics) |
| III.2c | 3 | 2 | F | T2 | C | Textbook (Ocean Optics Web Book, oceanopticsbook.info, CC BY 2.0): optical-constituents-of-the-ocean/level-2/particle-size-distributions |
| III.3a | 3 | 1 | AOP | T2 | A | IOP-AOP deck, page 14 (K_d) |
| III.3b | 4 | 2 | AOP | T2 | B | Textbook (Ocean Optics Web Book, oceanopticsbook.info, CC BY 2.0): absorption/absorption-overview |
| III.3c | 3 | 1 | AOP | T2 | B | IOP-AOP deck, page 18 (compact formula) |
| IV.a | 3 | 1 | F | T4 | A | Slide 84 (Marine Optics) |
| IV.b | 4 | 1 | F | T8 | B | Slides 61, 71 and 84 (Marine Optics) |
| IV.c | 4 | 1 | F | T6 | B | Slides 71 and 84 (Marine Optics) |
| IV.d | 4 | 1 | F | T8 | C | Slides 71 and 84 (Marine Optics) |
| V.a | 5 | 1 | B | T5 | B | Slides 25 and 27 (Marine Optics); IOP-AOP deck page 18 |
| V.b | 4 | 2 | B | T3 | B | Textbook (Ocean Optics Web Book, oceanopticsbook.info, CC BY 2.0): optical-constituents-of-the-ocean/water |
| V.c | 3 | 1 | B | T5 | B | Slides 26 and 27 (Marine Optics) |
| V.d | 3 | 3 | B | T8 | C | Self-generated (design/critique question based on slides 25 and 26) |

