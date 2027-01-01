# -*- coding: utf-8 -*-
"""Verification of notes/sample_exams.json  (run:  python3 -I notes/sample_exams_check.py)

1. Every numeric claim of the answer keys (field "numeric") is recomputed TWO independent ways
   (method 1: floating point formula; method 2: another route - Decimal arithmetic with a home-made pi and cos,
   exact Fractions, series, numerical integration (Simpson), bisection on the inverse problem, unit-path conversion).
   Both methods must agree with each other and with the value stated in the JSON.
2. Numbers quoted inside the text of the answer keys are re-checked (CLAIMS).
3. Structure: 2 exams x (10 MCQ, 4 short, 3 numerical problems, 1 graph, 1 synthesis), 100 points each, tier shares,
   module coverage, balance of the MCQ answer position and length, slide codes and textbook pages that exist.
Only the standard library is used.  Any failure raises SystemExit with a message."""
import json, math, os, sys
from decimal import Decimal as D, getcontext
from fractions import Fraction as F

getcontext().prec = 50
HERE = os.path.dirname(os.path.abspath(__file__))
JSON = os.path.join(HERE, 'sample_exams.json')
TEXT = os.path.join(HERE, '..', 'textbook', 'text')
FAILS = []


def fail(msg):
    FAILS.append(msg)
    print('FAIL', msg)


def close(a, b, rel):
    return abs(a - b) <= rel * max(abs(a), abs(b), 1e-300)


# ------------------------------------------------------------------ independent tools
def d_pi():  # Machin formula in Decimal: pi = 16 atan(1/5) - 4 atan(1/239)
    def atan_inv(n):
        x = D(1) / n; s = D(0); t = x; k = 0
        while abs(t) > D(10) ** -48:
            s += (t / (2 * k + 1)) * (-1) ** k
            t = t * x * x; k += 1
        return s
    return 16 * atan_inv(5) - 4 * atan_inv(239)
PI = d_pi()
assert close(float(PI), math.pi, 1e-15)


def d_cos(x):  # Taylor series
    s = D(0); t = D(1); k = 0
    while abs(t) > D(10) ** -48:
        s += t; k += 2; t = -t * x * x / (k * (k - 1))
    return s


def d_cos_deg(deg):
    return d_cos(PI * D(deg) / 180)


def simpson(f, a, b, n=4000):
    h = (b - a) / n
    s = f(a) + f(b)
    for i in range(1, n):
        s += f(a + i * h) * (4 if i % 2 else 2)
    return s * h / 3


def bisect(f, lo, hi, it=200):  # f(lo) and f(hi) of opposite sign
    flo = f(lo)
    for _ in range(it):
        mid = (lo + hi) / 2
        fm = f(mid)
        if (fm > 0) == (flo > 0):
            lo, flo = mid, fm
        else:
            hi = mid
    return (lo + hi) / 2


def series_exp(x, terms=80):
    s = 0.0; t = 1.0
    for k in range(terms):
        s += t; t *= x / (k + 1)
    return s


# Morel (1974) / Buiteveld (1994) form of slide 20 / 23 (angular term read as cos^2)
def beta_m(lam, S, th, A=1.38e-4, n=-4.32, d=0.09):
    return A * (lam / 500.0) ** n * (1 + 0.3 * S / 37.0) * (1 + math.cos(math.radians(th)) ** 2 * (1 - d) / (1 + d))


def dbeta_m(lam, S, cos2, A='1.38e-4', n='-4.32', d='0.09'):
    lam, S, A, n, d = D(lam), D(S), D(A), D(n), D(d)
    return A * (lam / 500) ** n * (1 + D('0.3') * S / 37) * (1 + cos2 * (1 - d) / (1 + d))


def b_total_closed(b90, d):
    k = (1 - d) / (1 + d)
    return 2 * math.pi * b90 * (2 + 2 * k / 3)


def b_total_integral(S, lam, A, n, d):
    return 2 * math.pi * simpson(lambda t: beta_m(lam, S, math.degrees(t), A, n, d) * math.sin(t), 0.0, math.pi)


CHK = {}


def chk(name):
    def deco(f):
        CHK[name] = f
        return f
    return deco


# ------------------------------------------------------------------ Paper A
@chk('A.I.1.ratio')
def _():
    m1 = (1.0 - math.cos(math.pi) - (1.0 - math.cos(math.pi / 2))) / (1.0 - math.cos(math.pi))   # closed-form integrals of sin
    bb = simpson(math.sin, math.pi / 2, math.pi); bt = simpson(math.sin, 0.0, math.pi)
    return m1, bb / bt


@chk('A.I.3.sea_over_fresh')
def _():
    return 1 + 0.3 * 37 / 37, float(F(1) + F(3, 10) * F(37, 37))


@chk('A.I.4.a443')
def _():
    m1 = 0.20 * math.exp(-0.014 * 31)
    m2 = 0.20
    for _ in range(31):
        m2 *= math.exp(-0.014)
    return m1, m2


@chk('A.I.6.bp440')
def _():
    return 0.40 * (440 / 550) ** -1, float(F(40, 100) * F(550, 440))


@chk('A.I.7.T')
def _():
    m1 = math.exp(-(0.2 * 5 + 0.4 * 5))
    m2 = 1.0
    for _ in range(5): m2 *= math.exp(-0.2)
    for _ in range(5): m2 *= math.exp(-0.4)
    return m1, m2


@chk('A.I.8.factor')
def _():
    return 10 ** 0.7, float((D(7) / 10 * D(10).ln()).exp())


@chk('A.I.9.chl_share')
def _():
    return 551 / 788, float(F(551, 788))


@chk('A.I.10.zsd')
def _():
    return 8 / (0.10 + 0.20), float(F(8) / (F(1, 10) + F(1, 5)))


@chk('A.II.3.culture_range')
def _():
    return 0.0290 / 0.0035, float(F(290, 35))


@chk('A.N1a.beta90')
def _():
    return beta_m(450, 35, 90), float(dbeta_m(450, 35, d_cos_deg(90)))


@chk('A.N1b.beta90')
def _():
    return beta_m(450, 35, 90, 1.29e-4, -4.14, 0.051), float(dbeta_m(450, 35, d_cos_deg(90) ** 2, '1.29e-4', '-4.14', '0.051'))


@chk('A.N1b.beta0')
def _():
    return beta_m(450, 35, 0, 1.29e-4, -4.14, 0.051), float(dbeta_m(450, 35, d_cos_deg(0) ** 2, '1.29e-4', '-4.14', '0.051'))


@chk('A.N1b.pct')
def _():
    m1 = (beta_m(450, 35, 90, 1.29e-4, -4.14, 0.051) / beta_m(450, 35, 90) - 1) * 100
    m2 = float((dbeta_m(450, 35, D(0), '1.29e-4', '-4.14', '0.051') / dbeta_m(450, 35, D(0)) - 1) * 100)
    return m1, m2


@chk('A.N1c.bw09')
def _():
    return b_total_closed(beta_m(450, 35, 90), 0.09), b_total_integral(35, 450, 1.38e-4, -4.32, 0.09)


@chk('A.N1c.bw031')
def _():
    return b_total_closed(beta_m(450, 35, 90), 0.031), 2 * math.pi * simpson(
        lambda t: beta_m(450, 35, 90) * (1 + math.cos(t) ** 2 * (1 - 0.031) / (1 + 0.031)) * math.sin(t), 0.0, math.pi)


@chk('A.N1c.pct')
def _():
    b90 = beta_m(450, 35, 90)
    return (b_total_closed(b90, 0.031) / b_total_closed(b90, 0.09) - 1) * 100, \
        (2 + 2 * ((1 - 0.031) / (1 + 0.031)) / 3) / (2 + 2 * ((1 - 0.09) / (1 + 0.09)) / 3) * 100 - 100


@chk('A.N2a.asol')
def _():
    return 3.0 * 0.035, float(F(3) * F(35, 1000))


@chk('A.N2a.aphi')
def _():
    return 0.55 * (3.0 * 0.035), float(F(55, 100) * F(3) * F(35, 1000))


@chk('A.N2a.astar')
def _():
    return 0.55 * 3.0 * 0.035 / 3.0, float(F(55, 100) * F(35, 1000))


@chk('A.N2a.env')
def _():
    aphi = 0.55 * 3.0 * 0.035
    B = math.log(0.3 / 0.003) / math.log(20 / 0.02)
    ref1 = 0.003 * (3.0 / 0.02) ** B
    B2 = math.log10(0.3 / 0.003) / math.log10(20 / 0.02)
    ref2 = 0.003 * 10 ** (B2 * math.log10(3.0 / 0.02))
    assert 0.5 < aphi / ref1 < 2.0
    return aphi / ref1, aphi / ref2


@chk('A.N2b.acdom440')
def _():
    return 0.2 * (0.55 * 3.0 * 0.035 + 0.010), float(F(1, 5) * (F(55, 100) * F(105, 1000) + F(1, 100)))


@chk('A.N2b.acdom412')
def _():
    a440 = 0.2 * (0.55 * 3.0 * 0.035 + 0.010)
    m2 = a440
    for _ in range(28): m2 *= math.exp(0.014)
    return a440 * math.exp(0.014 * 28), m2


@chk('A.N2c.atot')
def _():
    aphi = 0.55 * 3.0 * 0.035; acd = 0.2 * (aphi + 0.010)
    return 0.0064 + acd + aphi + 0.010, float(F(64, 10000) + F(1, 5) * (F(55, 100) * F(105, 1000) + F(1, 100)) + F(55, 100) * F(105, 1000) + F(1, 100))


@chk('A.N2c.f_phy')
def _():
    aphi = 0.55 * 3.0 * 0.035; acd = 0.2 * (aphi + 0.010); at = 0.0064 + acd + aphi + 0.010
    return aphi / at, float(D(str(aphi)) / (D('0.0064') + D(str(acd)) + D(str(aphi)) + D('0.010')))


@chk('A.N2c.f_w')
def _():
    aphi = 0.55 * 3.0 * 0.035; acd = 0.2 * (aphi + 0.010); at = 0.0064 + acd + aphi + 0.010
    return 0.0064 / at, float(D('0.0064') / (D('0.0064') + D(str(acd)) + D(str(aphi)) + D('0.010')))


@chk('A.N3a.hours')
def _():
    return 2000 / 0.08 / 3600, float(F(2000) / F(8, 100) / 3600)


@chk('A.N3a.frac')
def _():
    return (2000 / 0.08 / 3600) / 240, float(F(2000) / F(8, 100) / F(3600 * 240))


@chk('A.N3b.argo_spacing')
def _():
    return math.sqrt(3.6e8 / 4153), float((D('3.6e8') / 4153).sqrt())


@chk('A.N3b.bgc_spacing')
def _():
    m1 = math.sqrt(3.6e8 / 788)
    assert close(m1 ** 2 * 788, 3.6e8, 1e-12)      # inverse check
    return m1, float((D('3.6e8') / 788).sqrt())


@chk('A.N3b.ratio')
def _():
    return math.sqrt(3.6e8 / 788) / math.sqrt(3.6e8 / 4153), float((D(4153) / 788).sqrt())


@chk('A.N3c.dc')
def _():
    m1 = -math.log(1 - 0.003) / 0.25
    x = 0.003
    m2 = sum(x ** k / k for k in range(1, 30)) / 0.25    # -ln(1-x) = x + x^2/2 + ...
    assert close(math.exp(-m1 * 0.25), 0.997, 1e-12)
    return m1, m2


@chk('A.N3c.rel')
def _():
    return (-math.log(1 - 0.003) / 0.25) / 0.005, (sum(0.003 ** k / k for k in range(1, 30)) / 0.25) * 200


@chk('A.IV.b.r440')
def _():
    return 0.44 / 0.032, float(F(44, 100) / F(32, 1000))


@chk('A.IV.b.rmin')
def _():
    return 0.2 / 0.03, float(F(2, 10) / F(3, 100))


@chk('A.IV.d.f1')
def _():
    return 0.021 / 0.032, float(F(21, 1000) / F(32, 1000))


@chk('A.IV.d.f2')
def _():
    return 0.17 / 0.44, float(F(17, 100) / F(44, 100))


@chk('A.V.a.factor')
def _():
    return 0.4 / 0.7, float(F(4, 7))


@chk('A.V.a.under')
def _():
    return (1 - 0.4 / 0.7) * 100, float((1 - F(4, 7)) * 100)


@chk('A.V.b.lo')
def _():
    return 0.07 / 0.01, float(F(7, 100) / F(1, 100))


@chk('A.V.b.hi')
def _():
    return 0.07 / 0.005, float(F(7, 100) / F(5, 1000))


@chk('A.V.b.quench')
def _():
    return 0.7 / 0.4, float(F(7, 4))


@chk('A.V.c.lo')
def _():
    return 0.02 * 3, float(F(2, 100) * 3)


@chk('A.V.c.hi')
def _():
    return 0.02 * 4, float(F(2, 100) * 4)


# ------------------------------------------------------------------ Paper B
@chk('B.I.5.astar')
def _():
    return 0.033 * 20 + 0.052, float(F(33, 1000) * 20 + F(52, 1000))


@chk('B.I.7.rel')
def _():
    m1 = 100 * (0.5 * 0.10 + 0.3 * 0.05) / (0.5 - 0.3)
    worst = 0.0
    for sc in (-1, 1):
        for sa in (-1, 1):
            b = 0.5 * (1 + sc * 0.10) - 0.3 * (1 + sa * 0.05)
            worst = max(worst, abs(b - 0.2) / 0.2)
    return m1, worst * 100


@chk('B.I.8.x')
def _():
    return 2 * math.pi * 0.5 * 1.34 / 0.55, float(2 * PI * D('0.5') * D('1.34') / D('0.55'))


@chk('B.I.9.xi')
def _():
    return 0.6 + 3, float(F(6, 10) + 3)


@chk('B.II.2.r14')
def _():
    return math.exp(90 * 0.014), series_exp(90 * 0.014)


@chk('B.II.2.r194')
def _():
    return math.exp(90 * 0.0194), series_exp(90 * 0.0194)


@chk('B.II.2.err')
def _():
    return (1 - math.exp(90 * 0.014) / math.exp(90 * 0.0194)) * 100, (1 - series_exp(-90 * (0.0194 - 0.014))) * 100


@chk('B.II.3.factor')
def _():
    x = 0.5 * 1.5 ** 2
    return 1 - math.tanh(x), 1 - (math.exp(2 * x) - 1) / (math.exp(2 * x) + 1)


@chk('B.II.3.dbp')
def _():
    x = 0.5 * 1.5 ** 2
    return (1 - math.tanh(x)) * 0.8, (1 - (math.exp(2 * x) - 1) / (math.exp(2 * x) + 1)) * 0.8


@chk('B.II.4.r_area')
def _():
    return math.sqrt((1 ** 2 + 2 ** 2 + 3 ** 2) / 3), float((D(14) / 3).sqrt())


@chk('B.II.4.r_vol')
def _():
    m1 = ((1 ** 3 + 2 ** 3 + 3 ** 3) / 3) ** (1 / 3)
    return m1, bisect(lambda r: r ** 3 - 12.0, 1.0, 3.0)


@chk('B.II.4.dvol')
def _():
    m1 = (6 / math.pi) ** (1 / 3)
    return m1, bisect(lambda d: math.pi * d ** 3 / 6 - 1.0, 0.1, 5.0)      # sphere volume = cube volume (side 1)


@chk('B.II.4.darea')
def _():
    m1 = math.sqrt(6 / math.pi)
    return m1, bisect(lambda d: math.pi * d ** 2 / 4 - 6.0 / 4.0, 0.1, 5.0)   # projected area = one quarter of the cube surface


@chk('B.II.4.ratio')
def _():
    dv = bisect(lambda d: math.pi * d ** 3 / 6 - 1.0, 0.1, 5.0)
    da = bisect(lambda d: math.pi * d ** 2 / 4 - 6.0 / 4.0, 0.1, 5.0)
    return math.sqrt(6 / math.pi) / (6 / math.pi) ** (1 / 3), da / dv


@chk('B.N1a.bw117')
def _():
    return beta_m(550, 35, 117), float(dbeta_m(550, 35, d_cos_deg(117) ** 2))


@chk('B.N1a.share')
def _():
    bw = beta_m(550, 35, 117)
    s27 = math.sin(math.radians(27)) ** 2          # cos^2(117) = sin^2(27)
    bw2 = 1.38e-4 * (550 / 500) ** -4.32 * (1 + 0.3 * 35 / 37) * (1 + s27 * 0.91 / 1.09)
    return bw / 4.0e-4, bw2 / 4.0e-4


@chk('B.N1b.bp')
def _():
    return 4.0e-4 - beta_m(550, 35, 117), float(D('4.0e-4') - dbeta_m(550, 35, d_cos_deg(117) ** 2))


@chk('B.N1b.bbp')
def _():
    bp = 4.0e-4 - beta_m(550, 35, 117)
    return 2 * math.pi * 1.1 * bp, float(2 * PI * D('1.1') * (D('4.0e-4') - dbeta_m(550, 35, d_cos_deg(117) ** 2)))


@chk('B.N1c.bp')
def _():
    return 0.30 - 0.12, float(F(30, 100) - F(12, 100))


@chk('B.N1c.ratio')
def _():
    bbp = 2 * math.pi * 1.1 * (4.0e-4 - beta_m(550, 35, 117))
    return bbp / (0.30 - 0.12), float(2 * PI * D('1.1') * (D('4.0e-4') - dbeta_m(550, 35, d_cos_deg(117) ** 2)) / D('0.18'))


@chk('B.N2a.S')
def _():
    return math.pi * (1.5e-6) ** 2, float(PI * D('1.5e-6') ** 2)


@chk('B.N2a.c')
def _():
    m1 = 1.5e10 * 2 * math.pi * (1.5e-6) ** 2
    # unit path: per mL and um^2, then convert to m^-1
    per_mL = 15000.0; S_um2 = math.pi * 1.5 ** 2
    m2 = per_mL * 2 * S_um2 * 1e-12 / 1e-6
    return m1, m2


@chk('B.N2a.c6')
def _():
    m1 = 1.5e10 * 2 * math.pi * (3.0e-6) ** 2
    m2 = 4 * (15000.0 * 2 * math.pi * 1.5 ** 2 * 1e-12 / 1e-6)        # area x4, per-mL / um^2 path
    return m1, m2


@chk('B.N2b.gamma')
def _():
    m1 = math.log(0.30 / 0.21) / math.log(660 / 490)
    m2 = math.log10(0.30 / 0.21) / math.log10(660 / 490)
    pred = 0.30 * (660 / 490) ** -m1
    assert close(pred, 0.21, 1e-12)
    return m1, m2


@chk('B.N2b.xi')
def _():
    g = math.log10(0.30 / 0.21) / math.log10(660 / 490)
    return math.log(0.30 / 0.21) / math.log(660 / 490) + 3, g + 3


@chk('B.N2b.xi2')
def _():
    g = math.log(0.30 / 0.21) / math.log(660 / 490)
    g2 = math.log10(0.30 / 0.21) / math.log10(660 / 490)
    return g + 3 - 0.5 * math.exp(-6 * g), g2 + 3 - 0.5 * 10 ** (-6 * g2 / math.log(10))


@chk('B.N2c.nratio')
def _():
    m1 = (1 - 2 ** -3) / (10 ** -3 - 20 ** -3)
    n = lambda a, b: simpson(lambda D_: D_ ** -4, a, b, 20000)
    return m1, n(1, 2) / n(10, 20)


@chk('B.N2c.vratio')
def _():
    v = lambda a, b: simpson(lambda D_: D_ ** 3 * D_ ** -4, a, b, 20000)
    return math.log(2) / math.log(2), v(1, 2) / v(10, 20)


@chk('B.N3a.Kd')
def _():
    return math.log(1 / 0.22) / 15, math.log10(1 / 0.22) * math.log(10) / 15


@chk('B.N3a.z1')
def _():
    Kd = math.log(1 / 0.22) / 15
    return math.log(100) / Kd, bisect(lambda z: math.exp(-Kd * z) - 0.01, 1.0, 200.0)


@chk('B.N3b.theta')
def _():
    m1 = math.degrees(math.asin(math.sin(math.radians(40)) / 1.34))
    m2 = bisect(lambda t: 1.34 * math.sin(math.radians(t)) - math.sin(math.radians(40)), 0.0, 89.0)
    return m1, m2


@chk('B.N3b.a')
def _():
    Kd = math.log(1 / 0.22) / 15
    th = math.asin(math.sin(math.radians(40)) / 1.34)
    s = math.sin(math.radians(40)) / 1.34
    return Kd * math.cos(th), math.log10(1 / 0.22) * math.log(10) / 15 * math.sqrt(1 - s * s)


def _a_b3():
    Kd = math.log(1 / 0.22) / 15
    return Kd * math.cos(math.asin(math.sin(math.radians(40)) / 1.34))


@chk('B.N3c.Rrs')
def _():
    return 0.54 * 0.10 * 0.0040 / _a_b3(), float(D('0.54') * D('0.10') * D('0.0040') / D(str(_a_b3())))


@chk('B.N3c.rho')
def _():
    return math.pi * 0.54 * 0.10 * 0.0040 / _a_b3(), float(PI * D('0.54') * D('0.10') * D('0.0040') / D(str(_a_b3())))


@chk('B.IV.b.bp')
def _():
    return 15e-3 / 0.006, float(F(15, 1000) / F(6, 1000))


@chk('B.IV.b.ap')
def _():
    return 3.3 - 15e-3 / 0.006, float(F(33, 10) - F(15, 1000) / F(6, 1000))


@chk('B.IV.b.albedo')
def _():
    return (15e-3 / 0.006) / 3.3, float(F(15, 1000) / F(6, 1000) / F(33, 10))


@chk('B.IV.c.bp')
def _():
    return 11e-3 / 0.015, float(F(11, 1000) / F(15, 1000))


@chk('B.IV.c.rr')
def _():
    return 0.015 / 0.006, float(F(15, 1000) / F(6, 1000))


@chk('B.V.a.atot_sb')
def _():
    return 0.015 + 0.003, float(F(15, 1000) + F(3, 1000))


@chk('B.V.a.atot_pf')
def _():
    return 0.0045 + 0.003, float(F(45, 10000) + F(3, 1000))


@chk('B.V.a.ratio')
def _():
    return (0.015 + 0.003) / (0.0045 + 0.003), float((F(15, 1000) + F(3, 1000)) / (F(45, 10000) + F(3, 1000)))


@chk('B.V.b.k415')
def _():
    return 0.0045 * 415e-9 / (4 * math.pi), float(D('0.0045') * D('415e-9') / (4 * PI))


@chk('B.V.b.k700')
def _():
    return 0.6 * 700e-9 / (4 * math.pi), float(D('0.6') * D('700e-9') / (4 * PI))


@chk('B.V.b.kratio')
def _():
    return (0.6 * 700e-9) / (0.0045 * 415e-9), float((D('0.6') * 700 / (D('0.0045') * 415)))


@chk('B.V.b.aratio')
def _():
    return 0.6 / 0.0045, float(F(6, 10) / F(45, 10000))


@chk('B.V.c.cdom')
def _():
    return 0.007 - 0.0045 - 0.15 * 0.007, float(F(7, 1000) - F(45, 10000) - F(15, 100) * F(7, 1000))


@chk('B.V.c.aw_twice')
def _():
    return 0.007 / 2, float(F(7, 1000) / 2)


# ------------------------------------------------------------------ numbers quoted inside the answer keys (text claims)
CLAIMS = [
    ('A.N1a spectral factor (450/500)^-4.32 = 1.5764', 1.5764, lambda: 0.9 ** -4.32, 1e-4),
    ('salt factor S=35 = 1.2838', 1.2838, lambda: 1 + 0.3 * 35 / 37, 1e-4),
    ('Buiteveld k = 0.9029', 0.9029, lambda: 0.949 / 1.051, 1e-4),
    ('Morel k = 0.8349', 0.8349, lambda: 0.91 / 1.09, 1e-4),
    ('2 + 2k/3 (0.09) = 2.5566', 2.5566, lambda: 2 + 2 * (0.91 / 1.09) / 3, 1e-4),
    ('k (0.031) = 0.9399', 0.9399, lambda: 0.969 / 1.031, 1e-4),
    ('2 + 2k/3 (0.031) = 2.6266', 2.6266, lambda: 2 + 2 * (0.969 / 1.031) / 3, 1e-4),
    ('Buiteveld/Morel at 90 deg = 0.917', 0.917, lambda: beta_m(450, 35, 90, 1.29e-4, -4.14, 0.051) / beta_m(450, 35, 90), 2e-3),
    ('slide 23 check: Buiteveld/Morel at 500 nm S=37 = 0.935 (6.5 % lower)', 0.935, lambda: beta_m(500, 37, 90, 1.29e-4, -4.14, 0.051) / beta_m(500, 37, 90), 2e-3),
    ('b_w at 450 ~ 5e-3 (slide 24 read 0.005 at 435)', 4.49e-3, lambda: b_total_closed(beta_m(450, 35, 90), 0.09), 2e-3),
    ('A.I.3 distractor 23 % = (1.3-1)/1.3', 0.2308, lambda: 0.3 / 1.3, 1e-3),
    ('A.I.4 exp(-0.014*31) = 0.648', 0.648, lambda: math.exp(-0.014 * 31), 1e-3),
    ('A.I.7 distractor e^-2 = 13.5 %', 0.1353, lambda: math.exp(-2), 1e-3),
    ('A.I.7 distractor mean of e^-1 and e^-2 = 25 %', 0.2516, lambda: (math.exp(-1) + math.exp(-2)) / 2, 1e-3),
    ('A.I.7 distractor e^-6 = 0.25 %', 0.00248, lambda: math.exp(-6), 1e-2),
    ('A.I.9 pH share 451/788 = 57 %', 0.572, lambda: 451 / 788, 2e-3),
    ('A.I.9 irradiance share 166/788 = 21 %', 0.2107, lambda: 166 / 788, 2e-3),
    ('A.I.9 full BGC share 77/788 = 10 %', 0.0977, lambda: 77 / 788, 3e-3),
    ('A.I.10 Gamma/c = 40 m', 40.0, lambda: 8 / 0.2, 1e-9),
    ('A.I.10 1/(K+c) = 3.3 m', 3.33, lambda: 1 / 0.3, 2e-3),
    ('A.N2a slide-72 line at Chl=3: 0.085 m-1', 0.0847, lambda: 0.003 * (3 / 0.02) ** (2 / 3), 3e-3),
    ('A.N2b exp(0.014*28) = 1.480', 1.480, lambda: math.exp(0.014 * 28), 1e-3),
    ('A.N2c CDOM share = 15 %', 0.1545, lambda: 0.01355 / 0.0877, 2e-3),
    ('A.N2c NAP share = 11 %', 0.114, lambda: 0.010 / 0.0877, 3e-3),
    ('A.N3b Argo area 8.67e4 km2', 8.67e4, lambda: 3.6e8 / 4153, 1e-3),
    ('A.N3b BGC area 4.57e5 km2', 4.57e5, lambda: 3.6e8 / 788, 2e-3),
    ('A.N3c dT for dc=0.005: 0.12 %', 0.00125, lambda: 1 - math.exp(-0.005 * 0.25), 2e-2),
    ('A.N3a ascent 2000 m at 0.08 m/s = 25 000 s', 25000.0, lambda: 2000 / 0.08, 1e-9),
    ('B.N1a cos2(117) = 0.2061', 0.2061, lambda: math.cos(math.radians(117)) ** 2, 1e-3),
    ('B.N1a spectral factor (550/500)^-4.32 = 0.6622', 0.6622, lambda: 1.1 ** -4.32, 1e-3),
    ('B.N1a angular bracket = 1.1721', 1.1721, lambda: 1 + math.cos(math.radians(117)) ** 2 * 0.91 / 1.09, 1e-3),
    ('B.N2b ln(0.30/0.21) = 0.3567', 0.3567, lambda: math.log(0.30 / 0.21), 1e-3),
    ('B.N2b ln(660/490) = 0.2980', 0.2980, lambda: math.log(660 / 490), 1e-3),
    ('B.N2b exp(-6 gamma) exponent = 7.19', 7.19, lambda: 6 * math.log(0.30 / 0.21) / math.log(660 / 490), 2e-3),
    ('B.I.9 refined xi = 3.59', 3.586, lambda: 3.6 - 0.5 * math.exp(-3.6), 1e-3),
    ('B.N3a ln(1/0.22) = 1.514', 1.514, lambda: math.log(1 / 0.22), 1e-3),
    ('B.N3a ln 100 = 4.605', 4.605, lambda: math.log(100), 1e-3),
    ('B.N3b sin40/1.34 = 0.4797', 0.4797, lambda: math.sin(math.radians(40)) / 1.34, 1e-3),
    ('B.N3b cos theta_sw = 0.877', 0.877, lambda: math.cos(math.asin(math.sin(math.radians(40)) / 1.34)), 1e-3),
    ('B.N3c R_rs with a doubled is half', 0.5, lambda: _a_b3() / (2 * _a_b3()), 1e-12),
    ('B.II.3 tanh(1.125) = 0.8093', 0.8093, lambda: math.tanh(1.125), 1e-3),
    ('B.II.4 volume of each factor-2 class = ln 2', 0.6931, lambda: math.log(2), 1e-3),
    ('B.V.b k ratio = a ratio x lambda ratio', 224.9, lambda: (0.6 / 0.0045) * (700 / 415), 1e-3),
    ('B.V.c CDOM share = 21 %', 0.207, lambda: 0.00145 / 0.007, 5e-3),
    ('B.V.c particulate 0.00105', 0.00105, lambda: 0.15 * 0.007, 1e-9),
    ('B.I.5 distractor 400-nm fit 0.577', 0.577, lambda: 0.031 * 20 - 0.043, 1e-3),
    ('B.I.5 distractor 500-nm fit 0.304', 0.304, lambda: 0.017 * 20 - 0.036, 1e-3),
    ('B.I.5 distractor no intercept 0.66', 0.66, lambda: 0.033 * 20, 1e-9),
    ('B.I.8 distractor with diameter = 15.3', 15.3, lambda: 2 * math.pi * 1.0 * 1.34 / 0.55, 1e-2),
    ('B.I.8 distractor no n_m = 5.7', 5.71, lambda: 2 * math.pi * 0.5 / 0.55, 2e-3),
    ('B.I.8 distractor no factor 2 = 3.8', 3.83, lambda: math.pi * 0.5 * 1.34 / 0.55, 1e-2),
    ('slide 20/21: fresh/sea scattering 0.77 vs colour bar 0.75', 0.769, lambda: 1 / 1.3, 1e-3),
]


# ------------------------------------------------------------------ structure
TEXTBOOK_FILE = lambda page: os.path.join(TEXT, 'view_' + page.replace('/', '_').replace('-', '_') + '.txt')
DECKS = {'MO': 120, 'LT': 24, 'RS': 50, 'BO': 18}
MODULES = {'A', 'B', 'C', 'D', 'E', 'F', 'H', 'AOP'}


def parts_of(exam):
    for sec in exam['sections']:
        for p in sec['parts']:
            yield sec, p


def main():
    with open(JSON, encoding='utf-8') as fh:
        data = json.load(fh)
    exams = {e['id']: e for e in data['exams']}
    assert set(exams) == {'A', 'B'}, 'need exams A and B'

    # ---- numeric recomputation
    used = set(); n_num = 0
    for eid, ex in exams.items():
        for sec, p in parts_of(ex):
            for c in p.get('numeric', []):
                cid = c['id']
                used.add(cid)
                if cid not in CHK:
                    fail('no check for %s' % cid); continue
                v1, v2 = CHK[cid]()
                if not close(v1, v2, 1e-5):
                    fail('%s: method1 %.10g differs from method2 %.10g' % (cid, v1, v2))
                if not close(v1, c['value'], c['tol_rel']):
                    fail('%s: recomputed %.8g but the key states %.8g (tol %g)' % (cid, v1, c['value'], c['tol_rel']))
                else:
                    n_num += 1
                    print('OK  numeric %-22s = %-12.6g (method 1)  %-12.6g (method 2)  key: %-10.6g %s' % (cid, v1, v2, c['value'], c['unit']))
    unused = set(CHK) - used
    if unused:
        fail('checks without a claim in the JSON: %s' % sorted(unused))
    for name, claimed, fn, tol in CLAIMS:
        v = fn()
        if close(v, claimed, tol):
            print('OK  text claim %-70s %.6g' % (name, v))
        else:
            fail('text claim "%s": claimed %g, recomputed %.8g' % (name, claimed, v))

    # ---- structure per exam
    tier_tot = {}
    mod_tot = {}
    slides_t1 = {}
    for eid, ex in exams.items():
        secs = ex['sections']
        assert [s['type'] for s in secs] == ['mcq', 'short', 'numerical', 'graph', 'synthesis'], 'section order in %s' % eid
        assert ex['minutes'] == 90 and ex['total_points'] == 100
        n_mcq = len(secs[0]['parts']); n_sa = len(secs[1]['parts'])
        groups3 = {p['group'] for p in secs[2]['parts']}
        if (n_mcq, n_sa, len(groups3)) != (10, 4, 3):
            fail('%s: counts mcq %d short %d problems %d' % (eid, n_mcq, n_sa, len(groups3)))
        pts = [sum(p['points'] for p in s['parts']) for s in secs]
        if pts != [20, 20, 30, 15, 15]:
            fail('%s: section points %s' % (eid, pts))
        total = sum(pts)
        if abs(total - 100) > 1e-9:
            fail('%s: total %s' % (eid, total))
        for sec, p in parts_of(ex):
            for k in ('n', 'points', 'question', 'answer_key', 'tier', 'src', 'topic', 'level'):
                if p.get(k) in (None, ''):
                    fail('%s %s: missing %s' % (eid, p.get('n'), k))
            if p['tier'] not in (1, 2, 3): fail('%s %s tier' % (eid, p['n']))
            if p['topic'] not in MODULES: fail('%s %s topic %s' % (eid, p['n'], p['topic']))
            if p['level'] not in 'ABC': fail('%s %s level' % (eid, p['n']))
            if p.get('qtype') not in {t['id'] for t in data['types']}: fail('%s %s qtype %s' % (eid, p['n'], p.get('qtype')))
            if 'marking' in p and abs(sum(m[1] for m in p['marking']) - p['points']) > 1e-9:
                fail('%s %s marking sums to %s not %s' % (eid, p['n'], sum(m[1] for m in p['marking']), p['points']))
            if sec['type'] != 'mcq' and 'marking' not in p:
                fail('%s %s has no marking scheme' % (eid, p['n']))
            if p['tier'] == 1 and not p['slides']:
                fail('%s %s: tier 1 without slide' % (eid, p['n']))
            if p['tier'] == 2:
                if not p['textbook_pages']: fail('%s %s: tier 2 without textbook page' % (eid, p['n']))
                for pg in p['textbook_pages']:
                    if not os.path.isfile(TEXTBOOK_FILE(pg)):
                        fail('%s %s: textbook file missing for %s' % (eid, p['n'], pg))
            if p['tier'] == 3 and ('self' not in p['src'].lower()):
                fail('%s %s: tier 3 src must say Self-generated' % (eid, p['n']))
            for code in p['slides']:
                deck, num_ = code[:2], int(code[2:])
                if deck not in DECKS or not 1 <= num_ <= DECKS[deck]:
                    fail('%s %s: bad slide code %s' % (eid, p['n'], code))
            tier_tot[(eid, p['tier'])] = tier_tot.get((eid, p['tier']), 0) + p['points']
            mod_tot[(eid, p['topic'])] = mod_tot.get((eid, p['topic']), 0) + p['points']
            if p['tier'] == 1:
                slides_t1.setdefault(eid, set()).update(p['slides'])
            if sec['type'] == 'mcq':
                if len(p['options']) != 4 or len(set(p['options'])) != 4: fail('%s %s options' % (eid, p['n']))
                if not 0 <= p['correct'] <= 3: fail('%s %s correct' % (eid, p['n']))
                if len(p['explanations']) != 4: fail('%s %s explanations' % (eid, p['n']))
        # tiers
        t1, t2, t3 = (tier_tot.get((eid, t), 0) for t in (1, 2, 3))
        print('OK  %s tier points: tier1 %g, tier2 %g, tier3 %g (total %g)' % (eid, t1, t2, t3, t1 + t2 + t3))
        if t1 < 70: fail('%s tier 1 below 70' % eid)
        if not 15 <= t2 <= 25: fail('%s tier 2 outside 15-25' % eid)
        if t3 > 10: fail('%s tier 3 above 10' % eid)
        # MCQ balance
        mcq = secs[0]['parts']
        pos = [p['correct'] for p in mcq]
        counts = [pos.count(i) for i in range(4)]
        if max(counts) - min(counts) > 1: fail('%s correct-position counts %s' % (eid, counts))
        text = [p for p in mcq if sum(len(o) for o in p['options']) / 4 > 15]      # numeric options: string length is meaningless
        def uniq(p, f):
            L = [len(o) for o in p['options']]
            return L.count(f(L)) == 1 and len(p['options'][p['correct']]) == f(L)
        longest = sum(1 for p in text if uniq(p, max)); shortest = sum(1 for p in text if uniq(p, min))
        lim = math.ceil(0.4 * len(text))
        mc = sum(len(p['options'][p['correct']]) for p in text) / len(text)
        md = sum(sum(len(o) for i, o in enumerate(p['options']) if i != p['correct']) / 3 for p in text) / len(text)
        if longest > lim: fail('%s: correct option is the unique longest in %d of %d text questions' % (eid, longest, len(text)))
        if shortest > lim: fail('%s: correct option is the unique shortest in %d of %d text questions' % (eid, shortest, len(text)))
        if not 0.9 <= mc / md <= 1.1: fail('%s: mean length correct/distractors = %.2f' % (eid, mc / md))
        print('OK  %s MCQ positions %s; text questions %d: correct unique-longest %d, unique-shortest %d, mean length ratio correct/distractors %.2f' % (eid, counts, len(text), longest, shortest, mc / md))
        print('OK  %s MCQ correct indices %s' % (eid, pos))
        # graph and synthesis exist
        if not secs[3]['parts'] or not secs[4]['parts']: fail('%s graph/synthesis missing' % eid)
    # global position balance
    allpos = [p['correct'] for e in exams.values() for p in e['sections'][0]['parts']]
    gc = [allpos.count(i) for i in range(4)]
    print('OK  both papers: correct-position counts %s' % gc)
    if max(gc) - min(gc) > 1: fail('global position counts %s' % gc)
    cover = {m for (_, m) in mod_tot}
    if cover != MODULES: fail('modules not covered: %s' % (MODULES - cover))
    for eid in exams:
        print('OK  %s points per module: %s' % (eid, {m: mod_tot.get((eid, m), 0) for m in sorted(MODULES)}))
    both = slides_t1['A'] & slides_t1['B']
    print('OK  tier-1 slide codes: A uses %d, B uses %d, in common %d %s' % (len(slides_t1['A']), len(slides_t1['B']), len(both), sorted(both)))
    if len(both) > 8: fail('too much slide overlap between the papers: %s' % sorted(both))
    # types
    need = {'id', 'name', 'tests', 'typical_wording', 'example', 'marking_hint', 'best_sources', 'likelihood', 'likelihood_reason'}
    assert len(data['types']) >= 9
    for t in data['types']:
        if need - set(t): fail('type %s lacks %s' % (t.get('id'), need - set(t)))
    print('OK  %d question types described' % len(data['types']))
    if FAILS:
        print('\n%d FAILURES' % len(FAILS))
        raise SystemExit(1)
    print('\nALL CHECKS PASSED (%d numeric claims x 2 methods, %d text claims)' % (n_num, len(CLAIMS)))


if __name__ == '__main__':
    main()
