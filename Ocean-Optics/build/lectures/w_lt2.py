# -*- coding: utf-8 -*-
"""Walkthrough LT2: IOP-AOP slides 16-24 (reflectance and the link with the IOPs)."""
from walk_lib import S, E

LECTURE = dict(
    title=('Reflectance and the link with the IOPs', 'Hệ số phản xạ và mối liên hệ với IOP'),
    intro=('Slides 16 to 24 turn the light field into the one quantity a satellite can use, the remote-sensing reflectance, and link it to the IOPs: crossing the sea surface, how it is measured, '
           'the compact formula with backscattering over absorption, the full formula with every constituent, forward and inverse models, a synthetic database and the questions of the practical session. '
           'Plan: slides 16–19 (core) in 35 minutes, slides 20–22 in 15 minutes, slides 23–24 in 10 minutes.',
           'Các slide 16 đến 24 biến trường ánh sáng thành đại lượng duy nhất mà vệ tinh dùng được, hệ số phản xạ viễn thám, và nối nó với IOP: đi qua mặt biển, cách đo, '
           'công thức gọn với tán xạ ngược trên hấp thụ, công thức đầy đủ với mọi thành phần, mô hình thuận và nghịch, một cơ sở dữ liệu tổng hợp và các câu hỏi của buổi thực hành. '
           'Kế hoạch dạy: slide 16–19 (trọng tâm) trong 35 phút, slide 20–22 trong 15 phút, slide 23–24 trong 10 phút.'),
    books='Mobley et al., Ocean Optics Web Book: remote-sensing reflectance; IOCCG Report 5 (2006); Loisel et al. (2023), Earth System Science Data 15',
)

SLIDES = [
    S(16, ('Remote-sensing reflectance and the sea surface', 'Hệ số phản xạ viễn thám và mặt biển'),
      'The reflectance ratios (upward over downward) are drawn at the left with the instruments that measure them. The remote-sensing reflectance is the water-leaving radiance divided by the downwelling irradiance, both just above the surface, in inverse steradians:\n\n'
      r'$$R_{rs}=\frac{L_w}{E_d}$$' '\n\n'
      'To go from the radiance just below the surface to the radiance just above it, multiply by the transmittance Tr of the interface, equal to one minus the Fresnel reflection divided by the square of the refractive index of water:\n\n'
      r'$$T_r=\frac{1-\rho}{n_w^{2}}\approx0.54$$' '\n\n'
      'The last line gives the reflectance rho, equal to pi times Rrs:\n\n'
      r'$$\rho=\pi R_{rs}$$' '\n\n'
      'Caution for the file: the letter rho is used for two things on this page, the Fresnel reflection coefficient inside Tr and the reflectance rho of the last line. Say which one you mean.',
      'Các tỉ số phản xạ (hướng lên trên hướng xuống) được vẽ bên trái cùng các thiết bị đo chúng. Hệ số phản xạ viễn thám là độ chói rời mặt nước chia cho độ rọi hướng xuống, cả hai ngay trên mặt nước, đơn vị nghịch đảo steradian:\n\n'
      r'$$R_{rs}=\frac{L_w}{E_d}$$' '\n\n'
      'Để đi từ độ chói ngay dưới mặt nước tới độ chói ngay trên mặt nước, nhân với độ truyền qua Tr của mặt phân cách, bằng một trừ hệ số phản xạ Fresnel chia cho bình phương chiết suất của nước:\n\n'
      r'$$T_r=\frac{1-\rho}{n_w^{2}}\approx0.54$$' '\n\n'
      'Dòng cuối cho hệ số phản xạ rho, bằng pi nhân Rrs:\n\n'
      r'$$\rho=\pi R_{rs}$$' '\n\n'
      'Lưu ý cho file: chữ rho dùng cho hai việc trên trang này, hệ số phản xạ Fresnel trong Tr và hệ số phản xạ rho ở dòng cuối. Hãy nói rõ bạn dùng cái nào.', v=3,
      eq=['rrs_def', 'rrs_surf'],
      ex=[E('For a flat sea surface at normal incidence, the Fresnel reflection is 0.0211 and the refractive index of water is 1.34. Find the transmittance Tr of the interface.',
            'Với mặt biển phẳng ở tới vuông góc, phản xạ Fresnel là 0,0211 và chiết suất của nước là 1,34. Tìm độ truyền qua Tr của mặt phân cách.',
            r'T_r=\frac{1-\rho}{n_w^{2}}=\frac{1-0.0211}{1.34^{2}}=0.545',
            r'$$1-0.0211=0.9789,\qquad 1.34^{2}=1.7956$$' '\n\n'
            'The ratio is\n\n'
            r'$$T_r=\frac{0.9789}{1.7956}=0.5452$$' '\n\n'
            'which the slide rounds to 0.54. The division by the square of the refractive index is the compression of the radiance when it passes from the dense medium into the air.',
            r'$$1-0.0211=0.9789,\qquad 1.34^{2}=1.7956$$' '\n\n'
            'Tỉ số là\n\n'
            r'$$T_r=\frac{0.9789}{1.7956}=0.5452$$' '\n\n'
            'slide làm tròn thành 0,54. Phép chia cho bình phương chiết suất là sự nén độ chói khi đi từ môi trường đặc sang không khí.',
            chk='close((1-0.0211)/1.34**2, 0.545, 0.0005)'),
         E('The upwelling radiance just below the surface is 0.0200 W m⁻² sr⁻¹ nm⁻¹ and the downwelling irradiance just above the surface is 1.50 W m⁻² nm⁻¹. Take a transmittance Tr of 0.54. Find the water-leaving radiance, Rrs and the reflectance rho, defined by\n\n'
           r'$$\rho=\pi R_{rs}$$',
           'Độ chói hướng lên ngay dưới mặt nước là 0,0200 W m⁻² sr⁻¹ nm⁻¹ và độ rọi hướng xuống ngay trên mặt nước là 1,50 W m⁻² nm⁻¹. Lấy độ truyền qua Tr là 0,54. Tìm độ chói rời mặt nước, Rrs và hệ số phản xạ rho, xác định bởi\n\n'
           r'$$\rho=\pi R_{rs}$$',
           r'\begin{aligned}L_w&=0.54\times0.0200=0.0108\,\mathrm{W\,m^{-2}\,sr^{-1}\,nm^{-1}}\\ R_{rs}&=\frac{0.0108}{1.50}=0.0072\,\mathrm{sr^{-1}}\\ \rho&=\pi R_{rs}=0.0226\end{aligned}',
           'We apply the definitions one after the other:\n\n'
           r'$$\begin{aligned}L_w&=T_r L_u=0.54\times0.0200=0.01080\,\mathrm{W\,m^{-2}\,sr^{-1}\,nm^{-1}}\\ R_{rs}&=\frac{L_w}{E_d}=\frac{0.01080}{1.50}=0.00720\,\mathrm{sr^{-1}}\\ \rho&=\pi R_{rs}=\pi\times0.0072=0.02262\end{aligned}$$',
           'Áp dụng lần lượt các định nghĩa:\n\n'
           r'$$\begin{aligned}L_w&=T_r L_u=0.54\times0.0200=0.01080\,\mathrm{W\,m^{-2}\,sr^{-1}\,nm^{-1}}\\ R_{rs}&=\frac{L_w}{E_d}=\frac{0.01080}{1.50}=0.00720\,\mathrm{sr^{-1}}\\ \rho&=\pi R_{rs}=\pi\times0.0072=0.02262\end{aligned}$$',
           chk=['close(0.54*0.0200, 0.0108, 1e-9)', 'close(0.0108/1.50, 0.0072, 1e-9)', 'close(pi*0.0072, 0.0226, 0.0001)'])]),
    S(17, ('Measuring the reflectance: above and in the water', 'Đo hệ số phản xạ: trên mặt nước và trong nước'),
      'Two ways to measure. Above water, with a field spectroradiometer pointed at the surface at 45 degrees from the vertical and 135 degrees from the Sun azimuth, the main issue is to remove the reflection of the sky; '
      'each measurement takes three spectra (plaque, sea and sky) and is repeated three times. In water, with a profiler or a float, the main issue is to reach the measurement just below the surface and to avoid the shadow of the instrument and the ship.',
      'Có hai cách đo. Trên mặt nước, với máy đo phổ cầm tay hướng vào mặt biển ở 45 độ so với phương thẳng đứng và 135 độ so với phương vị Mặt Trời, vấn đề chính là loại bỏ phản xạ của bầu trời; '
      'mỗi phép đo lấy ba phổ (tấm xám, biển và bầu trời) và được lặp lại ba lần. Trong nước, với đầu dò mặt cắt hoặc phao, vấn đề chính là tới được phép đo ngay dưới mặt nước và tránh bóng của thiết bị và của tàu.', v=2,
      ex=[E('Give the main difficulty of each of the two methods of measuring the reflectance.',
            'Nêu khó khăn chính của mỗi trong hai phương pháp đo hệ số phản xạ.',
            ('Above water: removing the reflected sky light. In water: measuring just below the surface and the shadow of the instrument or the ship.',
             'Trên mặt nước: loại bỏ ánh sáng bầu trời phản xạ. Trong nước: đo ngay dưới mặt nước và bóng của thiết bị hoặc tàu.'),
            'These are the two sentences written above the two photographs.',
            'Đây là hai câu viết phía trên hai ảnh.')]),
    S(18, ('The compact formula: backscattering over absorption', 'Công thức gọn: tán xạ ngược trên hấp thụ'),
      'The surface reflectance depends on the backscattering and on the absorption of the optically active compounds. In the compact form the reflectance equals a factor G times the ratio of the backscattering to the absorption:\n\n'
      r'$$R_{rs}=G\,\frac{b_b}{a},\qquad G=0.54\,\frac{f}{Q}$$' '\n\n'
      'where f/Q depends on the illumination. The plot gives six Rrs spectra, labelled a to f, with a, b, c and e from Case 2 waters and d and f from Case 1 waters. '
      'The red frame ends with the key sentence: the marine reflectance is the input parameter for ocean colour remote sensing.\n\n'
      'Warn the class: the compact form with bb over a is only a first approximation; page 19 uses bb over the sum of a and bb:\n\n'
      r'$$\frac{b_b}{a+b_b}$$',
      'Hệ số phản xạ bề mặt phụ thuộc tán xạ ngược và hấp thụ của các hợp chất hoạt động quang học. Ở dạng gọn, hệ số phản xạ bằng thừa số G nhân với tỉ số tán xạ ngược trên hấp thụ:\n\n'
      r'$$R_{rs}=G\,\frac{b_b}{a},\qquad G=0.54\,\frac{f}{Q}$$' '\n\n'
      'trong đó f/Q phụ thuộc chiếu sáng. Đồ thị cho sáu phổ Rrs, ký hiệu a đến f, với a, b, c và e là nước Case 2 và d và f là nước Case 1. '
      'Khung đỏ kết thúc bằng câu then chốt: hệ số phản xạ biển là thông số đầu vào của viễn thám màu đại dương.\n\n'
      'Cảnh báo lớp: dạng gọn với bb trên a chỉ là xấp xỉ bậc nhất; trang 19 dùng bb trên tổng của a và bb:\n\n'
      r'$$\frac{b_b}{a+b_b}$$', v=3,
      eq=['rrs_g'],
      ex=[E('Take\n\n'
            r'$$\frac{f}{Q}=0.10,\qquad b_b=0.004\,\mathrm{m^{-1}},\qquad a=0.06\,\mathrm{m^{-1}}$$' '\n\n'
            'Find Rrs with the compact formula and say by how much the form\n\n'
            r'$$\frac{b_b}{a+b_b}$$' '\n\n'
            'would change the ratio.',
            'Lấy\n\n'
            r'$$\frac{f}{Q}=0.10,\qquad b_b=0.004\,\mathrm{m^{-1}},\qquad a=0.06\,\mathrm{m^{-1}}$$' '\n\n'
            'Tìm Rrs bằng công thức gọn và cho biết dạng\n\n'
            r'$$\frac{b_b}{a+b_b}$$' '\n\n'
            'làm đổi tỉ số bao nhiêu.',
            r'\begin{aligned}R_{rs}&=0.54\times0.10\times\frac{0.004}{0.06}=0.0036\,\mathrm{sr^{-1}}\\ \frac{b_b/a}{b_b/(a+b_b)}&=\frac{a+b_b}{a}=1.067\end{aligned}',
            'The ratio of the backscattering to the absorption is\n\n'
            r'$$\frac{b_b}{a}=\frac{0.004}{0.06}=0.0667$$' '\n\n'
            'Times 0.054 this gives\n\n'
            r'$$R_{rs}=0.054\times0.0667=0.0036\,\mathrm{sr^{-1}}$$' '\n\n'
            'The ratio of the two forms of the fraction is\n\n'
            r'$$\frac{a+b_b}{a}=\frac{0.064}{0.06}=1.067$$' '\n\n'
            'so the compact form is 6.7 percent higher.',
            'Tỉ số của tán xạ ngược trên hấp thụ là\n\n'
            r'$$\frac{b_b}{a}=\frac{0.004}{0.06}=0.0667$$' '\n\n'
            'Nhân với 0,054 được\n\n'
            r'$$R_{rs}=0.054\times0.0667=0.0036\,\mathrm{sr^{-1}}$$' '\n\n'
            'Tỉ số giữa hai dạng của phân số là\n\n'
            r'$$\frac{a+b_b}{a}=\frac{0.064}{0.06}=1.067$$' '\n\n'
            'nên dạng gọn cao hơn 6,7 phần trăm.',
            chk=['close(0.54*0.10*0.004/0.06, 0.0036, 1e-6)', 'close((0.06+0.004)/0.06, 1.0667, 0.0001)']),
         E('Why are the Case 2 spectra a, b, c, e higher than the Case 1 spectra d and f on the plot?',
           'Vì sao các phổ Case 2 a, b, c, e cao hơn các phổ Case 1 d và f trên đồ thị?',
           ('Sediments and dissolved matter add backscattering (and some absorption); the clear Case 1 water has little backscattering relative to its absorption.',
            'Trầm tích và chất hòa tan thêm tán xạ ngược (và một ít hấp thụ); nước Case 1 trong có ít tán xạ ngược so với hấp thụ.'),
           'Rrs is proportional to the ratio\n\n'
           r'$$\frac{b_b}{a}$$' '\n\n'
           'and more particles raise bb faster than a.',
           'Rrs tỉ lệ với tỉ số\n\n'
           r'$$\frac{b_b}{a}$$' '\n\n'
           'và nhiều hạt làm bb tăng nhanh hơn a.')]),
    S(19, ('The full formula with every constituent', 'Công thức đầy đủ với mọi thành phần'),
      'The reflectance is a factor f prime over Q, between 0.085 and 0.1, times the sum of the backscattering of water and particles, divided by the sum of the same backscattering plus the absorption of water, phytoplankton, non-algal particles and dissolved matter:\n\n'
      r'$$R_{rs}=\frac{f^{\prime}}{Q}\,\frac{b_{b,w}+b_{b,p}}{\left(b_{b,w}+b_{b,p}\right)+\left(a_w+a_{ph}+a_{np}+a_{ds}\right)}$$' '\n\n'
      'The braces tell which terms belong to scattering and which to absorption. At left, the spectra a to f give the typical shapes; the right plot shows the absorption spectra of water, phytoplankton, non-algal particles and CDOM.\n\n'
      'Note for the file: other parts of the course use other constants (0.54 f/Q on page 18; a different product in the practical workbook); they are different conventions, so do not mix them.',
      'Hệ số phản xạ bằng thừa số f phẩy trên Q, từ 0,085 đến 0,1, nhân với tổng tán xạ ngược của nước và hạt, chia cho tổng cùng tán xạ ngược đó cộng hấp thụ của nước, thực vật phù du, hạt phi tảo và chất hòa tan:\n\n'
      r'$$R_{rs}=\frac{f^{\prime}}{Q}\,\frac{b_{b,w}+b_{b,p}}{\left(b_{b,w}+b_{b,p}\right)+\left(a_w+a_{ph}+a_{np}+a_{ds}\right)}$$' '\n\n'
      'Các ngoặc cho biết số hạng nào thuộc tán xạ và số hạng nào thuộc hấp thụ. Bên trái, các phổ a đến f cho biết các dạng điển hình; đồ thị bên phải là phổ hấp thụ của nước, thực vật phù du, hạt phi tảo và CDOM.\n\n'
      'Ghi chú cho file: các phần khác của môn học dùng hằng số khác (0,54 f/Q ở trang 18; một tích khác trong bảng tính thực hành); đó là các quy ước khác nhau, đừng trộn chúng.', v=3,
      why=('This formula is the starting point of every semi-analytical algorithm of the next lecture.',
           'Công thức này là điểm xuất phát của mọi thuật toán bán giải tích ở bài sau.'),
      eq=['rrs_full'],
      ex=[E('Take\n\n'
            r'$$\begin{aligned}\frac{f^{\prime}}{Q}&=0.09,&b_{b,w}&=0.0010,&b_{b,p}&=0.0030,\\ a_w&=0.0145,&a_{ph}&=0.020,&a_{np}&=0.005,\\ a_{ds}&=0.010\end{aligned}$$' '\n\n'
            '(all coefficients in m⁻¹). Find Rrs.',
            'Lấy\n\n'
            r'$$\begin{aligned}\frac{f^{\prime}}{Q}&=0.09,&b_{b,w}&=0.0010,&b_{b,p}&=0.0030,\\ a_w&=0.0145,&a_{ph}&=0.020,&a_{np}&=0.005,\\ a_{ds}&=0.010\end{aligned}$$' '\n\n'
            '(các hệ số đều theo m⁻¹). Tìm Rrs.',
            r'R_{rs}=0.09\times\frac{0.0040}{0.0040+0.0495}=0.0067\,\mathrm{sr^{-1}}',
            'The backscattering sum is\n\n'
            r'$$b_{b,w}+b_{b,p}=0.0010+0.0030=0.0040$$' '\n\n'
            'The absorption sum is\n\n'
            r'$$a_w+a_{ph}+a_{np}+a_{ds}=0.0145+0.020+0.005+0.010=0.0495$$' '\n\n'
            'The denominator is\n\n'
            r'$$0.0040+0.0495=0.0535$$' '\n\n'
            'and therefore\n\n'
            r'$$R_{rs}=0.09\times\frac{0.0040}{0.0535}=0.00673\,\mathrm{sr^{-1}}$$',
            'Tổng tán xạ ngược là\n\n'
            r'$$b_{b,w}+b_{b,p}=0.0010+0.0030=0.0040$$' '\n\n'
            'Tổng hấp thụ là\n\n'
            r'$$a_w+a_{ph}+a_{np}+a_{ds}=0.0145+0.020+0.005+0.010=0.0495$$' '\n\n'
            'Mẫu số là\n\n'
            r'$$0.0040+0.0495=0.0535$$' '\n\n'
            'và do đó\n\n'
            r'$$R_{rs}=0.09\times\frac{0.0040}{0.0535}=0.00673\,\mathrm{sr^{-1}}$$',
            chk='close(0.09*(0.0010+0.0030)/((0.0010+0.0030)+(0.0145+0.020+0.005+0.010)), 0.00673, 0.00001)'),
         E('In the previous exercise the particulate backscattering is doubled from 0.0030 to 0.0060 with the absorption unchanged. By what factor does Rrs change?',
           'Trong bài trước, tán xạ ngược của hạt tăng gấp đôi từ 0,0030 lên 0,0060 với hấp thụ không đổi. Rrs đổi bao nhiêu lần?',
           r'\frac{R_{rs,2}}{R_{rs,1}}=\frac{0.0070/0.0565}{0.0040/0.0535}=1.66',
           'The new numerator is\n\n'
            r'$$0.0010+0.0060=0.0070$$' '\n\n'
            'and the new denominator is\n\n'
            r'$$0.0070+0.0495=0.0565$$' '\n\n'
            'The ratio of the two fractions is\n\n'
            r'$$\frac{0.0070/0.0565}{0.0040/0.0535}=\frac{0.12389}{0.07477}=1.657$$' '\n\n'
            'Doubling the particles raises the reflectance by 66 percent, not 100 percent, because bb also appears in the denominator.',
           'Tử số mới là\n\n'
            r'$$0.0010+0.0060=0.0070$$' '\n\n'
            'và mẫu số mới là\n\n'
            r'$$0.0070+0.0495=0.0565$$' '\n\n'
            'Tỉ số của hai phân số là\n\n'
            r'$$\frac{0.0070/0.0565}{0.0040/0.0535}=\frac{0.12389}{0.07477}=1.657$$' '\n\n'
            'Hạt tăng gấp đôi làm hệ số phản xạ tăng 66 phần trăm chứ không phải 100 phần trăm, vì bb cũng có mặt ở mẫu số.',
           chk='close((0.0070/0.0565)/(0.0040/0.0535), 1.657, 0.001)')]),
    S(20, ('Forward and inverse models', 'Mô hình thuận và mô hình nghịch'),
      'A triangle with three corners: the in-water constituents (phytoplankton, detritus, CDOM, sediment), the inherent optical properties (absorption and backscattering) and the apparent optical properties, which is the ocean colour, the radiance reflectance. '
      'Forward models go from the constituents to the IOPs and from the IOPs to the reflectance; the inverse models go the opposite way, from the reflectance back to the IOPs and the constituents. '
      'The satellite gives the reflectance; everything else has to be obtained by inversion.',
      'Một tam giác có ba đỉnh: các thành phần trong nước (thực vật phù du, mảnh vụn, CDOM, trầm tích), các tính chất quang học nội tại (hấp thụ và tán xạ ngược) và các tính chất quang học biểu kiến, tức màu đại dương, hệ số phản xạ. '
      'Mô hình thuận đi từ các thành phần tới IOP và từ IOP tới hệ số phản xạ; mô hình nghịch đi theo chiều ngược lại, từ hệ số phản xạ về IOP và các thành phần. '
      'Vệ tinh cho hệ số phản xạ; mọi thứ khác phải lấy bằng phép nghịch.', v=3,
      ex=[E('Which direction of the triangle is used to simulate a spectrum, and which to retrieve chlorophyll from a satellite image?',
            'Chiều nào của tam giác dùng để mô phỏng một phổ, chiều nào dùng để tìm chlorophyll từ ảnh vệ tinh?',
            ('Simulation: forward (constituents to IOPs to reflectance). Retrieval: inverse (reflectance to IOPs to constituents).',
             'Mô phỏng: thuận (thành phần tới IOP tới hệ số phản xạ). Tìm kiếm: nghịch (hệ số phản xạ tới IOP tới thành phần).'),
            'The forward direction is the one that follows the physics of the grand scheme; the inverse is an estimation problem and can have several solutions.',
            'Chiều thuận theo vật lý của sơ đồ tổng thể; chiều nghịch là bài toán ước lượng và có thể có nhiều nghiệm.')]),
    S(21, ('A synthetic optical database', 'Cơ sở dữ liệu quang học tổng hợp'),
      'The slide cites the synthetic optical database of Loisel, Jorge, Reynolds and Stramski, published in Earth System Science Data in 2023, and the data set that goes with it. '
      'On the left three panels (a, b, c) show the downwelling irradiance as a function of wavelength and depth for three water types, with a black line that marks a characteristic depth (we read it as the euphotic depth). '
      'On the right is the table of the symbols, variables and units of the database; among them the euphotic depth, where the photosynthetically available radiation falls to 1 percent, and the first optical depth, where the irradiance falls to 36.8 percent of its surface value.',
      'Slide dẫn cơ sở dữ liệu quang học tổng hợp của Loisel, Jorge, Reynolds và Stramski, công bố trên Earth System Science Data năm 2023, và bộ dữ liệu đi kèm. '
      'Bên trái ba ô (a, b, c) cho thấy độ rọi hướng xuống theo bước sóng và độ sâu cho ba loại nước, với một đường đen đánh dấu một độ sâu đặc trưng (chúng tôi đọc nó là độ sâu quang hợp). '
      'Bên phải là bảng ký hiệu, biến và đơn vị của cơ sở dữ liệu; trong đó có độ sâu quang hợp, nơi bức xạ hữu dụng cho quang hợp giảm còn 1 phần trăm, và độ sâu quang học thứ nhất, nơi độ rọi giảm còn 36,8 phần trăm giá trị mặt nước.', v=2,
      ex=[E('For a diffuse attenuation coefficient of the PAR of 0.060 m⁻¹, find the euphotic depth (1 percent) and the first optical depth (36.8 percent).',
            'Với hệ số suy giảm khuếch tán của PAR là 0,060 m⁻¹, tìm độ sâu quang hợp (1 phần trăm) và độ sâu quang học thứ nhất (36,8 phần trăm).',
            r'Z_{eu}=\frac{\ln100}{0.060}=76.8\,\mathrm{m},\qquad z_1=\frac{1}{0.060}=16.7\,\mathrm{m}',
            'The euphotic depth is where the irradiance has fallen to 1 percent:\n\n'
            r'$$e^{-Kz}=0.01,\qquad z=\frac{\ln100}{K}=\frac{4.605}{0.060}=76.8\,\mathrm{m}$$' '\n\n'
            'The first optical depth is where the exponent equals one:\n\n'
            r'$$Kz=1,\qquad z=\frac{1}{0.060}=16.7\,\mathrm{m}$$',
            'Độ sâu quang hợp là nơi độ rọi đã giảm còn 1 phần trăm:\n\n'
            r'$$e^{-Kz}=0.01,\qquad z=\frac{\ln100}{K}=\frac{4.605}{0.060}=76.8\,\mathrm{m}$$' '\n\n'
            'Độ sâu quang học thứ nhất là nơi số mũ bằng một:\n\n'
            r'$$Kz=1,\qquad z=\frac{1}{0.060}=16.7\,\mathrm{m}$$',
            chk=['close(log(100)/0.060, 76.75, 0.05)', 'close(1/0.060, 16.67, 0.01)'])]),
    S(22, ('Chlorophyll and Kd from reflectance ratios', 'Chlorophyll và Kd từ các tỉ số hệ số phản xạ'),
      'Two scatter plots from the synthetic database. Left: chlorophyll as a function of the maximum band ratio (MBR) on logarithmic axes, with the points of three groups of synthetic data and the black curve of O’Reilly and Werdell (2019). '
      'Right: Kd(490) as a function of the ratio of the reflectance at 490 nm to that at 555 nm, with the empirical curves of Mueller, Werdell and others. The points follow the curves, which shows that the synthetic data are realistic and that band ratios carry the information.',
      'Hai biểu đồ phân tán từ cơ sở dữ liệu tổng hợp. Bên trái: chlorophyll theo tỉ số băng cực đại (MBR) trên các trục logarit, với điểm của ba nhóm dữ liệu tổng hợp và đường cong đen của O’Reilly và Werdell (2019). '
      'Bên phải: Kd(490) theo tỉ số hệ số phản xạ ở 490 nm trên 555 nm, với các đường kinh nghiệm của Mueller, Werdell và những người khác. Các điểm bám theo đường cong, cho thấy dữ liệu tổng hợp thực tế và các tỉ số băng mang thông tin.', v=3,
      eq=['kd490'],
      ex=[E('Use the SeaWiFS relation\n\n'
            r'$$K_d(490)=0.016+0.1565\times\left(\frac{L_{nw}(490)}{L_{nw}(555)}\right)^{-1.540}$$' '\n\n'
            'for a ratio of 1.5.',
            'Dùng quan hệ SeaWiFS\n\n'
            r'$$K_d(490)=0.016+0.1565\times\left(\frac{L_{nw}(490)}{L_{nw}(555)}\right)^{-1.540}$$' '\n\n'
            'cho tỉ số 1,5.',
            r'K_d(490)=0.016+0.1565\times1.5^{-1.540}=0.100\,\mathrm{m^{-1}}',
            r'$$1.5^{-1.540}=\exp(-1.540\times\ln1.5)=\exp(-0.6244)=0.5355$$' '\n\n'
            'Times 0.1565 this is 0.0838, and adding 0.016 gives\n\n'
            r'$$K_d(490)=0.016+0.0838=0.0998\,\mathrm{m^{-1}}$$',
            r'$$1.5^{-1.540}=\exp(-1.540\times\ln1.5)=\exp(-0.6244)=0.5355$$' '\n\n'
            'Nhân 0,1565 được 0,0838, cộng 0,016 được\n\n'
            r'$$K_d(490)=0.016+0.0838=0.0998\,\mathrm{m^{-1}}$$',
            chk='close(0.016+0.1565*1.5**-1.540, 0.0998, 0.0001)')]),
    S(23, ('Introduction of the practical session', 'Giới thiệu buổi thực hành'),
      'The practical session uses an Excel model named MORS-OCMODEL, made by Kevin Ruddick of the MUMM institute within the HYPERTEACH project. The screenshot shows the input sliders for the constituents, the absorption and backscattering plots, '
      'and the reflectance plot where the curves of four samples can be saved and compared. The model puts into practice the formulas of this lecture: constituents to IOPs to reflectance.\n\n'
      'The solutions of the practical are not published on this site; use this page only to see how the formulas of slides 16 to 19 are used.',
      'Buổi thực hành dùng một mô hình Excel tên MORS-OCMODEL, do Kevin Ruddick của viện MUMM làm trong dự án HYPERTEACH. Ảnh chụp cho thấy các thanh trượt đầu vào cho các thành phần, đồ thị hấp thụ và tán xạ ngược, '
      'và đồ thị hệ số phản xạ nơi đường cong của bốn mẫu có thể được lưu và so sánh. Mô hình đưa vào thực hành các công thức của bài này: thành phần tới IOP tới hệ số phản xạ.\n\n'
      'Lời giải của buổi thực hành không đăng trên trang này; chỉ dùng trang này để thấy các công thức ở slide 16 đến 19 được dùng thế nào.', v=2),
    S(24, ('Questions of the practical session', 'Các câu hỏi của buổi thực hành'),
      'Four questions: how increasing non-algal particles (to 1, 10 and 100 g m⁻³) changes absorption, backscattering and reflectance; for low NAP and CDOM how an increase of chlorophyll moves the wavelength of the maximum reflectance and how a human eye would see it; '
      'which combination of chlorophyll, NAP and CDOM reproduces a low-reflectance blue curve; and which reproduces a medium-reflectance green curve.\n\n'
      'Hints that follow from the formulas, not answers: particles raise backscattering strongly and absorption little, so the reflectance rises; chlorophyll absorbs in the blue, so the maximum moves toward green; a blue spectrum needs little of everything, a green one more chlorophyll or particles.',
      'Bốn câu hỏi: nồng độ hạt phi tảo tăng (lên 1, 10 và 100 g m⁻³) làm đổi hấp thụ, tán xạ ngược và hệ số phản xạ thế nào; với NAP và CDOM thấp, chlorophyll tăng làm dịch bước sóng cực đại của hệ số phản xạ ra sao và mắt người thấy nó thế nào; '
      'tổ hợp chlorophyll, NAP và CDOM nào tái tạo đường cong xanh lam hệ số phản xạ thấp; và tổ hợp nào tái tạo đường cong xanh lục hệ số phản xạ trung bình.\n\n'
      'Các gợi ý suy ra từ công thức, không phải đáp án: hạt làm tán xạ ngược tăng mạnh và hấp thụ tăng ít nên hệ số phản xạ tăng; chlorophyll hấp thụ ở vùng lam nên cực đại dịch về phía lục; phổ xanh lam cần ít mọi thứ, phổ xanh lục cần nhiều chlorophyll hoặc hạt hơn.', v=2,
      ex=[E('Using the full formula of page 19, explain in two sentences why adding mineral particles raises the reflectance although it also raises the absorption.',
            'Dùng công thức đầy đủ ở trang 19, giải thích trong hai câu vì sao thêm hạt khoáng làm tăng hệ số phản xạ dù nó cũng làm tăng hấp thụ.',
            ('Mineral particles add a lot of backscattering (numerator and denominator) and only a little absorption in the green and red; the ratio of backscattering to the total rises.',
             'Hạt khoáng thêm nhiều tán xạ ngược (ở tử số và mẫu số) và chỉ thêm ít hấp thụ ở vùng lục và đỏ; tỉ số tán xạ ngược trên tổng tăng.'),
            'See exercise 2 of slide 19: raising bb,p by a factor 2 raised Rrs by a factor 1.66 at constant absorption.',
            'Xem bài tập 2 ở slide 19: tăng bb,p gấp 2 làm Rrs tăng 1,66 lần ở hấp thụ không đổi.')]),
]
