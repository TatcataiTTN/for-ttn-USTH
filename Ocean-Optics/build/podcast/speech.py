# -*- coding: utf-8 -*-
"""Turns a walkthrough script (EN or VI, with $$ formula blocks, Unicode units and symbols) into plain speech text for the text-to-speech voice.
Display equations are not read (the slide shows them; one short phrase says so); value-and-unit fragments are read in words."""
import re

SUP = {'⁰': '0', '¹': '1', '²': '2', '³': '3', '⁴': '4', '⁵': '5', '⁶': '6', '⁷': '7', '⁸': '8', '⁹': '9', '⁻': '-'}
NUMW_EN = {'0': 'zero', '1': 'one', '2': 'two', '3': 'three', '4': 'four', '5': 'five', '6': 'six', '7': 'seven', '8': 'eight', '9': 'nine', '10': 'ten', '11': 'eleven', '12': 'twelve', '13': 'thirteen', '14': 'fourteen', '15': 'fifteen', '16': 'sixteen', '17': 'seventeen', '18': 'eighteen', '19': 'nineteen', '20': 'twenty'}
NUMW_VI = {'0': 'không', '1': 'một', '2': 'hai', '3': 'ba', '4': 'bốn', '5': 'năm', '6': 'sáu', '7': 'bảy', '8': 'tám', '9': 'chín', '10': 'mười', '11': 'mười một', '12': 'mười hai', '13': 'mười ba', '14': 'mười bốn', '15': 'mười lăm', '16': 'mười sáu', '17': 'mười bảy', '18': 'mười tám', '19': 'mười chín', '20': 'hai mươi'}
GREEK = {'α': 'alpha', 'β': 'beta', 'γ': 'gamma', 'δ': 'delta', 'Δ': 'delta', 'ε': 'epsilon', 'η': 'eta', 'θ': 'theta', 'κ': 'kappa', 'λ': 'lambda', 'μ': 'mu', 'µ': 'micro', 'ν': 'nu', 'ξ': 'xi', 'π': 'pi', 'ρ': 'rho', 'σ': 'sigma', 'τ': 'tau', 'φ': 'phi', 'χ': 'chi', 'ψ': 'psi', 'ω': 'omega', 'Ω': 'omega', 'Φ': 'phi', 'Σ': 'sum'}
ABBR = {'IOPs': 'I O Ps', 'IOP': 'I O P', 'AOPs': 'A O Ps', 'AOP': 'A O P', 'VSF': 'V S F', 'CDOM': 'C D O M', 'NAP': 'N A P', 'POC': 'P O C', 'PIC': 'P I C', 'SPM': 'S P M', 'DOC': 'D O C', 'BGC': 'B G C', 'ADCP': 'A D C P', 'CTD': 'C T D', 'RTE': 'R T E',
        'SST': 'S S T', 'ECV': 'E C V', 'HPLC': 'H P L C', 'PAR': 'par', 'OC4': 'O C four', 'OC3': 'O C three', 'NDWI': 'N D W I', 'MNDWI': 'modified N D W I', 'TOA': 'top of atmosphere', 'AUV': 'A U V', 'AUVs': 'A U Vs', 'UV': 'ultraviolet', 'NIR': 'near infrared', 'SWIR': 'short wave infrared',
        'LOG': 'L O G', 'USTH': 'U S T H', 'Rrs': 'R r s', 'Kd': 'K d', 'Lw': 'L w', 'Ed': 'E d', 'Lu': 'L u', 'DCM': 'D C M', 'XBT': 'X B T', 'RMSE': 'R M S E', 'GIOP': 'G I O P', 'MERIS': 'meris', 'MODIS': 'modis', 'SeaWiFS': 'sea wifs', 'CZCS': 'C Z C S', 'VIIRS': 'viers', 'POLDER': 'polder',
        'SMOS': 'smos', 'ESA': 'E S A', 'NASA': 'nasa', 'Chl': 'chlorophyll', 'Chla': 'chlorophyll a', 'ENSO': 'enso', 'FLIP': 'flip', 'COOL': 'cool', 'SeaBASS': 'sea bass', 'OWC': 'O W C', 'NCP': 'N C P', 'MLD': 'M L D', 'GSD': 'G S D', 'SAR': 'S A R', 'SSH': 'S S H', 'LEO': 'L E O', 'GEO': 'G E O'}
UNIT_EN = [(r'µmol\s*m⁻²\s*s⁻¹', 'micromoles per square metre per second'), (r'µmol', 'micromoles'), (r'µM\b', 'micromolar'), (r'\bkg\b', 'kilograms'), (r'\bg\s*kg⁻¹', 'grams per kilogram'), (r'cm\s*s⁻¹', 'centimetres per second'), (r'\bcm/s\b', 'centimetres per second'), (r'\bGHz\b', 'gigahertz'), (r'\bMHz\b', 'megahertz'), (r'\bdpi\b', 'dots per inch'), (r'(?<=\d)\s*K\b', ' kelvin'), (r'(?<=\d)\s*m\b', ' metres'), (r'(?<=\d)\s*ml\b', ' millilitres'), (r'(?<=\d)\s*h\b', ' hours'), (r'(?<=\d)\s*s\b', ' seconds'), (r'\bkm\s*h⁻¹', 'kilometres per hour'), (r'm²\s*mg⁻¹', 'square metres per milligram'), (r'm²\s*g⁻¹', 'square metres per gram'), (r'mg\s*C\s*m⁻³', 'milligrams of carbon per cubic metre'), (r'mg\s*m⁻³', 'milligrams per cubic metre'), (r'g\s*m⁻³', 'grams per cubic metre'), (r'W\s*m⁻²\s*sr⁻¹\s*nm⁻¹', 'watts per square metre per steradian per nanometre'),
           (r'W\s*m⁻²\s*nm⁻¹', 'watts per square metre per nanometre'), (r'W\s*m⁻²', 'watts per square metre'), (r'm⁻¹\s*sr⁻¹', 'per metre per steradian'), (r'sr⁻¹', 'per steradian'), (r'nm⁻¹', 'per nanometre'), (r'm⁻¹', 'per metre'), (r'm⁻²', 'per square metre'), (r'm⁻³', 'per cubic metre'), (r'cm⁻³', 'per cubic centimetre'),
           (r'km²', 'square kilometres'), (r'm²', 'square metres'), (r'm³', 'cubic metres'), (r'µm', 'micrometres'), (r'μm', 'micrometres'), (r'\bnm\b', 'nanometres'), (r'\bkm/h\b', 'kilometres per hour'), (r'\bkm/s\b', 'kilometres per second'), (r'\bm/s\b', 'metres per second'), (r'm s⁻¹', 'metres per second'), (r'cm s⁻¹', 'centimetres per second'), (r'\bkm\b', 'kilometres'), (r'\bcm\b', 'centimetres'), (r'\bmg\b', 'milligrams'), (r'\bppt\b', 'parts per thousand'), (r'°C', 'degrees Celsius'), (r'\bkm²', 'square kilometres')]
UNIT_VI = [(a, b) for a, b in [(r'µmol\s*m⁻²\s*s⁻¹', 'micrômol trên mét vuông trên giây'), (r'µmol', 'micrômol'), (r'µM\b', 'micrô mol trên lít'), (r'\bkg\b', 'kilôgam'), (r'\bg\s*kg⁻¹', 'gam trên kilôgam'), (r'cm\s*s⁻¹', 'xentimét trên giây'), (r'\bcm/s\b', 'xentimét trên giây'), (r'\bGHz\b', 'gigahéc'), (r'\bMHz\b', 'megahéc'), (r'\bdpi\b', 'điểm trên inch'), (r'(?<=\d)\s*K\b', ' kelvin'), (r'(?<=\d)\s*m\b', ' mét'), (r'(?<=\d)\s*ml\b', ' mililit'), (r'(?<=\d)\s*h\b', ' giờ'), (r'(?<=\d)\s*s\b', ' giây'), (r'\bkm\s*h⁻¹', 'kilômét trên giờ'), (r'm²\s*mg⁻¹', 'mét vuông trên miligam'), (r'm²\s*g⁻¹', 'mét vuông trên gam'), (r'mg\s*C\s*m⁻³', 'miligam carbon trên mét khối'), (r'mg\s*m⁻³', 'miligam trên mét khối'), (r'g\s*m⁻³', 'gam trên mét khối'), (r'W\s*m⁻²\s*sr⁻¹\s*nm⁻¹', 'oát trên mét vuông trên steradian trên nanômét'),
           (r'W\s*m⁻²\s*nm⁻¹', 'oát trên mét vuông trên nanômét'), (r'W\s*m⁻²', 'oát trên mét vuông'), (r'm⁻¹\s*sr⁻¹', 'trên mét trên steradian'), (r'sr⁻¹', 'trên steradian'), (r'nm⁻¹', 'trên nanômét'), (r'm⁻¹', 'trên mét'), (r'm⁻²', 'trên mét vuông'), (r'm⁻³', 'trên mét khối'), (r'cm⁻³', 'trên xentimét khối'),
           (r'km²', 'kilômét vuông'), (r'm²', 'mét vuông'), (r'm³', 'mét khối'), (r'µm', 'micrômét'), (r'μm', 'micrômét'), (r'\bnm\b', 'nanômét'), (r'\bkm/h\b', 'kilômét trên giờ'), (r'\bkm/s\b', 'kilômét trên giây'), (r'\bm/s\b', 'mét trên giây'), (r'm s⁻¹', 'mét trên giây'), (r'cm s⁻¹', 'xentimét trên giây'), (r'\bkm\b', 'kilômét'), (r'\bcm\b', 'xentimét'), (r'\bmg\b', 'miligam'), (r'\bppt\b', 'phần nghìn'), (r'°C', 'độ Xê')]]


def _sup_num(s):
    return ''.join(SUP.get(c, c) for c in s)


def sci(m, lang):
    sign, digits = ('-' if '⁻' in m.group(1) else ''), ''.join(c for c in _sup_num(m.group(1)) if c.isdigit())
    if lang == 'en':
        return ' times ten to the %s%s ' % ('minus ' if sign else '', NUMW_EN.get(digits, digits))
    return ' nhân mười mũ %s%s ' % ('âm ' if sign else '', NUMW_VI.get(digits, digits))


def _usup(m):
    s = m.group(1)
    return ''.join({'-': '⁻', '0': '⁰', '1': '¹', '2': '²', '3': '³', '4': '⁴', '5': '⁵', '6': '⁶', '7': '⁷', '8': '⁸', '9': '⁹'}.get(c, c) for c in s)


def latex_words(b, lang):
    """A value-and-unit LaTeX fragment (operator free) rewritten with Unicode powers; the unit rules of speech() then read it."""
    t = b
    t = re.sub(r'\\(mathrm|text|mathit)\{', '{', t)
    t = re.sub(r'\\(,|;|:|!|\ |quad|qquad)', ' ', t)
    t = re.sub(r'\^\{(-?\d+\.\d+)\}', lambda m: (' to the power ' if lang == 'en' else ' mũ ') + m.group(1) + ' ', t)
    t = re.sub(r'\^\{(-?\d+)\}', _usup, t); t = re.sub(r'\^(-?\d)', _usup, t)
    t = t.replace('\\propto', ' proportional to ' if lang == 'en' else ' tỉ lệ với ').replace('\\circ', ' degrees ' if lang == 'en' else ' độ ')
    t = t.replace('\\times', '×').replace('\\approx', '≈').replace('\\pm', '±')
    t = re.sub(r'\\([a-zA-Z]+)', lambda m: {'mu': 'µ', 'beta': 'β', 'lambda': 'λ', 'theta': 'θ', 'gamma': 'γ', 'xi': 'ξ', 'pi': 'π', 'rho': 'ρ', 'sigma': 'σ', 'eta': 'η', 'delta': 'δ'}.get(m.group(1), ' %s ' % m.group(1)), t)
    t = t.replace('{', ' ').replace('}', ' ').replace('_', ' ')
    return re.sub(r'\s+', ' ', t).strip()


HEAVY = re.compile(r'\\frac|\\int|\\sum|\\begin|\\sqrt|\\exp|\\ln|\\tanh|\\left|\\cos|\\sin')
OPS = re.compile(r'=|\\approx|\\frac|\\int|\\sum|<|>|\\propto|\\to\b|\\le|\\ge|\\longrightarrow')
def relation_words(t, lang):
    en = lang == 'en'
    t = t.replace('≈', ' approximately ' if en else ' xấp xỉ ').replace('=', ' equals ' if en else ' bằng ').replace('+', ' plus ' if en else ' cộng ')
    t = t.replace('<', ' less than ' if en else ' nhỏ hơn ').replace('>', ' greater than ' if en else ' lớn hơn ')
    t = re.sub(r'(?<=[\w)])\s+-\s+(?=[\w(])', ' minus ' if en else ' trừ ', t)
    return t


PH_EN = '(the equation is shown on the slide)'
PH_VI = '(công thức được hiển thị trên slide)'


def preclean(t, lang):
    en = lang == 'en'
    t = re.sub(r'https?://\S+', 'a web address' if en else 'một địa chỉ web', t)
    MON = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'] if en else ['tháng một', 'tháng hai', 'tháng ba', 'tháng tư', 'tháng năm', 'tháng sáu', 'tháng bảy', 'tháng tám', 'tháng chín', 'tháng mười', 'tháng mười một', 'tháng mười hai']
    def dt(m):
        y, mo, d = m.group(1), int(m.group(2)), int(m.group(3))
        return ('%s %d, %s' % (MON[mo - 1], d, y)) if en else ('ngày %d %s năm %s' % (d, MON[mo - 1], y))
    t = re.sub(r'\b(\d{4})[/-](\d{2})[/-](\d{2})\b', dt, t)
    t = re.sub(r'(\d+)\s*°\s*([NSEW])\b', lambda m: '%s %s %s' % (m.group(1), 'degrees' if en else 'độ', {'N': 'north' if en else 'bắc', 'S': 'south' if en else 'nam', 'E': 'east' if en else 'đông', 'W': 'west' if en else 'tây'}[m.group(2)]), t)
    t = re.sub(r'\bR/V\b', 'research vessel' if en else 'tàu nghiên cứu', t)
    t = re.sub(r'(?<=[A-Za-z])/(?=[A-Z][a-z])', ' ' if en else ' ', t)
    t = re.sub(r'(?<=[a-z])/(?=[A-Z][a-z])', ' ', t)
    t = t.replace('\u2019', "'").replace('“', '').replace('”', '')
    return t


def speech(text, lang):
    """Plain speech text of one script."""
    text = preclean(text, lang)
    dropped = [0]

    def blk(m):
        b = m.group(1)
        if HEAVY.search(b) or len(b.strip()) > 60:
            dropped[0] += 1
            return ' \x02 '
        return ' ' + relation_words(latex_words(b, lang), lang) + ' '
    t = re.sub(r'\$\$(.+?)\$\$', blk, text, flags=re.S)
    t = re.sub(r':\s*\x02', '. \x02', t)
    t = re.sub(r'(\s*\x02\s*)+', ' \x02 ', t)
    t = t.replace('**', '').replace('*', '')
    t = re.sub(r'^\s*-\s+', '', t, flags=re.M)
    seen = [0]

    def ph(m):
        seen[0] += 1
        return (PH_EN if lang == 'en' else PH_VI) if seen[0] == 1 else ''
    t = re.sub(r'\x02', ph, t)
    t = t.replace('\x02', '')
    for pat, w in (UNIT_EN if lang == 'en' else UNIT_VI):
        t = re.sub(pat, ' ' + w + ' ', t)
    t = re.sub(r'×\s*10([⁻⁰¹²³⁴⁵⁶⁷⁸⁹]+)', lambda m: sci(m, lang), t)
    t = re.sub(r'10([⁻⁰¹²³⁴⁵⁶⁷⁸⁹]+)', lambda m: (' ten to the ' if lang == 'en' else ' mười mũ ') + ('minus ' if '⁻' in m.group(1) and lang == 'en' else ('âm ' if '⁻' in m.group(1) else '')) + ''.join(c for c in _sup_num(m.group(1)) if c.isdigit()), t)
    t = re.sub(r'(\d)\s*×\s*(\d)', lambda m: '%s times %s' % (m.group(1), m.group(2)) if lang == 'en' else '%s nhân %s' % (m.group(1), m.group(2)), t)
    t = re.sub(r'([A-Za-z])²', lambda m: m.group(1) + (' squared' if lang == 'en' else ' bình phương'), t)
    t = re.sub(r'([A-Za-z])³', lambda m: m.group(1) + (' cubed' if lang == 'en' else ' lập phương'), t)
    t = re.sub(r'(\d)\s*%', lambda m: m.group(1) + (' percent' if lang == 'en' else ' phần trăm'), t)
    t = re.sub(r'(\d)\s*°', lambda m: m.group(1) + (' degrees' if lang == 'en' else ' độ'), t)
    t = t.replace('°', ' degrees ' if lang == 'en' else ' độ ')
    t = re.sub(r'(\d)\s*[–-]\s*(\d)', lambda m: m.group(1) + (' to ' if lang == 'en' else ' đến ') + m.group(2), t)
    t = re.sub(r'−\s*(\d)', lambda m: (' minus ' if lang == 'en' else ' âm ') + m.group(1), t)
    for a, b in (('≈', ' approximately ' if lang == 'en' else ' xấp xỉ '), ('±', ' plus or minus ' if lang == 'en' else ' cộng trừ '), ('≥', ' at least ' if lang == 'en' else ' lớn hơn hoặc bằng '), ('≤', ' at most ' if lang == 'en' else ' nhỏ hơn hoặc bằng '),
                 ('→', ' gives ' if lang == 'en' else ' cho '), ('∝', ' proportional to ' if lang == 'en' else ' tỉ lệ với '), ('∫', ' the integral of ' if lang == 'en' else ' tích phân của '), ('Σ', ' the sum of ' if lang == 'en' else ' tổng của '),
                 ('×', ' times ' if lang == 'en' else ' nhân '), ('·', ', '), ('‖', ' '), ('✓', ''), ('★', '')):
        t = t.replace(a, b)
    for k, v in GREEK.items(): t = t.replace(k, ' %s ' % v)
    t = re.sub(r'\b([A-Za-z])_([A-Za-z]{1,3})\b', lambda m: '%s %s' % (m.group(1), ' '.join(m.group(2).upper()) if len(m.group(2)) <= 3 and m.group(2).lower() not in ('phy', 'ph', 'cdom', 'nap', 'cdm', 'sol', 'obs', 'pred') else m.group(2)), t)
    t = re.sub(r'\b([A-Za-z])_([A-Za-z]+)\b', lambda m: '%s %s' % (m.group(1), m.group(2)), t)
    t = re.sub(r'\b([A-Za-z])\*_?', r'\1 star ', t) if lang == 'en' else re.sub(r'\b([A-Za-z])\*_?', r'\1 sao ', t)
    AB = dict(ABBR)
    if lang == 'vi': AB.update({'UV': 'tử ngoại', 'NIR': 'cận hồng ngoại', 'SWIR': 'hồng ngoại sóng ngắn', 'TOA': 'đỉnh khí quyển', 'OC4': 'O C bốn', 'OC3': 'O C ba', 'MNDWI': 'M N D W I cải tiến', 'PAR': 'bức xạ quang hợp'})
    for k in sorted(AB, key=len, reverse=True): t = re.sub(r'\b%s\b' % re.escape(k), AB[k], t)
    t = t.replace('_', ' ').replace('^', ' ').replace('/', ' per ' if lang == 'en' else ' trên ')
    t = re.sub(r'\s+([.,;:!?])', r'\1', t)
    t = re.sub(r'\s+', ' ', t).strip()
    return t
