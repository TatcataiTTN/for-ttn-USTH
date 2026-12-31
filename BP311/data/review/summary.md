# Review of the self-written questions

## Scope and result
The reviewer scored 364 self-written items on six criteria (correctness against the source, a single defensible answer, plausible distractors, understanding rather than trivia, relevance to the course, and clarity in English and Vietnamese). The sample covered 183 lecture MCQs from L1 and L2, 39 lecture essays, and the supplementary items of the Hatfull, Flint and Wilson files. Printed textbook questions were not scored, reworded or removed.

| Decision | Items |
|---|---|
| Kept unchanged | 295 |
| Revised in place | 35 |
| Dropped | 34 |

Dropped items are saved in `dropped.json` with a reason. Scores and one-line reasons for every item are in `scores.json`.

## Common faults found
1. Distractors that no student would choose were the most common fault. Examples are the price of a diagnostic kit, a patent life, or "colour of the stained bands". These items could be answered without any knowledge of the content. Most of the 35 revisions were rewrites of this kind: the distractors were replaced with true statements about neighbouring concepts.
2. Several items tested only a name, a year or a label taken from a slide, such as the year of the first VRSA, the country of the first KPC report, or the naming scheme "nvn1". These were dropped, because a student gains nothing from remembering them.
3. Some questions were near duplicates, for example L1-m015 and L1-m016 (RAPD reproducibility), L1-m079 and L1-m080 (transformation and transduction), and L2-m044 and L2-m045 (lineages). One of each pair was dropped or turned into an applied scenario.
4. Some stems gave the answer away through the wording, for example "deep learning" next to DeepARG, or "bacteriophage" in the stem of a question whose answer was transduction.
5. Eighteen lecture items carried the mark CHƯA XÁC MINH. Fifteen were checked against two sources and the mark was removed; three (L1-m016, L1-m024, L1-m069) were dropped as duplicates or common-sense items. The evidence for some of the fifteen is modest: for L1-m002, L1-m003, L1-m020 and L1-m076 the sources support the general statement, not every word of the explanation, the source URLs for each item are given in the item's `reason` in `scores.json` where the item was kept unchanged.
6. Three Wilson supplementary items and several Hatfull and Flint items tested material that the course does not cover, and they were dropped for that reason.

## Specific verification outcomes
- L1-m096 (ESBLs and clavulanate): the book by Wilson words the ESBL definition as resistant to clavulanate. The review by Paterson and Bonomo (Clin Microbiol Rev 2005, PMID 16223952) states that ESBLs are inhibited by clavulanic acid. The standard definition was kept and a note about the book was added to the explanation.
- Wilson Q13 on CRISPR-Cas (printed item): the colleague chose "A, B and C". Statement B says that CRISPRs code for Cas proteins, which is loose, because the cas genes next to the array encode them. The answer is plausible as the intended textbook answer, but the lecturer should confirm it.
- The other uncertain printed Wilson answers (chapter 15 Question 10, chapter 16 Questions 12 and 15) were read and are defensible. Chapter 15 item 13 (changing the beta-lactam ring to widen the spectrum) is ambiguous as worded and should keep the lecturer's caveat.
- Two sources stayed unreachable for verbatim quotation (PubMed and some PMC pages returned bot checks). The claims were taken from the abstracts and from full texts fetched through the NCBI efetch service.

## Balance after the changes
All lecture MCQs together: answer positions A 27%, B 25%, C 27%, D 22%; the correct option is strictly longest in 21% of English and 25% of Vietnamese items (`build/bias_audit.py` passes). Supplementary book MCQs stay within the same limits (Wilson 16% and 24% longest, Flint 21% and 25%, Hatfull 29% and 29%).

## Slide mapping
`book_slides.json` maps each book item to one lecture slide, or to null when no slide fits. Fifty-nine of 193 book items are placed under a slide, with at most three per slide. Virology items from Flint are mostly null, because the lectures cover bacteria and tuberculosis.
