# Verification notes: L2 question bank (data/bank_parts/L2.json)

## Counts (script measured)

73 MCQ and 14 essays. Every L2 slide except 1, 2, 3, 30 and 46 (title, agenda and section slides) lies in the source range of at least one MCQ.

| Check | EN | VI |
|---|---|---|
| Correct option strictly longest | 22/73 = 30.1% | 18/73 = 24.7% |
| Correct option longest, ties included | 47.9% | 42.5% |
| Correct option strictly shortest | 17.8% | 13.7% |
| Mean length, correct / distractors | 1.008 | 1.048 |

Answer positions A/B/C/D = 19/18/18/18. Unique ids, unique MCQ stems, four distinct options, EN and VI present, src format: no failures. No padding filler was added. The contract limit (strictly longest <= 35%) is met; the stricter 5% threshold in the generic skill file is not, by design.

## How sources were checked

PubMed checks were made on abstracts (NCBI E-utilities), not full papers, except where "full text" is stated. "Lecture" means the slide itself. A claim with the lecture plus one external source has two sources, but they are not always independent (several slides reproduce that very paper or WHO figure).

| Topic (slides) | External sources opened |
|---|---|
| Transmission, latency (6, 7, 9) | https://www.who.int/news-room/fact-sheets/detail/tuberculosis ; https://www.cdc.gov/tb/causes/index.html ; PMID 29112747 ; PMID 23516984 |
| Immunity (8) | PMID 23516984 |
| Drug-resistance definitions (11) | https://www.who.int/news/item/27-01-2021-who-announces-updated-definitions-of-extensively-drug-resistant-tuberculosis (search result summary) ; PMID 33833074 (record only, no abstract) ; PMID 25353401 (old XDR definition) |
| 2019 statistics (13, 14, 16, 18) | WHO Global TB Report 2020 executive summary, text extracted: https://www.who.int/docs/default-source/documents/tuberculosis/execsumm-11nov2020.pdf ; PMID 33716195 ; PMID 28100546 |
| Culture, smear, DST (17, 32) | PMID 16931408 ; PMID 15738303 ; PMID 20825313 |
| Typing (19-24) | PMID 8381814 (IS6110) ; PMID 9157152 (spoligotyping) ; PMID 17005759 (MIRU-VNTR) ; PMID 13679530 |
| Genome (25) | PMID 9634230 (4,411,529 bp) |
| Lineages, Vietnam (28, 29) | PMID 25453224 ; PMID 23029091 |
| History (31) | PMID 20488518 ; PMID 28292983 |
| Molecular assays (33-38) | PMID 9555727 ; PMID 20825313 ; PMID 28851844 ; PMID 29198911 ; PMID 18202343 ; PMID 28100546 ; PMID 25353401 |
| Evolution (39-43) | PMID 26418737 ; PMID 30373719 ; PMID 25960343 (plus full text via Europe PMC) ; PMID 24464101 ; PMID 22294518 |
| Compensation, epistasis (44, 45) | PMID 22179134 ; PMID 24962424 (plus full text) ; PMID 24481187 ; PMID 16229229 ; PMID 26806152 |

## Problems found in lecturer slides (slides kept as they are)

1. Slide 22: titled "Spoligotyping" but the main figure shows IS6110 and MIRU genotyping, with a spoligotype strip below. The citation reads Barnes and Cave 2004; PubMed gives N Engl J Med 2003;349:1149.
2. Slide 36: cites Dorman et al. in "Lancet"; the paper is in Lancet Infect Dis 2018;18:76-84.
3. Slide 42: labels the Argentina strains "LAM". The figure's dates match Eldholm 2015, whose outbreak M strain is sublineage 4.1.2.1; PMID 32337252 and 28237031 place the M strain in the Haarlem family. ⚠️ The link between the slide figure and that paper is inferred from matching dates. Item on slide 42 states this discrepancy.
4. Slide 44: "Ser315Leu" is listed as an rpoB mutation. The documented hotspots are rpoB Ser531Leu (S450L) and katG Ser315Thr. ⚠️ Probably a typo for Ser531Leu.
5. Slide 35: "rpoB 533 C to G mutations". ⚠️ CHƯA XÁC MINH; the known variant at codon 533 is L533P, which would be a T to C change. Not used in any item.
6. Slide 13: "500,000 had drug-resistant TB"; the WHO 2020 report states close to half a million developed rifampicin-resistant TB.
7. Slide 18: "Only 25% of MDR-TB cases are currently diagnosed" is an older estimate. The WHO 2020 summary reports 206,030 MDR/RR-TB cases detected in 2019 against close to half a million estimated.
8. Slides 12-16: 2019 data and pre-2022 regimens. WHO has since issued 6-month all-oral regimens for many drug-resistant cases (⚠️ not re-opened in this pass; mentioned once in an MCQ explanation).
9. Slide 27: the diagram links clustered isolates to "endogenous strains" as well as transmission. The usual reading ties reactivation to unique genotypes; items follow the usual reading and state that clustering needs confirmation.
10. Slide 8: the humoral arm is drawn as symmetrical with the cellular arm; cell-mediated immunity is the main defence.

## Unverified or weakly verified

1. ⚠️ CHƯA XÁC MINH: smear sensitivity 22-64% (slide 17) and about 40% extrapulmonary TB among people with HIV (slide 10). Neither number is used in the bank.
2. ⚠️ Regimen dates and durations from the slide 31 figure (24, 18, 9-12, 6-8 months; PAS replaced by ethambutol) were not confirmed from a second opened source. PMID 28292983 confirms only the early combination therapy.
3. ⚠️ Viet Nam among the ten largest notification gaps and its exact Venn position (slides 15, 16) rest on the WHO figures reproduced on the slides; the executive summary text confirms only its high-burden status.
4. ⚠️ Slide 43 figure attributed to Casali 2014 by inference (Clade A/B labels). The MCQ asks about the Casali study itself.
5. ⚠️ Slide 40 figure matched to Merker 2018 by the "CAO" label; only the abstract was read.
6. Single external source or textbook-level knowledge plus the slide: waxy wall and airborne survival (5), meaning of synonymous and intergenic SNPs (26), reading of line probe bands (37).
7. The statements that spoligotype clusters, SNP thresholds, mixed infection and coverage limit interpretation (essays) are methodological judgement, not a cited result.
