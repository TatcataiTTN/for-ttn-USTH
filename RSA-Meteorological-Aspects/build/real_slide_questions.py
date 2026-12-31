# -*- coding: utf-8 -*-
"""Genuine lecturer-printed in-line questions, extracted verbatim from the ORIGINAL RSA slide
decks (OCR text + rendered slide images, cross-checked against the bilingual narration already
in build/lec{1..6}_data.py and lectures/L{1..6}.html) -- NOT from data/bank.json, which is
entirely self-generated. This is a separate dataset: every question here is something the
lecturer (Thanh Ngo-Duc) actually printed on a slide ("Q:", "Qn:", "Exercise #n:", "Quizz ..."),
excluding the archived "Practice #1/2/3" Python/real-data assignments (already a separate site
feature under practice/).

SCHEMA -- each entry in REAL_Q:
    id            "L<n>-<seq>" -- stable string id, sequential per lecture.
    lec           "L1".."L6".
    slide         int -- the slide (= id="sN" in lectures/L{n}.html = PDF page number) the
                  question is PRINTED on. For a question whose full context needs an adjacent
                  slide (e.g. an unfinished table completed on the next slide), this is still the
                  slide carrying the literal question text; the other slide is in `essential` too.
    topic         str -- reuses data/bank.json's existing per-lecture topic tags where it fits;
                  a handful of new tags were introduced only where nothing fit (flagged in notes
                  and in REAL_SLIDE_QUESTIONS_REPORT.md).
    q             (EN, VI) -- verbatim original English text as printed/implied on the slide
                  (typos kept as-is, flagged in notes), and a natural (meaning, not word-for-
                  word) Vietnamese translation.
    answer_src    "lecturer_slide_<n>"  -- the lecturer's own answer, verified present on slide n
                                           (same slide or a later one).
                  "site_model_answer"   -- no lecturer answer exists anywhere in the deck; this
                                           site wrote its own answer, reasoned strictly from this
                                           lecture's own content (never outside trivia), and
                                           sanity-checked against the vetted narration before
                                           being recorded here.
    answer        (EN, VI) -- the answer text (lecturer's own words when answer_src is a
                  lecturer_slide_*, this site's own reasoning otherwise).
    essential     [int, ...] -- slide(s) that actually contain the specific fact/figure needed to
                  answer correctly. Every slide number that appears in ANY entry's `essential`
                  list has been checked against its current build/lec{n}_data.py `lvl` and, if it
                  was "v1"/"v2", upgraded to "v3" directly in that file (see UPGRADES below) --
                  the project's standing rule that an essential slide must be (TM) Core.
    supporting    [int, ...] -- illustrative/contextual slide(s), not strictly required to answer.
    notes         str, optional -- caveats, typos, dataset corrections, or why a topic tag was
                  newly introduced.

UPGRADES -- list of (lec, slide, old_lvl, new_lvl, reason_en, reason_vi): every slide that was
    tagged `essential` above and had old_lvl in {"v1","v2"} is listed here with the one-line
    reason it was promoted to "v3" (applied directly to build/lec{n}_data.py, confirmed by
    rebuilding lectures/L{n}.html with build/gen_lecture{n}.py -- see
    REAL_SLIDE_QUESTIONS_REPORT.md for the rebuild confirmation).

CONSIDERED -- list of (lec, slide, cur_lvl, reason_en, reason_vi): slides that were reviewed as
    possible essential/upgrade candidates but were NOT upgraded -- either because the slide turned
    out to be merely supporting (not the unique/specific source), or because the only question
    citing it was excluded from REAL_Q entirely (e.g. a lecturer prompt with no determinate
    answer, not independently scoreable).

Provenance note (project convention, see build/question_map.py / question_map_lib.py and
~/.claude/skills/build-complete-self-study-system/references/24-ultimate-deck-and-exam-map.md
24.4): this essential/supporting slide mapping and the site_model_answer entries were produced by
the site's builder reading the original slides, NOT approved by the course lecturer. Spot-check
before treating it as a guaranteed study shortcut.
"""

REAL_Q = []

# =============================================================================================
# LECTURE 1 -- Satellite meteorology; conventional atmospheric soundings (57 slides)
# =============================================================================================
REAL_Q += [
    dict(id="L1-01", lec="L1", slide=4, topic="history",
         q=("Q: When was the first satellite launched?",
            "Vệ tinh đầu tiên được phóng khi nào?"),
         answer_src="lecturer_slide_4",
         answer=("1959: Vanguard 2 (USA) -- cloud-cover distribution; information on the density "
                  "of the upper atmosphere. Vanguard 2 (50.8cm, 10.8kg).",
                  "1959: Vanguard 2 (Mỹ) -- phân bố che phủ mây; thông tin mật độ khí quyển trên "
                  "cao. Vanguard 2 (50,8cm, 10,8kg)."),
         essential=[4], supporting=[]),
    dict(id="L1-02", lec="L1", slide=12, topic="bands",
         q=("Wavelength channel?", "Kênh bước sóng?"),
         answer_src="site_model_answer",
         answer=("The slide poses this without stating a number -- a deliberate bridge to the "
                  "later lecture on sensing bands. The standard water-vapor absorption band for "
                  "this kind of GEO WV imaging sits near 6.3-7.3 \u00b5m, but that figure is "
                  "general remote-sensing knowledge, not stated on this slide.",
                  "Slide đặt câu hỏi này mà không nêu con số -- cố ý gợi mở sang bài sau về các "
                  "dải quan trắc. Dải hấp thụ hơi nước chuẩn cho ảnh WV địa tĩnh loại này thường "
                  "ở 6,3-7,3 \u00b5m, nhưng đây là kiến thức viễn thám chung, không phải điều "
                  "slide nêu."),
         essential=[12], supporting=[],
         notes='Topic "bands" chosen since the question is literally about a sensing-wavelength '
               "channel, even though L1 itself does not teach bands (that is L2/L6's subject)."),
    dict(id="L1-03", lec="L1", slide=13, topic="orbits",
         q=("Q: Types of Orbits of weather satellites?",
            "Các loại quỹ đạo của vệ tinh thời tiết?"),
         answer_src="lecturer_slide_14",
         answer=("Full comparison table (image on slide 14): Geostationary (GEO, ~35,786 km), "
                  "Polar Orbit (LEO, 500-1,500 km), Non-Polar LEO (500-1,500 km), Highly "
                  "Elliptical (HEO, 500-39,000 km), Sun-Synchronous (LEO, 600-800 km), each with "
                  "examples and applications.",
                  "Bảng so sánh đầy đủ (ảnh trên slide 14): Địa tĩnh (GEO, ~35.786 km), Quỹ đạo "
                  "cực (LEO, 500-1.500 km), LEO không cực (500-1.500 km), Elip rất lệch tâm (HEO, "
                  "500-39.000 km), Đồng bộ Mặt Trời (LEO, 600-800 km), kèm ví dụ và ứng dụng."),
         essential=[13, 14], supporting=[9],
         notes="Slide 13 poses the question with a LEO/GEO/HEO sketch; slide 14's table is the "
               "real answer."),
    dict(id="L1-04", lec="L1", slide=13, topic="orbits",
         q=("Q. Where on the HEO orbit is speed slowest/fastest?",
            "Trên quỹ đạo HEO, tốc độ chậm nhất/nhanh nhất ở đâu?"),
         answer_src="site_model_answer",
         answer=("Not answered on this slide or the next (confirmed: no textual answer anywhere "
                  "in the deck). By Kepler's second law: slowest at apogee, fastest at perigee.",
                  "Không có đáp án trên slide này hay slide sau. Theo định luật II Kepler: chậm "
                  "nhất ở viễn địa, nhanh nhất ở cận địa."),
         essential=[13], supporting=[14]),
    dict(id="L1-05", lec="L1", slide=21, topic="humidity",
         q=("? Is humid air heavier than dry air? \u21d2 Q. Compare the density of humid vs. "
            "dry (or less humid) air at the same T, p.",
            "Không khí ẩm có nặng hơn không khí khô không? So sánh mật độ không khí ẩm với "
            "không khí khô (hoặc ít ẩm hơn) ở cùng T, p."),
         answer_src="site_model_answer",
         answer=("Humid air is LESS dense than dry air at the same T, p. Water vapor's molar "
                  "mass (~18 g/mol) is only ~0.622x dry air's (~29 g/mol) -- the 0.62 ratio the "
                  "slide hints at.",
                  "Không khí ẩm NHẸ HƠN không khí khô ở cùng T, p. Khối lượng mol hơi nước (~18 "
                  "g/mol) chỉ bằng ~0,622 lần không khí khô (~29 g/mol) -- đúng tỉ lệ 0,62 slide "
                  "gợi ý."),
         essential=[21], supporting=[],
         notes="Slide gives the 0.62 ratio as a hint but never states the Yes/No conclusion in "
               "words."),
    dict(id="L1-06", lec="L1", slide=22, topic="humidity",
         q=("Q: Absolute humidity?", "Độ ẩm tuyệt đối?"),
         answer_src="lecturer_slide_22",
         answer=("Mass of water vapor in a fixed volume of air.",
                  "Khối lượng hơi nước trong một thể tích không khí cố định."),
         essential=[22], supporting=[]),
    dict(id="L1-07", lec="L1", slide=22, topic="humidity",
         q=("Q: Specific humidity?", "Độ ẩm riêng?"),
         answer_src="lecturer_slide_22",
         answer=("Mass of water vapor in a fixed total mass of air.",
                  "Khối lượng hơi nước trong một tổng khối lượng không khí cố định."),
         essential=[22], supporting=[]),
    dict(id="L1-08", lec="L1", slide=22, topic="humidity",
         q=("Q: A 2 m\u00b3 air parcel with mass 2 kg, mass of water vapor is 10 g. "
            "? Absolute humidity ? Specific humidity",
            "Khối không khí 2 m\u00b3, khối lượng 2 kg, trong đó 10 g là hơi nước. Độ ẩm tuyệt "
            "đối? Độ ẩm riêng?"),
         answer_src="site_model_answer",
         answer=("Absolute humidity = 10 g / 2 m\u00b3 = 5 g/m\u00b3. Specific humidity = 10 g "
                  "/ 2000 g = 0.005 = 5 g/kg (0.5%). (Verified two independent ways.)",
                  "Độ ẩm tuyệt đối = 10 g / 2 m\u00b3 = 5 g/m\u00b3. Độ ẩm riêng = 10 g / 2000 g "
                  "= 0,005 = 5 g/kg (0,5%). (Đã kiểm 2 cách độc lập.)"),
         essential=[22], supporting=[],
         notes="Slide image confirms only literal \"?\" placeholders are printed, no numeric "
               "answer."),
    dict(id="L1-09", lec="L1", slide=23, topic="humidity",
         q=("Q. Discuss two characteristics of specific humidity in this figure.",
            "Nêu hai đặc điểm của độ ẩm riêng trong hình này."),
         answer_src="site_model_answer",
         answer=("(1) Highest near the equator and near the surface, where warm air holds most "
                  "vapor. (2) Decreases with height and with latitude away from the equator -- "
                  "governed by temperature via saturation vapor pressure.",
                  "(1) Cao nhất gần xích đạo và gần bề mặt. (2) Giảm theo độ cao và theo vĩ độ xa "
                  "xích đạo -- bị chi phối bởi nhiệt độ qua áp suất hơi bão hoà."),
         essential=[23], supporting=[22],
         notes="No answer printed on this slide (MIT OCW figure only)."),
    dict(id="L1-10", lec="L1", slide=24, topic="humidity",
         q=("Q: Relative humidity?", "Độ ẩm tương đối?"),
         answer_src="lecturer_slide_24",
         answer=("Ratio of water vapor actually in the air to the maximum amount required for "
                  "saturation at that T, p. If RH > 100%, supersaturated (contrail example "
                  "given).",
                  "Tỉ số giữa lượng hơi nước thực tế với lượng tối đa cần để bão hoà ở T, p đó. "
                  "Nếu RH > 100%, siêu bão hoà (ví dụ vệt ngưng tụ máy bay)."),
         essential=[24], supporting=[]),
    dict(id="L1-11", lec="L1", slide=25, topic="humidity",
         q=("Q: Why is relative humidity ~100% in high-latitude areas where specific humidity "
            "is low?",
            "Vì sao độ ẩm tương đối ~100% ở vùng vĩ độ cao, nơi độ ẩm riêng thấp?"),
         answer_src="site_model_answer",
         answer=("Saturation vapor pressure falls steeply with temperature. Cold polar air's "
                  "tiny saturation ceiling means even a small absolute amount of vapor sits close "
                  "to it, pushing RH=e/e_s near its maximum while specific humidity stays low.",
                  "Áp suất hơi bão hoà giảm mạnh theo nhiệt độ. Trần bão hoà nhỏ của không khí "
                  "cực lạnh khiến ngay cả lượng hơi nước tuyệt đối nhỏ cũng gần sát trần đó, đẩy "
                  "RH gần tối đa dù độ ẩm riêng vẫn thấp."),
         essential=[25], supporting=[22, 24],
         notes="Lecturer's own RH(%) vs latitude chart never exceeds ~85% (narration already "
               "flags the slide's \"~100%\" as illustrative rounding)."),
    dict(id="L1-12", lec="L1", slide=27, topic="humidity",
         q=("Q: Dew point?", "Điểm sương?"),
         answer_src="lecturer_slide_27",
         answer=("Temperature to which air must be cooled, at constant pressure and moisture, "
                  "for saturation.",
                  "Nhiệt độ mà không khí phải làm lạnh tới, ở áp suất và độ ẩm không đổi, để bão "
                  "hoà."),
         essential=[27], supporting=[]),
    dict(id="L1-13", lec="L1", slide=27, topic="humidity",
         q=("Q: High dew point indicates high or low water vapor?",
            "Điểm sương cao cho biết hàm lượng hơi nước cao hay thấp?"),
         answer_src="site_model_answer",
         answer=("High. Dew point is defined through actual vapor pressure, so a higher dew "
                  "point directly means more water vapor.",
                  "Cao. Điểm sương được định nghĩa qua áp suất hơi thực tế nên điểm sương cao "
                  "hơn nghĩa là nhiều hơi nước hơn."),
         essential=[27], supporting=[],
         notes='DATASET CORRECTION: build/lec1_data.py\'s narration states "High." as if it '
               "were printed on the slide; the rendered slide image (027.webp) confirms no "
               "answer text exists on the slide at all -- this is a check-understanding question "
               "left for the student, so answer_src is site_model_answer, not the lecturer's own."),
    dict(id="L1-14", lec="L1", slide=27, topic="humidity",
         q=("Q. What happens to relative humidity as the air cools from 28\u00b0C to 20\u00b0C "
            "(same pressure, same fixed actual vapor pressure e \u2248 e_s(15\u00b0C))?",
            "Điều gì xảy ra với độ ẩm tương đối khi không khí nguội từ 28\u00b0C xuống "
            "20\u00b0C?"),
         answer_src="site_model_answer",
         answer=("RH rises as air cools: RH(28C) \u2248 45.1-45.2%, RH(20C) \u2248 72.9-73.0%, "
                  "because e_s(T) falls steeply as T falls while actual e stays fixed. (Verified "
                  "two independent ways.)",
                  "RH tăng khi không khí nguội: RH(28C) \u2248 45,1-45,2%, RH(20C) \u2248 "
                  "72,9-73,0%."),
         essential=[27], supporting=[24]),
    dict(id="L1-15", lec="L1", slide=28, topic="humidity",
         q=("Compare DT1, DT2, and DT3?", "So sánh DT1, DT2, và DT3?"),
         answer_src="site_model_answer",
         answer=("DT3 > DT2 > DT1, and T3 > T2 > T1. More water vapor traps outgoing IR more "
                  "effectively at night, keeping the night-time minimum temperature higher when "
                  "moisture (and dew point) is higher.",
                  "DT3 > DT2 > DT1, và T3 > T2 > T1. Càng nhiều hơi nước càng giữ bức xạ IR ban "
                  "đêm hiệu quả hơn, nên nhiệt độ tối thiểu cao hơn khi độ ẩm cao hơn."),
         essential=[28], supporting=[27],
         notes="Slide gives only T1/T2/T3 and DT1/DT2/DT3 boxes, no answer text."),
    dict(id="L1-16", lec="L1", slide=29, topic="humidity",
         q=("Inside the cloud? At the surface? (fill-in-the-blank for Td=?, RH=? at T=4\u00b0C "
            "near cloud top and T=21\u00b0C near the surface under rain)",
            "Bên trong mây? Tại bề mặt? (điền khuyết Td=?, RH=? ở T=4\u00b0C gần đỉnh mây và "
            "T=21\u00b0C gần bề mặt dưới mưa)"),
         answer_src="site_model_answer",
         answer=("Inside the cloud (condensation level): saturated, so Td=T=4\u00b0C, RH=100%. "
                  "At the surface under rain: likely near saturation from rain evaporation, but "
                  "not assertable as exactly 100% without more data.",
                  "Trong mây: bão hoà, nên Td=T=4\u00b0C, RH=100%. Tại bề mặt dưới mưa: nhiều "
                  "khả năng gần bão hoà, nhưng không khẳng định đúng 100% nếu thiếu dữ liệu."),
         essential=[29], supporting=[27, 24],
         notes="Both RH and Td boxes at both altitudes show literal \"?\" marks on the slide."),
    dict(id="L1-17", lec="L1", slide=33, topic="soundings",
         q=("Q. Where T=Td? Q. Where is the inversion layer? Q. Where is the cloud layer? "
            "Q. Where is the tropopause?",
            "Ở đâu T=Td? Lớp nghịch nhiệt ở đâu? Lớp mây ở đâu? Đối lưu hạn ở đâu?"),
         answer_src="lecturer_slide_34",
         answer=("Slide 34 reveals: Tropopause (sharp kink ~250 mb), Cloud Layer (~400-500 mb, T "
                  "and Td run close together -- also where T=Td), Inversion (wiggly region near "
                  "surface, 900-1000 mb, T rises with height).",
                  "Slide 34: Đối lưu hạn (điểm gãy nhọn ~250 mb), Lớp mây (~400-500 mb, T và Td "
                  "sát nhau), Nghịch nhiệt (vùng ngoằn ngoèo gần bề mặt, 900-1000 mb)."),
         essential=[33, 34], supporting=[],
         notes="Bundled as one compound question: all 4 sub-questions share the same answer "
               "slide (34). The jetstream sub-question is split out separately (L1-18) since its "
               "answer status differs."),
    dict(id="L1-18", lec="L1", slide=33, topic="soundings",
         q=("Q. Where is the jetstream?", "Jetstream ở đâu?"),
         answer_src="site_model_answer",
         answer=("Not labeled on either slide 33 or 34 (confirmed -- no jetstream marker appears "
                  "on the labeled chart). By theory: jets sit near the tropopause, where wind is "
                  "strongest.",
                  "Không có nhãn trên cả slide 33 lẫn 34. Theo lý thuyết: jetstream nằm gần đối "
                  "lưu hạn, nơi gió mạnh nhất."),
         essential=[33], supporting=[34],
         notes="Explicitly called out in the existing narration as unanswered."),
    dict(id="L1-19", lec="L1", slide=40, topic="soundings",
         q=("Q: A parcel of air at 500 hPa with a temperature of -30\u00b0C. What is its "
            "saturation mixing ratio?",
            "Khối khí ở 500 hPa, nhiệt độ -30\u00b0C. Tỉ số xáo trộn bão hoà là bao nhiêu?"),
         answer_src="site_model_answer",
         answer=("w_s(500 hPa, -30C) \u2248 0.635-0.636 g/kg -- between the chart's 0.4 and 1 "
                  "g/kg lines. (Verified two independent ways.)",
                  "w_s(500 hPa, -30C) \u2248 0,635-0,636 g/kg -- giữa hai đường 0,4 và 1 g/kg."),
         essential=[40], supporting=[37],
         notes="Slide gives gridlines as reading aids but no written numeric answer."),
    dict(id="L1-20", lec="L1", slide=41, topic="soundings",
         q=("Q: Air at 1000 hPa and 28\u00b0C has a mixing ratio of 16 g/kg. 1) RH? "
            "2) Dew point?",
            "Không khí ở 1000 hPa, 28\u00b0C, tỉ số xáo trộn 16 g/kg. 1) RH? 2) Điểm sương?"),
         answer_src="site_model_answer",
         answer=("RH \u2248 66.3-66.5%, dew point \u2248 21.1\u00b0C. (Verified two independent "
                  "ways.)",
                  "RH \u2248 66,3-66,5%, điểm sương \u2248 21,1\u00b0C."),
         essential=[41], supporting=[40, 27]),
    dict(id="L1-21", lec="L1", slide=47, topic="soundings",
         q=("Q: which area below 500 hPa is absolutely stable?",
            "Dải nào dưới 500 hPa tuyệt đối ổn định?"),
         answer_src="lecturer_slide_47",
         answer=("Between 650-600 mb, and between 800-750 mb.",
                  "Giữa 650-600 mb, và giữa 800-750 mb."),
         essential=[47], supporting=[45, 46],
         notes="Answer printed directly under the question on the same slide."),
    dict(id="L1-22", lec="L1", slide=48, topic="soundings",
         q=("Q: which area below 400 hPa is absolutely unstable?",
            "Dải nào dưới 400 hPa tuyệt đối bất ổn định?"),
         answer_src="lecturer_slide_48",
         answer=("Between 1000-950 mb.", "Giữa 1000-950 mb."),
         essential=[48], supporting=[45, 46],
         notes="Answer printed directly under the question on the same slide."),
    dict(id="L1-23", lec="L1", slide=51, topic="soundings",
         q=("Q: At what pressure level are clouds likely to form?",
            "Mây hình thành ở mực áp suất nào?"),
         answer_src="site_model_answer",
         answer=("No written answer on the slide. General rule: look for where the T and Td "
                  "curves run closest together; this lecture does not commit to a specific mb "
                  "value here.",
                  "Không có đáp án bằng chữ trên slide. Quy tắc chung: tìm nơi T và Td chạy sát "
                  "nhau nhất."),
         essential=[51], supporting=[37, 38]),
    dict(id="L1-24", lec="L1", slide=52, topic="soundings",
         q=("Q: What should be the weather? (Fort Worth sounding, 0Z 4 May 1999)",
            "Thời tiết sẽ như thế nào? (sounding Fort Worth, 0Z 4/5/1999)"),
         answer_src="lecturer_slide_52",
         answer=("\"Severe weather sounding (large CAPE), strong low-level jet.\" (CAPE 4385 "
                  "J/kg, CINH 17, LCL 918, LFC 883, EL 175.)",
                  "\"Sounding thời tiết nguy hiểm (CAPE lớn), tia thấp tầng mạnh.\" (CAPE 4385 "
                  "J/kg, CINH 17, LCL 918, LFC 883, EL 175.)"),
         essential=[52], supporting=[39, 49, 50],
         notes='NEW FINDING: the literal "Q: What should be the weather ?" header (red text, '
               "confirmed on image 052.webp) is not quoted verbatim anywhere in lec1_data.py's "
               "narration for slide 52; narration jumps straight to \"Slide's conclusion:\". "
               "The identical verbatim question also appears on slides 53, 54 and 55 (L1-25..27 "
               "below) -- all four case-study slides share this one lecturer prompt. Recommend a "
               "future narration pass quote this header explicitly; not done here since this "
               "task only edits star levels, not narration text."),
    dict(id="L1-25", lec="L1", slide=53, topic="soundings",
         q=("Q: What should be the weather? (Hanoi sounding, 26/9/2023 19:00 LT)",
            "Thời tiết sẽ như thế nào? (sounding Hà Nội, 26/9/2023 19:00 giờ địa phương)"),
         answer_src="lecturer_slide_53",
         answer=("\"Temperature is near dewpoint in all layers \u2192 rain.\" (and indeed it "
                  "rained, per the paired news photos.)",
                  "\"Nhiệt độ gần điểm sương ở mọi tầng \u2192 mưa.\" (và thực tế đã mưa, theo "
                  "ảnh báo chí đi kèm.)"),
         essential=[53], supporting=[39, 49, 50]),
    dict(id="L1-26", lec="L1", slide=54, topic="soundings",
         q=("Q: What should be the weather? (Tucson sounding, 12Z 7 Mar 1999)",
            "Thời tiết sẽ như thế nào? (sounding Tucson, 12Z 7/3/1999)"),
         answer_src="lecturer_slide_54",
         answer=("\"Large dewpoint depression throughout lower and middle troposphere\"; "
                  "\"Precipitation not likely since uplift will have difficulty saturating the "
                  "air\"; \"Diurnal temperature range at surface will be large...\" "
                  "(CAPE=0, CINH 5101, RH 10.1%.)",
                  "\"Độ hụt điểm sương lớn suốt tầng đối lưu thấp và giữa\"; \"Khả năng mưa thấp "
                  "vì nâng khó làm bão hoà không khí\"; \"Biên độ nhiệt ngày-đêm ở bề mặt sẽ "
                  "lớn...\""),
         essential=[54], supporting=[39, 49, 50]),
    dict(id="L1-27", lec="L1", slide=55, topic="soundings",
         q=("Q: What should be the weather? (Hanoi sounding, 00Z 2 Feb 2024, saturated "
            "900-1000 mb layer)",
            "Thời tiết sẽ như thế nào? (sounding Hà Nội, 00Z 2/2/2024, lớp bão hoà 900-1000 mb)"),
         answer_src="site_model_answer",
         answer=("No written conclusion on this slide (only the question and two photo "
                  "captions). A shallow saturated layer capped by drier air above is the classic "
                  "signature of shallow radiation fog -- matching the real Noi Bai airport fog "
                  "event that morning.",
                  "Không có kết luận bằng chữ trên slide này. Một lớp bão hoà mỏng bị \"đậy "
                  "nắp\" bởi không khí khô hơn phía trên là dấu hiệu kinh điển của sương mù bức "
                  "xạ nông -- khớp với sự kiện sương mù thật tại sân bay Nội Bài sáng hôm đó."),
         essential=[55], supporting=[],
         notes="Unlike slides 52-54, slide 55 gives no textual lecturer conclusion -- only two "
               "photos."),
    dict(id="L1-28", lec="L1", slide=56, topic="soundings",
         q=("Q: A parcel of air with an initial T of 15\u00b0C and dew point 2\u00b0C is lifted "
            "adiabatically from the 1000 hPa level. Determine its LCL and T at that level. If "
            "the parcel is lifted to 620 hPa, what is its final T, and how much liquid water is "
            "condensed during this rise?",
            "Một khối khí có T ban đầu 15\u00b0C và điểm sương 2\u00b0C được nâng đoạn nhiệt từ "
            "mực 1000 hPa. Xác định LCL và T tại mực đó. Nếu nâng tới 620 hPa, T cuối là bao "
            "nhiêu, và bao nhiêu nước lỏng ngưng tụ?"),
         answer_src="site_model_answer",
         answer=("LCL: P\u2248821 hPa, T\u2248-0.7\u00b0C. Final T at 620 hPa \u2248 "
                  "-15.67\u00b0C. Condensed water \u2248 2.60 g liquid water per kg dry air. "
                  "(Verified two independent ways.)",
                  "LCL: P\u2248821 hPa, T\u2248-0,7\u00b0C. T cuối ở 620 hPa \u2248 -15,67\u00b0C. "
                  "Nước ngưng tụ \u2248 2,60 g/kg không khí khô."),
         essential=[56], supporting=[39, 42, 43, 44, 45],
         notes='Slide is a blank grid ("\u00a9The COMET Program") -- explicitly confirmed on-'
               "slide that no solution is drawn; the student solves it."),
]

# =============================================================================================
# LECTURE 2 -- Cloud classification & basic interpretation of satellite images (66 slides)
# =============================================================================================
REAL_Q += [
    dict(id="L2-01", lec="L2", slide=4, topic="clouds",
         q=("Q1: Role of cloud?", "Vai trò của mây là gì?"),
         answer_src="lecturer_slide_4",
         answer=("(3 bullets, verbatim) regulate Earth's energy balance (radiation processes, "
                  "redistribution of heat); required for precipitation; indicate what type of "
                  "atmospheric processes is happening.",
                  "Mây điều hoà cân bằng năng lượng Trái Đất (quá trình bức xạ; tái phân bố "
                  "nhiệt); cần thiết cho mưa; chỉ thị loại quá trình khí quyển đang diễn ra."),
         essential=[4], supporting=[3]),
]
_ID_SERIES_L2 = [
    (19, "Q3", "Cumulonimbus (Cb)", "a tall, heaped convective cloud column over a "
        "city/mountain backdrop",
     "một cột mây đối lưu cao, chất đống trên nền thành phố/núi", [10, 16]),
    (20, "Q4", "Altostratus (As)", "an evenly gray sky with the sun showing dimly through, palm "
        "trees in frame",
     "bầu trời xám đều, mặt trời mờ xuyên qua, có cây cọ trong khung hình", [12, 16]),
    (21, "Q5", "Cirrus (Ci)", "the same photo used as the \"human observation\" example on "
        "slide 5",
     "cùng ảnh dùng làm ví dụ \"quan trắc bằng mắt người\" ở slide 5", [10, 16, 5]),
    (22, "Q6", "Cirrostratus (Cs)", "a pale blue sky covered by a thin, even, hazy veil of cloud",
     "bầu trời xanh nhạt phủ một màn mây mỏng, đều, mờ ảo", [10, 16]),
    (23, "Q7", "Altocumulus (Ac)", "the sky covered in small, evenly-spaced cloud streaks, "
        "trees in frame",
     "bầu trời phủ kín các vệt mây nhỏ xếp đều, có cây trong khung hình", [12, 16]),
    (24, "Q8", "Stratocumulus (Sc)", "long cloud bands over snow-capped mountains (New Zealand) "
        "with yellow grassland",
     "dải mây dài trên nền núi tuyết (New Zealand), có đồng cỏ vàng", [14, 16]),
    (25, "Q9", "Stratus (St)", "thin, flat horizontal cloud bands across a deep blue sky at "
        "dawn/dusk",
     "các dải mây ngang mỏng trên nền trời xanh đậm lúc bình minh/hoàng hôn", [14, 16]),
    (26, "Q10", "Cumulus (Cu)", "beautiful white heaped clouds over snow-capped Colorado "
        "mountains",
     "mây tích trắng đẹp trên nền núi tuyết Colorado", [14, 16]),
    (27, "Q11", "Nimbostratus (Nb)", "a thick, uniform gray overcast sky, bare trees in front -- "
        "typical light, steady rain weather",
     "bầu trời xám đặc, đều, cây trụi lá phía trước -- điển hình thời tiết mưa nhỏ liên tục",
     [12, 16]),
    (28, "Q12", "Cumulus", "a large cumulus cloud over a field (photo credit: Stefan "
        "K\u00e4mpfe)",
     "mây tích lớn trên cánh đồng (ảnh: Stefan K\u00e4mpfe)", [14, 16]),
    (29, "Q13", "Stratocumulus", "banded clouds reflected on a lake at sunset, distant "
        "mountains (photo credit: Jarmo Koistinen)",
     "mây dải phản chiếu trên mặt hồ lúc hoàng hôn, núi xa (ảnh: Jarmo Koistinen)", [14, 16]),
    (30, "Q14", "Cumulonimbus", "a large, dark storm cloud (photo credit: Jarmo Koistinen)",
     "mây dông lớn, nền tối (ảnh: Jarmo Koistinen)", [10, 16]),
    (31, "Q15", "Altostratus", "Richmond Bridge under an evenly gray sky with a dim sun (photo "
        "credit: Michael Bruhn)",
     "cầu đá cổ Richmond dưới bầu trời xám đều, mặt trời mờ (ảnh: Michael Bruhn)", [12, 16]),
    (32, "Q16", "Altocumulus", "small, evenly-spaced cloud flakes at sunset, bare trees (photo "
        "credit: Frank Le Blancq)",
     "các vảy mây nhỏ đều lúc hoàng hôn, cây trụi lá (ảnh: Frank Le Blancq)", [12, 16]),
    (33, "Q17", "Altocumulus (lenticular form)", "a strikingly beautiful lens-shaped, layered "
        "cloud (photo credit: Matthew Clark) -- a textbook orographic-wave lenticular Ac example",
     "mây thấu kính xếp lớp rất đẹp, dạng đĩa bay (ảnh: Matthew Clark) -- ví dụ kinh điển của Ac "
     "thấu kính do sóng địa hình", [12, 16]),
    (34, "Q18", "Cirrus", "sharp, feather-like cirrus streaks over autumn foliage (photo credit: "
        "Michael C. Hanna)",
     "vệt mây Ci dạng lông chim sắc nét trên nền lá mùa thu (ảnh: Michael C. Hanna)", [10, 16]),
    (35, "Q19", "Cirrostratus covering the whole sky", "a real 22-degree solar halo with two "
        "sun dogs either side (photo credit: Usynina Luybov) -- direct visual evidence of light "
        "refracting through Cs's ice crystals",
     "quầng mặt trời 22 độ thật kèm 2 \"ảo nhật\" (sun dog) hai bên (ảnh: Usynina Luybov) -- bằng "
     "chứng trực quan cho hiện tượng khúc xạ qua tinh thể băng của Cs", [10, 16]),
    (36, "Q20", "Cirrocumulus", "small, even ripples of cloud seen from below through a brick "
        "gap (photo credit: George Anderson) -- ends the 18-question identification series",
     "gợn sóng mây nhỏ đều nhìn từ dưới qua khe tường gạch (ảnh: George Anderson) -- kết thúc "
     "chuỗi 18 câu nhận diện", [10, 16]),
]
for _pg, _qn, _ans_en, _desc_en, _desc_vi, _sup in _ID_SERIES_L2:
    REAL_Q.append(dict(
        id=f"L2-{_qn}", lec="L2", slide=_pg, topic="clouds",
        q=(f"{_qn}: Which cloud type?", f"{_qn}: Loại mây nào?"),
        answer_src=f"lecturer_slide_{_pg}",
        answer=(f"{_ans_en} -- the photo shows {_desc_en}.",
                f"{_ans_en} -- ảnh cho thấy {_desc_vi}."),
        essential=[_pg], supporting=_sup,
    ))
REAL_Q += [
    dict(id="L2-21", lec="L2", slide=37, topic="bands",
         q=("Q: Channels for meteorological purposes?",
            "Các kênh dùng cho mục đích khí tượng?"),
         answer_src="lecturer_slide_37",
         answer=("Meteorological channels sit either at atmospheric \"windows\" (high "
                  "transmission, e.g. visible, 10-12 \u00b5m IR window) or are deliberately "
                  "placed INSIDE an absorption band (e.g. the H2O band), depending on sensing "
                  "purpose.",
                  "Kênh khí tượng đặt ở \"cửa sổ\" khí quyển (truyền qua cao, vd nhìn thấy, cửa "
                  "sổ IR 10-12 \u00b5m) hoặc CỐ Ý đặt trong dải hấp thụ (vd dải H2O), tuỳ mục "
                  "đích quan trắc."),
         essential=[37], supporting=[53],
         notes="Answer is read off the atmospheric-transmission-spectrum diagram on the same "
               "slide, not printed as text -- labelled diagram-only."),
    dict(id="L2-22", lec="L2", slide=38, topic="bands",
         q=("Q: What time in Vietnam? (printed identically under two images)",
            "Mấy giờ ở Việt Nam?"),
         answer_src="lecturer_slide_38",
         answer=('Printed directly under each image: "MTSAT, 7am VNT 29/11/2011" and "MTSAT, '
                  '4pm VNT 29/11/2011."',
                  'In ngay dưới mỗi ảnh: "MTSAT, 7 giờ sáng VNT 29/11/2011" và "MTSAT, 4 giờ '
                  'chiều VNT 29/11/2011."'),
         essential=[38], supporting=[]),
    dict(id="L2-23", lec="L2", slide=41, topic="bands",
         q=("Q: Which one has a higher albedo? (thick vs. thin cloud)",
            "Đám nào có albedo cao hơn? (mây dày và mây mỏng)"),
         answer_src="lecturer_slide_41",
         answer=('Diagram labels "Thick cloud > Thin cloud."', '"Mây dày > Mây mỏng."'),
         essential=[41], supporting=[39]),
    dict(id="L2-24", lec="L2", slide=42, topic="bands",
         q=("Q: Which one has a higher albedo? (smaller vs. bigger droplets)",
            "Đám nào có albedo cao hơn? (giọt nhỏ hơn và giọt lớn hơn)"),
         answer_src="lecturer_slide_42",
         answer=('"Smaller droplets cloud > Bigger droplets cloud."',
                  '"Mây giọt nhỏ hơn > Mây giọt lớn hơn."'),
         essential=[42], supporting=[41],
         notes="Physically this is the Twomey/aerosol-indirect-effect principle (more numerous "
               "small droplets scatter more efficiently at fixed liquid water content)."),
    dict(id="L2-25", lec="L2", slide=43, topic="bands",
         q=("Q: Which one has a higher albedo? (water droplets vs. ice droplets)",
            "Đám nào có albedo cao hơn? (giọt nước và tinh thể băng)"),
         answer_src="lecturer_slide_43",
         answer=('"More water droplets cloud > Ice droplets cloud."',
                  '"Mây nhiều giọt nước > Mây tinh thể băng."'),
         essential=[43], supporting=[41, 42],
         notes="The slide's own illustrative comparison (numerous fine liquid droplets vs. "
               "fewer/larger ice crystals in this context), not stated as a universal water-vs-"
               "ice law."),
    dict(id="L2-26", lec="L2", slide=44, topic="bands",
         q=("Q: Can we see thin cirrus well on VIS imagery?",
            "Có thấy rõ cirrus mỏng trên ảnh VIS không?"),
         answer_src="site_model_answer",
         answer=("No -- Ci over land is only ~36% albedo vs. 86-92% for thick cloud (slide 39's "
                  "table), so thin Ci has low contrast against background and is hard to see "
                  "clearly on VIS.",
                  "Không -- Ci trên đất liền chỉ ~36% albedo so với 86-92% của mây dày (bảng "
                  "slide 39), nên Ci mỏng có độ tương phản thấp, khó thấy rõ trên VIS."),
         essential=[44, 39], supporting=[16]),
    dict(id="L2-27", lec="L2", slide=45, topic="bands",
         q=('Q [marked "Q?" next to 4 arrows on a real VIS image]: Vertical structure in the '
            "clouds?",
            "Cấu trúc thẳng đứng trong mây?"),
         answer_src="site_model_answer",
         answer=("The arrows point to cloud SHADOWS cast next to bright cloud clusters -- when "
                  "sun angle is low, a tall, vertically-developed cloud (Cb-type) casts a "
                  "visible shadow on lower cloud/ground beside it, which is how vertical "
                  "development is recognised on a VIS image.",
                  "Các mũi tên chỉ vào BÓNG của mây đổ cạnh các cụm mây sáng -- khi góc mặt trời "
                  "thấp, mây phát triển thẳng đứng (dạng Cb) đổ bóng rõ lên mây/đất thấp hơn bên "
                  "cạnh."),
         essential=[45], supporting=[],
         notes='Correction vs. loose paraphrase: the actual printed text is the sidebar bullet '
               '"vertical structure in the clouds?" with a bare "Q?" marker pointing at the '
               "arrows on the image, confirmed against lectures/img/L2/045.webp."),
    dict(id="L2-28", lec="L2", slide=46, topic="bands",
         q=("Q: Fog and St cloud are not as thick as some other types of cloud, however why are "
            "their albedos relatively high?",
            "Sương mù và mây St không dày bằng một số loại mây khác, tuy nhiên vì sao albedo "
            "của chúng vẫn tương đối cao?"),
         answer_src="site_model_answer",
         answer=("Fog/St consist of many small, densely-packed liquid droplets near the surface "
                  "-- per the droplet-size principle on slide 42 (more, smaller droplets scatter "
                  "more efficiently), this gives a high albedo even without great geometric "
                  "thickness.",
                  "Sương mù/St gồm nhiều giọt nước nhỏ, dày đặc gần bề mặt -- theo nguyên lý "
                  "kích thước giọt ở slide 42, nên vẫn cho albedo cao dù không dày về hình học."),
         essential=[46, 42], supporting=[39]),
    dict(id="L2-29", lec="L2", slide=46, topic="bands",
         q=("Q: Cb is strongly vertically developed \u2192 bright in VIS. Cu in some cases has "
            "albedo higher than that of Cb \u2192 why?",
            "Cb phát triển thẳng đứng mạnh \u2192 sáng trên VIS. Cu trong một số trường hợp lại "
            "có albedo cao hơn Cb \u2192 vì sao?"),
         answer_src="site_model_answer",
         answer=("Albedo depends on the cloud's optical thickness as seen by the sensor, not "
                  "raw vertical extent -- a dense, compact Cu top with high liquid-water-path "
                  "per unit area can present more optically-thick cloud toward the sensor than a "
                  "given Cb's viewing geometry/microphysics, giving it the higher reflectance in "
                  "that instance.",
                  "Albedo phụ thuộc vào độ dày quang học của mây như cảm biến \"nhìn thấy\", "
                  "không phải độ phát triển thẳng đứng thô -- đỉnh Cu đặc, gọn có thể trình diện "
                  "bề mặt mây dày quang học hơn một Cb cụ thể."),
         essential=[46], supporting=[39, 41],
         notes="Genuinely open, no printed answer -- flagged as site model answer, not "
               "definitive."),
    dict(id="L2-30", lec="L2", slide=46, topic="bands",
         q=("Q: With VIS imagery, low clouds and snow are difficult to separate. So what should "
            "we do to separate them?",
            "Với ảnh VIS, mây thấp và tuyết khó phân biệt. Vậy nên làm gì để phân biệt chúng?"),
         answer_src="site_model_answer",
         answer=("Use a second channel/cue beyond VIS brightness -- e.g. IR brightness "
                  "temperature (snow is cold but static and matches ground temperature; cloud "
                  "has its own, often different, top temperature and MOVES over time), or "
                  "texture/context (snow follows terrain, cloud does not).",
                  "Dùng thêm một kênh/dấu hiệu thứ hai ngoài độ sáng VIS -- vd nhiệt độ sáng IR "
                  "(tuyết lạnh nhưng đứng yên; mây có nhiệt độ đỉnh riêng và DI CHUYỂN theo thời "
                  "gian), hoặc kết cấu/bối cảnh."),
         essential=[46], supporting=[47, 50]),
    dict(id="L2-31", lec="L2", slide=47, topic="bands",
         q=("Q: Advantage? [of IR over VIS, by context]", "Ưu điểm [của IR so với VIS]?"),
         answer_src="site_model_answer",
         answer=("IR works at night too, since it measures the cloud/surface's own emitted "
                  "thermal radiation rather than reflected sunlight (unlike VIS, which needs "
                  "daylight).",
                  "IR hoạt động được cả ban đêm, vì đo bức xạ nhiệt tự phát chứ không phải ánh "
                  "sáng mặt trời phản xạ (khác VIS, cần ánh sáng ban ngày)."),
         essential=[47], supporting=[38, 40]),
    dict(id="L2-32", lec="L2", slide=47, topic="bands",
         q=("Q: In IR, high cloud should be bright or dark? And low cloud?",
            "Trên IR, mây cao nên sáng hay tối? Còn mây thấp?"),
         answer_src="site_model_answer",
         answer=("Under the negative-IR convention stated on this same slide, high/cold cloud "
                  "appears BRIGHT; low/warm cloud appears DARK.",
                  "Theo quy ước IR âm bản nêu ngay trên slide này, mây cao/lạnh hiện SÁNG; mây "
                  "thấp/ấm hiện TỐI."),
         essential=[47], supporting=[50, 51]),
    dict(id="L2-33", lec="L2", slide=47, topic="bands",
         q=("Q. Fog can be seen in VIS but can not be clearly seen in IR. Why?",
            "Sương mù thấy được trên VIS nhưng không rõ trên IR. Vì sao?"),
         answer_src="site_model_answer",
         answer=("Fog sits at the surface and is nearly the same temperature as the ground "
                  "beneath it, so it gives very little IR (thermal) contrast against the "
                  "background -- whereas VIS still shows fog clearly via its reflectance, which "
                  "differs from the ground's.",
                  "Sương mù nằm sát bề mặt, nhiệt độ gần bằng mặt đất bên dưới, nên cho tương "
                  "phản nhiệt IR rất thấp -- trong khi VIS vẫn thấy rõ sương mù nhờ độ phản xạ "
                  "khác với mặt đất."),
         essential=[47], supporting=[]),
    dict(id="L2-34", lec="L2", slide=48, topic="bands",
         q=("Q: Which one is VIS, which one is IR?", "Ảnh nào là VIS, ảnh nào là IR?"),
         answer_src="lecturer_slide_48",
         answer=('Printed directly under each image: left = "IR MTSAT, 11:00JST, 29/11/2011", '
                  'right = "VIS MTSAT, 11:00JST, 29/11/2011."',
                  'In ngay dưới mỗi ảnh: trái = "IR MTSAT, 11:00JST, 29/11/2011", phải = "VIS '
                  'MTSAT, 11:00JST, 29/11/2011."'),
         essential=[48], supporting=[]),
    dict(id="L2-35", lec="L2", slide=48, topic="bands",
         q=("Q: Show the common & different points?", "Nêu điểm chung và khác biệt?"),
         answer_src="site_model_answer",
         answer=("Common: same storm system, same time, same geography. Different: VIS shows "
                  "surface/terrain detail and texture contrast (thick vs. thin cloud visible by "
                  "brightness), IR shows no surface detail but encodes cloud-top temperature "
                  "(height) via brightness under the negative convention.",
                  "Chung: cùng hệ thống mây, cùng thời điểm, cùng khu vực. Khác: VIS thấy chi "
                  "tiết bề mặt/địa hình; IR không thấy chi tiết bề mặt nhưng mã hoá nhiệt độ "
                  "đỉnh mây qua độ sáng."),
         essential=[48, 17], supporting=[44]),
    dict(id="L2-36", lec="L2", slide=52, topic="bands",
         q=("Q: Which types of E clouds?", "Mây tại 'E' là loại nào?"),
         answer_src="site_model_answer",
         answer=("Region E: medium-gray (not very cold/bright) on IR, and very bright + "
                  "rough/jumbled texture on VIS. Applying the identification criteria from "
                  "slides 17/44 (rough texture + not-very-cold IR top), this indicates a field "
                  "of SHALLOW convective cloud (Cu/Sc), not a deep Cb (which would be much "
                  "colder on IR).",
                  "Vùng E: tông xám trung bình trên IR, rất sáng + kết cấu gồ ghề trên VIS. Áp "
                  "dụng tiêu chí slide 17/44, đây là trường mây đối lưu NÔNG (Cu/Sc), không phải "
                  "Cb sâu."),
         essential=[52, 17], supporting=[44, 51]),
    dict(id="L2-37", lec="L2", slide=57, topic="bands",
         q=("Q: Can WP images be used for surface analysis?",
            "Ảnh WP (hơi nước) có dùng để phân tích bề mặt được không?"),
         answer_src="lecturer_slide_57",
         answer=('"No, can not be used for surface analysis."',
                  '"Không, không dùng để phân tích bề mặt được."'),
         essential=[57], supporting=[55],
         notes='Slide types "WP" -- near-certainly a typo for "WV" (water vapor); kept as '
               "printed."),
    dict(id="L2-38", lec="L2", slide=57, topic="bands",
         q=("Q: Can WP images be used for clouds lower than 850hPa?",
            "Ảnh WP có dùng cho mây thấp hơn 850 hPa được không?"),
         answer_src="lecturer_slide_57",
         answer=('"No, WP images rarely are used for lower 850hPa."',
                  '"Không, ảnh WP hiếm khi dùng được cho mực thấp hơn 850 hPa."'),
         essential=[57], supporting=[55]),
    dict(id="L2-39", lec="L2", slide=61, topic="bands",
         q=("Q: Identify the respective channels?", "Xác định các kênh tương ứng?"),
         answer_src="site_model_answer",
         answer=("Three real MTSAT images, same area/approx. time (29/11/2011, 11:00-13:00 "
                  "JST): the one with sharp detail under the negative-IR convention (high/cold "
                  "clouds bright) = IR; the one with strong contrast and clear surface detail = "
                  "VIS; the one that's smooth with large swirls and no surface detail = WV.",
                  "Ba ảnh MTSAT thật, cùng khu vực/gần cùng thời điểm: ảnh sắc nét theo quy ước "
                  "IR âm bản = IR; ảnh tương phản mạnh, thấy rõ bề mặt = VIS; ảnh mượt, dải xoáy "
                  "lớn, không thấy bề mặt = WV."),
         essential=[61], supporting=[47, 54, 38]),
    dict(id="L2-40", lec="L2", slide=63, topic="radiative",
         q=("Q: Tell an application of NIR 3.7 \u00b5m?",
            "Nêu một ứng dụng của NIR 3,7 \u00b5m?"),
         answer_src="lecturer_slide_63",
         answer=('"Temperature increases from 300 K to 780 K \u2192 radiation emissivity in 3.7 '
                  '\u00b5m increases 880 times, whereas in 10.8\u00b5m, it is multiplied by 8.8 '
                  'times \u2192 Identify hot spots: forest fires, volcano, etc." Real example '
                  'image: "NOAA 3.7\u00b5m, 1437, 20/8/84. Hot spots."',
                  '"Nhiệt độ tăng từ 300 K lên 780 K \u2192 emissivity bức xạ ở 3,7 \u00b5m tăng '
                  '880 lần, trong khi ở 10,8 \u00b5m chỉ tăng 8,8 lần \u2192 Xác định điểm nóng: '
                  'cháy rừng, núi lửa, v.v."'),
         essential=[63], supporting=[62, 64, 65],
         notes="CAVEAT (already independently verified in lec2_data.py's own narration): "
               "recomputing this claim from Planck's law with the slide's own (verified) c1/c2 "
               "constants gives \u2248 2932x / \u2248 18.6x, NOT 880x/8.8x -- a confirmed, "
               "unresolved discrepancy between the lecturer's printed numbers and an independent "
               "Planck-law recomputation. If quoted in a quiz, either present the lecturer's "
               "printed numbers as the \"textbook answer\" with this caveat, or use only the "
               "qualitative point (3.7 \u00b5m is far more sensitive than 10.8 \u00b5m to a "
               "sharp T increase), which remains correct either way."),
]

# -- excluded from REAL_Q (logged here, not as entries, per task instructions): --
# * Slide 13/14: "Q2: What is today's cloud type?" -- printed identically on both slides
#   (verified against OCR), a real-time in-class sky-observation prompt with NO determinate
#   content answer -- not independently scoreable without inventing a specific target. See
#   CONSIDERED below for the corresponding (no) star action.
# * Slide 60: "Q: What can you see?" -- open descriptive prompt over a real WV image, same
#   "no determinate answer" issue as slide 13/14. See CONSIDERED below.
# * Slides 5, 41, 49, 63's site-authored `<div class='ex'>` computational "Exercise" blocks
#   (ceilometer round-trip time, Cb/Ci albedo ratio, Planck c2 recomputation, 880x/8.8x
#   recomputation) -- these are site-invented study exercises (flagged VCHK2 in lec2_data.py),
#   not verbatim lecturer slide text, so out of scope for this dataset.

# =============================================================================================
# LECTURE 3 -- Enhancement of meteorological satellite images (44 slides)
# =============================================================================================
REAL_Q += [
    dict(id="L3-01", lec="L3", slide=6, topic="radiometric",
         q=("Q: 8-bits imager \u2192 how many gray shades? Q: 16-bits \u2192 ? Q: 24 bits "
            "\u2192 ?",
            "Hỏi: máy chụp 8-bit \u2192 bao nhiêu mức xám? Hỏi: 16-bit \u2192 ? Hỏi: 24-bit "
            "\u2192 ?"),
         answer_src="site_model_answer",
         answer=("An n-bit imager gives 2^n shades: 8-bit \u2192 2^8 = 256; 16-bit \u2192 2^16 = "
                  "65,536; 24-bit \u2192 2^24 = 16,777,216. (Verified two independent ways.)",
                  "Máy chụp n-bit cho 2^n mức xám: 8-bit \u2192 2^8 = 256; 16-bit \u2192 2^16 = "
                  "65.536; 24-bit \u2192 2^24 = 16.777.216."),
         essential=[6], supporting=[8],
         notes="Exact text and arrows confirmed from the slide image (OCR had dropped the arrow "
               "glyphs). Slide also shows a worked 2-bit example (4 shades) above the three "
               "questions."),
    dict(id="L3-02", lec="L3", slide=7, topic="radiometric",
         q=("Human eyes can distinguish how many grey shades?",
            "Mắt người phân biệt được bao nhiêu mức xám?"),
         answer_src="site_model_answer",
         answer=("No single number is stated on this or any later slide -- deliberately left "
                  "open. The slide itself shows four grayscale gradient bars rendered at 16, 32, "
                  "64 and 128 total shades as a \"judge for yourself\" visual demo, not a "
                  "declared answer. Commonly-cited outside figures: roughly 30-64 distinguishable "
                  "levels in one static image, up to ~700-900 when the eye adapts over time "
                  "across brightness ranges -- part of why 256 (8-bit) became the standard, with "
                  "margin.",
                  "Không có một con số cố định nào được nêu. Slide cho xem 4 dải gradient xám "
                  "dựng ở 16, 32, 64 và 128 mức như một bài \"tự quan sát và phán đoán\". Tham "
                  "khảo ngoài: khoảng 30-64 mức phân biệt được trong một ảnh tĩnh, tới ~700-900 "
                  "mức khi mắt thích nghi dần theo thời gian."),
         essential=[7], supporting=[8],
         notes="Upgrade candidate (see UPGRADES) -- slide 7's four labeled gradient bars are a "
               "genuine lecturer visual aid worth citing explicitly."),
    dict(id="L3-03", lec="L3", slide=10, topic="enhancement",
         q=("Q1. Match images A\u2013C to histograms 1\u20133.",
            "Hỏi 1. Ghép ảnh A\u2013C với histogram 1\u20133."),
         answer_src="site_model_answer",
         answer=("Reasoned visual match (not a printed key): Image B is brightest/most \"blown "
                  "out\" \u2192 Histogram 3 (mass at high DN, spike near 255). Image C is "
                  "flattest/lowest-contrast (no true blacks/whites) \u2192 Histogram 1 (narrow "
                  "cluster). Image A has the best overall contrast using a broad low-to-mid DN "
                  "range \u2192 Histogram 2 (broad spread).",
                  "Suy luận thị giác: Image B sáng/\"cháy\" nhất \u2192 Histogram 3. Image C "
                  "phẳng/tương phản thấp nhất \u2192 Histogram 1. Image A tương phản tổng thể "
                  "tốt nhất \u2192 Histogram 2."),
         essential=[10], supporting=[9],
         notes='Confirmed verbatim ("Quizz" header, "Q1. Match images A-C to histograms 1-3."). '
               "Reasoning relies on slide 9's two reading rules (position \u2192 brightness, "
               "cluster width \u2192 contrast range)."),
    dict(id="L3-04", lec="L3", slide=10, topic="enhancement",
         q=("Q2. A raw 12-bit IR scene shows clear ocean beside a developing typhoon. Which "
            "area could lose the most detail in a full-range 8-bit conversion?",
            "Hỏi 2. Một cảnh IR 12-bit thô cho thấy đại dương quang mây cạnh một cơn bão đang "
            "phát triển. Vùng nào có thể mất nhiều chi tiết nhất khi chuyển sang 8-bit toàn "
            "dải?"),
         answer_src="site_model_answer",
         answer=("Open question, no printed answer. The clear ocean is the more likely loser: "
                  "the typhoon spans a very wide brightness-temperature range while clear ocean "
                  "has a naturally narrow range; stretching the whole scene's dynamic range "
                  "(dominated by the typhoon) linearly into 8-bit compresses the ocean's narrow "
                  "true range into very few discrete DN steps, so small real ocean-temperature "
                  "differences collapse together.",
                  "Câu hỏi mở, không có đáp án in sẵn. Đại dương quang mây nhiều khả năng mất "
                  "nhiều hơn: cơn bão có dải nhiệt độ sáng rất rộng còn đại dương có dải tự "
                  "nhiên hẹp; khi nén tuyến tính toàn cảnh về 8-bit, dải hẹp thật của đại dương "
                  "bị ép vào rất ít mức DN."),
         essential=[10], supporting=[9]),
    dict(id="L3-05", lec="L3", slide=12, topic="curves",
         q=("Q. Derive the linear transformation associated with the above enhancement curve?",
            "Hỏi. Suy ra phép biến đổi tuyến tính ứng với đường cong tăng cường trên?"),
         answer_src="site_model_answer",
         answer=("\u03c6(DN) = 0 for 0\u2264DN<50; \u03c6(DN) = (255/150)\u00b7(DN\u221250) for "
                  "50\u2264DN<200; \u03c6(DN) = 255 for DN\u2265200 -- derived from the curve's "
                  "stated breakpoints (input [50-200] \u2192 output [0-255]), not printed on the "
                  "slide itself.",
                  "\u03c6(DN) = 0 với 0\u2264DN<50; \u03c6(DN) = (255/150)\u00b7(DN\u221250) với "
                  "50\u2264DN<200; \u03c6(DN) = 255 với DN\u2265200 -- suy ra từ các breakpoint "
                  "nêu trên slide, không in sẵn."),
         essential=[12], supporting=[13],
         notes="The slide shows only the curve/graph and breakpoints -- no formula is printed."),
    dict(id="L3-06", lec="L3", slide=13, topic="curves",
         q=("Linear stretch exercise. 1. Write f(DN) for the three intervals split at 50 and "
            "200. 2. Find the outputs for input DN 30, 125, 180 and 220. 3. What detail "
            "disappears at either end of the stretch?",
            "Bài tập giãn tuyến tính. 1. Viết f(DN) cho ba khoảng chia tại 50 và 200. 2. Tìm "
            "output cho input DN = 30, 125, 180, 220. 3. Chi tiết nào biến mất ở hai đầu dải "
            "giãn?"),
         answer_src="site_model_answer",
         answer=("f(DN)=0 for DN<50, f(DN)=(255/150)(DN\u221250) for 50\u2264DN<200, f(DN)=255 "
                  "for DN\u2265200. f(30)=0, f(125)=127.5, f(180)=221.0, f(220)=255. Every input "
                  "below 50 maps to 0 and every input \u2265200 maps to 255 -- distinct values "
                  "become indistinguishable (saturated) at both ends; only the 50-200 band keeps "
                  "distinguishable levels. (Verified two independent ways.)",
                  "f(DN)=0 khi DN<50, f(DN)=(255/150)(DN\u221250) khi 50\u2264DN<200, f(DN)=255 "
                  "khi DN\u2265200. f(30)=0, f(125)=127,5, f(180)=221,0, f(220)=255. Mọi input "
                  "dưới 50 ánh xạ về 0, mọi input \u2265200 ánh xạ về 255 -- bão hoà ở cả hai "
                  "đầu."),
         essential=[13], supporting=[12],
         notes="Title literally \"Linear stretch exercise\" -- one of the few slides explicitly "
               "titled as an exercise."),
    dict(id="L3-07", lec="L3", slide=24, topic="curves",
         q=("Read the BD lookup table. What RGB triplet does each brightness interval receive?",
            "Đọc bảng tra BD. Mỗi khoảng brightness nhận bộ ba RGB nào?"),
         answer_src="lecturer_slide_24",
         answer=('Directly from the "EU TABLE BD (excerpt)" printed on the same slide: '
                  "199\u2013208 \u2192 (160,160,160) light gray; 209\u2013214 \u2192 (0,0,0) "
                  "black; 215\u2013220 \u2192 (255,255,255) white; 221\u2013225 \u2192 "
                  "(136,136,136) mid gray.",
                  'Trực tiếp từ bảng "EU TABLE BD (trích đoạn)" in ngay trên slide: 199\u2013208 '
                  "\u2192 (160,160,160) xám sáng; 209\u2013214 \u2192 (0,0,0) đen; "
                  "215\u2013220 \u2192 (255,255,255) trắng; 221\u2013225 \u2192 (136,136,136) "
                  "xám trung."),
         essential=[24], supporting=[22, 23],
         notes="The one question in the lecture where the lecturer's own slide supplies the "
               "answer directly (self-checking exercise)."),
    dict(id="L3-08", lec="L3", slide=39, topic="filter",
         q=("Filter a 3\u00d73 IR window. The center is an isolated warm error. 1. What is the "
            "new center value after the mean filter? 2. What is the new center value after the "
            "median filter? 3. Which estimate is closer to the neighboring values? Why?",
            "Lọc một cửa sổ IR 3\u00d73. Tâm là một lỗi ấm đơn lẻ. 1. Giá trị tâm mới sau bộ lọc "
            "mean là bao nhiêu? 2. Giá trị tâm mới sau bộ lọc median là bao nhiêu? 3. Ước lượng "
            "nào gần giá trị lân cận hơn? Vì sao?"),
         answer_src="site_model_answer",
         answer=("3\u00d73 window (\u00b0C): row1 \u221240,\u221242,\u221241; row2 "
                  "\u221243,\u221210,\u221242; row3 \u221241,\u221240,\u221243. 1. Mean of all 9 "
                  "values = \u221238.00\u00b0C. 2. Median (5th of 9 sorted values) = "
                  "\u221241.00\u00b0C. 3. The median is far closer: the 8 true neighboring "
                  "values (excluding the outlier) average \u221241.5\u00b0C, so the median is "
                  "off by only 0.50\u00b0C vs. the mean's 3.50\u00b0C, because the mean is "
                  "pulled toward the \u221210\u00b0C outlier while the median ignores an "
                  "isolated extreme entirely. (Verified two independent ways.)",
                  "Cửa sổ 3\u00d73 (\u00b0C): hàng1 \u221240,\u221242,\u221241; hàng2 "
                  "\u221243,\u221210,\u221242; hàng3 \u221241,\u221240,\u221243. 1. Trung bình 9 "
                  "giá trị = \u221238,00\u00b0C. 2. Median = \u221241,00\u00b0C. 3. Median gần "
                  "hơn nhiều: 8 giá trị lân cận thật trung bình \u221241,5\u00b0C."),
         essential=[39], supporting=[37, 38]),
]
# -- excluded from REAL_Q: slides 14/15/16's `<div class='ex'>` blocks (piecewise linear stretch
#    / gamma correction / histogram equalization exercises) -- confirmed via BOTH OCR and the
#    rendered slide images to be purely factual/illustrative on the original slides, with ZERO
#    printed question text; these exercises were invented by lec3_data.py's author, not the
#    lecturer. Slide 43's "After class: do image enhancement for at least 5 curves..." is a
#    Python/real-data homework prompt, same family as Practice #1/2/3 -- excluded per task scope.

# =============================================================================================
# LECTURE 4 -- Precipitation & tropical cyclones (59 slides)
# =============================================================================================
REAL_Q += [
    dict(id="L4-01", lec="L4", slide=3, topic="data-sources",
         q=("A satellite gives one value for the region. Which station should we use to check "
            "it?",
            "Vệ tinh cho một giá trị cho cả vùng. Nên dùng trạm nào để đối chiếu?"),
         answer_src="site_model_answer",
         answer=("No single station is objectively \"the\" answer -- a satellite's one areal "
                  "value cannot be matched to any one point gauge without accepting some "
                  "representativeness error; in practice one would check against the station(s) "
                  "nearest the satellite pixel's center, knowing agreement will be imperfect.",
                  "Không có một trạm nào là đáp án \"đúng\" duy nhất -- một giá trị vệ tinh cho "
                  "cả vùng không thể khớp hoàn toàn với bất kỳ trạm điểm nào; thực tế sẽ đối "
                  "chiếu với (các) trạm gần tâm điểm ảnh vệ tinh nhất."),
         essential=[3], supporting=[4]),
    dict(id="L4-02", lec="L4", slide=4, topic="data-sources",
         q=("This map spans 25 Oct to 2 Nov. Can the dark blue area confirm the daily total at "
            "Hà Đông?",
            "Bản đồ này trải từ 25/10 đến 2/11. Vùng xanh đậm có xác nhận được tổng lượng mưa 1 "
            "ngày tại Hà Đông không?"),
         answer_src="site_model_answer",
         answer=("No -- the map is a multi-day (25 Oct-2 Nov) accumulated TRMM estimate at "
                  "coarse satellite resolution; it mixes several days together and smooths out "
                  "the point-scale variability a single day's gauge total captures, so it cannot "
                  "directly confirm (or refute) one station's one-day number.",
                  "Không -- bản đồ là ước tính TRMM tích lũy nhiều ngày ở độ phân giải vệ tinh "
                  "thô; nó gộp nhiều ngày và làm mượt đi biến động điểm mà tổng lượng mưa 1 ngày "
                  "của trạm ghi nhận."),
         essential=[4], supporting=[3]),
    dict(id="L4-03", lec="L4", slide=7, topic="cloud-microphysics",
         q=("Q: the needed conditions so that the formation of warm rain is more efficient? "
            '[sic -- lecturer\'s slide phrasing omits "What are"; verbatim as printed]',
            "Cần điều kiện gì để mưa ấm hình thành hiệu quả hơn?"),
         answer_src="lecturer_slide_7",
         answer=("Large particle size (large droplets capture the small ones); large cloud "
                  "vertical extent (increases the probability of collision); fast atmospheric "
                  "vertical motions.",
                  "Kích thước hạt lớn (giọt lớn bắt giọt nhỏ); mây có độ dày thẳng đứng lớn "
                  "(tăng xác suất va chạm); chuyển động thẳng đứng khí quyển nhanh."),
         essential=[7], supporting=[5, 6],
         notes='Verbatim slide text has an evident typo/omission ("Q: the needed conditions..." '
               'rather than "What are the needed conditions..."), kept as printed. New topic '
               '"cloud-microphysics" introduced: this and slides 5/6/8 are pure droplet-growth/'
               "collision-coalescence physics, unrelated to any of L4's existing 8 "
               "instrument/data-family tags (algorithms/data-sources/gridsat/himawari/microwave/"
               "radar/trmm-gpm/vis-ir)."),
    dict(id="L4-04", lec="L4", slide=11, topic="radar",
         q=("Q. An echo returns after 200 \u00b5s. How far away is the target?",
            "Tín hiệu phản hồi quay về sau 200 micro giây. Mục tiêu cách bao xa?"),
         answer_src="site_model_answer",
         answer=("r = c\u00b7\u0394t/2 = (299,792,458 m/s \u00d7 200\u00d710\u207b\u2076 "
                  "s)/2 \u2248 30.0 km. (No numeric answer printed on the slide -- only the "
                  "formula and the question; verified two independent ways.)",
                  "r = c\u00b7\u0394t/2 \u2248 30,0 km. (Slide không in sẵn đáp số -- chỉ có "
                  "công thức và câu hỏi.)"),
         essential=[11], supporting=[]),
    dict(id="L4-05", lec="L4", slide=12, topic="radar",
         q=("Q. At 40 dBZ, calculate R with both relations.",
            "Ở 40 dBZ, tính R với cả hai quan hệ."),
         answer_src="site_model_answer",
         answer=("Z at 40 dBZ = 10^(40/10) = 10,000 mm\u2076/m\u00b3; R=(Z/a)^(1/b). "
                  "Marshall-Palmer (a=200,b=1.6): R \u2248 11.53 mm/h. WSR-88D example "
                  "(a=300,b=1.4): R \u2248 12.24 mm/h. No numeric answer printed on the slide; "
                  "computed from the slide's own table.",
                  "Z ở 40 dBZ = 10.000 mm\u2076/m\u00b3. Marshall-Palmer: R \u2248 11,53 mm/h. "
                  "WSR-88D: R \u2248 12,24 mm/h."),
         essential=[12], supporting=[13],
         notes="Slide 13's own chart visually confirms both curves cross near 40 dBZ."),
    dict(id="L4-06", lec="L4", slide=17, topic="data-sources",
         q=("Q. Choose one source for a station total and another for a moving rainband over "
            "the sea?",
            "Chọn một nguồn cho tổng lượng mưa tại 1 trạm, và một nguồn khác cho dải mưa di "
            "chuyển trên biển."),
         answer_src="site_model_answer",
         answer=("For a single station's total: a rain gauge (direct point measurement). For a "
                  "moving rainband over open sea (no gauge/ground radar there): a satellite "
                  "(geostationary VIS/IR for frequent revisit, or passive-microwave/radar for a "
                  "more physically-based but less frequent look) -- the only source in the table "
                  "that actually observes the open ocean.",
                  "Với tổng lượng mưa 1 trạm: trạm đo mưa. Với dải mưa di chuyển trên biển khơi: "
                  "vệ tinh (VIS/IR địa tĩnh hoặc vi sóng bị động/radar) -- nguồn duy nhất trong "
                  "bảng thực sự quan trắc được đại dương."),
         essential=[17], supporting=[16],
         notes="The data-source table is built across slides 16 (an incomplete draft, not "
               "itself a question) and 17 (completed table + the real printed question) -- see "
               "CONSIDERED below for why slide 16 is supporting, not essential."),
    dict(id="L4-07", lec="L4", slide=18, topic="data-sources",
         q=("Q. Advantages compared to other precipitation data sources?",
            "Ưu điểm so với các nguồn dữ liệu giáng thủy khác?"),
         answer_src="site_model_answer",
         answer=("Satellites give near-global coverage including oceans and remote regions with "
                  "no gauge/radar network, with regular, physically-consistent revisit -- the "
                  "same advantages spelled out explicitly for VIS/IR on slide 21 and for passive "
                  "microwave on slide 42.",
                  "Vệ tinh cho độ phủ gần như toàn cầu, gồm cả đại dương và vùng xa xôi không có "
                  "mạng trạm đo/radar, với tần suất quay lại đều đặn."),
         essential=[18], supporting=[21, 42]),
    dict(id="L4-08", lec="L4", slide=20, topic="algorithms",
         q=('(Q: Advantage?) [inline, attached to "Combined geostationary & microwave '
            'rainfall"]',
            "(Ưu điểm?)"),
         answer_src="site_model_answer",
         answer=("It combines geostationary satellites' frequent revisit with microwave's more "
                  "physically-based rain estimate, getting both good temporal sampling and "
                  "better accuracy than either technique alone.",
                  "Kết hợp tần suất quay lại cao của vệ tinh địa tĩnh với ước tính mưa có cơ sở "
                  "vật lý tốt hơn của vi sóng."),
         essential=[20], supporting=[21, 42],
         notes='Topic "algorithms" matches how slides 29-34\'s rainfall algorithms are tagged '
               "in data/bank.json."),
    dict(id="L4-09", lec="L4", slide=21, topic="vis-ir",
         q=("Q. Can two equally bright clouds produce different rainfall at the ground?",
            "Hai đám mây sáng như nhau có thể cho lượng mưa khác nhau dưới mặt đất không?"),
         answer_src="site_model_answer",
         answer=("Yes. VIS/IR brightness measures cloud-top reflectance/temperature, not what "
                  "happens below cloud base. Two clouds with the same bright, cold top could "
                  "differ in liquid-water content or vertical structure, or one could be a "
                  "non-raining cirrus anvil rather than an actively raining cumulonimbus.",
                  "Có. Độ sáng VIS/IR đo phản xạ/nhiệt độ đỉnh mây, không đo điều xảy ra dưới "
                  "đáy mây. Hai đám mây cùng đỉnh sáng/lạnh có thể khác nhau về lượng nước lỏng "
                  "hoặc cấu trúc."),
         essential=[21], supporting=[28]),
    dict(id="L4-10", lec="L4", slide=26, topic="himawari",
         q=("Q. How a fast-moving storm (15 m/s) can travel between two images?",
            "Một cơn bão di chuyển nhanh (15 m/s) có thể đi được bao xa giữa 2 ảnh?"),
         answer_src="site_model_answer",
         answer=("At the full-disk 10-minute cadence: distance = 15 m/s \u00d7 600 s = 9.0 km "
                  "in 10 minutes. No numeric answer printed on the slide.",
                  "Với nhịp toàn đĩa 10 phút: quãng đường = 15 m/s \u00d7 600 s = 9,0 km trong "
                  "10 phút."),
         essential=[26], supporting=[]),
    dict(id="L4-11", lec="L4", slide=27, topic="himawari",
         q=("Q. Pick one band for cloud-top temperature and one for moisture aloft?",
            "Chọn 1 kênh đo nhiệt độ đỉnh mây và 1 kênh đo độ ẩm trên cao?"),
         answer_src="site_model_answer",
         answer=("Cloud-top temperature: an IR window band such as B13 (\u224810.4 \u00b5m). "
                  "Moisture aloft: the water-vapor band B08 (\u22486.2 \u00b5m), which senses "
                  "mid/upper-tropospheric humidity rather than the surface/cloud-top.",
                  "Nhiệt độ đỉnh mây: kênh cửa sổ IR như B13 (\u224810,4 \u00b5m). Độ ẩm trên "
                  "cao: kênh hơi nước B08 (\u22486,2 \u00b5m)."),
         essential=[27], supporting=[],
         notes="No answer printed on this slide (only the 16-band montage); the 16-band table "
               "on this same slide gives enough (wavelength + description per band) to derive "
               "the answer without leaving L4."),
    dict(id="L4-12", lec="L4", slide=36, topic="microwave",
         q=("Q. How can one storm appear warm in one channel and cold in another?",
            'Vì sao một cơn bão có thể "ấm" ở kênh này mà "lạnh" ở kênh khác?'),
         answer_src="site_model_answer",
         answer=("The same storm's liquid raindrops at low levels emit microwave radiation, "
                  "raising the LF-channel Tb (warm there), while its upper-level large ice "
                  "particles scatter radiation away, lowering the HF-channel Tb (cold there) -- "
                  "one storm, two physically different mechanisms dominating two different "
                  "frequency bands.",
                  "Các giọt mưa lỏng ở tầng thấp phát xạ bức xạ vi sóng, làm Tb kênh LF tăng; "
                  "hạt băng lớn ở tầng cao tán xạ bức xạ ra ngoài, làm Tb kênh HF giảm."),
         essential=[36], supporting=[37, 38]),
    dict(id="L4-13", lec="L4", slide=39, topic="microwave",
         q=("Q: Strength & Weakness of LF (emission) channels?",
            "Điểm mạnh & yếu của kênh LF (phát xạ)?"),
         answer_src="lecturer_slide_39",
         answer=("Strength: sensitive to clouds with little or no ice. Weakness: must know "
                  "terrestrial radiances without cloud beforehand; generally applicable over "
                  "oceans but not land.",
                  "Điểm mạnh: nhạy với mây có ít hoặc không có băng. Điểm yếu: phải biết trước "
                  "bức xạ nền mặt đất khi không mây; áp dụng tốt trên đại dương nhưng không tốt "
                  "trên đất liền."),
         essential=[39], supporting=[]),
    dict(id="L4-14", lec="L4", slide=40, topic="microwave",
         q=("Q: Strength & Weakness of HF (scattering) channels?",
            "Điểm mạnh & yếu của kênh HF (tán xạ)?"),
         answer_src="lecturer_slide_40",
         answer=("Strength: works over both land and ocean. Weakness: poor at detecting "
                  "precipitating clouds with little or no ice (e.g. warm orographic clouds in "
                  "the tropics).",
                  "Điểm mạnh: hoạt động tốt trên cả đất liền và đại dương. Điểm yếu: kém trong "
                  "phát hiện mây đang mưa có ít hoặc không có băng."),
         essential=[40], supporting=[]),
    dict(id="L4-15", lec="L4", slide=41, topic="microwave",
         q=("Q. Calculate the cloudy brightness temperature and its change over each surface.",
            "Tính nhiệt độ sáng khi có mây và độ biến đổi của nó trên mỗi bề mặt."),
         answer_src="site_model_answer",
         answer=("Tb,cloudy = t\u00b7Tb,clear + (1-t)\u00b7Tlayer. Ocean: 0.6\u00d7150 + "
                  "0.4\u00d7275 = 200.0 K (change +50.0 K). Land: 0.6\u00d7285 + 0.4\u00d7275 = "
                  "281.0 K (change -4.0 K). No numeric answer printed on the slide; computed "
                  "from the slide's own table.",
                  "Đại dương: 200,0 K (biến đổi +50,0 K). Đất liền: 281,0 K (biến đổi -4,0 K)."),
         essential=[41], supporting=[39],
         notes="The +50K vs -4K contrast quantitatively explains slide 39's \"LF channels apply "
               "over oceans but not land\" limitation."),
    dict(id="L4-16", lec="L4", slide=42, topic="microwave",
         q=("Q: Negative aspects? [of Passive Microwave]", "Nhược điểm? [của vi sóng bị động]"),
         answer_src="lecturer_slide_42",
         answer=("Coarse spatial and temporal resolution; though predictable, satellite tracks "
                  "are not consistent between observations; cannot capture rain from warm "
                  "clouds over land.",
                  "Độ phân giải không gian và thời gian thô; quỹ đạo vệ tinh không nhất quán "
                  "giữa các lần quan trắc; không bắt được mưa từ mây ấm trên đất liền."),
         essential=[42], supporting=[]),
    dict(id="L4-17", lec="L4", slide=42, topic="microwave",
         q=("Q: Positive aspects? [of Passive Microwave]", "Ưu điểm? [của vi sóng bị động]"),
         answer_src="lecturer_slide_42",
         answer=("Samples remote regions; consistent measurement system; more physically based, "
                  "more accurate than VIS/IR estimates.",
                  "Lấy mẫu được vùng xa xôi; hệ đo nhất quán; có cơ sở vật lý tốt hơn, chính xác "
                  "hơn ước tính VIS/IR."),
         essential=[42], supporting=[],
         notes="Same slide as L4-16 (two separate Q/answer pairs stacked on one slide)."),
    dict(id="L4-18", lec="L4", slide=43, topic="microwave",
         q=("Q. Explain about the sign of the coefficient (on T85V)?",
            "Giải thích dấu của hệ số (trước T85V)?"),
         answer_src="site_model_answer",
         answer=("T85V is a high-frequency (HF) scattering channel, and HF Tb drops when large "
                  "ice scatterers are present. SI is built to increase with rain, so subtracting "
                  "T85V (rather than adding it) makes SI rise precisely when T85V falls.",
                  "T85V là kênh tán xạ tần số cao (HF), Tb của HF giảm khi có hạt băng lớn gây "
                  "tán xạ. SI được xây để tăng khi có mưa, nên trừ đi T85V làm SI tăng đúng lúc "
                  "T85V giảm."),
         essential=[43], supporting=[36, 37, 38]),
]
# -- excluded from REAL_Q: slide 16's "Q?" (an unfinished table-cell placeholder superseded by
#    slide 17, not a standalone question); slides 29, 31, 32, 33, 34 (GPI/Cloud-Indexing/NAW/
#    Autoestimator/GMSRA "algorithm" slides) -- their lec4_data.py "Exercise" blocks are site-
#    authored practice problems confirmed by image to have no printed "Q" on the original slide;
#    rhetorical section-heading question marks (slide 10 "Types of precipitation data?", slide
#    18 title, slide 22 "Himawari-8/9?"); a URL query-string false positive (slide 47); Practice
#    #3 (slide 57) and the two code slides (58-59), per task scope.

# =============================================================================================
# LECTURE 5 -- Tropical cyclones (51 slides)
# =============================================================================================
REAL_Q += [
    dict(id="L5-01", lec="L5", slide=3, topic="dvorak",
         q=("Watch the eye and the surrounding clouds. Which change would convince you that "
            "the wind increased?",
            "Quan sát mắt bão và mây xung quanh. Thay đổi nào thuyết phục bạn rằng gió đã mạnh "
            "lên?"),
         answer_src="site_model_answer",
         answer=("Using slide 37's 4 \"successive T-number\" signs: the eye becoming "
                  "rounder/more tightly defined, the eyewall cloud tops becoming colder (more "
                  "violet/white on this enhanced palette) and more tightly wrapped, and "
                  "surrounding banding becoming more curved and more closely associated with "
                  "the center.",
                  "Dùng 4 dấu hiệu \"T-number tăng dần\" ở slide 37: mắt bão tròn và rõ nét hơn, "
                  "đỉnh mây thành mắt lạnh hơn và quấn chặt quanh mắt hơn, dải mây xung quanh "
                  "cong hơn và gắn kết với tâm hơn."),
         essential=[3], supporting=[37]),
    dict(id="L5-02", lec="L5", slide=5, topic="formation",
         q=("What are the environmental factors related to a TC formation?",
            "Những yếu tố môi trường nào liên quan đến sự hình thành bão?"),
         answer_src="lecturer_slide_5",
         answer=("Warm SST (\u226526.5\u00b0C) and deep thermocline (\u226550 m); high humidity "
                  "in the lower/mid-troposphere; atmospheric instability; weak vertical wind "
                  "shear; Coriolis force; a pre-existing disturbance/trigger.",
                  "SST ấm (\u226526,5\u00b0C) và nhiệt tầng sâu (\u226550 m); độ ẩm cao tầng "
                  "thấp/giữa; bất ổn định khí quyển; đứt gió thẳng đứng yếu; lực Coriolis; nhiễu "
                  "động/kích hoạt có sẵn."),
         essential=[5], supporting=[]),
    dict(id="L5-03", lec="L5", slide=6, topic="formation",
         q=("Why more TC in the NH than in the SH?",
            "Vì sao bão nhiều hơn ở Bắc bán cầu so với Nam bán cầu?"),
         answer_src="site_model_answer",
         answer=("The NH has far more warm tropical ocean area, a longer/warmer SST season, "
                  "and more favorable monsoon-trough/ITCZ convergence (esp. Western North "
                  "Pacific) than the SH.",
                  "Bắc bán cầu có diện tích đại dương nhiệt đới ấm lớn hơn, mùa SST ấm dài/ấm "
                  "hơn, và đới hội tụ gió mùa/ITCZ thuận lợi hơn so với Nam bán cầu."),
         essential=[6], supporting=[5]),
    dict(id="L5-04", lec="L5", slide=7, topic="physics",
         q=("Why almost no TCs in the equatorial regions?",
            "Vì sao gần như không có bão ở vùng xích đạo?"),
         answer_src="site_model_answer",
         answer=("The Coriolis parameter f=2\u03a9sin(latitude) is essentially zero at the "
                  "equator; without Coriolis deflection, boundary-layer air flows straight into "
                  "the low-pressure center (per slide 8) instead of spiraling, so the "
                  "disturbance fills and dissipates within ~1 day.",
                  "Tham số Coriolis f=2\u03a9sin(vĩ độ) gần như bằng 0 tại xích đạo; không có độ "
                  "lệch Coriolis, khí lớp biên chảy thẳng vào tâm áp thấp thay vì xoáy quanh, "
                  "nên nhiễu động bị lấp đầy và tan trong ~1 ngày."),
         essential=[7], supporting=[8]),
    dict(id="L5-05", lec="L5", slide=10, topic="structure",
         q=("Sketch the pressure and wind a station would record during a direct eye passage. "
            "Where do their minima occur?",
            "Vẽ phác áp suất và gió một trạm sẽ ghi được khi mắt bão đi qua trực tiếp. Cực tiểu "
            "của chúng xảy ra ở đâu?"),
         answer_src="site_model_answer",
         answer=("Surface pressure traces a single sharp V with its one minimum exactly when "
                  "the eye center passes overhead. Wind rises to a max in the first eyewall, "
                  "drops to near-calm inside the eye, rises again in the second eyewall -- so "
                  "wind's near-calm minimum coincides in time with the pressure minimum.",
                  "Áp suất mặt đất vẽ một chữ V sắc nét, đạt cực tiểu đúng lúc tâm mắt bão đi "
                  "qua. Gió tăng cực đại ở thành mắt thứ nhất, giảm gần lặng trong mắt bão, rồi "
                  "tăng cực đại thứ hai ở thành mắt thứ hai."),
         essential=[10], supporting=[]),
    dict(id="L5-06", lec="L5", slide=13, topic="physics",
         q=("Q. As r decreases, how does v change?", "Khi r giảm, v thay đổi thế nào?"),
         answer_src="site_model_answer",
         answer=("v must increase: with M=r\u00b7v+\u00bdf\u00b7r\u00b2 conserved for "
                  "frictionless flow, as r shrinks the f\u00b7r\u00b2 term shrinks, so v must "
                  "grow to keep M constant -- air drawn inward spins up.",
                  "v phải tăng: với M=r\u00b7v+\u00bdf\u00b7r\u00b2 bảo toàn, khi r giảm thì số "
                  "hạng f\u00b7r\u00b2 nhỏ lại, nên v phải tăng để giữ M không đổi -- khí bị hút "
                  "vào trong sẽ xoáy nhanh lên."),
         essential=[13], supporting=[],
         notes='Genuine lecturer question confirmed by direct image view of '
               "lectures/img/L5/013.webp (bold red \"Q. As r decreases, how does v change?\", "
               "same styling as the numeric question right below it, which IS already in "
               "lec5_data.py). CONTENT-FIDELITY GAP: this exact question is currently absent "
               "from build/lec5_data.py's narration and lectures/L5.html for slide 13 -- flagged "
               "for a future narration pass; not edited here since this task's file-editing "
               "scope is limited to `lvl` star levels, not narration text, and slide 13 is "
               "already at v3 so no star action was needed regardless."),
    dict(id="L5-07", lec="L5", slide=13, topic="physics",
         q=("Suppose that air at a latitude of 21\u00b0 initially has no rotation as it is "
            "drawn toward a low-pressure center 500 km away. When the air reaches 200 km from "
            "the low center, what will be its relative tangential velocity?",
            "Giả sử khí ở vĩ độ 21\u00b0 ban đầu không có chuyển động xoay khi bị hút về tâm áp "
            "thấp cách 500 km. Khi khí đến vị trí 200 km từ tâm, vận tốc tiếp tuyến tương đối "
            "của nó là bao nhiêu?"),
         answer_src="site_model_answer",
         answer=("v \u2248 27.4 m/s (f(21\u00b0N)\u22485.2265e-5 s\u207b\u00b9, "
                  "M_i=\u00bdf\u00b7r_i\u00b2 at r_i=500km, solve M_i=M_f at r_f=200km). Verified "
                  "two independent ways.",
                  "v \u2248 27,4 m/s."),
         essential=[13], supporting=[],
         notes="No printed answer/number on the slide itself; already in lec5_data.py with a "
               "verification tag."),
    dict(id="L5-08", lec="L5", slide=14, topic="physics",
         q=("At r=30 km, v=50 m/s, f=5\u00d710\u207b\u2075 s\u207b\u00b9, \u03c1=1.1 kg/m\u00b3. "
            "Estimate the local pressure rise over 10 km. Which term dominates [the balance]?",
            "Tại r=30 km, v=50 m/s, f=5\u00d710\u207b\u2075 s\u207b\u00b9, \u03c1=1,1 kg/m\u00b3. "
            "Ước tính độ tăng áp suất cục bộ trên 10 km. Số hạng nào chiếm ưu thế?"),
         answer_src="lecturer_slide_14",
         answer=('Printed on slide: "Answer: over 10 km, pressure would rise by about 944 Pa, '
                  'or 9.44 hPa." The "which term dominates" sub-question has no printed answer; '
                  "site computed: centrifugal term v\u00b2/r=0.0833 m/s\u00b2 dominates "
                  "Coriolis term f\u00b7v=0.0025 m/s\u00b2 by a factor of 33.3.",
                  'In trên slide: "Đáp án: trên 10 km, áp suất sẽ tăng khoảng 944 Pa, hay 9,44 '
                  'hPa." Số hạng ly tâm chiếm ưu thế gấp 33,3 lần số hạng Coriolis (site tính).'),
         essential=[14], supporting=[],
         notes="Hybrid answer_src: the numeric result is the lecturer's own printed answer "
               "(verified exact match: 944.2 Pa), but \"which term dominates\" is site-"
               "reasoned."),
    dict(id="L5-09", lec="L5", slide=17, topic="physics",
         q=("Compare the 850-300 hPa layer in the core and outside it; core mean virtual "
            "temperature is 5 K higher. R_d=287 J/(kg K), g=9.81 m/s\u00b2. By how many metres "
            "does the layer thickness change?",
            "So sánh lớp 850-300 hPa trong lõi và ngoài lõi; nhiệt độ ảo trung bình trong lõi "
            "cao hơn 5 K. Độ dày lớp thay đổi bao nhiêu mét?"),
         answer_src="site_model_answer",
         answer=("\u0394(thickness) = (R_d/g)\u00b7ln(850/300)\u00b75K \u2248 152.3 m thicker "
                  "in the warm core. Verified two independent ways.",
                  "\u0394(độ dày) \u2248 dày hơn 152,3 m trong lõi ấm."),
         essential=[17], supporting=[16]),
    dict(id="L5-10", lec="L5", slide=18, topic="eye-sounding",
         q=("At what pressure level inside the eye was there a cloud?",
            "Ở mực áp suất nào trong mắt bão có mây?"),
         answer_src="site_model_answer",
         answer=("Temperature/dewpoint traces visibly converge (near-saturated) in roughly the "
                  "700-800 mb band, consistent with Willoughby (1995)'s documented shallow "
                  "stratocumulus deck at that level.",
                  "Đường nhiệt độ/điểm sương hội tụ gần nhau trong khoảng mực 700-800 mb, khớp "
                  "phát hiện của Willoughby (1995)."),
         essential=[18], supporting=[16],
         notes="One of 4 sub-questions printed together under the same dropsonde Skew-T plot "
               "(see L5-11..13)."),
    dict(id="L5-11", lec="L5", slide=18, topic="eye-sounding",
         q=("Was the air at 750mb inside the eye saturated or unsaturated?",
            "Khí ở 750mb trong mắt bão bão hòa hay chưa bão hòa?"),
         answer_src="site_model_answer",
         answer=("Near-saturated -- the T/dewpoint spread is small at ~750 mb on the real plot.",
                  "Gần bão hòa -- chênh lệch nhiệt độ/điểm sương nhỏ ở ~750 mb."),
         essential=[18], supporting=[]),
    dict(id="L5-12", lec="L5", slide=18, topic="eye-sounding",
         q=("Was the air at 750mb inside the eye rising or falling?",
            "Khí ở 750mb trong mắt bão đang đi lên hay đi xuống?"),
         answer_src="site_model_answer",
         answer=("Descending -- part of the eye's general subsidence (dry-adiabatic warming, "
                  "slide 16), with the brief near-saturation attributed to localized turbulent "
                  "mixing/cloud-top cooling rather than active updraft.",
                  "Đang giáng xuống -- một phần của quá trình giáng chung trong mắt bão."),
         essential=[18], supporting=[16]),
    dict(id="L5-13", lec="L5", slide=18, topic="eye-sounding",
         q=("Why does this dropsonde plot end at sea level air pressure of ~950 mb but not a "
            "value near to the average sea level pressure of 1013 mb?",
            "Vì sao biểu đồ thám không này kết thúc ở áp suất mực biển ~950 mb chứ không phải "
            "gần giá trị trung bình 1013 mb?"),
         answer_src="site_model_answer",
         answer=("Because the measurement was taken inside the hurricane's own eye, where "
                  "surface pressure is -- by definition of a TC (slide 4) -- far below the "
                  "global average; the dropsonde measured the real local sea-level pressure at "
                  "that place/time, not a hypothetical global average.",
                  "Vì phép đo thực hiện ngay trong mắt bão, nơi áp suất bề mặt thấp hơn hẳn "
                  "trung bình toàn cầu."),
         essential=[18], supporting=[4]),
    dict(id="L5-14", lec="L5", slide=20, topic="structure",
         q=("Where [should] the destruction [be] the most intense?",
            "Tàn phá nên dữ dội nhất ở đâu?"),
         answer_src="site_model_answer",
         answer=("Right-front quadrant of a translating TC's track (Northern Hemisphere) -- the "
                  "storm's forward translation speed adds to its rotational wind speed there, "
                  "producing the highest net winds (and usually worst storm surge); on the left "
                  "side translation partially subtracts from rotational wind.",
                  "Góc phần tư phía trước-bên phải quỹ đạo bão đang di chuyển (Bắc bán cầu)."),
         essential=[20], supporting=[]),
    dict(id="L5-15", lec="L5", slide=23, topic="monitoring",
         q=("What is a TC track?", "Quỹ đạo bão là gì?"),
         answer_src="lecturer_slide_23",
         answer=("Best track data: describes position and intensity of a TC over its lifetime.",
                  "Dữ liệu best-track: mô tả vị trí và cường độ của bão theo thời gian tồn tại."),
         essential=[23], supporting=[]),
    dict(id="L5-16", lec="L5", slide=23, topic="monitoring",
         q=("Which variable can be used to identify TC intensity?",
            "Biến nào có thể dùng để xác định cường độ bão?"),
         answer_src="lecturer_slide_23",
         answer=("Wind speed vs. pressure (printed directly on the slide next to a real "
                  "windspeed-vs-pressure scatter chart).",
                  "Tốc độ gió và áp suất."),
         essential=[23], supporting=[14, 34]),
    dict(id="L5-17", lec="L5", slide=39, topic="dvorak",
         q=("Q: T? [classify the Dvorak T-number of the satellite image shown]",
            "Q: T? [xác định số T Dvorak của ảnh vệ tinh được đưa ra]"),
         answer_src="lecturer_slide_39",
         answer=("T1.5", "T1,5"),
         essential=[39], supporting=[37, 38]),
    dict(id="L5-18", lec="L5", slide=40, topic="dvorak",
         q=("Q: T?", "Q: T?"), answer_src="lecturer_slide_40", answer=("T4", "T4"),
         essential=[40], supporting=[37, 38]),
    dict(id="L5-19", lec="L5", slide=41, topic="dvorak",
         q=("Q: T?", "Q: T?"), answer_src="lecturer_slide_41", answer=("T2", "T2"),
         essential=[41], supporting=[37, 38]),
    dict(id="L5-20", lec="L5", slide=42, topic="dvorak",
         q=("Q: T?", "Q: T?"), answer_src="lecturer_slide_42", answer=("T3", "T3"),
         essential=[42], supporting=[37, 38]),
    dict(id="L5-21", lec="L5", slide=43, topic="dvorak",
         q=("Q: T?", "Q: T?"), answer_src="lecturer_slide_43", answer=("T5", "T5"),
         essential=[43], supporting=[37, 38, 34]),
    dict(id="L5-22", lec="L5", slide=44, topic="dvorak",
         q=("Q: T?", "Q: T?"), answer_src="lecturer_slide_44", answer=("T6", "T6"),
         essential=[44], supporting=[37, 38, 34]),
    dict(id="L5-23", lec="L5", slide=45, topic="dvorak",
         q=("Q: T?", "Q: T?"), answer_src="lecturer_slide_45", answer=("T8", "T8"),
         essential=[45], supporting=[37, 38, 34]),
    dict(id="L5-24", lec="L5", slide=46, topic="dvorak",
         q=("Q: T?", "Q: T?"), answer_src="lecturer_slide_46", answer=("T7", "T7"),
         essential=[46], supporting=[37, 38, 34]),
]
# -- excluded from REAL_Q: slide 34's "What maximum wind and MSLP correspond to T=7.0?" --
#    lec5_data.py itself labels this "Exercise (lookup, built from this real table)" and the
#    original slide 34 OCR/image show zero question text, so it is a site-invented lookup
#    exercise, not a genuine original question. Slide 37 (Dvorak reference chart) is a reference
#    image, not itself phrased as a question. Slide 51's Practice #5 Python assignment excluded
#    per task scope.

# =============================================================================================
# LECTURE 6 -- Satellite soundings (18 slides)
# =============================================================================================
REAL_Q += [
    dict(id="L6-01", lec="L6", slide=3, topic="intro",
         q=("? RH at 850 and 500 hPa", "Độ ẩm tương đối (RH) ở 850 và 500 hPa là bao nhiêu?"),
         answer_src="site_model_answer",
         answer=("Read directly off the real NOAA GOES-16 ABI Level-2 chart (1 July 2024, near "
                  "Harvard Yard): near 850 hPa, RH is roughly 80-85% (just below a sharp near-"
                  "surface maximum); near 500 hPa, RH is roughly 10-15% (after a small secondary "
                  "bump around 550-600 hPa, the curve falls to a dry upper-tropospheric value). "
                  "These are approximate chart readings -- the slide prints no digitized values "
                  "to check against.",
                  "Đọc trực tiếp từ biểu đồ thật NOAA GOES-16 ABI Level 2: gần 850 hPa, RH "
                  "khoảng 80-85%; gần 500 hPa, RH khoảng 10-15%."),
         essential=[3], supporting=[]),
    dict(id="L6-02", lec="L6", slide=5, topic="planck",
         q=("Several layers can contribute to the same radiance. Temperature of which layer "
            "would you assign to it?",
            "Nhiều lớp có thể cùng đóng góp vào một bức xạ. Nhiệt độ của lớp nào bạn sẽ gán cho "
            "nó?"),
         answer_src="site_model_answer",
         answer=("Strictly, no single layer's true temperature is \"the\" answer: measured "
                  "radiance I_\u03bd is a weighted combination of emission from many levels "
                  "(formalized later as the weighting function W_\u03bd(z) on slide 14). "
                  "Assigning the inverted brightness temperature T_B to \"a layer\" is only a "
                  "useful approximation when one layer's weighting function dominates the "
                  "integral -- the design goal explored on slides 13-15.",
                  "Nói chặt chẽ, không lớp riêng lẻ nào có nhiệt độ thật là đáp án duy nhất: bức "
                  "xạ đo được là tổ hợp có trọng số của bức xạ từ nhiều mực (hàm trọng số, slide "
                  "14)."),
         essential=[5], supporting=[13, 14]),
    dict(id="L6-03", lec="L6", slide=8, topic="exercise1",
         q=("Exercise #1 -- Radiation passing through an aerosol layer. A vertical beam of "
            "monochromatic solar radiation with initial radiance I\u03bb(0)=100 W m\u207b\u00b2 "
            "sr\u207b\u00b9 \u00b5m\u207b\u00b9 travels straight upward through a uniform "
            "atmospheric aerosol layer of thickness \u0394s=2 km. Inside the layer: mass "
            "density of aerosols \u03c1=5.0\u00d710\u207b\u2075 kg m\u207b\u00b3; mass "
            "absorption coefficient \u03ba\u03bb,abs=1.5 m\u00b2 kg\u207b\u00b9; mass scattering "
            "coefficient \u03ba\u03bb,scat=3.5 m\u00b2 kg\u207b\u00b9. 1) Calculate the total "
            "mass extinction coefficient. 2) Find the optical depth of the 2 km layer. 3) "
            "Determine what fraction (and percentage) of the incoming radiation passes straight "
            "through without being absorbed or scattered. 4) Calculate the radiance leaving the "
            "top of the layer. 5) If the same beam passed through at a zenith angle of "
            "\u03b8=60\u00ba instead of straight up, without a calculator, would the new "
            "transmittance be larger, smaller, or the same?",
            "Bài tập #1 -- Bức xạ truyền qua một lớp aerosol. Một chùm bức xạ Mặt Trời đơn sắc, "
            "thẳng đứng, đi qua lớp aerosol dày 2 km với mật độ, hệ số hấp thụ và tán xạ cho "
            "trước. 1) Tính hệ số tắt dần khối toàn phần. 2) Tìm độ dày quang học. 3) Xác định "
            "tỉ lệ bức xạ truyền thẳng qua. 4) Tính bức xạ rời khỏi đỉnh lớp. 5) Ở góc thiên đỉnh "
            "60\u00ba, độ truyền qua lớn hơn, nhỏ hơn, hay bằng?"),
         answer_src="site_model_answer",
         answer=("Q1: \u03ba_ext=1.5+3.5=5.0 m\u00b2/kg. Q2: \u03c4=5.0\u00d75.0e-5\u00d72000="
                  "0.5. Q3: fraction=e^-0.5=0.6065 (60.65%). Q4: I_out=100\u00d70.6065=60.65 W "
                  "m\u207b\u00b2 sr\u207b\u00b9 \u00b5m\u207b\u00b9. Q5: at \u03b8=60\u00b0, "
                  "sec60\u00b0=2, slant optical depth doubles to 1.0 \u2192 slant transmittance "
                  "e^-1.0=36.79%, smaller than the vertical 60.65% -- a longer oblique path "
                  "always attenuates more. (Verified two independent ways.)",
                  "Q1: 5,0 m\u00b2/kg. Q2: \u03c4=0,5. Q3: 60,65%. Q4: 60,65 W m\u207b\u00b2 "
                  "sr\u207b\u00b9 \u00b5m\u207b\u00b9. Q5: nhỏ hơn (36,79%), vì đường xiên dài "
                  "hơn suy giảm nhiều hơn."),
         essential=[7, 8], supporting=[6],
         notes="Bank.json already splits this into 5 separate MCQ items (k07-k11, topic "
               '"exercise1", src "L6 p.8"); kept bundled here since that is how the lecturer '
               "printed it (one slide, one multi-part prompt)."),
    dict(id="L6-04", lec="L6", slide=9, topic="schwarzschild",
         q=("Q. When does adding an absorbing layer increase the outgoing radiance?",
            "Khi nào việc thêm một lớp hấp thụ làm tăng bức xạ đi ra?"),
         answer_src="site_model_answer",
         answer=("From the Schwarzschild ODE (dI/d\u03c4' = -I + B_\u03bb(T)), the layer's net "
                  "effect moves the outgoing radiance toward its own blackbody emission "
                  "B_\u03bb(T) and away from the incoming I_in. So adding the layer increases "
                  "the outgoing radiance exactly when the layer is warmer than the background it "
                  "replaces, i.e. B_\u03bb(T) > I_in -- confirmed numerically by Exercise #2/#3's "
                  "\"colder background\" case on slide 10/12.",
                  "Thêm lớp làm tăng bức xạ đi ra đúng khi lớp ấm hơn nền mà nó thay thế."),
         essential=[9], supporting=[10, 12]),
    dict(id="L6-05", lec="L6", slide=10, topic="exercise2",
         q=("Exercise #2 -- Upwelling infrared radiation through an atmospheric layer. A "
            "thermal infrared satellite looks straight down (nadir) at a warm surface radiating "
            "like a blackbody at \u03bb=11 \u00b5m. Between the surface and the satellite there "
            "is a single uniform, isothermal atmospheric layer of water vapor. Given: surface "
            "radiance I\u03bb(0)=B\u03bb(Ts)=10.0 W m\u207b\u00b2 sr\u207b\u00b9 \u00b5m\u207b"
            "\u00b9; layer blackbody emission B\u03bb(Ta)=6.0 W m\u207b\u00b2 sr\u207b\u00b9 "
            "\u00b5m\u207b\u00b9; optical depth \u03c4\u03bb=0.7. 1) Transmittance and "
            "emissivity. 2) How much of the surface's original 10.0 makes it out the top of the "
            "layer? 3) How much radiance does the layer itself emit upward? 4) Total radiance "
            "measured. 5) Optically thin limit. 6) Optically thick limit. 7) If the layer were "
            "the same temperature as the surface, how would changing \u03c4\u03bb affect the "
            "measured radiance?",
            "Bài tập #2 -- Bức xạ hồng ngoại đi lên qua một lớp khí quyển hơi nước đồng nhất, "
            "đẳng nhiệt, với các giá trị bức xạ bề mặt, phát xạ của lớp và độ dày quang học cho "
            "trước. Tính độ truyền qua/phát xạ, phần bức xạ bề mặt thoát ra, bức xạ tự phát của "
            "lớp, tổng bức xạ đo được, các giới hạn mỏng/dày quang học, và ảnh hưởng của "
            "\u03c4\u03bb khi lớp cùng nhiệt độ bề mặt."),
         answer_src="site_model_answer",
         answer=("Q1: T\u03bb=e^-0.7=0.4966; \u03b5\u03bb=0.5034. Q2: 10.0\u00d70.4966=4.966. "
                  "Q3: 0.5034\u00d76.0=3.020. Q4: total=4.966+3.020=7.986 W m\u207b\u00b2 "
                  "sr\u207b\u00b9 \u00b5m\u207b\u00b9 (confirmed by an independent discretized "
                  "ODE integration). Q5: as \u03c4\u21920, measured \u2192 10.0 (layer "
                  "transparent). Q6: as \u03c4\u2192\u221e, measured \u2192 6.0 (layer's own "
                  "emission only). Q7: if B\u03bb(Ta)=Iin, measured radiance is exactly Iin for "
                  "ANY \u03c4 (verified numerically) -- the physically correct \"no information\" "
                  "result for an isothermal atmosphere-plus-surface.",
                  "Q1: T\u03bb\u22480,4966. Q2: 4,966. Q3: 3,020. Q4: 7,986 W m\u207b\u00b2 "
                  "sr\u207b\u00b9 \u00b5m\u207b\u00b9. Q5: \u2192 10,0. Q6: \u2192 6,0. Q7: luôn "
                  "đúng 10,0 với mọi \u03c4."),
         essential=[9, 10], supporting=[12],
         notes='Bank.json splits into k13-k18 (topic "exercise2", src "L6 p.10").'),
    dict(id="L6-06", lec="L6", slide=11, topic="channels",
         q=("Which channels would you combine to separate temperature from moisture?",
            "Bạn sẽ kết hợp những kênh nào để tách nhiệt độ khỏi độ ẩm?"),
         answer_src="site_model_answer",
         answer=("Combine a temperature-sounding channel largely insensitive to moisture -- "
                  "CO2 near 15 \u00b5m or the O2 band near 60 GHz -- with a moisture-sensitive "
                  "channel largely insensitive to the temperature profile, such as 183 GHz or "
                  "the 6.2-7.3 \u00b5m water-vapour bands. Because each half of the pair "
                  "constrains mostly one unknown and is nearly blind to the other, the two can "
                  "be inverted together for both profiles.",
                  "Kết hợp một kênh thám không nhiệt độ ít nhạy với ẩm (CO2 ~15 \u00b5m hoặc O2 "
                  "~60 GHz) với một kênh nhạy độ ẩm ít nhạy với nhiệt độ (183 GHz hoặc 6,2-7,3 "
                  "\u00b5m)."),
         essential=[11], supporting=[14, 17, 18],
         notes='Bank.json already has essay item kk02 (topic "channels", src "L6 p.11") built '
               "from this exact question."),
    dict(id="L6-07", lec="L6", slide=12, topic="exercise3",
         q=("Exercise #3: A microwave layer. A layer at 260 K lies above a warm background with "
            "a brightness temperature of 290 K. Calculate the outgoing brightness temperature "
            "for t=0.7 and t=0.2. What if the background were colder than 260 K?",
            "Bài tập #3: một lớp vi sóng. Một lớp ở 260 K nằm trên một nền ấm có nhiệt độ sáng "
            "290 K. Tính nhiệt độ sáng đi ra với t=0,7 và t=0,2. Điều gì xảy ra nếu nền lạnh hơn "
            "260 K?"),
         answer_src="site_model_answer",
         answer=("t=0.7: T_B,out=0.7\u00d7290+0.3\u00d7260=281.0 K. t=0.2: "
                  "T_B,out=0.2\u00d7290+0.8\u00d7260=266.0 K -- the less transparent layer "
                  "(smaller t) pulls the apparent brightness temperature further toward the "
                  "layer's own 260 K. Colder background: tested numerically with "
                  "T_B,in=240 K -- the correction flips sign: T_B,out=246.0 K at t=0.7 and "
                  "256.0 K at t=0.2, i.e. the layer now warms the apparent brightness "
                  "temperature instead of cooling it.",
                  "t=0,7: 281,0 K. t=0,2: 266,0 K. Nền lạnh hơn (240 K): lớp giờ làm ấm nhiệt độ "
                  "sáng biểu kiến thay vì làm lạnh (246,0 K / 256,0 K)."),
         essential=[12], supporting=[9, 10],
         notes='Bank.json splits into k22-k24 (topic "exercise3", src "L6 p.12").'),
    dict(id="L6-08", lec="L6", slide=13, topic="weighting-function",
         q=("Which layer combines enough emission with enough transmission to space?",
            "Lớp nào kết hợp đủ phát xạ với đủ truyền qua đến không gian?"),
         answer_src="site_model_answer",
         answer=("Neither extreme: not the surface/low layers (strong emission, but mostly "
                  "reabsorbed by overlying gas before reaching space) nor the top of the "
                  "atmosphere (clear path to space, but too little gas mass to emit "
                  "appreciably). The dominant contribution comes from an intermediate layer "
                  "where emission and transmission-to-space are both reasonably large -- the "
                  "peak of the bell-shaped curve on this slide, formalized as the weighting "
                  "function's peak on slide 14.",
                  "Không phải cực trị nào: không phải bề mặt/lớp thấp cũng không phải đỉnh khí "
                  "quyển. Đóng góp chiếm ưu thế đến từ một lớp trung gian."),
         essential=[13], supporting=[14]),
    dict(id="L6-09", lec="L6", slide=15, topic="amsu",
         q=("Q. Choose two curves that would help distinguish upper and lower warming.",
            "Chọn hai đường cong giúp phân biệt sự ấm lên ở tầng trên và tầng dưới."),
         answer_src="site_model_answer",
         answer=("Pick two channels whose weighting-function peaks are clearly separated in "
                  "altitude/pressure rather than two neighbouring, heavily-overlapping curves "
                  "-- e.g. one AMSU channel peaking near the surface/lower troposphere and "
                  "another peaking in the upper troposphere/lower stratosphere. Because their "
                  "sensitivities barely overlap, a temperature anomaly confined to one altitude "
                  "range shows up in one channel's radiance but not the other.",
                  "Chọn hai kênh có đỉnh hàm trọng số tách biệt rõ ràng về độ cao/áp suất."),
         essential=[15], supporting=[14]),
    dict(id="L6-10", lec="L6", slide=16, topic="microwave-abs",
         q=("Find the water vapour line near 22 GHz and the oxygen band near 60 GHz.",
            "Tìm vạch hơi nước gần 22 GHz và dải oxy gần 60 GHz."),
         answer_src="site_model_answer",
         answer=("The water vapour line is the sharp local absorption peak near 22 GHz (a bump "
                  "well below the much larger feature further right). The oxygen band is the "
                  "broad, much taller absorption peak centred near 60 GHz. These are the same "
                  "two gases/frequencies introduced in slide 11's channel table.",
                  "Vạch hơi nước: đỉnh hấp thụ cục bộ sắc nét gần 22 GHz. Dải oxy: đỉnh hấp thụ "
                  "rộng, cao hơn, tâm gần 60 GHz."),
         essential=[16], supporting=[11],
         notes="Imperative instruction, not a literal \"?\", but a genuine chart-reading "
               "exercise."),
    dict(id="L6-11", lec="L6", slide=18, topic="optimal-estimation",
         q=("If an observation becomes noisier, should its residual count more or less?",
            "Nếu một quan trắc trở nên nhiễu hơn, phần dư của nó nên được tính nhiều hơn hay ít "
            "hơn?"),
         answer_src="site_model_answer",
         answer=("Less. \"Noisier\" means a larger observation-error variance, i.e. a larger "
                  "entry in Se. Since that channel's term in J(x) is weighted by Se\u207b\u00b9 "
                  "(the inverse covariance), a larger Se gives a smaller Se\u207b\u00b9, so the "
                  "same residual r contributes less to J(x). The optimal estimate therefore "
                  "automatically down-weights noisy channels relative to precise ones.",
                  "Ít hơn. Ước lượng tối ưu tự động giảm trọng số các kênh nhiễu so với kênh "
                  "chính xác hơn."),
         essential=[18], supporting=[17]),
]

# =============================================================================================
# UPGRADES -- (lec, slide, old_lvl, new_lvl, reason_en, reason_vi). Applied directly to
# build/lec{n}_data.py (the shared `lvl="v2"` inside L2's `_ID_SERIES` loop covers all 18 of
# that lecture's cloud-identification slides at once), then every lecture was rebuilt with its
# build/gen_lecture{n}.py -- see REAL_SLIDE_QUESTIONS_REPORT.md for the rebuild confirmation.
# =============================================================================================
UPGRADES = [
    ("L1", 23, "v2", "v3",
     "Anchors a genuine lecturer question about its own figure (specific-humidity map), the "
     "sole source of L1-09's answer.",
     "Chứa câu hỏi thật của giảng viên về chính hình của nó (bản đồ độ ẩm riêng), nguồn duy "
     "nhất cho đáp án của L1-09."),
    ("L1", 28, "v2", "v3",
     "Sole source of L1-15 (compare DT1/DT2/DT3) -- an unanswered genuine question needing a "
     "full physical explanation.",
     "Nguồn duy nhất cho L1-15 (so sánh DT1/DT2/DT3) -- câu hỏi thật chưa có đáp án, cần giải "
     "thích vật lý đầy đủ."),
    ("L1", 29, "v2", "v3",
     "Sole source of L1-16, a deliberate fill-in-the-blank genuine question (Td=?, RH=? at two "
     "locations) with no slide answer.",
     "Nguồn duy nhất cho L1-16, câu hỏi điền khuyết có chủ đích, không có đáp án trên slide."),
    ("L1", 51, "v2", "v3",
     "Sole source of L1-23, an unanswered genuine question requiring the T-Td gap reading skill.",
     "Nguồn duy nhất cho L1-23, câu hỏi thật chưa có đáp án, cần kỹ năng đọc khoảng cách T-Td."),
    ("L1", 52, "v2", "v3",
     'Carries the newly-identified "What should be the weather?" lecturer question (L1-24) plus '
     "a full historical-verification case (Fort Worth severe-weather sounding), same richness "
     "class as slides 53-55, all already v3.",
     'Mang câu hỏi "Thời tiết sẽ như thế nào?" mới phát hiện (L1-24), cùng mức độ phong phú với '
     "slide 53-55, đã là v3."),

    ("L2", 4, "v2", "v3",
     "Sole source of L2-01, a fully lecturer-self-answered question on cloud's role -- core, "
     "high-yield content (radiative balance/precipitation link).",
     "Nguồn duy nhất cho L2-01, câu hỏi được giảng viên tự trả lời đầy đủ, nội dung cốt lõi."),
] + [
    ("L2", n, "v2", "v3",
     f"Sole source of its own distinct cloud-identification Q&A (one of 18, slide {n}) -- the "
     "photo and its genus answer exist only on this slide.",
     f"Nguồn duy nhất cho câu hỏi nhận diện mây của chính slide {n} (1 trong chuỗi 18 câu) -- "
     "ảnh và đáp án chi mây chỉ tồn tại trên slide này.")
    for n in range(19, 37)
] + [
    ("L2", 38, "v2", "v3",
     "Sole source of L2-22's printed caption answer (\"what time in Vietnam?\") -- a genuine, "
     "if simple, Q&A unique to this slide.",
     "Nguồn duy nhất cho đáp án in sẵn của L2-22 (\"mấy giờ ở Việt Nam?\")."),
    ("L2", 42, "v2", "v3",
     "Sole source of L2-24's printed droplet-size albedo rule, completing the \"Some principles "
     "in VIS\" trio with slide 41 (already v3).",
     "Nguồn duy nhất cho quy tắc albedo-kích thước giọt in sẵn của L2-24, hoàn thiện bộ 3 nguyên "
     "lý VIS cùng slide 41 (đã v3)."),
    ("L2", 43, "v2", "v3",
     "Sole source of L2-25's printed water-vs-ice albedo rule, same \"Some principles in VIS\" "
     "trio.",
     "Nguồn duy nhất cho quy tắc albedo nước/băng in sẵn của L2-25, cùng bộ 3 nguyên lý VIS."),
    ("L2", 44, "v2", "v3",
     "Sole source of L2-26, directly connecting the albedo table (slide 39) to a testable "
     "VIS-visibility claim about thin cirrus.",
     "Nguồn duy nhất cho L2-26, nối bảng albedo (slide 39) với một kết luận kiểm chứng được về "
     "khả năng thấy Ci mỏng trên VIS."),
    ("L2", 45, "v2", "v3",
     "Sole source of L2-27, a real annotated satellite image teaching a specific image-reading "
     "skill (shadow \u2192 vertical development).",
     "Nguồn duy nhất cho L2-27, ảnh vệ tinh thật dạy kỹ năng đọc ảnh cụ thể (bóng mây \u2192 "
     "phát triển thẳng đứng)."),
    ("L2", 46, "v2", "v3",
     "Sole source of 3 distinct open questions (L2-28, L2-29, L2-30), the richest open-"
     "discussion block in the VIS section.",
     "Nguồn duy nhất cho 3 câu hỏi mở (L2-28, L2-29, L2-30), khối thảo luận mở phong phú nhất "
     "phần VIS."),
    ("L2", 48, "v2", "v3",
     "Sole source of L2-34 (fully-answered VIS/IR pair identification) and L2-35 (open synthesis "
     "comparison).",
     "Nguồn duy nhất cho L2-34 (nhận diện cặp VIS/IR có đáp án đầy đủ) và L2-35 (câu hỏi tổng "
     "hợp mở)."),
    ("L2", 52, "v2", "v3",
     "Sole source of L2-36, which requires combining IR+VIS+texture identification criteria "
     "from several earlier slides -- a higher-order reasoning question.",
     "Nguồn duy nhất cho L2-36, đòi hỏi tổng hợp nhiều tiêu chí (IR+VIS+kết cấu) từ các slide "
     "trước."),
    ("L2", 61, "v2", "v3",
     "Sole source of L2-39, the lecture's only \"identify all 3 channels from texture alone\" "
     "synthesis question.",
     "Nguồn duy nhất cho L2-39, câu hỏi tổng hợp duy nhất yêu cầu phân biệt cả 3 kênh "
     "(IR/VIS/WV) chỉ bằng kết cấu."),

    ("L3", 7, "v2", "v3",
     "Sole source of L3-02's open question, with a lecturer-provided 4-bar visual demo "
     "(16/32/64/128 shades) that the narration did not previously cite explicitly.",
     "Nguồn duy nhất cho câu hỏi mở L3-02, kèm minh hoạ 4 dải gradient (16/32/64/128 mức) ngay "
     "trên slide gốc."),

    ("L4", 3, "v2", "v3",
     "Sole source of L4-01's open framing question about satellite-vs-gauge representativeness.",
     "Nguồn duy nhất cho câu hỏi mở L4-01 về tính đại diện vệ tinh-trạm đo."),
    ("L4", 4, "v2", "v3",
     "Sole source of L4-02, the resolved companion to slide 3's framing question (multi-day TRMM "
     "map vs. one station's one-day total).",
     "Nguồn duy nhất cho L4-02, câu hỏi nối tiếp slide 3 (bản đồ TRMM nhiều ngày và tổng 1 ngày "
     "của 1 trạm)."),
    ("L4", 7, "v2", "v3",
     "Sole source of L4-03, a lecturer-printed Q with its own printed bullet answer (warm-rain "
     "efficiency conditions).",
     "Nguồn duy nhất cho L4-03, câu hỏi in sẵn của giảng viên kèm đáp án in sẵn."),
    ("L4", 18, "v2", "v3",
     "Sole source of L4-07's open framing question, whose answer is assembled from explicit "
     "advantage-lists given later in the same lecture (slides 21, 42).",
     "Nguồn duy nhất cho câu hỏi mở L4-07, đáp án được ghép từ các danh sách ưu điểm nêu sau đó."),
    ("L4", 20, "v2", "v3",
     "Sole source of L4-08, the inline \"(Advantage?)\" question about combined geostationary + "
     "microwave rainfall.",
     "Nguồn duy nhất cho L4-08, câu hỏi \"(Ưu điểm?)\" về mưa kết hợp địa tĩnh + vi sóng."),
    ("L4", 39, "v2", "v3",
     "Sole source of L4-13's fully lecturer-answered Strength/Weakness Q&A for LF channels.",
     "Nguồn duy nhất cho L4-13, câu hỏi và đáp án Điểm mạnh/yếu kênh LF do giảng viên trả lời "
     "đầy đủ."),
    ("L4", 40, "v2", "v3",
     "Sole source of L4-14's fully lecturer-answered Strength/Weakness Q&A for HF channels.",
     "Nguồn duy nhất cho L4-14, câu hỏi và đáp án Điểm mạnh/yếu kênh HF."),
    ("L4", 42, "v2", "v3",
     "Sole source of TWO separate fully lecturer-answered Q&A pairs (L4-16, L4-17: Positive/"
     "Negative aspects of passive microwave).",
     "Nguồn duy nhất cho HAI cặp câu hỏi-đáp án của giảng viên (L4-16, L4-17: ưu/nhược điểm vi "
     "sóng bị động)."),

    ("L5", 6, "v2", "v3",
     "Sole source of L5-03, an open synthesis question (NH vs. SH TC frequency) at the same "
     "reasoning depth as slide 7's equatorial question, already v3.",
     "Nguồn duy nhất cho L5-03, câu hỏi tổng hợp mở cùng độ sâu với câu hỏi xích đạo của slide 7 "
     "(đã v3)."),
    ("L5", 23, "v2", "v3",
     "Sole source of L5-15 and L5-16, both with their answer printed directly on this same "
     "slide.",
     "Nguồn duy nhất cho L5-15 và L5-16, cả hai có đáp án in sẵn ngay trên slide này."),
] + [
    ("L5", n, "v2", "v3",
     f"Sole source of its own distinct Dvorak T-number quiz answer (slide {n}) -- each of the 8 "
     "T?-quiz slides carries an answer that exists only on that slide.",
     f"Nguồn duy nhất cho đáp án số T Dvorak của chính slide {n} -- mỗi slide trong 8 slide "
     "quiz T? chỉ có đáp án riêng trên slide đó.")
    for n in range(39, 47)
] + [
    ("L6", 11, "v2", "v3",
     "Sole source of L6-06, feeding directly into the forward/inverse (slide 17, v3) and "
     "optimal-estimation (slide 18, v3) core machinery -- arguably as central as those slides.",
     "Nguồn duy nhất cho L6-06, dẫn trực tiếp vào cơ chế bài toán thuận/nghịch (slide 17) và ước "
     "lượng tối ưu (slide 18), cả hai đã v3."),
    ("L6", 13, "v2", "v3",
     "Sole source of L6-08, the intuitive half of a single two-slide idea whose other half "
     "(slide 14's weighting-function formula) is already v3.",
     "Nguồn duy nhất cho L6-08, nửa trực giác của một ý tưởng 2-slide mà nửa kia (slide 14) đã "
     "v3."),
    ("L6", 15, "v2", "v3",
     "Sole source of L6-09, a genuine applied-reasoning exercise with a real 14-channel AMSU "
     "reference figure -- the practical capstone of the weighting-function concept.",
     "Nguồn duy nhất cho L6-09, bài tập suy luận ứng dụng thật với hình tham khảo AMSU 14 kênh."),
    ("L6", 16, "v2", "v3",
     "Sole source of L6-10, a genuine chart-reading exercise structurally parallel to slide 3's "
     "chart-reading exercise, already v3.",
     "Nguồn duy nhất cho L6-10, bài tập đọc biểu đồ thật, cấu trúc tương tự bài đọc biểu đồ ở "
     "slide 3 (đã v3)."),
]

# =============================================================================================
# CONSIDERED -- (lec, slide, cur_lvl, reason_en, reason_vi): reviewed as a possible essential/
# upgrade candidate, NOT upgraded -- because it turned out to be merely supporting (not the
# unique source), or because its only citing question was excluded from REAL_Q entirely.
# =============================================================================================
CONSIDERED = [
    ("L1", 7, "v1",
     "Only inside the lecture's general history narrative; not the unique source of any "
     "extracted question (no question cites it as essential).",
     "Chỉ nằm trong mạch kể lịch sử chung; không phải nguồn duy nhất của câu hỏi nào được trích."),
    ("L1", 9, "v3",
     "Supporting context for L1-03 (orbit types), already v3 -- no action needed.",
     "Bối cảnh hỗ trợ cho L1-03 (loại quỹ đạo), đã v3 -- không cần hành động."),
    ("L1", 15, "v1",
     "Reviewed as context for orbit slides but not the unique source of any question's answer.",
     "Được xem xét làm bối cảnh cho các slide quỹ đạo nhưng không phải nguồn duy nhất của câu "
     "hỏi nào."),
    ("L1", 17, "v2",
     "Illustrative only; not cited as essential by any extracted question.",
     "Chỉ mang tính minh hoạ; không câu hỏi nào trích làm nguồn thiết yếu."),
    ("L1", 19, "v1",
     "Illustrative only; not cited as essential by any extracted question.",
     "Chỉ mang tính minh hoạ; không câu hỏi nào trích làm nguồn thiết yếu."),

    ("L2", 13, "v1",
     'Hosted "Q2: What is today\'s cloud type?" -- a real-time in-class sky-observation prompt '
     "with no determinate content answer (identical text also on slide 14). Excluded from REAL_Q "
     "as not independently scoreable, so no star action is forced by this task's essential-slide "
     "rule.",
     'Chứa "Q2: Loại mây hôm nay là gì?" -- câu hỏi quan sát bầu trời thời gian thực, không có '
     "đáp án cố định. Bị loại khỏi REAL_Q nên không bắt buộc nâng sao."),
    ("L2", 14, "v2",
     "Same reasoning as slide 13 (identical repeated question, no determinate answer).",
     "Lý do giống slide 13 (câu hỏi lặp lại giống hệt, không có đáp án cố định)."),
    ("L2", 60, "v1",
     'Hosted "Q: What can you see?" over a real WV image -- an open descriptive prompt with no '
     "fixed target answer, same issue as slide 13/14. Excluded from REAL_Q.",
     'Chứa "Q: Thấy được gì?" trên ảnh WV thật -- câu hỏi mô tả mở, không có đáp án cố định. Bị '
     "loại khỏi REAL_Q."),

    ("L3", 8, "v3", "Supporting only (for L3-01); already v3.",
     "Chỉ mang tính hỗ trợ (cho L3-01); đã v3."),
    ("L3", 9, "v2",
     "Supporting only (reading rules used by L3-03/L3-04), not itself the source of a question's "
     "answer.",
     "Chỉ mang tính hỗ trợ (quy tắc đọc dùng cho L3-03/L3-04), không phải nguồn đáp án của câu "
     "hỏi nào."),

    ("L4", 16, "v2",
     "Reclassified from essential to supporting-only for L4-06: slide 16 is an unfinished "
     "table-building draft (its own \"Q?\" is a placeholder, not a real question); the complete "
     "table and the real printed question are both on slide 17 (already v3), which alone is "
     "enough to answer L4-06.",
     "Chuyển từ thiết yếu sang chỉ hỗ trợ cho L4-06: slide 16 là bản nháp xây bảng còn dở (\"Q?\" "
     "chỉ là chỗ trống), bảng hoàn chỉnh và câu hỏi thật đều nằm ở slide 17 (đã v3), một mình "
     "slide 17 đã đủ để trả lời L4-06."),

    ("L5", 34, "v3",
     'Its "What maximum wind and MSLP correspond to T=7.0?" lookup is site-authored (confirmed '
     "no question text on the original slide), so it was excluded from REAL_Q entirely -- no "
     "star action forced. Slide is already v3 regardless (used as supporting for several other "
     "Dvorak questions).",
     "Bài tra cứu của slide này do site tự đặt (slide gốc không có câu hỏi), nên bị loại khỏi "
     "REAL_Q -- không bắt buộc nâng sao. Slide vốn đã v3 (dùng làm hỗ trợ cho các câu Dvorak "
     "khác)."),
    ("L5", 37, "v3",
     "Dvorak reference chart -- a reference image, not itself phrased as a question; already v3 "
     "(it is cited as supporting by 9 other questions).",
     "Bảng tham khảo Dvorak -- ảnh tham chiếu, không tự đặt thành câu hỏi; đã v3."),

    ("L6", 4, "v2",
     "Contains no exercise/question at all (Level 1b vs. Level 2 definition slide) -- no basis "
     "to upgrade on question-content grounds.",
     "Không chứa bài tập/câu hỏi nào (slide định nghĩa Level 1b và Level 2) -- không có cơ sở "
     "nâng sao."),
    ("L6", 1, "v1", "Cover slide -- correctly Context, no question content.",
     "Slide bìa -- đúng mức Context, không có nội dung câu hỏi."),
    ("L6", 2, "v1", "Outline slide -- correctly Context, no question content.",
     "Slide đề cương -- đúng mức Context, không có nội dung câu hỏi."),
]
