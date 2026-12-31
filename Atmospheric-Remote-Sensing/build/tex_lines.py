"""Turn the plain-text formulas of the model answers into KaTeX, at build time.

The answers are written as plain Unicode text ("k_a = σ_a(λ)·n", "e^(−τ)", "NO₂ + hν → NO + O").
`to_tex` converts one such line to LaTeX in a single left-to-right scan; `render_all` renders a batch with
node + the vendored KaTeX (throwOnError). A line that KaTeX refuses simply stays plain text.
"""
import json
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
KATEX = ROOT / "site/_shared/vendor/katex/katex.min.js"

SUBC = dict(zip("₀₁₂₃₄₅₆₇₈₉₊₋ᵢₐₛₘₙₓ", "0123456789+-iasmnx"))
SUPC = dict(zip("⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻", "0123456789+-"))
GREEK = {"α": r"\alpha", "β": r"\beta", "γ": r"\gamma", "δ": r"\delta", "ε": r"\varepsilon", "θ": r"\theta", "λ": r"\lambda",
         "μ": r"\mu", "µ": r"\mu", "ν": r"\nu", "π": r"\pi", "ρ": r"\rho", "σ": r"\sigma", "τ": r"\tau", "φ": r"\varphi",
         "ω": r"\omega", "Θ": r"\Theta", "Ω": r"\Omega", "Δ": r"\Delta", "Σ": r"\sum", "Λ": r"\Lambda"}
SYM = {"−": "-", "–": r"\text{–}", "×": r"\times", "·": r"\cdot", "≈": r"\approx", "⇒": r"\Rightarrow", "→": r"\to", "∝": r"\propto",
       "≪": r"\ll", "≫": r"\gg", "∫": r"\int", "∂": r"\partial", "′": "'", "°": r"^{\circ}", "✓": r"\checkmark", "≤": r"\le",
       "≥": r"\ge", "~": r"\sim", "%": r"\%", "∞": r"\infty", "[": "[", "]": "]"}
FUNC = {"exp": r"\exp", "ln": r"\ln", "cos": r"\cos", "sin": r"\sin", "tan": r"\tan", "log": r"\log", "tr": r"\operatorname{tr}"}
ACRONYM = {"SCD", "VCD", "AMF", "DOFS", "DOAS", "OH", "NO", "CO", "AOD", "IASI", "GOME", "LOS", "TIR", "OFF", "ON", "DU", "UV", "IR",
           "NOx", "SO", "OH", "VOC", "LTE", "MODIS", "CALIOP", "AEROIASI"}
UNITS_LONG = {"cm", "km", "nm", "hPa", "nW", "eV", "kg", "DU", "ppb", "mol"}
UNITS_SHORT = {"m", "s", "h", "d", "K", "g", "W"}
STOP = {"and", "for", "at", "of", "the", "by", "in", "so", "is", "to", "on", "or", "if", "At", "In", "Check", "with", "give", "not"}
TOKEN = re.compile(r"""
    (?P<comb>[A-Za-zα-ωΑ-Ω][\u0302\u0303])
  | (?P<mum>[µμ]m\b)
  | (?P<num>\d+(?:\.\d+)?)
  | (?P<word>[A-Za-z]+)
  | (?P<usub>[₀₁₂₃₄₅₆₇₈₉₊₋ᵢₐₛₘₙₓ]+)
  | (?P<usup>[⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻]+)
  | (?P<sub>_)
  | (?P<sup>\^)
  | (?P<sp>\s+)
  | (?P<other>.)
""", re.X)


def _esc(w):
    return w.replace("%", r"\%").replace("&", r"\&").replace("#", r"\#").replace("_", r"\_").replace("$", r"\$")


def _group(s, i):
    """s[i] is '(' -> (inner, index after the matching ')')."""
    depth, j = 0, i
    while j < len(s):
        depth += (s[j] == "(") - (s[j] == ")")
        j += 1
        if depth == 0:
            return s[i + 1:j - 1], j
    return None, i


def _subscript(w):
    if w == "H₂O":
        return r"\mathrm{H_2O}"
    if re.fullmatch(r"[A-Za-z]{2,}(?:,[A-Za-z]+)?", w):
        return r"\mathrm{" + w + "}"
    return "".join(GREEK.get(c, c) for c in w)


def to_tex(line, text_ok=True):
    s = line.strip().rstrip(".")
    s = re.sub(r"(\d)e([+-]\d+)", lambda m: m.group(1) + "×10^(" + m.group(2) + ")", s)
    s = s.replace("k_BT", "k_B T").replace("α_H₂O", "α_{H₂O}")
    s = re.sub(r"_\{(H₂O)\}", r"_H₂O", s)
    out, i, n = [], 0, len(s)           # out items: (kind, latex) kind in math|text|sp
    prev_num = False
    while i < n:
        m = TOKEN.match(s, i)
        k, v = m.lastgroup, m.group(0)
        i = m.end()
        if k == "comb":
            base = GREEK.get(v[0], v[0])
            out.append(("math", ("\\tilde{" if v[1] == "\u0303" else "\\hat{") + base + "}"))
            prev_num = False
        elif k == "mum":
            out.append(("math", r"\mu\mathrm{m}"))
        elif k == "num":
            out.append(("math", v)); prev_num = True; continue
        elif k == "word":
            if v in FUNC:
                out.append(("math", FUNC[v] + ("" if v in ("tr",) else "")))
            elif v in ACRONYM:
                out.append(("math", r"\mathrm{" + v + "}"))
            elif v in UNITS_LONG or (prev_num and v in UNITS_SHORT):
                out.append(("math", (r"\," if prev_num else "") + r"\mathrm{" + v + "}"))
            elif v in UNITS_SHORT and out and out[-1][0] == "sp" and len(out) > 1 and out[-2][0] == "text":
                out.append(("math", r"\mathrm{" + v + "}"))
            elif re.fullmatch(r"d[A-Za-z]", v):
                out.append(("math", r"\mathrm{d}" + v[1]))
            elif len(v) <= 3 and v not in STOP and not (v.islower() and len(v) == 3 and text_ok):
                out.append(("math", "".join(c for c in v)))                  # product of variables
            elif re.fullmatch(r"[A-Z]{4,}", v):
                out.append(("math", r"\mathrm{" + v + "}"))
            elif text_ok:
                out.append(("text", _esc(v)))
            else:
                out.append(("math", r"\mathrm{" + v + "}"))
            prev_num = False
        elif k == "usub":
            out.append(("math", "_{" + "".join(SUBC[c] for c in v) + "}"))
        elif k == "usup":
            out.append(("math", "^{" + "".join(SUPC[c] for c in v) + "}"))
            prev_num = True
            continue
        elif k == "sub":
            mm = re.match(r"H₂O|[A-Za-zα-ωΑ-Ω0-9]+(?:,[A-Za-z]+)?", s[i:])
            w = mm.group(0) if mm else ""
            if re.fullmatch(r"[A-Za-z]+", w) and i + len(w) < n and s[i + len(w)] in "₀₁₂₃₄₅₆₇₈₉":
                w = w            # e.g. x_a₀ is not used; keep simple
            out.append(("math", "_{" + _subscript(w) + "}")); i += len(w)
        elif k == "sup":
            if i < n and s[i] == "(":
                inner, j = _group(s, i)
                out.append(("math", "^{" + to_tex(inner, False) + "}")); i = j
            else:
                mm = re.match(r"[−-]?\w+", s[i:])
                w = mm.group(0) if mm else ""
                out.append(("math", "^{" + to_tex(w, False) + "}")); i += len(w)
        elif k == "sp":
            out.append(("sp", " "))
            continue
        else:
            if v in GREEK:
                out.append(("math", GREEK[v]))
            elif v in SYM:
                out.append(("math", SYM[v]))
            elif v == "(" and text_ok:
                inner, j = _group(s, i - 1)
                words = re.findall(r"[A-Za-z]{3,}", inner or "")
                if inner is not None and len(words) >= 2 and not re.search(r"[=≈⇒→^_]", inner) and all(w.lower() not in ACRONYM for w in words if w.islower()):
                    out.append(("text", _esc("(" + inner + ")"))); i = j
                else:
                    out.append(("math", "("))
            else:
                out.append(("math", v))
            if v not in "()[]/,:":
                prev_num = False
            continue
        prev_num = False
    # merge text words separated by spaces / commas into a single \text{...}
    merged, j = [], 0
    while j < len(out):
        kind, val = out[j]
        if kind == "text":
            buf = val
            j += 1
            while j < len(out):
                if out[j][0] == "math" and out[j][1] in (",", ":") and not (j + 1 < len(out) and out[j + 1][0] in ("text",)) and not (j + 2 < len(out) and out[j + 1][0] == "sp" and out[j + 2][0] == "text"):
                    buf += out[j][1]; j += 1
                elif out[j][0] == "sp" and j + 1 < len(out) and out[j + 1][0] == "text":
                    buf += " " + out[j + 1][1]; j += 2
                elif out[j][0] == "math" and out[j][1] in (",", ":", "/") and j + 1 < len(out) and out[j + 1][0] in ("text", "sp"):
                    k2 = j + 1
                    if out[k2][0] == "sp" and k2 + 1 < len(out) and out[k2 + 1][0] == "text":
                        buf += out[j][1] + " " + out[k2 + 1][1]; j = k2 + 2
                    elif out[k2][0] == "text":
                        buf += out[j][1] + out[k2][1]; j = k2 + 1
                    else:
                        break
                else:
                    break
            merged.append(("text", (r"\quad " if buf.startswith("(") and merged else "") + r"\text{" + buf + "}"))
            continue
        merged.append((kind, val))
        j += 1
    res = []
    for idx, (kind, val) in enumerate(merged):
        if kind == "sp":
            nxt = merged[idx + 1] if idx + 1 < len(merged) else ("", "")
            prv = merged[idx - 1] if idx else ("", "")
            if "text" in (nxt[0], prv[0]):
                res.append(r"\ ")
            elif prv[1][-1:].isdigit() and nxt[1][:1].isdigit():
                res.append(r"\; ")
            elif prv[1].startswith(r"\mathrm{") and nxt[1][:1] not in ("_", "^", "(", ")", "=", "+", "-", "/", ",") + ("",):
                res.append(r"\; ")
        else:
            res.append(val + " ")
    return "".join(res).strip()


def render_all(tex_list):
    """-> list of HTML strings (or None where KaTeX refuses), one node call for the whole batch."""
    if not tex_list or not KATEX.exists():
        return [None] * len(tex_list)
    js = ("const k=require(process.argv[1]);const a=JSON.parse(require('fs').readFileSync(0,'utf8'));"
          "console.log(JSON.stringify(a.map(t=>{try{return k.renderToString(t,{throwOnError:true,strict:'ignore'})}catch(e){return null}})))")
    try:
        r = subprocess.run(["node", "-e", js, str(KATEX)], input=json.dumps(tex_list), capture_output=True, text=True, timeout=60)
        return json.loads(r.stdout)
    except Exception:
        return [None] * len(tex_list)
