# -*- coding: utf-8 -*-
"""Selected pages of the three slide files of course Parts I, III and IV (36 of 92 pages; titles are our own words).
Images live in site/assets/images/lecture2/<deck>/{full,thumb}/pNN.jpg. Run  python3 lecture2.py <folder with the three PDFs>  to (re)make them."""
import os, sys, subprocess, tempfile

DECKS = {  # key: (full source line, short label, PDF name)
    'rsi': ('Introduction to remote sensing: principles and applications (H. Loisel)', 'RS intro', 'RSintro.pdf'),
    'iop': ('Link between IOPs and AOPs (course slides)', 'IOP–AOP', 'IOPvsAOP-UBATUBA.pdf'),
    'bio': ('Bio-optical models (course slides)', 'Bio-optical', 'Bioopticalmodels.pdf'),
}
P = [  # (deck, page, module id, title)
    ('rsi', 2, 'rs1', 'Geometry of observation'), ('rsi', 4, 'rs1', 'Bidirectional reflectance: polar diagrams'), ('rsi', 8, 'rs1', 'Sunlight through the atmosphere'),
    ('rsi', 11, 'rs2', "Kepler's laws"), ('rsi', 13, 'rs2', 'Names of satellite orbits'), ('rsi', 14, 'rs2', 'Classification of sensors'), ('rsi', 16, 'rs2', 'Whiskbroom and pushbroom scanners'), ('rsi', 18, 'rs2', 'Resolution trade-offs'),
    ('rsi', 21, 'rs3', 'Contributions to the top-of-atmosphere signal'), ('rsi', 24, 'rs3', 'Strategy of an empirical algorithm'), ('rsi', 25, 'rs3', 'First product: chlorophyll'), ('rsi', 27, 'rs3', 'Correlations between ocean-colour variables'), ('rsi', 31, 'rs3', 'Phytoplankton groups: PHYSAT'),
    ('rsi', 36, 'rs4', 'POLDER multi-angle viewing'), ('rsi', 37, 'rs4', 'Cloud phase from polarisation'), ('rsi', 40, 'rs4', 'Degree of polarisation of marine particles'), ('rsi', 44, 'rs4', 'Radar altimetry'), ('rsi', 47, 'rs4', 'The geoid'),
    ('iop', 3, 'lt1', 'Water transparency: clear and turbid'), ('iop', 6, 'lt1', 'Ocean colour radiometry'), ('iop', 11, 'lt1', 'The grand scheme: IOPs, light, AOPs'), ('iop', 12, 'lt1', 'Definition of apparent optical properties'), ('iop', 13, 'lt1', 'AOPs vary with depth'), ('iop', 14, 'lt1', 'The diffuse attenuation coefficient'),
    ('iop', 16, 'lt2', 'Reflectance ratios and the surface'), ('iop', 19, 'lt2', 'Reflectance spectra and the IOP formula'), ('iop', 20, 'lt2', 'Forward and inverse models'), ('iop', 22, 'lt2', 'Synthetic database: chlorophyll and K_d relations'),
    ('bio', 4, 'bo1', 'Families of bio-optical algorithms'), ('bio', 7, 'bo1', 'Semi-analytical models: QAA and GIOP'), ('bio', 11, 'bo1', 'Hinge point and OC4'), ('bio', 12, 'bo1', 'Which band is the maximum in OC4'),
    ('bio', 5, 'bo2', 'Development and validation of an algorithm'), ('bio', 14, 'bo2', 'End-to-end validation'), ('bio', 15, 'bo2', 'Bands of the ocean-colour sensors'), ('bio', 17, 'bo2', 'SeaBASS matchup search and flags'),
]
MODPAGES = {}
for d, p, m, t in P: MODPAGES.setdefault(m, []).append((d, p, t))
PAGE_TITLE = {(d, p): t for d, p, m, t in P}


def LS2(deck, n, h=470, cap=None):
    """Slide image for a 1280x720 deck."""
    assert (deck, n) in PAGE_TITLE, (deck, n)
    return (f'<figure class="fig ctr"><img src="../assets/images/lecture2/{deck}/full/p{n:02d}.jpg" alt="" style="width:100%;height:auto;max-height:{h}px;object-fit:contain">'
            f'<div class="cap">{cap or DECKS[deck][1] + " page " + str(n)}</div></figure>')


def make_images(pdf_dir, site):
    from PIL import Image
    done = 0
    for deck, page, mid, title in P:
        full = os.path.join(site, 'assets', 'images', 'lecture2', deck, 'full'); thumb = os.path.join(site, 'assets', 'images', 'lecture2', deck, 'thumb')
        os.makedirs(full, exist_ok=True); os.makedirs(thumb, exist_ok=True)
        with tempfile.TemporaryDirectory() as t:
            subprocess.run(['pdftoppm', '-r', '100', '-png', '-f', str(page), '-l', str(page), os.path.join(pdf_dir, DECKS[deck][2]), os.path.join(t, 's')], check=True)
            im = Image.open(os.path.join(t, os.listdir(t)[0])).convert('RGB')
        w = 1000; big = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
        big.save(os.path.join(full, f'p{page:02d}.jpg'), quality=76, optimize=True)
        big.resize((360, round(big.height * 360 / w)), Image.LANCZOS).save(os.path.join(thumb, f'p{page:02d}.jpg'), quality=76, optimize=True)
        done += 1
    return done


if __name__ == '__main__':
    here = os.path.dirname(os.path.abspath(__file__))
    print(make_images(sys.argv[1], os.path.join(here, '..', 'site')), 'slide images written')
