# Wilson et al., Bacterial Pathogenesis: A Molecular Approach (4th ed., ASM Press, 2019): chapters 7, 15 and 16

Outputs: `data/books/wilson.json` and `data/books/wilson_map.json`.

## What was read
- The copyright page gives the 4th edition, 2019, by Brenda A. Wilson, Malcolm E. Winkler and Brian T. Ho.
- Printed page numbers equal PDF page minus 24. Chapter 7 starts at printed p.156 (Questions p.179-181), chapter 15 at p.400 (Questions p.434-435) and chapter 16 at p.436 (Questions p.469-470).
- All three chapters were read in full from the OCR text, and every page that carries a question, a table or a claim used in the map was checked against the page image. The two-column OCR is partly garbled, so numbers were taken from the images (SNP rates and indel rates on p.158, Table 16-1 on p.438, the mutation-rate arithmetic on p.444, the ESBL passage on p.448).
- The book prints no answer key for these questions. Every model answer and explanation is mine and is worded as such where the book gives no answer.

## Counts
| | chapter 7 | chapter 15 | chapter 16 | total |
|---|---|---|---|---|
| printed items in `mcq` (original) | 3 | 0 | 1 | 4 |
| supplementary MCQ | 12 | 14 | 14 | 40 |
| printed items in `open` (original) | 15 | 12 | 20 | 47 |

Chapter 7: Questions 1-13 and Solving Problems 1-5. Chapter 15: Questions 1-10 and Solving Problems 1-2. Chapter 16: Questions 1-20 and Solving Problem 1.
Supplementary MCQ: A-D positions are 9, 10, 10 and 11; the correct option is strictly the longest in 15% of items in English and 22% in Vietnamese (limit 35%). No distractor is padded with filler phrases.

## Decisions to confirm
1. Printed multiple-choice items with more than four options. Chapter 7 Questions 11 and 12 and chapter 16 Question 13 have five options, and chapter 7 Question 13 has eight (letter combinations). They are copied faithfully into `mcq`, so `c` can be 4. The site code that renders MCQs (`build/ultimate.py` uses `'ABCD'[q['c']]`, and `build/check_site.py` expects four distinct options) needs to accept five and eight options, or these four items need to be reformatted.
2. Chapter 16 Questions 17 and 18 are printed as lists of eight antibiotics with more than one correct choice (b and c, and a and h). They cannot be represented in the single-answer `mcq` format, so they are in `open` with the options written in the question.
3. The "Special Global Perspective Problems" at the end of chapter 16 (Listeria leporine and Acinetobacter baumannii, starting on p.470) are not included. The task asks for the end-of-chapter Questions, and these are two long figure-based case studies. Say if they should be added.
4. Chapter 15 Question 10 (18 true-or-false statements) and chapter 16 Question 12 (six statements) are kept as one open item each with the model answer listing every statement. Chapter 16 Question 15 (fill in the blanks) is also one open item.

## Printed items whose answer is uncertain
- Chapter 7 Question 13 (CRISPR-Cas): I chose "A, B and C". Statement B is loosely worded, because Cas proteins are encoded by the cas genes next to the CRISPR array and not by the repeats, and "bacterial mRNA" is odd. Needs the lecturer's confirmation.
- Chapter 7 Question 12: the printed option is "site-directed recombination". It is the only option that matches site-specific recombination by phage integrases.
- Chapter 15 Question 10: item 1 (aminoglycosides bacteriostatic) is FALSE under the usual view, but the book says "bacteriostatic or bactericidal depending on concentration". Item 13 (beta-lactam ring modified to increase spectrum) is ambiguous: the spectrum is changed through side chains. Item 18 (metronidazole "broad-spectrum") is true only for anaerobes and some protozoa.
- Chapter 16 Question 12, item 2 (resistance increases toxicity): false as a direct effect, but resistance forces the use of more toxic second-line drugs.
- Chapter 16 Question 15, the last three blanks: my reading is conjugation, between bacteria in the human colon.
- Chapter 16 Question 11 (thin peptidoglycan): the model answer is my reasoning.

## Statements in the book that look wrong or inconsistent (kept as printed; not used in my items)
- p.448: ESBLs are described as resistant to clavulanic acid and sulbactam. The usual definition is that classical ESBLs are inhibited by clavulanate. Mapped as `contradicts` for L1-m096. ⚠️ CHƯA XÁC MINH against a primary source (for example Paterson and Bonomo 2005 or CLSI).
- p.448: cilastatin is said to "overcome carbapenemase action", and p.430 calls it "colastatin". My understanding is that cilastatin inhibits renal dehydropeptidase and is not a carbapenemase inhibitor. ⚠️ CHƯA XÁC MINH.
- p.449: the acetyl donor of chloramphenicol acetyltransferase is given as S-adenosyl-L-methionine, whereas Figure 16-4 and general biochemistry give acetyl-CoA. ⚠️ CHƯA XÁC MINH.
- p.465: teixobactin is said to act on Gram-negative bacteria. My understanding is that its reported activity is against Gram-positive bacteria. ⚠️ CHƯA XÁC MINH.
- p.442 lists pyrazinamide and ethambutol among second-line drugs, and p.459 calls isoniazid, rifampin, ethambutol and pyrazinamide the four frontline drugs.
- p.452 says VRSA is "now becoming common", while Box 16-1 (p.439) says there were just over a dozen reported cases.
- Table 16-1 (p.438) gives 1959 as the year streptomycin resistance was observed, which does not match the early resistance in the 1940s tuberculosis trials. ⚠️ CHƯA XÁC MINH.

## Mapping result (`wilson_map.json`)
52 bank items were checked against pages that I read: 38 `supports`, 13 `partly` and 1 `contradicts` (L1-m096).
Items marked CHƯA XÁC MINH in the bank (18):
- Now covered by this book as a further source: L1-m059 (supports), L1-m069 (supports), L1-m121 (supports, but ermA is not named in the book), L1-m076 (partly) and L1-m134 (partly: only the natural nuclease mechanism).
- Not covered by chapters 7, 15 or 16: L1-m002, m003, m012, m015, m016, m020, m024, m030, m031, m041 (typing methods and WGS), L1-m052 and m055 (consumption and mortality statistics) and L1-m084 (assembly-based detection).
- L2-m048 is `partly` and marked CHƯA XÁC MINH because of the Table 16-1 date for streptomycin.
Proposed fixes (no bank file was edited): keep L1-m096 as it is and add a note that this textbook words the ESBL definition differently; add a one-line note to L2-m017 and L2-m018 that this 2019 book gives the pre-2021 XDR definition.

## Not done or not verified
- No external source was opened: the task was to check against the textbook. Claims that rest only on my background knowledge are marked CHƯA XÁC MINH above.
- Page numbers for supplementary items are the printed page where the section starts or where the sentence was found by text search; a few cases are within one page of the exact place.
- Vietnamese was written by me and has not been reviewed by a second reader.
