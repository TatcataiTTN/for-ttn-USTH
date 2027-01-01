# -*- coding: utf-8 -*-
"""Walkthrough RS3: RS intro pages 19-32 (ocean colour products)."""
from walk_lib import S, E

LECTURE = dict(
    title=('Ocean colour from space', 'Màu đại dương từ vũ trụ'),
    intro=('Pages 19 to 32 show how a top-of-atmosphere signal becomes a map of the ocean: the sensor noise, the pieces of the measured signal, the black-pixel atmospheric correction, '
           'the families of bio-optical algorithms, the first product (chlorophyll) and the later ones (IOPs, POC, coloured dissolved matter, phytoplankton groups). '
           'Plan: pages 19–22 (atmospheric correction) in 20 minutes, 23–27 (algorithms and chlorophyll) in 20 minutes, 28–32 (other products) in 20 minutes.',
           'Các trang 19 đến 32 cho thấy tín hiệu ở đỉnh khí quyển trở thành bản đồ đại dương như thế nào: nhiễu của cảm biến, các thành phần của tín hiệu đo được, hiệu chỉnh khí quyển theo giả định điểm đen, '
           'các họ thuật toán quang sinh học, sản phẩm đầu tiên (chlorophyll) và các sản phẩm sau (IOP, POC, chất hữu cơ hòa tan có màu, nhóm thực vật phù du). '
           'Kế hoạch dạy: trang 19–22 (hiệu chỉnh khí quyển) trong 20 phút, 23–27 (thuật toán và chlorophyll) trong 20 phút, 28–32 (các sản phẩm khác) trong 20 phút.'),
    books='IOCCG Report 3 (2000) and 5 (2006); Ocean Optics Web Book, remote sensing chapters',
)

SLIDES = [
    S(19, ('Ocean colour radiometry: goal and main problem', 'Đo màu đại dương: mục tiêu và vấn đề chính'),
      'The goal of ocean colour radiometry is to give quantitative global data on the bio-optical properties of the ocean: inherent optical properties, chlorophyll, particulate organic carbon, coloured dissolved matter and species. '
      'The method is to measure the water-leaving radiance in the visible. The main problem is written in blue: the atmospheric correction, because the sensor sees mostly the atmosphere.\n\n'
      'In the sketch, sunlight comes in, part is reflected at the surface (the red circle marks the water-leaving radiance), and the rest of the path to the satellite crosses the atmosphere.',
      'Mục tiêu của đo màu đại dương là cung cấp dữ liệu toàn cầu có định lượng về tính chất quang sinh học của đại dương: các tính chất quang học nội tại, chlorophyll, carbon hữu cơ dạng hạt, chất hòa tan có màu và các loài. '
      'Phương pháp là đo độ chói rời mặt nước ở vùng khả kiến. Vấn đề chính viết bằng chữ xanh: hiệu chỉnh khí quyển, vì cảm biến thấy chủ yếu là khí quyển.\n\n'
      'Trên hình phác, ánh sáng mặt trời tới, một phần phản xạ ở mặt biển (vòng tròn đỏ đánh dấu độ chói rời mặt nước), phần còn lại của đường tới vệ tinh xuyên qua khí quyển.', v=3,
      ex=[E('Name the two steps that turn the signal measured by the satellite into a map of a bio-optical property.',
            'Nêu hai bước biến tín hiệu vệ tinh đo được thành bản đồ của một tính chất quang sinh học.',
            ('First the atmospheric correction gives the remote-sensing reflectance of the water; then a bio-optical algorithm turns the reflectance into chlorophyll, IOPs or other products.',
             'Trước hết hiệu chỉnh khí quyển cho hệ số phản xạ viễn thám của nước; sau đó thuật toán quang sinh học biến hệ số phản xạ thành chlorophyll, IOP hoặc sản phẩm khác.'),
            'This is the two-step chain of the slide: Rrs from the atmospheric correction, then the products from the algorithms.',
            'Đây là chuỗi hai bước của slide: Rrs từ hiệu chỉnh khí quyển, rồi sản phẩm từ thuật toán.')]),
    S(20, ('Noise of the ocean-colour sensors', 'Nhiễu của các cảm biến màu đại dương'),
      'A figure without text: the noise-equivalent radiance of seven sensors (CZCS, OCTS, SeaWiFS, MODIS, MERIS, GLI and S-GLI) in each of their bands, plotted against wavelength. '
      'Read it band by band: the lower the point, the smaller the radiance change the sensor can detect, and the points fall toward the longer wavelengths. '
      'The noise matters because the water signal is small, so a sensor needs a low noise to see it.',
      'Một hình không có chữ: bức xạ tương đương nhiễu của bảy cảm biến (CZCS, OCTS, SeaWiFS, MODIS, MERIS, GLI và S-GLI) ở từng băng, vẽ theo bước sóng. '
      'Đọc theo từng băng: điểm càng thấp thì cảm biến phát hiện được thay đổi bức xạ càng nhỏ, và các điểm hạ dần về phía bước sóng dài. '
      'Nhiễu quan trọng vì tín hiệu nước nhỏ nên cảm biến cần nhiễu thấp mới nhìn thấy.', v=1),
    S(21, ('Pieces of the signal at the top of the atmosphere', 'Các thành phần của tín hiệu ở đỉnh khí quyển'),
      'The total reflectance measured at the top of the atmosphere is a sum. The Rayleigh part is known; the aerosol part and the Rayleigh–aerosol interaction are unknown; white caps are modelled from the wind; '
      'glitter is masked or modelled; and the water-leaving part, the one we want, is unknown and is only about 10 percent of the total. '
      'The objective: 5 percent accuracy on the absolute radiance and 2 percent on the relative reflectance.\n\n'
      'The consequence: to get 5 percent on the water you must know the other 90 percent with an error of about half a percent.',
      'Hệ số phản xạ toàn phần đo ở đỉnh khí quyển là một tổng. Phần Rayleigh đã biết; phần aerosol và tương tác Rayleigh–aerosol chưa biết; bọt sóng được mô hình hóa từ gió; '
      'vệt chói được che hoặc mô hình hóa; và phần nước, phần ta cần, chưa biết và chỉ chiếm khoảng 10 phần trăm tổng. '
      'Mục tiêu: sai số 5 phần trăm cho độ chói tuyệt đối và 2 phần trăm cho hệ số phản xạ tương đối.\n\n'
      'Hệ quả: muốn đạt 5 phần trăm cho phần nước thì phải biết 90 phần trăm còn lại với sai số cỡ nửa phần trăm.', v=3,
      why=('This page explains why ocean colour is hard: the signal of interest is the small difference in a large number.',
           'Trang này giải thích vì sao màu đại dương khó: tín hiệu cần tìm là phần chênh lệch nhỏ trong một số lớn.'),
      eq=['atm'],
      ex=[E('The water-leaving reflectance is 10 percent of the total of 0.20 measured at the top of the atmosphere. What accuracy on the atmospheric part is needed to know the water signal to 5 percent?',
            'Hệ số phản xạ rời mặt nước chiếm 10 phần trăm của tổng 0,20 đo ở đỉnh khí quyển. Cần độ chính xác bao nhiêu cho phần khí quyển để biết tín hiệu nước với sai số 5 phần trăm?',
            r'\frac{\Delta\rho_{\mathrm{atm}}}{\rho_{\mathrm{atm}}}\le\frac{0.05\times0.020}{0.18}=0.0056=0.56\,\%',
            'The water part of the signal is\n\n'
            r'$$\rho_{w}=0.10\times0.20=0.020$$' '\n\n'
            'and 5 percent of it is\n\n'
            r'$$0.05\times0.020=0.0010$$' '\n\n'
            'The atmospheric part is 0.18, so its allowed relative error is\n\n'
            r'$$\frac{0.0010}{0.18}=0.0056$$' '\n\n'
            'that is 0.56 percent.',
            'Phần nước của tín hiệu là\n\n'
            r'$$\rho_{w}=0.10\times0.20=0.020$$' '\n\n'
            'và 5 phần trăm của nó là\n\n'
            r'$$0.05\times0.020=0.0010$$' '\n\n'
            'Phần khí quyển là 0,18 nên sai số tương đối cho phép là\n\n'
            r'$$\frac{0.0010}{0.18}=0.0056$$' '\n\n'
            'tức 0,56 phần trăm.',
            chk=['close(0.10*0.20, 0.020, 1e-12)', 'close(0.05*0.020/0.18*100, 0.56, 0.005)'])]),
    S(22, ('The classical atmospheric correction and its limits', 'Hiệu chỉnh khí quyển cổ điển và giới hạn của nó'),
      'The classical approach assumes the black pixel: the water reflectance is zero in the near infrared because pure water absorbs strongly there. '
      'The aerosol reflectance is then estimated at two near-infrared wavelengths, which gives the type and amount of aerosol from look-up tables of radiative-transfer computations, and it is extrapolated to the visible to subtract it.\n\n'
      'The slide lists four cases where the method fails: absorbing aerosols, a bright bottom in clear shallow water, and, in sediment-rich coastal water and very productive water, a water reflectance that is not zero in the near infrared. '
      'The solutions listed: solve the atmosphere and the ocean together by iteration, neural networks, or the near-infrared similarity spectrum.',
      'Cách cổ điển giả định điểm đen: hệ số phản xạ của nước bằng không ở cận hồng ngoại vì nước tinh khiết hấp thụ mạnh ở đó. '
      'Phản xạ của aerosol khi đó được ước lượng ở hai bước sóng cận hồng ngoại, cho biết loại và lượng aerosol từ các bảng tra của tính toán truyền bức xạ, rồi ngoại suy sang vùng khả kiến để trừ đi.\n\n'
      'Slide nêu bốn trường hợp phương pháp này hỏng: aerosol hấp thụ, đáy sáng ở nước trong và nông, và, với trầm tích ở nước ven bờ và nước giàu sinh khối, phản xạ của nước khác không ở cận hồng ngoại. '
      'Các giải pháp nêu trên slide: giải đồng thời khí quyển và đại dương bằng lặp, mạng nơ-ron, hoặc phổ tương tự cận hồng ngoại.', v=3,
      ex=[E('List the four situations in which the black-pixel assumption fails.',
            'Liệt kê bốn tình huống trong đó giả định điểm đen sai.',
            ('Absorbing aerosols; bottom albedo in clear shallow water; sediments in coastal waters; eutrophic waters (the water reflectance is not zero in the near infrared).',
             'Aerosol hấp thụ; albedo đáy ở vùng nước trong nông; trầm tích ở nước ven bờ; nước phú dưỡng (phản xạ nước khác không ở cận hồng ngoại).'),
            'These are the four bullets of the "main problems" box of the page.',
            'Đây là bốn gạch đầu dòng trong khung “main problems” của trang.'),
         E('Why is the near infrared chosen for the black pixel and not the blue?',
           'Vì sao dùng cận hồng ngoại cho điểm đen mà không dùng vùng lam?',
           ('Pure water absorbs strongly in the near infrared, so the water-leaving signal is almost zero there; in the blue it is largest.',
            'Nước tinh khiết hấp thụ mạnh ở cận hồng ngoại nên tín hiệu rời mặt nước gần bằng không ở đó; ở vùng lam nó lớn nhất.'),
           'The page cites Gordon et al. (1997): high pure-seawater absorption in the NIR.',
           'Trang này dẫn Gordon và cộng sự (1997): nước biển tinh khiết hấp thụ mạnh ở NIR.')]),
    S(23, ('Families of bio-optical algorithms', 'Các họ thuật toán quang sinh học'),
      'A bio-optical algorithm estimates the inherent optical properties (absorption and backscattering), the biogeochemical products (chlorophyll, particulate organic carbon, coloured dissolved matter), '
      'the presence of species and size proxies. There are three approaches: analytical (not yet possible), empirical (statistics between reflectance and the property) and semi-analytical (a physical model of the reflectance inverted for the IOPs).\n\n'
      'The formula under the list is the semi-analytical backbone: reflectance is a factor of 0.085 to 0.1 (it depends on the light geometry) times the backscattering of water and particles, divided by that backscattering plus the absorption of water, algae, non-algal particles and dissolved matter.',
      'Thuật toán quang sinh học ước lượng các tính chất quang học nội tại (hấp thụ và tán xạ ngược), các sản phẩm sinh địa hóa (chlorophyll, carbon hữu cơ dạng hạt, chất hòa tan có màu), '
      'sự có mặt của các loài và các chỉ số kích thước. Có ba cách tiếp cận: giải tích (chưa làm được), kinh nghiệm (thống kê giữa hệ số phản xạ và tính chất) và bán giải tích (mô hình vật lý của hệ số phản xạ được đảo để suy ra IOP).\n\n'
      'Công thức dưới danh sách là xương sống của bán giải tích: hệ số phản xạ bằng một thừa số 0,085 đến 0,1 (phụ thuộc hình học của ánh sáng) nhân với tán xạ ngược của nước và hạt, chia cho chính tán xạ ngược đó cộng với hấp thụ của nước, tảo, hạt phi tảo và chất hòa tan.', v=3,
      eq=['rrs_full'],
      ex=[E('For an empirical, a semi-analytical and an analytical algorithm, say what is assumed or fitted.',
            'Với thuật toán kinh nghiệm, bán giải tích và giải tích, nói điều gì được giả định hoặc khớp.',
            ('Empirical: a statistical fit between reflectance and the product. Semi-analytical: a physical formula for the reflectance with some spectral shapes assumed. Analytical: full solution of the transfer equation, not yet possible.',
             'Kinh nghiệm: khớp thống kê giữa hệ số phản xạ và sản phẩm. Bán giải tích: công thức vật lý cho hệ số phản xạ với một số dạng phổ được giả định. Giải tích: giải đầy đủ phương trình truyền, chưa làm được.'),
            'Ask what is fixed in advance: nothing physical (empirical), spectral shapes (semi-analytical), nothing (analytical).',
            'Hỏi điều gì được cố định trước: không có gì thuộc vật lý (kinh nghiệm), các dạng phổ (bán giải tích), không có gì (giải tích).')]),
    S(24, ('Strategy of an empirical algorithm', 'Chiến lược của thuật toán kinh nghiệm'),
      'The figure shows simulated reflectance spectra for chlorophyll from 0.01 to 5 milligrams per cubic metre, with the MODIS bands in grey. '
      'The blue part falls and the green part changes little as chlorophyll rises, so the slope between blue and green wavelengths decreases with chlorophyll. That slope is the quantity the empirical algorithm uses.\n\n'
      'This is for Case 1 waters; Case 2 waters are more complicated because sediments and dissolved matter also change the blue.',
      'Hình cho các phổ hệ số phản xạ mô phỏng với chlorophyll từ 0,01 đến 5 miligam trên mét khối, các băng MODIS màu xám. '
      'Phần lam giảm còn phần lục ít đổi khi chlorophyll tăng, nên độ dốc giữa các bước sóng lam và lục giảm theo chlorophyll. Độ dốc đó là đại lượng thuật toán kinh nghiệm sử dụng.\n\n'
      'Đây là cho nước Case 1; nước Case 2 phức tạp hơn vì trầm tích và chất hòa tan cũng làm đổi vùng lam.', v=3,
      ex=[E('Which part of the spectrum changes most when the chlorophyll concentration rises, and which part stays almost constant?',
            'Vùng nào của phổ thay đổi nhiều nhất khi nồng độ chlorophyll tăng, vùng nào gần như không đổi?',
            ('The blue falls strongly (chlorophyll absorbs there); the green stays almost constant.',
             'Vùng lam giảm mạnh (chlorophyll hấp thụ ở đó); vùng lục gần như không đổi.'),
            'Chlorophyll absorbs near 440 nm and very little near 555 nm. That is why the ratio of a blue band to a green band is used.',
            'Chlorophyll hấp thụ gần 440 nm và rất ít gần 555 nm. Vì vậy người ta dùng tỉ số giữa một băng lam và một băng lục.')]),
    S(25, ('The first ocean-colour product: chlorophyll', 'Sản phẩm màu đại dương đầu tiên: chlorophyll'),
      'The scatter plot is the NOMAD data set: the maximum of the blue ratios on the vertical axis, with 440, 490 and 510 nm divided by 555 nm, against measured chlorophyll on the horizontal axis, both on logarithmic scales. '
      'The black line is the empirical fit. Notice the spread of the points around the line: the uncertainty is about 50 percent, mainly due to natural variability around the mean law and not only to the measurement.\n\n'
      'The cross at the centre gives the idea of the scatter for one chlorophyll value.',
      'Biểu đồ phân tán là bộ dữ liệu NOMAD: cực đại của các tỉ số lam ở trục đứng, với 440, 490 và 510 nm chia cho 555 nm, theo chlorophyll đo được ở trục ngang, cả hai thang logarit. '
      'Đường đen là đường khớp kinh nghiệm. Hãy chú ý độ tản mạn của các điểm quanh đường: độ bất định khoảng 50 phần trăm, chủ yếu do biến thiên tự nhiên quanh quy luật trung bình chứ không chỉ do phép đo.\n\n'
      'Dấu chéo ở giữa cho ý niệm về độ tản mạn ứng với một giá trị chlorophyll.', v=3,
      eq=['oc4'],
      ex=[E('The uncertainty of the chlorophyll product is 50 percent. A pixel is retrieved at 0.40 mg m⁻³. Between which values does the true chlorophyll lie, if the error is read as a multiplicative factor of 1.5?',
            'Độ bất định của sản phẩm chlorophyll là 50 phần trăm. Một điểm ảnh cho kết quả 0,40 mg m⁻³. Chlorophyll thật nằm giữa những giá trị nào nếu sai số được hiểu là một hệ số nhân 1,5?',
            r'\begin{aligned}C_{\min}&=\frac{0.40}{1.5}=0.27\,\mathrm{mg\,m^{-3}}\\ C_{\max}&=0.40\times1.5=0.60\,\mathrm{mg\,m^{-3}}\end{aligned}',
            'On log axes the error is a factor. Divide and multiply by 1.5:\n\n'
            r'$$\begin{aligned}C_{\min}&=\frac{0.40}{1.5}=0.267\,\mathrm{mg\,m^{-3}}\\ C_{\max}&=0.40\times1.5=0.60\,\mathrm{mg\,m^{-3}}\end{aligned}$$',
            'Trên trục logarit, sai số là một hệ số. Chia và nhân với 1,5:\n\n'
            r'$$\begin{aligned}C_{\min}&=\frac{0.40}{1.5}=0.267\,\mathrm{mg\,m^{-3}}\\ C_{\max}&=0.40\times1.5=0.60\,\mathrm{mg\,m^{-3}}\end{aligned}$$',
            chk=['close(0.40/1.5, 0.267, 0.001)', 'close(0.40*1.5, 0.60, 1e-9)']),
         E('A pixel has Rrs of 0.0060 at 443 nm, 0.0045 at 490 nm, 0.0035 at 510 nm and 0.0030 at 555 nm sr⁻¹. Use the SeaWiFS OC4 polynomial with the coefficients\n\n'
           r'$$a_0=0.32814,\quad a_1=-3.20725,\quad a_2=3.22969,\quad a_3=-1.36769,\quad a_4=-0.81739$$' '\n\n'
           'to find the chlorophyll.',
           'Một điểm ảnh có Rrs là 0,0060 ở 443 nm, 0,0045 ở 490 nm, 0,0035 ở 510 nm và 0,0030 ở 555 nm sr⁻¹. Dùng đa thức OC4 của SeaWiFS với các hệ số\n\n'
           r'$$a_0=0.32814,\quad a_1=-3.20725,\quad a_2=3.22969,\quad a_3=-1.36769,\quad a_4=-0.81739$$' '\n\n'
           'để tìm chlorophyll.',
           r'\begin{aligned}X&=\log_{10}\frac{0.0060}{0.0030}=0.301\\ \mathrm{CHL}&=10^{\,a_0+a_1X+a_2X^{2}+a_3X^{3}+a_4X^{4}}=0.41\,\mathrm{mg\,m^{-3}}\end{aligned}',
           'The largest of the three blue values is 0.0060 (443 nm), so the ratio is 2.0 and\n\n'
           r'$$X=\log_{10}2=0.30103$$' '\n\n'
           'The five terms of the exponent are 0.32814, −0.96548, +0.29267, −0.03731 and −0.00671, and their sum is\n\n'
           r'$$0.32814-0.96548+0.29267-0.03731-0.00671=-0.38869$$' '\n\n'
           'so the chlorophyll is\n\n'
           r'$$\mathrm{CHL}=10^{-0.38869}=0.4086\approx0.41\,\mathrm{mg\,m^{-3}}$$',
           'Giá trị lớn nhất trong ba giá trị lam là 0,0060 (443 nm) nên tỉ số là 2,0 và\n\n'
           r'$$X=\log_{10}2=0.30103$$' '\n\n'
           'Năm số hạng của số mũ là 0,32814; −0,96548; +0,29267; −0,03731 và −0,00671, và tổng của chúng là\n\n'
           r'$$0.32814-0.96548+0.29267-0.03731-0.00671=-0.38869$$' '\n\n'
           'nên chlorophyll là\n\n'
           r'$$\mathrm{CHL}=10^{-0.38869}=0.4086\approx0.41\,\mathrm{mg\,m^{-3}}$$',
           chk=['close(10**(0.32814-3.20725*log10(2)+3.22969*log10(2)**2-1.36769*log10(2)**3-0.81739*log10(2)**4), 0.41, 0.01)'])]),
    S(26, ('Multiplication of ocean-colour products', 'Sự gia tăng các sản phẩm màu đại dương'),
      'The time line: chlorophyll from 1979, inherent optical properties, particulate carbon and coloured dissolved matter from 2002, species and size classes from 2005, and later products. '
      'Four reasons for the multiplication: a better knowledge of how the reflectance depends on the bio-optical components, inverse methods that retrieve absorption and backscattering from the ratio of backscattering to absorption, the large availability of data, and the need for global data to evaluate biogeochemical models.',
      'Dòng thời gian: chlorophyll từ 1979, các tính chất quang học nội tại, carbon dạng hạt và chất hòa tan có màu từ 2002, loài và lớp kích thước từ 2005, và các sản phẩm sau đó. '
      'Bốn lý do của sự gia tăng: hiểu biết tốt hơn về cách hệ số phản xạ phụ thuộc các thành phần quang sinh học, các phương pháp nghịch suy ra hấp thụ và tán xạ ngược từ tỉ số tán xạ ngược trên hấp thụ, dữ liệu sẵn có nhiều, và nhu cầu dữ liệu toàn cầu để đánh giá mô hình sinh địa hóa.', v=2,
      ex=[E('Which formula on this page makes it possible to retrieve absorption and backscattering from space?',
            'Công thức nào trên trang này cho phép tìm hấp thụ và tán xạ ngược từ vũ trụ?',
            r'R_{rs}(\lambda)\sim\frac{b_b(\lambda)}{a(\lambda)}',
            'The reflectance is proportional to the ratio of backscattering to absorption; spectral models for each term let the ratio be inverted for both.',
            'Hệ số phản xạ tỉ lệ với tỉ số tán xạ ngược trên hấp thụ; các mô hình phổ cho từng số hạng cho phép đảo tỉ số này để tìm cả hai.',
            kind='concept')]),
    S(27, ('Correlations between ocean-colour variables', 'Tương quan giữa các biến màu đại dương'),
      'Four world maps of correlation coefficients between the time series of different products (Siegel et al., 2005). High correlation means that the two parameters respond to environmental changes on similar time scales; '
      'a weak correlation shows a temporal decoupling. For example chlorophyll from SeaWiFS and from the model is correlated almost everywhere (red), while the correlation between chlorophyll and backscattering (panel C) is weaker and changes from one region to another.\n\n'
      'So products from one sensor are not independent confirmations of each other, because they are derived from the same reflectance.',
      'Bốn bản đồ thế giới về hệ số tương quan giữa các chuỗi thời gian của các sản phẩm khác nhau (Siegel và cộng sự, 2005). Tương quan cao nghĩa là hai thông số đáp ứng thay đổi môi trường ở cùng thang thời gian; '
      'tương quan yếu cho thấy sự tách rời theo thời gian. Ví dụ chlorophyll từ SeaWiFS và từ mô hình tương quan gần như khắp nơi (đỏ), trong khi tương quan giữa chlorophyll và tán xạ ngược (ô C) yếu hơn và thay đổi theo vùng.\n\n'
      'Vì vậy các sản phẩm từ một cảm biến không phải là xác nhận độc lập của nhau, vì chúng suy ra từ cùng một hệ số phản xạ.', v=2,
      ex=[E('What does a correlation close to zero between two products mean on these maps?',
            'Tương quan gần bằng không giữa hai sản phẩm có nghĩa gì trên các bản đồ này?',
            ('The two quantities do not vary together in time there: they respond to different processes or on different time scales.',
             'Hai đại lượng không biến thiên cùng nhau theo thời gian ở đó: chúng đáp ứng các quá trình khác nhau hoặc ở thang thời gian khác nhau.'),
            'The slide: weak r indicates a temporal decoupling of the parameters.',
            'Slide: r yếu cho thấy các thông số tách rời nhau theo thời gian.')]),
    S(28, ('Particulate organic carbon: method', 'Carbon hữu cơ dạng hạt: phương pháp'),
      'Two steps. First the particulate backscattering and chlorophyll are retrieved from the reflectance. Then the particulate organic carbon is derived from the particulate scattering, which comes from the backscattering and chlorophyll. '
      'The red box states the limit: there are not enough data to build a robust relation between backscattering and carbon at global scale, which is why the route goes through scattering. '
      'The graph at the lower right shows the linear relation of several authors between carbon and the beam attenuation at 660 nm.',
      'Hai bước. Trước hết tán xạ ngược của hạt và chlorophyll được suy ra từ hệ số phản xạ. Sau đó carbon hữu cơ dạng hạt được suy ra từ tán xạ của hạt, mà tán xạ này tính từ tán xạ ngược và chlorophyll. '
      'Khung đỏ nêu giới hạn: chưa đủ dữ liệu để xây quan hệ vững chắc giữa tán xạ ngược và carbon ở thang toàn cầu, nên đường đi phải qua tán xạ. '
      'Đồ thị ở góc dưới bên phải cho thấy quan hệ tuyến tính của nhiều tác giả giữa carbon và hệ số suy giảm chùm ở 660 nm.', v=2,
      ex=[E('Write the chain of the two steps of the POC retrieval as three quantities.',
            'Viết chuỗi hai bước của phép tìm POC dưới dạng ba đại lượng.',
            ('Reflectance, then backscattering and chlorophyll, then particulate scattering, then carbon.',
             'Hệ số phản xạ, rồi tán xạ ngược và chlorophyll, rồi tán xạ của hạt, rồi carbon.'),
            'The chain of the retrieval is\n\n'
           r'$$R_{rs}\;\to\;\{b_{bp},\ \mathrm{Chl}\}\;\to\;b_p=f(b_{bp},\mathrm{Chl})\;\to\;\mathrm{POC}=g(b_p)$$',
            'Chuỗi của phép tìm là\n\n'
           r'$$R_{rs}\;\to\;\{b_{bp},\ \mathrm{Chl}\}\;\to\;b_p=f(b_{bp},\mathrm{Chl})\;\to\;\mathrm{POC}=g(b_p)$$')]),
    S(29, ('Validation of the POC product', 'Kiểm định sản phẩm POC'),
      'The table compares the satellite carbon with in-situ carbon at three time series stations: the Mediterranean (ratio 1.13 ± 0.24, 9 points), the Atlantic (1.22 ± 0.37, 30 points) and the Pacific (0.94 ± 0.28, 24 points). '
      'A ratio near 1 means no bias; the slide quotes a relative difference of about 40 percent overall, while each station alone scatters by about 20 to 30 percent. The time series on the right shows that the satellite follows the seasonal cycle in 1998 and 1999.\n\n'
      'Read "ratio ± standard deviation" like this: the mean is the bias, the spread the scatter.',
      'Bảng so sánh carbon từ vệ tinh với carbon đo tại chỗ ở ba trạm chuỗi thời gian: Địa Trung Hải (tỉ số 1,13 ± 0,24, 9 điểm), Đại Tây Dương (1,22 ± 0,37, 30 điểm) và Thái Bình Dương (0,94 ± 0,28, 24 điểm). '
      'Tỉ số gần 1 nghĩa là không lệch; slide nêu sai khác tương đối chung khoảng 40 phần trăm, còn riêng từng trạm tản mạn khoảng 20 đến 30 phần trăm. Chuỗi thời gian bên phải cho thấy vệ tinh theo kịp chu kỳ mùa năm 1998 và 1999.\n\n'
      'Cách đọc “tỉ số ± độ lệch chuẩn”: giá trị trung bình là độ lệch hệ thống, độ rộng là độ tản mạn.', v=2,
      ex=[E('Which of the three stations shows the smallest bias and which the largest scatter?',
            'Trạm nào trong ba trạm có độ lệch hệ thống nhỏ nhất và trạm nào có độ tản mạn lớn nhất?',
            ('Smallest bias: the Pacific (0.94, 6 percent below 1). Largest scatter: the Atlantic (standard deviation 0.37).',
             'Độ lệch nhỏ nhất: Thái Bình Dương (0,94, thấp hơn 1 là 6 phần trăm). Độ tản mạn lớn nhất: Đại Tây Dương (độ lệch chuẩn 0,37).'),
            'The bias is the distance of the ratio from 1:\n\n'
           r'$$\begin{aligned}|1.13-1|&=0.13\quad\text{(Mediterranean)}\\ |1.22-1|&=0.22\quad\text{(Atlantic)}\\ |0.94-1|&=0.06\quad\text{(Pacific)}\end{aligned}$$' '\n\n'
           'The scatter is the number after ±.',
            'Độ lệch là khoảng cách của tỉ số tới 1:\n\n'
           r'$$\begin{aligned}|1.13-1|&=0.13\quad\text{(Mediterranean)}\\ |1.22-1|&=0.22\quad\text{(Atlantic)}\\ |0.94-1|&=0.06\quad\text{(Pacific)}\end{aligned}$$' '\n\n'
           'Độ tản mạn là số sau dấu ±.',
            chk=['close(abs(1.13-1), 0.13, 1e-9) and close(abs(1.22-1), 0.22, 1e-9) and close(abs(0.94-1), 0.06, 1e-9)', 'max(0.24, 0.37, 0.28) == 0.37'])]),
    S(30, ('Coloured dissolved and detrital matter', 'Chất hòa tan và mảnh vụn có màu'),
      'The coloured dissolved and detrital absorption is retrieved from the reflectance, but the retrieval needs two assumptions: the spectral slope of the absorption, and the specific absorption of phytoplankton per unit chlorophyll. '
      'The validation by an IOCCG working group (three scatter plots) compares retrieved and measured absorption at 443 nm or 412 nm; the root-mean-square errors printed on the plots are about 0.25 to 0.33.\n\n'
      'Note that the product is a combination of coloured dissolved matter and non-algal particles because the reflectance alone cannot separate them.',
      'Hấp thụ của chất hòa tan và mảnh vụn có màu được suy ra từ hệ số phản xạ, nhưng phép suy ra cần hai giả định: độ dốc phổ của hấp thụ, và hấp thụ riêng của thực vật phù du trên một đơn vị chlorophyll. '
      'Kiểm định của một nhóm công tác IOCCG (ba biểu đồ phân tán) so sánh hấp thụ suy ra được và đo được ở 443 nm hoặc 412 nm; sai số căn quân phương in trên các đồ thị cỡ 0,25 đến 0,33.\n\n'
      'Lưu ý rằng sản phẩm là tổ hợp của chất hòa tan có màu và hạt phi tảo vì chỉ riêng hệ số phản xạ không tách được chúng.', v=2,
      ex=[E('Why must an assumption about the slope of the absorption of the coloured dissolved matter be made?',
            'Vì sao phải giả định về độ dốc hấp thụ của chất hòa tan có màu?',
            ('The reflectance gives only a few numbers (one per band); with unknown amount and unknown slope the system has more unknowns than equations.',
             'Hệ số phản xạ chỉ cho vài con số (mỗi băng một số); với lượng và độ dốc đều chưa biết, hệ có nhiều ẩn hơn phương trình.'),
            'Fixing the slope removes one unknown so that the amount can be solved.',
            'Cố định độ dốc loại bỏ một ẩn để có thể giải lượng.')]),
    S(31, ('Phytoplankton groups from space: PHYSAT', 'Nhóm thực vật phù du từ vũ trụ: PHYSAT'),
      'The method uses the normalised water-leaving radiance divided by the value expected for the chlorophyll of the pixel. If the resulting spectrum falls into one of the envelopes defined from in-situ species identifications, the pixel is attributed to a dominant group: '
      'haptophytes, Prochlorococcus, Synechococcus-like cyanobacteria or diatoms. Selection criteria: open ocean and aerosol optical thickness below 0.15.\n\n'
      'The world map shows the most frequent dominant group in a month on a one-degree grid for January 2001: diatoms (red) in the Southern Ocean.',
      'Phương pháp dùng độ chói rời mặt nước chuẩn hóa chia cho giá trị mong đợi ứng với chlorophyll của điểm ảnh. Nếu phổ thu được nằm trong một trong các đường bao xác định từ nhận dạng loài tại chỗ, điểm ảnh được gán cho một nhóm ưu thế: '
      'haptophyte, Prochlorococcus, nhóm vi khuẩn lam kiểu Synechococcus hoặc tảo silic. Tiêu chí chọn: đại dương mở và độ dày quang học aerosol dưới 0,15.\n\n'
      'Bản đồ thế giới cho thấy nhóm ưu thế thường gặp nhất trong tháng trên lưới một độ cho tháng 1 năm 2001: tảo silic (đỏ) ở Nam Đại Dương.', v=2,
      ex=[E('List the selection criteria of PHYSAT and explain why the aerosol criterion is needed.',
            'Liệt kê tiêu chí chọn của PHYSAT và giải thích vì sao cần tiêu chí aerosol.',
            ('Open ocean waters and aerosol optical thickness below 0.15; with a thick aerosol layer the atmospheric correction is uncertain and the small spectral signatures of the groups are lost.',
             'Vùng đại dương mở và độ dày quang học aerosol dưới 0,15; khi lớp aerosol dày, hiệu chỉnh khí quyển kém chắc chắn và các dấu hiệu phổ nhỏ của từng nhóm bị mất.'),
            'The group signatures are a few percent of the reflectance, smaller than the typical atmospheric-correction error in turbid air.',
            'Dấu hiệu của các nhóm chỉ vài phần trăm hệ số phản xạ, nhỏ hơn sai số hiệu chỉnh khí quyển thường gặp khi không khí đục.')]),
    S(32, ('Maps of POC, chlorophyll and PHYSAT', 'Bản đồ POC, chlorophyll và PHYSAT'),
      'A figure of global maps for January and June: panel (a) particulate organic carbon, panel (b) chlorophyll, panel (c) the dominant phytoplankton groups, and two zooms (d) and (e). '
      'Compare the panels: the high-carbon and high-chlorophyll bands are at the high latitudes and in the upwelling regions; the dominant group changes between the two months, which cannot be seen on the chlorophyll map alone.',
      'Một hình gồm các bản đồ toàn cầu cho tháng 1 và tháng 6: ô (a) carbon hữu cơ dạng hạt, ô (b) chlorophyll, ô (c) các nhóm thực vật phù du ưu thế, và hai ảnh phóng to (d) và (e). '
      'So sánh các ô: các dải carbon cao và chlorophyll cao nằm ở vĩ độ cao và ở các vùng nước trồi; nhóm ưu thế đổi giữa hai tháng, điều không thấy được chỉ trên bản đồ chlorophyll.', v=1),
]
