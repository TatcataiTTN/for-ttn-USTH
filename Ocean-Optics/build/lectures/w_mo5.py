# -*- coding: utf-8 -*-
"""Walkthrough MO5: Marine Optics slides 59-71 (measuring the IOPs; IOPs versus biogeochemical parameters, first part)."""
from walk_lib import S, E

LECTURE = dict(
    title=('Measuring the IOPs, and IOPs versus biogeochemistry (1)', 'Đo IOP, và IOP với sinh địa hóa (1)'),
    intro=('Slides 59 to 62 show how the attenuation, absorption and backscattering coefficients are measured (transmissometer, the two-tube absorption and attenuation meter, the 117-degree backscattering sensor). '
           'Slides 63 to 71 open part II of the lecture: the link between the IOPs and biogeochemical parameters, with the master equation\n\n' r'$$\mathrm{IOP}=\sum\frac{N}{V}\,Q\,S$$' '\n\n' 'the roles of diffraction and refraction, the relationships between scattering and chlorophyll, particle load, particle number and size distribution, '
           'and the dependence of the backscattering ratio on refractive index and size. '
           'Plan: slides 59–62 in 25 minutes, slides 63–66 in 25 minutes, slides 67–71 in 25 minutes.',
           'Các slide 59 đến 62 cho thấy cách đo các hệ số suy giảm, hấp thụ và tán xạ ngược (máy đo độ truyền qua, máy đo hấp thụ và suy giảm hai ống, cảm biến tán xạ ngược 117 độ). '
           'Các slide 63 đến 71 mở phần II của bài: mối liên hệ giữa IOP và các tham số sinh địa hóa, với phương trình chủ\n\n' r'$$\mathrm{IOP}=\sum\frac{N}{V}\,Q\,S$$' '\n\n' 'vai trò của nhiễu xạ và khúc xạ, các quan hệ giữa tán xạ và chlorophyll, lượng hạt, số hạt và phân bố kích thước, '
           'và sự phụ thuộc của tỉ số tán xạ ngược vào chiết suất và kích thước. '
           'Kế hoạch dạy: slide 59–62 trong 25 phút, slide 63–66 trong 25 phút, slide 67–71 trong 25 phút.'),
    books='Boss and Pegau (2001); Loisel and Morel (1998); Loisel et al. (2006, 2007); Boss et al. (2001); Gardner et al. (2001); Balch et al. (1996); Ocean Optics Web Book: measurements',
)

SLIDES = [
    S(59, ('The attenuation coefficient: definition and Beer–Lambert law', 'Hệ số suy giảm: định nghĩa và định luật Beer–Lambert'),
      'The slide defines how the attenuation is measured. A collimated beam of incident radiant power Φ₀ crosses a thin layer dℓ where light is lost by absorption a and scattering b and a power Φℓ is transmitted, with the attenuation coefficient defined as\n\n' r'$$c=a+b$$' '\n\n'
      'The differential equation is\n\n' r'$$c\,\Phi=-\frac{d\Phi}{d\ell}$$' '\n\n' 'with the solution\n\n' r'$$\Phi_{\ell}=\Phi_0\exp\!\left(-\int c\,d\ell\right)$$' '\n\n' 'After integration for a homogeneous medium:\n\n' r'$$\Phi_{\ell}=\Phi_0\,e^{-c\ell}$$' '\n\n'
      'This is the Beer–Lambert law that we have met as the equation of the radiative transfer with no gain (slide 5).',
      'Slide định nghĩa cách đo suy giảm. Một chùm song song có công suất bức xạ tới Φ₀ đi qua một lớp mỏng dℓ nơi ánh sáng bị mất do hấp thụ a và tán xạ b và công suất Φℓ được truyền qua, với hệ số suy giảm được định nghĩa là\n\n' r'$$c=a+b$$' '\n\n'
      'Phương trình vi phân là\n\n' r'$$c\,\Phi=-\frac{d\Phi}{d\ell}$$' '\n\n' 'nghiệm là\n\n' r'$$\Phi_{\ell}=\Phi_0\exp\!\left(-\int c\,d\ell\right)$$' '\n\n' 'Sau khi tích phân cho môi trường đồng nhất:\n\n' r'$$\Phi_{\ell}=\Phi_0\,e^{-c\ell}$$' '\n\n'
      'Đây là định luật Beer–Lambert mà ta đã gặp như phương trình truyền bức xạ không có phần thu (slide 5).', v=3,
      eq=['beer'],
      ex=[E('A transmissometer with a 25 cm path measures in water with c of 0.50 m⁻¹. What fraction of the light reaches the detector?',
            'Một máy đo độ truyền qua đường quang 25 cm đo trong nước có c bằng 0,50 m⁻¹. Bao nhiêu phần ánh sáng tới được đầu dò?',
            r'T=e^{-c\,\ell}=e^{-0.50\times0.25}=0.882',
            r'$$\begin{aligned}c\,\ell&=0.50\times0.25=0.125\\ T&=e^{-0.125}=0.8825\end{aligned}$$' '\n\n' '88 % of the light arrives, 12 % is removed by absorption and scattering.',
            r'$$\begin{aligned}c\,\ell&=0.50\times0.25=0.125\\ T&=e^{-0.125}=0.8825\end{aligned}$$' '\n\n' '88 % ánh sáng tới nơi, 12 % bị lấy đi bởi hấp thụ và tán xạ.',
            chk=['close(exp(-0.50*0.25), 0.8825, 0.0001)']),
         E('The measured transmission over 25 cm is 0.75. Find c.',
           'Độ truyền qua đo được trên 25 cm là 0,75. Tìm c.',
           r'c=-\frac{\ln T}{\ell}=-\frac{\ln 0.75}{0.25}=1.15\,\mathrm{m^{-1}}',
           r'$$\begin{aligned}\ln0.75&=-0.2877\\ c&=\frac{0.2877}{0.25\,\mathrm{m}}=1.151\,\mathrm{m^{-1}}\end{aligned}$$' '\n\n' 'This is a turbid water, for which the 25 cm path is short enough to avoid saturating the detector.',
           r'$$\begin{aligned}\ln0.75&=-0.2877\\ c&=\frac{0.2877}{0.25\,\mathrm{m}}=1.151\,\mathrm{m^{-1}}\end{aligned}$$' '\n\n' 'Đây là nước đục, với loại này đường quang 25 cm đủ ngắn để không làm bão hòa đầu dò.',
           chk=['close(-log(0.75)/0.25, 1.151, 0.001)'])]),
    S(60, ('A transmissometer and the acceptance angle problem', 'Máy đo độ truyền qua và vấn đề góc nhận'),
      'A cut-away drawing of a transmissometer (the C-star of WET Labs): the transmitter housing with the LED, aperture, beam splitter and lens; the receiver housing with lens and detector; the electronics, a pressure window and a bulkhead connector; a pink beam crosses the open water path. A photograph shows two units. '
      'The problem stated on the slide: some scattered light also reaches the detector; the theoretically ideal attenuation meter would have an acceptance angle of 0 degrees, but 0 degrees means no light (the smiley is on the slide).',
      'Hình cắt của một máy đo độ truyền qua (C-star của WET Labs): vỏ phát với LED, khẩu độ, bộ chia chùm và thấu kính; vỏ thu với thấu kính và đầu dò; mạch điện tử, cửa sổ chịu áp và đầu nối; một chùm màu hồng đi qua đường nước hở. Một ảnh cho thấy hai thiết bị. '
      'Vấn đề nêu trên slide: một phần ánh sáng tán xạ cũng tới được đầu dò; máy đo suy giảm lý tưởng về lý thuyết sẽ có góc nhận 0 độ, nhưng 0 độ nghĩa là không có ánh sáng (hình mặt cười có trên slide).', v=3,
      ex=[E('Illustration (our numbers): an absorption of 0.10 m⁻¹, a scattering of 0.40 m⁻¹ and 10 % of the scattered light reaches the detector because of the finite acceptance angle. What attenuation does the instrument report, and what is the relative error?',
            'Minh họa (số của chúng ta): hấp thụ 0,10 m⁻¹, tán xạ 0,40 m⁻¹ và 10 % ánh sáng tán xạ tới được đầu dò do góc nhận hữu hạn. Thiết bị báo cáo suy giảm bao nhiêu, và sai số tương đối là bao nhiêu?',
            r'\begin{aligned}c_\mathrm{meas}&=a+b\,(1-0.10)=0.46\,\mathrm{m^{-1}}\\ \frac{0.50-0.46}{0.50}&=8\,\%\end{aligned}',
            'The detected scattered light is not counted as a loss, so the measured attenuation is\n\n' r'$$c_\mathrm{meas}=a+0.9\,b=0.10+0.36=0.46\,\mathrm{m^{-1}}$$' '\n\n' 'instead of 0.50 m⁻¹: an underestimate of 8 %. The larger the scattering and the larger the acceptance angle, the larger the error.',
            'Ánh sáng tán xạ được đầu dò nhận không bị tính là mất, nên suy giảm đo được là\n\n' r'$$c_\mathrm{meas}=a+0.9\,b=0.10+0.36=0.46\,\mathrm{m^{-1}}$$' '\n\n' 'thay vì 0,50 m⁻¹: thấp hơn 8 %. Tán xạ càng lớn và góc nhận càng lớn thì sai số càng lớn.',
            chk=['close(0.10+0.40*(1-0.10), 0.46, 1e-9)', 'close((0.50-0.46)/0.50, 0.08, 1e-9)']),
         E('Why not make the acceptance angle as small as possible?',
           'Vì sao không làm góc nhận nhỏ nhất có thể?',
           ('A very small angle means almost no light reaches the detector (0 degrees = no light), so the signal-to-noise ratio is poor; a compromise is needed.',
            'Góc rất nhỏ nghĩa là hầu như không có ánh sáng tới đầu dò (0 độ = không có ánh sáng), nên tỉ số tín hiệu trên nhiễu kém; cần một sự thỏa hiệp.'),
           'Read the sentence under the drawing.', 'Đọc câu dưới hình vẽ.', kind='concept')]),
    S(61, ('Measuring absorption and attenuation with two tubes', 'Đo hấp thụ và suy giảm bằng hai ống'),
      'A photograph of two black cylinders (the absorption and attenuation instrument, with the arrows "in" and "out" for the water). One tube has absorbing walls: every scattered photon is absorbed, so it measures the attenuation c. '
      'The other tube has reflecting walls: all the scattered photons are transmitted to the detector, so it measures the absorption a. The slide adds that if a 0.2 µm filter is put at the entrance to remove the particles, the instrument only measures the CDOM absorption. '
      'The instrument name (ac-9) is not written on this page.',
      'Ảnh hai ống trụ đen (thiết bị đo hấp thụ và suy giảm, với các mũi tên “in” và “out” cho nước). Một ống có thành hấp thụ: mọi photon tán xạ đều bị hấp thụ nên nó đo suy giảm c. '
      'Ống kia có thành phản xạ: mọi photon tán xạ được truyền tới đầu dò nên nó đo hấp thụ a. Slide nói thêm rằng nếu đặt bộ lọc 0,2 µm ở cửa vào để loại hạt thì thiết bị chỉ đo hấp thụ của CDOM. '
      'Tên thiết bị (ac-9) không ghi trên trang này.', v=3,
      why=('Measuring both a and c gives the scattering b for free:\n\n' r'$$b=c-a$$' '\n\n' 'This is the standard way to obtain IOPs in the field.',
           'Đo cả a và c cho ta tán xạ b miễn phí:\n\n' r'$$b=c-a$$' '\n\n' 'Đó là cách chuẩn để lấy IOP ngoài thực địa.'),
      ex=[E('The instrument gives an attenuation c of 0.45 m⁻¹ and an absorption a of 0.12 m⁻¹ at 555 nm. Find the scattering b and the single-scattering albedo, the ratio of b to c.',
            'Thiết bị cho suy giảm c bằng 0,45 m⁻¹ và hấp thụ a bằng 0,12 m⁻¹ ở 555 nm. Tìm tán xạ b và albedo tán xạ đơn, tỉ số của b trên c.',
            r'\begin{aligned}b&=c-a=0.33\,\mathrm{m^{-1}}\\ \frac{b}{c}&=0.73\end{aligned}',
            r'$$\begin{aligned}b&=0.45-0.12=0.33\,\mathrm{m^{-1}}\\ \frac{b}{c}&=\frac{0.33}{0.45}=0.733\end{aligned}$$' '\n\n' 'Three quarters of the interactions are scatterings.',
            r'$$\begin{aligned}b&=0.45-0.12=0.33\,\mathrm{m^{-1}}\\ \frac{b}{c}&=\frac{0.33}{0.45}=0.733\end{aligned}$$' '\n\n' 'Ba phần tư tương tác là tán xạ.',
            chk=['close(0.45-0.12, 0.33, 1e-12)', 'close(0.33/0.45, 0.733, 0.001)']),
         E('A 0.2 µm filter is put on the inlet and the absorption drops from 0.12 to 0.04 m⁻¹. What are the CDOM absorption and the particulate absorption, with the assumption that water is already subtracted?',
           'Một bộ lọc 0,2 µm đặt ở cửa vào và hấp thụ giảm từ 0,12 xuống 0,04 m⁻¹. Hấp thụ của CDOM và hấp thụ của hạt là bao nhiêu, với giả thiết đã trừ nước?',
           r'\begin{aligned}a_\mathrm{cdom}&=0.04\,\mathrm{m^{-1}}\\ a_p&=0.12-0.04=0.08\,\mathrm{m^{-1}}\end{aligned}',
           'The filtered water contains only the dissolved matter (and water): 0.04 m⁻¹ is the CDOM absorption. The particulate absorption is the difference between unfiltered and filtered: 0.08 m⁻¹. Numbers are ours.',
           'Nước đã lọc chỉ chứa chất hòa tan (và nước): 0,04 m⁻¹ là hấp thụ của CDOM. Hấp thụ của hạt là hiệu giữa chưa lọc và đã lọc: 0,08 m⁻¹. Các số là của chúng ta.',
           chk=['close(0.12-0.04, 0.08, 1e-12)'])]),
    S(62, ('Measuring the backscattering: the 117° sensor of Boss and Pegau', 'Đo tán xạ ngược: cảm biến 117° của Boss và Pegau'),
      'The backscattering sensor of Boss and Pegau (2001): an LED and a detector with filters whose beams cross at the sampled volume, with a centroid angle of 117 degrees. The formulas printed on the slide are: the attenuation correction\n\n' r'$$\beta_\mathrm{corr}(117^\circ,a=0)=\beta_\mathrm{meas}(117^\circ,a)\,\exp(0.039\ldots)$$' '\n\n' '(the right-hand end of the line is cut off), '
      'the particulate part\n\n' r'$$\beta_p(117^\circ,\lambda)=\beta(117^\circ,\lambda)-\beta_w(117^\circ,\lambda)$$' '\n\n' 'and the particulate backscattering\n\n' r'$$b_{bp}=2\pi\,\chi\,\beta_p(117^\circ)$$' '\n\n' 'where the letter X of the slide is the conversion factor χ. An inset plots χ(θ) between 90 and 170 degrees for a family of Petzold curves against water; χ(117°) is about 1.0–1.1, read from the graph to 10 %.\n\n'
      'Idea: the VSF at a single angle near 117 degrees is nearly proportional to the whole backward integral, so one angle is enough to get b_bp.',
      'Cảm biến tán xạ ngược của Boss và Pegau (2001): một LED và một đầu dò có bộ lọc mà các chùm cắt nhau tại thể tích lấy mẫu, với góc trọng tâm 117 độ. Các công thức in trên slide là: hiệu chỉnh suy giảm\n\n' r'$$\beta_\mathrm{corr}(117^\circ,a=0)=\beta_\mathrm{meas}(117^\circ,a)\,\exp(0.039\ldots)$$' '\n\n' '(phần cuối bên phải của dòng bị cắt), '
      'phần hạt\n\n' r'$$\beta_p(117^\circ,\lambda)=\beta(117^\circ,\lambda)-\beta_w(117^\circ,\lambda)$$' '\n\n' 'và tán xạ ngược của hạt\n\n' r'$$b_{bp}=2\pi\,\chi\,\beta_p(117^\circ)$$' '\n\n' 'trong đó chữ X của slide là hệ số chuyển đổi χ. Hình nhỏ vẽ χ(θ) giữa 90 và 170 độ cho một họ đường Petzold so với nước; χ(117°) khoảng 1,0–1,1, đọc từ đồ thị với sai số 10 %.\n\n'
      'Ý tưởng: VSF tại một góc gần 117 độ gần như tỉ lệ với toàn bộ tích phân phía sau, nên một góc là đủ để có b_bp.', v=3,
      eq=['bb117'],
      ex=[E('The sensor measures β(117°) of 3.0 × 10⁻⁴ m⁻¹ sr⁻¹ at 500 nm in sea water of salinity 37 (after attenuation correction). Compute β_w(117°) from the Morel formula (depolarization ratio δ of 0.09) and then b_bp with the conversion factor χ of 1.1.',
            'Cảm biến đo β(117°) bằng 3,0 × 10⁻⁴ m⁻¹ sr⁻¹ ở 500 nm trong nước biển độ mặn 37 (sau hiệu chỉnh suy giảm). Tính β_w(117°) từ công thức Morel (tỉ số khử phân cực δ bằng 0,09) rồi b_bp với hệ số chuyển đổi χ bằng 1,1.',
            r'\begin{aligned}\beta_w(117^\circ)&=2.10\times10^{-4}\,\mathrm{m^{-1}\,sr^{-1}}\\ \beta_p&=0.90\times10^{-4}\,\mathrm{m^{-1}\,sr^{-1}}\\ b_{bp}&=2\pi\times1.1\times0.90\times10^{-4}=6.2\times10^{-4}\,\mathrm{m^{-1}}\end{aligned}',
            'The Morel formula and the subtraction give:\n\n' r'$$\begin{aligned}\beta_w(117^\circ)&=1.38\times10^{-4}\times1.3\times\left[1+\cos^{2}(117^\circ)\times0.8349\right],\quad \cos^{2}117^\circ=0.2061\\ &=1.794\times10^{-4}\times1.1721=2.103\times10^{-4}\\ \beta_p&=3.0\times10^{-4}-2.10\times10^{-4}=8.97\times10^{-5}\\ b_{bp}&=2\pi\times1.1\times8.97\times10^{-5}=6.2\times10^{-4}\,\mathrm{m^{-1}}\end{aligned}$$' '\n\n' 'The water signal is 70 % of the total here: a good measurement needs a good β_w (slides 20–23). The numbers are ours.',
            'Công thức Morel và phép trừ cho:\n\n' r'$$\begin{aligned}\beta_w(117^\circ)&=1.38\times10^{-4}\times1.3\times\left[1+\cos^{2}(117^\circ)\times0.8349\right],\quad \cos^{2}117^\circ=0.2061\\ &=1.794\times10^{-4}\times1.1721=2.103\times10^{-4}\\ \beta_p&=3.0\times10^{-4}-2.10\times10^{-4}=8.97\times10^{-5}\\ b_{bp}&=2\pi\times1.1\times8.97\times10^{-5}=6.2\times10^{-4}\,\mathrm{m^{-1}}\end{aligned}$$' '\n\n' 'Tín hiệu của nước chiếm 70 % tổng ở đây: phép đo tốt cần β_w tốt (slide 20–23). Các số là của chúng ta.',
            chk=['close(1.38e-4*1.3*(1+cos(radians(117))**2*(1-0.09)/(1+0.09)), 2.103e-4, 0.002e-4)', 'close(2*pi*1.1*(3.0e-4-2.103e-4), 6.2e-4, 0.02e-4)', 'close(2.103/3.0, 0.70, 0.005)']),
         E('Why do we subtract β_w(117°) and not simply multiply the measurement by 2π χ?',
           'Vì sao ta trừ β_w(117°) mà không chỉ nhân phép đo với 2π χ?',
           ('Because the sensor sees water and particles together, and the aim is the particulate backscattering b_bp; the water part is known from theory and has to be removed first.',
            'Vì cảm biến thấy cả nước và hạt, trong khi mục tiêu là tán xạ ngược của hạt b_bp; phần nước đã biết từ lý thuyết và phải được loại trước.'),
           'Compare with the additivity of slide 19.', 'So với tính cộng ở slide 19.', kind='concept')]),
    S(63, ('Part II: from particles to IOPs: IOP = Σ (N/V) Q S', 'Phần II: từ hạt tới IOP: IOP = Σ (N/V) Q S'),
      'Title of part II: link between IOPs and biogeochemical parameters. The master equation is\n\n' r'$$\mathrm{IOP}(\lambda)=\sum_i\frac{N_i}{V}\,\sigma_{\mathrm{IOP},i}(\lambda)=\sum_i\frac{N_i}{V}\,Q_{\mathrm{IOP},i}(\lambda)\,S_i$$' '\n\n' 'Each symbol is in a box: σ is the IOP cross-section (m²); N/V is the number of particles per m³; Q is the IOP efficiency factor (no unit) and S is the geometrical area (m²). '
      'The efficiency factor Q is the ratio of the radiant flux absorbed or scattered by a particle to the radiant flux incident on the geometrical cross-section of the particle.',
      'Tiêu đề phần II: mối liên hệ giữa IOP và các tham số sinh địa hóa. Phương trình chủ là\n\n' r'$$\mathrm{IOP}(\lambda)=\sum_i\frac{N_i}{V}\,\sigma_{\mathrm{IOP},i}(\lambda)=\sum_i\frac{N_i}{V}\,Q_{\mathrm{IOP},i}(\lambda)\,S_i$$' '\n\n' 'Mỗi ký hiệu nằm trong một hộp: σ là tiết diện IOP (m²); N/V là số hạt trên m³; Q là hệ số hiệu suất IOP (không đơn vị) và S là diện tích hình học (m²). '
      'Hệ số hiệu suất Q là tỉ số giữa thông lượng bức xạ bị một hạt hấp thụ hoặc tán xạ và thông lượng bức xạ tới trên tiết diện hình học của hạt.', v=3,
      why=('It links the optical world (a, b) to the biological one (how many particles, how big, what they are made of); it is the master equation of part II.',
           'Nó nối thế giới quang học (a, b) với thế giới sinh học (bao nhiêu hạt, lớn thế nào, làm từ gì); đó là phương trình chủ của phần II.'),
      eq=['iop_sum'],
      ex=[E('A water contains 1.0 × 10⁹ spherical cells per m³ of diameter 2 µm, with a scattering efficiency Q_b of 2 (our illustration). Find their contribution to b.',
            'Một khối nước chứa 1,0 × 10⁹ tế bào cầu mỗi m³ đường kính 2 µm, với hiệu suất tán xạ Q_b bằng 2 (minh họa của chúng ta). Tìm đóng góp của chúng vào b.',
            r'\begin{aligned}S&=\pi r^{2}=\pi\,(10^{-6})^{2}=3.14\times10^{-12}\,\mathrm{m^{2}}\\ b&=N\,Q_b\,S=10^{9}\times2\times3.14\times10^{-12}=6.3\times10^{-3}\,\mathrm{m^{-1}}\end{aligned}',
            'The radius is 1 µm, that is 10⁻⁶ m, so:\n\n' r'$$\begin{aligned}S&=\pi\,(10^{-6})^{2}=3.14\times10^{-12}\,\mathrm{m^{2}}\\ b&=N\,Q_b\,S=10^{9}\times2\times3.14\times10^{-12}=6.28\times10^{-3}\,\mathrm{m^{-1}}\end{aligned}$$' '\n\n' 'This is a very small scattering, of the order of that of pure water at 500 nm (2.9 × 10⁻³ m⁻¹, slide 23).',
            'Bán kính là 1 µm, tức 10⁻⁶ m, nên:\n\n' r'$$\begin{aligned}S&=\pi\,(10^{-6})^{2}=3.14\times10^{-12}\,\mathrm{m^{2}}\\ b&=N\,Q_b\,S=10^{9}\times2\times3.14\times10^{-12}=6.28\times10^{-3}\,\mathrm{m^{-1}}\end{aligned}$$' '\n\n' 'Đó là tán xạ rất nhỏ, cùng bậc với tán xạ của nước tinh khiết ở 500 nm (2,9 × 10⁻³ m⁻¹, slide 23).',
            chk=['close(1.0e9*2*pi*(1e-6)**2, 6.28e-3, 0.01e-3)']),
         E('How many cells of 3 µm diameter per m³ are needed to give c_p of 0.10 m⁻¹ with Q_c of 2?',
           'Cần bao nhiêu tế bào đường kính 3 µm trên mỗi m³ để c_p đạt 0,10 m⁻¹ với Q_c bằng 2?',
           r'N=\frac{c_p}{Q_c\,\pi r^{2}}=\frac{0.10}{2\times\pi\,(1.5\times10^{-6})^{2}}=7.1\times10^{9}\,\mathrm{m^{-3}}',
           r'$$\begin{aligned}S&=\pi\,(1.5\times10^{-6})^{2}=7.07\times10^{-12}\,\mathrm{m^{2}}\\ N&=\frac{0.10}{2\times7.07\times10^{-12}}=7.07\times10^{9}\,\mathrm{m^{-3}}\end{aligned}$$' '\n\n' 'That is about 7 000 per millilitre (1 m³ holds 10⁶ mL).',
           r'$$\begin{aligned}S&=\pi\,(1.5\times10^{-6})^{2}=7.07\times10^{-12}\,\mathrm{m^{2}}\\ N&=\frac{0.10}{2\times7.07\times10^{-12}}=7.07\times10^{9}\,\mathrm{m^{-3}}\end{aligned}$$' '\n\n' 'Tức khoảng 7 000 trên mỗi mililit (1 m³ chứa 10⁶ mL).',
           chk=['close(0.10/(2*pi*(1.5e-6)**2), 7.07e9, 0.02e9)']),
         E('Which symbol of the master equation carries the wavelength dependence and the composition of the particle?',
           'Ký hiệu nào của phương trình chủ mang sự phụ thuộc bước sóng và thành phần của hạt?',
           ('The efficiency factor Q(λ), which depends on the size parameter and on the refractive index; N and S do not depend on wavelength.',
            'Hệ số hiệu suất Q(λ), phụ thuộc tham số kích thước và chiết suất; N và S không phụ thuộc bước sóng.'),
           'Compare the three boxes.', 'So ba hộp.', kind='concept')]),
    S(64, ('Large and small particles: diffraction, refraction, Rayleigh', 'Hạt lớn và nhỏ: nhiễu xạ, khúc xạ, Rayleigh'),
      'A sketch of a polygonal particle with three coloured rays: refraction in red, reflection in green and diffraction in blue. '
      'Large particles: scattering is dominated by diffraction, since light going through the particle is likely to be absorbed; this is geometric optics, and the response is proportional to the cross-sectional area of the particle (sensitive to shape). '
      'Small particles: scattering is dominated by refraction and reflection (Rayleigh scattering), and the response is proportional to the volume of the particle (insensitive to shape). In between, for a sphere, it is Mie scattering, and analytical solutions exist for spheroids too.',
      'Hình phác một hạt đa giác với ba tia màu: khúc xạ màu đỏ, phản xạ màu lục và nhiễu xạ màu lam. '
      'Hạt lớn: tán xạ bị nhiễu xạ chi phối, vì ánh sáng đi xuyên qua hạt nhiều khả năng bị hấp thụ; đây là quang hình học, và đáp ứng tỉ lệ với diện tích tiết diện của hạt (nhạy với hình dạng). '
      'Hạt nhỏ: tán xạ bị khúc xạ và phản xạ chi phối (tán xạ Rayleigh), và đáp ứng tỉ lệ với thể tích của hạt (không nhạy với hình dạng). Ở giữa, với quả cầu, là tán xạ Mie, và cũng có nghiệm giải tích cho spheroid.', v=3,
      why=('"Large: proportional to the area; small: proportional to the volume" is the sentence to remember: it explains why b_p follows the particle surface and POC follows the volume.',
           '“Lớn: tỉ lệ với diện tích; nhỏ: tỉ lệ với thể tích” là câu cần nhớ: nó giải thích vì sao b_p theo bề mặt hạt còn POC theo thể tích.'),
      ex=[E('The diameter of a particle doubles. Using the two statements of the slide, by what factor does its scattering change if it is a large particle, and if it is a small one?',
            'Đường kính của một hạt tăng gấp đôi. Dùng hai phát biểu của slide, tán xạ của nó đổi bao nhiêu lần nếu là hạt lớn, và nếu là hạt nhỏ?',
            r'\text{large: }2^{2}=4;\qquad \text{small: }2^{3}=8',
            'For a doubled diameter the factors are:\n\n' r'$$\begin{aligned}\text{large (area)}&:\ \propto D^{2},\quad 2^{2}=4\\ \text{small (volume, as on the slide)}&:\ \propto D^{3},\quad 2^{3}=8\\ \text{small (strict Rayleigh)}&:\ \propto D^{6},\quad 2^{6}=64\end{aligned}$$' '\n\n' 'Large particles: scattering proportional to the cross-sectional area, so ×4. Small particles, as the slide states: proportional to the volume, so ×8. Flag for the file: in strict Rayleigh theory the cross-section of a small sphere grows as the square of the volume, so ×64; the slide’s statement describes the response per unit volume of particles and is quoted here as written.',
            'Khi đường kính tăng gấp đôi các hệ số là:\n\n' r'$$\begin{aligned}\text{large (area)}&:\ \propto D^{2},\quad 2^{2}=4\\ \text{small (volume, as on the slide)}&:\ \propto D^{3},\quad 2^{3}=8\\ \text{small (strict Rayleigh)}&:\ \propto D^{6},\quad 2^{6}=64\end{aligned}$$' '\n\n' 'Hạt lớn: tán xạ tỉ lệ với diện tích tiết diện, nên ×4. Hạt nhỏ, như slide nêu: tỉ lệ với thể tích, nên ×8. Lưu ý cho file: theo lý thuyết Rayleigh chặt chẽ, tiết diện của quả cầu nhỏ tăng theo bình phương thể tích, tức ×64; phát biểu của slide mô tả đáp ứng trên đơn vị thể tích hạt và được trích nguyên như viết.',
            chk=['2**2 == 4', '2**3 == 8']),
         E('A bloom replaces small cells of diameter 2 µm by the same volume of cells of diameter 20 µm. Using the rule "large: proportional to the area", by what factor does the total cross-sectional area (and so the scattering per unit volume) change?',
           'Một đợt nở hoa thay các tế bào nhỏ đường kính 2 µm bằng cùng thể tích tế bào đường kính 20 µm. Dùng quy tắc “lớn: tỉ lệ với diện tích”, tổng diện tích tiết diện (và do đó tán xạ trên đơn vị thể tích) đổi bao nhiêu lần?',
           r'\frac{\text{area}}{\text{volume}}\propto\frac{D^{2}}{D^{3}}=\frac1D\ \Rightarrow\ \frac{2}{20}=0.1',
           'For the same total volume:\n\n' r'$$N\propto\frac{1}{D^{3}},\qquad \text{area per cell}\propto D^{2},\qquad \text{total area}\propto\frac{1}{D}$$' '\n\n' 'With D multiplied by 10 the total area is divided by 10. Fewer, larger cells scatter less per unit biomass.',
           'Với cùng tổng thể tích:\n\n' r'$$N\propto\frac{1}{D^{3}},\qquad \text{area per cell}\propto D^{2},\qquad \text{total area}\propto\frac{1}{D}$$' '\n\n' 'Khi D nhân 10 thì tổng diện tích chia 10. Ít tế bào lớn hơn tán xạ ít hơn trên mỗi đơn vị sinh khối.',
           chk=['close(2/20, 0.1, 1e-12)'])]),
    S(65, ('Particle scattering versus chlorophyll', 'Tán xạ của hạt theo chlorophyll'),
      'The French caption, translated: Figure 10, the particle attenuation coefficient at 660 nm (which can be taken as the scattering coefficient since the absorption is very weak at 660 nm) as a function of the chlorophyll concentration for a data set from various oceanic regions (after Loisel and Morel, 1998). '
      'The log–log scatter plot of c_p(660) against Chl (0.01 to 30 mg m⁻³) has regression lines for subsets and the full set (N of 2787). The equation is\n\n' r'$$b_p(550)=0.30\,(\pm0.15)\,[\mathrm{Chl}]^{0.7\,(\pm0.1)}$$' '\n\n'
      'The inset (Cannizzaro et al., 2004) shows b_bp(550) against Chl for a Karenia brevis bloom, lower than the Case 1 relation of Morel (1988) at high cell counts.',
      'Chú thích tiếng Pháp được dịch: Hình 10, hệ số suy giảm của hạt ở 660 nm (có thể coi là hệ số tán xạ vì hấp thụ rất yếu ở 660 nm) theo nồng độ chlorophyll cho một bộ dữ liệu từ nhiều vùng đại dương (theo Loisel và Morel, 1998). '
      'Biểu đồ phân tán log–log của c_p(660) theo Chl (0,01 tới 30 mg m⁻³) có các đường hồi quy cho các tập con và toàn tập (N bằng 2787). Phương trình là\n\n' r'$$b_p(550)=0.30\,(\pm0.15)\,[\mathrm{Chl}]^{0.7\,(\pm0.1)}$$' '\n\n'
      'Hình nhỏ (Cannizzaro và cs., 2004) cho b_bp(550) theo Chl của một đợt nở hoa Karenia brevis, thấp hơn quan hệ Case 1 của Morel (1988) ở số tế bào cao.', v=3,
      eq=['bp_chl'],
      ex=[E('Compute b_p(550) for Chl of 0.1, 1 and 10 mg m⁻³ with the relation\n\n' r'$$b_p=0.30\,\mathrm{Chl}^{0.7}$$',
            'Tính b_p(550) cho Chl bằng 0,1; 1 và 10 mg m⁻³ với quan hệ\n\n' r'$$b_p=0.30\,\mathrm{Chl}^{0.7}$$',
            r'b_p(550)=0.060,\quad 0.30,\quad 1.50\,\mathrm{m^{-1}}',
            r'$$\begin{aligned}0.30\times0.1^{0.7}&=0.30\times0.1995=0.0599\\ 0.30\times1^{0.7}&=0.30\times1=0.30\\ 0.30\times10^{0.7}&=0.30\times5.012=1.50\end{aligned}$$' '\n\n' 'The results are in m⁻¹. Chl is multiplied by 100 but b_p only by 25 (because of the exponent 0.7).',
            r'$$\begin{aligned}0.30\times0.1^{0.7}&=0.30\times0.1995=0.0599\\ 0.30\times1^{0.7}&=0.30\times1=0.30\\ 0.30\times10^{0.7}&=0.30\times5.012=1.50\end{aligned}$$' '\n\n' 'Kết quả tính bằng m⁻¹. Chl tăng 100 lần nhưng b_p chỉ tăng 25 lần (vì số mũ 0,7).',
            chk=['close(0.30*0.1**0.7, 0.0599, 0.0001)', 'close(0.30*10**0.7, 1.5036, 0.0005)']),
         E('Using the ±0.15 on the coefficient, give the uncertainty range of b_p(550) at Chl of 1 mg m⁻³ and comment.',
           'Dùng ±0,15 trên hệ số, cho khoảng bất định của b_p(550) ở Chl bằng 1 mg m⁻³ và nhận xét.',
           r'0.30\pm0.15=0.15\ \text{to}\ 0.45\,\mathrm{m^{-1}}',
           'At Chl of 1 the power factor is 1, so the range is 0.15 to 0.45 m⁻¹, a factor of 3 between the extremes: the relationship gives only an order of magnitude, as the scatter of the data shows.',
           'Ở Chl bằng 1 thừa số lũy thừa bằng 1, nên khoảng là 0,15 tới 0,45 m⁻¹, gấp 3 lần giữa hai cực: quan hệ chỉ cho bậc độ lớn, như độ phân tán của dữ liệu cho thấy.',
           chk=['close(0.30-0.15, 0.15, 1e-12)', 'close((0.30+0.15)/(0.30-0.15), 3, 1e-9)'])]),
    S(66, ('Scattering versus particle load: POC, calcite, surface area, SPM', 'Tán xạ theo lượng hạt: POC, canxit, diện tích bề mặt, SPM'),
      'A collage of field relationships. Top left: c_p(660) or b_p(660) against particulate organic carbon (POC) for the HOTS and BOFS data (log–log, between two parallel lines), Loisel and Morel (1998). Bottom left: c_p against POC on the New England shelf, with a steeper slope in the bottom layer (Gardner et al., 2001). '
      'Top middle: b(546) against suspended calcite (0–400 mg C m⁻³) during an Emiliania huxleyi bloom (Balch et al., 1996), a straight line. Top right: c(555) of the ac-9 against the particle surface concentration (0.001 to 1 m⁻¹):\n\n' r'$$y=5.38\,x^{0.90},\qquad R^{2}=0.94$$' '\n\n' '(PROSOPE data). '
      'Bottom right: b_p(555) against suspended particulate matter SPM (0.01 to 100 g m⁻³), roughly linear on log–log for the Atlantic, Mediterranean, Baltic, English Channel and North Sea.\n\n'
      'Message: scattering and attenuation follow the particle load, with a spread of a factor of about 2 to 3.',
      'Một ảnh ghép các quan hệ thực địa. Trên trái: c_p(660) hoặc b_p(660) theo carbon hữu cơ dạng hạt (POC) cho dữ liệu HOTS và BOFS (log–log, giữa hai đường song song), Loisel và Morel (1998). Dưới trái: c_p theo POC trên thềm New England, với độ dốc lớn hơn ở lớp đáy (Gardner và cs., 2001). '
      'Trên giữa: b(546) theo canxit lơ lửng (0–400 mg C m⁻³) trong đợt nở hoa Emiliania huxleyi (Balch và cs., 1996), một đường thẳng. Trên phải: c(555) của ac-9 theo nồng độ diện tích hạt (0,001 tới 1 m⁻¹):\n\n' r'$$y=5.38\,x^{0.90},\qquad R^{2}=0.94$$' '\n\n' '(dữ liệu PROSOPE). '
      'Dưới phải: b_p(555) theo vật chất hạt lơ lửng SPM (0,01 tới 100 g m⁻³), gần tuyến tính trên log–log cho Đại Tây Dương, Địa Trung Hải, Baltic, eo biển Manche và Biển Bắc.\n\n'
      'Thông điệp: tán xạ và suy giảm theo lượng hạt, với độ phân tán khoảng 2 tới 3 lần.', v=3,
      ex=[E('With the fit\n\n' r'$$c=5.38\,x^{0.90}$$' '\n\n' 'where x is the particle surface concentration in m⁻¹, compute c(555) for x of 0.01 and 0.1 m⁻¹, and the ratio c/x.',
            'Với phép khớp\n\n' r'$$c=5.38\,x^{0.90}$$' '\n\n' 'trong đó x là nồng độ diện tích hạt tính bằng m⁻¹, tính c(555) cho x bằng 0,01 và 0,1 m⁻¹, và tỉ số c/x.',
            r'\begin{aligned}c(0.01)&=0.0853\,\mathrm{m^{-1}},\quad c(0.1)=0.677\,\mathrm{m^{-1}}\\ \frac{c}{x}&=8.5\ \text{and}\ 6.8\end{aligned}',
            r'$$\begin{aligned}c(0.01)&=5.38\times0.01^{0.9}=5.38\times0.01585=0.0853\\ c(0.1)&=5.38\times0.1^{0.9}=5.38\times0.1259=0.677\\ \frac{c}{x}&=5.38\,x^{-0.1}=8.5\ \text{and}\ 6.8\end{aligned}$$' '\n\n' 'The axis is only labelled as a particle surface concentration on the slide, so we draw no further conclusion on the meaning of this ratio.',
            r'$$\begin{aligned}c(0.01)&=5.38\times0.01^{0.9}=5.38\times0.01585=0.0853\\ c(0.1)&=5.38\times0.1^{0.9}=5.38\times0.1259=0.677\\ \frac{c}{x}&=5.38\,x^{-0.1}=8.5\ \text{and}\ 6.8\end{aligned}$$' '\n\n' 'Trục chỉ được ghi là nồng độ diện tích hạt trên slide, nên ta không suy thêm ý nghĩa của tỉ số này.',
            chk=['close(5.38*0.01**0.9, 0.0853, 0.0002)', 'close(5.38*0.1**0.9, 0.6773, 0.0005)']),
         E('The slide says the spread is a factor of 2 to 3. If the relation predicts b_p of 0.30 m⁻¹, what is the plausible range?',
           'Slide nói độ phân tán khoảng 2 tới 3 lần. Nếu quan hệ dự đoán b_p bằng 0,30 m⁻¹, khoảng hợp lý là bao nhiêu?',
           r'\frac{0.30}{3}\ \text{to}\ 0.30\times3=0.10\ \text{to}\ 0.90\,\mathrm{m^{-1}}',
           'A factor of 3 up and down gives 0.10 to 0.90 m⁻¹. Such relationships are useful for an order of magnitude, not for a precise prediction.',
           'Hệ số 3 lên và xuống cho 0,10 tới 0,90 m⁻¹. Các quan hệ như vậy hữu ích cho bậc độ lớn, không cho dự đoán chính xác.',
           chk=['close(0.30/3, 0.10, 1e-12)', 'close(0.30*3, 0.90, 1e-12)'])]),
    S(67, ('Particle attenuation tracks particle number', 'Suy giảm của hạt theo số hạt'),
      'Figure 3 (station MIO, Ionian Sea, five days, depths 0 to 150 m, contour plots with a day–night bar on top): (A) the particle attenuation c_p(555) from an ac-9 and (B) the particle number concentration from a HIAC particle counter, in cm⁻³ which is the same as number per ml. '
      'Both show a subsurface maximum at about 40–50 m (c_p about 0.10–0.11 m⁻¹ and about 1000 particles per ml), stronger at the boundaries of the night and decreasing to about 0.05 m⁻¹ below 100 m. Values are read from the contours.\n\n'
      'Message: c_p follows the particle number.',
      'Hình 3 (trạm MIO, biển Ionian, năm ngày, độ sâu 0 tới 150 m, đồ thị đường đồng mức với thanh ngày–đêm phía trên): (A) suy giảm của hạt c_p(555) từ ac-9 và (B) nồng độ số hạt từ máy đếm hạt HIAC, đơn vị cm⁻³ tức là số trên mililit. '
      'Cả hai cho một cực đại dưới mặt ở khoảng 40–50 m (c_p khoảng 0,10–0,11 m⁻¹ và khoảng 1000 hạt trên ml), mạnh hơn ở ranh giới của đêm và giảm xuống khoảng 0,05 m⁻¹ dưới 100 m. Các giá trị đọc từ đường đồng mức.\n\n'
      'Thông điệp: c_p theo số hạt.', v=2,
      ex=[E('Take c_p of 0.10 m⁻¹ for 1000 particles per ml. What is the mean attenuation cross-section per counted particle, in µm²?',
            'Lấy c_p bằng 0,10 m⁻¹ cho 1000 hạt trên ml. Tiết diện suy giảm trung bình trên mỗi hạt được đếm là bao nhiêu, tính bằng µm²?',
            r'\sigma_c=\frac{c_p}{N}=\frac{0.10}{10^{9}\,\mathrm{m^{-3}}}=10^{-10}\,\mathrm{m^{2}}=100\,\mu\mathrm{m^{2}}',
            'The number concentration of 1000 per ml in SI units and the cross-section are:\n\n' r'$$\begin{aligned}N&=10^{3}\times10^{6}=10^{9}\,\mathrm{m^{-3}}\\ \sigma_c&=\frac{0.10}{10^{9}}=10^{-10}\,\mathrm{m^{2}}=100\,\mu\mathrm{m^{2}}\end{aligned}$$' '\n\n' '(1 µm² is 10⁻¹² m²). With Q_c of about 2 this corresponds to a geometric area of 50 µm², an equivalent diameter of 8 µm. It is larger than the typical counted cell because the attenuation also includes particles that the counter does not see; the value is only an order of magnitude.',
            'Nồng độ số hạt 1000 trên ml trong đơn vị SI và tiết diện là:\n\n' r'$$\begin{aligned}N&=10^{3}\times10^{6}=10^{9}\,\mathrm{m^{-3}}\\ \sigma_c&=\frac{0.10}{10^{9}}=10^{-10}\,\mathrm{m^{2}}=100\,\mu\mathrm{m^{2}}\end{aligned}$$' '\n\n' '(1 µm² là 10⁻¹² m²). Với Q_c khoảng 2 điều này ứng với diện tích hình học 50 µm², đường kính tương đương 8 µm. Giá trị lớn hơn tế bào được đếm điển hình vì suy giảm còn bao gồm các hạt mà máy đếm không thấy; chỉ là bậc độ lớn.',
            chk=['close(0.10/1e9, 1e-10, 1e-15)', 'close(2*sqrt(50/pi), 8.0, 0.05)']),
         E('Why is the maximum more marked near the day–night boundaries?',
           'Vì sao cực đại rõ hơn gần ranh giới ngày–đêm?',
           ('The slide only shows the pattern. The later slides (81–83) interpret such diel cycles as growth of particles by day and loss by night; this explanation is not on slide 67 itself.',
            'Slide chỉ cho thấy quy luật. Các slide sau (81–83) diễn giải các chu kỳ ngày đêm như vậy là sinh trưởng ban ngày và mất ban đêm; lời giải thích này không có trên chính slide 67.'),
           'Look ahead at slides 81–83.', 'Xem trước slide 81–83.', kind='concept')]),
    S(68, ('Particle size distribution: Junge law and the attenuation slope', 'Phân bố kích thước hạt: luật Junge và độ dốc suy giảm'),
      '"What about size?" The particle size distribution is a power law\n\n' r'$$N(D)=N_0\left(\frac{D}{D_0}\right)^{-\xi}$$' '\n\n' 'and the attenuation spectrum is\n\n' r'$$c_p(\lambda)=A\,\lambda^{-\gamma}$$' '\n\n' 'Left, bottom (Loisel et al., 2006): (b) measured density in µm⁻¹ ml⁻¹ against diameter from 0.1 to 100 µm, with the fits\n\n' r'$$y=6542\,x^{-3.14},\quad R^{2}=0.98$$' '\n\n' 'and\n\n' r'$$y=4482\,x^{-6.33},\quad R^{2}=0.99$$' '\n\n' '(c) a histogram of the size slope for 0.6–1.0 µm (mode 5–7) and 1.0–17 µm (mode 3). '
      'Right (Boss et al., 2001): the size slope ξ against the attenuation spectral slope γ (0 to 2), with curves for relative refractive indices of 1.02 and 1.2 almost on the line\n\n' r'$$\xi=\gamma+3$$' '\n\n' 'the better fit for small γ is\n\n' r'$$\xi=\gamma+3-0.5\,\exp(-6\gamma)$$' '\n\n' 'The printed formulas (checked at 300 dpi) are these two, the first one labelled "Mie scattering theory".\n\n'
      'Convention warning: in the lecture N(D) is the number per diameter class; in the textbook the Junge exponent is often written for the number per logarithmic interval, and the exponent shifts by one. Always state which one you use.',
      '“Còn kích thước thì sao?” Phân bố kích thước hạt là luật lũy thừa\n\n' r'$$N(D)=N_0\left(\frac{D}{D_0}\right)^{-\xi}$$' '\n\n' 'và phổ suy giảm là\n\n' r'$$c_p(\lambda)=A\,\lambda^{-\gamma}$$' '\n\n' 'Trái, dưới (Loisel và cs., 2006): (b) mật độ đo được đơn vị µm⁻¹ ml⁻¹ theo đường kính từ 0,1 tới 100 µm, với các phép khớp\n\n' r'$$y=6542\,x^{-3.14},\quad R^{2}=0.98$$' '\n\n' 'và\n\n' r'$$y=4482\,x^{-6.33},\quad R^{2}=0.99$$' '\n\n' '(c) biểu đồ cột độ dốc kích thước cho 0,6–1,0 µm (mode 5–7) và 1,0–17 µm (mode 3). '
      'Phải (Boss và cs., 2001): độ dốc kích thước ξ theo độ dốc phổ suy giảm γ (0 tới 2), với các đường cho chiết suất tương đối 1,02 và 1,2 gần như nằm trên đường\n\n' r'$$\xi=\gamma+3$$' '\n\n' 'phép khớp tốt hơn cho γ nhỏ là\n\n' r'$$\xi=\gamma+3-0.5\,\exp(-6\gamma)$$' '\n\n' 'Các công thức in (kiểm ở 300 dpi) là hai công thức này, công thức đầu có nhãn “Lý thuyết tán xạ Mie”.\n\n'
      'Cảnh báo quy ước: trong bài giảng N(D) là số hạt trên mỗi lớp đường kính; trong sách giáo khoa số mũ Junge thường viết cho số hạt trên mỗi khoảng logarit, và số mũ lệch đi một. Luôn nói rõ bạn dùng quy ước nào.', v=3,
      why=('The relation\n\n' r'$$\xi=\gamma+3$$' '\n\n' 'lets a simple spectral measurement (γ from an ac-9 or a transmissometer at several wavelengths) give the slope of the size distribution.',
           'Quan hệ\n\n' r'$$\xi=\gamma+3$$' '\n\n' 'cho phép một phép đo phổ đơn giản (γ từ ac-9 hoặc máy đo độ truyền qua ở vài bước sóng) cho độ dốc của phân bố kích thước.'),
      eq=['psd', 'junge_tb'],
      ex=[E('Measured attenuation gives c_p(440) of 0.15 m⁻¹ and c_p(660) of 0.10 m⁻¹. Find γ, then ξ from the relation\n\n' r'$$\xi=\gamma+3$$' '\n\n' 'and from the refined form.',
            'Suy giảm đo được cho c_p(440) bằng 0,15 m⁻¹ và c_p(660) bằng 0,10 m⁻¹. Tìm γ, rồi ξ từ quan hệ\n\n' r'$$\xi=\gamma+3$$' '\n\n' 'và từ dạng tinh chỉnh.',
            r'\begin{aligned}\gamma&=-\frac{\ln\frac{0.10}{0.15}}{\ln\frac{660}{440}}=1.00\\ \xi&=4.00\ \text{(simple)},\quad 3.999\ \text{(refined)}\end{aligned}',
            'The attenuation ratio and the wavelength ratio are equal, so the logarithms cancel:\n\n' r'$$\begin{aligned}\frac{0.15}{0.10}&=1.5=\frac{660}{440}\\ \gamma&=\frac{\ln\frac{0.15}{0.10}}{\ln1.5}=1.000\\ \xi&=\gamma+3=4.00\\ \xi_\mathrm{refined}&=4.00-0.5\,\exp(-6)=4.00-0.0012=3.999\end{aligned}$$' '\n\n' 'For γ this large the correction is negligible. A slope of 4 is inside the range 3–6 of slide 70.',
            'Tỉ số suy giảm và tỉ số bước sóng bằng nhau, nên các logarit triệt tiêu:\n\n' r'$$\begin{aligned}\frac{0.15}{0.10}&=1.5=\frac{660}{440}\\ \gamma&=\frac{\ln\frac{0.15}{0.10}}{\ln1.5}=1.000\\ \xi&=\gamma+3=4.00\\ \xi_\mathrm{refined}&=4.00-0.5\,\exp(-6)=4.00-0.0012=3.999\end{aligned}$$' '\n\n' 'Với γ lớn thế này hiệu chỉnh là không đáng kể. Độ dốc 4 nằm trong khoảng 3–6 của slide 70.',
            chk=['close(log(0.15/0.10)/log(660/440), 1.0, 1e-9)', 'close(1.0+3-0.5*exp(-6), 3.9988, 0.0001)']),
         E('Compute ξ from both relations for γ equal to 0 (a flat attenuation spectrum), and compare.',
           'Tính ξ theo cả hai quan hệ cho γ bằng 0 (phổ suy giảm phẳng), và so sánh.',
           r'\xi=3\ \ (\text{simple}),\qquad \xi=3-0.5=2.5\ \ (\text{refined})',
           'For γ equal to 0 the two relations give\n\n' r'$$\xi=3\quad(\text{simple}),\qquad \xi=3-0.5=2.5\quad(\text{refined})$$' '\n\n' 'The correction matters only for small γ, as the slide says.',
           'Với γ bằng 0 hai quan hệ cho\n\n' r'$$\xi=3\quad(\text{simple}),\qquad \xi=3-0.5=2.5\quad(\text{refined})$$' '\n\n' 'Hiệu chỉnh chỉ quan trọng khi γ nhỏ, như slide nói.',
           chk=['close(0+3, 3, 1e-12)', 'close(0+3-0.5*exp(0), 2.5, 1e-12)']),
         E('With the fit\n\n' r'$$y=6542\,x^{-3.14}$$' '\n\n' '(in µm⁻¹ ml⁻¹, with x the diameter D in µm), how many times more particles per µm of diameter are there at 1 µm than at 10 µm?',
           'Với phép khớp\n\n' r'$$y=6542\,x^{-3.14}$$' '\n\n' '(tính bằng µm⁻¹ ml⁻¹, với x là đường kính D tính bằng µm), ở 1 µm có nhiều hạt trên mỗi µm đường kính hơn ở 10 µm bao nhiêu lần?',
           r'\frac{y(1)}{y(10)}=10^{3.14}=1380',
           r'$$\begin{aligned}y(1)&=6542\\ y(10)&=6542\times10^{-3.14}=4.74\\ \frac{y(1)}{y(10)}&=10^{3.14}=1380\end{aligned}$$' '\n\n' 'Small particles are far more numerous than large ones. The area per diameter class goes as\n\n' r'$$D^{2-3.14}=D^{-1.14}$$' '\n\n' 'so with a slope above 3 the small particles dominate the total area, while the volume per class goes as\n\n' r'$$D^{3-3.14}=D^{-0.14}$$' '\n\n' 'almost flat, so the large classes weigh as much as the small ones for volume and POC.',
           r'$$\begin{aligned}y(1)&=6542\\ y(10)&=6542\times10^{-3.14}=4.74\\ \frac{y(1)}{y(10)}&=10^{3.14}=1380\end{aligned}$$' '\n\n' 'Hạt nhỏ nhiều hơn hạt lớn rất nhiều. Diện tích trên mỗi lớp đường kính theo\n\n' r'$$D^{2-3.14}=D^{-1.14}$$' '\n\n' 'nên với độ dốc lớn hơn 3 hạt nhỏ chi phối tổng diện tích, còn thể tích trên mỗi lớp theo\n\n' r'$$D^{3-3.14}=D^{-0.14}$$' '\n\n' 'gần phẳng, nên các lớp lớn có trọng lượng bằng các lớp nhỏ với thể tích và POC.',
           chk=['close(6542/(6542*10**-3.14), 1380.4, 0.5)'])]),
    S(69, ('Spectral exponent versus median particle size', 'Số mũ phổ theo kích thước trung vị của hạt'),
      'Wozniak et al. (2010): the spectral exponent η, from about −1.1 to +0.4, against the median volume diameter D_V50 from 1 to 100 µm, with two linear trends: the larger the median size, the less negative η. '
      'The slide does not say to which coefficient η refers, so we do not use it quantitatively.\n\n'
      'Message: the spectral slope of a scattering-type coefficient is an index of the size of the particles.',
      'Wozniak và cs. (2010): số mũ phổ η, từ khoảng −1,1 tới +0,4, theo đường kính thể tích trung vị D_V50 từ 1 tới 100 µm, với hai xu hướng tuyến tính: kích thước trung vị càng lớn thì η càng ít âm. '
      'Slide không nói η thuộc hệ số nào nên ta không dùng định lượng.\n\n'
      'Thông điệp: độ dốc phổ của một hệ số kiểu tán xạ là chỉ số về kích thước của hạt.', v=3,
      ex=[E('If η were the exponent of a power law in the ratio of λ to 550 nm for a scattering-type coefficient, compare the 440-to-550 nm change for η of −1.1 (small particles) and η of +0.4 (large particles). (Hypothetical use of the range on the slide.)',
            'Nếu η là số mũ của luật lũy thừa theo tỉ số λ trên 550 nm của một hệ số kiểu tán xạ, so sánh sự thay đổi từ 550 tới 440 nm cho η bằng −1,1 (hạt nhỏ) và η bằng +0,4 (hạt lớn). (Dùng giả định khoảng giá trị trên slide.)',
            r'(0.8)^{-1.1}=1.28,\qquad (0.8)^{+0.4}=0.91',
            'For small particles the coefficient rises by 28 % towards the blue; for large ones it falls by 9 %. A blue-to-green ratio therefore points to the size of the particles.',
            'Với hạt nhỏ hệ số tăng 28 % về phía lam; với hạt lớn nó giảm 9 %. Tỉ số lam trên lục vì vậy chỉ ra kích thước của hạt.',
            chk=['close(0.8**-1.1, 1.278, 0.001)', 'close(0.8**0.4, 0.915, 0.001)'])]),
    S(70, ('IOPs versus size: profiles of γ, mean diameter and Junge exponent', 'IOP theo kích thước: mặt cắt của γ, đường kính trung bình và số mũ Junge'),
      'The title in French is "Tailles" (sizes). Vertical profiles from 0 to 200 m at three sites (UPW, DYF and MIO) of the attenuation spectral slope γ (reversed axis, 0 to 3), the mean particle diameter d_mean (3.0 to 4.5 µm) and the Junge exponent j (3 to 6), measured with an ac-9 and a HIAC counter. '
      'The caption says that the standard deviations of the hyperbolic-model adjustments, of the form\n\n' r'$$c_p(\lambda)=\alpha\,\lambda^{-\gamma}$$' '\n\n' 'are given each 10 m for UPW and each 25 m for DYF and MIO. Values are read from the graphs.',
      'Tiêu đề bằng tiếng Pháp là “Tailles” (kích thước). Các mặt cắt thẳng đứng từ 0 tới 200 m tại ba địa điểm (UPW, DYF và MIO) của độ dốc phổ suy giảm γ (trục đảo, 0 tới 3), đường kính hạt trung bình d_mean (3,0 tới 4,5 µm) và số mũ Junge j (3 tới 6), đo bằng ac-9 và máy đếm HIAC. '
      'Chú thích nói rằng độ lệch chuẩn của các phép khớp mô hình hypebol, có dạng\n\n' r'$$c_p(\lambda)=\alpha\,\lambda^{-\gamma}$$' '\n\n' 'được cho mỗi 10 m với UPW và mỗi 25 m với DYF và MIO. Các giá trị đọc từ đồ thị.', v=2,
      ex=[E('At a depth where the profiles give γ of 0.8, compute the Junge exponent j from the relation\n\n' r'$$\xi=\gamma+3$$' '\n\n' 'and check it lies in the printed range 3 to 6.',
            'Ở độ sâu mà các mặt cắt cho γ bằng 0,8, tính số mũ Junge j từ quan hệ\n\n' r'$$\xi=\gamma+3$$' '\n\n' 'và kiểm tra nó nằm trong khoảng in 3 tới 6.',
            r'j=\gamma+3=3.8',
            r'$$0.8+3=3.8$$' '\n\n' 'This is inside the range 3–6 of the slide (j is the same quantity as ξ here).',
            r'$$0.8+3=3.8$$' '\n\n' 'Giá trị này nằm trong khoảng 3–6 của slide (j là cùng đại lượng với ξ ở đây).',
            chk=['close(0.8+3, 3.8, 1e-12)']),
         E('Why is the axis of γ drawn reversed (0 at the top of the scale)?',
           'Vì sao trục của γ được vẽ đảo (0 ở đầu thang)?',
           ('So that a larger γ (more small particles) is plotted the same way as a larger Junge exponent, and the three curves can be compared directly; the slide does not explain it, this is our interpretation.',
            'Để γ lớn hơn (nhiều hạt nhỏ hơn) được vẽ cùng hướng với số mũ Junge lớn hơn và ba đường cong so sánh trực tiếp được; slide không giải thích, đây là cách hiểu của chúng ta.'),
           'Only a plausible reading.', 'Chỉ là cách hiểu hợp lý.', kind='concept')]),
    S(71, ('The backscattering ratio depends on refractive index first and size second', 'Tỉ số tán xạ ngược phụ thuộc chiết suất trước, kích thước sau'),
      'Loisel et al. (2007). Right: b_bp/b_p (0 to 0.05) against ξ (2.5 to 4.5), the slope of the Junge size distribution, with contour lines of the relative refractive index n from 1.02 to 1.20; triangles are samples with high POC/Chl and dots with low POC/Chl. '
      'For a given ξ the ratio increases with n; the high POC/Chl samples sit at higher ratios (0.015–0.035) than the low POC/Chl ones (about 0.005–0.015). '
      'Left: three panels of b_bp/b_p(650) against Chl, Chl/c_p(650) and POC/Chl, with the printed regressions (r² of 0.26 to 0.4) that are almost certainly in logarithmic form, so we do not use them quantitatively. Values are read from the graphs.\n\n'
      'Message: the backscattering ratio is mostly controlled by the composition of the particles (the refractive index), and only secondarily by their size.',
      'Loisel và cs. (2007). Phải: b_bp/b_p (0 tới 0,05) theo ξ (2,5 tới 4,5), độ dốc của phân bố kích thước Junge, với các đường đồng mức của chiết suất tương đối n từ 1,02 tới 1,20; tam giác là mẫu có POC/Chl cao và chấm là POC/Chl thấp. '
      'Với một ξ cho trước tỉ số tăng theo n; các mẫu POC/Chl cao nằm ở tỉ số cao hơn (0,015–0,035) so với mẫu POC/Chl thấp (khoảng 0,005–0,015). '
      'Trái: ba ô của b_bp/b_p(650) theo Chl, Chl/c_p(650) và POC/Chl, với các hồi quy in (r² từ 0,26 tới 0,4) gần như chắc chắn ở dạng logarit, nên ta không dùng định lượng. Các giá trị đọc từ đồ thị.\n\n'
      'Thông điệp: tỉ số tán xạ ngược chủ yếu do thành phần của hạt (chiết suất) quyết định, và chỉ thứ yếu do kích thước.', v=3,
      why=('This is the link that lets b_bp/b_p be used as an index of the nature of the particles: organic (low n) or mineral (high n).',
           'Đây là mối liên hệ cho phép dùng b_bp/b_p như chỉ số bản chất của hạt: hữu cơ (n thấp) hay khoáng (n cao).'),
      ex=[E('Take a typical ratio of 0.025 for high POC/Chl samples and 0.010 for low POC/Chl samples (mid-values read from the graph). What is the ratio of the two, and what is b_bp for b_p of 0.30 m⁻¹ in each case?',
            'Lấy tỉ số điển hình 0,025 cho mẫu POC/Chl cao và 0,010 cho mẫu POC/Chl thấp (giá trị giữa đọc từ đồ thị). Tỉ số giữa hai giá trị là bao nhiêu, và b_bp với b_p bằng 0,30 m⁻¹ trong mỗi trường hợp là bao nhiêu?',
            r'\frac{0.025}{0.010}=2.5;\qquad b_{bp}=0.0075\ \text{and}\ 0.0030\,\mathrm{m^{-1}}',
            'The ratio is 2.5. With b_p of 0.30 m⁻¹ the backscattering is\n\n' r'$$b_{bp}=0.025\times0.30=0.0075\,\mathrm{m^{-1}},\qquad 0.010\times0.30=0.0030\,\mathrm{m^{-1}}$$' '\n\n' 'The second set of values is the one that fits the oceanic waters where the refractive index is low.',
            'Tỉ số là 2,5. Với b_p bằng 0,30 m⁻¹ tán xạ ngược là\n\n' r'$$b_{bp}=0.025\times0.30=0.0075\,\mathrm{m^{-1}},\qquad 0.010\times0.30=0.0030\,\mathrm{m^{-1}}$$' '\n\n' 'Bộ giá trị thứ hai là bộ phù hợp với nước đại dương, nơi chiết suất thấp.',
            chk=['close(0.025/0.010, 2.5, 1e-12)', 'close(0.025*0.30, 0.0075, 1e-12)', 'close(0.010*0.30, 0.0030, 1e-12)']),
         E('Using slide 57 (phytoplankton backscatter more than Mie predicts) and slide 71 together, what do you expect for b_bp/b_p during a bloom compared with a sediment-resuspension event?',
           'Kết hợp slide 57 (thực vật phù du tán xạ ngược nhiều hơn Mie dự đoán) và slide 71, bạn kỳ vọng b_bp/b_p trong một đợt nở hoa so với một sự kiện tái lơ lửng trầm tích thế nào?',
           ('Lower for the bloom (organic, low refractive index, slide 71) and higher for resuspended minerals (high index); this matches slide 84, where the ratio is low in the bloom and high in the nepheloid layer.',
            'Thấp hơn cho đợt nở hoa (hữu cơ, chiết suất thấp, slide 71) và cao hơn cho khoáng tái lơ lửng (chiết suất cao); điều này khớp với slide 84, nơi tỉ số thấp trong đợt nở hoa và cao trong lớp nepheloid.'),
           'Go ahead to slide 84.', 'Xem trước slide 84.', kind='concept')]),
]
