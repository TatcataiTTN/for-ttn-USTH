# Review of the English teaching scripts (212 slides, 16 lectures)

Reviewer: native-level English editor with an ocean-colour background. Nothing in the project was edited.
Read: all 212 English units of `work/podcast/units.json` (23,515 words, about 2.45 h at 160 wpm), the converter `build/podcast/speech.py`, the unit builder `build/podcast/make_units.py`, and the source scripts `build/lectures/w_*.py` for every slide where a spoken problem needed a source check (mo1-5, mo2-22, mo5-59, mo5-68, rs1-7).
Counts below come from Python scripts (regex counts; where a regex over-counts this is said).

---

## 0. Tóm tắt 10 dòng (tiếng Việt)

1. Nội dung khoa học nhìn chung chính xác và thận trọng (ghi rõ "đọc từ đồ thị", không bịa số); điểm yếu chính là GIỌNG VĂN và KHẢ NĂNG ĐỌC THÀNH LỜI, không phải kiến thức.
2. Bản nói (units.json) vẫn mang giọng "ghi chú cho giảng viên": 14 câu "for the file / Correction for the file", 24 lần "we/our", 22 câu ra lệnh ("Teach…", "Point to…", "Warn…", "Ask the class…"), 17 câu "slide does not define/cut off/not written". Người nghe podcast không phải là giảng viên chỉnh file; cần xóa khỏi bản nói.
3. Khuôn mẫu lặp: "Message:" 37 slide, "Why it matters." 31, "Values are read from the graph" 28, "The slide says/shows…" 69 slide (89 lần), "(the equation is shown on the slide)" 34 slide. Đây là dấu hiệu AI rõ nhất.
4. Công thức bị bỏ khỏi lời đọc làm hỏng câu ở ít nhất 20 slide (10 slide kết thúc lửng như "as (the equation is shown on the slide) with…"; 2 slide kết thúc ngay bằng chỗ giữ chỗ). 66 công thức hiển thị, 44 bị lược, chỉ lần đầu có câu thay thế, các lần sau biến mất lặng lẽ.
5. Ký hiệu đọc thành chữ cái rời ("a W", "b B P", "Q A(440)", "a cdm", "delta w", "beta w"): 95 slide. Chữ "a" đơn lẻ sẽ bị giọng đọc hiểu là mạo từ "a". Cần gọi tên đại lượng bằng lời ở lần đầu.
6. Lỗi bộ chuyển đổi (speech.py) gây sai thật: "micrometres ol per square metre" (µmol), "k grams per cubic metre" (kg), "c metres per second" (cm/s), "1 milligrams", "g kg⁻¹" còn nguyên, "2019 per 03 per 17" (ngày tháng), URL đọc là "https: per per …", "Topex per Poseidon", "R per V", số mũ bị mất ("y equals 5.38 x 0.90", "[chlorophyll] 0.7").
7. Độ dài không đều: 18 slide > 170 từ (dài nhất mo5-68: 242 từ; mo6-84, mo3-45, mo5-71 > 215 từ), 126 câu ≥ 40 từ, 5 câu ≥ 90 từ (mo7-101 có câu 110 từ). Ngược lại khoảng 35 slide chỉ là chú thích ảnh (mo7-85…100, mo3-39/40, mo8-107/110/116/119, lt1-4 …), 26 slide dưới 70 từ.
8. Một số phát biểu quá tay hoặc mâu thuẫn: mo2-24 ("blue light is removed mostly by scattering" trái với chính số liệu a_w ≈ b_w), lt1-7 ("scattering increases the signal", phải là backscattering), mo5-61 ("b for free"), mo4-49/50/51 (số mũ −1, "yếu hơn −1", −0,3 không được hòa giải), mo7-85 "Part III" khác mo1-9/mo1-2 "part 4".
9. Liên kết giữa các slide yếu: chỉ 11 slide nói rõ "slide trước/sau", 10 slide nhắc chuỗi thành phần → IOP → trường sáng → tín hiệu; phương trình truyền bức xạ xuất hiện 3 lần (rs1-5, mo1-5, lt1-10) và nhiều nội dung lặp giữa các bài mà không nói "đã gặp, điểm mới là…". Tham chiếu "slide N" dùng số đánh theo từng bài, dễ nhầm giữa các bài.
10. Ưu tiên sửa: (i) lọc bản nói khỏi các câu meta; (ii) sửa speech.py (đơn vị, URL, ngày, số mũ, "per"); (iii) viết lại ~40 slide nặng nhất theo danh sách mục 3; (iv) gộp hoặc bổ sung ý chính cho ~35 slide chỉ có chú thích ảnh; (v) áp dụng 10 quy tắc văn phong ở mục 6.

---

## 1. Scorecard (1 = poor, 5 = excellent)

| Criterion | Score | One-line justification |
|---|---|---|
| Sufficiency | 3.0 | Good on the core (rs3-21, rs3-22, mo1-11, mo2-21, mo3-45, mo6-74, lt1-10). About 35 slides are captions only; about 18 are too dense for one minute (> 170 words). |
| Clarity of terms | 3.0 | Standard terminology, but symbols are used before they are introduced (rs4-40 j, rs4-43 Junge slope, lt1-13 eta, mo4-56 Q_A…Q_bb, lt1-12 "average cosines", rs3-23 "0.085 to 0.1"), and the spoken form reads symbols as letters. |
| Accuracy | 3.8 | Careful and honest about what the slide shows. A dozen statements are over-strong, ambiguous or inconsistent between slides (section 2, items 8 to 10). |
| Naturalness (non-AI voice) | 2.3 | Rigid templates; the spoken text still carries editor's notes; inflated claims ("master equation", "carry the whole course", "overturns"). |
| Logic and connections | 3.2 | The chain components -> IOPs -> light field -> signal is stated well in mo1-8 and lt1-11 and then rarely used; duplicated content is not acknowledged; slide numbering and Part numbering are inconsistent. |
| Speech-readiness of (b) | 2.5 | Broken sentences around dropped equations, letter-by-letter symbols, unit-converter bugs, URLs, dates, "per" for "/", 100+ numbers in the heaviest slides. |

Average words per spoken slide: 111 (about 42 s at 160 wpm); median 100; range 33 (mo7-95) to 242 (mo5-68). Words per lecture (mean per slide): rs1 114, rs2 104, rs3 96, rs4 87, mo1 114, mo2 152, mo3 114, mo4 121, mo5 145, mo6 150, mo7 86, mo8 106, lt1 90, lt2 117, bo1 107, bo2 115. The Marine Optics middle (mo2, mo5, mo6) is too dense; mo7, rs4 and lt1 are too thin.

---

## 2. Top 20 problems, ranked by severity

Notation: lecture-slide as in units.json (e.g. mo5-59). "Now" quotes the spoken text; "Fix" gives a rewrite. Where the fix belongs in the converter `build/podcast/speech.py`, it says so.

### Severity A (changes the meaning or breaks listening)

**1. The spoken text talks to the editor, not to the listener.** 14 "for the file / Correction for the file / Caution / Reading note / Two remarks" sentences (rs1-6, rs1-7, rs2-11, rs2-12, rs2-15, rs4-48, mo1-5, mo1-9, mo2-20, mo2-23, lt1-14, lt2-16, lt2-19, bo1-7); 24 "we/our" (e.g. "we read it as", "our example"); 22 imperatives addressed to a teacher (rs1-3 "Teach the cosine", rs2-14 "Teach the tree", rs3-19 "Follow the sketch", rs3-20 "Ask the class", mo3-44 …); 17 "not written / not defined / cut off / not legible" sentences; "the smiley is on the slide" (mo5-60); "two exclamation marks" (bo2-16); "checked at 300 dpi" (mo5-68).
- Now (rs1-7): "Two corrections for the file: the name is Stefan, not 'Stephan', and the exponent of Planck's law is typeset ambiguously; the correct exponent is (the equation is shown on the slide)"
- Fix: "In Planck's law the exponent is h c divided by lambda k T: Planck's constant times the speed of light, over wavelength times Boltzmann's constant times temperature." (The "Stephan" typo goes to the written notes only.)
- Now (mo1-9): "Important for the file: part 3 is announced but has no slides in this 120-slide file; on this site the content of part 3 comes from the textbook and the IOP-AOP slides, and is labelled as such."
- Fix: "Part 3, the link between inherent properties and the light field, has no slides in this lecture. You will find it in the next lecture, on inherent and apparent optical properties."
- Fix in code: make_units.py should use a separate `spoken` field, or speech() should drop sentences that start with a marker list (Correction, Caution, Reading note, Two remarks, Note on/for the file, Important for the file, Teach, Ask the class, Point to, Warn, Stress, Make the class, Draw the, Say it, Follow the) and sentences that contain "in the file", "the slide does not", "we read", "our reading", "not legible", "cut off". Keep them in the written script for the lecturer.

**2. Dropped equations leave broken or dangling sentences.** Only the first dropped block in a unit gets the phrase; the others vanish without trace (44 of 66 display equations are dropped; 9 slides lose two or three: mo1-18, mo3-33, mo5-59, mo5-62, mo5-68, lt1-14, lt2-16, lt2-18, bo2-18).
- Ends on the placeholder: mo2-22, lt1-7.
- Sentence continues after the placeholder in lower case or with a dangling clause: mo1-5 ("The equation as printed is (...) where S is"), mo2-20 ("given by Morel as (...) with S the salinity"), mo3-34 ("the absorption computed from the pigment composition, (...) at 440 nanometres"), mo4-52, mo4-53 ("The correction procedure is (...) The slide does not define gamma"), mo5-59, mo5-68, mo5-62 ("(...) (the right-hand end of the line is cut off), the particulate part and..."), mo6-74, mo6-83, lt2-18, bo1-13.
- Sentence starts "It/The ..." with no antecedent: rs1-7, rs4-35, mo3-31, mo3-33 ("(...) It decreases from 1 to 0"), mo3-41, mo4-49, mo4-51, lt1-14, bo1-3.
- Best repair: speak each central equation in one sentence of words (lt1-10 already does this well: "the change of the radiance along the path is minus the attenuation of the beam, plus the radiance scattered in from all directions, plus any source").
- mo5-59 now: "... defined as c equals a plus b The differential equation is (the equation is shown on the slide) with the solution After integration for a homogeneous medium: Phi ell equals Phi 0 e -c ell". Fix: "Light loses power at a rate proportional to the power itself, with the attenuation coefficient c as the constant: c equals a plus b. In a uniform medium, integrating over a path of length ell gives power at ell equals power at zero times e to the minus c ell. This is the Beer-Lambert law, the radiative transfer equation of slide 5 without the gain term."
- mo2-22 now ends "...smaller than the lobes by the factor (the equation is shown on the slide)". The source equation is 1 + k with k = (1 - delta)/(1 + delta), which is 1.83 for delta = 0.09. Fix: "The lobes at 0 and 180 degrees are about 1.8 times higher than the minimum at 90 degrees."
- lt1-7 now ends "...inversely proportional to absorption. (the equation is shown on the slide)". Fix: "Reflectance is therefore proportional to the backscattering b b and inversely proportional to the absorption a: a larger b b raises it, a larger a lowers it."
- mo1-5 fix: "The equation says: the radiance changes along its path by minus the attenuation c times L, plus the light scattered into the beam from all other directions, plus an internal source S such as fluorescence."
- Fix in code: when a dropped block is not preceded by a colon or full stop, remove the lead-in clause or replace the block by the phrase in its own sentence; never leave text that grammatically needs the equation. Use a per-slide optional `say=` gloss for each dropped block.

**3. Variables exponents and fitted laws lose their exponent, so the listener hears a wrong formula.**
- mo5-66: "y equals 5.38 x 0.90, R squared equals 0.94" (heard as 5.38 times x times 0.90).
- mo5-65: "b p(550) equals 0.30 (plus or minus 0.15) [chlorophyll] 0.7 (plus or minus 0.1)".
- mo5-68: "y equals 6542 x -3.14 ... y equals 4482 x -6.33"; also "c p(lambda) equals A lambda - gamma".
- mo2-20, mo2-23, mo3-41: "beta w propto lambda -4.32", "beta air propto lambda minus 4" and "a ds propto lambda -6.92": the word "propto" is left in the speech and the exponent has no "to the power".
- mo5-59: "Phi ell equals Phi 0 e -c ell".
- Fix: "y equals 5.38 times x to the power 0.90"; "0.30 times chlorophyll to the power 0.7"; "N of D falls as D to the power minus xi, with xi equal to gamma plus 3"; "varies as lambda to the power minus 4.32".
- Fix in code: in `latex_words` extend `\^\{(-?\d+)\}` to decimal exponents and output " to the power -x "; replace `\propto` by "proportional to"; read "e^{-c l}" as "e to the minus c ell"; convert `\circ` to "degrees" (currently "circ" survives in mo2-22 and mo5-62).

**4. Unit converter produces wrong words (speech.py).** Order of the regex list and missing entries:
- "µmol m⁻² s⁻¹" becomes "micrometres ol per square metre s⁻¹" (mo6-80) because `µm` matches inside µmol.
- "kg m⁻³" becomes "k grams per cubic metre" (mo6-81, mo8-109) because `g m⁻³` matches inside kg.
- "cm s⁻¹" becomes "c metres per second" (mo8-108, mo8-109) because `m s⁻¹` is tried before `cm s⁻¹`.
- "µM" becomes "micro M" (mo6-75, mo6-76); "µm⁻¹ ml⁻¹" becomes "micro per metre ml⁻¹" (mo5-68).
- "g kg⁻¹" is left in Unicode (mo2-21); "s⁻¹", "ml⁻¹", "₀", "ℓ", "′" (S′, 19′-BF, theta′) and "CO₂", "log₁₀" survive (mo1-5, mo1-13, mo3-29, mo3-41, mo5-59, mo5-68, mo7-104).
- Singular: "above 1 milligrams per cubic metre" (mo3-28).
- "5°S, 150°W" reads "5 degreesS, 150 degreesW" (mo6-82, mo8-113).
- "ten to the 4" (mo2-22) should be "ten to the fourth" or "times ten to the four".
- Fix: put longer patterns first and add a negative look-behind `(?<![A-Za-zµμ])` before every unit regex; add entries for kg, µmol, µM, ml⁻¹, µm⁻¹, g kg⁻¹, cm/s; pluralise by number (1 -> singular); "°S/°W/°N/°E" -> "degrees south/west/north/east"; a table for primes ("S prime", "nineteen prime").

**5. URLs, dates and slashes are read as "per".** 66 slides contain "per" made from "/" or from ratios; most are fine after a unit ("per metre"), but these are wrong:
- URLs: mo7-92 "http: per per marine.rutgers.edu per cool", mo8-116 "https: per per biogeochemical-argo.org per". Fix: drop the address from speech: "the address is given on the slide".
- Dates: mo8-115 "2025 to 06 to 17", mo8-117 "2019 per 03 per 17", mo6-76 "2005 per 2006". Fix: "17 June 2025", "17 March 2019", "2005 and 2006".
- Names: "Topex per Poseidon" (rs4-45, 46, 47), "R per V Pelican / R per V Ocean Colour" (mo4-51), "R per P flip" (mo7-91), "STB7 per 8" (mo2-27), "Boussole per DYFAMED" (mo8-107), "in c per cubic metre" (mo5-67), "N per V" (mo5-63). Fix: a small lookup (Topex Poseidon; research vessel Pelican; research platform FLIP) and "/" -> a space between names.
- Ratios: "b B P per b P", "a N A P per a ph(400)", "443 per 555" are understood but should say "divided by" or "over".

**6. Caption-only slides (about 35).** They describe the picture and say "The slide is illustrative" (7 slides) but give no teaching point. List: mo7-85, 86, 87, 88, 89, 90, 93, 95, 96, 99, 100; mo3-30, 39, 40; mo1-1, mo1-6; rs1-10; mo4-54, 55; mo5-60, mo5-70; mo8-107, 110, 112, 116, 119; lt1-1, lt1-4; bo1-9; bo2-16. Rule: each slide must answer "what should I remember from this?" in one sentence; otherwise merge it into its neighbour.
- mo7-95 now (33 words, shortest of the course): "A photograph of a float in the water, slightly inclined with its top at the surface, and a research ship in the background. The slide is illustrative."
- Fix (merge 94-96 into one segment): "A float is launched from a ship in a few hours, and then works alone. Between profiles it drifts at depth; at the end of each cycle it comes up and reports by satellite, so the only ship needed is the one that puts it in the water."
- mo7-86 to 90 (five ship photographs, about 70 words each): one segment, "Ship work in five steps: lower the rosette, read the profile on screen, close bottles at chosen depths, filter on board, deploy instrument frames. Each step gives precise data at one point; that is the strength and the limit that the next slides address."
- mo3-39 + mo3-40 + mo3-30 (48, 55, 58 words): merge the two CDOM pictures into one: "Dissolved coloured matter is visible to the eye: river water is tea-coloured, and the darker the liquid, the more it absorbs in the blue."
- lt1-4 duplicates lt1-2 ("the same slide as page 2 with one more sentence") and ends with "Say it slowly". Fix: delete the repeat and keep the sentence "Colour is not a property of the water alone; it is the result of what is dissolved and suspended in it" as the closing line of lt1-2 or lt1-5.

**7. Over-long, enumerative slides (too dense for about one minute).** 18 slides over 170 words; the longest: mo5-68 (242), mo3-45 (220), mo6-84 (218), mo5-71 (215), mo4-57 (200), mo6-76 (199), mo6-80 (191), mo6-75 (189), mo3-41 (187), mo1-5 (183), mo2-22 (182), mo5-66 (182), mo6-77 (179), mo7-101 (178), mo3-42 (177), mo2-24 (174). 126 sentences have at least 40 words; the worst: mo7-101 (110 words), mo5-68 (98), mo1-10 (96), mo5-59 (91), mo6-75 (83), mo8-109 (81), mo6-76 (79), mo2-27 (77), mo6-84 (76, 75), mo2-22 (76).
- mo7-101 now: one sentence listing seven items, then "On the page items 1, 3, 5 and 7 are black and items 2, 4 and 6 are grey; the lecturer does not explain this emphasis."
- Fix: "Autonomous platforms contribute in seven ways, in three groups. For ocean colour itself they extend the satellite signal into the ocean interior, they validate the level-2 and level-3 products, and they reveal processes in the interior that ocean colour misses. For models, they validate the two kinds of primary-production model, based on chlorophyll or on carbon, and the coupled circulation and biogeochemical models, and they supply data for future assimilation. Last, the dense databases they build give trends for climate science."
- mo1-10 (five reasons in one 96-word sentence): "Why do we care about IOPs? Five reasons. One, they control how light travels in water: photosynthesis, visibility, ultraviolet, predators and prey. Two, they set the heating rate, and so the depth of the mixed layer. Three, they are proxies of chlorophyll, CDOM, POC, PIC and size. Four, they can be measured continuously. Five, they can be retrieved from space."
- mo5-68 (242 words, dropped equations, unit bugs): split into two 60-second segments: (a) size distribution and the Junge slope; (b) the relation xi = gamma + 3 and how to use it. Move the "Convention warning" to the end as a separate, plain sentence: "Careful with the convention: in this lecture N of D is the number per diameter class; in the textbook the exponent is often written for the number per logarithmic interval, and it then shifts by one."

### Severity B (accuracy, logic, clarity)

**8. Statements that the slide's own numbers do not support, or that are too strong.**
- mo2-24: "Message: blue light is removed mostly by scattering and red light by absorption". The same script gives a_w about 0.005 and b_w about 0.005 to 0.007 near 415 to 440 nm: they are equal, not "mostly scattering". Fix: "In the blue, pure water loses about as much light by scattering as by absorption; from the green onward absorption takes over, and by 700 nanometres it is almost a thousand times larger."
- lt1-7 and lt1-15: "Absorption therefore decreases the signal, scattering increases it" vs lt1-15 "backscattering creates it". Only backscattering sends photons back out. Fix lt1-7: "... it must first be scattered backward and then leave the water. Absorption decreases the signal, backscattering increases it."
- mo5-61: "Measuring both a and c gives the scattering b for free: b equals c-a. This is the standard way". A reflecting tube does not collect all scattered photons; the ac-type meters need a scattering correction. Fix: "... gives b as c minus a, once the absorption tube has been corrected for the scattered light it misses."
- mo5-64: small particles "dominated by refraction and reflection (Rayleigh scattering) ... response proportional to the volume". Rayleigh scattering is not refraction and reflection, and scattering by a very small particle grows with the square of the volume. Fix: "For small particles the response is closer to the volume of the particle, not its area; for absorption this holds, and Rayleigh scattering rises even faster (with volume squared)." Mark as "the slide's simplification".
- rs4-39: "A small spectral effect with no arc shows non-spherical particles" -> "suggests". mo4-57: "It overturns the simple view..." -> "It corrects the simple view". rs3-27: "The lesson: products from one sensor are not independent confirmations" is the editor's inference; say "so".
- mo3-41: "fulvic acid (marine origin) ... humic acid (terrestrial)" is the slide's simplification; add "roughly".
- mo2-27: "Exact numbers were not read from this slide" and then "reflectance reaching about 0.1 near 400 nanometres": pick one. mo4-53: "b P (per metre, left axis, from 4.95 to 6.55)": these cannot be the axis limits of a scattering coefficient in m^-1 (probably tick labels read wrongly); check the slide and drop the numbers.
- rs4-45: "to avoid aliasing the 24-hour tides". The classic argument is that a sun-synchronous orbit would alias the solar tide S2 (12 h period) into a constant. Check the slide text; if the slide says 24 h, flag it as the slide's wording.
- mo7-94: the float "submerges and sinks to 2000 m, drifts, and rises". A standard Argo cycle parks at about 1000 m, goes down to 2000 m and profiles on the way up; the slide marks both layers. Fix: "parks at 1000 metres, drops to 2000 and profiles on the way up".
- mo8-117: "Each ascent gives all the variables of slide 97" (slide 97 has a transmissometer, the BGC-Argo list has oxygen and temperature). Fix: "the same kinds of variables as slide 97".
- rs2-11 vs rs2-13: "the 36 000 kilometres of a geostationary one" vs "about 35 800 kilometres". Use "about 36 000 kilometres altitude (35 786 to be exact)" once, and say that the law gives the altitude from the 24-hour period.

**9. Inconsistency between slides that the scripts do not reconcile.**
- Part numbering: mo1-2 "part 4 of the lecture (new platforms)" and mo1-9 (four parts, new platforms = part 4) vs mo7-85 "Part III of the lecture, 'Towards new platforms'". Use "part 4" everywhere or explain.
- Spectral exponent of particle scattering: mo4-49 "mean value around minus 1", mo4-50 "weaker than an exponent of minus 1, closer to flat", mo4-51 "centred on about minus 0.3" for b_p and "near minus 1" for b_bp. Add one bridge sentence in mo4-50 and mo4-51: "Older compilations gave minus 1 for scattering; the direct measurements of the next two slides give about minus 0.3 for total scattering and about minus 1 only for backscattering."
- mo5-71 says samples with high POC per chlorophyll have the higher backscattering ratio (0.015 to 0.035), while the closing line says "organic (low n) or mineral (high n)" and mo6-84 says a bloom has a low ratio. The listener needs the bridge: high POC per chlorophyll means detrital or non-phytoplankton organic matter, which is denser, so a higher n than living cells.
- mo6-80 "fluorescence falls at midday" vs mo6-81 "fluorescence shows no day-night cycle" (deep maximum, no quenching): add "at depth there is no quenching".
- "diel" (mo6-82) vs "diurnal" (mo6-81): pick one (and say "day-night cycle" once).
- mo3-45: "the minimum lies in the blue-green where water absorbs least" vs the numbers "minimum of about 0.03 at 400 to 420 nanometres" (blue) and then Case 2 "near 570, not at 410". Fix: "In Case 1 water the minimum is in the violet-blue, near 410; in Case 2 it moves to the green-yellow, near 570."

**10. Redundant content between lectures, not acknowledged.** The radiative transfer equation is taught at rs1-5, mo1-5 and lt1-10; the elements of radiometry at rs1-3 and lt1-8; the definition of ocean colour radiometry at mo1-7 and lt1-6; the chlorophyll product time line at rs3-26 and bo1-2; the POC method at rs3-28 and bo1-8; the semi-analytical formula at rs3-23, bo1-3, lt2-19. Each repeat should say what is new: "You met this equation in the remote-sensing lecture; here the point is..." Only lt1-8 and lt1-10 do it partially. Also the slide-number convention is the deck's own (rs 1-50, mo 1-120, lt 1-24, bo 1-18), so "slide 16" exists four times. Fix: always "slide N of the Marine Optics lecture"; use "slide" not "page" (5 "page" vs 25 "slide" references, e.g. rs1-3 "page 16 of the IOP-AOP slides", lt2-19 "page 18").

**11. Symbols used before they are introduced or never spoken.**
- rs4-40 "the index j (the slide does not define it; it indexes the size distribution)": a guess. rs4-43 "different Junge slopes" appears before the Junge law (mo5-68). lt1-13 "eta in percent (horizontal axis, as we read it)". mo4-56 "Q A, Q B, Q C and Q B B" are never said to be the efficiency factors for absorption, scattering, attenuation and backscattering. lt1-12 "normalised reflectance", "average cosines", "K of the radiance" undefined. rs3-23 "a factor 0.085 to 0.1" (f'/Q) and lt2-19 "0.54 f per Q" are unexplained constants. rs2-11 "law 3 is written with H". lt1-9 gives three irradiances without naming E zero, E d, E u.
- Fix: name the symbol in words at first use: "the scalar irradiance, E zero", "the efficiency factors for absorption, scattering and backscattering, Q sub a, Q sub b and Q sub b b". If the slide does not define a symbol, do not voice it.

**12. Symbols voiced as letter strings.** 95 slides contain forms like "a W", "b W", "a P", "a cdm", "a nap", "a phi", "b B P", "Q A(440)", "beta w", "delta w", "phi i", "c P(660)". Particular danger: the single letter "a" before a subscript is read as the article, so "a cdm(443)" sounds like "a C D M". Examples: mo2-24 ("The graph shows a W and b W in per metre", 7 hits), mo3-41 ("a D S (or a Y S, or a cdom)"), mo3-33 ("Q A(440)"), mo4-56, mo6-72.
- Fix in the script (preferred): at the first mention, say the name: "the absorption of water, a sub w". Then use the short name in words, not letters: "pure-water absorption", "particulate backscattering", "the CDOM absorption".
- mo2-24 fix: "Pure-water absorption has a minimum of about 0.005 per metre near 415 nanometres, and rises to about 0.6 per metre at 700. Pure-water scattering falls from about 0.007 per metre at 400 nanometres to about 0.0007 at 700."
- Fix in code: a dictionary in speech.py mapping the recurring forms (a_w, b_w, a_p, a_ph, a_phi, a_nap, a_cdom, a_cdm, b_bp, b_p, c_p, Q_a) to words; map "a" followed by a capital subscript to "a sub".

**13. Numbers and lists that are hard to hear.** Average 6.6 numerals per slide, but 12 slides exceed 19: mo6-84 (33), mo5-68 (26), mo3-45 (26), mo4-58 (25), mo3-42 (25), mo2-24 (24), mo4-48 (23), mo2-22 (23), mo5-66 (21), mo3-29 (21). Worst for audio: mo8-115 ("operational floats 788; suspended particles 551; downwelling irradiance 166; pH 451; nitrate 447; chlorophyll a 551; oxygen 782; full BGC 77"), mo4-55 (species names and strain lists), mo5-66 (five panels, five data sets), mo4-48 (log beta values plus three panels), bo2-17 (nine flag names: LAND, HIGLINT, HILT...), mo3-29 (eight carotenoid names and 19'-BF), mo3-42 (table values).
- Rule: at most three numbers per sentence, and say the trend first. mo8-115 fix: "About 790 biogeochemical floats are operating. Nearly all carry oxygen; about 550 carry chlorophyll and particle sensors, 450 nitrate or pH, 170 irradiance, and 77 carry the full set."

**14. Too-thin slides that hide a teaching chance.**
- mo5-60 (transmissometer): it states the acceptance-angle problem and stops. Say the consequence: "Because the real acceptance angle is small but not zero, a little forward-scattered light reaches the detector, so c is slightly underestimated."
- mo5-70: 118 words, ends with "Values are read from the graphs" and no message. Add: "Lesson: gamma, the mean diameter and the Junge exponent change together with depth, so the attenuation spectrum tracks the size of particles."
- mo8-112: only describes the zig-zag sampling; add the point (backscattering highest near the surface and along a sloping layer = particles tied to a water mass).
- mo4-54, mo8-110: a citation or title page; the spoken text reads journal, volume and pages. Fix: "A recent paper asks how much phytoplankton contribute to backscattering. The next slides show the culture data."
- mo3-35, mo3-43 are accurate but give no equation in words: a_nap(lambda) equals a_nap(lambda 0) times e to the minus S (lambda minus lambda 0).

**15. Weak or padded "Why it matters" lines (31 slides).** Exam coaching in the narrative: mo2-20 "Expect a numerical question on it", mo7-101 "A good self-test: give three contributions...", bo2-17 "Quoting matchup limits and explaining five flags shows that you know how a satellite product is validated", mo8-115 "a quick question is ...". Tautology: mo3-45 "This page summarises the whole absorption part and is the natural way to review the whole absorption part". Inflated: rs1-5 "Every optical property of the course is a term of this equation", mo1-5 "Every later slide of the course is a piece of this equation", rs1-3 "Four quantities carry the whole course", mo5-63 "master equation", mo4-57 "overturns". Fix: one sentence of physics, or nothing. Put the test tips in the exercise layer.

### Severity C (style)

**16. Template openings.** 15 sentences begin "The title..." and 24 "The slide ..." ("The slide says / shows / gives / lists / states / defines / notes" 20 times, "the slide" in total 89 times in 69 slides); "The graph / figure / plot / map / diagram / table shows / gives / compares" 25 times in 24 slides; "This is / This page / This sentence / This one sentence" 19 times. See statistics in section 4 for the rewrite pattern.

**17. Hedge boilerplate.** "Values are read from the graph(s) / figure / colour bar / approximate" 32 times in 28 slides; "about / roughly / almost / nearly" 131 times; but many numbers are given to three significant figures (0.076, 0.033, 6542, 4482). Use one hedge at the first number, round to one or two significant figures, and drop the boilerplate sentence.

**18. Colour cues for an audio-only listener.** 167 colour words in 76 slides ("written in red", "the blue box", "the red arrow", "in grey"). Fine while the slide is in view (the podcast syncs slides), but each colour cue should be paired with the meaning: "in red, the atmospheric correction".

**19. Title punctuation and openers.** "What is ocean colour radiometry?." (mo1-7, lt1-6), "Why do we care about IOPs?." (mo1-10), "Where are Case 1 and Case 2 waters?." (mo1-15), "How good is the power law?." (mo4-52), "Which band is the maximum in OC four?." (bo1-12): `make_units.py` strips "." but not "?". Many first sentences repeat the title (mo1-6, mo3-41, mo4-49). Fix: `rstrip('.?!')` then add the right mark; start with the content.

**20. The ending and the bridges.** The course ends on NDWI (bo2-18), which reads as an extra; only 11 slides say "next/previous slide/continued". Add a one-line bridge at each lecture boundary (for example end of mo6: "We now know how each component changes the properties; the last part shows which platforms measure them"), and close bo2 with the chain: "components, inherent properties, light field, reflectance, and back again by inversion".

---

## 3. Slides to rewrite first (priority order)

Tier 1, rewrite now (meaning or listening is broken):
mo5-68, mo5-59, mo5-62, mo5-65, mo5-66, mo2-22, mo2-20, mo2-23, mo2-24, mo1-5, mo3-33, mo3-34, mo3-41, mo4-49, mo4-50, mo4-51, mo4-53, mo6-83, mo6-74, lt1-7, lt1-14, lt2-16, lt2-18, rs1-7, rs4-35, bo1-3, bo1-7, bo1-11, bo1-13, mo7-92, mo8-115, mo8-116, mo8-117, mo6-80, mo8-108, mo8-109, mo1-9, mo7-85.

Tier 2, rewrite to cut length or add the missing message:
mo3-45, mo6-84, mo5-71, mo4-57, mo6-76, mo6-75, mo6-77, mo7-101, mo1-10, mo3-42, mo5-66, mo5-70, mo5-60, mo5-61, mo5-64, mo6-79, mo6-81, mo6-82, mo3-29, mo4-48, mo4-55, bo2-17, bo2-18, lt2-24, lt2-21, lt2-23, rs3-30, rs4-40, rs4-43, lt1-12, lt1-13.

Tier 3, merge or give a teaching point (caption-only):
mo7-85 to 90, mo7-93 to 96, mo7-99, mo7-100, mo3-30, mo3-39, mo3-40, mo1-1, mo1-6, rs1-10, mo8-107, mo8-110, mo8-112, mo8-116, mo8-119, lt1-1, lt1-4, bo1-9, bo2-16, mo4-54.

Good models to imitate: rs3-21 (the 90 % problem), rs3-22 (black pixel and its failures), mo1-11 (two defining properties), mo2-21, mo3-45 (first half), mo6-74, mo7-102, mo8-111 (the comparison that separates quenching from loss), lt1-10 (an equation spoken in words), lt2-20 (forward and inverse).

---

## 4. AI-template statistics (EN spoken units, 212 slides)

| Template | Occurrences | Slides |
|---|---|---|
| "Message:" / "The message is" | 37 (16 begin a sentence "Message: the...") | 37 (mo4 7, mo3 6, mo6 6, mo5 4, mo8 4, mo1 3, mo2 3, mo7 2, rs1 1, bo2 1) |
| "Why it matters." (added by make_units) | 31 (29 start the closing sentence) | 31 (mo1 5, mo5 5, rs1 4, mo3 3 ...) |
| "(the equation is shown on the slide)" | 34 (first block only) | 34 |
| "Values are read from ... / read from the graph / approximate" | 32 | 28 |
| "The slide ..." (any) | 89 | 69 (27 with "The slide says/shows/gives/lists/states/defines/notes/adds/is") |
| "The figure / graph / plot / map / diagram / table shows / gives / lists / compares" | 25 | 24 |
| "The title ..." sentence start | 15 | 15 |
| "This is / This page / This sentence / This one ..." | 19 | 19 |
| "for the file" family (Correction / Caution / Note / Reading note / Precision / Important for the file) | 14 | 14 |
| "we / our" (we read, we do not use, our example) | 24 | 23 |
| Teacher imperatives (Teach, Ask the class, Point to, Warn, Stress, Make the class see, Draw, Follow, Say it, Notice, Mention) | 22 | 19 |
| "does not define / not written / cut off / not legible / not on the slide" | 17 | 16 |
| "The slide is illustrative / an illustration" | 7 | 7 |
| "The lesson / the point / the reading / Reading:" | 12 | 12 |
| Emphasis words (master equation, the whole course, every later, every, key, crucial, fundamental, essential, critical) | 22 | 19 |
| Colour cues | 167 | 76 |
| "about / roughly / almost / nearly" | 131 | 64 |
| Series "X, Y and Z" (regex, over-counts genuine enumerations of data) | about 126 | about 95 |

Sentence length: 1,103 sentences, mean 20.9 words, median 19; 246 have more than 30 words, 126 have 40 or more, 5 have 90 or more. Slide length: 104 of 212 spoken slides contain no interpretive word (Message / Why it matters / lesson / because / explains ...) by a rough regex; in practice about 35 are real caption-only slides (concentrated in mo7, rs4, lt1, bo1).

Where the templates cluster: "Message:" and "Values are read" fill mo3-mo6 (slides 28 to 84); "for the file" fills rs1, rs2, lt1, lt2, bo1; caption slides fill mo7 and mo8.

Rewrite pattern for the most frequent templates:
- "The slide says that X" -> "X." (state the fact)
- "The graph shows a W and b W on a log axis ... Message: blue light is removed ..." -> "Pure water absorbs least near 415 nanometres ... so the clearest water is blue." (result first, axes second)
- "Values are read from the graph." -> delete; keep "about" on the numbers.
- "Why it matters. This page links ..." -> a closing sentence that says what to do with the result: "Use this slide when a question gives you a ratio and asks for the particle type."
- "Point to the colour bar: ..." -> "On the colour bar, the visible range is only a narrow slice, 400 to 700 nanometres."
- "Message: no single platform covers all scales, which is the motivation for part 4" -> "So no single platform covers every scale, and that is why part 4 turns to new platforms."

---

## 5. Speech-readiness patterns (spoken version) and how to fix

| # | Pattern | Slides | Fix |
|---|---|---|---|
| 1 | Placeholder ends unit or is followed by a continuing clause | ends: mo2-22, lt1-7; clause follows: mo1-5, mo2-20, mo3-34, mo4-52, mo4-53, mo5-59, mo5-62, mo5-68, mo6-74, mo6-83, lt2-18, bo1-13; antecedent missing: rs1-7, rs4-35, mo3-31, mo3-33, mo3-41, mo4-48, mo4-49, mo4-51, lt1-14, bo1-3, bo1-7, bo1-11, bo2-18 | Script: speak the equation in words (see problem 2). Code: never leave a placeholder mid-clause; silent drops should also leave one short phrase. |
| 2 | Exponent or "to the power" lost; "propto" left in; "circ" left in | mo2-20, mo2-22, mo2-23, mo3-41, mo5-59, mo5-62, mo5-65, mo5-66, mo5-68 | `latex_words` for decimal powers, `\propto`, `\circ`. |
| 3 | Unit bugs: "micrometres ol", "k grams", "c metres", "micro M", "1 milligrams", "g kg⁻¹", "s⁻¹", "ml⁻¹", "degreesS" | mo6-80, mo6-81, mo8-108, mo8-109, mo6-75, mo6-76, mo5-68, mo3-28, mo2-21, mo6-82, mo8-113 | Reorder and anchor the UNIT_EN regexes; add missing units; singular for 1; add space before S/W/N/E. |
| 4 | "per" for "/" in names, URLs, dates | rs4-45, 46, 47; mo4-51; mo7-91; mo7-92; mo8-107; mo8-115; mo8-116; mo8-117; mo6-76; mo2-27; mo5-63; mo5-67 | lookup table for names; strip URLs; ISO dates to "17 June 2025". |
| 5 | Symbol strings voiced as letters ("a W", "b B P", "Q A(440)", "a cdm", "delta w", "phi i", "c P") and the article "a" | about 95 slides; worst: mo1-17 (11 hits), mo5-68 (11), mo3-43 (6), mo2-24 (7), mo4-56, mo5-62, mo5-70 | Name the quantity in words at first use; add a mapping in speech.py. |
| 6 | Left-over Unicode and punctuation | ′ (mo1-5, mo3-29, mo3-41), ₀ and ℓ (mo5-59), CO₂ (mo1-13), log₁₀ (mo7-104), "<chlorophyll>" (mo6-72, mo6-73), "+1" (mo4-51), "[ chlorophyll ]" (mo5-65), "( theta, phi )" with inner spaces (39 slides) | Add to speech.py: prime -> "prime"; subscript digits; remove angle and square brackets; "+1" -> "plus one"; tighten spaces inside parentheses (the parenthesis spaces are harmless to TTS but show that the converter inserts spaces). |
| 7 | Double punctuation and odd openers | "?." in mo1-7, mo1-10, mo1-15, mo4-52, lt1-6, bo1-12; "Slide N." with N repeating across lectures | `rstrip('.?!')`; say the lecture name once at the start of each lecture part. |
| 8 | Abbreviations: spelling choices and gaps | "viers" for VIIRS (say "veers"), "polder", "meris", "modis", "smos" lower-case (fine if the voice says them as words; check), "sea bass" for SeaBASS, "A U V gliders"; not in ABBR: GLI, OCTS, S-GLI, TOMS, HIAC, JGR, NOMAD, QAA, MBR, NN, ESD, PHYSAT, DORIS, GRACE, OLIPAC, EUMELI, HOTS, BOFS, ac-9, MORS, HYPERTEACH | Extend ABBR; listen to one sample of each on the real voice. |
| 9 | Long sentences (over 60 words) | mo7-101, mo5-68, mo1-10, mo5-59, mo6-75, mo8-109, mo6-76, mo2-27, mo6-84, mo2-22, mo2-20, lt2-24, mo4-46, mo6-80, mo6-82, mo3-28, mo3-45, lt1-13, bo2-17, mo4-51, mo4-55, mo4-47 | Split at the semicolon; max 25 words per sentence in new text. |
| 10 | Number-dense lines | mo8-115, mo6-84, mo5-68, mo3-45, mo3-42, mo4-58, mo2-24, mo4-48, mo5-66, mo3-29 | See problem 13. |
| 11 | Citations read aloud (authors, journal, volume, pages, licence) | mo2-26, mo4-54, mo6-77, mo8-106, mo8-110 ("Biogeosciences Discussions, 5, 2839 to 2865, 2008, a Creative Commons licence") | Say "a paper by Sackmann and colleagues"; keep the reference in the written page. |
| 12 | Greek names that the voice may misread | xi (mo5-68, mo5-71), chi (mo5-62), eta (mo5-69, lt1-13), nu, gamma in "c p(lambda) equals A lambda - gamma" | Spell phonetically once ("xi, said ksee"); better, name them by role: "the size slope" and "the attenuation slope". |

---

## 6. Style guide for the rewrite (10 rules)

1. Write for the listener, not the lecturer. No "for the file", "we read", "teach", "ask the class", "the slide does not define". Editor's notes live in the written script only.
2. Result first, figure second: the first sentence says what the slide teaches; the second says how to read the axes. ("Clear water is blue because pure water absorbs least near 415 nanometres. The graph shows ...")
3. One idea per sentence, 25 words at most, at most three numbers per sentence. Split at semicolons.
4. Name every symbol in words at its first use and never voice a symbol that the slide does not define. Use words for the quantity afterwards ("the particulate backscattering", not "b B P").
5. Say each central equation in one plain sentence ("reflectance is proportional to backscattering divided by absorption"); never leave a placeholder inside a sentence. Use "to the power", "to the minus", "divided by".
6. Hedge once, with "about", and round to one or two significant figures. No "Values are read from the graph." boilerplate.
7. Vary the openings; retire "The slide shows", "The title says", "This page", "Message:", "Why it matters." Connect slides with a real bridge ("This is why...", "So the next question is...").
8. Claim only what the slide supports: "suggests" for inference, "simplifies" for the slide's own shortcut, and avoid "master equation", "carries the whole course", "overturns".
9. When content repeats an earlier slide, say so and say what is new ("You met the equation in the remote-sensing lecture; here it introduces the boundary conditions"). Refer to slides as "slide N of the <lecture name>".
10. Keep spoken text free of URLs, dates as digits, citations, and lists longer than four names; every segment ends on a sentence that the listener can remember, and every lecture ends with the chain components, inherent properties, light field, signal.
