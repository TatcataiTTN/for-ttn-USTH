# Ocean Optics — self-study and exam practice (USTH)

Static site (no backend), arranged as a course in five parts: I observing the ocean from space (RS1–RS4), II inherent optical properties (modules A–F), III light field and reflectance (L1, L2, G), IV bio-optical algorithms and validation (BO1, BO2), V measuring at sea and new platforms (V, H). Unofficial student material.

Sources: the course lectures *Introduction to remote sensing* and *Marine Optics* (H. Loisel), the course slides *Link between IOPs and AOPs* and *Bio-optical models*, the film *The Science of Ocean Colour* (R. Doerffer, 2011; summarised, not reproduced), O'Reilly and Werdell (2019) for the OC4 coefficients, and the Ocean Optics Web Book (CC BY 2.0, https://oceanopticsbook.info/). The lecture walkthrough shows every slide page by page as study material, each with its credit; the slides remain the property of their authors.

* `index.html`, `lessons/`, `slides/`, `calculators.html`, `exam.html`, `reference.html`, `lecture-slides.html`, `resources.html` — the site.
* `data/verified.json`, `data/verified_course2.json` — computed numbers shown on the site, each from two independent methods (`build/verify_numbers.py`, `build/verify_course2.py`); `notebooks/verify_numbers.ipynb` re-checks key values with independent code.
* `build/` — generators (`build_all.py` builds everything; `check_deck.py` checks every slide in Chrome); `tests/` — `test_calc.js` (browser calculators vs Python) and `browser_test.py` (whole site, Selenium).
* `notes/figures_notes.md`, `notes/formulas_from_slides.md` — what is actually on each lecture slide (read from page images); `textbook/` — licence notes, map lecture → textbook pages, extracted text (no images copied).

Interactive equations: `build/eqs.py` (symbol data: meaning, unit, implication, numbers with sources) → `_shared/eq.js` + KaTeX (loaded from cdnjs; without internet the equations show as plain text). `tests/eq_test.py` clicks every symbol on every lesson page and slide.


Limits: no sample exam from the lecturer was available; levels A/B/C and "coverage" refer to papers written for this site. Module G is textbook-only. Film summaries come from an automatic transcription. See `resources.html`.
