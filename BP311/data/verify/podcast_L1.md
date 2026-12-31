# Podcast L1: format, ordering, verification

## Files and format (for the player agent)
* `podcast-build/scripts/L1_01..09.{en,vi}.md`: same format as the L2 scripts, parsed by `podcast-build/make_part.py`.
  `# L1-NN | Title | Subtitle`, `## n.m | Session title`, `@slide` (slide shown from here on), then one paragraph per line.
  Every `@` marker is followed by exactly one paragraph, so every segment carries its slide reference.
  EN and VI have identical sessions and slide markers.
* `podcast-build/scripts/L1_tech.py`: `TECH`, 20 items, `(session key "L1-NN/n.m", [q_en, q_vi], [[correct], [wrong] x3], [why_en, why_vi])`.
  The correct option is listed first; `build_site.py` shuffles it.
* `_work/podcast-L1/src/{a,b,c,d}.txt` + `gen.py` are the sources of the nine script pairs; edit there and rerun, or edit the scripts and do not rerun.

## Ordering (by dependency, not slide order)
| Part | Content | Slides | Why here |
|---|---|---|---|
| 01 | Molecular epidemiology, targets | 1-9 | Vocabulary (strain, clone, lineage, target genes) used by everything after |
| 02 | Antibiotics, resistance, mutation | 37, 38, 41-47 | Typing results on resistant bacteria need the mechanisms first |
| 03 | Mobile elements, gene transfer | 48-54 | Needed to see why shared genes are not shared ancestry, and for both case studies |
| 04 | PCR fingerprinting, PFGE | 10-24 | Methods, lowest resolution first |
| 05 | MLST, WGS | 25-36 | Higher resolution, defines ST used in the case studies |
| 06 | Resistance gene detection, databases | 55-62 | Methods for genes, after strain methods |
| 07 | Enterobacteriaceae | 63-73 | Case study using parts 01-06 |
| 08 | S. aureus | 74-84 | Second case study |
| 09 | Consumption, burden, strategies, recap | 39, 40, 85-87 | Synthesis last |

## Checks run
87/87 slides, none repeated; 25 sessions; EN/VI structure identical; parsed by `make_part.parse` and `chunks_of`;
tech keys all resolve via `build_site.load_tech`; all pages of 135 MCQ + 25 essays of `bank_parts/L1.json` fall in some session.
No audio rendered, and `build_site.py` itself was not run.

## Length
| Part | EN words | EN min (175-150 wpm) | VI whitespace tokens | VI min at the same rate |
|---|---|---|---|---|
| 01 | 690 | 3.9-4.6 | 956 | 5.5-6.4 |
| 02 | 648 | 3.7-4.3 | 776 | 4.4-5.2 |
| 03 | 514 | 2.9-3.4 | 650 | 3.7-4.3 |
| 04 | 1160 | 6.6-7.7 | 1537 | 8.8-10.2 |
| 05 | 902 | 5.2-6.0 | 1196 | 6.8-8.0 |
| 06 | 670 | 3.8-4.5 | 886 | 5.1-5.9 |
| 07 | 901 | 5.1-6.0 | 1145 | 6.5-7.6 |
| 08 | 971 | 5.5-6.5 | 1213 | 6.9-8.1 |
| 09 | 558 | 3.2-3.7 | 813 | 4.6-5.4 |
| Total | 7014 | 40-47 | 9172 | 52-61 |

VI tokens are syllables, not words, so the VI minutes are a rough figure; the real value is only known after rendering.

## Verification
Method: PubMed records and abstracts opened through NCBI E-utilities (abstract level unless stated). The lecturer's slide does not count as a source.

### Claims with two or more external sources (PMID)
| Claim | Sources |
|---|---|
| Molecular epidemiology definition, methods; typing results need epidemiological context | 11415945, 30387413, 17716294 |
| RAPD/arbitrary primers, no sequence needed | 1979162, 2259619 |
| RAPD poorly reproducible between laboratories | 8324508 (oat study, method-level), 17716294 (general typing criteria) |
| ERIC and REP PCR fingerprinting; ERIC 126 bp intergenic | 1713281, 1762913 |
| ERIC primers give patterns without true ERIC sites | 9248074 (single study, stated as experimental finding) |
| PFGE separates large DNA by alternating fields; interpretation; PulseNet 1996 | 6373014, 7494007, 20692376, 11384513 |
| PulseNet International vision: WGS to replace traditional methods | 28662764 (primary statement of the network) |
| MLST method, 1998, clonal complexes, gene-by-gene extension | 9501229, 14973027, 23979428 |
| ST131 with CTX-M-15 and fluoroquinolone resistance; ST258 with KPC | 24982321, 26196384, 31358985 |
| WGS uses, SNP/cgMLST, no universal SNP cut-off | 22868263, 29309930, 30690464 |
| Europe CRKP: >1,700 isolates, 32 countries, nosocomial spread | 31358985 (the study itself) |
| hvKp, aerobactin and capsule, convergence with MDR | 31092506; second source not opened |
| Intrinsic vs acquired mechanisms | 25435309, 23499305, 36411397 |
| E. coli ~4.6 Mb; ~1e-3 mutations per genome per generation | 9278503, 22991466, 1831267 |
| Mobile elements, HGT routes, conjugation most influential | 30068738, 16138100, 26925045 |
| Integrons: cassettes, integrase, need other elements to move | 24847022, 26104695 |
| Prophages carry virulence factors | 15353570; 20668911 (S. aureus) |
| Assembly vs read mapping; detection methods | 30886350, 29219107; LAMP 10871386 |
| Functional metagenomics, soil and pathogen resistomes | 22936781, 30886350 |
| Databases/tools | 36263822, 27789705, 32780112, 29091202, 34135355, 24145532, 25422674, 29177089, 27365186, 29391044, 36350631 |
| ESBL origin, substrates, clavulanate | 16223952, 19995920 |
| More than 200 TEM and SHV variants | BLDB class A page (TEM numbering to 282, SHV to 257 found on the page), 28719998 |
| Carbapenemase classes, NMC, zinc for class B | 17630334, 19995920, 26424398 |
| Aztreonam spared by MBLs, combined with avibactam | 41258612, 41347523 |
| KPC 1996 USA and global spread; NDM spread | 23969216, 22000347 |
| blaKPC on Tn4401, chromosomal integration (5 events) | 28031204; 17630334 (plasmid location) |
| tet(X3)/(X4) inactivate tigecycline, coexist with blaNDM | 31133751, 31235960 |
| MRSA/penicillin history; MRSA first observed 1960; penicillin inactivation reported 1944 | 28724393, 17798398, 19680247 |
| VISA from Japan 1996; US VRSA 2002; Tn1546/vanA on conjugative plasmid | 9249217, 12139181, 14645850, 8380148 |
| mecA, PBP2a, SCCmec, 14 types by Dec 2021 | 6563036, 19721075, 35052963 (full text opened) |
| agr, AIP, RNAIII | 30953424, 18713030 |
| ST30 / 80/81 / SWP; MRSA clones by MLST | 15811459, 12032344 |
| ST239 as a chromosomal replacement hybrid; USA300 virulence | 14762000, 19293374 |
| Antibiotic consumption +65% and +39% | 29581252 (the study itself) |
| AMR deaths 2019, 2021, 2050 forecast | 35065702, 39299261; WHO AMR fact sheet (4.7 million associated in 2021) |
| Questioning of the 10-million projection | 27898664 |
| Phage, CRISPR antimicrobials, halicin | 30763536, 25282355, 32084340 |

Rows that list one primary study report that study's own result. Other general statements in the narration
(agarose plugs protect DNA, plasmid structure, transposition styles, long-read advantages, One Health actions)
are standard textbook content taken with the slides and were NOT checked against two external sources.
Slide 80's gene table was not checked gene by gene against two sources.

### Marked ⚠️ CHƯA XÁC MINH in the narration
* Slide 67: blaZ spreading by transformation.
* Slide 72: ST14 strain names, gene counts, timeline, mgrB/phoP details (original study not found).
* Slide 79: country prevalence values (no year or source on the map).
* Slide 80: sulfonamide row (sulA, PABA overproduction).

## Lecturer slide issues (kept as is, noted in narration)
| Slide | Issue |
|---|---|
| 4 | "linage" should be "lineage" |
| 38 | "diarylquinolones" should be diarylquinolines |
| 41 | metronidazole is a drug; the class is nitroimidazoles (general knowledge) |
| 44 | titled intrinsic resistance but shows plasmid and target modification; lists beta-lactams with phosphorylation |
| 61 | ARIBA works from reads but sits in the assembly-based table (29177089) |
| 62 | "DeepArgs" is DeepARG; PATRIC now part of BV-BRC |
| 65 | AmpC listed among carbapenemases; NDM listed twice |
| 66 | 70 TEM / 15 SHV is far out of date |
| 68 | "MNC" should be NMC; "resistant to all ... carbapenem" is too absolute |
| 34 | tree is measles virus naming (MVs, WGS-t; matches 26569100), not bacteria. The match is an inference |
| 60 | ARDB not updated since 2009 (statement by CARD authors, 27789705) |
| 78 | penicillin resistance seen in the 1940s; first US VRSA was 2002, slide shows 2000 |
| 84 | title says transformation; figure shows conjugation and transposition |
