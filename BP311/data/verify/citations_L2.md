# Lecture 2: citation hyperlink audit

Checked 1 January 2027. PubMed records were fetched with NCBI E-utilities (all PMIDs resolved). Titles, authors and years quoted in the slide narration match the records. "ok" means the part read supports the claim it is cited for; it does not mean every sentence on that slide has its own source.

## Removed or replaced

| Slide | Link | Verdict | Action |
|---|---|---|---|
| 25 | https://knowledge.illumina.com/instrumentation/miseq/instrumentation-miseq-reference_material-list/000003757 | wrong (resolves, but names no light source) | Replaced by two MiSeq data sheets. Narration corrected: the old text ("two cameras", "another Illumina instrument") was wrong; the slide says "two-diode laser", and MiSeq uses LEDs at those wavelengths |
| 31, 32 | https://pubmed.ncbi.nlm.nih.gov/24962424/ | weak for these two slides | Removed from 31 and 32 only |

## Links now in build/lec2_data.py

| Slide | Link | Verdict | Read at | Action / note |
|---|---|---|---|---|
| 1, 4, 5, 8, 30 | https://pubmed.ncbi.nlm.nih.gov/27784885/ | weak | abstract | kept. Abstract does not cover waxy wall or acid-fastness (slides 4, 5): added PMID 17360388, 7988876, 9634230 |
| 4 | https://pubmed.ncbi.nlm.nih.gov/17360388/ | ok | abstract | ADDED (acid-fast staining, mycolic acids) |
| 4, 6, 8, 9, 10, 12, 17 | https://www.who.int/news-room/fact-sheets/detail/tuberculosis | ok | page/PDF read | kept; also added to slide 8 (HIV risk) |
| 5 | https://pubmed.ncbi.nlm.nih.gov/7988876/ | ok | abstract | ADDED (low wall permeability) |
| 5, 19, 26 | https://pubmed.ncbi.nlm.nih.gov/9634230/ | ok | abstract | kept (4,411,529 bp; slow-growing) |
| 5, 6, 7 | https://www.cdc.gov/tb/hcp/clinical-overview/index.html | ok | page via WebFetch | kept. curl got 403; page opened with WebFetch (tool extract) |
| 7 | https://pubmed.ncbi.nlm.nih.gov/39373221/ | ok | abstract | kept |
| 8 | https://pubmed.ncbi.nlm.nih.gov/23516984/ | ok | abstract | kept; HIV sentence on slide 8 now also has WHOFS |
| 9 | https://pubmed.ncbi.nlm.nih.gov/27780211/ | ok | abstract | kept |
| 10 | https://pubmed.ncbi.nlm.nih.gov/33966561/ | ok | abstract | kept (15-20% and 50% match) |
| 11, 12, 31 | https://www.who.int/news/item/15-04-2025-who-announces-landmark-changes-in-treatment-of-drug-resistant-tuberculosis | ok | page/PDF read | kept |
| 11, 38 | https://www.who.int/news/item/27-01-2021-who-announces-updated-definitions-of-extensively-drug-resistant-tuberculosis | ok | page/PDF read | kept |
| 12, 31 | https://pubmed.ncbi.nlm.nih.gov/33951360/ | ok | abstract | ADDED (6-month standard, 4-month rifapentine-moxifloxacin) |
| 12, 31 | https://www.ncbi.nlm.nih.gov/books/NBK613101/ | not checkable | not read | kept. Browser check (reCAPTCHA); not dead. Added PMID 33951360 for the 4-month regimen |
| 13, 14 | https://pubmed.ncbi.nlm.nih.gov/33716195/ | ok | abstract | ADDED |
| 13, 14, 15, 16, 47 | https://www.who.int/docs/default-source/hq-tuberculosis/global-tuberculosis-report-2020/factsheet.pdf | ok | page/PDF read | kept; regional shares are not in it, PMID 33716195 added on slide 13 |
| 13, 15, 18, 47 | https://cdn.who.int/media/docs/default-source/hq-tuberculosis/global-tb-report-2026_information-sheet.pdf | ok | page/PDF read | kept |
| 13, 14, 18 | https://cdn.who.int/media/docs/default-source/hq-tuberculosis/top-findings-and-messages_english.pdf | ok | page/PDF read | kept |
| 16 | https://www.who.int/news/item/17-06-2021-who-releases-new-global-lists-of-high-burden-countries-for-tb-hiv-associated-tb-and-drug-resistant-tb | ok | page/PDF read | kept. Supports the 2021 replacement, not the 2016-2020 Venn positions |
| 17 | https://pubmed.ncbi.nlm.nih.gov/16931408/ | ok | abstract | ADDED (smear less sensitive than culture) |
| 17, 34 | https://pubmed.ncbi.nlm.nih.gov/20825313/ | ok | full text (searched for the claims) | kept (98.2/72.5/99.2%, <2 h, heminested). Smear/culture on slide 17: added PMID 16931408 |
| 18, 37 | https://pubmed.ncbi.nlm.nih.gov/28100546/ | ok | full text (searched for the claims) | kept (25% diagnosed; pooled LPA figures; rpoB/katG/inhA) |
| 19, 24 | https://pubmed.ncbi.nlm.nih.gov/17005759/ | ok | abstract | kept |
| 19, 20 | https://pubmed.ncbi.nlm.nih.gov/8381814/ | weak | abstract | kept. PvuII is not in the abstract and the PDF returned 403: added PMID 7908227 on slide 20 |
| 20, 21, 22, 27 | https://pubmed.ncbi.nlm.nih.gov/13679530/ | not checkable | metadata only | kept. Title/authors/2003;349:1149 match; PubMed has no abstract, so the content and slide-22 figure were not checked |
| 20 | https://pubmed.ncbi.nlm.nih.gov/7908227/ | ok | abstract | ADDED (PvuII + IS6110) |
| 21, 27 | https://pubmed.ncbi.nlm.nih.gov/7910661/ | ok | abstract | kept |
| 22, 23 | https://pubmed.ncbi.nlm.nih.gov/11283094/ | ok | abstract | ADDED (43 spacers) |
| 22, 23 | https://pubmed.ncbi.nlm.nih.gov/9157152/ | weak | abstract | kept. "43 spacers" is not in the abstract: added PMID 11283094 |
| 23, 24, 29 | https://pubmed.ncbi.nlm.nih.gov/23029091/ | ok | full text (searched for the claims) | kept (221, 38.5%, 53 patterns, 15 new) |
| 25, 26, 27 | https://pubmed.ncbi.nlm.nih.gov/23158499/ | ok | abstract | kept (0.5 SNP/year, 5 SNPs) |
| 25, 28 | https://pubmed.ncbi.nlm.nih.gov/25453224/ | weak | full text (searched for the claims) | kept (1,200 SNPs, TbD1, lineages 2/4/5/6/7 confirmed). Names for lineages 1 and 3 (Indo-Oceanic, CAS) not found: added PMID 25176035 |
| 25 | https://www.illumina.com/content/dam/illumina/gcs/assembled-assets/marketing-literature/miseq-system-data-sheet-m-gl-00006/miseq-data-sheet-m-gl-00006.pdf | ok | page/PDF read | ADDED, replaces Illumina Knowledge 000003757 (LED 520/660 nm) |
| 25 | https://verogen.com/wp-content/uploads/2018/08/datasheet_miseq.pdf | ok | page/PDF read | ADDED (older MiSeq sheet, LED 530/660 nm) |
| 28, 42 | https://pubmed.ncbi.nlm.nih.gov/25176035/ | ok | full text (searched for the claims) | ADDED (lineage names; 4.3 = LAM) |
| 28 | https://pubmed.ncbi.nlm.nih.gov/32518235/ | ok | abstract | kept (L8) |
| 28 | https://pubmed.ncbi.nlm.nih.gov/33555243/ | ok | abstract | kept (L9) |
| 30, 33, 45 | https://pubmed.ncbi.nlm.nih.gov/24962424/ | weak | full text (searched for the claims) | kept on 30, 33, 45; removed from 31 and 32 (no drug history or critical concentration there) |
| 31 | https://pubmed.ncbi.nlm.nih.gov/20488518/ | weak | abstract | kept on 31 as probable source of the timeline figure; abstract does not support the individual claims |
| 31 | https://pubmed.ncbi.nlm.nih.gov/24923253/ | ok | abstract | ADDED (delamanid first approval EU) |
| 31 | https://pubmed.ncbi.nlm.nih.gov/27142291/ | ok | abstract | ADDED (bedaquiline FDA Dec 2012; delamanid EMA) |
| 31 | https://pubmed.ncbi.nlm.nih.gov/28292983/ | ok | abstract | ADDED (streptomycin monotherapy resistance, combination therapy) |
| 31 | https://pubmed.ncbi.nlm.nih.gov/31583606/ | ok | abstract | ADDED (pretomanid US approval; 2019 article) |
| 31 | https://www.ema.europa.eu/en/medicines/human/EPAR/deltyba | ok | page via WebFetch | ADDED (EU authorisation April 2014) |
| 32 | https://pubmed.ncbi.nlm.nih.gov/15738303/ | ok | abstract | ADDED on 32 (critical concentration, reliability) |
| 32, 33 | https://pubmed.ncbi.nlm.nih.gov/35373160/ | ok | full text (searched for the claims) | kept (WHO catalogue). On slide 32 it is only indirect support |
| 33 | https://pubmed.ncbi.nlm.nih.gov/10645439/ | ok | abstract | ADDED (katG, inhA, rpsL, rrs, pncA, embB, gyrase) |
| 33 | https://pubmed.ncbi.nlm.nih.gov/31138569/ | ok | abstract | ADDED (Rv0678, atpE) |
| 34, 39, 41 | https://pubmed.ncbi.nlm.nih.gov/26418737/ | ok | full text (searched for the claims) | kept (dates, mutations, 46 vs 2, 56 and 9, LAM4) |
| 35 | https://pubmed.ncbi.nlm.nih.gov/28851844/ | ok | full text (searched for the claims) | kept (LOD 15.6 vs 112.6, 50 vs 25 uL, melting curve) |
| 35, 36 | https://pubmed.ncbi.nlm.nih.gov/29198911/ | ok | full text (searched for the claims) | kept (all accuracy figures; dead/live DNA explanation) |
| 37 | https://pubmed.ncbi.nlm.nih.gov/18202343/ | ok | abstract | kept |
| 38 | https://pubmed.ncbi.nlm.nih.gov/25353401/ | ok | full text (searched for the claims) | kept (83/98, 77/99.5) |
| 40, 43 | https://pubmed.ncbi.nlm.nih.gov/24464101/ | ok | full text (searched for the claims) | kept (87% MDR, E761D) |
| 40, 43 | https://pubmed.ncbi.nlm.nih.gov/30373719/ | ok | full text (searched for the claims) | kept (96.0% vs 48.4%, 10 SNP, 1974) |
| 41, 47 | https://pubmed.ncbi.nlm.nih.gov/26597127/ | ok | abstract | kept |
| 42 | https://pubmed.ncbi.nlm.nih.gov/25960343/ | ok | full text (searched for the claims) | kept (252 isolates, 4.1.2.1, dates) |
| 42 | https://pubmed.ncbi.nlm.nih.gov/31628738/ | weak | abstract | kept (Ra = 4.3). It does not call 4.3 LAM: added PMID 25176035 |
| 42 | https://pubmed.ncbi.nlm.nih.gov/32337252/ | ok | abstract | kept (M = Haarlem) |
| 44 | https://pubmed.ncbi.nlm.nih.gov/16809538/ | ok | abstract | kept |
| 44 | https://pubmed.ncbi.nlm.nih.gov/22179134/ | ok | full text (searched for the claims) | kept. rpoA T187A, V183A and rpoC V483G found in the table text; V183A is not flagged high-probability there |
| 44 | https://pubmed.ncbi.nlm.nih.gov/23208709/ | ok | abstract | kept |
| 44 | https://pubmed.ncbi.nlm.nih.gov/27664776/ | ok | abstract | kept (abstract supports the numbering system; the subtract-81 tables were not opened) |
| 45 | https://pubmed.ncbi.nlm.nih.gov/24481187/ | ok | abstract | kept (M. smegmatis) |

## Links only in the verification notes (bank_L2.md, lec2.md)

`data/review/scores.json` has no links in its L2 entries. No other non-L1 links were found on sources.html or ultimate/.

| Slide | Link | Verdict | Read at | Note |
|---|---|---|---|---|
| 6, 7, 9 | https://pubmed.ncbi.nlm.nih.gov/29112747/ | ok | abstract |  |
| 6 | https://www.cdc.gov/tb/causes/index.html | ok | page via WebFetch | curl got 403 |
| 11 | https://pubmed.ncbi.nlm.nih.gov/33833074/ | not checkable | metadata only | no abstract |
| 13-18 | https://www.who.int/docs/default-source/documents/tuberculosis/execsumm-11nov2020.pdf | ok | page/PDF read | does not show the slide-15 or slide-16 position of Viet Nam |
| 13-18 | https://pubmed.ncbi.nlm.nih.gov/33716195/ | ok | abstract | now also a slide ref |
| 17, 32 | https://pubmed.ncbi.nlm.nih.gov/16931408/ | ok | abstract | now also a slide ref |
| 17, 32 | https://pubmed.ncbi.nlm.nih.gov/15738303/ | ok | abstract | now also a slide ref |
| 31 | https://pubmed.ncbi.nlm.nih.gov/28292983/ | ok | abstract | now also a slide ref |
| 33-38 | https://pubmed.ncbi.nlm.nih.gov/9555727/ | ok | abstract |  |
| 39-43 | https://pubmed.ncbi.nlm.nih.gov/22294518/ | ok | abstract |  |
| 42 | https://pubmed.ncbi.nlm.nih.gov/28237031/ | ok | abstract |  |
| 44, 45 | https://pubmed.ncbi.nlm.nih.gov/16229229/ | ok | abstract | supports rpoB codon frequencies, not compensation |
| 44, 45 | https://pubmed.ncbi.nlm.nih.gov/26806152/ | weak | abstract | Myanmar mutation survey; says nothing on compensation or epistasis |

## Claims with no supporting source found in this audit

- Slide 15: Viet Nam among the ten largest notification gaps (read from the slide figure).
- Slide 16: Venn positions, including Viet Nam and the 14 countries in the centre (read from the slide figure).
- Slide 17: colony appearance; smear cannot separate MTB from other acid-fast bacteria.
- Slide 26: meaning of synonymous and intergenic SNPs (textbook knowledge).
- Slide 31: regimen durations 24, 18, 9-12 and 6-8 months (slide figure).
- Slides 35 and 44: items already marked ⚠️ CHƯA XÁC MINH stay marked.

## Still open

`ultimate/index.html` is not built by build/site.py, so it still shows the old Illumina link until `python3 build/ultimate.py` is run.
