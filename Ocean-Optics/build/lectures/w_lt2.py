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
      'The reflectance ratios (upward over downward) are drawn at the left with the instruments that measure them. The remote-sensing reflectance is the water-leaving radiance divided by the downwelling irradiance, both just above the surface, in inverse steradians. '
      'To go from the radiance just below the surface to the radiance just above it, multiply by the transmittance Tr of the interface, equal to one minus the Fresnel reflection divided by the square of the refractive index of water: 0.54. '
      'The last line gives rho equal to pi times Rrs.\n\n'
      'Caution for the file: the letter rho is used for two things on this page, the Fresnel reflection coefficient inside Tr and the reflectance rho = π Rrs of the last line. Say which one you mean.',
      'Các tỉ số phản xạ (hướng lên trên hướng xuống) được vẽ bên trái cùng các thiết bị đo chúng. Hệ số phản xạ viễn thám là độ chói rời mặt nước chia cho độ rọi hướng xuống, cả hai ngay trên mặt nước, đơn vị nghịch đảo steradian. '
      'Để đi từ độ chói ngay dưới mặt nước tới độ chói ngay trên mặt nước, nhân với độ truyền qua Tr của mặt phân cách, bằng một trừ hệ số phản xạ Fresnel chia cho bình phương chiết suất của nước: 0,54. '
      'Dòng cuối cho rho bằng pi nhân Rrs.\n\n'
      'Lưu ý cho file: chữ rho dùng cho hai việc trên trang này, hệ số phản xạ Fresnel trong Tr và hệ số phản xạ rho = π Rrs ở dòng cuối. Hãy nói rõ bạn dùng cái nào.', v=3,
      eq=['rrs_def', 'rrs_surf'],
      ex=[E('For a flat sea surface at normal incidence, the Fresnel reflection is 0.0211 and the refractive index of water is 1.34. Find the transmittance Tr of the interface.',
            'Với mặt biển phẳng ở tới vuông góc, phản xạ Fresnel là 0,0211 và chiết suất của nước là 1,34. Tìm độ truyền qua Tr của mặt phân cách.',
            r'T_r=\frac{1-\rho}{n_w^{2}}=\frac{1-0.0211}{1.34^{2}}=0.545',
            '1 − 0.0211 = 0.9789 and 1.34² = 1.7956; the ratio is 0.5452, which the slide rounds to 0.54. The division by n² is the compression of the radiance when it passes from the dense medium into the air.',
            '1 − 0,0211 = 0,9789 và 1,34² = 1,7956; tỉ số là 0,5452, slide làm tròn thành 0,54. Phép chia cho n² là sự nén độ chói khi đi từ môi trường đặc sang không khí.',
            chk='close((1-0.0211)/1.34**2, 0.545, 0.0005)'),
         E('The upwelling radiance just below the surface is 0.0200 W m⁻² sr⁻¹ nm⁻¹ and the downwelling irradiance just above the surface is 1.50 W m⁻² nm⁻¹. Take Tr = 0.54. Find the water-leaving radiance, Rrs and rho = π Rrs.',
           'Độ chói hướng lên ngay dưới mặt nước là 0,0200 W m⁻² sr⁻¹ nm⁻¹ và độ rọi hướng xuống ngay trên mặt nước là 1,50 W m⁻² nm⁻¹. Lấy Tr = 0,54. Tìm độ chói rời mặt nước, Rrs và rho = π Rrs.',
           r'L_w=0.54\times0.0200=0.0108,\qquad R_{rs}=\frac{0.0108}{1.50}=0.0072\ \text{sr}^{-1},\qquad \rho=\pi R_{rs}=0.0226',
           'Lw = Tr × Lu = 0.54 × 0.0200 = 0.01080. Rrs = Lw / Ed = 0.01080 / 1.50 = 0.00720 sr⁻¹. Then π × 0.0072 = 0.02262.',
           'Lw = Tr × Lu = 0,54 × 0,0200 = 0,01080. Rrs = Lw / Ed = 0,01080 / 1,50 = 0,00720 sr⁻¹. Rồi π × 0,0072 = 0,02262.',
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
      'The surface reflectance depends on the backscattering and on the absorption of the optically active compounds. In the compact form the reflectance equals a factor G times the ratio of the backscattering to the absorption, '
      'with G = 0.54 f/Q, where f/Q depends on the illumination. The plot gives six Rrs spectra, labelled a to f, with a, b, c and e from Case 2 waters and d and f from Case 1 waters. '
      'The red frame ends with the key sentence: the marine reflectance is the input parameter for ocean colour remote sensing.\n\n'
      'Warn the class: the compact form with bb over a is only a first approximation; page 19 uses bb over the sum of a and bb.',
      'Hệ số phản xạ bề mặt phụ thuộc tán xạ ngược và hấp thụ của các hợp chất hoạt động quang học. Ở dạng gọn, hệ số phản xạ bằng thừa số G nhân với tỉ số tán xạ ngược trên hấp thụ, '
      'với G = 0,54 f/Q, trong đó f/Q phụ thuộc chiếu sáng. Đồ thị cho sáu phổ Rrs, ký hiệu a đến f, với a, b, c và e là nước Case 2 và d và f là nước Case 1. '
      'Khung đỏ kết thúc bằng câu then chốt: hệ số phản xạ biển là thông số đầu vào của viễn thám màu đại dương.\n\n'
      'Cảnh báo lớp: dạng gọn với bb trên a chỉ là xấp xỉ bậc nhất; trang 19 dùng bb trên tổng của a và bb.', v=3,
      eq=['rrs_g'],
      ex=[E('Take f/Q = 0.10, bb = 0.004 m⁻¹ and a = 0.06 m⁻¹. Find Rrs with the compact formula and say by how much the form bb/(a + bb) would change the ratio.',
            'Lấy f/Q = 0,10, bb = 0,004 m⁻¹ và a = 0,06 m⁻¹. Tìm Rrs bằng công thức gọn và cho biết dạng bb/(a + bb) làm đổi tỉ số bao nhiêu.',
            r'R_{rs}=0.54\times0.10\times\frac{0.004}{0.06}=0.0036\ \text{sr}^{-1},\qquad\frac{b_b/a}{b_b/(a+b_b)}=\frac{a+b_b}{a}=1.067',
            'bb / a = 0.004 / 0.06 = 0.0667; times 0.054 gives 0.0036 sr⁻¹. The ratio of the two forms of the fraction is (a + bb) / a = 0.064 / 0.06 = 1.067: the compact form is 6.7 percent higher.',
            'bb / a = 0,004 / 0,06 = 0,0667; nhân với 0,054 được 0,0036 sr⁻¹. Tỉ số giữa hai dạng của phân số là (a + bb) / a = 0,064 / 0,06 = 1,067: dạng gọn cao hơn 6,7 phần trăm.',
            chk=['close(0.54*0.10*0.004/0.06, 0.0036, 1e-6)', 'close((0.06+0.004)/0.06, 1.0667, 0.0001)']),
         E('Why are the Case 2 spectra a, b, c, e higher than the Case 1 spectra d and f on the plot?',
           'Vì sao các phổ Case 2 a, b, c, e cao hơn các phổ Case 1 d và f trên đồ thị?',
           ('Sediments and dissolved matter add backscattering (and some absorption); the clear Case 1 water has little backscattering relative to its absorption.',
            'Trầm tích và chất hòa tan thêm tán xạ ngược (và một ít hấp thụ); nước Case 1 trong có ít tán xạ ngược so với hấp thụ.'),
           'Rrs is proportional to bb / a: more particles raise bb faster than a.',
           'Rrs tỉ lệ với bb / a: nhiều hạt làm bb tăng nhanh hơn a.')]),
    S(19, ('The full formula with every constituent', 'Công thức đầy đủ với mọi thành phần'),
      'The reflectance is a factor f prime over Q, between 0.085 and 0.1, times the sum of the backscattering of water and particles, divided by the sum of the same backscattering plus the absorption of water, phytoplankton, non-algal particles and dissolved matter. '
      'The braces tell which terms belong to scattering and which to absorption. At left, the spectra a to f give the typical shapes; the right plot shows the absorption spectra of water, phytoplankton, non-algal particles and CDOM.\n\n'
      'Note for the file: other parts of the course use other constants (0.54 f/Q on page 18; a different product in the practical workbook); they are different conventions, so do not mix them.',
      'Hệ số phản xạ bằng thừa số f phẩy trên Q, từ 0,085 đến 0,1, nhân với tổng tán xạ ngược của nước và hạt, chia cho tổng cùng tán xạ ngược đó cộng hấp thụ của nước, thực vật phù du, hạt phi tảo và chất hòa tan. '
      'Các ngoặc cho biết số hạng nào thuộc tán xạ và số hạng nào thuộc hấp thụ. Bên trái, các phổ a đến f cho biết các dạng điển hình; đồ thị bên phải là phổ hấp thụ của nước, thực vật phù du, hạt phi tảo và CDOM.\n\n'
      'Ghi chú cho file: các phần khác của môn học dùng hằng số khác (0,54 f/Q ở trang 18; một tích khác trong bảng tính thực hành); đó là các quy ước khác nhau, đừng trộn chúng.', v=3,
      why=('This formula is the starting point of every semi-analytical algorithm of the next lecture.',
           'Công thức này là điểm xuất phát của mọi thuật toán bán giải tích ở bài sau.'),
      eq=['rrs_full'],
      ex=[E('Take f′/Q = 0.09, bb,w = 0.0010, bb,p = 0.0030, aw = 0.0145, aph = 0.020, anp = 0.005 and ads = 0.010 (all in m⁻¹). Find Rrs.',
            'Lấy f′/Q = 0,09, bb,w = 0,0010, bb,p = 0,0030, aw = 0,0145, aph = 0,020, anp = 0,005 và ads = 0,010 (đều theo m⁻¹). Tìm Rrs.',
            r'R_{rs}=0.09\times\frac{0.0040}{0.0040+0.0495}=0.0067\ \text{sr}^{-1}',
            'The backscattering sum is 0.0010 + 0.0030 = 0.0040. The absorption sum is 0.0145 + 0.020 + 0.005 + 0.010 = 0.0495. The denominator is 0.0040 + 0.0495 = 0.0535. 0.09 × 0.0040 / 0.0535 = 0.00673 sr⁻¹.',
            'Tổng tán xạ ngược là 0,0010 + 0,0030 = 0,0040. Tổng hấp thụ là 0,0145 + 0,020 + 0,005 + 0,010 = 0,0495. Mẫu số là 0,0040 + 0,0495 = 0,0535. 0,09 × 0,0040 / 0,0535 = 0,00673 sr⁻¹.',
            chk='close(0.09*(0.0010+0.0030)/((0.0010+0.0030)+(0.0145+0.020+0.005+0.010)), 0.00673, 0.00001)'),
         E('In the previous exercise the particulate backscattering is doubled from 0.0030 to 0.0060 with the absorption unchanged. By what factor does Rrs change?',
           'Trong bài trước, tán xạ ngược của hạt tăng gấp đôi từ 0,0030 lên 0,0060 với hấp thụ không đổi. Rrs đổi bao nhiêu lần?',
           r'\frac{R_{rs,2}}{R_{rs,1}}=\frac{0.0070/0.0565}{0.0040/0.0535}=1.66',
           'New numerator 0.0010 + 0.0060 = 0.0070; new denominator 0.0070 + 0.0495 = 0.0565. Ratio of the fractions: (0.0070 / 0.0565) / (0.0040 / 0.0535) = 0.12389 / 0.07477 = 1.657. Doubling the particles raises the reflectance by 66 percent, not 100 percent, because bb also appears in the denominator.',
           'Tử số mới 0,0010 + 0,0060 = 0,0070; mẫu số mới 0,0070 + 0,0495 = 0,0565. Tỉ số của hai phân số: (0,0070 / 0,0565) / (0,0040 / 0,0535) = 0,12389 / 0,07477 = 1,657. Hạt tăng gấp đôi làm hệ số phản xạ tăng 66 phần trăm chứ không phải 100 phần trăm, vì bb cũng có mặt ở mẫu số.',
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
            r'Z_{eu}=\frac{\ln100}{0.060}=76.8\ \text{m},\qquad z_1=\frac{1}{0.060}=16.7\ \text{m}',
            'For exp(−K z) = 0.01, z = ln(100) / K = 4.605 / 0.060 = 76.8 m. The first optical depth is where K z = 1: z = 1 / 0.060 = 16.7 m.',
            'Với exp(−K z) = 0,01, z = ln(100) / K = 4,605 / 0,060 = 76,8 m. Độ sâu quang học thứ nhất là nơi K z = 1: z = 1 / 0,060 = 16,7 m.',
            chk=['close(log(100)/0.060, 76.75, 0.05)', 'close(1/0.060, 16.67, 0.01)'])]),
    S(22, ('Chlorophyll and Kd from reflectance ratios', 'Chlorophyll và Kd từ các tỉ số hệ số phản xạ'),
      'Two scatter plots from the synthetic database. Left: chlorophyll as a function of the maximum band ratio (MBR) on logarithmic axes, with the points of three groups of synthetic data and the black curve of O’Reilly and Werdell (2019). '
      'Right: Kd(490) as a function of the ratio of the reflectance at 490 nm to that at 555 nm, with the empirical curves of Mueller, Werdell and others. The points follow the curves, which shows that the synthetic data are realistic and that band ratios carry the information.',
      'Hai biểu đồ phân tán từ cơ sở dữ liệu tổng hợp. Bên trái: chlorophyll theo tỉ số băng cực đại (MBR) trên các trục logarit, với điểm của ba nhóm dữ liệu tổng hợp và đường cong đen của O’Reilly và Werdell (2019). '
      'Bên phải: Kd(490) theo tỉ số hệ số phản xạ ở 490 nm trên 555 nm, với các đường kinh nghiệm của Mueller, Werdell và những người khác. Các điểm bám theo đường cong, cho thấy dữ liệu tổng hợp thực tế và các tỉ số băng mang thông tin.', v=3,
      eq=['kd490'],
      ex=[E('Use the SeaWiFS relation Kd(490) = 0.016 + 0.1565 × (Lnw490 / Lnw555)^(−1.540) for a ratio of 1.5.',
            'Dùng quan hệ SeaWiFS Kd(490) = 0,016 + 0,1565 × (Lnw490 / Lnw555)^(−1,540) cho tỉ số 1,5.',
            r'K_d(490)=0.016+0.1565\times1.5^{-1.540}=0.100\ \text{m}^{-1}',
            '1.5^(−1.540) = exp(−1.540 × ln 1.5) = exp(−0.6244) = 0.5355. Times 0.1565 is 0.0838, plus 0.016 gives 0.0998 m⁻¹.',
            '1,5^(−1,540) = exp(−1,540 × ln 1,5) = exp(−0,6244) = 0,5355. Nhân 0,1565 được 0,0838, cộng 0,016 được 0,0998 m⁻¹.',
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
