# Questions and exercises printed by the lecturer: slide-by-slide check

Method: all 134 slide images were viewed, and the text layer and OCR text of every page were searched for "?", "question", "exercise", "quiz", "Q:", "homework", "review", "discuss".

**Result: no slide of L1 or L2 prints a question or an exercise for students.** A few headings are phrased as questions; each is a section title answered by the slide or the slides that follow it, so they are not used as a question bank.
The Ultimate deck therefore uses the light variant (skill reference 24.8): the question map groups the site question bank by `src` and `topic`.

## L1 (87 slides)

| slide | printed question or exercise | note |
|---|---|---|
| 1 | none | title slide |
| 2 | none | learning objectives, written as statements ("Explain...", "Apply...") |
| 3 | none | heading "What Is Epidemiology?" is a section title answered on the same slide; "answer the questions of when, where, and who" describes the discipline |
| 4 | none | heading "What Is Molecular Epidemiology?": section title, answered below |
| 5 | none | same heading, answered below |
| 6 | none |  |
| 7 | none |  |
| 8 | none |  |
| 9 | none |  |
| 10 | none |  |
| 11 | none |  |
| 12 | none |  |
| 13 | none |  |
| 14 | none |  |
| 15 | none |  |
| 16 | none |  |
| 17 | none |  |
| 18 | none |  |
| 19 | none |  |
| 20 | none |  |
| 21 | none |  |
| 22 | none |  |
| 23 | none |  |
| 24 | none |  |
| 25 | none |  |
| 26 | none |  |
| 27 | none |  |
| 28 | none |  |
| 29 | none |  |
| 30 | none |  |
| 31 | none |  |
| 32 | none |  |
| 33 | none |  |
| 34 | none |  |
| 35 | none |  |
| 36 | none |  |
| 37 | none | section divider |
| 38 | none |  |
| 39 | none |  |
| 40 | none |  |
| 41 | none |  |
| 42 | none |  |
| 43 | none |  |
| 44 | none |  |
| 45 | none |  |
| 46 | none |  |
| 47 | none |  |
| 48 | none |  |
| 49 | none |  |
| 50 | none |  |
| 51 | none |  |
| 52 | none |  |
| 53 | none |  |
| 54 | none |  |
| 55 | none | section divider |
| 56 | none |  |
| 57 | none |  |
| 58 | none |  |
| 59 | none |  |
| 60 | none |  |
| 61 | none |  |
| 62 | none |  |
| 63 | none | section divider |
| 64 | none | section divider |
| 65 | none |  |
| 66 | none |  |
| 67 | none |  |
| 68 | none |  |
| 69 | none |  |
| 70 | none |  |
| 71 | none |  |
| 72 | none |  |
| 73 | none |  |
| 74 | none | section divider |
| 75 | none |  |
| 76 | none |  |
| 77 | none |  |
| 78 | none |  |
| 79 | none |  |
| 80 | none | table of S. aureus resistance genes; "Q:" in "1) Q: ermA, ermB, ermC" marks the quinupristin component, not a question |
| 81 | none |  |
| 82 | none |  |
| 83 | none |  |
| 84 | none |  |
| 85 | none |  |
| 86 | none |  |
| 87 | none | "Thank you" closing slide |

## L2 (47 slides)

| slide | printed question or exercise | note |
|---|---|---|
| 1 | none | title slide |
| 2 | none | section cover |
| 3 | none | lecture overview list |
| 4 | none | heading "What is Tuberculosis?": section title, answered below |
| 5 | none |  |
| 6 | none | heading "How is TB Transmitted?": section title, answered below |
| 7 | none | heading "What Affects Transmission?": section title, answered below |
| 8 | none |  |
| 9 | none |  |
| 10 | none |  |
| 11 | none |  |
| 12 | none |  |
| 13 | none |  |
| 14 | none |  |
| 15 | none |  |
| 16 | none |  |
| 17 | none |  |
| 18 | none |  |
| 19 | none |  |
| 20 | none |  |
| 21 | none |  |
| 22 | none |  |
| 23 | none |  |
| 24 | none |  |
| 25 | none |  |
| 26 | none |  |
| 27 | none |  |
| 28 | none |  |
| 29 | none |  |
| 30 | none | section divider |
| 31 | none | timeline figure; "2-4 months, oral treatment?" is part of the reproduced published figure |
| 32 | none |  |
| 33 | none |  |
| 34 | none |  |
| 35 | none | heading "Can we do better: GXP ULTRA": rhetorical title, answered by the table |
| 36 | none |  |
| 37 | none |  |
| 38 | none |  |
| 39 | none |  |
| 40 | none |  |
| 41 | none |  |
| 42 | none |  |
| 43 | none |  |
| 44 | none |  |
| 45 | none |  |
| 46 | none | section divider "Key takeaways" |
| 47 | none | summary slide, statements only |

## Star-raise log

The rule is described below. The tables `RAISE` and `KEEP` in `build/question_map.py` hold every reviewed decision with its reason. The raises apply to the Ultimate deck only, because this build does not edit the lecture data files.

<!-- star-raise-log:begin (written by build/ultimate.py) -->
Bank: 208 MCQ, 39 written. Lecture data missing: none.

A slide is a candidate when at least two multiple-choice questions, or one written question, cite it alone. The builder read each candidate and raised it only when its content is core knowledge.

### Raised to three stars (5)

- L1 slide 49 was raised from 2 to 3 stars. The slide defines the mobile genetic elements on which all horizontal spread of resistance depends. / Slide này định nghĩa các yếu tố di truyền di động, là nền tảng của mọi sự lan truyền ngang của tính kháng thuốc.
- L1 slide 50 was raised from 2 to 3 stars. The slide explains how plasmids carry and spread resistance genes, which is a central mechanism of the course. / Slide này giải thích cách plasmid mang và phát tán gen kháng thuốc, một cơ chế trọng tâm của môn học.
- L1 slide 75 was raised from 2 to 3 stars. The slide is the main overview of virulence determinants, and virulence is one of the two themes of the lecture. / Slide này là phần tổng quan chính về các yếu tố độc lực, mà độc lực là một trong hai chủ đề của bài giảng.
- L2 slide 12 was raised from 2 to 3 stars. The slide sets out the first-line and second-line drugs that every discussion of resistant tuberculosis relies on. / Slide này trình bày thuốc hàng một và hàng hai, là cơ sở cho mọi nội dung về lao kháng thuốc.
- L2 slide 31 was raised from 2 to 3 stars. The drug history shows why resistance emerges and why combination therapy is used, and a written question rests on it alone. / Lịch sử thuốc chống lao cho thấy vì sao kháng thuốc xuất hiện và vì sao phải phối hợp thuốc, và một câu tự luận chỉ dựa vào slide này.

### Reviewed, not raised (15)

- L1 slide 38 stays at 2 stars. The slide gives historical, statistical or clinical background and not a method or mechanism of the course. / Slide này cung cấp bối cảnh lịch sử, số liệu hoặc lâm sàng, không phải phương pháp hay cơ chế của môn học.
- L1 slide 39 stays at 2 stars. The slide gives historical, statistical or clinical background and not a method or mechanism of the course. / Slide này cung cấp bối cảnh lịch sử, số liệu hoặc lâm sàng, không phải phương pháp hay cơ chế của môn học.
- L1 slide 60 stays at 2 stars. The slide is a reference list of tools or databases, which students consult and do not need to memorise. / Slide này là danh sách tra cứu công cụ hoặc cơ sở dữ liệu, người học tra khi cần và không phải học thuộc.
- L1 slide 61 stays at 2 stars. The slide is a reference list of tools or databases, which students consult and do not need to memorise. / Slide này là danh sách tra cứu công cụ hoặc cơ sở dữ liệu, người học tra khi cần và không phải học thuộc.
- L1 slide 62 stays at 1 stars. The slide is a reference list of tools or databases, which students consult and do not need to memorise. / Slide này là danh sách tra cứu công cụ hoặc cơ sở dữ liệu, người học tra khi cần và không phải học thuộc.
- L1 slide 69 stays at 2 stars. The slide is one worked example or study result, and the principle behind it is taught on other slides. / Slide này là một ví dụ hoặc kết quả nghiên cứu cụ thể, còn nguyên lý của nó được dạy ở các slide khác.
- L1 slide 70 stays at 2 stars. The slide is one worked example or study result, and the principle behind it is taught on other slides. / Slide này là một ví dụ hoặc kết quả nghiên cứu cụ thể, còn nguyên lý của nó được dạy ở các slide khác.
- L1 slide 71 stays at 2 stars. The slide is one worked example or study result, and the principle behind it is taught on other slides. / Slide này là một ví dụ hoặc kết quả nghiên cứu cụ thể, còn nguyên lý của nó được dạy ở các slide khác.
- L1 slide 73 stays at 2 stars. The slide is one worked example or study result, and the principle behind it is taught on other slides. / Slide này là một ví dụ hoặc kết quả nghiên cứu cụ thể, còn nguyên lý của nó được dạy ở các slide khác.
- L1 slide 76 stays at 2 stars. The slide applies the general mobile genetic elements of slides 48 and 49 to one species. / Slide này áp dụng các yếu tố di truyền di động chung ở slide 48 và 49 cho một loài cụ thể.
- L1 slide 82 stays at 2 stars. The slide is one worked example or study result, and the principle behind it is taught on other slides. / Slide này là một ví dụ hoặc kết quả nghiên cứu cụ thể, còn nguyên lý của nó được dạy ở các slide khác.
- L1 slide 86 stays at 2 stars. The slide is an outlook on future therapies and is outside the core of molecular epidemiology. / Slide này là phần triển vọng về các liệu pháp tương lai, nằm ngoài trọng tâm dịch tễ học phân tử.
- L2 slide 8 stays at 2 stars. The slide gives historical, statistical or clinical background and not a method or mechanism of the course. / Slide này cung cấp bối cảnh lịch sử, số liệu hoặc lâm sàng, không phải phương pháp hay cơ chế của môn học.
- L2 slide 10 stays at 2 stars. The slide gives historical, statistical or clinical background and not a method or mechanism of the course. / Slide này cung cấp bối cảnh lịch sử, số liệu hoặc lâm sàng, không phải phương pháp hay cơ chế của môn học.
- L2 slide 29 stays at 2 stars. The slide is one worked example or study result, and the principle behind it is taught on other slides. / Slide này là một ví dụ hoặc kết quả nghiên cứu cụ thể, còn nguyên lý của nó được dạy ở các slide khác.

### Bank items with an unusable src (0)


<!-- star-raise-log:end -->
