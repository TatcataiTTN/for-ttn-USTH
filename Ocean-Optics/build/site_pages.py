# -*- coding: utf-8 -*-
"""Site-level pages for Ocean Optics: home, calculators, mock exams, formulas, lecture slides, sources and limits."""
import random, json, os
from lib import *
import papers as PP
import core_map as CM
LENRANK = {}

def inp(i, label, v, step='any', w=None):
    st = f' style="width:{w}px"' if w else ''
    return f'<label>{label}<input id="{i}" type="number" step="{step}" value="{v}"{st}></label>'

def calculators_page():
    def box(cid, title, intro, inputs, out, cv=False, eqname=None):
        c = f'<canvas id="{out[:2]}_cv" width="760" height="300"></canvas>' if cv else ''
        e = EQ(eqname) if eqname else ''
        return f'<section class="calc" id="{cid}"><h2>{title}</h2><p>{intro}</p>{e}<div>{inputs}</div><div class="res" id="{out}"></div>{c}</section>'
    sel = '<label>Formula<select id="vw_f"><option value="morel">Morel 1974 (slide 20)</option><option value="buiteveld">Buiteveld 1994 (slide 23)</option></select></label>'
    body = ('<p class="crumbs"><a href="index.html">Home</a> › Calculators</p><h1>Practice calculators</h1>'
            '<p class="lead">Ten tools that run in your browser (no server). Each one shows its formula large: click a symbol to see its meaning, unit and the numbers that go into it, then type your own numbers below. Results are tested against Python — see <code>tests/test_calc.js</code> and <code>data/verified.json</code>.</p>') + \
        box('beer', '1 · Beer–Lambert and attenuation (modules A, E)', 'Slide 5 without gain terms. Defaults: c = 1 m⁻¹, L = 0.25 m (illustrative path).', inp('be_c', 'c (m⁻¹)', 1) + inp('be_L', 'Path L (m)', 0.25) + inp('be_T', 'Measured T (for reverse)', 0.9), 'be_out', True, 'beer') + \
        box('vsfw', '2 · Pure-water VSF and b<sub>w</sub> (module B)', 'Slides 20 and 23; b<sub>w</sub> by the closed form.', inp('vw_l', 'λ (nm)', 500) + inp('vw_s', 'Salinity S', 37) + sel, 'vw_out', True, 'vsf_morel') + \
        box('expabs', '3 · CDOM / NAP exponential absorption (module C)', 'CDOM S′ ≈ 0.014, NAP S ≈ 0.011 nm⁻¹ (slides 35, 41).', inp('ea_a', 'a(λ₀) (m⁻¹)', 0.3) + inp('ea_l0', 'λ₀ (nm)', 412) + inp('ea_s', 'S (nm⁻¹)', 0.014) + inp('ea_l', 'λ (nm)', 443), 'ea_out', True, 'expabs') + \
        box('package', '4 · Package effect Q*<sub>a</sub> (module C)', 'Sphere form of Morel &amp; Bricaud (1981); ρ is an illustrative parameter. Concept: slide 33.', inp('pk_r', 'ρ', 1), 'pk_out', False, 'package') + \
        box('bplaw', '5 · Particle scattering power law (module D)', 'Slide 49. Try n = 0, −1, −3.', inp('bl_b', 'b<sub>p</sub>(550) (m⁻¹)', 1) + inp('bl_n', 'n', -1) + inp('bl_l', 'λ (nm)', 440), 'bl_out', True, 'powerlaw') + \
        box('sumns', '6 · IOP = Σ N·Q·S (module F)', 'One particle population (slide 63).', inp('sn_r', 'Radius r (µm)', 5) + inp('sn_n', 'N/V (m⁻³)', '1e7') + inp('sn_q', 'Q', 2), 'sn_out', False, 'iop_sum') + \
        box('bpchl', '7 · b<sub>p</sub> from Chl (module F)', 'Case-1 regression (slide 65).', inp('bc_chl', 'Chl (mg m⁻³)', 1), 'bc_out', False, 'bp_chl') + \
        box('euphotic', '8 · Euphotic and Secchi depth (module G, textbook)', 'Textbook: K functions; The Secchi Disk.', inp('eu_k', 'K<sub>d</sub> (m⁻¹)', 0.1) + inp('eu_c', 'c (m⁻¹)', 0.2) + inp('eu_g', 'Γ', 8), 'eu_out', False, 'kd') + \
        box('pocspm', '9 · POC/SPM from particle absorption ratio (module F)', 'Wozniak et al. 2010 regression (slide 74).', inp('pm_r', 'R', 1), 'pm_out', False, 'poc_spm') + \
        box('mixing', '10 · CDOM–salinity conservative mixing (module F)', 'Idea of slide 77; illustrative end members.', inp('mx_s', 'Salinity S', 18) + inp('mx_f', 'a<sub>fresh</sub>(355) (m⁻¹)', 10) + inp('mx_o', 'a<sub>ocean</sub>(355) (m⁻¹)', 0.1), 'mx_out', False, 'mixing')
    write('calculators.html', page('Calculators', body, 0, desc='Ocean Optics calculators that run in the browser', scripts=['theme.js', 'calc.js']))

def exam_sets(all_items, nsets=12, per=15):
    rng = random.Random(2026)
    by = {}
    for it in all_items: by.setdefault(it['mod'], []).append(it)
    for k in by: rng.shuffle(by[k])
    sets = []; ptr = {k: 0 for k in by}; mods = sorted(by)
    for s in range(nsets):
        pick = []; order = mods[s % len(mods):] + mods[:s % len(mods)]
        while len(pick) < per:
            progressed = False
            for m in order:
                if len(pick) >= per: break
                if ptr[m] < len(by[m]): pick.append(by[m][ptr[m]]); ptr[m] += 1; progressed = True
            if not progressed:       # banks exhausted: wrap around so every set has 15 questions
                ptr = {k: 0 for k in by}
        rng.shuffle(pick)
        sets.append([dict(q=p['q'], opts=p['opts'], correct=p['correct'], explain=p['explain'], tier=p['tier'], src=f"{p['mod'].upper()} · {p['src']}") for p in pick])
    return sets

def _paper_html(pp):
    ids = {m[0]: m[1] for m in MODULES}
    qs = ''
    Q = pp['Q']; tot = sum(q['pts'] for q in Q)
    for q in Q:
        parts = ''.join(f'<p>{t}<span class="core" title="A = answerable from the Big 12; B = Big 12 frame + module facts; C = module-specific"> <b class="lv {l}">{l}</b> {" ".join(i)}</span></p>' for t, l, i in q['parts'])
        key = ''.join(f'<p>{k}</p>' for k in q['key'])
        qs += (f'<div class="qitem mock" data-q="{q["n"]}"><b>Question {q["n"]} ({q["pts"]:g} pts)</b> — <a href="lessons/{ids[q["ref"]]}/index.html">review {label(q["ref"])}</a>{parts}'
               f'<details class="ans"><summary>Show suggested answer key</summary><div class="keyans">{key}</div></details>'
               f'<label class="selfgrade">Self-grade (0–{q["pts"]:g}): <input type="number" min="0" max="{q["pts"]:g}" step="0.25" class="sg" data-q="{q["n"]}" value=""></label></div>')
    st = CM.stats([(f'{pp["id"]}Q{q["n"]}', 'x', x[1], x[2]) for q in Q for x in q['parts']])
    cov = (f'<p class="note"><b>Big-12 coverage of this paper</b> (own assessment of {st["n"]} parts): {st["A"]} answerable from the Big 12 alone (A), {st["B"]} need Big 12 + module facts (B), {st["C"]} module-specific (C) → frame of <b>{st["skeleton"]*100:.0f}%</b>, full answer of <b>{st["full"]*100:.0f}%</b> of the parts. These papers were written by me; they are not the lecturer’s exam.</p>')
    instr = '<ul><li>Answer in English, define symbols and units.</li><li>Give formulas, orders of magnitude and one-line justifications.</li><li>Numerical keys come from Python (data/verified.json).</li></ul>'
    return (f'<section class="paper" id="{pp["id"].lower()}" data-key="mock:{pp["id"].lower()}" data-seconds="{pp["minutes"]*60}">'
            f'<h2>{pp["title"]}</h2><p>{pp["intro"]}</p><div class="callout"><b class="t">Instructions</b>{instr}<p>{pp["minutes"]} minutes, closed book, calculator allowed. Tags: level A/B/C and the Big-12 items each part relies on.</p></div>{cov}'
            f'<div class="sim"><div class="simh">Clock and total score</div><span class="quiz-score mk_timer">Time: {pp["minutes"]}:00</span> <button class="btn mk_start">Start</button> <button class="btn alt mk_stop">Stop</button> <button class="btn alt mk_reset">Reset</button> '
            f'<span class="quiz-score mk_total" data-max="{tot:g}" style="margin-left:14px">Total: 0/{tot:g}</span></div>{qs}</section>')

def exam_page(all_items):
    sets = exam_sets(all_items, nsets=12)
    data = json.dumps(dict(sets=sets), ensure_ascii=False).replace('</', '<\\/')
    allp = PP.all_parts(); st = CM.stats(allp)
    chips = ''.join(f'<a href="#{pp["id"].lower()}">{pp["title"].split(" — ")[0]} · {pp["title"].split(" — ")[1].split(" (")[0]}</a>' for pp in PP.PAPERS) + '<a href="#mcq">MCQ practice</a>'
    papers = ''.join(_paper_html(pp) for pp in PP.PAPERS)
    body = f'''<p class="crumbs"><a href="index.html">Home</a> › Mock exams</p><h1>Mock exams</h1>
<p class="lead">{len(PP.PAPERS)} written papers ({len(PP.PAPERS)*4} questions, {st["n"]} parts) and twelve multiple-choice practice exams (15 questions, 30 minutes). <b>No exam from the lecturer was available</b>: everything here was written for this site from the course slides, the film and the textbook. Papers 1–5 cover the inherent optical properties; papers 6 and 7 cover remote sensing, the light field and the algorithms.</p>
<div class="callout good"><b class="t">New: sample exams A and B</b>Two full 90-minute papers (10 multiple-choice, 4 short answers, 3 numerical problems, a graph-reading and a synthesis question) with answer keys, each part tagged by source priority: slides first, textbook second, generated last. <a class="btn" href="sample-exams.html">Open the sample exams</a></div><div class="paperhd">{chips}</div>
<div class="callout"><b class="t">How good is the Big 12 as a shortcut? (honest numbers)</b><p>Across the {st["n"]} parts of the five papers: <b>{st["A"]}</b> answerable from the Big 12 alone, <b>{st["B"]}</b> need the Big 12 plus module facts, <b>{st["C"]}</b> are module-specific. The Big 12 gives the frame of <b>{st["skeleton"]*100:.0f}%</b> of the parts. This is my own assessment of my own papers; it says nothing certain about the real exam.</p></div>
{papers}
<h2 id="mcq">Multiple-choice practice (15 questions, 30 minutes)</h2>
<p>Twelve sets, each mixing 15 questions from many of the {len(MODULES)} question banks. Submit to see your score and an explanation for every question.</p><div id="exam"></div>
<script id="exam-data" type="application/json">{data}</script>'''
    write('exam.html', page('Mock exams', body, 0, desc='Five written mock papers and twelve multiple-choice practice exams', scripts=['theme.js', 'exam.js', 'mock.js', 'gate.js']))

def reference_page():
    # (title, equation, source label, slide, module)
    R = [
     ('Radiative transfer equation', 'rte', 'Lecture', '5', 'ma'),
     ('Definitions of a and β', 'iop_def', 'Lecture', '17', 'ma'),
     ('b, b_f, b_b and c from β', 'iop_b', 'Lecture', '18', 'ma'),
     ('Additivity of IOPs', 'additivity', 'Lecture', '19', 'ma'),
     ('Beer–Lambert', 'beer', 'Lecture + Home-made check', '5, 60', 'me'),
     ('Pure-water VSF — Morel 1974', 'vsf_morel', 'Lecture', '20', 'mb'),
     ('Pure-water VSF — Buiteveld 1994', 'vsf_buit', 'Lecture', '23', 'mb'),
     ('b_w and b_bw from the VSF', 'bw_closed', 'Home-made check', '—', 'mb'),
     ('Einstein–Smoluchowski scattering', 'es', 'Textbook: Physics of Scattering', '—', 'mb'),
     ('Absorption from the imaginary index', 'a_water', 'Textbook: Water', '—', 'mb'),
     ('Package effect', 'package', 'Lecture; Home-made check (sphere form)', '33', 'mc'),
     ('Exponential absorption: CDOM and NAP', 'expabs', 'Lecture; Textbook: CDOM', '35, 41', 'mc'),
     ('CDOM as a power law', 'cdom_twar', 'Lecture', '41', 'mc'),
     ('Mineral absorption versus iron', 'nap_fe', 'Lecture', '38', 'mc'),
     ('Particle scattering: power law and size distribution', 'powerlaw', 'Lecture; Mie check', '49, 68', 'md'),
     ('Junge distribution: lecture vs textbook', 'junge_tb', 'Lecture; Textbook: Particle Size Distributions', '68', 'md'),
     ('Effect of absorption on b_p', 'bp_abs', 'Lecture', '53', 'md'),
     ('Phase-function ratio at 140°', 'phase_ratio', 'Lecture', '48', 'md'),
     ('Backscattering sensor at 117°', 'bb117', 'Lecture', '62', 'me'),
     ('From particles to IOPs', 'iop_sum', 'Lecture', '63', 'mf'),
     ('Particle scattering from Chl', 'bp_chl', 'Lecture', '65', 'mf'),
     ('POC/SPM from absorption ratio', 'poc_spm', 'Lecture', '74', 'mf'),
     ('CDOM and salinity mixing', 'mixing', 'Lecture idea; illustrative numbers', '77', 'mf'),
     ('Spectral laws of the lecture', 'spectral', 'Lecture', '20, 35, 41, 49', 'mb'),
     ('Diffuse attenuation, euphotic and Secchi depth', 'kd', 'Textbook', '—', 'mg'),
     ('Reflectances', 'refl', 'Textbook', '—', 'mg'),
     ('Reflectance from IOPs (classical)', 'gordon', 'Classical result, not on the crawled pages', '—', 'mg'),
     ('Emittance and irradiance', 'rad_def', 'RS intro', 'p. 3', 'rs1'), ('Remote-sensing reflectance', 'rrs_def', 'RS intro; IOP–AOP', 'p. 3, 16', 'rs1'), ("Planck's law", 'planck', 'RS intro', 'p. 7', 'rs1'), ('Stefan–Boltzmann and Wien', 'stefan_wien', 'RS intro', 'p. 7', 'rs1'),
     ("Kepler's third law", 'kepler3', 'RS intro', 'p. 11', 'rs2'), ('Ground resolution', 'gsd', 'RS intro', 'p. 17', 'rs2'), ('Top-of-atmosphere signal', 'atm', 'RS intro', 'p. 21', 'rs3'),
     ("Malus's law", 'malus', 'Standard physics', 'p. 35', 'rs4'), ('Altimetry geometry', 'ssh', 'RS intro figure', 'p. 44', 'rs4'), ('Radar wavelength', 'radar_wl', 'RS intro', 'p. 45', 'rs4'), ('Geostrophic current', 'geostro', 'Standard physics', 'p. 49', 'rs4'),
     ('Scalar and plane irradiance', 'irr3', 'IOP–AOP slides', 'p. 9', 'lt1'), ('Average cosines', 'avgcos', 'IOP–AOP slides', 'p. 11–12', 'lt1'), ('Diffuse attenuation coefficient', 'kd_def', 'IOP–AOP slides', 'p. 14', 'lt1'), ('K_d: Sathyendranath and Platt', 'kd_sp', 'IOP–AOP slides', 'p. 14', 'lt1'), ('K_d: Lee et al. 2005', 'kd_lee', 'IOP–AOP slides', 'p. 14', 'lt1'),
     ('Crossing the sea surface', 'rrs_surf', 'IOP–AOP slides', 'p. 16', 'lt2'), ('Reflectance, compact form', 'rrs_g', 'IOP–AOP slides', 'p. 18', 'lt2'), ('Reflectance, all constituents', 'rrs_full', 'IOP–AOP slides', 'p. 19', 'lt2'),
     ('OC4 maximum band ratio', 'oc4', "O'Reilly and Werdell 2019", 'Table 6', 'bo1'), ('K_d(490) from a band ratio', 'kd490', 'Bio-optical slides', 'p. 6', 'bo1'), ('Semi-analytical building blocks', 'giop', 'Bio-optical slides', 'p. 7', 'bo1'),
     ('Log error', 'rmslog', 'Bio-optical slides', 'p. 14', 'bo2'), ('Water indices', 'ndwi', 'Bio-optical slides', 'p. 18', 'bo2'), ('Fresnel reflection', 'fresnel', 'Standard physics; film part 2', '—', 'vf'),
    ]
    ids = {m[0]: m[1] for m in MODULES}
    nav = ''.join(f'<a href="#f-{e}">{t}</a>' for t, e, *_ in R)
    blocks = ''
    for t, e, src, sl, m in R:
        blocks += (f'<div class="refhead" id="f-{e}"><h2>{t}</h2><span class="tag">{src}</span><span class="tag">{sl if sl.startswith(("p.", "Table")) else "slide " + sl}</span><a class="tag" href="lessons/{ids[m]}/index.html">{label(m)}</a></div>' + EQ(e))
    gl = [('IOP', 'Inherent optical property (a, b, β, c, b_b)'), ('AOP', 'Apparent optical property (K_d, R, R_rs)'), ('VSF', 'Volume scattering function β(ψ,λ)'), ('CDOM', 'Coloured dissolved organic matter (yellow substance)'),
          ('NAP', 'Non-algal particles (detritus, minerals)'), ('POC', 'Particulate organic carbon'), ('SPM', 'Suspended particulate matter'), ('DOC', 'Dissolved organic carbon'), ('PSD', 'Particle size distribution'),
          ('BGC-Argo', 'Biogeochemical Argo floats'), ('OWC', 'Optical water class'), ('Chl', 'Chlorophyll a concentration (mg m⁻³)'), ('OCR', 'Ocean colour radiometry'), ('TOA', 'Top of the atmosphere'), ('BRDF', 'Bidirectional reflectance distribution function'),
          ('IFOV', 'Instantaneous field of view'), ('SSH', 'Sea surface height'), ('MBR', 'Maximum band ratio'), ('OC4', 'Ocean chlorophyll algorithm with four bands'), ('QAA', 'Quasi-analytical algorithm'), ('GIOP', 'Generalised inherent optical property inversion'),
          ('CDM', 'Coloured detrital matter'), ('SST', 'Sea surface temperature'), ('NIR', 'Near infrared'), ('SWIR', 'Short-wave infrared')]
    g = ''.join(f'<tr><td><b>{a}</b></td><td>{b}</td></tr>' for a, b in gl)
    body = f'''<p class="crumbs"><a href="index.html">Home</a> › Formulas</p><h1>Formulas</h1>
<p class="lead">{len(R)} formulas, each shown large. <b>Click any coloured symbol</b>: it pops up in a frame, an arrow points to it from a note, and its meaning, unit, implication and the numbers assigned to it appear. Every block carries its source: <b>Lecture</b> (slide number), <b>Textbook</b> (oceanopticsbook.info, CC BY 2.0) or <b>Home-made check</b> (Python).</p>
<div class="refnav">{nav}</div>{blocks}
<h2>Acronyms</h2><table class="lg"><tr><th>Term</th><th>Meaning</th></tr>{g}</table>'''
    write('reference.html', page('Formulas', body, 0, desc='Formulas with symbol-by-symbol explanations', scripts=['theme.js']))

def resources_page():
    d = VERIFIED
    N2 = len(json.load(open(os.path.join(ROOT, 'data', 'verified_course2.json')))['checks'])
    PRACT = "" if PUBLIC else (
        "<h2>Practical Session 1 (Excel model)</h2><ul>\n<li><b>Source:</b> the handout <i>Ocean Color exercises: what drives the R<sub>rs</sub> variability?</i>, its Annex A and the workbook <code>MORS-OCMODEL-v2_TD.xls</code> (README: version 2.1, 12 Feb 2007, K. Ruddick, MUMM/RBINS, HYPERTEACH project, ECOMAMA). Those files are <b>not republished</b> here.</li>\n<li>The web simulator is our own re-implementation of the model written from Annex A and the workbook formulas; it uses the workbook's tabulated a<sub>w</sub> (Buiteveld et al. 1994) and A, B (Bricaud et al. 1995) values. It reproduces the workbook's CALCULATIONS sheet and the four sample spectra to 10⁻¹⁴ (Python) and the JavaScript version to 10⁻⁹ (<code>tests/test_hyperteach.js</code>). The model's README says it must not be used to retrieve constituents from real data.</li>\n<li>Part 2 numbers (sensitivity, multispectral and S<sub>CDOM</sub> experiments) are <b>our own Monte-Carlo computations</b> (2 % and 5 % multiplicative noise), not results given by the handout. The sample answers (counters) are those stored in the workbook (SampleRRS!B3:F5) and were also found independently by an exhaustive search of the slider grid.</li></ul>\n")
    body = f'''<p class="crumbs"><a href="index.html">Home</a> › Sources and limits</p><h1>Sources, checks and limits</h1>
<h2>Sources</h2><ul>
<li><b>Lecture:</b> <i>Marine Optics</i>, Hubert Loisel, Laboratoire d’Océanologie et de Géosciences (LOG), file “Optique-marine-English-UBATUBA”, 120 slides. The <a href="lecture-slides.html">lecture walkthrough</a> shows every page of the deck as study material, each with the credit “Lecture slide N” to the lecturer; each slide also credits its original authors (Bricaud, Babin, Snyder, Boss, Claustre…). The slides remain the property of their authors.</li>
<li><b>Lecture:</b> <i>Introduction to remote sensing: principles and applications</i> (file author: Loisel), 50 pages: modules RS1–RS4.</li>
<li><b>Slides:</b> <i>Link between IOPs and AOPs</i>, 24 slides (modules L1, L2), and <i>Bio-optical models</i>, 18 slides (modules BO1, BO2; the file metadata lists Vincent Vantrepotte as author). Every page is shown in the lecture walkthrough as study material, with credit; the slides remain the property of their authors.</li>
<li><b>Film:</b> <i>The Science of Ocean Colour</i>, five parts, directed and filmed by Roland Doerffer (Geesthacht, 2011), supported by SPICOSA (module V). Not reproduced: the film’s notice allows showing it only as a whole for non-commercial purposes. Summaries are our own, from an automatic transcription.</li>
<li><b>Papers:</b> O’Reilly, J. E. and Werdell, P. J. (2019), <i>Remote Sensing of Environment</i> 229, 32–47, <a href="https://doi.org/10.1016/j.rse.2019.04.021">doi:10.1016/j.rse.2019.04.021</a> (OC coefficients, Table 6); Gohin, Druon and Lampert (2002), <i>International Journal of Remote Sensing</i> 23, 1639–1661 (the other OC5).</li>
<li><b>Textbook:</b> <a href="https://oceanopticsbook.info/">Ocean Optics Web Book</a>, footer: “2020 Creative Commons Attribution license” (CC BY 2.0). We cite page titles and URLs and <b>do not copy its images</b>; all curves on this site are our own computations.</li>
<li><b>Home-made checks:</b> <code>build/verify_numbers.py</code> → <code>data/verified.json</code>: {d["n_checks"]} cross-checks, {d["n_ok"]} passed, discrepancies: {len(d["discrepancies"])}; <code>build/verify_course2.py</code> → <code>data/verified_course2.json</code> for modules RS1 to V: {N2} two-method checks passed.</li></ul>
{PRACT}<h2>What was verified, and how</h2><ul>
<li>Pure-water b<sub>w</sub>: numerical integration vs closed form; exponent ratios vs numerical integral of the whole VSF.</li>
<li>Mie computations (Bohren–Huffman series with spherical Bessel functions): Q<sub>sca</sub> by series vs angular quadrature; Rayleigh limit vs closed form; Q<sub>ext</sub> vs anomalous diffraction; Junge ensemble exponents by two fitting methods.</li>
<li>Exponential laws: log-fit vs nonlinear fit; Beer–Lambert: closed form vs ODE; package effect: closed form vs ray-path quadrature; euphotic/Secchi: closed form vs root finding.</li>
<li>Browser calculators are tested in Node against Python (<code>tests/test_calc.js</code>).</li></ul>
<h2>Where the lecture and the textbook disagree (kept, not hidden)</h2><ul>
<li><b>Radiative transfer equation:</b> slide 5 prints a factor 2π before the scattering integral; the textbook writes ∫β L dω′ over 4π without it.</li>
<li><b>Pure-water VSF:</b> the slide formula at 546 nm, S = 0 gives β(90°) = {d["beta90_546_morel_S0"]*1e4:.3f}×10⁻⁴ m⁻¹ sr⁻¹ (Morel form) and {d["beta90_546_buiteveld_S0"]*1e4:.3f}×10⁻⁴ (Buiteveld form); the textbook quotes 0.869×10⁻⁴ (its own computation from listed constants gives {d["es_beta90_546_textbook_constants"]*1e4:.3f}×10⁻⁴, 1.7 % lower) and recalls 0.83×10⁻⁴ for Morel (1974). We did not find the convention that reconciles them.</li>
<li><b>Angular term:</b> the slide prints “cos2θ”; we read cos²θ because it reproduces b<sub>w</sub>(500) ≈ 3×10⁻³ m⁻¹ read from slide 24 ({d["bw500_S37_cos_sq"]*1e3:.2f}×10⁻³), while cos(2θ) would give {d["bw500_S37_cos2"]*1e3:.2f}×10⁻³. Evidence, not proof.</li>
<li><b>Depolarisation:</b> 0.09 (Morel) and 0.051 (Buiteveld) on the slides vs ρ = 0.031 (Zhang et al. 2019) in the textbook.</li>
<li><b>Junge slope:</b> the lecture uses N(D) ∝ D<sup>−ξ</sup> with ξ = γ + 3; the textbook’s Junge law is dN/dlogD ∝ D<sup>−3</sup> ⇔ n(D) ∝ D<sup>−4</sup>, so the same distribution has ξ = 4 in the lecture notation.</li></ul>
<h2>Points to watch in the new course slides (kept and flagged)</h2><ul>
<li><b>Kepler (RS intro p. 11):</b> the third law is written with H; it holds for the semi-major axis, not the altitude. <b>Orbital elements (p. 12):</b> Ω is printed for both the ascending node and the argument of periapsis.</li>
<li><b>Night observation (p. 15):</b> passive night sensing is attributed to the near infrared; the Earth’s night signal is emitted thermal infrared and microwaves.</li>
<li><b>Blackbody (p. 7):</b> “Stephan” for Stefan; the exponent of Planck’s law is typeset ambiguously. <b>Absorption (p. 6):</b> re-emission is only a small part of absorbed energy.</li>
<li><b>K<sub>d</sub> (IOP–AOP p. 14):</b> the definition is printed without the minus sign.</li>
<li><b>Reflectance constants:</b> three conventions appear (0.54 f/Q with b<sub>b</sub>/a on p. 18; f′/Q 0.085–0.1 with b<sub>b</sub>/(a+b<sub>b</sub>) on p. 19; 0.0689 in the practical workbook). The letter ρ means two different things on p. 16.</li>
<li><b>Slopes (bio-optical p. 7):</b> the combined detrital and dissolved absorption slope is 0.015 in the QAA drawing and 0.024 in the GIOP-DC drawing.</li>
<li><b>“OC5”</b> names two different algorithms (Gohin et al. 2002; O’Reilly and Werdell 2019).</li>
<li><b>Dates:</b> “GRACE 2002–present” (RS intro p. 48) refers to when the slide was written.</li></ul>
<h2>Honest limits</h2><ul>
<li><b>No sample exam, no syllabus.</b> The lecturer’s exam is unknown. “Coverage” numbers describe only the papers I wrote; they are not a prediction.</li>
<li><b>All questions are mine.</b> No original questions existed, so every item is labelled “bo_sung” (added) and carries its slide or textbook source.</li>
<li><b>Module G stays textbook-only</b> and labelled so; the course slides on the light field are in modules L1 and L2. The relation R ≈ f b<sub>b</sub>/(a+b<sub>b</sub>) was not found on the crawled textbook pages and is only used qualitatively (classical result, Gordon et al. 1975).</li>
<li><b>Values read from graphs</b> are approximate (≈ 10–20 %) and always labelled; some slides (s4, 6, 7 images, 73, 78 and the small web-viewer screenshots 116–118) were not read in detail and are used only through their text.</li>
<li><b>Mie spheres</b> are a model; they are used to check exponents and trends, not to claim measured values. Simple models are illustrations, not data.</li>
<li>Progress is stored in your browser (localStorage). No Chinese version. Slide images remain the property of their authors.</li></ul>'''
    write('resources.html', page('Sources and limits', body, 0, desc='Sources, checks and limits', scripts=['theme.js']))

def index_page(stats):
    n_s = sum(s['slides'] for s in stats); n_m = sum(s['mcq'] for s in stats); n_e = sum(s['ess'] for s in stats)
    by = {m[0]: (m, st) for m, st in zip(MODULES, stats)}
    def card_(mid):
        (mid_, slug, title, en), st = by[mid]
        hot = ' style="border-color:#ED1C24;border-width:3px"' if mid == 'p0' else ''
        return (f'<a class="mod-card"{hot} href="lessons/{slug}/index.html"><div class="num">{label(mid)}</div><h3>{esc(title)}</h3><p>{esc(en)}</p>'
                f'<p class="tag">{st["slides"]} slides</p><p class="tag">{st["mcq"]} MCQ</p><p class="tag">{st["ess"]} essays</p></a>')
    cards = f'<div class="grid">{card_("p0")}</div>'
    for code_, title_, src_, mids_ in PARTS:
        cards += f'<h3 class="parthd" id="{code_.lower().replace(" ", "-")}">{code_} · {title_}</h3><p class="partsrc">{src_}</p><div class="grid">{"".join(card_(m) for m in mids_)}</div>'
    assert sorted(m for p in PARTS for m in p[3]) == sorted(m[0] for m in MODULES if m[0] != 'p0')
    plan = hx_table(['Order', 'Study', 'Why'], [['1', '<a href="lessons/start-here/index.html">Start here (Big 12)</a>', 'the core ideas of the inherent optical properties'], ['2', '<a href="#part-i">Part I</a>', 'what a satellite measures and how'],
        ['3', '<a href="#part-ii">Part II</a>', 'the properties of the water'], ['4', '<a href="#part-iii">Part III</a>', 'how those properties make the light field and the colour'], ['5', '<a href="#part-iv">Part IV</a>', 'how to get the properties back from the colour'], ['6', '<a href="#part-v">Part V</a>', 'how it is all measured at sea']])
    L = LENRANK; d = VERIFIED
    audit = (f'<p>Answer-position audit over {int(L.get("n", 0))} multiple-choice questions: A/B/C/D = ' + ' / '.join(f'{p*100:.0f}%' for p in L.get('pos', [0, 0, 0, 0])) +
             f'; correct answer is the longest option in {L.get("longest", 0)*100:.0f}% and the shortest in {L.get("shortest", 0)*100:.0f}% of cases.</p>') if L else ''
    PRAC_HOME = '' if PUBLIC else '<div class="callout good"><b class="t">New: Practical Session 1</b>Hướng dẫn từng bước cho bài thực hành Excel “What drives the R<sub>rs</sub> variability?”: <a href="practical1.html"><b>trang hướng dẫn</b></a> · <a href="slides/pr1.html">bộ slide</a> · <a href="simulator.html">trình mô phỏng web</a>.</div>'
    body = f'''<p class="crumbs">Home</p>
<div class="usth-banner"><img src="assets/images/usth_logo.png" alt="USTH"><div><div class="t">Ocean Optics — self-study and exam practice</div><div class="s">Course lectures on remote sensing, marine optics, the IOP–AOP link and bio-optical models, the film “The Science of Ocean Colour” and the Ocean Optics Web Book · USTH</div></div></div>
<p class="lead">A course in five parts: Start here plus {len(MODULES)-1} modules, {n_s} slides, {n_m} multiple-choice questions with explanations, {n_e} essay questions, 10 browser calculators, {len(PP.PAPERS)} written mock papers and 12 multiple-choice mock exams. Everything is in English; short Vietnamese hints are given as memory aids.</p>
<div class="callout"><b class="t">Start here</b>Read the <a href="lessons/start-here/index.html"><b>Big 12</b></a> (15 minutes) and pass the 12-question check. The Big 12 summarises the inherent optical properties (Part II); the other parts have their own checklists and question banks.</div>
{PRAC_HOME}<div class="callout good"><b class="t">New in the course</b>Part I (<a href="lessons/09-rs-physics/index.html">remote sensing</a>), Part III (<a href="lessons/13-light-field-aops/index.html">light field and reflectance</a>), Part IV (<a href="lessons/15-bio-optical-algorithms/index.html">bio-optical algorithms and validation</a>) and a <a href="lessons/17-film-guide/index.html">film guide</a>, plus mock papers 6 and 7.</div>
<h2>Study plan</h2>{plan}<h2>Course map</h2>{cards}
<h2>Tools</h2><p><a class="btn" href="calculators.html">Calculators</a> <a class="btn" href="exam.html">Mock exams</a> <a class="btn" href="reference.html">Formulas</a> <a class="btn" href="lecture-slides.html">Lecture slides</a> <a class="btn" href="resources.html">Sources and limits</a></p>
<h2>Status and limits</h2><ul>
<li>Sources are the course slides and film listed above and the textbook; <b>no sample exam, no syllabus</b>: the order of the five parts is our own arrangement and the coverage numbers refer to the papers written here.</li>
<li>Numbers were recomputed in Python with two independent methods ({d["n_ok"]}/{d["n_checks"]} cross-checks passed); simple models (Mie spheres, package sphere) are illustrations, not data.</li>
<li>Values read from graphs are approximate and labelled; module G is textbook-only; the film summaries come from an automatic transcription.</li>
<li>Sources differ in a few places (RTE factor 2π, pure-water values, reflectance constants, a missing sign in a slide); see <a href="resources.html">Sources and limits</a>.</li>
<li>Progress is saved in your browser only. Slide images belong to their authors and are shown page by page, with credit, as study material; the textbook is CC BY 2.0 and its images are not copied.</li></ul>
{audit}'''
    write('index.html', page('Home', body, 0, desc='Ocean Optics self-study site for USTH', scripts=['theme.js']))

def lecture_gallery_page():
    import lecture_pages as LP
    import lecture2 as L2
    chips2 = ' '.join(f'<button class="btn alt" data-g="{k}">{v[1]}</button>' for k, v in L2.DECKS.items())
    cells2 = ''.join(f'<figure class="ph" data-g="{d}"><a href="assets/images/lecture2/{d}/full/p{p:02d}.jpg" target="_blank" rel="noopener"><img src="assets/images/lecture2/{d}/thumb/p{p:02d}.jpg" loading="lazy" alt="{esc(t)}"></a><figcaption><b>{L2.DECKS[d][1]} p.{p}</b> {esc(t)}</figcaption></figure>' for d, p, m, t in L2.P)
    chips = '<button class="btn" data-g="all">All</button> ' + ' '.join(f'<button class="btn alt" data-g="{k}">{t}</button>' for k, t, m in LP.GROUPS)
    cells = ''.join(f'<figure class="ph" data-g="{g}"><a href="assets/images/lecture/full/p{p:03d}.jpg" target="_blank" rel="noopener"><img src="assets/images/lecture/thumb/p{p:03d}.jpg" loading="lazy" alt="{esc(t)}"></a><figcaption><b>Slide {p}</b> {esc(t)}</figcaption></figure>' for p, g, t in LP.P)
    import walk as WK
    body = f'''<p class="crumbs"><a href="index.html">Home</a> › Lectures</p><h1>Lectures</h1>{WK.hub_html()}<h2 id="gallery">Gallery: selected pages ({len(LP.P) + len(L2.P)})</h2>
<p class="lead">Selected pages of the course slides, as a quick gallery (every page is in the walkthrough above): “Marine Optics” (H. Loisel, LOG) grouped by topic, then “Introduction to remote sensing”, “Link between IOPs and AOPs” and “Bio-optical models”. Click a page to enlarge. Descriptions are ours; the original figures belong to their authors.</p>
<div class="row">{chips} {chips2}</div><div class="phgrid" id="gal">{cells}{cells2}</div>
<script>(function(){{var b=document.querySelectorAll('[data-g]');[].forEach.call(document.querySelectorAll('button[data-g]'),function(x){{x.onclick=function(){{var g=x.getAttribute('data-g');[].forEach.call(document.querySelectorAll('figure.ph'),function(f){{f.style.display=(g==='all'||f.getAttribute('data-g')===g)?'':'none'}})}}}})}})();</script>'''
    write('lecture-slides.html', page('Lectures', body, 0, desc='Lecture walkthrough and selected lecture slides', scripts=['theme.js'], extra_head='<link rel="stylesheet" href="_shared/walk.css">'))
