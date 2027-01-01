# Citation check: Lecture 1

Checked 2027-01-01. PubMed records and abstracts came from NCBI E-utilities; other links were opened directly.
"ok" means the link resolves, the record matches, and the content read supports the slide at the depth given in the last column. An abstract-level "ok" does not confirm every detail on the slide.

## Counts

- Before the fix: 128 distinct links, 217 slide-link pairs. All 128 resolved; no dead link and no title, author or year mismatch found.
- After the fix: 129 distinct links: 10 non-PubMed pages opened, 8 PubMed papers with full text searched for the claim, 102 checked at abstract level, 9 at title level only.
- 2 slide-link pairs were wrong (WHO fact sheet on slides 36 and 39). Weak pairs are listed in the table.

## Slide refs (build/lec1a_data.py, build/lec1b_data.py)

| Slide | Link | Verdict | Action |
|---|---|---|---|
| 3 | [CDC Principles of Epidemiology, Lesson 1](https://archive.cdc.gov/www_cdc_gov/csels/dsepd/ss1978/lesson1/section1.html) | ok | kept (page opened) |
| 3 | [PMID 11415945](https://pubmed.ncbi.nlm.nih.gov/11415945/) Foxman 2001 | ok | kept (abstract) |
| 4 | [PMID 11415945](https://pubmed.ncbi.nlm.nih.gov/11415945/) Foxman 2001 | ok | kept (abstract) |
| 4 | [PMID 17716294](https://pubmed.ncbi.nlm.nih.gov/17716294/) van Belkum 2007 | weak | kept; abstract is a general review, slide-specific statements not seen (full text not accessible) |
| 4 | [PMID 23369389](https://pubmed.ncbi.nlm.nih.gov/23369389/) Sabat 2013 | weak | kept; abstract is a general review, slide-specific statements not seen (full text not accessible) |
| 5 | [PMID 11415945](https://pubmed.ncbi.nlm.nih.gov/11415945/) Foxman 2001 | ok | kept (abstract) |
| 5 | [PMID 17716294](https://pubmed.ncbi.nlm.nih.gov/17716294/) van Belkum 2007 | ok | kept (abstract) |
| 6 | [PMID 31358985](https://pubmed.ncbi.nlm.nih.gov/31358985/) David 2019 | ok | kept (abstract) |
| 6 | [PMID 34234121](https://pubmed.ncbi.nlm.nih.gov/34234121/) Lam 2021 | ok | kept (abstract) |
| 7 | [PMID 31092506](https://pubmed.ncbi.nlm.nih.gov/31092506/) Russo 2019 | ok | kept (abstract) |
| 7 | [PMID 36089853](https://pubmed.ncbi.nlm.nih.gov/36089853/) Arcari 2023 | ok | kept (abstract) |
| 8 | [PMID 31092506](https://pubmed.ncbi.nlm.nih.gov/31092506/) Russo 2019 | ok | kept (abstract) |
| 8 | [PMID 34234121](https://pubmed.ncbi.nlm.nih.gov/34234121/) Lam 2021 | ok | kept (abstract) |
| 8 | [PMID 32963003](https://pubmed.ncbi.nlm.nih.gov/32963003/) Walker 2020 | ok | kept (abstract) |
| 8 | [PMID 26100894](https://pubmed.ncbi.nlm.nih.gov/26100894/) Holt 2015 | ok | kept (abstract) |
| 9 | [GenBank CP000647.1](https://www.ncbi.nlm.nih.gov/nuccore/CP000647.1) | ok | kept; confirms 5,315,120 bp chromosome (plasmid map is from the slide figure) |
| 9 | [PMID 29309930](https://pubmed.ncbi.nlm.nih.gov/29309930/) Schürch 2018 | ok | kept (abstract) |
| 9 | [PMID 31092506](https://pubmed.ncbi.nlm.nih.gov/31092506/) Russo 2019 | ok | kept (abstract) |
| 10 | [PMID 23369389](https://pubmed.ncbi.nlm.nih.gov/23369389/) Sabat 2013 | weak | kept; abstract is a general review, slide-specific statements not seen (full text not accessible) |
| 10 | [PMID 17716294](https://pubmed.ncbi.nlm.nih.gov/17716294/) van Belkum 2007 | weak | kept; abstract is a general review, slide-specific statements not seen (full text not accessible) |
| 11 | [PMID 1979162](https://pubmed.ncbi.nlm.nih.gov/1979162/) Williams 1990 | ok | kept (abstract) |
| 11 | [PMID 23369389](https://pubmed.ncbi.nlm.nih.gov/23369389/) Sabat 2013 | weak | kept; abstract is a general review, slide-specific statements not seen (full text not accessible) |
| 12 | [PMID 1979162](https://pubmed.ncbi.nlm.nih.gov/1979162/) Williams 1990 | weak | kept; abstract does not discuss reproducibility, Olive 1999 added |
| 12 | [PMID 17716294](https://pubmed.ncbi.nlm.nih.gov/17716294/) van Belkum 2007 | weak | kept; abstract is a general review, slide-specific statements not seen (full text not accessible) |
| 12 | [PMID 10325304](https://pubmed.ncbi.nlm.nih.gov/10325304/) Olive 1999 | ok | ADDED: states RAPD reproducibility problems (full text) |
| 13 | [PMID 1713281](https://pubmed.ncbi.nlm.nih.gov/1713281/) Hulton 1991 | ok | kept (abstract) |
| 13 | [PMID 1762913](https://pubmed.ncbi.nlm.nih.gov/1762913/) Versalovic 1991 | ok | kept (abstract) |
| 14 | [PMID 1762913](https://pubmed.ncbi.nlm.nih.gov/1762913/) Versalovic 1991 | ok | kept (abstract) |
| 14 | [PMID 9248074](https://pubmed.ncbi.nlm.nih.gov/9248074/) Gillings 1997 | ok | kept (abstract) |
| 15 | [PMID 1762913](https://pubmed.ncbi.nlm.nih.gov/1762913/) Versalovic 1991 | weak | kept; does not show ERIC more reproducible than RAPD; claim marked ⚠️ CHƯA XÁC MINH |
| 15 | [PMID 23369389](https://pubmed.ncbi.nlm.nih.gov/23369389/) Sabat 2013 | weak | kept; does not show ERIC more reproducible than RAPD; claim marked ⚠️ CHƯA XÁC MINH |
| 15 | [PMID 10325304](https://pubmed.ncbi.nlm.nih.gov/10325304/) Olive 1999 | weak | ADDED: supports RAPD irreproducibility and Rep-PCR discrimination, not a direct ERIC vs RAPD reproducibility test |
| 16 | [PMID 1762913](https://pubmed.ncbi.nlm.nih.gov/1762913/) Versalovic 1991 | ok | kept (abstract) |
| 16 | [PMID 1713281](https://pubmed.ncbi.nlm.nih.gov/1713281/) Hulton 1991 | ok | kept (abstract) |
| 16 | [PMID 1630918](https://pubmed.ncbi.nlm.nih.gov/1630918/) Martin 1992 | ok | kept (abstract) |
| 17 | [PMID 1762913](https://pubmed.ncbi.nlm.nih.gov/1762913/) Versalovic 1991 | ok | kept (abstract) |
| 17 | [PMID 23369389](https://pubmed.ncbi.nlm.nih.gov/23369389/) Sabat 2013 | weak | kept; abstract is a general review, slide-specific statements not seen (full text not accessible) |
| 18 | [PMID 17716294](https://pubmed.ncbi.nlm.nih.gov/17716294/) van Belkum 2007 | weak | kept; abstract is a general review, slide-specific statements not seen (full text not accessible) |
| 18 | [PMID 23369389](https://pubmed.ncbi.nlm.nih.gov/23369389/) Sabat 2013 | weak | kept; abstract is a general review, slide-specific statements not seen (full text not accessible) |
| 19 | [PMID 23369389](https://pubmed.ncbi.nlm.nih.gov/23369389/) Sabat 2013 | weak | kept; abstract is a general review, slide-specific statements not seen (full text not accessible) |
| 19 | [PMID 1762913](https://pubmed.ncbi.nlm.nih.gov/1762913/) Versalovic 1991 | ok | kept (abstract) |
| 20 | [PMID 6373014](https://pubmed.ncbi.nlm.nih.gov/6373014/) Schwartz 1984 | ok | kept (abstract) |
| 20 | [PMID 23369389](https://pubmed.ncbi.nlm.nih.gov/23369389/) Sabat 2013 | weak | kept; abstract is a general review, slide-specific statements not seen (full text not accessible) |
| 21 | [PMID 16602980](https://pubmed.ncbi.nlm.nih.gov/16602980/) Ribot 2006 | ok | kept (abstract) |
| 21 | [PMID 23369389](https://pubmed.ncbi.nlm.nih.gov/23369389/) Sabat 2013 | weak | kept; abstract is a general review, slide-specific statements not seen (full text not accessible) |
| 22 | [PMID 7494007](https://pubmed.ncbi.nlm.nih.gov/7494007/) Tenover 1995 | ok | kept (title only); cut-offs confirmed in Agodi 2023 |
| 22 | [Agodi 2023 (Antibiotics)](https://doi.org/10.3390/antibiotics12101551) | ok | kept; secondary source, states the Tenover cut-offs |
| 22 | [PMID 16602980](https://pubmed.ncbi.nlm.nih.gov/16602980/) Ribot 2006 | ok | kept (abstract) |
| 23 | [PMID 23369389](https://pubmed.ncbi.nlm.nih.gov/23369389/) Sabat 2013 | weak | kept; abstract is a general review, slide-specific statements not seen (full text not accessible) |
| 23 | [PMID 28662764](https://pubmed.ncbi.nlm.nih.gov/28662764/) Nadon 2017 | ok | kept (abstract) |
| 24 | [PMID 16602980](https://pubmed.ncbi.nlm.nih.gov/16602980/) Ribot 2006 | ok | kept (abstract) |
| 24 | [PMID 28662764](https://pubmed.ncbi.nlm.nih.gov/28662764/) Nadon 2017 | ok | kept (abstract) |
| 25 | [PMID 9501229](https://pubmed.ncbi.nlm.nih.gov/9501229/) Maiden 1998 | ok | kept (abstract) |
| 25 | [PMID 30345391](https://pubmed.ncbi.nlm.nih.gov/30345391/) Jolley 2018 | ok | kept (abstract) |
| 26 | [PMID 9501229](https://pubmed.ncbi.nlm.nih.gov/9501229/) Maiden 1998 | ok | kept (abstract) |
| 26 | [PMID 23369389](https://pubmed.ncbi.nlm.nih.gov/23369389/) Sabat 2013 | weak | kept; abstract is a general review, slide-specific statements not seen (full text not accessible) |
| 27 | [PubMLST home](https://pubmlst.org/) | ok | kept (page opened) |
| 27 | [PMID 30345391](https://pubmed.ncbi.nlm.nih.gov/30345391/) Jolley 2018 | ok | kept (abstract) |
| 27 | [PMID 14973027](https://pubmed.ncbi.nlm.nih.gov/14973027/) Feil 2004 | ok | kept (abstract) |
| 28 | [PMID 9501229](https://pubmed.ncbi.nlm.nih.gov/9501229/) Maiden 1998 | ok | kept (abstract) |
| 28 | [PMID 24639510](https://pubmed.ncbi.nlm.nih.gov/24639510/) Deleo 2014 | ok | kept (abstract) |
| 28 | [PMID 23369389](https://pubmed.ncbi.nlm.nih.gov/23369389/) Sabat 2013 | weak | kept; abstract is a general review, slide-specific statements not seen (full text not accessible) |
| 29 | [PMID 20093474](https://pubmed.ncbi.nlm.nih.gov/20093474/) Harris 2010 | ok | kept (full text searched for the claim) |
| 29 | [PMID 24982321](https://pubmed.ncbi.nlm.nih.gov/24982321/) Nicolas-Chanoine 2014 | ok | kept (abstract) |
| 29 | [PMID 24639510](https://pubmed.ncbi.nlm.nih.gov/24639510/) Deleo 2014 | ok | kept (abstract) |
| 30 | [PMID 29309930](https://pubmed.ncbi.nlm.nih.gov/29309930/) Schürch 2018 | ok | kept (abstract) |
| 30 | [PMID 29129921](https://pubmed.ncbi.nlm.nih.gov/29129921/) Gardy 2018 | ok | kept (abstract) |
| 31 | [PMID 29129921](https://pubmed.ncbi.nlm.nih.gov/29129921/) Gardy 2018 | ok | kept (abstract) |
| 31 | [PMID 29309930](https://pubmed.ncbi.nlm.nih.gov/29309930/) Schürch 2018 | ok | kept (abstract) |
| 32 | [PMID 29309930](https://pubmed.ncbi.nlm.nih.gov/29309930/) Schürch 2018 | ok | kept (abstract) |
| 32 | [PMID 33313577](https://pubmed.ncbi.nlm.nih.gov/33313577/) Coll 2020 | ok | kept (abstract) |
| 33 | [PMID 29309930](https://pubmed.ncbi.nlm.nih.gov/29309930/) Schürch 2018 | ok | kept (abstract) |
| 33 | [PMID 34234121](https://pubmed.ncbi.nlm.nih.gov/34234121/) Lam 2021 | ok | kept (abstract) |
| 34 | [PMID 29309930](https://pubmed.ncbi.nlm.nih.gov/29309930/) Schürch 2018 | ok | kept (abstract) |
| 34 | [PMID 33313577](https://pubmed.ncbi.nlm.nih.gov/33313577/) Coll 2020 | ok | kept (abstract) |
| 34 | [PMID 31358985](https://pubmed.ncbi.nlm.nih.gov/31358985/) David 2019 | ok | kept (abstract) |
| 34 | [Penedos 2015 (PLoS One)](https://doi.org/10.1371/journal.pone.0143081) | ok | kept (page opened) |
| 35 | [PMID 29309930](https://pubmed.ncbi.nlm.nih.gov/29309930/) Schürch 2018 | ok | kept (abstract) |
| 35 | [PMID 25435309](https://pubmed.ncbi.nlm.nih.gov/25435309/) Blair 2015 | weak | kept for mechanisms; does not address genotype vs phenotype, Boolchandani added |
| 35 | [PMID 29129921](https://pubmed.ncbi.nlm.nih.gov/29129921/) Gardy 2018 | ok | kept (abstract) |
| 35 | [PMID 30886350](https://pubmed.ncbi.nlm.nih.gov/30886350/) Boolchandani 2019 | ok | ADDED: genes may not be expressed, phenotype hard to predict (full text) |
| 36 | [PMID 31209399](https://pubmed.ncbi.nlm.nih.gov/31209399/) Meehan 2019 | ok | kept (abstract) |
| 36 | [PMID 34234121](https://pubmed.ncbi.nlm.nih.gov/34234121/) Lam 2021 | ok | ADDED in place of WHO: genomic surveillance of resistance and virulence (abstract) |
| 36 | [WHO AMR fact sheet](https://www.who.int/news-room/fact-sheets/detail/antimicrobial-resistance) | wrong | REMOVED: page says nothing about sequencing or WGS applications |
| 38 | [PMID 21233508](https://pubmed.ncbi.nlm.nih.gov/21233508/) Silver 2011 | ok | kept (full text searched for the claim) |
| 38 | [PMID 23629505](https://pubmed.ncbi.nlm.nih.gov/23629505/) Lewis 2013 | ok | kept (abstract) |
| 38 | [PMID 15591164](https://pubmed.ncbi.nlm.nih.gov/15591164/) Andries 2005 | ok | kept (abstract) |
| 39 | [PMID 29581252](https://pubmed.ncbi.nlm.nih.gov/29581252/) Klein 2018 | ok | kept (abstract) |
| 39 | [WHO AMR fact sheet](https://www.who.int/news-room/fact-sheets/detail/antimicrobial-resistance) | wrong | REMOVED: page has no consumption data |
| 40 | [O'Neill 2014](https://amr-review.org/sites/default/files/AMR%20Review%20Paper%20-%20Tackling%20a%20crisis%20for%20the%20health%20and%20wealth%20of%20nations_1.pdf) | ok | kept (page opened) |
| 40 | [O'Neill 2016](https://amr-review.org/sites/default/files/160518_Final%20paper_with%20cover.pdf) | ok | kept (page opened) |
| 40 | [PMID 35065702](https://pubmed.ncbi.nlm.nih.gov/35065702/) Antimicrobial Resistance Collaborators 2022 | ok | kept (abstract) |
| 40 | [PMID 39299261](https://pubmed.ncbi.nlm.nih.gov/39299261/) GBD 2021 Antimicrobial Resistance Collaborators 2024 | ok | kept (full text searched for the claim) |
| 41 | [PMID 29109626](https://pubmed.ncbi.nlm.nih.gov/29109626/) Kapoor 2017 | ok | kept (abstract) |
| 41 | [PMID 20440275](https://pubmed.ncbi.nlm.nih.gov/20440275/) Kohanski 2010 | ok | kept (abstract) |
| 41 | [PMID 24576155](https://pubmed.ncbi.nlm.nih.gov/24576155/) Aldred 2014 | ok | kept (abstract) |
| 41 | [PMID 29077920](https://pubmed.ncbi.nlm.nih.gov/29077920/) Dingsdag 2018 | ok | kept (abstract) |
| 42 | [PMID 28392565](https://pubmed.ncbi.nlm.nih.gov/28392565/) Crofts 2017 | ok | kept (abstract) |
| 42 | [PMID 29109626](https://pubmed.ncbi.nlm.nih.gov/29109626/) Kapoor 2017 | ok | kept (abstract) |
| 42 | [PMID 20440275](https://pubmed.ncbi.nlm.nih.gov/20440275/) Kohanski 2010 | ok | kept (abstract) |
| 42 | [PMID 30551435](https://pubmed.ncbi.nlm.nih.gov/30551435/) Khoshnood 2019 | ok | kept (abstract) |
| 43 | [PMID 25435309](https://pubmed.ncbi.nlm.nih.gov/25435309/) Blair 2015 | ok | kept (abstract) |
| 43 | [PMID 28392565](https://pubmed.ncbi.nlm.nih.gov/28392565/) Crofts 2017 | ok | kept (abstract) |
| 43 | [PMID 24576155](https://pubmed.ncbi.nlm.nih.gov/24576155/) Aldred 2014 | ok | kept (abstract) |
| 44 | [PMID 23499305](https://pubmed.ncbi.nlm.nih.gov/23499305/) Cox 2013 | ok | kept (abstract) |
| 44 | [PMID 25788514](https://pubmed.ncbi.nlm.nih.gov/25788514/) Li 2015 | ok | kept (abstract) |
| 44 | [PMID 19100346](https://pubmed.ncbi.nlm.nih.gov/19100346/) Delcour 2009 | ok | kept (abstract) |
| 44 | [PMID 20833577](https://pubmed.ncbi.nlm.nih.gov/20833577/) Ramirez 2010 | ok | kept (abstract) |
| 45 | [PMID 27227291](https://pubmed.ncbi.nlm.nih.gov/27227291/) Munita 2016 | ok | kept (abstract) |
| 45 | [PMID 25435309](https://pubmed.ncbi.nlm.nih.gov/25435309/) Blair 2015 | ok | kept (abstract) |
| 46 | [PMID 22991466](https://pubmed.ncbi.nlm.nih.gov/22991466/) Lee 2012 | ok | kept (abstract) |
| 46 | [PMID 1831267](https://pubmed.ncbi.nlm.nih.gov/1831267/) Drake 1991 | ok | kept (abstract) |
| 46 | [GenBank U00096.3](https://www.ncbi.nlm.nih.gov/nuccore/U00096.3) | ok | kept (page opened) |
| 47 | [PMID 27227291](https://pubmed.ncbi.nlm.nih.gov/27227291/) Munita 2016 | ok | kept (abstract) |
| 47 | [PMID 25435309](https://pubmed.ncbi.nlm.nih.gov/25435309/) Blair 2015 | ok | kept (abstract) |
| 48 | [PMID 30068738](https://pubmed.ncbi.nlm.nih.gov/30068738/) Partridge 2018 | ok | kept (abstract) |
| 48 | [PMID 26925045](https://pubmed.ncbi.nlm.nih.gov/26925045/) von Wintersdorff 2016 | ok | kept (abstract) |
| 49 | [PMID 15100694](https://pubmed.ncbi.nlm.nih.gov/15100694/) Dobrindt 2004 | ok | kept (title only: no abstract) |
| 49 | [PMID 16138100](https://pubmed.ncbi.nlm.nih.gov/16138100/) Frost 2005 | ok | kept (abstract) |
| 49 | [PMID 30068738](https://pubmed.ncbi.nlm.nih.gov/30068738/) Partridge 2018 | ok | kept (abstract) |
| 50 | [PMID 30068738](https://pubmed.ncbi.nlm.nih.gov/30068738/) Partridge 2018 | ok | kept (abstract) |
| 50 | [PMID 16138100](https://pubmed.ncbi.nlm.nih.gov/16138100/) Frost 2005 | ok | kept (abstract) |
| 51 | [PMID 30809245](https://pubmed.ncbi.nlm.nih.gov/30809245/) Ramisetty 2019 | ok | kept (abstract) |
| 51 | [PMID 20668911](https://pubmed.ncbi.nlm.nih.gov/20668911/) Malachowa 2010 | ok | kept (abstract) |
| 52 | [PMID 30113080](https://pubmed.ncbi.nlm.nih.gov/30113080/) Babakhani 2018 | ok | kept (abstract) |
| 52 | [PMID 30068738](https://pubmed.ncbi.nlm.nih.gov/30068738/) Partridge 2018 | ok | kept (abstract) |
| 52 | [PMID 19506057](https://pubmed.ncbi.nlm.nih.gov/19506057/) Périchon 2009 | ok | kept (abstract) |
| 53 | [PMID 16845431](https://pubmed.ncbi.nlm.nih.gov/16845431/) Mazel 2006 | ok | kept (abstract) |
| 53 | [PMID 24847022](https://pubmed.ncbi.nlm.nih.gov/24847022/) Gillings 2014 | ok | kept (abstract) |
| 54 | [PMID 26925045](https://pubmed.ncbi.nlm.nih.gov/26925045/) von Wintersdorff 2016 | ok | kept (abstract) |
| 54 | [PMID 30068738](https://pubmed.ncbi.nlm.nih.gov/30068738/) Partridge 2018 | ok | kept (abstract) |
| 56 | [PMID 30886350](https://pubmed.ncbi.nlm.nih.gov/30886350/) Boolchandani 2019 | ok | kept (full text searched for the claim) |
| 56 | [PMID 10871386](https://pubmed.ncbi.nlm.nih.gov/10871386/) Notomi 2000 | ok | kept (abstract) |
| 56 | [PMID 32644060](https://pubmed.ncbi.nlm.nih.gov/32644060/) Shanmugakani 2020 | ok | kept (abstract) |
| 57 | [PMID 30886350](https://pubmed.ncbi.nlm.nih.gov/30886350/) Boolchandani 2019 | ok | kept (full text searched for the claim) |
| 58 | [PMID 30886350](https://pubmed.ncbi.nlm.nih.gov/30886350/) Boolchandani 2019 | ok | kept (full text searched for the claim) |
| 59 | [PMID 30886350](https://pubmed.ncbi.nlm.nih.gov/30886350/) Boolchandani 2019 | ok | kept (full text searched for the claim) |
| 59 | [PMID 40860446](https://pubmed.ncbi.nlm.nih.gov/40860446/) Xie 2025 | ok | kept (abstract) |
| 60 | [PMID 18832362](https://pubmed.ncbi.nlm.nih.gov/18832362/) Liu 2009 | ok | kept (abstract) |
| 60 | [PMID 22782487](https://pubmed.ncbi.nlm.nih.gov/22782487/) Zankari 2012 | ok | kept (abstract) |
| 60 | [PMID 36263822](https://pubmed.ncbi.nlm.nih.gov/36263822/) Alcock 2023 | ok | kept (abstract) |
| 60 | [PMID 24145532](https://pubmed.ncbi.nlm.nih.gov/24145532/) Gupta 2014 | ok | kept (abstract) |
| 60 | [PMID 27365186](https://pubmed.ncbi.nlm.nih.gov/27365186/) Clausen 2016 | ok | kept (abstract) |
| 60 | [PMID 30886350](https://pubmed.ncbi.nlm.nih.gov/30886350/) Boolchandani 2019 | ok | kept (full text searched for the claim) |
| 61 | [PMID 30886350](https://pubmed.ncbi.nlm.nih.gov/30886350/) Boolchandani 2019 | ok | kept (full text searched for the claim) |
| 61 | [PMID 22782487](https://pubmed.ncbi.nlm.nih.gov/22782487/) Zankari 2012 | ok | kept (abstract) |
| 61 | [PMID 29091202](https://pubmed.ncbi.nlm.nih.gov/29091202/) Zankari 2017 | ok | kept (abstract) |
| 61 | [PMID 36263822](https://pubmed.ncbi.nlm.nih.gov/36263822/) Alcock 2023 | ok | kept (abstract) |
| 61 | [PMID 31427293](https://pubmed.ncbi.nlm.nih.gov/31427293/) Feldgarden 2019 | ok | kept (abstract) |
| 61 | [PMID 29177089](https://pubmed.ncbi.nlm.nih.gov/29177089/) Hunt 2017 | ok | kept (abstract) |
| 61 | [PMID 24145532](https://pubmed.ncbi.nlm.nih.gov/24145532/) Gupta 2014 | ok | kept (abstract) |
| 62 | [PMID 25422674](https://pubmed.ncbi.nlm.nih.gov/25422674/) Inouye 2014 | ok | kept (abstract) |
| 62 | [PMID 26197475](https://pubmed.ncbi.nlm.nih.gov/26197475/) Rowe 2015 | ok | kept (abstract) |
| 62 | [PMID 26682918](https://pubmed.ncbi.nlm.nih.gov/26682918/) Kaminski 2015 | ok | kept (abstract) |
| 62 | [PMID 27303709](https://pubmed.ncbi.nlm.nih.gov/27303709/) de Man 2016 | ok | kept (abstract) |
| 62 | [PMID 29762644](https://pubmed.ncbi.nlm.nih.gov/29762644/) Rowe 2018 | ok | kept (abstract) |
| 62 | [PMID 29391044](https://pubmed.ncbi.nlm.nih.gov/29391044/) Arango-Argoty 2018 | ok | kept (abstract) |
| 62 | [PMID 36350631](https://pubmed.ncbi.nlm.nih.gov/36350631/) Olson 2023 | ok | kept (abstract) |
| 62 | [PMID 30886350](https://pubmed.ncbi.nlm.nih.gov/30886350/) Boolchandani 2019 | ok | kept (full text searched for the claim) |
| 65 | [PMID 3055168](https://pubmed.ncbi.nlm.nih.gov/3055168/) Abraham 1988 | ok | kept (title only: no abstract) |
| 65 | [PMID 5326330](https://pubmed.ncbi.nlm.nih.gov/5326330/) Datta 1965 | ok | kept (title only: no abstract) |
| 65 | [PMID 20065329](https://pubmed.ncbi.nlm.nih.gov/20065329/) Drawz 2010 | ok | kept (abstract) |
| 65 | [PMID 16223952](https://pubmed.ncbi.nlm.nih.gov/16223952/) Paterson 2005 | ok | kept (abstract) |
| 65 | [PMID 19770275](https://pubmed.ncbi.nlm.nih.gov/19770275/) Yong 2009 | ok | kept (abstract) |
| 65 | [PMID 17630334](https://pubmed.ncbi.nlm.nih.gov/17630334/) Queenan 2007 | ok | kept (abstract) |
| 66 | [PMID 16223952](https://pubmed.ncbi.nlm.nih.gov/16223952/) Paterson 2005 | ok | kept (abstract) |
| 66 | [PMID 19995920](https://pubmed.ncbi.nlm.nih.gov/19995920/) Bush 2010 | ok | kept (abstract) |
| 66 | [PMID 19698099](https://pubmed.ncbi.nlm.nih.gov/19698099/) Thai 2009 | ok | kept (abstract) |
| 66 | [PMID 20942904](https://pubmed.ncbi.nlm.nih.gov/20942904/) Thai 2010 | ok | kept (abstract) |
| 66 | [PMID 14693512](https://pubmed.ncbi.nlm.nih.gov/14693512/) Bonnet 2004 | ok | kept (title only: no abstract) |
| 67 | [PMID 16223952](https://pubmed.ncbi.nlm.nih.gov/16223952/) Paterson 2005 | ok | kept (abstract) |
| 67 | [PMID 12727914](https://pubmed.ncbi.nlm.nih.gov/12727914/) Lowy 2003 | ok | kept (full text searched for the claim) |
| 67 | [PMID 30068738](https://pubmed.ncbi.nlm.nih.gov/30068738/) Partridge 2018 | ok | kept (abstract) |
| 68 | [PMID 17630334](https://pubmed.ncbi.nlm.nih.gov/17630334/) Queenan 2007 | ok | kept (abstract) |
| 68 | [PMID 19995920](https://pubmed.ncbi.nlm.nih.gov/19995920/) Bush 2010 | ok | kept (abstract) |
| 68 | [PMID 19136439](https://pubmed.ncbi.nlm.nih.gov/19136439/) Jacoby 2009 | ok | kept (abstract) |
| 68 | [PMID 31722889](https://pubmed.ncbi.nlm.nih.gov/31722889/) Pitout 2019 | ok | kept (abstract) |
| 69 | [PMID 23969216](https://pubmed.ncbi.nlm.nih.gov/23969216/) Munoz-Price 2013 | ok | kept (abstract) |
| 69 | [PMID 22000347](https://pubmed.ncbi.nlm.nih.gov/22000347/) Nordmann 2011 | ok | kept (abstract) |
| 70 | [PMID 34129337](https://pubmed.ncbi.nlm.nih.gov/34129337/) Bahr 2021 | ok | kept (abstract) |
| 70 | [PMID 22000347](https://pubmed.ncbi.nlm.nih.gov/22000347/) Nordmann 2011 | ok | kept (abstract) |
| 70 | [PMID 17630334](https://pubmed.ncbi.nlm.nih.gov/17630334/) Queenan 2007 | ok | kept (abstract) |
| 71 | [PMID 28031204](https://pubmed.ncbi.nlm.nih.gov/28031204/) Mathers 2017 | ok | kept (abstract) |
| 72 | [PMID 31128287](https://pubmed.ncbi.nlm.nih.gov/31128287/) Kim 2020 | ok | kept (abstract) |
| 72 | [PMID 31374222](https://pubmed.ncbi.nlm.nih.gov/31374222/) Zhu 2019 | ok | kept (abstract) |
| 73 | [PMID 32122894](https://pubmed.ncbi.nlm.nih.gov/32122894/) Cui 2020 | ok | kept (abstract) |
| 73 | [PMID 31133751](https://pubmed.ncbi.nlm.nih.gov/31133751/) He 2019 | ok | kept (abstract) |
| 75 | [PMID 26579084](https://pubmed.ncbi.nlm.nih.gov/26579084/) Le 2015 | ok | kept (abstract) |
| 75 | [PMID 24336184](https://pubmed.ncbi.nlm.nih.gov/24336184/) Foster 2014 | ok | kept (abstract) |
| 76 | [PMID 20668911](https://pubmed.ncbi.nlm.nih.gov/20668911/) Malachowa 2010 | ok | kept (abstract) |
| 76 | [PMID 30068738](https://pubmed.ncbi.nlm.nih.gov/30068738/) Partridge 2018 | ok | kept (abstract) |
| 77 | [PMID 19680247](https://pubmed.ncbi.nlm.nih.gov/19680247/) Chambers 2009 | ok | kept (abstract) |
| 77 | [PMID 29849094](https://pubmed.ncbi.nlm.nih.gov/29849094/) Lee 2018 | ok | kept (abstract) |
| 78 | [PMID 9249217](https://pubmed.ncbi.nlm.nih.gov/9249217/) Hiramatsu 1997 | ok | kept (title only: no abstract) |
| 78 | [PMID 12139181](https://pubmed.ncbi.nlm.nih.gov/12139181/) Centers for Disease Control and Prevention (CDC) 2002 | ok | kept (abstract) |
| 78 | [PMID 12672861](https://pubmed.ncbi.nlm.nih.gov/12672861/) Chang 2003 | ok | kept (title only: no abstract) |
| 78 | [PMID 2968517](https://pubmed.ncbi.nlm.nih.gov/2968517/) Leclercq 1988 | ok | kept (title only: no abstract) |
| 78 | [PMID 29849094](https://pubmed.ncbi.nlm.nih.gov/29849094/) Lee 2018 | ok | kept (abstract) |
| 78 | [PMID 12727914](https://pubmed.ncbi.nlm.nih.gov/12727914/) Lowy 2003 | ok | kept (full text searched for the claim) |
| 78 | [PMID 19506057](https://pubmed.ncbi.nlm.nih.gov/19506057/) Périchon 2009 | ok | kept (abstract) |
| 79 | [PMID 29849094](https://pubmed.ncbi.nlm.nih.gov/29849094/) Lee 2018 | ok | kept (abstract) |
| 79 | [PMID 39299261](https://pubmed.ncbi.nlm.nih.gov/39299261/) GBD 2021 Antimicrobial Resistance Collaborators 2024 | ok | kept (full text searched for the claim) |
| 80 | [PMID 12727914](https://pubmed.ncbi.nlm.nih.gov/12727914/) Lowy 2003 | ok | kept (full text searched for the claim) |
| 80 | [PMID 29849094](https://pubmed.ncbi.nlm.nih.gov/29849094/) Lee 2018 | ok | kept (abstract) |
| 80 | [PMID 19506057](https://pubmed.ncbi.nlm.nih.gov/19506057/) Périchon 2009 | ok | kept (abstract) |
| 81 | [PMID 15811459](https://pubmed.ncbi.nlm.nih.gov/15811459/) Robinson 2005 Apr 2-8 | ok | kept (abstract) |
| 81 | [PMID 10698988](https://pubmed.ncbi.nlm.nih.gov/10698988/) Enright 2000 | ok | kept (abstract) |
| 82 | [PMID 19293374](https://pubmed.ncbi.nlm.nih.gov/19293374/) Li 2009 | ok | kept (abstract) |
| 82 | [PMID 14762000](https://pubmed.ncbi.nlm.nih.gov/14762000/) Robinson 2004 | ok | kept (abstract) |
| 82 | [PMID 10698988](https://pubmed.ncbi.nlm.nih.gov/10698988/) Enright 2000 | ok | kept (abstract) |
| 83 | [PMID 19721075](https://pubmed.ncbi.nlm.nih.gov/19721075/) International Working Group on the Classification of Staphylococcal Cassette Chromosome Elements (IWG-SCC) 2009 | ok | kept (title only: no abstract) |
| 83 | [PMID 41220211](https://pubmed.ncbi.nlm.nih.gov/41220211/) Muller 2025 | ok | kept (full text searched for the claim) |
| 83 | [PMID 42938712](https://pubmed.ncbi.nlm.nih.gov/42938712/) Nakaminami 2026 | ok | kept (full text searched for the claim) |
| 84 | [PMID 19506057](https://pubmed.ncbi.nlm.nih.gov/19506057/) Périchon 2009 | ok | kept (abstract) |
| 84 | [PMID 14645850](https://pubmed.ncbi.nlm.nih.gov/14645850/) Weigel 2003 | ok | kept (abstract) |
| 85 | [WHO AMR fact sheet](https://www.who.int/news-room/fact-sheets/detail/antimicrobial-resistance) | ok | kept (page opened) |
| 85 | [WHO Global action plan (2015)](https://www.who.int/publications/i/item/9789241509763) | ok | kept; supports the five strategies (2015 edition; the 2026-2036 plan is confirmed by the WHO fact sheet) |
| 86 | [PMID 28807909](https://pubmed.ncbi.nlm.nih.gov/28807909/) Schooley 2017 | ok | kept (abstract) |
| 86 | [PMID 25282355](https://pubmed.ncbi.nlm.nih.gov/25282355/) Bikard 2014 | ok | kept (abstract) |
| 86 | [PMID 32084340](https://pubmed.ncbi.nlm.nih.gov/32084340/) Stokes 2020 | ok | kept (abstract) |
| 86 | [PMID 26795692](https://pubmed.ncbi.nlm.nih.gov/26795692/) Czaplewski 2016 | ok | kept (abstract) |

## data/review/scores.json (L1 entries)

| Question | Link | Verdict | Note |
|---|---|---|---|
| L1-m002 | [PMC84917](https://pmc.ncbi.nlm.nih.gov/articles/PMC84917) | ok | page opened |
| L1-m002 | [PMID 17716294](https://pubmed.ncbi.nlm.nih.gov/17716294/) | ok | abstract |
| L1-m012 | [PMC6148190](https://pmc.ncbi.nlm.nih.gov/articles/PMC6148190) | ok | URL shows a bot check; same paper read through PubMed 30068738 |
| L1-m012 | [PMC10612262](https://pmc.ncbi.nlm.nih.gov/articles/PMC10612262) | weak | a single K. pneumoniae study; does not state the limitation directly |
| L1-m020 | [PMC84917](https://pmc.ncbi.nlm.nih.gov/articles/PMC84917) | weak | no direct ERIC vs RAPD reproducibility comparison |
| L1-m020 | [PMC262489](https://pmc.ncbi.nlm.nih.gov/articles/PMC262489) | weak | shows ERIC-PCR run-to-run variation; no RAPD comparison |
| L1-m030 | [PMID 16602980](https://pubmed.ncbi.nlm.nih.gov/16602980/) | ok | abstract |
| L1-m030 | [CDC PulseNet transition](https://archive.cdc.gov/www_cdc_gov/amd/whats-new/pulsenet-transition.html) | ok | page opened |
| L1-m041 | [PMC3410874](https://pmc.ncbi.nlm.nih.gov/articles/PMC3410874) | ok | page opened |
| L1-m041 | [PMC4156311](https://pmc.ncbi.nlm.nih.gov/articles/PMC4156311) | ok | page opened |
| L1-m052 | [PMC5899442](https://pmc.ncbi.nlm.nih.gov/articles/PMC5899442) | ok | URL shows a bot check; abstract read through PubMed 29581252 |
| L1-m052 | [PMC8654683](https://pmc.ncbi.nlm.nih.gov/articles/PMC8654683) | ok | page opened; covers 2000-2018, corroborates the rise |
| L1-m055 | [WHO AMR fact sheet](https://www.who.int/news-room/fact-sheets/detail/antimicrobial-resistance) | wrong | current page gives 2021 figures only, not 1.27 million for 2019; PMID 35065702 supports the answer. scores.json not edited |
| L1-m055 | [healthdata.org node 9469](https://healthdata.org/node/9469) | not checkable | HTTP 403 |
| L1-m059 | [MSD Manual](https://www.msdmanuals.com/professional/infectious-diseases/bacteria-and-antibacterial-drugs/trimethoprim-and-sulfamethoxazole) | ok | redirects to new path; page opened |
| L1-m059 | [UMN handbook](https://open.lib.umn.edu/swinedrugs/chapter/sulfonamides-and-trimethoprim) | ok | page opened |
| L1-m076 | [ASM Microbiol Spectr](https://journals.asm.org/doi/10.1128/microbiolspec.mdna3-0034-2014) | not checkable | HTTP 403; PubMed 26104718 abstract covers transposition mechanisms but not this contrast |
| L1-m076 | [OSTI 1718960](https://www.osti.gov/pages/servlets/purl/1718960) | ok | PDF opened |
| L1-m084 | [PMC6525649](https://pmc.ncbi.nlm.nih.gov/articles/PMC6525649) | ok | page opened |
| L1-m084 | [PMC7881036](https://pmc.ncbi.nlm.nih.gov/articles/PMC7881036) | ok | page opened |
| L1-m096 | PMID 16223952 | ok | abstract |
| L1-m121 | [PMC8615237](https://pmc.ncbi.nlm.nih.gov/articles/PMC8615237) | ok | page opened |
| L1-m121 | [CARD ARO:3000347](https://card.mcmaster.ca/ARO:3000347) | ok | ErmA entry: 23S rRNA methyltransferase |
| L1-m134 | [doi 10.1038/nbt.3043](https://doi.org/10.1038/nbt.3043) | ok | page opened |
| L1-m134 | [nrmicro3381](https://www.nature.com/articles/nrmicro3381) | ok | page opened |

## data/verify/lec1a.md and lec1b.md

| File | Link | Verdict | Note |
|---|---|---|---|
| lec1a | [doi 10.3390/antibiotics12101551](https://doi.org/10.3390/antibiotics12101551) | ok | states the Tenover cut-offs |
| lec1a | [doi 10.1371/journal.pone.0143081](https://doi.org/10.1371/journal.pone.0143081) | ok | measles study, matches the slide 34 note |
| lec1a | [doi 10.1007/s10096-026-05457-w](https://doi.org/10.1007/s10096-026-05457-w) | not checkable | publisher bot check; PubMed 41862732 exists but its abstract does not quote the cut-offs |

PMIDs named in the two logs are among the refs above. data/verify/bank_L1.md and podcast_L1.md were not checked.
