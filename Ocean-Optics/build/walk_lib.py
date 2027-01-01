# -*- coding: utf-8 -*-
"""Lecture walkthrough: constructors for the script files (S slide, E exercise), text formatting and the exercise checker.
Every lecture file lists, for each slide of the lecturers' deck, a bilingual (English / Vietnamese) teaching script, a value level,
an optional "why it matters" note, optional interactive equations of the site, and exercises whose answers are checked by computer when the pages are built.
House rule of this site: no formula inside running text. Formulas are written as display blocks ($$ ... $$) on their own line;
a single-dollar inline formula raises an error."""
import hashlib, html, json, math, os, re

LEVELS = {3: ('Core', 'Cốt lõi'), 2: ('Important', 'Quan trọng'), 1: ('Context', 'Bổ trợ')}


def S(n, title, en, vi, v=2, why=None, eq=(), ex=()):
    """Slide n (page of the lecturers' PDF): title (EN, VI), script in English and Vietnamese, value level 3/2/1,
    why (EN, VI), eq = keys of the site's interactive equations shown under the slide, ex = exercises."""
    return dict(n=n, t=tuple(title), en=en.strip(), vi=vi.strip(), v=v, why=tuple(why) if why else None, eq=list(eq), ex=list(ex))


def E(q, qv, ans, sol, solv, chk=None, kind='calc'):
    """Exercise: statement (EN, VI), answer (a display formula as one string, or (EN, VI) words), solution (EN, VI),
    chk = Python expression(s) that must be true (None = conceptual, no number to check)."""
    a = tuple(x.strip() for x in ans) if isinstance(ans, (tuple, list)) else ans.strip()
    assert not isinstance(a, tuple) or (len(a) == 2 and all(a)), 'answer: one formula string or (English, Vietnamese)'
    return dict(q=q.strip(), qv=qv.strip(), a=a, s=sol.strip(), sv=solv.strip(), chk=chk, kind=kind)


# ---------------------------------------------------------------- text
_DISPLAY = re.compile(r'\$\$(.+?)\$\$', re.S)


def kxblock(tex):
    t = tex.strip()
    return f'<div class="kx wk" data-tex="{html.escape(t, quote=True)}">{html.escape(t)}</div>'


def _fmt_core(text):
    """Blank line = new paragraph; '- ' starts a list item; **bold**, *italic*; $$ ... $$ is a display formula (own block).
    A single $ left over means an inline formula, which this site does not allow."""
    keep = []

    def hold(m):
        keep.append(m.group(1)); return '\x00%d\x00' % (len(keep) - 1)
    t = _DISPLAY.sub(hold, text)
    if '$' in t:
        raise ValueError('inline formula not allowed (use a $$ block or words): ' + t[max(0, t.index('$') - 40):t.index('$') + 40])
    t = html.escape(t, quote=False)
    t = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', t)
    t = re.sub(r'(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])', r'<i>\1</i>', t)
    out = []
    for block in re.split(r'\n\s*\n', t.strip()):
        block = block.strip()
        m = re.fullmatch(r'\x00(\d+)\x00', block)
        if m:
            out.append('\x00%s\x00' % m.group(1)); continue
        lines = block.split('\n')
        if all(l.lstrip().startswith('- ') for l in lines):
            out.append('<ul>%s</ul>' % ''.join('<li>%s</li>' % l.lstrip()[2:] for l in lines))
        else:
            head = [l for l in lines if not l.lstrip().startswith('- ')]
            items = [l.lstrip()[2:] for l in lines if l.lstrip().startswith('- ')]
            if head: out.append('<p>%s</p>' % '<br>'.join(head))
            if items: out.append('<ul>%s</ul>' % ''.join('<li>%s</li>' % i for i in items))
    h = ''.join(out)
    # a display formula sitting in the middle of a sentence is closed out of its paragraph by the browser; keep it as its own block
    h = re.sub(r'\x00(\d+)\x00', lambda m: kxblock(keep[int(m.group(1))]), h)
    return h


_OPS = re.compile(r'=|\\approx|\\frac|\\int|\\sum|<|>|\\propto|\\to\b|\\le|\\ge|\\longrightarrow')


def fmt(text):
    """_fmt_core, but a $$ block without any relation or operator (a bare value with its unit, a symbol, a range) is set inline inside its sentence instead of breaking it."""
    keep = []

    def sub(m):
        b = m.group(1)
        if _OPS.search(b) or len(b.strip()) > 30:
            return '\n\n$$' + b + '$$\n\n'
        keep.append(b); return ' \x01%d\x01 ' % (len(keep) - 1)
    s = re.sub(r'\s*\$\$(.+?)\$\$\s*', sub, text, flags=re.S)
    s = re.sub(r'[ \t]*\n\n(?=\x01)|(?<=\x01)\n\n', ' ', s)
    h = _fmt_core(s)
    h = re.sub(r'\s*\x01(\d+)\x01\s*', lambda m: ' <span class="kx inl" data-tex="%s"></span> ' % html.escape(keep[int(m.group(1))].strip(), quote=True), h)
    return h.replace(' </p>', '</p>').replace(' ,', ',').replace(' .', '.')


def words_or_formula(a):
    """Answer cell: a string is a display formula, a pair is words (EN, VI)."""
    return a


# ---------------------------------------------------------------- exercise checks
H_PLANCK = 6.62607015e-34; C_LIGHT = 2.99792458e8; K_B = 1.380649e-23; SIGMA = 5.670374419e-8
MU_EARTH = 3.986004418e14; R_EARTH = 6371.0e3; G_ACC = 9.80665; OMEGA_EARTH = 7.2921159e-5


def close(p, q, tol=1e-6): return abs(p - q) <= tol


def rel(p, q, tol=1e-3): return abs(p - q) <= tol * abs(q)


def _namespace():
    ns = {k: getattr(math, k) for k in dir(math) if not k.startswith('_')}
    ns.update(dict(close=close, rel=rel, H_PLANCK=H_PLANCK, C_LIGHT=C_LIGHT, K_B=K_B, SIGMA=SIGMA, MU_EARTH=MU_EARTH, R_EARTH=R_EARTH, G_ACC=G_ACC, OMEGA_EARTH=OMEGA_EARTH, pi=math.pi))
    return ns


_NS = None


def run_check(e, where):
    """Evaluate the exercise's check expressions; a false result stops the build (the printed answer must be the computed one)."""
    global _NS
    if e['chk'] is None:
        return False
    for expr in ([e['chk']] if isinstance(e['chk'], str) else e['chk']):
        _NS = _NS or _namespace()
        try:
            ok = bool(eval(expr, dict(_NS)))
        except Exception as err:
            raise AssertionError('%s: check raised %r in %s\n  exercise: %s' % (where, err, expr, e['q'][:90]))
        if not ok:
            raise AssertionError('%s: check FAILED: %s\n  exercise: %s' % (where, expr, e['q'][:90]))
    return True
