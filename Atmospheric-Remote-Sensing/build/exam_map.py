# -*- coding: utf-8 -*-
"""EXAM MAP: single source of truth that ties the eight real exam questions of last year to the slides of the lecture master (233 pages) and to the lecture outline (slide 4).
For every question: its required parts (read from the question and from the model answers of the question bank), and for each part the slides that supply the answer:
  ESSENTIAL  = the slide carries a piece of the answer; it must be rated three stars (ultimate.py asserts this);
  SUPPORTING = it illustrates, extends or gives an example of the same idea (not needed to write the answer).
UPGRADES lists the slides that were rated 2 or 1 stars in the lecture scripts and are essential, so they were raised to 3 stars (field v of S(...) in build/lectures/ars_W*.py).
CONSIDERED lists slides that looked like candidates and were kept at their level, with the reason.
OUTLINE splits the outline of slide 4 into finer nodes, each with the page range it covers (the deck builds the links from it)."""

# question -> (title EN, title VI, [parts]); part = (title EN, title VI, essential slides, supporting slides)
QUESTIONS = {
    1: (("Sinks and lifetime of air pollutants", "Bể hấp thụ và thời gian sống của chất ô nhiễm"), [
        (("Sinks: the processes that remove a pollutant", "Bể hấp thụ: các quá trình loại bỏ chất ô nhiễm"), [15, 37, 40], [14]),
        (("Reading the lifetime from a map: plume length ≈ wind × lifetime", "Đọc thời gian sống từ bản đồ: độ dài vệt khói ≈ gió × thời gian sống"), [17, 38, 39], [41, 43, 47, 52]),
        (("Orders of magnitude: hours (NO₂), two months (CO), ten years (CH₄)", "Bậc độ lớn: giờ (NO₂), hai tháng (CO), mười năm (CH₄)"), [38, 49, 50], [43, 47, 51]),
    ]),
    2: (("Light–matter interaction: absorption, emission, scattering", "Tương tác ánh sáng – vật chất: hấp thụ, phát xạ, tán xạ"), [
        (("Absorption: Beer–Lambert and optical depth", "Hấp thụ: định luật Beer–Lambert và độ dày quang học"), [82, 100], [74, 76, 102, 103, 104, 106]),
        (("Emission: black body and the Planck function", "Phát xạ: vật đen và hàm Planck"), [64, 65], [75]),
        (("Scattering: size parameter, Rayleigh, Mie, phase function, efficiency", "Tán xạ: tham số kích thước, Rayleigh, Mie, hàm pha, hiệu suất"), [84, 86, 87, 88, 90], [83, 89, 91]),
        (("Putting it together: the budget of photons and the RTE", "Tổng hợp: cân bằng photon và phương trình truyền bức xạ"), [81, 96, 97], [98, 99]),
    ]),
    3: (("Passive measurement: column and profile of a trace gas", "Đo thụ động: cột tổng và profile của khí vết"), [
        (("The quantity measured: radiance and its spectrum", "Đại lượng đo được: bức xạ và phổ của nó"), [55, 56, 62, 69], [70, 75]),
        (("Total column: DOAS, slant to vertical column (AMF)", "Cột tổng: DOAS, cột xiên sang cột thẳng đứng (AMF)"), [109, 110, 111, 112], [122]),
        (("Vertical profile: fit the spectra, cost function, Jacobians, kernels", "Profile thẳng đứng: khớp phổ, hàm chi phí, Jacobian, hạt nhân"), [109, 113, 115, 117, 118], [116, 123, 124]),
        (("Where the vertical information comes from", "Thông tin độ cao đến từ đâu"), [103, 106, 114, 127, 130], [72, 104, 134]),
    ]),
    4: (("Pointing geometries: nadir, limb, occultation", "Hình học quan sát: thiên đỉnh, rìa khí quyển, che khuất"), [
        (("Nadir: advantages and limits", "Thiên đỉnh (nadir): ưu và nhược điểm"), [67], [66, 68, 69, 75]),
        (("Limb emission and solar occultation: advantages and limits", "Rìa khí quyển và che khuất Mặt Trời: ưu và nhược điểm"), [78], [79, 119]),
        (("Comparison: maps versus profiles, coverage and vertical resolution", "So sánh: bản đồ và profile, độ phủ và độ phân giải đứng"), [58], [55, 59, 61, 77, 120]),
    ]),
    5: (("Sensitivity: the averaging kernel", "Độ nhạy: hạt nhân trung bình"), [
        (("The quantity: A = GK and the degrees of freedom", "Đại lượng: A = GK và bậc tự do"), [118, 121], [115, 117]),
        (("Ideal case: A = I, one spike per altitude", "Trường hợp lý tưởng: A = I, một đỉnh nhọn mỗi độ cao"), [118], [119]),
        (("Realistic case: nadir ozone profile, broad overlapping kernels", "Trường hợp thực tế: profile ozone nadir, hạt nhân rộng và chồng lấn"), [120, 121, 134], [116, 143, 144]),
    ]),
    6: (("Aerosols from passive sensors", "Aerosol từ cảm biến thụ động"), [
        (("At least three properties: AOD, Ångström exponent, absorption (AAI)", "Ít nhất ba tính chất: AOD, số mũ Ångström, hấp thụ (AAI)"), [154, 155, 157, 158, 159, 165, 167], [152, 156, 160, 184]),
        (("Principle: TOA reflectance, surface, look-up tables, inversion", "Nguyên lý: phản xạ TOA, bề mặt, bảng tra, nghịch đảo"), [168, 169, 173, 174], [164, 170, 171, 172, 180, 181, 182]),
        (("Passive versus active: advantages and limits", "Thụ động và chủ động: ưu và nhược điểm"), [58, 61], [59, 176, 225]),
    ]),
    7: (("Regimes of scattering by particles", "Các chế độ tán xạ ánh sáng bởi hạt"), [
        (("Size parameter and the three regimes", "Tham số kích thước và ba chế độ"), [84, 91], [83]),
        (("Rayleigh, Mie and geometric optics: how each behaves", "Rayleigh, Mie và quang hình học: mỗi chế độ ứng xử ra sao"), [86, 87, 88, 90], [89, 92, 93]),
        (("Coarse aerosol in visible light: upper Mie, nearly wavelength independent", "Aerosol thô ở ánh sáng khả kiến: Mie trên, gần như không phụ thuộc bước sóng"), [90, 91, 159], [89]),
    ]),
    8: (("Aerosol altitude from space", "Độ cao aerosol từ không gian"), [
        (("Thermal infrared: emission at the layer temperature, thermal contrast", "Hồng ngoại nhiệt: phát xạ ở nhiệt độ lớp, tương phản nhiệt"), [186, 187, 188, 189], [9, 10, 64, 65, 75, 76, 190, 193, 194, 195, 196, 197, 198]),
        (("Near infrared: the O₂ A band, shorter photon path for a higher layer", "Cận hồng ngoại: dải A của O₂, đường đi photon ngắn hơn khi lớp cao hơn"), [200, 201, 202], [164, 203, 204, 205]),
    ]),
}

# slide -> (questions, why it is essential). Raised from 2 or 1 stars to 3 stars.
UPGRADES = {
    38: ((1,), "says it directly: NO₂ lives hours to one day, so its map looks like the emissions; the first step of reading a lifetime from a map",
         "nói thẳng: NO₂ sống vài giờ đến một ngày nên bản đồ giống bản đồ phát thải; bước đầu để đọc thời gian sống từ bản đồ"),
    39: ((1,), "the rule used in the answer: plume length ≈ wind speed × lifetime",
         "quy tắc dùng trong câu trả lời: độ dài vệt khói ≈ tốc độ gió × thời gian sống"),
    91: ((7,), "the one plot of the three regimes (Rayleigh, Mie, Fresnel/geometric) against particle radius, with the wavelength dependence of each",
         "đồ thị duy nhất của ba chế độ (Rayleigh, Mie, Fresnel/quang hình học) theo bán kính hạt, kèm sự phụ thuộc bước sóng của từng chế độ"),
    109: ((3,), "the dividing line of the answer: total column with DOAS, profile with optimal estimation",
          "ranh giới của câu trả lời: cột tổng bằng DOAS, profile bằng ước lượng tối ưu"),
    113: ((3,), "the principle of the profile retrieval: adjust the profile until calculated and measured spectra match",
          "nguyên lý lấy lại profile: chỉnh profile cho tới khi phổ tính và phổ đo khớp nhau"),
    114: ((3,), "answers 'where does the vertical information come from': the total is easy, the shape hides in small differences of line shape",
          "trả lời 'thông tin độ cao đến từ đâu': tổng thì dễ, hình dạng nằm trong khác biệt nhỏ của dạng vạch"),
    169: ((6,), "the retrieval principle and its main limit: two unknowns (surface and atmosphere), hence dark targets",
          "nguyên lý lấy lại và giới hạn chính: hai ẩn số (bề mặt và khí quyển), vì thế dùng mục tiêu tối"),
    173: ((6,), "how aerosol properties are derived from the measured reflectance: pre-computed look-up tables",
          "cách suy ra tính chất aerosol từ phản xạ đo được: bảng tra tính trước"),
}

# looked like candidates, kept at their level
CONSIDERED = {
    79: "an example (ACE-FTS) of what slide 78 already draws and states for occultation",
    119: "an example of near-ideal kernels; the ideal case A = I is stated on slide 118",
    156: "a plot of the single-scattering albedo, which slide 155 defines",
    89: "the rainbow: an example of the geometric regime that slides 84 and 91 define",
    83: "motivation for the size parameter of slide 84",
    66: "orbits are not a pointing geometry",
    41: "an application of the NO₂ lifetime (trend), not part of reading it",
    43: "ozone map: a contrast case, the answer works without it",
    47: "an SO₂ example; no lifetime is stated on the slide",
    52: "an NH₃ example of point sources, not of a lifetime",
    193: "case study of altitude, shows results of the method of 186–189",
    194: "case study of altitude, shows results of the method of 186–189",
    203: "same structure as AEROIASI applied to the O₂ A band; the principle is on 200–202",
    164: "context: how aerosol types change the TOA reflectance",
    171: "surface reflectance examples for the dark-target idea of slide 169",
    176: "a map with typical AOD values, not a step of the method",
    72: "wavelength choice, general",
    75: "an example of a nadir IR spectrum",
    76: "gas transmittances in the IR, background",
    101: "natural broadening is negligible next to Doppler and pressure broadening",
    105: "summary of 102–104",
    107: "databases, background",
    92: "sky and clouds: the examples are in the model answer of the mock exam, not in the real question",
    93: "sky and clouds: the examples are in the model answer of the mock exam, not in the real question",
}

# The outline of slide 4, split finer. Node = (id, English, Vietnamese, first page, last page, children)
OUTLINE = [
    ("O1", "Atmospheres and sounding", "Khí quyển và thăm dò", 1, 79, [
        ("O1.0", "Title, the laboratory, the outline", "Tiêu đề, phòng thí nghiệm, dàn ý", 1, 4, []),
        ("O1.1", "Generalities", "Những điều chung", 5, 17, [
            ("O1.1a", "Pressure, temperature, layers, circulation", "Áp suất, nhiệt độ, các lớp, hoàn lưu", 5, 12, []),
            ("O1.1b", "Composition, units and the budget of a species", "Thành phần, đơn vị và cân bằng của một chất", 13, 17, []),
        ]),
        ("O1.2", "Important issues concerning the Earth atmosphere", "Các vấn đề quan trọng của khí quyển Trái Đất", 18, 52, [
            ("O1.2a", "Stratospheric ozone and the ozone hole", "Ozone tầng bình lưu và lỗ thủng ozone", 18, 23, []),
            ("O1.2b", "Climate change and greenhouse gases", "Biến đổi khí hậu và khí nhà kính", 24, 35, []),
            ("O1.2c", "Troposphere: processes, NO₂ and the sinks example", "Tầng đối lưu: các quá trình, NO₂ và ví dụ về bể hấp thụ", 36, 41, []),
            ("O1.2d", "Tropospheric ozone: production and regimes", "Ozone tầng đối lưu: sự sinh ra và các chế độ", 42, 46, []),
            ("O1.2e", "SO₂, HONO, CO, CH₄ and NH₃: lifetimes and sources", "SO₂, HONO, CO, CH₄ và NH₃: thời gian sống và nguồn", 47, 52, []),
        ]),
        ("O1.3", "Remote sensing", "Viễn thám", 53, 79, [
            ("O1.3a", "Principle: passive and active, the retrieval scheme", "Nguyên lý: thụ động và chủ động, sơ đồ lấy lại", 53, 62, []),
            ("O1.3b", "Sources of radiation and the Planck function", "Nguồn bức xạ và hàm Planck", 63, 65, []),
            ("O1.3c", "Orbits, nadir geometry and the spectra seen from space", "Quỹ đạo, hình học nadir và các phổ nhìn từ không gian", 66, 77, []),
            ("O1.3d", "Limb and occultation geometry", "Hình học rìa khí quyển và che khuất", 78, 79, []),
        ]),
    ]),
    ("O2", "Processing of observations", "Xử lý quan sát", 80, 124, [
        ("O2.1", "Radiative transfer", "Truyền bức xạ", 80, 107, [
            ("O2.1a", "Budget of photons and Beer–Lambert's law", "Cân bằng photon và định luật Beer–Lambert", 80, 82, []),
            ("O2.1b", "Scattering: size parameter, Rayleigh, Mie, efficiency", "Tán xạ: tham số kích thước, Rayleigh, Mie, hiệu suất", 83, 95, []),
            ("O2.1c", "The radiative transfer equation and optical depth", "Phương trình truyền bức xạ và độ dày quang học", 96, 100, []),
            ("O2.1d", "Line profiles and spectroscopic databases", "Dạng vạch phổ và cơ sở dữ liệu quang phổ", 101, 107, []),
        ]),
        ("O2.2", "Inversion methods", "Các phương pháp nghịch đảo", 108, 124, [
            ("O2.2a", "Retrieval overview and DOAS: the total column", "Tổng quan lấy lại và DOAS: cột tổng", 108, 112, []),
            ("O2.2b", "Profile retrieval: fit the spectra, cost function", "Lấy lại profile: khớp phổ, hàm chi phí", 113, 116, []),
            ("O2.2c", "Jacobians, averaging kernels, DOFS and errors", "Jacobian, hạt nhân trung bình, bậc tự do và sai số", 117, 121, []),
            ("O2.2d", "Species retrieved in the UV-visible and the infrared", "Các chất lấy lại ở UV-khả kiến và hồng ngoại", 122, 124, []),
        ]),
    ]),
    ("O3", "Satellite passive observation", "Quan sát thụ động từ vệ tinh", 125, 205, [
        ("O3.1", "Ozone (state of the art, then new methods)", "Ozone (hiện trạng, rồi phương pháp mới)", 125, 151, [
            ("O3.1a", "State of the art: UV, thermal infrared, IASI and GOME-2", "Hiện trạng: UV, hồng ngoại nhiệt, IASI và GOME-2", 125, 138, []),
            ("O3.1b", "New method: the multispectral IASI+GOME-2 retrieval", "Phương pháp mới: lấy lại đa phổ IASI+GOME-2", 139, 146, []),
            ("O3.1c", "Pollution episodes: comparison with CHIMERE", "Các đợt ô nhiễm: so với CHIMERE", 147, 151, []),
        ]),
        ("O3.2", "Aerosols", "Aerosol", 152, 205, [
            ("O3.2a", "Aerosol optical properties: size, AOD, Ångström", "Tính chất quang học của aerosol: kích thước, AOD, Ångström", 152, 162, []),
            ("O3.2b", "UV-visible: absorbing aerosol index and AOD retrieval", "UV-khả kiến: chỉ số aerosol hấp thụ và lấy lại AOD", 163, 178, []),
            ("O3.2c", "Polarisation of light", "Phân cực của ánh sáng", 179, 184, []),
            ("O3.2d", "Thermal infrared: AEROIASI, 3D dust", "Hồng ngoại nhiệt: AEROIASI, bụi 3D", 185, 198, []),
            ("O3.2e", "Near infrared: the O₂ A band, AEROS5P", "Cận hồng ngoại: dải A của O₂, AEROS5P", 199, 205, []),
        ]),
    ]),
    ("O4", "Active remote sensing: lidar", "Viễn thám chủ động: lidar", 206, 233, [
        ("O4.1", "Principle of lidar and the lidar equation", "Nguyên lý lidar và phương trình lidar", 206, 219, []),
        ("O4.2", "Examples of lidar observations", "Ví dụ quan sát lidar", 220, 228, []),
        ("O4.3", "Conclusions and the two exercises", "Kết luận và hai bài tập", 229, 233, []),
    ]),
]


def essential(q):
    """Essential slides of question q, in deck order."""
    return sorted({n for p in QUESTIONS[q][1] for n in p[1]})


def supporting(q):
    e = set(essential(q))
    return sorted({n for p in QUESTIONS[q][1] for n in p[2]} - e)


def slide_roles():
    """slide -> ({questions where essential}, {questions where supporting})."""
    out = {}
    for q in QUESTIONS:
        for n in essential(q):
            out.setdefault(n, (set(), set()))[0].add(q)
        for n in supporting(q):
            out.setdefault(n, (set(), set()))[1].add(q)
    return out


def check(levels):
    """levels: slide -> stars (after the upgrades). Stops the build if the map is not consistent."""
    for q, (_, parts) in QUESTIONS.items():
        for p in parts:
            assert p[1], f"Q{q}: a part without an essential slide: {p[0][0]}"
            assert not (set(p[1]) & set(p[2])), f"Q{q}: slide both essential and supporting in {p[0][0]}"
            for n in list(p[1]) + list(p[2]):
                assert n in levels, f"Q{q}: unknown slide {n}"
    for q in QUESTIONS:
        for n in essential(q):
            assert levels[n] == 3, f"Q{q}: essential slide {n} is rated {levels[n]} stars, it must be 3"
    for n in UPGRADES:
        assert levels[n] == 3, f"upgraded slide {n} is not at 3 stars in the lecture script"
        assert any(n in essential(q) for q in UPGRADES[n][0]), f"slide {n}: its question does not list it as essential"
    for n in CONSIDERED:
        assert n in levels and n not in UPGRADES
    flat = []

    def walk(nodes):
        for nid, _, _, a, b, kids in nodes:
            assert 1 <= a <= b <= 233, nid
            flat.append((nid, a, b))
            walk(kids)
    walk(OUTLINE)
    return True
