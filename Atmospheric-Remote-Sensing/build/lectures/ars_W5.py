# -*- coding: utf-8 -*-
"""ARS lecture W5 (deck pages 80-107): Radiative transfer, scattering and line profiles. Slide-by-slide teaching script, English and Vietnamese.
Source: lecture master of J. Cuesta (UPEC), Master Space 2026-2027. Every page was looked at as a picture. Formulas were read from the page images."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lec_lib import S, E

LECTURE = dict(id="W5", pages=28,
    title=("Radiative transfer, scattering and line profiles", "Truyền bức xạ, tán xạ và dạng vạch phổ"),
    chapter="Deck pages 80–107 · Trang 80–107",
    books="Lecture master of J. Cuesta (UPEC); some pages come from the notes 'Lasers et Rayonnement' (Licence 3 Physique, UPEC) and from the figures of G. Petty (2006). Standard formulas added in the exercises (Rayleigh optical depth of Hansen and Travis, Descartes' rainbow, typical cross sections) are marked 'not on the slide'.",
    intro=(r"""This is the mathematical core of the course: **the radiative transfer equation (RTE) and what is inside its two coefficients, extinction (absorption plus scattering) and the source function.** Learn it in this order: the gains and losses of photons (page 81); Beer–Lambert absorption and emission (82); the size parameter and the three scattering regimes with their wavelength laws ($\lambda^{-4}$, $\lambda^{-2}$, $\lambda^{0}$) and the everyday questions they explain (83–95); the RTE itself, then its integrated form for one and for $n$ layers, then optical depth $\tau=\sigma LN$ (96–100); and the shape of an absorption line (natural, Doppler, pressure, Voigt) that decides how a gas can be told apart by altitude (101–107).

Plan (about 70 minutes, split in two sittings): the interactions and scattering (pages 80–95, 30 min); the RTE and optical depth (96–100, 20 min); line profiles and databases (101–107, 20 min).

The study modules that use this part: **Part A · Core knowledge toolbox**, **M2 · Light–matter interaction** and **M7 · Scattering regimes**. The RTE of page 96 and the optical depth of page 100 are two of the three formulas of the Big 12.""",
           r"""Đây là lõi toán học của khóa: **phương trình truyền bức xạ (RTE) và những gì nằm trong hai hệ số của nó, tiêu hao (hấp thụ cộng tán xạ) và hàm nguồn.** Học theo thứ tự này: được và mất photon (trang 81); hấp thụ Beer–Lambert và phát xạ (82); tham số kích thước và ba chế độ tán xạ với các định luật bước sóng ($\lambda^{-4}$, $\lambda^{-2}$, $\lambda^{0}$) cùng các câu hỏi đời thường chúng giải thích (83–95); chính RTE, rồi dạng tích phân cho một và cho $n$ lớp, rồi độ dày quang học $\tau=\sigma LN$ (96–100); và hình dạng vạch hấp thụ (tự nhiên, Doppler, áp suất, Voigt) quyết định ta phân biệt chất khí theo độ cao thế nào (101–107).

Kế hoạch (khoảng 70 phút, chia hai buổi): các tương tác và tán xạ (trang 80–95, 30 phút); RTE và độ dày quang học (96–100, 20 phút); dạng vạch và cơ sở dữ liệu (101–107, 20 phút).

Module của site dùng phần này: **Part A · Core knowledge toolbox**, **M2 · Light–matter interaction** và **M7 · Scattering regimes**. RTE ở trang 96 và độ dày quang học ở trang 100 là hai trong ba công thức của Big 12."""))

SLIDES = [
S(80, ("Section: atmospheric radiative transfer", "Phần: truyền bức xạ khí quyển"),
  r"""A section divider: from here the lecture gives the equations that connect the atmosphere to the measured spectrum.""",
  r"""Một trang chia phần: từ đây bài giảng đưa ra các phương trình nối khí quyển với phổ đo được.""", 1),

S(81, ("Light–matter interactions: the budget of photons", "Tương tác ánh sáng–vật chất: bảng được và mất photon"),
  r"""**Radiative transfer budget:** estimate the contributions and the losses of photons to and from the line of sight (the viewing angle). **Gains:** reflection and scattering into the line of sight; multiple scattering (a photon scattered twice or more still ends up in the beam); emission (the matter radiates by itself). **Losses:** absorption; scattering outside the field of view (a photon in the line of sight is deflected away). The pictures show a photon (yellow) meeting a molecule or a surface in each case. The RTE (page 96) is nothing else than the algebra of these five arrows.""",
  r"""**Bảng cân bằng truyền bức xạ:** ước lượng phần được và phần mất của photon vào và ra khỏi đường ngắm (góc quan sát). **Được:** phản xạ và tán xạ vào đường ngắm; tán xạ nhiều lần (một photon tán xạ hai lần hoặc hơn vẫn vào chùm); phát xạ (vật chất tự bức xạ). **Mất:** hấp thụ; tán xạ ra ngoài trường nhìn (một photon trong đường ngắm bị lệch đi). Các hình cho một photon (vàng) gặp một phân tử hoặc một bề mặt ở mỗi trường hợp. RTE (trang 96) chỉ là đại số của năm mũi tên này.""", 3,
  why=(r"""Every term of the RTE is one of these five processes. It is the best way to remember what the equation contains.""",
       r"""Mỗi số hạng của RTE là một trong năm quá trình này. Đó là cách tốt nhất để nhớ phương trình chứa gì."""),
  ex=[E(r"""Classify as a gain or a loss for the line of sight: absorption; emission; scattering out of the beam; scattering into the beam; multiple scattering. Which term of the RTE ($\mathrm dI/\mathrm dl=-k_{\rm ext}I+J$) carries each?""",
        r"""Phân loại là được hay mất cho đường ngắm: hấp thụ; phát xạ; tán xạ ra khỏi chùm; tán xạ vào chùm; tán xạ nhiều lần. Số hạng nào của RTE ($\mathrm dI/\mathrm dl=-k_{\rm ext}I+J$) mang mỗi cái?""",
        (r"""Losses (in $k_{\rm ext}$): absorption, scattering out of the beam. Gains (in $J$): emission, scattering into the beam, multiple scattering.""", r"""Mất (trong $k_{\rm ext}$): hấp thụ, tán xạ ra khỏi chùm. Được (trong $J$): phát xạ, tán xạ vào chùm, tán xạ nhiều lần."""),
        r"""Slide 81 and slide 96: extinction is absorption plus scattering out (loss); the source function $J$ collects emission and the scattered light that enters the beam.""",
        r"""Trang 81 và trang 96: tiêu hao là hấp thụ cộng tán xạ ra (mất); hàm nguồn $J$ gom phát xạ và ánh sáng tán xạ vào chùm.""")]),

S(82, ("Absorption and emission: Beer–Lambert's law", "Hấp thụ và phát xạ: định luật Beer–Lambert"),
  r"""**Absorption.** A collimated beam of spectral irradiance $I^0_{\tilde\nu}$ crosses a homogeneous medium of length $\ell$ in which molecules go from level $E_i$ to $E_j$ when $E_j-E_i=h\nu_{ji}$ (Bohr condition). In a slab $\mathrm dl$: $\mathrm dI_{\tilde\nu}=-\alpha(\tilde\nu)I_{\tilde\nu}\,\mathrm dl$, whose solution is **Beer–Lambert's law**

$$I_{\tilde\nu}=I^0_{\tilde\nu}\,e^{-\alpha(\tilde\nu)\ell}.$$

**Emission.** $\mathrm dI(\tilde\nu)=\alpha(\tilde\nu)J(\tilde\nu)\,\mathrm dl$, where $J$ is the **source function**, typically the Planck function (black body) weighted by the emissivity (grey body). The same coefficient $\alpha$ appears in absorption and emission (Kirchhoff's law): a gas that absorbs well at a wavelength also emits well there.""",
  r"""**Hấp thụ.** Một chùm song song có bức xạ chiếu phổ $I^0_{\tilde\nu}$ đi qua một môi trường đồng nhất dài $\ell$ trong đó các phân tử chuyển từ mức $E_i$ lên $E_j$ khi $E_j-E_i=h\nu_{ji}$ (điều kiện Bohr). Trong một lát $\mathrm dl$: $\mathrm dI_{\tilde\nu}=-\alpha(\tilde\nu)I_{\tilde\nu}\,\mathrm dl$, nghiệm là **định luật Beer–Lambert**

$$I_{\tilde\nu}=I^0_{\tilde\nu}\,e^{-\alpha(\tilde\nu)\ell}.$$

**Phát xạ.** $\mathrm dI(\tilde\nu)=\alpha(\tilde\nu)J(\tilde\nu)\,\mathrm dl$, trong đó $J$ là **hàm nguồn**, thường là hàm Planck (vật đen) nhân với hệ số phát xạ (vật xám). Cùng một hệ số $\alpha$ xuất hiện trong hấp thụ và phát xạ (định luật Kirchhoff): chất khí hấp thụ tốt ở một bước sóng cũng phát tốt ở đó.""", 3,
  why=(r"""Beer–Lambert is the first formula of the exam (question 2a) and is the building block of everything after it.""",
       r"""Beer–Lambert là công thức đầu tiên của đề thi (câu 2a) và là viên gạch của mọi thứ sau đó."""),
  ex=[E(r"""A beam crosses a layer of optical depth $\tau=\alpha\ell$. Find the transmitted fraction and the absorbed fraction for $\tau=0.1$, $1$ and $3$.""",
        r"""Một chùm đi qua một lớp có độ dày quang học $\tau=\alpha\ell$. Tìm phần truyền qua và phần bị hấp thụ với $\tau=0{,}1$, $1$ và $3$.""",
        (r"""$\tau=0.1$: $90.5\,\%$ transmitted, $9.5\,\%$ absorbed; $\tau=1$: $36.8\,\%$ and $63.2\,\%$; $\tau=3$: $5.0\,\%$ and $95.0\,\%$""", r"""$\tau=0{,}1$: $90{,}5\,\%$ truyền qua, $9{,}5\,\%$ bị hấp thụ; $\tau=1$: $36{,}8\,\%$ và $63{,}2\,\%$; $\tau=3$: $5{,}0\,\%$ và $95{,}0\,\%$"""),
        r"""$t=e^{-\tau}$: $e^{-0.1}=0.905$, $e^{-1}=0.368$, $e^{-3}=0.0498$; absorbed $=1-t$. Rule of thumb: $\tau=1$ is the e-folding depth ($63\,\%$ absorbed); below $\tau\sim0.1$ the absorption is almost linear in $\tau$ ($\approx\tau$).""",
        r"""$t=e^{-\tau}$: $e^{-0{,}1}=0{,}905$, $e^{-1}=0{,}368$, $e^{-3}=0{,}0498$; bị hấp thụ $=1-t$. Quy tắc: $\tau=1$ là độ sâu e-lần ($63\,\%$ bị hấp thụ); dưới $\tau\sim0{,}1$ sự hấp thụ gần như tuyến tính theo $\tau$ ($\approx\tau$).""",
        chk=["rel(math.exp(-0.1), 0.9048, 1e-3)", "rel(math.exp(-1), 0.3679, 1e-3)", "rel(math.exp(-3), 0.04979, 1e-3)"]),
     E(r"""Show with sympy that $I(l)=I_0e^{-\alpha l}$ solves $\mathrm dI/\mathrm dl=-\alpha I$, and that with a constant source $J$ the solution of $\mathrm dI/\mathrm dl=\alpha(J-I)$ is $I=I_0e^{-\alpha l}+J(1-e^{-\alpha l})$.""",
        r"""Chỉ ra bằng sympy rằng $I(l)=I_0e^{-\alpha l}$ nghiệm đúng $\mathrm dI/\mathrm dl=-\alpha I$, và với nguồn $J$ không đổi nghiệm của $\mathrm dI/\mathrm dl=\alpha(J-I)$ là $I=I_0e^{-\alpha l}+J(1-e^{-\alpha l})$.""",
        (r"""Both substitutions give $0$: the solution is exact. For $l\to\infty$ the beam relaxes to the source function $J$.""", r"""Cả hai phép thế cho $0$: nghiệm là chính xác. Khi $l\to\infty$ chùm tiến tới hàm nguồn $J$."""),
        r"""Differentiating $I_0e^{-\alpha l}$ gives $-\alpha I_0e^{-\alpha l}=-\alpha I$. For the second, $\mathrm dI/\mathrm dl=-\alpha I_0e^{-\alpha l}+J\alpha e^{-\alpha l}$ and $\alpha(J-I)=\alpha J-\alpha I_0e^{-\alpha l}-\alpha J(1-e^{-\alpha l})=-\alpha I_0e^{-\alpha l}+\alpha Je^{-\alpha l}$: equal. This is the one-layer result of slide 98 with $t=e^{-\tau}$.""",
        r"""Đạo hàm $I_0e^{-\alpha l}$ cho $-\alpha I_0e^{-\alpha l}=-\alpha I$. Với phương trình thứ hai, $\mathrm dI/\mathrm dl=-\alpha I_0e^{-\alpha l}+J\alpha e^{-\alpha l}$ và $\alpha(J-I)=\alpha J-\alpha I_0e^{-\alpha l}-\alpha J(1-e^{-\alpha l})=-\alpha I_0e^{-\alpha l}+\alpha Je^{-\alpha l}$: bằng nhau. Đây là kết quả một lớp của trang 98 với $t=e^{-\tau}$.""",
        chk="(lambda l, a, J, I0: simplify(diff(I0*exp(-a*l) + J*(1-exp(-a*l)), l) - a*(J - (I0*exp(-a*l) + J*(1-exp(-a*l))))) == 0 and simplify(diff(I0*exp(-a*l), l) + a*I0*exp(-a*l)) == 0)(*symbols('l a J I0', positive=True))")]),

S(83, ("For scattering, particle and molecule sizes matter", "Với tán xạ, kích thước hạt và phân tử quan trọng"),
  r"""A drawing of a box with a large diversity of scatterers: ice **crystals**, liquid-water **droplets**, **other materials**, and **molecules everywhere in the box**. The slide's numbers: **molecule size from $1$ ångström ($0.1$ nm) to several nm; particle sizes from tens of nm to hundreds of µm**. The ratio between the two extremes is six orders of magnitude, and since the way light is scattered depends on the size compared with the wavelength (next page), the atmosphere contains every regime at once.""",
  r"""Hình một cái hộp với sự đa dạng lớn của các vật tán xạ: **tinh thể** băng, **giọt** nước lỏng, **vật liệu khác**, và **phân tử có khắp hộp**. Các số của slide: **kích thước phân tử từ $1$ ångström ($0{,}1$ nm) đến vài nm; kích thước hạt từ hàng chục nm đến hàng trăm µm**. Tỉ số giữa hai cực trị là sáu bậc độ lớn, và vì cách ánh sáng tán xạ phụ thuộc kích thước so với bước sóng (trang sau), khí quyển chứa mọi chế độ cùng lúc.""", 2,
  ex=[E(r"""By what factor do the largest particles ($100\,\mu$m) exceed the smallest molecules ($0.1$ nm) in size?""",
        r"""Hạt lớn nhất ($100\,\mu$m) lớn hơn phân tử nhỏ nhất ($0{,}1$ nm) bao nhiêu lần về kích thước?""",
        (r"""$10^{6}$ (six orders of magnitude)""", r"""$10^{6}$ (sáu bậc độ lớn)"""),
        r"""$100\,\mu\text{m}=10^{-4}$ m and $0.1\,\text{nm}=10^{-10}$ m, so the ratio is $10^{-4}/10^{-10}=10^{6}$.""",
        r"""$100\,\mu\text{m}=10^{-4}$ m và $0{,}1\,\text{nm}=10^{-10}$ m, nên tỉ số là $10^{-4}/10^{-10}=10^{6}$.""",
        chk="rel(1e-4/1e-10, 1e6, 1e-9)")]),

S(84, ("Scatterer size versus wavelength: the size parameter", "Kích thước vật tán xạ so với bước sóng: tham số kích thước"),
  r"""The relation between the size of a particle and the wavelength of the incident radiation determines which method solves the single-scattering properties. The slide defines the **size parameter**

$$x=\frac{D_p\,\pi}{\lambda}$$

($D_p$ the particle diameter, $\lambda$ the wavelength). The map on the right plots particle radius (from $0.1$ nm to $1$ cm) against wavelength (from $0.1\,\mu$m to $10$ cm), with diagonal lines of constant $x$: **Rayleigh scattering** for $x\ll1$ (about $x\approx0.002$ as the lower line), the **resonance domain, Mie scattering** around $x\sim1$ (the band between $x\approx0.2$ and the geometric limit), **Fresnel scattering and geometric optics** for $x\gg1$ ($x\approx2000$). The blue vertical bar marks the **wavelengths suitable for satellite observations**, and the classes of scatterer (air molecules, Aitken nuclei, dust-smoke-haze, cloud droplets, drizzle, raindrops, hail) are written on the right. Two take-aways from the slide: **visible wavelengths are good for AOD retrievals because the atmosphere is nearly transparent; the resonance domain is where solving the single scattering properties is complex.**""",
  r"""Quan hệ giữa kích thước hạt và bước sóng của bức xạ tới quyết định phương pháp nào giải được tính chất tán xạ đơn. Slide định nghĩa **tham số kích thước**

$$x=\frac{D_p\,\pi}{\lambda}$$

($D_p$ là đường kính hạt, $\lambda$ là bước sóng). Bản đồ bên phải vẽ bán kính hạt (từ $0{,}1$ nm đến $1$ cm) theo bước sóng (từ $0{,}1\,\mu$m đến $10$ cm), với các đường chéo $x$ không đổi: **tán xạ Rayleigh** với $x\ll1$ (khoảng $x\approx0{,}002$ như đường dưới), **miền cộng hưởng, tán xạ Mie** quanh $x\sim1$ (dải giữa $x\approx0{,}2$ và giới hạn hình học), **tán xạ Fresnel và quang hình học** với $x\gg1$ ($x\approx2000$). Thanh dọc xanh dương đánh dấu **các bước sóng phù hợp cho quan sát vệ tinh**, và các lớp vật tán xạ (phân tử không khí, nhân Aitken, bụi-khói-sương mù, giọt mây, mưa phùn, hạt mưa, mưa đá) được ghi bên phải. Hai điều rút ra từ slide: **bước sóng khả kiến tốt cho lấy lại AOD vì khí quyển gần như trong suốt; miền cộng hưởng là nơi giải tính chất tán xạ đơn phức tạp.**""", 3,
  why=(r"""The size parameter decides the regime: every question on scattering starts by computing $x$.""",
       r"""Tham số kích thước quyết định chế độ: mọi câu hỏi về tán xạ bắt đầu bằng việc tính $x$."""),
  ex=[E(r"""Compute the size parameter and name the regime for: an N₂ molecule ($D\approx0.37$ nm) at $500$ nm; an aerosol of $0.5\,\mu$m diameter at $550$ nm; a cloud droplet of $20\,\mu$m diameter at $550$ nm; a raindrop of $1$ mm at $550$ nm.""",
        r"""Tính tham số kích thước và gọi tên chế độ cho: một phân tử N₂ ($D\approx0{,}37$ nm) ở $500$ nm; một aerosol đường kính $0{,}5\,\mu$m ở $550$ nm; một giọt mây đường kính $20\,\mu$m ở $550$ nm; một hạt mưa $1$ mm ở $550$ nm.""",
        (r"""$x=2.3\times10^{-3}$ (Rayleigh); $2.9$ (Mie); $114$ (geometric/Fresnel); $5700$ (geometric)""", r"""$x=2{,}3\times10^{-3}$ (Rayleigh); $2{,}9$ (Mie); $114$ (hình học/Fresnel); $5700$ (hình học)"""),
        r"""$x=D\pi/\lambda$: $0.37\times10^{-9}\pi/500\times10^{-9}=2.3\times10^{-3}\ll1$ (Rayleigh, as for all molecules); $0.5\times10^{-6}\pi/550\times10^{-9}=2.86$ (Mie, the resonance domain: visible light and sub-micron aerosols); $20\times10^{-6}\pi/550\times10^{-9}=114$ and $10^{-3}\pi/550\times10^{-9}=5700$ ($x\gg1$: geometric optics, white clouds and rainbows).""",
        r"""$x=D\pi/\lambda$: $0{,}37\times10^{-9}\pi/500\times10^{-9}=2{,}3\times10^{-3}\ll1$ (Rayleigh, như mọi phân tử); $0{,}5\times10^{-6}\pi/550\times10^{-9}=2{,}86$ (Mie, miền cộng hưởng: ánh sáng khả kiến và aerosol dưới micromet); $20\times10^{-6}\pi/550\times10^{-9}=114$ và $10^{-3}\pi/550\times10^{-9}=5700$ ($x\gg1$: quang hình học, mây trắng và cầu vồng).""",
        chk=["rel(0.37e-9*math.pi/500e-9, 2.32e-3, 1e-2)", "rel(0.5e-6*math.pi/550e-9, 2.856, 1e-3)", "rel(20e-6*math.pi/550e-9, 114.2, 1e-3)", "rel(1e-3*math.pi/550e-9, 5712, 1e-3)"])]),

S(85, ("Section: scattering", "Phần: tán xạ"),
  r"""A divider with an overview diagram (labels in French): particle radius from $0.1$ nm to $100\,\mu$m against the incident wavelength; molecules are at the small end, aerosols and cloud droplets at $100$ nm to $10\,\mu$m, ice crystals, drizzle and dust at the large end. Under it three regimes with drawings of the **angular distribution of the scattered light**: **Rayleigh scattering** (symmetric forward and backward), **Mie scattering** (more forward), **Mie scattering for larger particles** (strongly forward), the incident light coming from the left.""",
  r"""Một trang chia phần với sơ đồ tổng quan (nhãn tiếng Pháp): bán kính hạt từ $0{,}1$ nm đến $100\,\mu$m theo bước sóng tới; phân tử ở đầu nhỏ, aerosol và giọt mây ở $100$ nm đến $10\,\mu$m, tinh thể băng, mưa phùn và bụi ở đầu lớn. Dưới nó là ba chế độ với hình **phân bố góc của ánh sáng tán xạ**: **tán xạ Rayleigh** (đối xứng tiến và lùi), **tán xạ Mie** (nghiêng về phía trước), **tán xạ Mie cho hạt lớn hơn** (rất nghiêng về phía trước), ánh sáng tới đến từ bên trái.""", 2),

S(86, ("Rayleigh scattering: $\\lambda^{-4}$ and the phase function", "Tán xạ Rayleigh: $\\lambda^{-4}$ và hàm pha"),
  r"""Rayleigh scattering is by **small particles and molecules in front of the wavelength**: molecules for visible wavelengths, particles of radius below about $\lambda/10$. Key points. There is **no change of wavelength** in the interaction (elastic scattering). The dependence is **$\lambda^{-4}$**: the blue wavelength ($400$ nm) is scattered about **$7$ times more than the red ($650$ nm)**. The **phase function** describes the angular distribution of the scattered radiation; for unpolarised incident light the scattered intensity is proportional to $(1+\cos^{2}\theta)$ (the slide writes $I\sim(1+\cos^{2}\theta)$ with $\theta$ the scattering angle, and the blue rosette shows it is symmetric: as much light goes forward as backward, and less at $90^\circ$). Mistake to avoid: the slide says "proportional to the scattering angle", but the correct statement is "depends on the scattering angle through $1+\cos^{2}\theta$".""",
  r"""Tán xạ Rayleigh xảy ra với **hạt nhỏ và phân tử so với bước sóng**: phân tử với bước sóng khả kiến, hạt có bán kính dưới khoảng $\lambda/10$. Các điểm chính. **Không đổi bước sóng** trong tương tác (tán xạ đàn hồi). Sự phụ thuộc là **$\lambda^{-4}$**: bước sóng xanh ($400$ nm) tán xạ nhiều gấp khoảng **$7$ lần bước sóng đỏ ($650$ nm)**. **Hàm pha** mô tả phân bố góc của bức xạ tán xạ; với ánh sáng tới không phân cực cường độ tán xạ tỉ lệ với $(1+\cos^{2}\theta)$ (slide viết $I\sim(1+\cos^{2}\theta)$ với $\theta$ là góc tán xạ, và hình hoa xanh cho thấy nó đối xứng: ánh sáng đi tiến nhiều như lùi, và ít hơn ở $90^\circ$). Lỗi cần tránh: slide viết "tỉ lệ với góc tán xạ", nhưng phát biểu đúng là "phụ thuộc góc tán xạ qua $1+\cos^{2}\theta$".""", 3,
  why=(r"""The $\lambda^{-4}$ law and the factor $7$ between blue and red are the core of "why is the sky blue" (slide 92) and of the choice of wavelengths in remote sensing.""",
       r"""Định luật $\lambda^{-4}$ và hệ số $7$ giữa xanh và đỏ là lõi của "vì sao bầu trời xanh" (trang 92) và của việc chọn bước sóng trong viễn thám."""),
  ex=[E(r"""Check the factor of the slide: by how much is $400$ nm light scattered more than $650$ nm light by a Rayleigh scatterer ($\propto\lambda^{-4}$)? And how much more than $550$ nm light?""",
        r"""Kiểm tra hệ số của slide: ánh sáng $400$ nm bị tán xạ Rayleigh nhiều hơn ánh sáng $650$ nm bao nhiêu lần ($\propto\lambda^{-4}$)? Và nhiều hơn ánh sáng $550$ nm bao nhiêu lần?""",
        r"""$(650/400)^{4}=6.97\approx7$; $(550/400)^{4}=3.57$""",
        r"""$(650/400)^{4}=1.625^{4}=6.97$, which is the slide's "$7$ times". Against $550$ nm: $(550/400)^{4}=1.375^{4}=3.57$. This steep wavelength dependence is why the UV is strongly scattered and why the red end of the spectrum is almost unaffected.""",
        r"""$(650/400)^{4}=1{,}625^{4}=6{,}97$, đúng "$7$ lần" của slide. So với $550$ nm: $(550/400)^{4}=1{,}375^{4}=3{,}57$. Sự phụ thuộc bước sóng dốc này là lý do UV bị tán xạ mạnh và đầu đỏ của phổ gần như không bị ảnh hưởng.""",
        chk=["rel((650/400)**4, 6.973, 1e-3)", "rel((550/400)**4, 3.574, 1e-3)"]),
     E(r"""Normalise the Rayleigh phase function $p(\mu)\propto1+\mu^{2}$ ($\mu=\cos\theta$) so that $\int_{-1}^{1}p\,\mathrm d\mu=2$, and compute the ratio of forward ($\mu=1$) to side ($\mu=0$) scattering.""",
        r"""Chuẩn hóa hàm pha Rayleigh $p(\mu)\propto1+\mu^{2}$ ($\mu=\cos\theta$) sao cho $\int_{-1}^{1}p\,\mathrm d\mu=2$, và tính tỉ số tán xạ về phía trước ($\mu=1$) với tán xạ bên ($\mu=0$).""",
        (r"""$p=\tfrac34(1+\mu^{2})$ (since $\int(1+\mu^{2})\mathrm d\mu=8/3$); forward/side $=2$""", r"""$p=\tfrac34(1+\mu^{2})$ (vì $\int(1+\mu^{2})\mathrm d\mu=8/3$); tiến/bên $=2$"""),
        r"""$\int_{-1}^{1}(1+\mu^{2})\mathrm d\mu=2+2/3=8/3$, so $p=\frac{2}{8/3}(1+\mu^{2})=\frac34(1+\mu^{2})$. At $\mu=1$ it is $\frac34\times2=1.5$ and at $\mu=0$ it is $0.75$: forward scattering is twice side scattering, and forward equals backward.""",
        r"""$\int_{-1}^{1}(1+\mu^{2})\mathrm d\mu=2+2/3=8/3$, nên $p=\frac{2}{8/3}(1+\mu^{2})=\frac34(1+\mu^{2})$. Ở $\mu=1$ nó là $\frac34\times2=1{,}5$ và ở $\mu=0$ là $0{,}75$: tán xạ tiến gấp đôi tán xạ bên, và tiến bằng lùi.""",
        chk=["integrate(1 + x**2, (x, -1, 1)) == Rational(8, 3)", "rel((3/4)*(1+1)/((3/4)*(1+0)), 2.0, 1e-9)"])]),

S(87, ("Mie scattering: large particles and the forward peak", "Tán xạ Mie: hạt lớn và đỉnh về phía trước"),
  r"""Mie scattering is for **"large" particles: aerosols, droplets**, with a diameter of the order of the wavelength or larger. Statements: no change of wavelength in the interaction; **not strongly dependent on the incident wavelength**. The **phase function**: **the larger the particle, the greater the forward peak** (the rosette on the right is strongly elongated toward the direction of the incident light). The left plot shows the **extinction efficiency** $E(\alpha)$ against the size parameter $\alpha=2\pi r/\lambda$ (from $0$ to $20$) for two refractive indices, $n=1.50$ (blue) and $n=1.33$ (green): oscillations around a value close to $2$ with a first maximum near $\alpha\approx4$, damping as $\alpha$ grows. Note the notation: the slide's $\alpha=2\pi r/\lambda$ is the $x=D\pi/\lambda$ of page 84.""",
  r"""Tán xạ Mie dành cho **hạt "lớn": aerosol, giọt**, có đường kính cỡ hoặc lớn hơn bước sóng. Các phát biểu: không đổi bước sóng trong tương tác; **không phụ thuộc mạnh vào bước sóng tới**. **Hàm pha**: **hạt càng lớn, đỉnh về phía trước càng lớn** (hình hoa bên phải kéo dài mạnh theo hướng ánh sáng tới). Đồ thị trái cho **hiệu suất tiêu hao** $E(\alpha)$ theo tham số kích thước $\alpha=2\pi r/\lambda$ (từ $0$ đến $20$) cho hai chiết suất, $n=1{,}50$ (xanh dương) và $n=1{,}33$ (xanh lá): dao động quanh một giá trị gần $2$ với cực đại đầu gần $\alpha\approx4$, tắt dần khi $\alpha$ tăng. Lưu ý ký hiệu: $\alpha=2\pi r/\lambda$ của slide chính là $x=D\pi/\lambda$ ở trang 84.""", 3,
  ex=[E(r"""Show that the slide's $\alpha=2\pi r/\lambda$ is the same as the size parameter $x=D\pi/\lambda$ of slide 84, and find the radius of a particle with $\alpha=4$ (first extinction maximum) at $\lambda=550$ nm.""",
        r"""Chỉ ra $\alpha=2\pi r/\lambda$ của slide trùng với tham số kích thước $x=D\pi/\lambda$ ở trang 84, và tìm bán kính hạt có $\alpha=4$ (cực đại tiêu hao đầu tiên) ở $\lambda=550$ nm.""",
        (r"""$D=2r\Rightarrow D\pi/\lambda=2\pi r/\lambda$; $r=\alpha\lambda/(2\pi)=0.35\,\mu$m""", r"""$D=2r\Rightarrow D\pi/\lambda=2\pi r/\lambda$; $r=\alpha\lambda/(2\pi)=0{,}35\,\mu$m"""),
        r"""With $D=2r$: $D\pi/\lambda=2\pi r/\lambda$. For $\alpha=4$ and $\lambda=0.55\,\mu$m: $r=4\times0.55/(2\pi)=0.350\,\mu$m, a sub-micron aerosol: the maximum of the extinction efficiency is reached by the particles that dominate the aerosol optical depth in the visible.""",
        r"""Với $D=2r$: $D\pi/\lambda=2\pi r/\lambda$. Với $\alpha=4$ và $\lambda=0{,}55\,\mu$m: $r=4\times0{,}55/(2\pi)=0{,}350\,\mu$m, một aerosol dưới micromet: cực đại của hiệu suất tiêu hao đạt bởi các hạt chi phối độ dày quang học aerosol ở khả kiến.""",
        chk="rel(4*0.55/(2*math.pi), 0.350, 2e-3)")]),

S(88, ("Light scattering direction: the asymmetry factor", "Hướng tán xạ ánh sáng: hệ số bất đối xứng"),
  r"""The **phase function** $p(\theta)$ gives the direction of the scattered light (the drawing shows it for a beam coming from above; the lobe is longer in the forward direction). The **asymmetry factor** summarises it in one number:

$$g(\lambda)=\frac{\int\mu\,p(\lambda,\mu)\,\mathrm d\mu}{\int p(\lambda,\mu)\,\mathrm d\mu},\qquad\mu=\cos\theta.$$

It depends on particle size, composition and shape. Interpretation: $g=0$ for a symmetric phase function (Rayleigh), $g\to1$ for purely forward scattering. The graph plots $g$ against the size parameter $x$ (from $0.01$ to $10\,000$) for four refractive indices $m=(1.3,0.0),(1.3,0.5),(1.5,0.0),(1.5,0.5)$: $g$ is very small in the Rayleigh regime, rises through the **Mie transition regime** and **saturates close to $1$ in the Fresnel (geometric) regime**, i.e. **larger particles scatter more forward**.""",
  r"""**Hàm pha** $p(\theta)$ cho hướng của ánh sáng tán xạ (hình vẽ cho một chùm đến từ trên; thùy dài hơn ở hướng tiến). **Hệ số bất đối xứng** tóm tắt nó bằng một con số:

$$g(\lambda)=\frac{\int\mu\,p(\lambda,\mu)\,\mathrm d\mu}{\int p(\lambda,\mu)\,\mathrm d\mu},\qquad\mu=\cos\theta.$$

Nó phụ thuộc kích thước, thành phần và hình dạng hạt. Diễn giải: $g=0$ với hàm pha đối xứng (Rayleigh), $g\to1$ với tán xạ thuần túy về phía trước. Đồ thị vẽ $g$ theo tham số kích thước $x$ (từ $0{,}01$ đến $10\,000$) cho bốn chiết suất $m=(1{,}3;0{,}0),(1{,}3;0{,}5),(1{,}5;0{,}0),(1{,}5;0{,}5)$: $g$ rất nhỏ ở chế độ Rayleigh, tăng qua **chế độ chuyển tiếp Mie** và **bão hòa gần $1$ ở chế độ Fresnel (hình học)**, tức **hạt lớn hơn tán xạ nghiêng về phía trước hơn**.""", 3,
  ex=[E(r"""Compute $g$ for the Rayleigh phase function $p\propto1+\mu^{2}$, and for a toy forward-peaked function $p\propto1+\mu$ (on $[-1,1]$).""",
        r"""Tính $g$ cho hàm pha Rayleigh $p\propto1+\mu^{2}$, và cho một hàm đồ chơi nghiêng về phía trước $p\propto1+\mu$ (trên $[-1,1]$).""",
        (r"""Rayleigh: $g=0$ (symmetric). Toy function: $g=1/3$.""", r"""Rayleigh: $g=0$ (đối xứng). Hàm đồ chơi: $g=1/3$."""),
        r"""Rayleigh: $\int_{-1}^{1}\mu(1+\mu^{2})\mathrm d\mu=0$ because the integrand is odd, so $g=0$. Toy function: $\int\mu(1+\mu)\mathrm d\mu=2/3$ and $\int(1+\mu)\mathrm d\mu=2$, so $g=1/3$: any asymmetry toward $\mu>0$ gives $g>0$.""",
        r"""Rayleigh: $\int_{-1}^{1}\mu(1+\mu^{2})\mathrm d\mu=0$ vì hàm dưới tích phân lẻ, nên $g=0$. Hàm đồ chơi: $\int\mu(1+\mu)\mathrm d\mu=2/3$ và $\int(1+\mu)\mathrm d\mu=2$, nên $g=1/3$: mọi bất đối xứng về phía $\mu>0$ cho $g>0$.""",
        chk=["integrate(x*(1+x**2), (x, -1, 1)) == 0", "integrate(x*(1+x), (x, -1, 1))/integrate(1+x, (x, -1, 1)) == Rational(1, 3)"])]),

S(89, ("Geometric optics: the rainbow", "Quang hình học: cầu vồng"),
  r"""A water drop of about $1$ mm diameter is in the geometric-optics regime: **all wavelengths are scattered with the same effectiveness**, so the light scattered by rain without a preferred direction is white. **But in some cases there is a colour separation by refraction and reflection inside the drop: blue light is more refracted than red light.** The diagram shows sunlight entering a drop, being reflected once inside and leaving: the exit directions are about **$42^\circ$ for red and $40^\circ$ for blue** from the direction opposite to the Sun, the reason why red is on the outside of a rainbow. This is the large-particle end of the scale of page 84.""",
  r"""Một giọt nước đường kính khoảng $1$ mm ở chế độ quang hình học: **mọi bước sóng bị tán xạ với cùng hiệu quả**, nên ánh sáng bị mưa tán xạ không theo hướng ưu tiên là trắng. **Nhưng trong một số trường hợp có sự tách màu do khúc xạ và phản xạ bên trong giọt: ánh sáng xanh bị khúc xạ nhiều hơn ánh sáng đỏ.** Sơ đồ cho ánh nắng vào một giọt, bị phản xạ một lần bên trong và đi ra: các hướng ra là khoảng **$42^\circ$ cho đỏ và $40^\circ$ cho xanh** so với hướng đối diện Mặt Trời, vì vậy đỏ nằm ở phía ngoài của cầu vồng. Đây là đầu hạt lớn của thang ở trang 84.""", 2,
  ex=[E(r"""Use Descartes' rainbow condition for one internal reflection (not on the slide): $\cos^{2}i=(n^{2}-1)/3$, $\sin r=\sin i/n$, scattering-angle measure $\theta=4r-2i$. With $n=1.331$ (red) and $n=1.343$ (blue), reproduce the $42^\circ$ and $40^\circ$ of the slide.""",
        r"""Dùng điều kiện cầu vồng của Descartes cho một lần phản xạ bên trong (không có trên slide): $\cos^{2}i=(n^{2}-1)/3$, $\sin r=\sin i/n$, góc quan sát $\theta=4r-2i$. Với $n=1{,}331$ (đỏ) và $n=1{,}343$ (xanh dương), tái tạo $42^\circ$ và $40^\circ$ của slide.""",
        (r"""red: $42.4^\circ$; blue: $40.6^\circ$""", r"""đỏ: $42{,}4^\circ$; xanh dương: $40{,}6^\circ$"""),
        r"""Red: $\cos^{2}i=(1.7716-1)/3=0.2572$, $i=59.5^\circ$; $\sin r=\sin59.5^\circ/1.331=0.6476$, $r=40.4^\circ$; $\theta=4\times40.4-2\times59.5=42.4^\circ$. Blue: $n=1.343$ gives $\theta=40.6^\circ$. The stronger refraction of blue (larger $n$) gives the smaller angle, as the slide states.""",
        r"""Đỏ: $\cos^{2}i=(1{,}7716-1)/3=0{,}2572$, $i=59{,}5^\circ$; $\sin r=\sin59{,}5^\circ/1{,}331=0{,}6476$, $r=40{,}4^\circ$; $\theta=4\times40{,}4-2\times59{,}5=42{,}4^\circ$. Xanh dương: $n=1{,}343$ cho $\theta=40{,}6^\circ$. Khúc xạ mạnh hơn của xanh dương ($n$ lớn hơn) cho góc nhỏ hơn, như slide nêu.""",
        chk=["rel((lambda n: math.degrees(4*math.asin(math.sin(math.acos(math.sqrt((n*n-1)/3)))/n)-2*math.acos(math.sqrt((n*n-1)/3))))(1.331), 42.37, 2e-3)", "rel((lambda n: math.degrees(4*math.asin(math.sin(math.acos(math.sqrt((n*n-1)/3)))/n)-2*math.acos(math.sqrt((n*n-1)/3))))(1.343), 40.65, 2e-3)"])]),

S(90, ("Scattering cross section and efficiency $Q_s$", "Tiết diện tán xạ và hiệu suất $Q_s$"),
  r"""The **scattering efficiency** is the scattering cross section divided by the geometric one, $Q_s=\sigma_{\rm sca}/\sigma_{\rm geo}$ ($=S_{\rm dif}/S_{\rm geo}$), and the **scattering cross section** of a sphere is

$$\sigma_{\rm sca}=\pi r^{2}Q_s(\lambda),$$

where $\pi r^{2}$ is the geometric section of a spherical particle and $r$ its radius. The **spectral dependence of $Q_s(\lambda)$** by regime: **Rayleigh, $r\ll\lambda$: $Q_s\propto\lambda^{-4}$; Mie, $r\sim\lambda$: $Q_s\propto\lambda^{-2}$ (the slide's rule of thumb); Fresnel (geometric), $r\gg\lambda$: $Q_s\propto\lambda^{0}$**. The three exponents $-4$, $-2$, $0$ are the single most useful fact of the scattering chapter.""",
  r"""**Hiệu suất tán xạ** là tiết diện tán xạ chia cho tiết diện hình học, $Q_s=\sigma_{\rm sca}/\sigma_{\rm geo}$ ($=S_{\rm dif}/S_{\rm geo}$), và **tiết diện tán xạ** của một quả cầu là

$$\sigma_{\rm sca}=\pi r^{2}Q_s(\lambda),$$

trong đó $\pi r^{2}$ là tiết diện hình học của hạt cầu và $r$ là bán kính. **Sự phụ thuộc phổ của $Q_s(\lambda)$** theo chế độ: **Rayleigh, $r\ll\lambda$: $Q_s\propto\lambda^{-4}$; Mie, $r\sim\lambda$: $Q_s\propto\lambda^{-2}$ (quy tắc gần đúng của slide); Fresnel (hình học), $r\gg\lambda$: $Q_s\propto\lambda^{0}$**. Ba số mũ $-4$, $-2$, $0$ là sự kiện hữu ích nhất của chương tán xạ.""", 3,
  why=(r"""The three exponents $-4$, $-2$, $0$ are one of the three "formulas" of the Big 12 family on scattering: every comparison of blue and red scattering uses them.""",
       r"""Ba số mũ $-4$, $-2$, $0$ là một trong ba "công thức" của họ Big 12 về tán xạ: mọi so sánh tán xạ xanh và đỏ đều dùng chúng."""),
  ex=[E(r"""Compute the ratio of the scattering by $400$ nm light to that by $650$ nm light for the three regimes, $Q_s\propto\lambda^{-4}$, $\lambda^{-2}$, $\lambda^{0}$, and the scattering cross section $\sigma=\pi r^{2}Q_s$ of a droplet of $r=1\,\mu$m with $Q_s=2$.""",
        r"""Tính tỉ số tán xạ của ánh sáng $400$ nm với $650$ nm cho ba chế độ, $Q_s\propto\lambda^{-4}$, $\lambda^{-2}$, $\lambda^{0}$, và tiết diện tán xạ $\sigma=\pi r^{2}Q_s$ của một giọt $r=1\,\mu$m với $Q_s=2$.""",
        (r"""Ratios $6.97$, $2.64$, $1$; $\sigma=6.3\times10^{-8}$ cm² (a geometric droplet scatters equally in all colours)""", r"""Tỉ số $6{,}97$; $2{,}64$; $1$; $\sigma=6{,}3\times10^{-8}$ cm² (giọt hình học tán xạ như nhau ở mọi màu)"""),
        r"""$(650/400)^{4}=6.97$, $(650/400)^{2}=2.64$, $(650/400)^{0}=1$. The cross section: $r=1\,\mu\text{m}=10^{-4}$ cm, $\sigma=\pi(10^{-4})^{2}\times2=6.28\times10^{-8}$ cm² (a "large" particle scattering twice its geometric section: the extinction paradox, with $Q\to2$).""",
        r"""$(650/400)^{4}=6{,}97$, $(650/400)^{2}=2{,}64$, $(650/400)^{0}=1$. Tiết diện: $r=1\,\mu\text{m}=10^{-4}$ cm, $\sigma=\pi(10^{-4})^{2}\times2=6{,}28\times10^{-8}$ cm² (một hạt "lớn" tán xạ gấp đôi tiết diện hình học của nó: nghịch lý tiêu hao, với $Q\to2$).""",
        chk=["rel((650/400)**4, 6.973, 1e-3)", "rel((650/400)**2, 2.641, 1e-3)", "rel(math.pi*(1e-4)**2*2, 6.283e-8, 1e-3)"])]),

S(91, ("$Q_s(\\lambda)$: Rayleigh, Mie and Fresnel domains", "$Q_s(\\lambda)$: các miền Rayleigh, Mie và Fresnel"),
  r"""The plot of $Q_s$ (dimensionless, $0$–$5$) against the particle radius from $0.01$ to $10\,\mu$m at $\lambda\approx550$ nm. It starts at nearly $0$ for molecules (the **Rayleigh** region, $Q_s\propto\lambda^{-4}$), rises steeply through the **particle (Mie)** region ($Q_s\propto\lambda^{-2}$) to a first maximum of about $4$ near $r\approx0.5$–$0.7\,\mu$m, then oscillates and settles near $2$ for **water droplets and ice crystals** (**Fresnel**, $Q_s\propto\lambda^{0}$). Learn the three ellipses as a map: molecules $\to$ Rayleigh; sub-micron to micron aerosols $\to$ Mie; cloud droplets and larger $\to$ Fresnel.""",
  r"""Đồ thị $Q_s$ (không thứ nguyên, $0$–$5$) theo bán kính hạt từ $0{,}01$ đến $10\,\mu$m ở $\lambda\approx550$ nm. Nó bắt đầu gần $0$ với phân tử (vùng **Rayleigh**, $Q_s\propto\lambda^{-4}$), tăng dốc qua vùng **hạt (Mie)** ($Q_s\propto\lambda^{-2}$) đến cực đại đầu khoảng $4$ gần $r\approx0{,}5$–$0{,}7\,\mu$m, rồi dao động và dừng gần $2$ cho **giọt nước và tinh thể băng** (**Fresnel**, $Q_s\propto\lambda^{0}$). Học ba hình elip như một bản đồ: phân tử $\to$ Rayleigh; aerosol dưới micromet đến micromet $\to$ Mie; giọt mây và lớn hơn $\to$ Fresnel.""", 2),

S(92, ("Question (1): why is the sky blue?", "Câu hỏi (1): vì sao bầu trời xanh?"),
  r"""**Why is the sky blue?** The slide's answer: $Q_s\propto1/\lambda^{4}$. Sunlight is white and enters an atmosphere whose molecules are Rayleigh scatterers; the short wavelengths (blue) are scattered about $7$ times more than the red, and the scattered light reaches your eye from every direction of the sky. A nuance for the oral exam: the Sun emits less violet than blue and our eyes are less sensitive to violet, so the scattered sky looks blue and not violet.""",
  r"""**Vì sao bầu trời xanh?** Câu trả lời của slide: $Q_s\propto1/\lambda^{4}$. Ánh nắng màu trắng đi vào một khí quyển mà các phân tử là vật tán xạ Rayleigh; các bước sóng ngắn (xanh) tán xạ nhiều hơn đỏ khoảng $7$ lần, và ánh sáng tán xạ đến mắt bạn từ mọi hướng của bầu trời. Một sắc thái cho phần thi vấn đáp: Mặt Trời phát ít tím hơn xanh và mắt ta kém nhạy với tím, nên bầu trời tán xạ trông xanh chứ không tím.""", 2,
  ex=[E(r"""Answer in three lines: why is the sky blue, and why is it not violet although violet is scattered even more?""",
        r"""Trả lời trong ba dòng: vì sao bầu trời xanh, và vì sao không tím dù tím bị tán xạ còn nhiều hơn?""",
        (r"""Molecules are Rayleigh scatterers ($\propto\lambda^{-4}$), so short wavelengths are scattered most. Violet is scattered more than blue, but the solar spectrum has less violet and the eye is much less sensitive to it; the sum looks blue.""", r"""Phân tử là vật tán xạ Rayleigh ($\propto\lambda^{-4}$), nên bước sóng ngắn bị tán xạ nhiều nhất. Tím bị tán xạ nhiều hơn xanh, nhưng phổ Mặt Trời ít tím hơn và mắt kém nhạy hơn nhiều với nó; tổng hợp trông xanh."""),
        r"""The first sentence is the slide's answer; the second is the standard refinement (solar spectrum of slide 73 and the eye response).""",
        r"""Câu đầu là đáp án của slide; câu thứ hai là sự tinh chỉnh chuẩn (phổ Mặt Trời ở trang 73 và đáp ứng của mắt).""")]),

S(93, ("Question (2): why are clouds white?", "Câu hỏi (2): vì sao mây trắng?"),
  r"""**Why are clouds white?** The slide's answer: $Q_s\propto\lambda^{0}$. Cloud droplets (tens of µm) are in the geometric regime, so **all wavelengths are scattered equally**; sunlight stays white after scattering. Compare with the sky of the previous slide: same sunlight, different regime, different colour.""",
  r"""**Vì sao mây trắng?** Câu trả lời của slide: $Q_s\propto\lambda^{0}$. Giọt mây (hàng chục µm) ở chế độ hình học, nên **mọi bước sóng bị tán xạ như nhau**; ánh nắng vẫn trắng sau tán xạ. So với bầu trời ở slide trước: cùng ánh nắng, khác chế độ, khác màu.""", 2),

S(94, ("Question (3): why are clouds bright?", "Câu hỏi (3): vì sao mây sáng?"),
  r"""**Why are clouds bright?** The slide's answer: **forward scattering**. Large particles scatter mostly forward ($g$ close to $1$, slide 88), so photons go through the cloud with little loss and many of them are scattered out toward the observer after several scatterings (multiple scattering): the cloud has a high reflectance and a high transmittance, not an absorption. Together with the two previous slides: **white = no wavelength dependence; bright = little absorption and strong forward scattering**.""",
  r"""**Vì sao mây sáng?** Câu trả lời của slide: **tán xạ về phía trước**. Hạt lớn tán xạ chủ yếu về phía trước ($g$ gần $1$, trang 88), nên photon đi qua mây ít mất mát và nhiều photon sau nhiều lần tán xạ (tán xạ nhiều lần) được tán xạ ra về phía người quan sát: mây có hệ số phản xạ cao và hệ số truyền qua cao, không hấp thụ. Cùng hai slide trước: **trắng = không phụ thuộc bước sóng; sáng = ít hấp thụ và tán xạ tiến mạnh**.""", 2),

S(95, ("Question (4): why are sunsets red?", "Câu hỏi (4): vì sao hoàng hôn đỏ?"),
  r"""**Why are sunsets red?** The slide's answer: **attenuation of the blue rays**. At sunset the Sun's light crosses a very long slant path through the atmosphere, along which the molecules scatter the blue light out of the beam (Rayleigh, $\lambda^{-4}$) much more than the red, so what remains in the direct beam is red (and the sky around the Sun is orange-red). Same law as the blue sky, seen in the direct beam instead of the scattered light.""",
  r"""**Vì sao hoàng hôn đỏ?** Câu trả lời của slide: **sự suy giảm của tia xanh**. Lúc hoàng hôn ánh sáng Mặt Trời đi qua một đường xiên rất dài trong khí quyển, dọc đó các phân tử tán xạ ánh sáng xanh ra khỏi chùm (Rayleigh, $\lambda^{-4}$) nhiều hơn hẳn ánh sáng đỏ, nên phần còn lại trong chùm trực tiếp là đỏ (và bầu trời quanh Mặt Trời màu cam đỏ). Cùng một định luật như bầu trời xanh, nhưng nhìn trong chùm trực tiếp thay vì ánh sáng tán xạ.""", 2,
  ex=[E(r"""Quantify the sunset (standard formula, not on the slide): the Rayleigh optical depth at the zenith is $\tau_R=0.008569\lambda^{-4}(1+0.0113\lambda^{-2}+0.00013\lambda^{-4})$ ($\lambda$ in µm). For an air mass of $12$ (about $85^\circ$ solar zenith angle), find the transmitted fractions $e^{-12\tau_R}$ at $400$ nm and $650$ nm.""",
        r"""Định lượng hoàng hôn (công thức chuẩn, không có trên slide): độ dày quang học Rayleigh ở thiên đỉnh là $\tau_R=0{,}008569\lambda^{-4}(1+0{,}0113\lambda^{-2}+0{,}00013\lambda^{-4})$ ($\lambda$ theo µm). Với khối lượng không khí $12$ (khoảng góc thiên đỉnh Mặt Trời $85^\circ$), tìm phần truyền qua $e^{-12\tau_R}$ ở $400$ nm và $650$ nm.""",
        (r"""$\tau_R(400)=0.360$, $\tau_R(650)=0.049$; transmitted: $1.3\,\%$ of blue and $55\,\%$ of red""", r"""$\tau_R(400)=0{,}360$, $\tau_R(650)=0{,}049$; truyền qua: $1{,}3\,\%$ ánh sáng xanh và $55\,\%$ ánh sáng đỏ"""),
        r"""$\tau_R(0.4)=0.008569\times39.06\times1.076=0.360$ and $\tau_R(0.65)=0.008569\times5.60\times1.027=0.0493$. Over an air mass $12$: $e^{-12\times0.360}=0.0133$ and $e^{-12\times0.0493}=0.553$. About $99\,\%$ of the blue is removed from the direct beam, against less than half of the red: the Sun looks red.""",
        r"""$\tau_R(0{,}4)=0{,}008569\times39{,}06\times1{,}076=0{,}360$ và $\tau_R(0{,}65)=0{,}008569\times5{,}60\times1{,}027=0{,}0493$. Trên khối lượng không khí $12$: $e^{-12\times0{,}360}=0{,}0133$ và $e^{-12\times0{,}0493}=0{,}553$. Khoảng $99\,\%$ ánh sáng xanh bị loại khỏi chùm trực tiếp, so với chưa đến một nửa ánh sáng đỏ: Mặt Trời trông đỏ.""",
        chk=["rel(math.exp(-12*0.008569*0.4**-4*(1+0.0113*0.4**-2+0.00013*0.4**-4)), 0.0133, 2e-2)", "rel(math.exp(-12*0.008569*0.65**-4*(1+0.0113*0.65**-2+0.00013*0.65**-4)), 0.553, 5e-3)"])]),

S(96, ("The radiative transfer equation (1/5)", "Phương trình truyền bức xạ (1/5)"),
  r"""The central equation of the course:

$$\frac{\mathrm dI(\tilde\nu)}{\mathrm dl}=-k_{\rm ext}(\tilde\nu)\,I(\tilde\nu)+J(\tilde\nu).$$

$I$ is the **spectral radiance**, $k_{\rm ext}$ the **extinction coefficient**, $J$ the **source function**. **Extinction = absorption + scattering**:

$$k_{\rm ext}(\tilde\nu)=\alpha(\tilde\nu)^{\rm gas}+s(\tilde\nu)^{\rm gas}+\alpha(\tilde\nu)^{\rm aerosol}+s(\tilde\nu)^{\rm aerosol},$$

with $\alpha$ the absorption coefficient and $s$ the scattering coefficient. Read it as the budget of page 81: the first term is the loss of photons from the line of sight (absorption and scattering out), the second term is the gain (emission and scattering in). Mistake to avoid: forgetting that **scattering also removes photons from the beam**, so it appears in $k_{\rm ext}$, not only in the source.""",
  r"""Phương trình trung tâm của khóa:

$$\frac{\mathrm dI(\tilde\nu)}{\mathrm dl}=-k_{\rm ext}(\tilde\nu)\,I(\tilde\nu)+J(\tilde\nu).$$

$I$ là **bức xạ phổ**, $k_{\rm ext}$ là **hệ số tiêu hao**, $J$ là **hàm nguồn**. **Tiêu hao = hấp thụ + tán xạ**:

$$k_{\rm ext}(\tilde\nu)=\alpha(\tilde\nu)^{\rm gas}+s(\tilde\nu)^{\rm gas}+\alpha(\tilde\nu)^{\rm aerosol}+s(\tilde\nu)^{\rm aerosol},$$

với $\alpha$ là hệ số hấp thụ và $s$ là hệ số tán xạ. Đọc nó như bảng ở trang 81: số hạng thứ nhất là mất photon khỏi đường ngắm (hấp thụ và tán xạ ra), số hạng thứ hai là được (phát xạ và tán xạ vào). Lỗi cần tránh: quên rằng **tán xạ cũng lấy photon khỏi chùm**, nên nó xuất hiện trong $k_{\rm ext}$, không chỉ trong nguồn.""", 3,
  why=(r"""The RTE is one of the three formulas of the Big 12. Be able to write it, name its three symbols and say what is in $k_{\rm ext}$ and in $J$.""",
       r"""RTE là một trong ba công thức của Big 12. Hãy viết được nó, gọi tên ba ký hiệu và nói trong $k_{\rm ext}$ và $J$ có gì."""),
  ex=[E(r"""For a layer with $\alpha_{\rm gas}=0.02$, $s_{\rm gas}=0.05$, $\alpha_{\rm aer}=0.10$, $s_{\rm aer}=0.40$ km⁻¹ compute $k_{\rm ext}$, the single-scattering albedo $\omega=s/k_{\rm ext}$ and the transmission of $1$ km.""",
        r"""Với một lớp có $\alpha_{\rm gas}=0{,}02$, $s_{\rm gas}=0{,}05$, $\alpha_{\rm aer}=0{,}10$, $s_{\rm aer}=0{,}40$ km⁻¹ tính $k_{\rm ext}$, albedo tán xạ đơn $\omega=s/k_{\rm ext}$ và độ truyền qua của $1$ km.""",
        (r"""$k_{\rm ext}=0.57$ km⁻¹; $\omega=0.79$; $t=e^{-0.57}=0.57$""", r"""$k_{\rm ext}=0{,}57$ km⁻¹; $\omega=0{,}79$; $t=e^{-0{,}57}=0{,}57$"""),
        r"""$k_{\rm ext}=0.02+0.05+0.10+0.40=0.57$ km⁻¹; $s=0.05+0.40=0.45$, so $\omega=0.45/0.57=0.79$ (a mostly scattering layer, like a thin haze); transmission of the direct beam over $1$ km $=e^{-0.57}=0.566$.""",
        r"""$k_{\rm ext}=0{,}02+0{,}05+0{,}10+0{,}40=0{,}57$ km⁻¹; $s=0{,}05+0{,}40=0{,}45$, nên $\omega=0{,}45/0{,}57=0{,}79$ (một lớp chủ yếu tán xạ, như màn sương mỏng); độ truyền qua của chùm trực tiếp trên $1$ km $=e^{-0{,}57}=0{,}566$.""",
        chk=["rel(0.02+0.05+0.10+0.40, 0.57, 1e-9)", "rel(0.45/0.57, 0.789, 2e-3)", "rel(math.exp(-0.57), 0.5655, 1e-3)"])]),

S(97, ("The RTE for a layer of gas (2/5): the integrated form", "RTE cho một lớp khí (2/5): dạng tích phân"),
  r"""Without scattering and in thermodynamic equilibrium the source function is $J(\tilde\nu)=\alpha(\tilde\nu)B(\tilde\nu,T)$ (emission coefficient equals absorption coefficient times the black body, Kirchhoff). The **integrated RTE** along the path $0\to L$ is

$$I(\tilde\nu,L)=I(\tilde\nu,0)\,e^{-\tau(0,L)}+\int_{0}^{\tau(0,L)}B\big(\tilde\nu,T(l)\big)\,e^{-\tau(l,L)}\,\mathrm d\tau,$$

with the **absorption optical depth**

$$\tau(l,L)=\int_{l}^{L}\alpha(l')\,\mathrm dl'.$$

Two terms: the radiation entering the layer, attenuated by Beer–Lambert; plus the emission of every slab, each attenuated by the gas between it and the instrument.""",
  r"""Không có tán xạ và ở cân bằng nhiệt động, hàm nguồn là $J(\tilde\nu)=\alpha(\tilde\nu)B(\tilde\nu,T)$ (hệ số phát xạ bằng hệ số hấp thụ nhân vật đen, Kirchhoff). **RTE tích phân** dọc đường $0\to L$ là

$$I(\tilde\nu,L)=I(\tilde\nu,0)\,e^{-\tau(0,L)}+\int_{0}^{\tau(0,L)}B\big(\tilde\nu,T(l)\big)\,e^{-\tau(l,L)}\,\mathrm d\tau,$$

với **độ dày quang học hấp thụ**

$$\tau(l,L)=\int_{l}^{L}\alpha(l')\,\mathrm dl'.$$

Hai số hạng: bức xạ vào lớp, bị suy giảm theo Beer–Lambert; cộng phát xạ của từng lát, mỗi lát bị khí giữa nó và thiết bị làm suy giảm.""", 3),

S(98, ("RTE for a homogeneous isothermal layer (3/5)", "RTE cho một lớp đồng nhất đẳng nhiệt (3/5)"),
  r"""For a layer of depth $D$ with constant concentration and temperature, the integral can be done. With the **transmission** $t_{\tilde\nu}=e^{-\tau(0,D)}$ and $J=J(\tilde\nu,T)$ constant,

$$I(\tilde\nu)=I(\tilde\nu,0)\,t_{\tilde\nu}+J(\tilde\nu,T)\,(1-t_{\tilde\nu}).$$

Read it: the output is the input times the transmission plus the source function times the **absorptivity** $1-t$ (the blue box of the slide). Limits to remember: a transparent layer ($t\to1$) lets the input through; an opaque layer ($t\to0$) shows only its own emission $J=\alpha B$, i.e. its temperature. This is why a thermal-infrared instrument looking at an opaque band sees the temperature of the layer, and in a window the temperature of the surface.""",
  r"""Với một lớp độ sâu $D$ có nồng độ và nhiệt độ không đổi, tích phân tính được. Với **độ truyền qua** $t_{\tilde\nu}=e^{-\tau(0,D)}$ và $J=J(\tilde\nu,T)$ không đổi,

$$I(\tilde\nu)=I(\tilde\nu,0)\,t_{\tilde\nu}+J(\tilde\nu,T)\,(1-t_{\tilde\nu}).$$

Đọc nó: đầu ra là đầu vào nhân độ truyền qua cộng hàm nguồn nhân **độ hấp thụ** $1-t$ (khung xanh của slide). Các giới hạn cần nhớ: lớp trong suốt ($t\to1$) cho đầu vào đi qua; lớp mờ đục ($t\to0$) chỉ cho thấy phát xạ của chính nó $J=\alpha B$, tức nhiệt độ của nó. Vì vậy thiết bị hồng ngoại nhiệt nhìn một dải mờ đục thấy nhiệt độ của lớp, và trong cửa sổ thì thấy nhiệt độ bề mặt.""", 3,
  why=(r"""$I=I_0t+J(1-t)$ is the formula to know by heart: it is used in every thermal-infrared problem.""",
       r"""$I=I_0t+J(1-t)$ là công thức phải thuộc lòng: nó dùng trong mọi bài toán hồng ngoại nhiệt."""),
  ex=[E(r"""A surface at $288$ K (emissivity $1$) is seen at $10\,\mu$m through a layer at $250$ K of optical depth $0.5$. Compute $I=B(288)\,t+B(250)\,(1-t)$ (SI units, W m⁻² sr⁻¹ m⁻¹) and the brightness temperature $T_b$ (the temperature whose Planck function gives $I$).""",
        r"""Một bề mặt ở $288$ K (hệ số phát xạ $1$) được nhìn ở $10\,\mu$m qua một lớp ở $250$ K có độ dày quang học $0{,}5$. Tính $I=B(288)\,t+B(250)\,(1-t)$ (đơn vị SI, W m⁻² sr⁻¹ m⁻¹) và nhiệt độ sáng $T_b$ (nhiệt độ mà hàm Planck cho $I$).""",
        r"""$t=0.607$; $I=6.41\times10^{6}$; $T_b=275.1$ K""",
        r"""$B(288\ \text{K})=8.11\times10^{6}$ and $B(250\ \text{K})=3.78\times10^{6}$ W m⁻² sr⁻¹ m⁻¹ at $10\,\mu$m. $t=e^{-0.5}=0.607$, so $I=0.607\times8.11\times10^{6}+0.393\times3.78\times10^{6}=6.41\times10^{6}$. Invert the Planck function: $T_b=hc/\{\lambda k\ln(1+2hc^{2}/\lambda^{5}I)\}=275.1$ K: the instrument sees a scene $13$ K colder than the surface because the cold layer absorbs and re-emits at its own temperature.""",
        r"""$B(288\ \text{K})=8{,}11\times10^{6}$ và $B(250\ \text{K})=3{,}78\times10^{6}$ W m⁻² sr⁻¹ m⁻¹ ở $10\,\mu$m. $t=e^{-0{,}5}=0{,}607$, nên $I=0{,}607\times8{,}11\times10^{6}+0{,}393\times3{,}78\times10^{6}=6{,}41\times10^{6}$. Đảo hàm Planck: $T_b=hc/\{\lambda k\ln(1+2hc^{2}/\lambda^{5}I)\}=275{,}1$ K: thiết bị thấy một cảnh lạnh hơn bề mặt $13$ K vì lớp lạnh hấp thụ và phát lại ở nhiệt độ của nó.""",
        chk=["rel(math.exp(-0.5), 0.6065, 1e-3)", "rel(math.exp(-0.5)*planck(10e-6, 288) + (1-math.exp(-0.5))*planck(10e-6, 250), 6.41e6, 2e-3)", "rel(H_PLANCK*C_LIGHT/(10e-6*K_B*math.log(1 + 2*H_PLANCK*C_LIGHT**2/((10e-6)**5*(math.exp(-0.5)*planck(10e-6, 288) + (1-math.exp(-0.5))*planck(10e-6, 250))))), 275.1, 1e-3)"])]),

S(99, ("RTE for $n$ homogeneous isothermal layers (4/5)", "RTE cho $n$ lớp đồng nhất đẳng nhiệt (4/5)"),
  r"""Chain the one-layer formula through $n$ layers: $I_1=I_0t_1+J_1(1-t_1)$; $I_2=I_0t_1t_2+J_1(1-t_1)t_2+J_2(1-t_2)$; and so on until

$$I_n=I_0t_1\cdots t_n+J_1(1-t_1)t_2\cdots t_n+\dots+J_{n-1}(1-t_{n-1})t_n+J_n(1-t_n).$$

Each layer emits $J_k(1-t_k)$, and that emission is attenuated by all the layers above it. In practice $I_0$ is: the **Sun's radiation outside the atmosphere** (limb occultation); the **black-body emission of the atmosphere** (limb emission); $\varepsilon_{\rm surf}B(T_{\rm surf})+(1-\varepsilon_{\rm surf})I_{\rm surf}$ (nadir, with the surface emissivity). This is the form used in numerical forward models (step 3 of slide 62).""",
  r"""Xâu công thức một lớp qua $n$ lớp: $I_1=I_0t_1+J_1(1-t_1)$; $I_2=I_0t_1t_2+J_1(1-t_1)t_2+J_2(1-t_2)$; và cứ thế cho đến

$$I_n=I_0t_1\cdots t_n+J_1(1-t_1)t_2\cdots t_n+\dots+J_{n-1}(1-t_{n-1})t_n+J_n(1-t_n).$$

Mỗi lớp phát $J_k(1-t_k)$, và phát xạ đó bị mọi lớp phía trên làm suy giảm. Trong thực tế $I_0$ là: **bức xạ Mặt Trời ngoài khí quyển** (limb che khuất); **phát xạ vật đen của khí quyển** (limb phát xạ); $\varepsilon_{\rm surf}B(T_{\rm surf})+(1-\varepsilon_{\rm surf})I_{\rm surf}$ (nadir, với hệ số phát xạ bề mặt). Đây là dạng dùng trong các mô hình thuận số (bước 3 của trang 62).""", 3,
  ex=[E(r"""Two layers with $t_1=0.8$, $t_2=0.5$, sources $J_1=60$, $J_2=40$ (arbitrary units) and input $I_0=100$. Compute $I_2$ with the formula of slide 99 and check it by applying the one-layer formula twice.""",
        r"""Hai lớp với $t_1=0{,}8$, $t_2=0{,}5$, nguồn $J_1=60$, $J_2=40$ (đơn vị tùy ý) và đầu vào $I_0=100$. Tính $I_2$ bằng công thức trang 99 và kiểm lại bằng cách áp dụng hai lần công thức một lớp.""",
        r"""$I_2=66$""",
        r"""Formula: $I_2=100\times0.8\times0.5+60\times0.2\times0.5+40\times0.5=40+6+20=66$. Twice: $I_1=100\times0.8+60\times0.2=92$; $I_2=92\times0.5+40\times0.5=66$. The two routes agree, which is the proof that the $n$-layer formula is the iteration of the one-layer one.""",
        r"""Công thức: $I_2=100\times0{,}8\times0{,}5+60\times0{,}2\times0{,}5+40\times0{,}5=40+6+20=66$. Hai lần: $I_1=100\times0{,}8+60\times0{,}2=92$; $I_2=92\times0{,}5+40\times0{,}5=66$. Hai cách khớp nhau, là chứng minh rằng công thức $n$ lớp là phép lặp của công thức một lớp.""",
        chk=["rel(100*0.8*0.5 + 60*0.2*0.5 + 40*0.5, 66, 1e-9)", "rel((100*0.8 + 60*0.2)*0.5 + 40*0.5, 66, 1e-9)"])]),

S(100, ("Optical depth (5/5): continuous and line spectra, $\\tau=\\sigma LN$", "Độ dày quang học (5/5): phổ liên tục và phổ vạch, $\\tau=\\sigma LN$"),
  r"""The optical depth in terms of the quantity we want, **the concentration $N_i$ of the species $i$**. **Continuous spectrum:** $\tau_{\tilde\nu}(L)=\sum_i\int_0^{L}\sigma_i(\tilde\nu,P(l),T(l))\,N_i(l)\,\mathrm dl$, with $\sigma_i$ the **absorption cross section**. **Line spectrum:** $\tau_{\tilde\nu}(L)=\sum_i\sum_j\int_0^{L}k^{i}_{\tilde\nu_j}(T(l))\,\Phi(\tilde\nu-\tilde\nu_j,P(l),T(l))\,N_i(l)\,\mathrm dl$, with $k$ the **intensity of the line $j$** of species $i$ and $\Phi$ the **line profile** (next pages). For a layer with a constant concentration $N_i$ over a distance $L$ the formula collapses to

$$\boxed{\tau_i=\sigma_iLN_i}$$

This is the equation that turns an absorption measurement into a quantity of gas: $N_i$ (or the column $LN_i$) is the goal, $\sigma_i$ comes from the spectroscopic databases (page 107).""",
  r"""Độ dày quang học theo đại lượng ta muốn, **nồng độ $N_i$ của chất $i$**. **Phổ liên tục:** $\tau_{\tilde\nu}(L)=\sum_i\int_0^{L}\sigma_i(\tilde\nu,P(l),T(l))\,N_i(l)\,\mathrm dl$, với $\sigma_i$ là **tiết diện hấp thụ**. **Phổ vạch:** $\tau_{\tilde\nu}(L)=\sum_i\sum_j\int_0^{L}k^{i}_{\tilde\nu_j}(T(l))\,\Phi(\tilde\nu-\tilde\nu_j,P(l),T(l))\,N_i(l)\,\mathrm dl$, với $k$ là **cường độ vạch $j$** của chất $i$ và $\Phi$ là **dạng vạch** (các trang sau). Với một lớp có nồng độ $N_i$ không đổi trên khoảng cách $L$ công thức rút gọn thành

$$\boxed{\tau_i=\sigma_iLN_i}$$

Đây là phương trình biến một phép đo hấp thụ thành một lượng chất khí: $N_i$ (hoặc cột $LN_i$) là mục tiêu, $\sigma_i$ lấy từ cơ sở dữ liệu quang phổ (trang 107).""", 3,
  why=(r"""$\tau=\sigma LN$ is one of the three formulas of the Big 12 and the heart of question 2: in one line it links the measurement to the gas amount.""",
       r"""$\tau=\sigma LN$ là một trong ba công thức của Big 12 và là trái tim của câu 2: trong một dòng nó nối phép đo với lượng chất khí."""),
  ex=[E(r"""(a) A NO₂ slant column of $5\times10^{15}$ molecules cm⁻² with $\sigma=5\times10^{-19}$ cm² (typical visible value, illustrative) gives what optical depth, and what transmission? (b) Ozone at $40$ ppb ($10^{12}$ cm⁻³) over $1$ km at the Hartley-band cross section $\sigma=1.1\times10^{-17}$ cm² (standard value) gives what $\tau$?""",
        r"""(a) Một cột xiên NO₂ $5\times10^{15}$ phân tử cm⁻² với $\sigma=5\times10^{-19}$ cm² (giá trị khả kiến điển hình, minh họa) cho độ dày quang học nào, và độ truyền qua nào? (b) Ozone ở $40$ ppb ($10^{12}$ cm⁻³) trên $1$ km với tiết diện dải Hartley $\sigma=1{,}1\times10^{-17}$ cm² (giá trị chuẩn) cho $\tau$ bằng bao nhiêu?""",
        (r"""(a) $\tau=2.5\times10^{-3}$, transmission $0.9975$; (b) $\tau=1.1$ (transmission $0.33$)""", r"""(a) $\tau=2{,}5\times10^{-3}$, độ truyền qua $0{,}9975$; (b) $\tau=1{,}1$ (độ truyền qua $0{,}33$)"""),
        r"""(a) $\tau=\sigma\times(LN)=5\times10^{-19}\times5\times10^{15}=2.5\times10^{-3}$, $t=e^{-0.0025}=0.9975$: a weak absorber, which is why precise differential methods are needed (slide 74). (b) $\tau=\sigma NL$ with $L=1$ km $=10^{5}$ cm: $1.1\times10^{-17}\times10^{12}\times10^{5}=1.1$ and $t=e^{-1.1}=0.33$: the strong UV absorption of ozone, which is why one kilometre of polluted air already absorbs two thirds of the $254$ nm light.""",
        r"""(a) $\tau=\sigma\times(LN)=5\times10^{-19}\times5\times10^{15}=2{,}5\times10^{-3}$, $t=e^{-0{,}0025}=0{,}9975$: một chất hấp thụ yếu, vì vậy cần các phương pháp vi phân chính xác (trang 74). (b) $\tau=\sigma NL$ với $L=1$ km $=10^{5}$ cm: $1{,}1\times10^{-17}\times10^{12}\times10^{5}=1{,}1$ và $t=e^{-1{,}1}=0{,}33$: hấp thụ UV mạnh của ozone, vì vậy một kilômét không khí ô nhiễm đã hấp thụ hai phần ba ánh sáng $254$ nm.""",
        chk=["rel(5e-19*5e15, 2.5e-3, 1e-9)", "rel(math.exp(-2.5e-3), 0.9975, 1e-4)", "rel(1.1e-17*1e12*1e5, 1.1, 1e-9)", "rel(math.exp(-1.1), 0.333, 5e-3)"]),
     E(r"""A gas column $LN$ doubles at the same cross section. By what factor does $\tau$ and, for a weak absorber ($\tau\ll1$), the absorbed fraction $1-e^{-\tau}$ change?""",
        r"""Cột khí $LN$ tăng gấp đôi ở cùng tiết diện. $\tau$ và, với chất hấp thụ yếu ($\tau\ll1$), phần bị hấp thụ $1-e^{-\tau}$ thay đổi bao nhiêu lần?""",
        (r"""$\tau\times2$; the absorbed fraction $\approx\times2$ (linear regime); for strong absorbers it saturates""", r"""$\tau\times2$; phần bị hấp thụ $\approx\times2$ (chế độ tuyến tính); với chất hấp thụ mạnh nó bão hòa"""),
        r"""$\tau=\sigma LN$ is linear in $LN$. For $\tau\ll1$, $1-e^{-\tau}\approx\tau$ so the absorption also doubles; for $\tau=2$, doubling gives $1-e^{-4}=0.982$ against $1-e^{-2}=0.865$, only $14\,\%$ more.""",
        r"""$\tau=\sigma LN$ tuyến tính theo $LN$. Với $\tau\ll1$, $1-e^{-\tau}\approx\tau$ nên hấp thụ cũng tăng gấp đôi; với $\tau=2$, gấp đôi cho $1-e^{-4}=0{,}982$ so với $1-e^{-2}=0{,}865$, chỉ nhiều hơn $14\,\%$.""",
        chk=["rel((1-math.exp(-4))/(1-math.exp(-2)), 1.135, 2e-3)"])]),

S(101, ("Natural line broadening", "Mở rộng vạch tự nhiên"),
  r"""**Spontaneous emission.** The population of the upper level $j$ decays as $N_j(t)=N_j(0)e^{-A_{ij}t}$, with $A_{ij}=1/\tau_j$ and $\tau_j$ the **lifetime of level $j$**. The emitted radiation $E(t)=E_0\cos(2\pi c\tilde\nu_{ji}t)\,e^{-A_{ij}t}$ is a damped wave; its Fourier transform gives the **line profile**, a **Lorentzian**

$$g(\tilde\nu-\tilde\nu_{ji})=\frac1\pi\frac{\gamma_n}{\gamma_n^{2}+(\tilde\nu-\tilde\nu_{ji})^{2}},\qquad\gamma_n=\frac{1}{2\pi c}\frac1{\tau_j}$$

(half width $\gamma_n$). In the infrared $\tau_j\sim10^{-3}$ s, so $\gamma_n\sim5\times10^{-9}$ cm⁻¹: natural broadening is tiny and never matters in the atmosphere. Idea to keep: **a shorter lifetime means a wider line** (energy–time uncertainty).""",
  r"""**Phát xạ tự phát.** Quần thể của mức trên $j$ suy giảm là $N_j(t)=N_j(0)e^{-A_{ij}t}$, với $A_{ij}=1/\tau_j$ và $\tau_j$ là **thời gian sống của mức $j$**. Bức xạ phát ra $E(t)=E_0\cos(2\pi c\tilde\nu_{ji}t)\,e^{-A_{ij}t}$ là một sóng tắt dần; biến đổi Fourier của nó cho **dạng vạch**, một **Lorentz**

$$g(\tilde\nu-\tilde\nu_{ji})=\frac1\pi\frac{\gamma_n}{\gamma_n^{2}+(\tilde\nu-\tilde\nu_{ji})^{2}},\qquad\gamma_n=\frac{1}{2\pi c}\frac1{\tau_j}$$

(nửa bề rộng $\gamma_n$). Ở hồng ngoại $\tau_j\sim10^{-3}$ s, nên $\gamma_n\sim5\times10^{-9}$ cm⁻¹: mở rộng tự nhiên rất nhỏ và không bao giờ quan trọng trong khí quyển. Ý cần giữ: **thời gian sống càng ngắn thì vạch càng rộng** (bất định năng lượng–thời gian).""", 2,
  ex=[E(r"""Compute the natural half width $\gamma_n=1/(2\pi c\tau_j)$ in cm⁻¹ for $\tau_j=10^{-3}$ s ($c=2.998\times10^{10}$ cm/s) and compare it with the Doppler width of $4\times10^{-3}$ cm⁻¹ (next page).""",
        r"""Tính nửa bề rộng tự nhiên $\gamma_n=1/(2\pi c\tau_j)$ theo cm⁻¹ với $\tau_j=10^{-3}$ s ($c=2{,}998\times10^{10}$ cm/s) và so với bề rộng Doppler $4\times10^{-3}$ cm⁻¹ (trang sau).""",
        (r"""$\gamma_n=5.3\times10^{-9}$ cm⁻¹, about $10^{6}$ times smaller than the Doppler width""", r"""$\gamma_n=5{,}3\times10^{-9}$ cm⁻¹, nhỏ hơn bề rộng Doppler khoảng $10^{6}$ lần"""),
        r"""$\gamma_n=1/(2\pi\times2.998\times10^{10}\times10^{-3})=5.31\times10^{-9}$ cm⁻¹, as the slide's "$\sim5\times10^{-9}$ cm⁻¹". Divided by $4\times10^{-3}$ it is $10^{-6}$: negligible.""",
        r"""$\gamma_n=1/(2\pi\times2{,}998\times10^{10}\times10^{-3})=5{,}31\times10^{-9}$ cm⁻¹, đúng "$\sim5\times10^{-9}$ cm⁻¹" của slide. Chia cho $4\times10^{-3}$ được $10^{-6}$: bỏ qua được.""",
        chk=["rel(1/(2*math.pi*2.99792458e10*1e-3), 5.31e-9, 2e-3)"])]),

S(102, ("Doppler broadening", "Mở rộng Doppler"),
  r"""Molecules move with random velocity $v_x$ along the line of sight. A molecule absorbs at $\tilde\nu=\tilde\nu_{ji}[1+(v_x/c)]$, and with the one-dimensional Maxwell–Boltzmann distribution of velocities the profile is a **Gaussian**

$$g(\tilde\nu-\tilde\nu_{ji})=\sqrt{\frac{\ln2}{\pi}}\frac1{\gamma_D}\exp\left\{-\ln2\left(\frac{\tilde\nu-\tilde\nu_{ji}}{\gamma_D}\right)^{2}\right\},$$

with half width

$$\gamma_D=\sqrt{\ln2}\,\frac{v_p}{c}\,\tilde\nu_{ji}=3.581\times10^{-7}\,\tilde\nu_{ji}\sqrt{\frac TM}$$

($T$ in K, $M$ the molar mass in g/mol). Doppler broadening **grows with wavenumber and with the square root of temperature, decreases for heavy molecules, and does not depend on pressure**. It dominates the line shape in the upper atmosphere.""",
  r"""Các phân tử chuyển động với vận tốc ngẫu nhiên $v_x$ dọc đường ngắm. Một phân tử hấp thụ ở $\tilde\nu=\tilde\nu_{ji}[1+(v_x/c)]$, và với phân bố vận tốc Maxwell–Boltzmann một chiều dạng vạch là một **Gauss**

$$g(\tilde\nu-\tilde\nu_{ji})=\sqrt{\frac{\ln2}{\pi}}\frac1{\gamma_D}\exp\left\{-\ln2\left(\frac{\tilde\nu-\tilde\nu_{ji}}{\gamma_D}\right)^{2}\right\},$$

với nửa bề rộng

$$\gamma_D=\sqrt{\ln2}\,\frac{v_p}{c}\,\tilde\nu_{ji}=3{,}581\times10^{-7}\,\tilde\nu_{ji}\sqrt{\frac TM}$$

($T$ theo K, $M$ là khối lượng mol theo g/mol). Mở rộng Doppler **tăng theo số sóng và theo căn bậc hai nhiệt độ, giảm với phân tử nặng, và không phụ thuộc áp suất**. Nó chi phối dạng vạch ở khí quyển trên cao.""", 3,
  ex=[E(r"""Compute the Doppler half width of a CH₄ line ($M=16$ g/mol) at $\tilde\nu=3000$ cm⁻¹ for $T=250$ K, and of a water-vapour line ($M=18$) at the same wavenumber.""",
        r"""Tính nửa bề rộng Doppler của một vạch CH₄ ($M=16$ g/mol) ở $\tilde\nu=3000$ cm⁻¹ cho $T=250$ K, và của một vạch hơi nước ($M=18$) ở cùng số sóng.""",
        (r"""CH₄: $4.2\times10^{-3}$ cm⁻¹; H₂O: $4.0\times10^{-3}$ cm⁻¹ (heavier molecule, narrower line)""", r"""CH₄: $4{,}2\times10^{-3}$ cm⁻¹; H₂O: $4{,}0\times10^{-3}$ cm⁻¹ (phân tử nặng hơn, vạch hẹp hơn)"""),
        r"""$\gamma_D=3.581\times10^{-7}\times3000\times\sqrt{250/16}=1.074\times10^{-3}\times3.953=4.25\times10^{-3}$ cm⁻¹. For $M=18$: $\sqrt{250/18}=3.727$ and $\gamma_D=4.00\times10^{-3}$ cm⁻¹. The few-$10^{-3}$ cm⁻¹ scale is the one of the Doppler line in the width-versus-altitude plot of slide 106.""",
        r"""$\gamma_D=3{,}581\times10^{-7}\times3000\times\sqrt{250/16}=1{,}074\times10^{-3}\times3{,}953=4{,}25\times10^{-3}$ cm⁻¹. Với $M=18$: $\sqrt{250/18}=3{,}727$ và $\gamma_D=4{,}00\times10^{-3}$ cm⁻¹. Thang vài $10^{-3}$ cm⁻¹ là thang của đường Doppler trong đồ thị bề rộng theo độ cao ở trang 106.""",
        chk=["rel(3.581e-7*3000*math.sqrt(250/16), 4.247e-3, 1e-3)", "rel(3.581e-7*3000*math.sqrt(250/18), 4.004e-3, 1e-3)"])]),

S(103, ("Pressure broadening", "Mở rộng do áp suất"),
  r"""**Spontaneous emission plus inelastic collisions.** The collisions with other molecules shorten the effective lifetime of the level: $N_j(t)=N_j(0)\exp\{-(A_{ij}+R_{kj})t\}$, so $\tau^{\rm eff}_j=1/(A_{ij}+R_{kj})$. For a collision between an active molecule A and a molecule of the medium B, the collision rate is

$$R_{kj}=N_B\,\bar v_{AB}\,\sigma_{AB},$$

with $N_B$ the density of the B particles, $\bar v_{AB}$ the average speed of A relative to B and $\sigma_{AB}=\pi(d_A+d_B)^{2}/4$ the effective collision cross section. The line is again Lorentzian, now with a width proportional to $R_{kj}$, hence to the **pressure** (density). Doppler does not depend on pressure and Lorentz grows with it: that is the whole story of the next pages.""",
  r"""**Phát xạ tự phát cộng va chạm không đàn hồi.** Va chạm với các phân tử khác làm ngắn thời gian sống hiệu dụng của mức: $N_j(t)=N_j(0)\exp\{-(A_{ij}+R_{kj})t\}$, nên $\tau^{\rm eff}_j=1/(A_{ij}+R_{kj})$. Với một va chạm giữa phân tử hoạt động A và phân tử của môi trường B, tốc độ va chạm là

$$R_{kj}=N_B\,\bar v_{AB}\,\sigma_{AB},$$

với $N_B$ là mật độ hạt B, $\bar v_{AB}$ là tốc độ trung bình của A so với B và $\sigma_{AB}=\pi(d_A+d_B)^{2}/4$ là tiết diện va chạm hiệu dụng. Vạch lại là Lorentz, nay có bề rộng tỉ lệ với $R_{kj}$, do đó với **áp suất** (mật độ). Doppler không phụ thuộc áp suất còn Lorentz tăng theo nó: đó là toàn bộ câu chuyện của các trang sau.""", 3,
  ex=[E(r"""Estimate the collision rate $R=N\bar v\sigma$ of a CO₂ molecule in air at the ground ($N=2.5\times10^{19}$ cm⁻³, $\bar v=6\times10^{4}$ cm/s, $d_A=d_B=0.37$ nm, $\sigma=\pi(d_A+d_B)^{2}/4$) and the corresponding Lorentz half width $\gamma_L=R/(2\pi c)$.""",
        r"""Ước lượng tốc độ va chạm $R=N\bar v\sigma$ của một phân tử CO₂ trong không khí ở mặt đất ($N=2{,}5\times10^{19}$ cm⁻³, $\bar v=6\times10^{4}$ cm/s, $d_A=d_B=0{,}37$ nm, $\sigma=\pi(d_A+d_B)^{2}/4$) và nửa bề rộng Lorentz tương ứng $\gamma_L=R/(2\pi c)$.""",
        (r"""$\sigma=4.3\times10^{-15}$ cm², $R=6.4\times10^{9}$ s⁻¹ (a collision every $0.16$ ns), $\gamma_L\approx0.03$ cm⁻¹""", r"""$\sigma=4{,}3\times10^{-15}$ cm², $R=6{,}4\times10^{9}$ s⁻¹ (một va chạm mỗi $0{,}16$ ns), $\gamma_L\approx0{,}03$ cm⁻¹"""),
        r"""$\sigma=\pi(0.74\times10^{-7}\,\text{cm})^{2}/4=4.3\times10^{-15}$ cm². $R=2.5\times10^{19}\times6\times10^{4}\times4.3\times10^{-15}=6.4\times10^{9}$ s⁻¹. $\gamma_L=R/(2\pi c)=6.4\times10^{9}/(2\pi\times2.998\times10^{10})=0.034$ cm⁻¹, the same order as real air-broadened half widths ($\sim0.07$ cm⁻¹): about ten thousand times the Doppler-free natural width and ten times the Doppler width at the ground. Crude hard-sphere model, order of magnitude only.""",
        r"""$\sigma=\pi(0{,}74\times10^{-7}\,\text{cm})^{2}/4=4{,}3\times10^{-15}$ cm². $R=2{,}5\times10^{19}\times6\times10^{4}\times4{,}3\times10^{-15}=6{,}4\times10^{9}$ s⁻¹. $\gamma_L=R/(2\pi c)=6{,}4\times10^{9}/(2\pi\times2{,}998\times10^{10})=0{,}034$ cm⁻¹, cùng bậc với nửa bề rộng mở rộng bởi không khí thật ($\sim0{,}07$ cm⁻¹): lớn hơn bề rộng tự nhiên hàng triệu lần và lớn hơn khoảng mười lần bề rộng Doppler ở mặt đất. Mô hình hạt cứng thô, chỉ đúng bậc độ lớn.""",
        chk=["rel(math.pi*(0.74e-7)**2/4, 4.30e-15, 5e-3)", "rel(2.5e19*6e4*math.pi*(0.74e-7)**2/4, 6.45e9, 1e-2)", "rel(2.5e19*6e4*math.pi*(0.74e-7)**2/4/(2*math.pi*2.99792458e10), 0.0342, 1e-2)"])]),

S(104, ("The Voigt profile: two shapes depending on pressure", "Dạng vạch Voigt: hai hình dạng tùy áp suất"),
  r"""The two broadenings act together, so the line profile is the **convolution** of the Doppler (Gaussian) $g_D$ and the Lorentz $g_L$ profiles:

$$g_V(\tilde\nu-\tilde\nu_{ji})=g_D*g_L=\frac1{\gamma_D}\sqrt{\frac{\ln2}{\pi}}\,K(x,y),$$

with the **reduced Voigt function** $K(x,y)=\frac y\pi\int_{-\infty}^{\infty}\frac{e^{-t^{2}}}{y^{2}+(x-t)^{2}}\mathrm dt$, $x=\sqrt{\ln2}(\tilde\nu-\tilde\nu_{ji})/\gamma_D$, $y=\sqrt{\ln2}\,\gamma_L/\gamma_D$. The graph compares the three shapes for the same area: the Doppler profile (red, tall and narrow with fast-falling wings), the pressure (Lorentz) profile (black, lower with long wings) and the Voigt profile in between (blue). The half width is approximately

$$\gamma_V\approx\sqrt{\gamma_D^{2}+\gamma_L^{2}}.$$""",
  r"""Hai cơ chế mở rộng tác động cùng nhau, nên dạng vạch là **tích chập** của dạng Doppler (Gauss) $g_D$ và dạng Lorentz $g_L$:

$$g_V(\tilde\nu-\tilde\nu_{ji})=g_D*g_L=\frac1{\gamma_D}\sqrt{\frac{\ln2}{\pi}}\,K(x,y),$$

với **hàm Voigt rút gọn** $K(x,y)=\frac y\pi\int_{-\infty}^{\infty}\frac{e^{-t^{2}}}{y^{2}+(x-t)^{2}}\mathrm dt$, $x=\sqrt{\ln2}(\tilde\nu-\tilde\nu_{ji})/\gamma_D$, $y=\sqrt{\ln2}\,\gamma_L/\gamma_D$. Đồ thị so ba hình dạng với cùng diện tích: dạng Doppler (đỏ, cao và hẹp với cánh tắt nhanh), dạng áp suất (Lorentz) (đen, thấp hơn với cánh dài) và dạng Voigt ở giữa (xanh dương). Nửa bề rộng xấp xỉ

$$\gamma_V\approx\sqrt{\gamma_D^{2}+\gamma_L^{2}}.$$""", 3,
  ex=[E(r"""For $\gamma_D=0.004$ cm⁻¹ and $\gamma_L=0.003$ cm⁻¹ compute $\gamma_V\approx\sqrt{\gamma_D^{2}+\gamma_L^{2}}$ and the damping parameter $D=\gamma_L/\gamma_V$ (slide 105). Which broadening dominates?""",
        r"""Với $\gamma_D=0{,}004$ cm⁻¹ và $\gamma_L=0{,}003$ cm⁻¹ tính $\gamma_V\approx\sqrt{\gamma_D^{2}+\gamma_L^{2}}$ và tham số tắt dần $D=\gamma_L/\gamma_V$ (trang 105). Cơ chế nào chi phối?""",
        (r"""$\gamma_V=0.005$ cm⁻¹; $D=0.6$: both matter, Doppler slightly more""", r"""$\gamma_V=0{,}005$ cm⁻¹; $D=0{,}6$: cả hai đều quan trọng, Doppler nhỉnh hơn"""),
        r"""$\gamma_V=\sqrt{0.004^{2}+0.003^{2}}=\sqrt{25\times10^{-6}}=0.005$ cm⁻¹ (a $3$–$4$–$5$ triangle), $D=0.003/0.005=0.6$: neither limit ($D=0$ pure Gaussian, $D=1$ pure Lorentzian) applies; the intermediate Voigt profile must be used.""",
        r"""$\gamma_V=\sqrt{0{,}004^{2}+0{,}003^{2}}=\sqrt{25\times10^{-6}}=0{,}005$ cm⁻¹ (tam giác $3$–$4$–$5$), $D=0{,}003/0{,}005=0{,}6$: không giới hạn nào ($D=0$ Gauss thuần, $D=1$ Lorentz thuần) áp dụng; phải dùng dạng Voigt trung gian.""",
        chk=["rel(math.sqrt(0.004**2+0.003**2), 0.005, 1e-9)", "rel(0.003/math.sqrt(0.004**2+0.003**2), 0.6, 1e-9)"])]),

S(105, ("Absorption line profiles (1/2): from Doppler to Lorentz", "Dạng vạch hấp thụ (1/2): từ Doppler đến Lorentz"),
  r"""A summary line from low to high pressure: **Doppler effect only** (Gaussian, $\gamma_D$) at low pressure; **both effects** (Voigt profile, $\gamma_V$) in between; **collisions only** (Lorentzian, $\gamma_L$) at high pressure. The control parameter is the **damping parameter** $D=\gamma_L/\gamma_V$, from $0$ (Gaussian) to $1$ (Lorentzian). The slide adds the key sentence: **the absorption line profiles depend on temperature and pressure at each atmospheric layer.** So in the lower atmosphere the lines are Lorentzian, in the stratosphere they are Voigt, in the mesosphere Doppler.""",
  r"""Một dòng tóm tắt từ áp suất thấp đến cao: **chỉ hiệu ứng Doppler** (Gauss, $\gamma_D$) ở áp suất thấp; **cả hai hiệu ứng** (dạng Voigt, $\gamma_V$) ở giữa; **chỉ va chạm** (Lorentz, $\gamma_L$) ở áp suất cao. Tham số điều khiển là **tham số tắt dần** $D=\gamma_L/\gamma_V$, từ $0$ (Gauss) đến $1$ (Lorentz). Slide thêm câu then chốt: **các dạng vạch hấp thụ phụ thuộc nhiệt độ và áp suất ở mỗi lớp khí quyển.** Vì vậy ở khí quyển dưới các vạch là Lorentz, ở tầng bình lưu là Voigt, ở trung quyển là Doppler.""", 2),

S(106, ("Absorption line profiles as a function of altitude (2/2)", "Dạng vạch hấp thụ theo độ cao (2/2)"),
  r"""Left: the **line width** (in cm⁻¹, $0$ to $0.10$) of the Doppler (red), Lorentz (blue) and Voigt (green) profiles against altitude ($0$–$100$ km). The Doppler width is nearly constant with altitude, the Lorentz width drops with the pressure, and the Voigt width follows the larger of the two; an inset enlarges the region $0$–$5\times10^{-3}$ cm⁻¹ where the curves merge. Right: spectra of HCl, CH₄ and NO₂ lines near $2925$–$2929$ cm⁻¹ at tangent heights from $17$ km to $65$ km, where the lines get narrower and sharper as the altitude rises. The conclusion of the slide: **with known profiles of atmospheric pressure and temperature, the variations of line widths with altitude provide information on the vertical distribution of the absorbing species.** That is how a high-resolution instrument retrieves profiles from a single spectrum.""",
  r"""Trái: **bề rộng vạch** (theo cm⁻¹, $0$ đến $0{,}10$) của dạng Doppler (đỏ), Lorentz (xanh dương) và Voigt (xanh lá) theo độ cao ($0$–$100$ km). Bề rộng Doppler gần như không đổi theo độ cao, bề rộng Lorentz giảm theo áp suất, và bề rộng Voigt theo cái lớn hơn trong hai; khung nhỏ phóng vùng $0$–$5\times10^{-3}$ cm⁻¹ nơi các đường hòa vào nhau. Phải: phổ các vạch HCl, CH₄ và NO₂ gần $2925$–$2929$ cm⁻¹ ở các độ cao tiếp tuyến từ $17$ km đến $65$ km, nơi các vạch hẹp và sắc hơn khi độ cao tăng. Kết luận của slide: **khi biết phân bố áp suất và nhiệt độ khí quyển, sự thay đổi bề rộng vạch theo độ cao cho thông tin về phân bố thẳng đứng của chất hấp thụ.** Đó là cách một thiết bị phân giải cao lấy lại phân bố từ một phổ duy nhất.""", 3,
  why=(r"""The idea that the line shape carries altitude information is the physical basis for profile retrievals from a high-resolution spectrum (W6).""",
       r"""Ý rằng dạng vạch mang thông tin độ cao là cơ sở vật lý cho phép lấy lại phân bố từ phổ phân giải cao (W6)."""),
  ex=[E(r"""The Lorentz half width scales with pressure, $\gamma_L(p)=\gamma_L(p_0)\,p/p_0$ (ignoring the temperature dependence). With $\gamma_L(1013\ \text{hPa})=0.07$ cm⁻¹ and a Doppler width $\gamma_D=0.004$ cm⁻¹, at which pressure and (with $H=8.3$ km) at which altitude are the two equal?""",
        r"""Nửa bề rộng Lorentz tỉ lệ với áp suất, $\gamma_L(p)=\gamma_L(p_0)\,p/p_0$ (bỏ qua sự phụ thuộc nhiệt độ). Với $\gamma_L(1013\ \text{hPa})=0{,}07$ cm⁻¹ và bề rộng Doppler $\gamma_D=0{,}004$ cm⁻¹, hai bề rộng bằng nhau ở áp suất nào và (với $H=8{,}3$ km) ở độ cao nào?""",
        (r"""$p=1013\times0.004/0.07=58$ hPa, $z=H\ln(1013/58)=23.7$ km: above this the line is mostly Doppler""", r"""$p=1013\times0{,}004/0{,}07=58$ hPa, $z=H\ln(1013/58)=23{,}7$ km: phía trên đó vạch chủ yếu là Doppler"""),
        r"""Set $\gamma_L(p)=\gamma_D$: $p=p_0\gamma_D/\gamma_L(p_0)=1013\times0.004/0.07=57.9$ hPa. With $p=p_0e^{-z/H}$: $z=H\ln(p_0/p)=8.3\times\ln17.5=23.7$ km. Below about $24$ km the lines are Lorentz-dominated, above they are Voigt then Doppler: the crossing lies in the lower stratosphere, consistent with the order of magnitude of the plot (the exact altitude depends on the line and the temperature profile).""",
        r"""Đặt $\gamma_L(p)=\gamma_D$: $p=p_0\gamma_D/\gamma_L(p_0)=1013\times0{,}004/0{,}07=57{,}9$ hPa. Với $p=p_0e^{-z/H}$: $z=H\ln(p_0/p)=8{,}3\times\ln17{,}5=23{,}7$ km. Dưới khoảng $24$ km các vạch do Lorentz chi phối, phía trên là Voigt rồi Doppler: điểm giao nằm ở tầng bình lưu dưới, phù hợp bậc độ lớn của đồ thị (độ cao chính xác phụ thuộc vạch và phân bố nhiệt độ).""",
        chk=["rel(1013*0.004/0.07, 57.9, 1e-3)", "rel(8.3*math.log(1013/(1013*0.004/0.07)), 23.7, 3e-3)"])]),

S(107, ("Spectroscopic databases: HITRAN and GEISA", "Cơ sở dữ liệu quang phổ: HITRAN và GEISA"),
  r"""The listing shows lines of the **HITRAN** database (www.cfa.harvard.edu/hitran) with the logo of HITRAN and of **GEISA** (ara.lmd.polytechnique.fr, public products). Each row is one absorption line: molecule and isotopologue, line position $\tilde\nu_j$ (cm⁻¹), **line intensity** $k_j$, broadening parameters (air and self), lower-state energy, the temperature exponent and quantum numbers. These are the numbers $k^{i}_{\tilde\nu_j}$ and the widths used in the optical depth of page 100; databases are the input of step 3 of slide 62. In an exam say: **retrieval needs the spectroscopy: no database, no forward model.**""",
  r"""Bảng liệt kê các vạch của cơ sở dữ liệu **HITRAN** (www.cfa.harvard.edu/hitran) với logo HITRAN và **GEISA** (ara.lmd.polytechnique.fr, sản phẩm công khai). Mỗi hàng là một vạch hấp thụ: phân tử và đồng vị, vị trí vạch $\tilde\nu_j$ (cm⁻¹), **cường độ vạch** $k_j$, các tham số mở rộng (do không khí và do chính nó), năng lượng mức dưới, số mũ nhiệt độ và các số lượng tử. Đó là các số $k^{i}_{\tilde\nu_j}$ và các bề rộng dùng trong độ dày quang học ở trang 100; cơ sở dữ liệu là đầu vào của bước 3 ở trang 62. Khi thi hãy nói: **lấy lại cần quang phổ: không có cơ sở dữ liệu thì không có mô hình thuận.**""", 2,
  ex=[E(r"""Name two spectroscopic databases of slide 107 and three quantities per line that a forward model reads from them.""",
        r"""Nêu hai cơ sở dữ liệu quang phổ ở trang 107 và ba đại lượng cho mỗi vạch mà mô hình thuận đọc từ chúng.""",
        (r"""HITRAN and GEISA; line position, line intensity, pressure-broadening width (also lower-state energy and temperature exponent).""", r"""HITRAN và GEISA; vị trí vạch, cường độ vạch, bề rộng mở rộng do áp suất (cũng như năng lượng mức dưới và số mũ nhiệt độ)."""),
        r"""These are the quantities that enter the optical depth of slide 100: the position $\tilde\nu_j$, the intensity $k$ and the profile $\Phi$ (which needs the widths and their temperature dependence).""",
        r"""Đây là các đại lượng đi vào độ dày quang học ở trang 100: vị trí $\tilde\nu_j$, cường độ $k$ và dạng vạch $\Phi$ (cần các bề rộng và sự phụ thuộc nhiệt độ của chúng).""")]),
]
