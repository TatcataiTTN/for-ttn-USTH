# -*- coding: utf-8 -*-
"""ARS lecture W6 (deck pages 108-124): Retrieval of the atmospheric composition: DOAS, least squares, averaging kernels. Slide-by-slide teaching script, English and Vietnamese.
Source: lecture master of J. Cuesta (UPEC), Master Space 2026-2027. Every page was looked at as a picture. Formulas were read from the page images."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lec_lib import S, E

LECTURE = dict(id="W6", pages=17,
    title=("Retrieval: DOAS, least squares and averaging kernels", "Phép lấy lại: DOAS, bình phương tối thiểu và hạt nhân trung bình"),
    chapter="Deck pages 108–124 · Trang 108–124",
    books="Lecture master of J. Cuesta (UPEC). Figures are credited on the slides (TROPOMI ATBD, MIPAS/ESRIN summer school 2003, IASI, Steck 2002, Clerbaux et al. 2009). The numerical examples of the exercises are illustrative, with computed answers.",
    intro=(r"""A retrieval turns a measured spectrum into a quantity of gas. The slide's own summary: **a total column is retrieved with DOAS; a vertical profile needs a full optimal-estimation scheme.** DOAS is a clever use of Beer–Lambert (separate the slowly varying part of the spectrum from the fast structure of the gas). Optimal estimation is a least-squares fit with a constraint, whose result is $\hat{\mathbf x}=\mathbf x_a+\mathbf A(\mathbf x-\mathbf x_a)+\varepsilon$: the answer is a mixture of the truth and of the prior, and the **averaging-kernel matrix $\mathbf A$** tells you how much of each.

Plan (about 50 minutes): DOAS and the air mass factor (pages 108–112, 15 min); the general concept and the cost function (113–116, 12 min); the key variables: Jacobians, averaging kernels, DOFS and error budget (117–121, 15 min); the molecules that can be retrieved (122–124, 8 min).

The study modules that use this part: **M3 · Trace-gas retrieval** and **M5 · Averaging kernels**. The cost function (page 115) and the averaging-kernel relation (page 118) are two of the three formulas of the Big 12.""",
           r"""Một phép lấy lại biến một phổ đo được thành một lượng chất khí. Tóm tắt của chính slide: **cột tổng được lấy lại bằng DOAS; một phân bố thẳng đứng cần một sơ đồ ước lượng tối ưu đầy đủ.** DOAS là cách dùng khéo Beer–Lambert (tách phần phổ biến thiên chậm khỏi cấu trúc nhanh của chất khí). Ước lượng tối ưu là phép khớp bình phương tối thiểu có ràng buộc, kết quả là $\hat{\mathbf x}=\mathbf x_a+\mathbf A(\mathbf x-\mathbf x_a)+\varepsilon$: đáp số là hỗn hợp của sự thật và của tiên nghiệm, và **ma trận hạt nhân trung bình $\mathbf A$** cho biết mỗi thứ bao nhiêu.

Kế hoạch (khoảng 50 phút): DOAS và hệ số khối lượng không khí (trang 108–112, 15 phút); khái niệm chung và hàm chi phí (113–116, 12 phút); các biến then chốt: Jacobian, hạt nhân trung bình, DOFS và ngân sách sai số (117–121, 15 phút); các phân tử có thể lấy lại (122–124, 8 phút).

Module của site dùng phần này: **M3 · Trace-gas retrieval** và **M5 · Averaging kernels**. Hàm chi phí (trang 115) và hệ thức hạt nhân trung bình (trang 118) là hai trong ba công thức của Big 12."""))

SLIDES = [
S(108, ("Section: retrieval of the atmospheric composition", "Phần: lấy lại thành phần khí quyển"),
  r"""A section divider. From here we go from the radiative transfer equation (W5) to the inverse problem: given the measured spectrum, find the gas.""",
  r"""Một trang chia phần. Từ đây ta đi từ phương trình truyền bức xạ (W5) đến bài toán ngược: biết phổ đo, tìm chất khí.""", 1),

S(109, ("Retrieval: total column with DOAS, profile with optimal estimation", "Lấy lại: cột tổng bằng DOAS, phân bố bằng ước lượng tối ưu"),
  r"""Two questions, two methods. **Total column retrieval $\to$ Differential Optical Absorption Spectroscopy (DOAS).** **Vertical profile $\to$ a full optimal estimation scheme.** This is the dividing line of the chapter: DOAS gives one number per pixel (a column) with a simple and fast fit; optimal estimation gives several numbers (a profile) at the price of a constrained fit and an averaging kernel to interpret. Pick the tool from the question asked.""",
  r"""Hai câu hỏi, hai phương pháp. **Lấy lại cột tổng $\to$ Quang phổ hấp thụ quang học vi sai (DOAS).** **Phân bố thẳng đứng $\to$ một sơ đồ ước lượng tối ưu đầy đủ.** Đây là ranh giới của chương: DOAS cho một con số mỗi pixel (một cột) bằng phép khớp đơn giản và nhanh; ước lượng tối ưu cho nhiều con số (một phân bố) với cái giá là phép khớp có ràng buộc và một hạt nhân trung bình phải diễn giải. Chọn công cụ theo câu hỏi.""", 2,
  ex=[E(r"""For each task choose DOAS or optimal estimation: (a) daily NO₂ tropospheric column map from TROPOMI; (b) an ozone profile from IASI; (c) the HCHO column over a city.""",
        r"""Với mỗi nhiệm vụ chọn DOAS hay ước lượng tối ưu: (a) bản đồ cột NO₂ tầng đối lưu hằng ngày từ TROPOMI; (b) một phân bố ozone từ IASI; (c) cột HCHO trên một thành phố.""",
        (r"""(a) DOAS (column); (b) optimal estimation (profile); (c) DOAS (column).""", r"""(a) DOAS (cột); (b) ước lượng tối ưu (phân bố); (c) DOAS (cột)."""),
        r"""Slide 109: a total column is a DOAS product; a vertical profile needs optimal estimation.""",
        r"""Trang 109: cột tổng là sản phẩm của DOAS; phân bố thẳng đứng cần ước lượng tối ưu.""")]),

S(110, ("DOAS: separating the high and low frequencies of the spectrum", "DOAS: tách thành phần tần số cao và thấp của phổ"),
  r"""**DOAS is the most widely used method to derive atmospheric trace-gas constituents in the UV-visible, based on absorption spectroscopy.** The key idea: **separate the high- and low-frequency components of the reflectance spectrum.** The cross section of a gas is split as $\sigma=\sigma_{\rm low}+\sigma'$: the slowly varying part $\sigma_b$ is absorbed, together with scattering, in a low-order polynomial, and the **differential cross section $\sigma'$ (the sharp structure) is the high-frequency part used for the fit.** The figure (a) shows the intensity $I_0$ without the gas, $I_0'$ with the polynomial and $I'$ with the gas: the **reduction in intensity $D'$ is due to the differential absorption cross section $\sigma'$** of the trace gas (figure b). DOAS can resolve **several gases simultaneously**. The basis is Beer–Lambert, $I=I_0\exp(-\sigma cL)$ with $\sigma$ the cross section, $c$ the concentration of the absorber and $L$ the light path through the absorber.""",
  r"""**DOAS là phương pháp được dùng rộng rãi nhất để suy ra các thành phần khí vết trong UV-khả kiến, dựa trên quang phổ hấp thụ.** Ý chính: **tách thành phần tần số cao và thấp của phổ phản xạ.** Tiết diện của một chất khí được tách là $\sigma=\sigma_{\rm low}+\sigma'$: phần biến thiên chậm $\sigma_b$ được gộp, cùng với tán xạ, vào một đa thức bậc thấp, còn **tiết diện vi sai $\sigma'$ (cấu trúc sắc nét) là phần tần số cao dùng cho phép khớp.** Hình (a) cho cường độ $I_0$ không có chất khí, $I_0'$ với đa thức và $I'$ với chất khí: **sự giảm cường độ $D'$ do tiết diện hấp thụ vi sai $\sigma'$** của khí vết (hình b). DOAS phân giải được **nhiều chất khí cùng lúc**. Cơ sở là Beer–Lambert, $I=I_0\exp(-\sigma cL)$ với $\sigma$ là tiết diện, $c$ là nồng độ chất hấp thụ và $L$ là đường đi của ánh sáng qua chất hấp thụ.""", 3,
  why=(r"""DOAS is the standard answer to "how do you retrieve NO₂ (or O₃, HCHO, SO₂...) columns from a UV-visible spectrum?" Say it in three lines: Beer–Lambert, high-pass the cross section, fit the slant column.""",
       r"""DOAS là câu trả lời chuẩn cho "làm sao lấy lại cột NO₂ (hoặc O₃, HCHO, SO₂...) từ một phổ UV-khả kiến?" Nói trong ba dòng: Beer–Lambert, lọc cao tần tiết diện, khớp cột xiên."""),
  ex=[E(r"""A DOAS fit of a spectral window finds a differential optical depth of $D'=6\times10^{-4}$ at the NO₂ absorption peak, where the differential cross section is $\sigma'=2\times10^{-19}$ cm² (illustrative value). What is the slant column?""",
        r"""Một phép khớp DOAS của một cửa sổ phổ thấy độ dày quang học vi sai $D'=6\times10^{-4}$ ở đỉnh hấp thụ NO₂, nơi tiết diện vi sai là $\sigma'=2\times10^{-19}$ cm² (giá trị minh họa). Cột xiên bằng bao nhiêu?""",
        (r"""$SC=D'/\sigma'=3\times10^{15}$ molecules cm⁻²""", r"""$SC=D'/\sigma'=3\times10^{15}$ phân tử cm⁻²"""),
        r"""From $I=I_0e^{-\sigma'SC}$ the differential optical depth is $D'=\ln(I_0'/I)=\sigma'SC$, so $SC=6\times10^{-4}/2\times10^{-19}=3\times10^{15}$ molecules cm⁻². That is a typical tropospheric NO₂ column over a polluted area; the signal of $0.06\,\%$ shows why DOAS needs a very high signal-to-noise ratio and only fits the differential structure.""",
        r"""Từ $I=I_0e^{-\sigma'SC}$ độ dày quang học vi sai là $D'=\ln(I_0'/I)=\sigma'SC$, nên $SC=6\times10^{-4}/2\times10^{-19}=3\times10^{15}$ phân tử cm⁻². Đó là cột NO₂ tầng đối lưu điển hình trên vùng ô nhiễm; tín hiệu $0{,}06\,\%$ cho thấy vì sao DOAS cần tỉ số tín hiệu trên nhiễu rất cao và chỉ khớp cấu trúc vi sai.""",
        chk="rel(6e-4/2e-19, 3e15, 1e-9)")]),

S(111, ("The DOAS equation", "Phương trình DOAS"),
  r"""The full forward model for a UV-visible measurement (TROPOMI ATBD):

$$I(\lambda,\Theta)=\alpha(\lambda,\Theta)\,I_0(\lambda)\exp\Big\{-\int\Big(\sum_{j=1}^{J}\sigma_j(\lambda)\rho_j(s)+\sigma_{M{\rm sca}}(\lambda)\rho_{M{\rm sca}}(s)+\sigma_{R{\rm sca}}(\lambda)\rho_{R{\rm sca}}(s)\Big)\mathrm ds\Big\}.$$

$I$ is the intensity measured by the instrument, $I_0$ the unattenuated intensity, $\alpha$ the scattering efficiency; the exponent is the **attenuation by absorption by the trace gases $j$, by Mie scattering and by Rayleigh scattering**, integrated over the light path $\mathrm ds$. The **slant column** of gas $j$ is $SC_j=\int\rho_j(s)\,\mathrm ds$, the integrated amount of absorber along the light path. Because the scattering terms **vary smoothly with wavelength** they are approximated by a **low-order polynomial**, and the absorption cross sections are split into low- and high-frequency parts $\sigma=\sigma_{\rm low}+\sigma'$. The plot shows a typical NO₂ fitting window ($405$–$465$ nm) with the reference cross sections of NO₂, O₃, H₂O, O₂–O₂ and the Ring effect.""",
  r"""Mô hình thuận đầy đủ cho một phép đo UV-khả kiến (TROPOMI ATBD):

$$I(\lambda,\Theta)=\alpha(\lambda,\Theta)\,I_0(\lambda)\exp\Big\{-\int\Big(\sum_{j=1}^{J}\sigma_j(\lambda)\rho_j(s)+\sigma_{M{\rm sca}}(\lambda)\rho_{M{\rm sca}}(s)+\sigma_{R{\rm sca}}(\lambda)\rho_{R{\rm sca}}(s)\Big)\mathrm ds\Big\}.$$

$I$ là cường độ thiết bị đo, $I_0$ là cường độ không bị suy giảm, $\alpha$ là hiệu suất tán xạ; số mũ là **sự suy giảm do hấp thụ bởi các khí vết $j$, do tán xạ Mie và do tán xạ Rayleigh**, lấy tích phân trên đường đi ánh sáng $\mathrm ds$. **Cột xiên** của chất khí $j$ là $SC_j=\int\rho_j(s)\,\mathrm ds$, lượng chất hấp thụ tích phân dọc đường đi ánh sáng. Vì các số hạng tán xạ **biến thiên trơn theo bước sóng** nên chúng được xấp xỉ bằng một **đa thức bậc thấp**, và các tiết diện hấp thụ được tách thành phần tần số thấp và cao $\sigma=\sigma_{\rm low}+\sigma'$. Đồ thị cho một cửa sổ khớp NO₂ điển hình ($405$–$465$ nm) với các tiết diện tham chiếu của NO₂, O₃, H₂O, O₂–O₂ và hiệu ứng Ring.""", 3,
  ex=[E(r"""Compute the slant column of an absorber with constant number density $\rho=10^{10}$ cm⁻³ along a path of $5$ km, $SC=\int\rho\,\mathrm ds$, and the slant optical depth for $\sigma=2\times10^{-19}$ cm².""",
        r"""Tính cột xiên của một chất hấp thụ có mật độ số không đổi $\rho=10^{10}$ cm⁻³ dọc đường đi $5$ km, $SC=\int\rho\,\mathrm ds$, và độ dày quang học xiên với $\sigma=2\times10^{-19}$ cm².""",
        r"""$SC=5\times10^{15}$ cm⁻²; $\tau=10^{-3}$""",
        r"""$SC=\rho\times s=10^{10}\times5\times10^{5}\,\text{cm}=5\times10^{15}$ molecules cm⁻² (the same as $\tau=\sigma\,L\,N$ of slide 100). $\tau=2\times10^{-19}\times5\times10^{15}=10^{-3}$: a weak absorption, as in slide 74.""",
        r"""$SC=\rho\times s=10^{10}\times5\times10^{5}\,\text{cm}=5\times10^{15}$ phân tử cm⁻² (giống $\tau=\sigma\,L\,N$ ở trang 100). $\tau=2\times10^{-19}\times5\times10^{15}=10^{-3}$: hấp thụ yếu, như ở trang 74.""",
        chk=["rel(1e10*5e5, 5e15, 1e-9)", "rel(2e-19*5e15, 1e-3, 1e-9)"])]),

S(112, ("The air mass factor: slant column to vertical column", "Hệ số khối lượng không khí: từ cột xiên sang cột thẳng đứng"),
  r"""DOAS gives the **slant column** $S$ (along the light path). The quantity wanted is the **vertical column** $V$. Their ratio is the **air mass factor** $M=S/V$. The AMF is **computed with a radiative transfer code** and depends on the **viewing geometry and wavelength, the vertical distribution of the absorber, clouds, aerosols and the surface albedo**. With the altitude-dependent AMF $m_l(\mathbf b)$ of each layer $l$, the partial gas column $x_l$ and a layer-specific correction factor $c_l$ (for instance for temperature),

$$M=\frac{\sum_l m_l(\mathbf b)\,x_l\,c_l}{\sum_l x_l},$$

and the **DOAS-type averaging kernel** (information on the measurement's vertical sensitivity) is $A_l=m_l/M_t$ with $M_t$ the total AMF. The AMF is usually the largest source of error in a tropospheric column.""",
  r"""DOAS cho **cột xiên** $S$ (dọc đường đi ánh sáng). Đại lượng cần là **cột thẳng đứng** $V$. Tỉ số của chúng là **hệ số khối lượng không khí** $M=S/V$. AMF được **tính bằng mã truyền bức xạ** và phụ thuộc **hình học quan sát và bước sóng, phân bố thẳng đứng của chất hấp thụ, mây, aerosol và albedo bề mặt**. Với AMF phụ thuộc độ cao $m_l(\mathbf b)$ của mỗi lớp $l$, cột khí riêng phần $x_l$ và một hệ số hiệu chỉnh riêng của lớp $c_l$ (ví dụ cho nhiệt độ),

$$M=\frac{\sum_l m_l(\mathbf b)\,x_l\,c_l}{\sum_l x_l},$$

và **hạt nhân trung bình kiểu DOAS** (thông tin về độ nhạy thẳng đứng của phép đo) là $A_l=m_l/M_t$ với $M_t$ là AMF tổng. AMF thường là nguồn sai số lớn nhất của một cột tầng đối lưu.""", 3,
  why=(r"""The AMF is where clouds, aerosols and albedo enter a DOAS column. Typical question: "why does a DOAS tropospheric column depend on the vertical profile of the gas?".""",
       r"""AMF là nơi mây, aerosol và albedo đi vào một cột DOAS. Câu hỏi điển hình: "vì sao một cột tầng đối lưu DOAS phụ thuộc phân bố thẳng đứng của chất khí?"."""),
  ex=[E(r"""A three-layer atmosphere has partial columns $x=(1,2,1)\times10^{15}$ cm⁻² and layer AMFs $m=(0.5,1.5,2.5)$, with $c_l=1$. Compute the total AMF $M$, the slant column $S$ for $V=4\times10^{15}$ and the DOAS averaging kernel $A_l=m_l/M$.""",
        r"""Một khí quyển ba lớp có cột riêng phần $x=(1,2,1)\times10^{15}$ cm⁻² và AMF của các lớp $m=(0{,}5;1{,}5;2{,}5)$, với $c_l=1$. Tính AMF tổng $M$, cột xiên $S$ với $V=4\times10^{15}$ và hạt nhân trung bình kiểu DOAS $A_l=m_l/M$.""",
        (r"""$M=1.5$; $S=6\times10^{15}$ cm⁻²; $A=(0.33,\,1.0,\,1.67)$""", r"""$M=1{,}5$; $S=6\times10^{15}$ cm⁻²; $A=(0{,}33;\,1{,}0;\,1{,}67)$"""),
        r"""$M=(0.5\times1+1.5\times2+2.5\times1)/4=6/4=1.5$. $S=MV=1.5\times4\times10^{15}=6\times10^{15}$ cm⁻². $A_l=m_l/M=0.33,\ 1.0,\ 1.67$: the instrument is $5$ times more sensitive to the top layer than to the bottom one, a typical result for solar backscatter above a dark surface.""",
        r"""$M=(0{,}5\times1+1{,}5\times2+2{,}5\times1)/4=6/4=1{,}5$. $S=MV=1{,}5\times4\times10^{15}=6\times10^{15}$ cm⁻². $A_l=m_l/M=0{,}33;\ 1{,}0;\ 1{,}67$: thiết bị nhạy với lớp trên gấp $5$ lần lớp dưới, kết quả điển hình cho tán xạ ngược Mặt Trời trên bề mặt tối.""",
        chk=["rel((0.5*1+1.5*2+2.5*1)/4, 1.5, 1e-9)", "rel(1.5*4e15, 6e15, 1e-9)", "rel(2.5/1.5, 1.667, 1e-3)"]),
     E(r"""For a stratospheric absorber the geometric AMF is $M=1/\cos\theta_0+1/\cos\theta$ for a nadir instrument ($\theta_0$ solar zenith angle, $\theta$ viewing zenith angle; not on the slide). Find $M$ for $\theta_0=60^\circ$, $\theta=0^\circ$ and the vertical column if $S=3\times10^{16}$ cm⁻².""",
        r"""Với chất hấp thụ tầng bình lưu, AMF hình học là $M=1/\cos\theta_0+1/\cos\theta$ cho thiết bị nadir ($\theta_0$ góc thiên đỉnh Mặt Trời, $\theta$ góc thiên đỉnh quan sát; không có trên slide). Tìm $M$ với $\theta_0=60^\circ$, $\theta=0^\circ$ và cột thẳng đứng nếu $S=3\times10^{16}$ cm⁻².""",
        r"""$M=2+1=3$; $V=S/M=10^{16}$ cm⁻²""",
        r"""$1/\cos60^\circ=2$ and $1/\cos0^\circ=1$, so $M=3$ and $V=S/M=3\times10^{16}/3=10^{16}$ cm⁻². The light crosses the absorbing layer once on the way in (slanted by the Sun) and once on the way out (vertical).""",
        r"""$1/\cos60^\circ=2$ và $1/\cos0^\circ=1$, nên $M=3$ và $V=S/M=3\times10^{16}/3=10^{16}$ cm⁻². Ánh sáng đi qua lớp hấp thụ một lần lúc vào (xiên theo Mặt Trời) và một lần lúc ra (thẳng đứng).""",
        chk=["rel(1/math.cos(math.radians(60)) + 1/math.cos(0), 3.0, 1e-9)", "rel(3e16/3, 1e16, 1e-9)"])]),

S(113, ("General concept: adjust the profile to match the spectra (1/2)", "Khái niệm chung: chỉnh phân bố để khớp phổ (1/2)"),
  r"""**To adjust the gas concentration (mixing-ratio) profile in order to match the observed with the calculated spectra.** The figure on the left shows three profiles of the mixing ratio (ppmv, logarithmic axis, altitude $0$–$35$ km) with **different total concentrations**, shifted left or right by the cyan arrows; on the right, the corresponding calculated spectra around $2158$ cm⁻¹ (radiance against wavenumber): the more gas, the deeper and wider the absorption line, and the best match to the black measured curve gives the right concentration.""",
  r"""**Chỉnh phân bố nồng độ chất khí (tỉ lệ trộn) để khớp phổ quan sát với phổ tính.** Hình bên trái cho ba phân bố tỉ lệ trộn (ppmv, trục logarit, độ cao $0$–$35$ km) với **tổng nồng độ khác nhau**, dịch sang trái hoặc phải theo các mũi tên xanh lơ; bên phải, các phổ tính tương ứng quanh $2158$ cm⁻¹ (bức xạ theo số sóng): càng nhiều khí, vạch hấp thụ càng sâu và rộng, và khớp tốt nhất với đường đen đo được cho nồng độ đúng.""", 2),

S(114, ("General concept (2/2): different vertical profiles", "Khái niệm chung (2/2): các phân bố thẳng đứng khác nhau"),
  r"""The same slide with a second case: **different vertical profiles** with similar totals (bottom left, mixing ratio from $0.01$ to $1$ ppmv). The calculated spectra (bottom right) are now much closer to each other: the line depth hardly changes, only the shape of the wings differs a little. Conclusion: **the total is easy to retrieve, the shape is not**; the information on the profile is hidden in small differences of the line shape (slides 105–106), which is why a profile retrieval has few independent pieces of information (DOFS, slide 121).""",
  r"""Cùng slide với trường hợp thứ hai: **các phân bố thẳng đứng khác nhau** với tổng gần như nhau (dưới trái, tỉ lệ trộn từ $0{,}01$ đến $1$ ppmv). Các phổ tính (dưới phải) nay gần nhau hơn nhiều: độ sâu vạch hầu như không đổi, chỉ hình dạng của cánh khác chút ít. Kết luận: **tổng dễ lấy lại, hình dạng thì không**; thông tin về phân bố nằm trong những khác biệt nhỏ của dạng vạch (trang 105–106), vì vậy phép lấy lại phân bố có ít mẩu thông tin độc lập (DOFS, trang 121).""", 2,
  ex=[E(r"""Explain the difference between slides 113 and 114: why is changing the total concentration easy to detect in the spectrum, while changing the vertical distribution is hard?""",
        r"""Giải thích khác biệt giữa trang 113 và 114: vì sao thay đổi tổng nồng độ dễ phát hiện trong phổ, còn thay đổi phân bố thẳng đứng thì khó?""",
        (r"""A different total changes the line depth strongly (optical depth $\tau\propto$ column); a different shape at a fixed total only changes the line wings slightly through the pressure dependence of the width.""", r"""Tổng khác nhau làm đổi mạnh độ sâu vạch (độ dày quang học $\tau\propto$ cột); hình dạng khác ở cùng một tổng chỉ làm đổi nhẹ cánh vạch qua sự phụ thuộc áp suất của bề rộng."""),
        r"""From $\tau=\sigma LN$ (slide 100) the depth scales with the column; the altitude only enters through the line width (slide 106), a second-order effect.""",
        r"""Từ $\tau=\sigma LN$ (trang 100) độ sâu tỉ lệ với cột; độ cao chỉ đi vào qua bề rộng vạch (trang 106), một hiệu ứng bậc hai.""")]),

S(115, ("The least-squares minimisation approach: the cost function", "Cách tiếp cận bình phương tối thiểu: hàm chi phí"),
  r"""**Minimisation of a cost function**

$$J(\mathbf x)=[\mathbf y-F(\mathbf x)]^{T}\mathbf S_y^{-1}[\mathbf y-F(\mathbf x)]+[\mathbf x-\mathbf x_a]^{T}\mathbf R\,[\mathbf x-\mathbf x_a].$$

The pieces, as labelled on the slide: $\mathbf x$ the variable to retrieve; $\mathbf y$ the observations; $\mathbf S_y$ the error covariance matrix of the observations; $F$ the radiative transfer model. The first term is the **misfit** between the measured and the calculated spectrum, weighted by the measurement error; the second is the **constraint** that keeps the solution close to the **a priori** $\mathbf x_a$: the problem is **ill-posed** (many profiles fit equally well), so a constraint with respect to a priori knowledge is needed. Because $F$ is non-linear the solution is **iterative**,

$$\mathbf x_{i+1}=\mathbf x_i+(\mathbf K_i^{T}\mathbf S_e^{-1}\mathbf K_i+\mathbf C)^{-1}\big[\mathbf K_i^{T}\mathbf S_e^{-1}(\mathbf y-F(\mathbf x_i))-\mathbf C(\mathbf x_i-\mathbf x_a)\big],$$

with $\mathbf K$ the Jacobian. Formally the result is $\hat{\mathbf x}=\mathbf x_a+\mathbf A(\mathbf x-\mathbf x_a)+\varepsilon$ (a priori profile, averaging kernels, real profile).""",
  r"""**Cực tiểu hóa một hàm chi phí**

$$J(\mathbf x)=[\mathbf y-F(\mathbf x)]^{T}\mathbf S_y^{-1}[\mathbf y-F(\mathbf x)]+[\mathbf x-\mathbf x_a]^{T}\mathbf R\,[\mathbf x-\mathbf x_a].$$

Các thành phần, như ghi trên slide: $\mathbf x$ biến cần lấy lại; $\mathbf y$ các quan sát; $\mathbf S_y$ ma trận hiệp phương sai sai số của quan sát; $F$ mô hình truyền bức xạ. Số hạng thứ nhất là **độ lệch** giữa phổ đo và phổ tính, có trọng số theo sai số đo; số hạng thứ hai là **ràng buộc** giữ nghiệm gần **tiên nghiệm** $\mathbf x_a$: bài toán **đặt không chỉnh** (nhiều phân bố khớp như nhau), nên cần một ràng buộc theo hiểu biết tiên nghiệm. Vì $F$ phi tuyến nên nghiệm là **lặp**,

$$\mathbf x_{i+1}=\mathbf x_i+(\mathbf K_i^{T}\mathbf S_e^{-1}\mathbf K_i+\mathbf C)^{-1}\big[\mathbf K_i^{T}\mathbf S_e^{-1}(\mathbf y-F(\mathbf x_i))-\mathbf C(\mathbf x_i-\mathbf x_a)\big],$$

với $\mathbf K$ là Jacobian. Về hình thức kết quả là $\hat{\mathbf x}=\mathbf x_a+\mathbf A(\mathbf x-\mathbf x_a)+\varepsilon$ (phân bố tiên nghiệm, hạt nhân trung bình, phân bố thật).""", 3,
  why=(r"""The cost function is one of the three formulas of the Big 12. Be able to say what the first and the second terms do, and why the second is needed.""",
       r"""Hàm chi phí là một trong ba công thức của Big 12. Hãy nói được số hạng thứ nhất và thứ hai làm gì, và vì sao cần số hạng thứ hai."""),
  ex=[E(r"""Scalar optimal estimation: $y=Kx+\epsilon$ with $K=1$, measurement error $\sigma_y=0.5$, a priori $x_a=2$ with variance $1$ (so $R=1/1$), and a measurement $y=3$. Minimise $J$ for the single variable: find $\hat x$ and the averaging kernel $A$.""",
        r"""Ước lượng tối ưu vô hướng: $y=Kx+\epsilon$ với $K=1$, sai số đo $\sigma_y=0{,}5$, tiên nghiệm $x_a=2$ với phương sai $1$ (nên $R=1/1$), và một phép đo $y=3$. Cực tiểu hóa $J$ cho một biến: tìm $\hat x$ và hạt nhân trung bình $A$.""",
        r"""$\hat x=2.8$; $A=0.8$""",
        r"""The cost $J=(y-Kx)^{2}/\sigma_y^{2}+R(x-x_a)^{2}$ is quadratic, minimum at $\hat x=x_a+\frac{K/\sigma_y^{2}}{K^{2}/\sigma_y^{2}+R}(y-Kx_a)=2+\frac{4}{4+1}\times1=2.8$. The averaging kernel is $A=\frac{K^{2}/\sigma_y^{2}}{K^{2}/\sigma_y^{2}+R}=4/5=0.8$: the result is $80\,\%$ measurement and $20\,\%$ prior. If the true value is $3$ with no noise, $\hat x=x_a+A(x-x_a)=2+0.8\times1=2.8$, exactly the formula of the slide.""",
        r"""Chi phí $J=(y-Kx)^{2}/\sigma_y^{2}+R(x-x_a)^{2}$ là bậc hai, cực tiểu tại $\hat x=x_a+\frac{K/\sigma_y^{2}}{K^{2}/\sigma_y^{2}+R}(y-Kx_a)=2+\frac{4}{4+1}\times1=2{,}8$. Hạt nhân trung bình là $A=\frac{K^{2}/\sigma_y^{2}}{K^{2}/\sigma_y^{2}+R}=4/5=0{,}8$: kết quả là $80\,\%$ phép đo và $20\,\%$ tiên nghiệm. Nếu giá trị thật là $3$ không nhiễu, $\hat x=x_a+A(x-x_a)=2+0{,}8\times1=2{,}8$, đúng công thức của slide.""",
        chk=["rel(2 + (1/0.5**2)/((1**2)/0.5**2 + 1)*(3-1*2), 2.8, 1e-9)", "rel(((1**2)/0.5**2)/((1**2)/0.5**2 + 1), 0.8, 1e-9)"]),
     E(r"""In the scalar example, what is $A$ when the constraint is nearly absent ($R=0.01$) and when it is very strong ($R=100$)? Interpret.""",
        r"""Trong ví dụ vô hướng, $A$ bằng bao nhiêu khi ràng buộc gần như không có ($R=0{,}01$) và khi rất mạnh ($R=100$)? Diễn giải.""",
        (r"""$R=0.01$: $A=0.9975$ (the answer is the measurement); $R=100$: $A=0.038$ (the answer is the prior)""", r"""$R=0{,}01$: $A=0{,}9975$ (đáp số là phép đo); $R=100$: $A=0{,}038$ (đáp số là tiên nghiệm)"""),
        r"""$A=\frac{4}{4+R}$: $4/4.01=0.9975$ and $4/104=0.0385$. A weak constraint lets noise through (A near $1$, large error); a strong one returns the prior and hides the information of the measurement ($A$ near $0$): the choice of $\mathbf R$ trades noise against resolution (slide 116, the choice of the constraint).""",
        r"""$A=\frac{4}{4+R}$: $4/4{,}01=0{,}9975$ và $4/104=0{,}0385$. Ràng buộc yếu để nhiễu lọt qua ($A$ gần $1$, sai số lớn); ràng buộc mạnh trả về tiên nghiệm và che thông tin của phép đo ($A$ gần $0$): chọn $\mathbf R$ là đánh đổi giữa nhiễu và độ phân giải (trang 116, việc chọn ràng buộc).""",
        chk=["rel(4/(4+0.01), 0.9975, 1e-4)", "rel(4/(4+100), 0.03846, 1e-3)"])]),

S(116, ("Inputs of a retrieval", "Đầu vào của một phép lấy lại"),
  r"""Three groups of inputs. **(1) A radiative transfer model for calculating $F(\mathbf x)$**: the measurement geometry, the temperature and pressure profiles, the spectroscopic parameters (the HITRAN database, shown with its line list). **(2) The error covariance of the measurements.** **(3) The constraints**: different methods exist, **optimal estimation** and **Tikhonov–Phillips**, and the choice of the constraint depends on the species to observe. If any input is wrong (temperature profile, spectroscopy), the error goes straight into the result: this is the systematic error of the error budget on slide 121.""",
  r"""Ba nhóm đầu vào. **(1) Một mô hình truyền bức xạ để tính $F(\mathbf x)$**: hình học đo, phân bố nhiệt độ và áp suất, các tham số quang phổ (cơ sở dữ liệu HITRAN, hiện cùng danh sách vạch). **(2) Hiệp phương sai sai số của phép đo.** **(3) Các ràng buộc**: có nhiều phương pháp, **ước lượng tối ưu** và **Tikhonov–Phillips**, và việc chọn ràng buộc phụ thuộc chất cần quan sát. Nếu một đầu vào sai (phân bố nhiệt độ, quang phổ), sai số đi thẳng vào kết quả: đó là sai số hệ thống của ngân sách sai số ở trang 121.""", 2),

S(117, ("Key variables (1/5): the Jacobians", "Các biến then chốt (1/5): Jacobian"),
  r"""**Jacobians, or the spectral derivatives.** They represent **the sensitivity of the calculated spectrum with respect to a given parameter** (mixing ratio, surface properties, temperature, pressure, ...):

$$\mathbf K=\frac{\partial F(\mathbf x,\mathbf b)}{\partial\mathbf x}.$$

The example is the old VTPR sounder of NOAA: its CO₂ band at $15\,\mu$m is observed in six channels; each channel has a **weighting function** (the right plot, $-\mathrm d\tau/\mathrm d\ln p$) peaking at a different pressure, between about $1000$ and $1$ mb. Channels with different weighting functions see different layers: the Jacobian is the quantitative form of this idea, and $\mathbf K$ enters the iterative solution of page 115.""",
  r"""**Jacobian, hay đạo hàm phổ.** Chúng biểu diễn **độ nhạy của phổ tính theo một tham số cho trước** (tỉ lệ trộn, tính chất bề mặt, nhiệt độ, áp suất, ...):

$$\mathbf K=\frac{\partial F(\mathbf x,\mathbf b)}{\partial\mathbf x}.$$

Ví dụ là máy thăm dò VTPR cũ của NOAA: dải CO₂ ở $15\,\mu$m được quan sát ở sáu kênh; mỗi kênh có một **hàm trọng số** (đồ thị bên phải, $-\mathrm d\tau/\mathrm d\ln p$) cực đại ở một áp suất khác nhau, trong khoảng $1000$ đến $1$ mb. Các kênh có hàm trọng số khác nhau nhìn các lớp khác nhau: Jacobian là dạng định lượng của ý này, và $\mathbf K$ đi vào nghiệm lặp ở trang 115.""", 3,
  ex=[E(r"""For the model $F(x)=I_0e^{-\sigma x}$ (Beer–Lambert, $x$ the column), find the Jacobian $K=\partial F/\partial x$ and evaluate it for $I_0=1$, $\sigma=2\times10^{-19}$ cm², $x=3\times10^{15}$ cm⁻². What does its size say about the measurement?""",
        r"""Với mô hình $F(x)=I_0e^{-\sigma x}$ (Beer–Lambert, $x$ là cột), tìm Jacobian $K=\partial F/\partial x$ và tính với $I_0=1$, $\sigma=2\times10^{-19}$ cm², $x=3\times10^{15}$ cm⁻². Độ lớn của nó cho biết gì về phép đo?""",
        (r"""$K=-\sigma F=-1.999\times10^{-19}$ cm²: a column change of $10^{15}$ changes the signal by only $2\times10^{-4}$ (small sensitivity)""", r"""$K=-\sigma F=-1{,}999\times10^{-19}$ cm²: cột đổi $10^{15}$ chỉ đổi tín hiệu $2\times10^{-4}$ (độ nhạy nhỏ)"""),
        r"""$K=\partial(I_0e^{-\sigma x})/\partial x=-\sigma I_0e^{-\sigma x}=-\sigma F$. At the given point $F=e^{-6\times10^{-4}}=0.9994$, so $K=-2\times10^{-19}\times0.9994=-1.999\times10^{-19}$ cm². Multiplying by a change $\delta x=10^{15}$ gives $\delta F=-2\times10^{-4}$: the relative signal change is only $0.02\,\%$ (the weak absorber of slide 74), so the noise must be much smaller.""",
        r"""$K=\partial(I_0e^{-\sigma x})/\partial x=-\sigma I_0e^{-\sigma x}=-\sigma F$. Tại điểm cho trước $F=e^{-6\times10^{-4}}=0{,}9994$, nên $K=-2\times10^{-19}\times0{,}9994=-1{,}999\times10^{-19}$ cm². Nhân với thay đổi $\delta x=10^{15}$ cho $\delta F=-2\times10^{-4}$: thay đổi tương đối của tín hiệu chỉ $0{,}02\,\%$ (chất hấp thụ yếu của trang 74), nên nhiễu phải nhỏ hơn nhiều.""",
        chk=["simplify(diff(exp(-symbols('s', positive=True)*x), x) + symbols('s', positive=True)*exp(-symbols('s', positive=True)*x)) == 0", "rel(-2e-19*math.exp(-6e-4), -1.9988e-19, 1e-4)"])]),

S(118, ("Key variables (2/5): the averaging kernels", "Các biến then chốt (2/5): hạt nhân trung bình"),
  r"""If $R$ is the "inverse" model, $\hat{\mathbf x}=R[F(\mathbf x,\mathbf b)+\varepsilon,\mathbf b,\mathbf x_a]$. Linearising around $\mathbf x_a$: $\hat{\mathbf x}=R[F(\mathbf x_a,\mathbf b),\mathbf b,\mathbf x_a]+\mathbf G[\mathbf K(\mathbf x-\mathbf x_a)+\varepsilon]$. In the ideal case of a negligible error of the "direct" model $F$:

$$\hat{\mathbf x}=\mathbf x_a+\mathbf A\,(\mathbf x-\mathbf x_a)+\varepsilon,\qquad\mathbf A=\mathbf G\mathbf K.$$

**The matrix $\mathbf A$ represents the sensitivity of the retrieval system with respect to the true mixing-ratio profile, thus the capacity to retrieve the profile.** The averaging kernels show how the true atmospheric profile may differ from the retrieved profile. **The width of the averaging kernels is an indicator of the vertical resolution** of the retrieval approach. Two extreme cases to keep in mind: $\mathbf A=\mathbf I$ (perfect retrieval: each row is a spike at its own altitude) and $\mathbf A=\mathbf 0$ (no information: the retrieval returns the prior).""",
  r"""Nếu $R$ là mô hình "ngược", $\hat{\mathbf x}=R[F(\mathbf x,\mathbf b)+\varepsilon,\mathbf b,\mathbf x_a]$. Tuyến tính hóa quanh $\mathbf x_a$: $\hat{\mathbf x}=R[F(\mathbf x_a,\mathbf b),\mathbf b,\mathbf x_a]+\mathbf G[\mathbf K(\mathbf x-\mathbf x_a)+\varepsilon]$. Trong trường hợp lý tưởng sai số của mô hình "thuận" $F$ không đáng kể:

$$\hat{\mathbf x}=\mathbf x_a+\mathbf A\,(\mathbf x-\mathbf x_a)+\varepsilon,\qquad\mathbf A=\mathbf G\mathbf K.$$

**Ma trận $\mathbf A$ biểu diễn độ nhạy của hệ lấy lại đối với phân bố tỉ lệ trộn thật, do đó khả năng lấy lại phân bố.** Các hạt nhân trung bình cho thấy phân bố khí quyển thật có thể khác phân bố lấy lại thế nào. **Bề rộng của hạt nhân trung bình là chỉ báo của độ phân giải thẳng đứng** của phương pháp. Hai trường hợp cực đoan cần nhớ: $\mathbf A=\mathbf I$ (lấy lại hoàn hảo: mỗi hàng là một đỉnh nhọn ở độ cao của nó) và $\mathbf A=\mathbf 0$ (không có thông tin: phép lấy lại trả về tiên nghiệm).""", 3,
  why=(r"""The relation $\hat{\mathbf x}=\mathbf x_a+\mathbf A(\mathbf x-\mathbf x_a)+\varepsilon$ is one of the three formulas of the Big 12, and the key to comparing a satellite retrieval with any other profile (apply $\mathbf A$ first).""",
       r"""Hệ thức $\hat{\mathbf x}=\mathbf x_a+\mathbf A(\mathbf x-\mathbf x_a)+\varepsilon$ là một trong ba công thức của Big 12, và là chìa khóa để so một phép lấy lại vệ tinh với bất kỳ phân bố nào khác (áp dụng $\mathbf A$ trước)."""),
  ex=[E(r"""A two-level retrieval has $\mathbf A=\begin{pmatrix}0.7&0.2\\0.1&0.5\end{pmatrix}$, prior $\mathbf x_a=(1,2)$ and true profile $\mathbf x=(2,4)$ (arbitrary units, no noise). Compute $\hat{\mathbf x}$ and the DOFS.""",
        r"""Một phép lấy lại hai mức có $\mathbf A=\begin{pmatrix}0{,}7&0{,}2\\0{,}1&0{,}5\end{pmatrix}$, tiên nghiệm $\mathbf x_a=(1,2)$ và phân bố thật $\mathbf x=(2,4)$ (đơn vị tùy ý, không nhiễu). Tính $\hat{\mathbf x}$ và DOFS.""",
        (r"""$\hat{\mathbf x}=(2.1,\,3.1)$; DOFS $=\text{trace}(\mathbf A)=1.2$""", r"""$\hat{\mathbf x}=(2{,}1;\,3{,}1)$; DOFS $=\text{trace}(\mathbf A)=1{,}2$"""),
        r"""$\mathbf x-\mathbf x_a=(1,2)$; $\mathbf A(\mathbf x-\mathbf x_a)=(0.7\times1+0.2\times2,\ 0.1\times1+0.5\times2)=(1.1,\,1.1)$; $\hat{\mathbf x}=(1,2)+(1.1,1.1)=(2.1,\,3.1)$. The retrieved profile is between the prior and the truth and its two levels are not independent (off-diagonal terms). DOFS $=0.7+0.5=1.2$: about one independent piece of information in a two-level profile.""",
        r"""$\mathbf x-\mathbf x_a=(1,2)$; $\mathbf A(\mathbf x-\mathbf x_a)=(0{,}7\times1+0{,}2\times2,\ 0{,}1\times1+0{,}5\times2)=(1{,}1;\,1{,}1)$; $\hat{\mathbf x}=(1,2)+(1{,}1;1{,}1)=(2{,}1;\,3{,}1)$. Phân bố lấy lại nằm giữa tiên nghiệm và sự thật và hai mức của nó không độc lập (các số hạng ngoài đường chéo). DOFS $=0{,}7+0{,}5=1{,}2$: khoảng một mẩu thông tin độc lập trong phân bố hai mức.""",
        chk=["(Matrix([1, 2]) + Matrix([[0.7, 0.2], [0.1, 0.5]])*(Matrix([2, 4]) - Matrix([1, 2])) - Matrix([2.1, 3.1])).norm() < 1e-9", "rel(0.7 + 0.5, 1.2, 1e-9)"])]),

S(119, ("Key variables (3/5): averaging kernels in limb geometry (MIPAS)", "Các biến then chốt (3/5): hạt nhân trung bình ở hình học limb (MIPAS)"),
  r"""Example of **averaging kernels for limb geometry**, instrument **MIPAS (Envisat)**, ozone, all latitudes (April only): one curve per retrieval level, altitude $10$–$80$ km on the vertical axis and the kernel value from $-0.2$ to $0.6$ on the horizontal axis. Each kernel is a **sharp peak around its own altitude**, with small negative lobes, spaced by a few kilometres. This is a nearly ideal retrieval: **fine vertical resolution**, as announced for limb geometry on slide 78. Compare with the nadir kernels of the next page.""",
  r"""Ví dụ **hạt nhân trung bình cho hình học limb**, thiết bị **MIPAS (Envisat)**, ozone, mọi vĩ độ (chỉ tháng Tư): mỗi mức lấy lại một đường cong, độ cao $10$–$80$ km ở trục dọc và giá trị hạt nhân từ $-0{,}2$ đến $0{,}6$ ở trục ngang. Mỗi hạt nhân là **một đỉnh nhọn quanh độ cao của riêng nó**, với các thùy âm nhỏ, cách nhau vài kilômét. Đây là phép lấy lại gần lý tưởng: **độ phân giải thẳng đứng mịn**, như đã báo cho hình học limb ở trang 78. So với các hạt nhân nadir ở trang sau.""", 2),

S(120, ("Key variables (4/5): averaging kernels in nadir geometry (IASI)", "Các biến then chốt (4/5): hạt nhân trung bình ở hình học nadir (IASI)"),
  r"""Example of **averaging kernels for nadir geometry**, instrument **IASI (MetOp)**. Left, **AVK altitudes** (altitude $0$–$20$ km against kernel values from $0$ to $0.25$): each curve (one per altitude level) is **broad, about $5$–$8$ km wide, and strongly overlapping**, in black for the lower levels and red for the upper ones. Right, **AVK for partial columns** (kernel from $0$ to $1$): the black curve for the column $0$–$6$ km peaks near $3$–$4$ km at about $0.8$–$0.9$; the red curve for $7$–$12$ km peaks near $8$–$9$ km at about $0.9$. Message: a nadir infrared sounder cannot see a thin layer, but it **can separate a lower-tropospheric column from an upper one**: that is what the broad kernels give.""",
  r"""Ví dụ **hạt nhân trung bình cho hình học nadir**, thiết bị **IASI (MetOp)**. Trái, **AVK theo độ cao** (độ cao $0$–$20$ km theo giá trị hạt nhân từ $0$ đến $0{,}25$): mỗi đường cong (một đường cho mỗi mức độ cao) **rộng, khoảng $5$–$8$ km, và chồng lấn mạnh**, màu đen cho các mức thấp và đỏ cho các mức cao. Phải, **AVK cho cột riêng phần** (hạt nhân từ $0$ đến $1$): đường đen cho cột $0$–$6$ km có đỉnh gần $3$–$4$ km ở khoảng $0{,}8$–$0{,}9$; đường đỏ cho $7$–$12$ km có đỉnh gần $8$–$9$ km ở khoảng $0{,}9$. Thông điệp: máy thăm dò hồng ngoại nadir không thấy được một lớp mỏng, nhưng **tách được một cột tầng đối lưu dưới với một cột tầng trên**: đó là điều các hạt nhân rộng cho.""", 3,
  ex=[E(r"""Compare the two geometries from slides 119 and 120: width of the kernels, vertical resolution and what each can retrieve.""",
        r"""So hai hình học từ trang 119 và 120: bề rộng hạt nhân, độ phân giải thẳng đứng và mỗi loại lấy lại được gì.""",
        (r"""Limb (MIPAS): narrow, well-separated peaks, resolution of a few km, profiles above about $10$ km. Nadir (IASI): broad overlapping kernels ($5$–$8$ km wide), only a couple of independent layers (for example $0$–$6$ km and $7$–$12$ km columns).""", r"""Limb (MIPAS): các đỉnh hẹp, tách rõ, độ phân giải vài km, phân bố trên khoảng $10$ km. Nadir (IASI): hạt nhân rộng chồng lấn (rộng $5$–$8$ km), chỉ vài lớp độc lập (ví dụ các cột $0$–$6$ km và $7$–$12$ km)."""),
        r"""Slide 119 shows spikes (fine vertical resolution), slide 120 shows wide hills (coarse vertical resolution): the width of the kernel is the vertical resolution (slide 118).""",
        r"""Trang 119 cho các đỉnh nhọn (độ phân giải thẳng đứng mịn), trang 120 cho các đồi rộng (độ phân giải thẳng đứng thô): bề rộng hạt nhân là độ phân giải thẳng đứng (trang 118).""")]),

S(121, ("Key variables (5/5): degrees of freedom and error budget", "Các biến then chốt (5/5): bậc tự do và ngân sách sai số"),
  r"""Two summary tools. **Degrees of freedom for signal (DOFS): the number of independent pieces of information**,

$$\text{DOFS}=\text{trace}(\mathbf A).$$

A retrieval with DOFS $=1$ is in effect a single number (a column) even if reported on many levels. **Error budget** (Steck, 2002, as reproduced in the slide): (1) the **retrieval noise error**, $\mathbf S_m=\mathbf G_y\mathbf S_\epsilon\mathbf G_y^{T}$; (2) the **smoothing error**, $\mathbf S_s=(\mathbf A-\mathbf I)\mathbf S_a(\mathbf A-\mathbf I)^{T}$, with $\mathbf S_a$ the covariance of the true states around the mean state; (3) the **systematic or forward-model-parameter error**, $\mathbf S_f=\mathbf G_y\mathbf K_b\mathbf S_b\mathbf K_b^{T}\mathbf G_y^{T}$; the total is $\mathbf S_{\rm tot}=\mathbf S_m+\mathbf S_s+\mathbf S_f$. In words: noise, smoothing, systematic.""",
  r"""Hai công cụ tóm tắt. **Bậc tự do của tín hiệu (DOFS): số mẩu thông tin độc lập**,

$$\text{DOFS}=\text{trace}(\mathbf A).$$

Một phép lấy lại có DOFS $=1$ thực chất là một con số (một cột) dù báo cáo trên nhiều mức. **Ngân sách sai số** (Steck, 2002, như tái hiện trong slide): (1) **sai số nhiễu lấy lại**, $\mathbf S_m=\mathbf G_y\mathbf S_\epsilon\mathbf G_y^{T}$; (2) **sai số làm trơn**, $\mathbf S_s=(\mathbf A-\mathbf I)\mathbf S_a(\mathbf A-\mathbf I)^{T}$, với $\mathbf S_a$ là hiệp phương sai của các trạng thái thật quanh trạng thái trung bình; (3) **sai số hệ thống hoặc do tham số mô hình thuận**, $\mathbf S_f=\mathbf G_y\mathbf K_b\mathbf S_b\mathbf K_b^{T}\mathbf G_y^{T}$; tổng là $\mathbf S_{\rm tot}=\mathbf S_m+\mathbf S_s+\mathbf S_f$. Nói bằng lời: nhiễu, làm trơn, hệ thống.""", 3,
  why=(r"""DOFS and the three error terms are the standard answer to "how good is this retrieval?". The mock exam asks it in question 5.""",
       r"""DOFS và ba số hạng sai số là câu trả lời chuẩn cho "phép lấy lại này tốt đến đâu?". Đề thi thử hỏi ở câu 5."""),
  ex=[E(r"""A retrieval on four layers has averaging-kernel diagonal elements $(0.3,0.4,0.2,0.1)$. Compute the DOFS and interpret it.""",
        r"""Một phép lấy lại bốn lớp có các phần tử đường chéo của hạt nhân trung bình $(0{,}3;0{,}4;0{,}2;0{,}1)$. Tính DOFS và diễn giải.""",
        (r"""DOFS $=1.0$: effectively one independent piece of information (a column) spread over four layers""", r"""DOFS $=1{,}0$: thực chất một mẩu thông tin độc lập (một cột) trải trên bốn lớp"""),
        r"""DOFS $=\text{trace}(\mathbf A)=0.3+0.4+0.2+0.1=1.0$. Even if the product has four levels, the measurement only constrains one number; the other information comes from the a priori. Such a product must be used as a column or with its averaging kernel.""",
        r"""DOFS $=\text{trace}(\mathbf A)=0{,}3+0{,}4+0{,}2+0{,}1=1{,}0$. Dù sản phẩm có bốn mức, phép đo chỉ ràng buộc một con số; thông tin còn lại đến từ tiên nghiệm. Sản phẩm như vậy phải dùng như một cột hoặc kèm hạt nhân trung bình của nó.""",
        chk="rel(0.3 + 0.4 + 0.2 + 0.1, 1.0, 1e-9)"),
     E(r"""Independent errors add in quadrature. If the noise, smoothing and systematic errors on a column are $5\,\%$, $8\,\%$ and $6\,\%$, what is the total error?""",
        r"""Các sai số độc lập cộng theo bình phương. Nếu sai số nhiễu, làm trơn và hệ thống của một cột là $5\,\%$, $8\,\%$ và $6\,\%$, sai số tổng là bao nhiêu?""",
        r"""$\sqrt{5^{2}+8^{2}+6^{2}}=11.2\,\%$""",
        r"""$\sigma_{\rm tot}=\sqrt{25+64+36}=\sqrt{125}=11.2\,\%$ (for diagonal terms, as $\mathbf S_{\rm tot}=\mathbf S_m+\mathbf S_s+\mathbf S_f$ of the slide). The largest term (smoothing) contributes $64/125=51\,\%$ of the variance.""",
        r"""$\sigma_{\rm tot}=\sqrt{25+64+36}=\sqrt{125}=11{,}2\,\%$ (cho các số hạng chéo, như $\mathbf S_{\rm tot}=\mathbf S_m+\mathbf S_s+\mathbf S_f$ của slide). Số hạng lớn nhất (làm trơn) đóng góp $64/125=51\,\%$ phương sai.""",
        chk=["rel(math.sqrt(5**2 + 8**2 + 6**2), 11.18, 1e-3)", "rel(64/125, 0.512, 1e-3)"])]),

S(122, ("Molecular species retrieved from UV-visible measurements", "Các chất phân tử lấy lại từ phép đo UV-khả kiến"),
  r"""The list of what UV-visible measurements can retrieve. **O₃, O₂, O₄, H₂O (strong absorbers)**; **NO₂, NO₃, HONO**; **BrO, OClO, IO, OIO** (halogen radicals); **H₂CO (formaldehyde) and CHOCHO (glyoxal)** (volatile organic compounds); and **clouds and aerosols**. Memorise the groups: oxygen species and water (strong), nitrogen species, halogen species, VOCs, clouds and aerosols.""",
  r"""Danh sách những gì phép đo UV-khả kiến lấy lại được. **O₃, O₂, O₄, H₂O (chất hấp thụ mạnh)**; **NO₂, NO₃, HONO**; **BrO, OClO, IO, OIO** (gốc halogen); **H₂CO (formaldehyt) và CHOCHO (glyoxal)** (hợp chất hữu cơ bay hơi); và **mây và aerosol**. Học các nhóm: các chất oxy và nước (mạnh), các chất nitơ, các chất halogen, VOC, mây và aerosol.""", 2,
  ex=[E(r"""Group the UV-visible species of slide 122 by family and give one that is also on the IR list of slide 123.""",
        r"""Nhóm các chất UV-khả kiến ở trang 122 theo họ và nêu một chất cũng có trong danh sách hồng ngoại ở trang 123.""",
        (r"""Oxygen/water: O₃, O₂, O₄, H₂O; nitrogen: NO₂, NO₃, HONO; halogens: BrO, OClO, IO, OIO; VOCs: H₂CO, CHOCHO; clouds and aerosols. Common with the IR list: O₃, H₂O, NO₂, H₂CO.""", r"""Oxy/nước: O₃, O₂, O₄, H₂O; nitơ: NO₂, NO₃, HONO; halogen: BrO, OClO, IO, OIO; VOC: H₂CO, CHOCHO; mây và aerosol. Chung với danh sách hồng ngoại: O₃, H₂O, NO₂, H₂CO."""),
        r"""Read the two lists: ozone, water vapour, nitrogen dioxide and formaldehyde appear in both, so they can be observed in the UV-visible and in the infrared with different vertical sensitivity.""",
        r"""Đọc hai danh sách: ozone, hơi nước, nitơ đioxit và formaldehyt xuất hiện ở cả hai, nên chúng có thể quan sát ở UV-khả kiến và ở hồng ngoại với độ nhạy thẳng đứng khác nhau.""")]),

S(123, ("Molecular species retrieved from IR measurements (1/2)", "Các chất phân tử lấy lại từ phép đo hồng ngoại (1/2)"),
  r"""The infrared list, with the colours of the slide: **blue = temperature and humidity** (H₂O, CO₂, CH₄, N₂O: the species used for sounding); **red = interesting for tropospheric chemistry** (O₃, CO, NO₂, NO, SO₂, H₂CO, C₂H₆, PAN); in black the others: HNO₃, OCS, SF₆; **CFCs** (CF₂Cl₂, CFCl₃, CCl₄); **VOCs** (H₂CO, C₂H₆); **reservoir species** (PAN, ClONO₂, N₂O₅). Compared with the UV-visible list, the infrared reaches long-lived greenhouse gases, CO, and reservoir species that no UV-visible instrument sees.""",
  r"""Danh sách hồng ngoại, với màu của slide: **xanh dương = nhiệt độ và độ ẩm** (H₂O, CO₂, CH₄, N₂O: các chất dùng để thăm dò); **đỏ = quan trọng cho hóa học tầng đối lưu** (O₃, CO, NO₂, NO, SO₂, H₂CO, C₂H₆, PAN); màu đen các chất khác: HNO₃, OCS, SF₆; **CFC** (CF₂Cl₂, CFCl₃, CCl₄); **VOC** (H₂CO, C₂H₆); **các chất dự trữ** (PAN, ClONO₂, N₂O₅). So với danh sách UV-khả kiến, hồng ngoại với tới các khí nhà kính sống lâu, CO, và các chất dự trữ mà không thiết bị UV-khả kiến nào thấy.""", 2),

S(124, ("Molecular species retrieved from IR measurements (2/2): IASI results", "Các chất phân tử lấy lại từ phép đo hồng ngoại (2/2): kết quả IASI"),
  r"""Six global maps derived from IASI measurements (Clerbaux et al., 2009): **surface temperature** (K), **CO total column** ($\times10^{18}$ molecules cm⁻²), **HNO₃** ($10^{16}$ molecules cm⁻²), **CH₄ total column** (ppm), **tropospheric ozone column $0$–$12$ km** (DU) and **ozone total column** (DU). One instrument, six products, from one infrared spectrum. The CO map shows the biomass-burning regions (central Africa) and the polluted Asia; the HNO₃ and ozone total column show the polar vortex of the Antarctic (slides 20–23 of W2).""",
  r"""Sáu bản đồ toàn cầu suy ra từ phép đo IASI (Clerbaux et al., 2009): **nhiệt độ bề mặt** (K), **cột tổng CO** ($\times10^{18}$ phân tử cm⁻²), **HNO₃** ($10^{16}$ phân tử cm⁻²), **cột tổng CH₄** (ppm), **cột ozone tầng đối lưu $0$–$12$ km** (DU) và **cột tổng ozone** (DU). Một thiết bị, sáu sản phẩm, từ một phổ hồng ngoại. Bản đồ CO cho thấy các vùng đốt sinh khối (trung Phi) và Châu Á ô nhiễm; HNO₃ và cột tổng ozone cho thấy xoáy cực Nam Cực (trang 20–23 của W2).""", 2,
  ex=[E(r"""The scale of the IASI CO map is of order $2\times10^{18}$ molecules cm⁻². Convert it to the mean mixing ratio of the whole air column, using the number of air molecules per cm² of a $1013$ hPa column, $N_{\rm air}=p/(m_{\rm air}g)$.""",
        r"""Thang của bản đồ CO IASI cỡ $2\times10^{18}$ phân tử cm⁻². Đổi nó sang tỉ lệ trộn trung bình của cả cột không khí, dùng số phân tử không khí trên cm² của một cột $1013$ hPa, $N_{\rm air}=p/(m_{\rm air}g)$.""",
        (r"""$N_{\rm air}=2.15\times10^{25}$ cm⁻²; mean mixing ratio $=93$ ppb""", r"""$N_{\rm air}=2{,}15\times10^{25}$ cm⁻²; tỉ lệ trộn trung bình $=93$ ppb"""),
        r"""$N_{\rm air}=P_0N_A/(M_{\rm air}g)=101\,325\times6.022\times10^{23}/(0.02896\times9.807)=2.15\times10^{29}$ m⁻² $=2.15\times10^{25}$ cm⁻². Then $2\times10^{18}/2.15\times10^{25}=9.3\times10^{-8}=93$ ppb, the usual background of CO (about $0.1$ ppm).""",
        r"""$N_{\rm air}=P_0N_A/(M_{\rm air}g)=101\,325\times6{,}022\times10^{23}/(0{,}02896\times9{,}807)=2{,}15\times10^{29}$ m⁻² $=2{,}15\times10^{25}$ cm⁻². Rồi $2\times10^{18}/2{,}15\times10^{25}=9{,}3\times10^{-8}=93$ ppb, nền thông thường của CO (khoảng $0{,}1$ ppm).""",
        chk=["rel(P0/(M_AIR/N_A*G_ACC)/1e4, 2.148e25, 2e-3)", "rel(2e18/(P0/(M_AIR/N_A*G_ACC)/1e4)*1e9, 93.1, 3e-3)"])]),
]
