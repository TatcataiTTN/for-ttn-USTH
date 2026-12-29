# -*- coding: utf-8 -*-
"""Technology check: questions on instruments, missions, networks and models of the course
(sources: the RSA lecture-walkthrough pages and their underlying OCR/slide images).
Each item: (session id the question follows, question, correct option, [three wrong options], explanation).
build_site.py shuffles the position of the correct option with a fixed seed and audits the length bias.
Merged from the six per-part files written separately for parts 1-6 (podcast-build/tech_questions_partNN.py),
kept as the historical per-part source; this file is what build_site.py actually imports."""
from tech_questions_part01 import TECH_01
from tech_questions_part02 import TECH_02
from tech_questions_part03 import TECH_03
from tech_questions_part04 import TECH_04
from tech_questions_part05 import TECH_05
from tech_questions_part06 import TECH_06

TECH = TECH_01 + TECH_02 + TECH_03 + TECH_04 + TECH_05 + TECH_06
