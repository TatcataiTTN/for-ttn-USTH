# -*- coding: utf-8 -*-
"""Lecture walkthrough: constructors for the script files (S slide, E exercise), text formatting and the exercise checker.
Each lecture file lists, for every slide of the lecturers' original deck, a bilingual (English / Vietnamese) teaching script,
a value level, an optional "why it matters" note and exercises whose answers are checked by sympy when the pages are built."""
import hashlib, html, json, os, re

LEVELS = {3: ("Core", "Cốt lõi"), 2: ("Important", "Quan trọng"), 1: ("Context", "Bổ trợ")}

def S(n, title, en, vi, v=2, why=None, ex=()):
    """Slide n (PDF page) of the original deck: title (EN, VI), script in English and Vietnamese, value level 3/2/1, why (EN, VI), exercises."""
    return dict(n=n, t=tuple(title), en=en.strip(), vi=vi.strip(), v=v, why=tuple(why) if why else None, ex=list(ex))

def E(q, qv, ans, sol, solv, chk=None):
    """Exercise: statement (EN, VI), answer in LaTeX (one string, or (EN, VI) when it has words), solution (EN, VI) and chk = sympy expression(s) that must evaluate to True (None = conceptual, no check)."""
    a = tuple(x.strip() for x in ans) if isinstance(ans, (tuple, list)) else ans.strip()
    assert not isinstance(a, tuple) or (len(a) == 2 and all(a)), "answer: one string or (English, Vietnamese)"
    return dict(q=q.strip(), qv=qv.strip(), a=a, s=sol.strip(), sv=solv.strip(), chk=chk)

# ---------------------------------------------------------------- text
_MATH = re.compile(r"\$\$.*?\$\$|\$.*?\$", re.S)

def fmt(text):
    """Blank line = new paragraph; a line starting with '- ' is a list item; **bold**, *italic*; $...$ and $$...$$ are kept for KaTeX."""
    keep = []
    def hold(m):
        keep.append(m.group(0)); return "\x00%d\x00" % (len(keep) - 1)
    t = html.escape(_MATH.sub(hold, text), quote=False)
    t = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", t)
    t = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<i>\1</i>", t)
    out = []
    for block in re.split(r"\n\s*\n", t.strip()):
        lines = block.split("\n")
        if all(l.lstrip().startswith("- ") for l in lines):
            out.append("<ul>%s</ul>" % "".join("<li>%s</li>" % l.lstrip()[2:] for l in lines))
        else:
            head = [l for l in lines if not l.lstrip().startswith("- ")]
            items = [l.lstrip()[2:] for l in lines if l.lstrip().startswith("- ")]
            out.append("<p>%s</p>" % "<br>".join(head) if head else "")
            if items:
                out.append("<ul>%s</ul>" % "".join("<li>%s</li>" % i for i in items))
    h = "".join(out)
    return re.sub("\x00(\\d+)\x00", lambda m: html.escape(keep[int(m.group(1))], quote=False), h)

# ---------------------------------------------------------------- exercise checks
def _namespace():
    ns = {}
    exec("from sympy import *", ns)
    exec("x, y, z, t, u, v, w, a, b, c, d, h, k, m, n, p, r, s = symbols('x y z t u v w a b c d h k m n p r s', real=True)", ns)
    exec("def close(p, q, tol=1e-6):\n    return abs(N(p) - N(q)) < tol\n"
         "def rel(p, q, tol=1e-3):\n    p, q = N(p), N(q)\n    return abs(p - q) <= tol * abs(q)\n", ns)
    # CODATA 2018 / standard values, SI unless the name says otherwise
    exec("import math\n"
         "C_LIGHT = 2.99792458e8\nH_PLANCK = 6.62607015e-34\nK_B = 1.380649e-23\nN_A = 6.02214076e23\nR_GAS = 8.314462618\nSIGMA_SB = 5.670374419e-8\nWIEN_B = 2.897771955e-3\n"
         "GM_EARTH = 3.986004418e14\nHC_EVNM = 1239.8419843320026\nEV = 1.602176634e-19\nL_SUN = 3.828e26\n" + "G_ACC = 9.80665\nM_AIR = 28.9647e-3\nP0 = 101325.0\nR_EARTH = 6.371e6\nS0 = 1361.0\nAU = 1.495978707e11\nR_SUN = 6.957e8\nT_SUN = 5772.0\nDAY = 86400.0\nYEAR = 3.15576e7\n"
         "def planck(lam, T):\n    return 2 * H_PLANCK * C_LIGHT ** 2 / lam ** 5 / (math.exp(H_PLANCK * C_LIGHT / (lam * K_B * T)) - 1)\n"
         "def scale_height(T, M=M_AIR):\n    return R_GAS * T / (M * G_ACC)\n"
         "def ndens(p_pa, T):\n    return p_pa / (K_B * T)\n"
         "def lifetime(*taus):\n    return 1 / sum(1 / t for t in taus)\n", ns)
    return ns

_NS = None
_CACHE_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".lecture_check_cache.json")     # passed checks, by hash of the expression (git-ignored; USTM_RECHECK=1 ignores it)
_PASSED = None

def _passed():
    global _PASSED
    if _PASSED is None:
        try:
            _PASSED = set() if os.environ.get("USTM_RECHECK") else set(json.load(open(_CACHE_FILE)))
        except (OSError, ValueError):
            _PASSED = set()
    return _PASSED

def run_check(e, where):
    """Evaluate the exercise's check expressions; any falsy result stops the build (the answer printed must be the computed one)."""
    global _NS
    if e["chk"] is None:
        return False
    passed = _passed(); new = False
    for expr in ([e["chk"]] if isinstance(e["chk"], str) else e["chk"]):
        key = hashlib.sha1(expr.encode("utf-8")).hexdigest()
        if key in passed:
            continue
        _NS = _NS or _namespace()
        try:
            ok = bool(eval(expr, _NS))
        except Exception as err:
            raise AssertionError("%s: check raised %r in %s\n  exercise: %s" % (where, err, expr, e["q"][:90]))
        if not ok:
            raise AssertionError("%s: check FAILED: %s\n  exercise: %s" % (where, expr, e["q"][:90]))
        passed.add(key); new = True
    if new and not os.environ.get("USTM_NOCACHE"):                 # several authors checking at once must not write the cache together
        json.dump(sorted(passed), open(_CACHE_FILE, "w"))
    return True
