# -*- coding: utf-8 -*-
"""Walkthrough BO1: Bio-optical models slides 1-13."""
from walk_lib import S, E

LECTURE = dict(
    title=('Bio-optical algorithms', 'Thuật toán quang sinh học'),
    intro=('Slides 1 to 13 of the bio-optical lecture explain what the algorithms must deliver and how: the goal of ocean colour radiometry, the products and why they multiplied, the families of algorithms, '
           'the development and validation procedure, empirical Kd, semi-analytical models (QAA, GIOP), particulate carbon, and the historical product, chlorophyll, with the hinge point and the OC4 polynomial. '
           'Plan: slides 1–5 in 20 minutes, slides 6–8 in 20 minutes, slides 9–13 in 25 minutes.',
           'Các slide 1 đến 13 của bài quang sinh học giải thích thuật toán phải cho ra gì và bằng cách nào: mục tiêu của đo màu đại dương, các sản phẩm và vì sao chúng nhiều lên, các họ thuật toán, '
           'quy trình phát triển và kiểm định, Kd kinh nghiệm, mô hình bán giải tích (QAA, GIOP), carbon dạng hạt, và sản phẩm lịch sử, chlorophyll, với điểm bản lề và đa thức OC4. '
           'Kế hoạch dạy: slide 1–5 trong 20 phút, slide 6–8 trong 20 phút, slide 9–13 trong 25 phút.'),
    books='O’Reilly and Werdell (2019), Remote Sensing of Environment 229; Lee et al. (2002); Werdell et al. (2013); IOCCG Report 5 (2006)',
)

SLIDES = [
    S(1, ('Ocean colour radiometry: objectives and method', 'Đo màu đại dương: mục tiêu và phương pháp'),
      'The objective of ocean colour radiometry is to give quantitative data on the global bio-optical properties of the ocean: inherent optical properties, chlorophyll, particulate organic carbon, coloured dissolved matter, species. '
      'Two steps. Step 1: estimate the remote-sensing reflectance in the visible part of the spectrum, which is the work of the atmospheric correction algorithms (written in red). '
      'Step 2: estimate the biogeochemical and optical parameters from the reflectance, which is the work of the bio-optical algorithms (blue), the subject of this lecture. The red circle on the sketch marks the water-leaving radiance.',
      'Mục tiêu của đo màu đại dương là cung cấp dữ liệu định lượng về các tính chất quang sinh học toàn cầu của đại dương: tính chất quang học nội tại, chlorophyll, carbon hữu cơ dạng hạt, chất hòa tan có màu, các loài. '
      'Hai bước. Bước 1: ước lượng hệ số phản xạ viễn thám ở vùng khả kiến, việc của các thuật toán hiệu chỉnh khí quyển (chữ đỏ). '
      'Bước 2: ước lượng các thông số sinh địa hóa và quang học từ hệ số phản xạ, việc của các thuật toán quang sinh học (xanh), chủ đề của bài này. Vòng tròn đỏ trên hình phác đánh dấu độ chói rời mặt nước.', v=3,
      ex=[E('Which of the two steps of the slide is done before the other, and what does the first step deliver to the second?',
            'Trong hai bước của slide, bước nào làm trước, và bước đầu giao gì cho bước sau?',
            ('The atmospheric correction comes first and delivers the remote-sensing reflectance; the bio-optical algorithm then turns the reflectance into products.',
             'Hiệu chỉnh khí quyển làm trước và giao hệ số phản xạ viễn thám; thuật toán quang sinh học sau đó biến hệ số phản xạ thành sản phẩm.'),
            'Without the water reflectance there is nothing for the algorithm to invert.',
            'Không có hệ số phản xạ của nước thì thuật toán không có gì để nghịch.')]),
    S(2, ('The ocean-colour products and why they multiplied', 'Các sản phẩm màu đại dương và vì sao chúng nhiều lên'),
      'The time line shows the products at global scale: chlorophyll since 1979, then the IOPs, the particulate organic carbon and the coloured dissolved matter around 2002, species and size classes (pico, nano, micro) in 2005, a product labelled with the Greek letter gamma in 2006 '
      '(the slide does not explain it) and dissolved organic carbon in 2008. Four reasons for the multiplication: better knowledge of how the reflectance behaves with the bio-optical components, inverse methods that retrieve the absorption and the backscattering, '
      'the large availability of ocean colour data, and the need for global data to evaluate biogeochemical models.',
      'Dòng thời gian cho thấy các sản phẩm ở thang toàn cầu: chlorophyll từ 1979, rồi IOP, carbon hữu cơ dạng hạt và chất hòa tan có màu quanh 2002, loài và lớp kích thước (pico, nano, micro) năm 2005, một sản phẩm ký hiệu bằng chữ Hy Lạp gamma năm 2006 '
      '(slide không giải thích) và carbon hữu cơ hòa tan năm 2008. Bốn lý do của sự gia tăng: hiểu biết tốt hơn về cách hệ số phản xạ biến đổi theo các thành phần quang sinh học, các phương pháp nghịch tìm hấp thụ và tán xạ ngược, '
      'dữ liệu màu đại dương sẵn có nhiều, và nhu cầu dữ liệu toàn cầu để đánh giá mô hình sinh địa hóa.', v=2,
      ex=[E('Put these products in chronological order according to the slide: dissolved organic carbon, chlorophyll, particulate organic carbon, species classes.',
            'Sắp các sản phẩm theo thứ tự thời gian theo slide: carbon hữu cơ hòa tan, chlorophyll, carbon hữu cơ dạng hạt, các lớp loài.',
            ('Chlorophyll (1979), particulate organic carbon (2002), species classes (2005), dissolved organic carbon (2008).',
             'Chlorophyll (1979), carbon hữu cơ dạng hạt (2002), các lớp loài (2005), carbon hữu cơ hòa tan (2008).'),
            'Read the time line from left to right.',
            'Đọc dòng thời gian từ trái sang phải.')]),
    S(3, ('The bio-optical algorithms', 'Các thuật toán quang sinh học'),
      'An algorithm assesses the inherent optical properties (absorption and backscattering), the biogeochemical products (chlorophyll, particulate organic carbon, coloured dissolved matter), the presence of species and size proxies of the particles. '
      'Approaches: analytical (not yet), empirical (statistical relation between reflectance and parameter), semi-analytical. The formula is the one of the previous lecture, with\n\n'
      r'$$0.085\le\frac{f^{\prime}}{Q}\le0.1$$' '\n\n'
      'The braces mark the backscattering of water and particles in the numerator and the absorption of water, algae, non-algal particles and dissolved matter in the denominator.',
      'Thuật toán đánh giá các tính chất quang học nội tại (hấp thụ và tán xạ ngược), các sản phẩm sinh địa hóa (chlorophyll, carbon hữu cơ dạng hạt, chất hòa tan có màu), sự có mặt của các loài và các chỉ số kích thước của hạt. '
      'Các cách tiếp cận: giải tích (chưa), kinh nghiệm (quan hệ thống kê giữa hệ số phản xạ và thông số), bán giải tích. Công thức là công thức của bài trước, với\n\n'
      r'$$0.085\le\frac{f^{\prime}}{Q}\le0.1$$' '\n\n'
      'Các ngoặc đánh dấu tán xạ ngược của nước và hạt ở tử số và hấp thụ của nước, tảo, hạt phi tảo và chất hòa tan ở mẫu số.', v=3,
      eq=['rrs_full'],
      ex=[E('Name the product families an algorithm can deliver, as listed on the slide.',
            'Nêu các họ sản phẩm mà một thuật toán có thể cho, như slide liệt kê.',
            ('IOPs (a, bb); biogeochemical products (Chl, POC, CDM); species (presence or absence); size proxies of the particles.',
             'IOP (a, bb); sản phẩm sinh địa hóa (Chl, POC, CDM); loài (có hoặc không); chỉ số kích thước của hạt.'),
            'Four lines on the left of the slide.',
            'Bốn dòng bên trái của slide.')]),
    S(4, ('Three, in fact two, families of algorithms', 'Ba, thực ra hai, họ thuật toán'),
      'The diagram has the apparent optical properties (radiance, reflectance) at the top, the inherent optical properties (absorption a and backscattering bb) at the lower left, and the optically active constituents (chlorophyll, suspended sediment, dissolved organic matter) at the lower right. '
      'Solid red arrows are forward modelling; dashed black arrows are inverse modelling. Analytical models go through the IOPs only, semi-analytical models invert the reflectance to the IOPs and then to the constituents, empirical models go directly from the reflectance to the constituents. '
      'The title says three families "in fact two" because the analytical family does not exist yet.',
      'Sơ đồ có các tính chất quang học biểu kiến (độ chói, hệ số phản xạ) ở trên, các tính chất quang học nội tại (hấp thụ a và tán xạ ngược bb) ở dưới bên trái, và các thành phần hoạt động quang học (chlorophyll, trầm tích lơ lửng, chất hữu cơ hòa tan) ở dưới bên phải. '
      'Mũi tên đỏ liền là mô hình thuận; mũi tên đen đứt là mô hình nghịch. Mô hình giải tích chỉ đi qua IOP, mô hình bán giải tích nghịch hệ số phản xạ về IOP rồi về các thành phần, mô hình kinh nghiệm đi thẳng từ hệ số phản xạ tới các thành phần. '
      'Tiêu đề nói ba họ “thực ra hai” vì họ giải tích chưa tồn tại.', v=3,
      ex=[E('Draw, in words, the path of an empirical and of a semi-analytical algorithm on the diagram.',
            'Mô tả bằng lời đường đi của thuật toán kinh nghiệm và của thuật toán bán giải tích trên sơ đồ.',
            ('Empirical: reflectance directly to the constituents (one dashed arrow). Semi-analytical: reflectance to the IOPs, then to the constituents.',
             'Kinh nghiệm: từ hệ số phản xạ thẳng tới các thành phần (một mũi tên đứt). Bán giải tích: từ hệ số phản xạ tới IOP, rồi tới các thành phần.'),
            'The semi-analytical path passes through the physics of page 3; the empirical one skips it.',
            'Đường bán giải tích đi qua vật lý của trang 3; đường kinh nghiệm bỏ qua nó.')]),
    S(5, ('Development and validation of an algorithm', 'Phát triển và kiểm định một thuật toán'),
      'The procedure follows the example of chlorophyll. Start with an in-situ data set of coupled reflectance and chlorophyll, choose the appropriate bands for the sensor, then split the set: 70 percent for the development of the model (empirical or semi-analytical, both can be regional) and 30 percent for validation. '
      'The scatter plots show the validation for two algorithms, a neural network (NN) and OC4. A third set, the matchup set of satellite reflectance and in-situ chlorophyll, can be 5 to 10 percent of the data and gives the final uncertainty.\n\n'
      'The question at the bottom is the key: is the validation valid for other regions and water types, and how does it compare with existing models?',
      'Quy trình theo ví dụ chlorophyll. Bắt đầu với bộ dữ liệu tại chỗ gồm hệ số phản xạ và chlorophyll đo đồng thời, chọn các băng phù hợp cho cảm biến, rồi chia bộ dữ liệu: 70 phần trăm để phát triển mô hình (kinh nghiệm hoặc bán giải tích, cả hai có thể mang tính vùng) và 30 phần trăm để kiểm định. '
      'Các biểu đồ phân tán cho thấy kiểm định của hai thuật toán, mạng nơ-ron (NN) và OC4. Bộ thứ ba, bộ matchup gồm hệ số phản xạ vệ tinh và chlorophyll tại chỗ, có thể chiếm 5 đến 10 phần trăm dữ liệu và cho độ bất định cuối cùng.\n\n'
      'Câu hỏi ở dưới là then chốt: kiểm định có đúng cho các vùng và loại nước khác không, và so với các mô hình hiện có thế nào?', v=3,
      ex=[E('A data set has 2000 coupled reflectance and chlorophyll measurements. How many go to development and how many to validation with the 70/30 split? How many matchups are expected if they are 5 to 10 percent of the set?',
            'Một bộ dữ liệu có 2000 phép đo hệ số phản xạ và chlorophyll đồng thời. Bao nhiêu phép đo vào phát triển và bao nhiêu vào kiểm định với tỉ lệ 70/30? Mong đợi bao nhiêu matchup nếu chúng chiếm 5 đến 10 phần trăm bộ dữ liệu?',
            r'0.70\times2000=1400,\quad0.30\times2000=600,\quad \text{matchups: }100\ \text{to}\ 200',
            'Apply the fractions to the 2000 measurements:\n\n'
            r'$$\begin{aligned}\text{development}&:\ 0.70\times2000=1400\\ \text{validation}&:\ 0.30\times2000=600\\ \text{matchups}&:\ 0.05\times2000=100\ \text{to}\ 0.10\times2000=200\end{aligned}$$',
            'Áp dụng các tỉ lệ cho 2000 phép đo:\n\n'
            r'$$\begin{aligned}\text{development}&:\ 0.70\times2000=1400\\ \text{validation}&:\ 0.30\times2000=600\\ \text{matchups}&:\ 0.05\times2000=100\ \text{to}\ 0.10\times2000=200\end{aligned}$$',
            chk=['close(0.70*2000, 1400, 1e-9)', 'close(0.30*2000, 600, 1e-9)', 'close(0.05*2000, 100, 1e-9) and close(0.10*2000, 200, 1e-9)']),
         E('Why must the validation data set be independent of the development data set?',
           'Vì sao bộ dữ liệu kiểm định phải độc lập với bộ dữ liệu phát triển?',
           ('A model always fits the data it was built on; only independent data show how it will behave on new situations.',
            'Mô hình luôn khớp tốt với dữ liệu dùng để xây nó; chỉ dữ liệu độc lập mới cho thấy nó hoạt động ra sao trong tình huống mới.'),
           'Otherwise the quoted error is too optimistic.',
           'Nếu không, sai số nêu ra quá lạc quan.')]),
    S(6, ('Empirical estimation of Kd', 'Ước lượng Kd bằng phương pháp kinh nghiệm'),
      'Two empirical approaches to Kd. On the left, simple regressions: a table of operational algorithms for Kd(490) for CZCS, SeaWiFS, MODIS and GLI, each a power law of a band ratio, with a scatter plot from the NOMAD data (Zhang and Fell, 2007). '
      'On the right, a neural network with the reflectance at six wavelengths as inputs and Kd as output, with scatter plots comparing the estimated and the measured Kd. '
      'The same ratio idea as for chlorophyll: the blue-to-green ratio carries the information.',
      'Hai cách kinh nghiệm cho Kd. Bên trái, hồi quy đơn giản: bảng các thuật toán vận hành cho Kd(490) của CZCS, SeaWiFS, MODIS và GLI, mỗi thuật toán là một hàm lũy thừa của tỉ số băng, với biểu đồ phân tán từ dữ liệu NOMAD (Zhang và Fell, 2007). '
      'Bên phải, một mạng nơ-ron có hệ số phản xạ ở sáu bước sóng làm đầu vào và Kd làm đầu ra, với biểu đồ phân tán so sánh Kd ước lượng và đo được. '
      'Cùng ý tưởng tỉ số như với chlorophyll: tỉ số lam trên lục mang thông tin.', v=2,
      eq=['kd490'],
      ex=[E('Use the SeaWiFS relation\n\n'
            r'$$K_d(490)=0.016+0.1565\,\mathrm{ratio}^{-1.540}$$' '\n\n'
            'for a blue-to-green ratio of 3 (clear water).',
            'Dùng quan hệ SeaWiFS\n\n'
            r'$$K_d(490)=0.016+0.1565\,\mathrm{ratio}^{-1.540}$$' '\n\n'
            'cho tỉ số lam trên lục bằng 3 (nước trong).',
            r'K_d(490)=0.016+0.1565\times3^{-1.540}=0.045\,\mathrm{m^{-1}}',
            'Evaluate the power, multiply and add:\n\n'
            r'$$\begin{aligned}3^{-1.540}&=\exp(-1.540\times1.0986)=\exp(-1.692)=0.1842\\ 0.1565\times0.1842&=0.0288\\ K_d(490)&=0.016+0.0288=0.0448\,\mathrm{m^{-1}}\end{aligned}$$' '\n\n'
            'This is a clear-water value.',
            'Tính lũy thừa, nhân rồi cộng:\n\n'
            r'$$\begin{aligned}3^{-1.540}&=\exp(-1.540\times1.0986)=\exp(-1.692)=0.1842\\ 0.1565\times0.1842&=0.0288\\ K_d(490)&=0.016+0.0288=0.0448\,\mathrm{m^{-1}}\end{aligned}$$' '\n\n'
            'Đây là giá trị của nước trong.',
            chk='close(0.016+0.1565*3**-1.540, 0.0448, 0.0001)')]),
    S(7, ('Semi-analytical models: QAA and GIOP', 'Mô hình bán giải tích: QAA và GIOP'),
      'The left panel shows the principle, spectral matching of the reflectance and the IOPs: the normalised absorption spectra of phytoplankton, detritus, dissolved matter and water, and the proportionality of the reflectance:\n\n'
      r'$$R_{rs}\propto\frac{b_b}{a+b_b}$$' '\n\n'
      'The flow charts are the algorithms: QAA of Lee et al. (2002) is an algebraic chain from the reflectance at a few bands to the absorption and backscattering; GIOP of Werdell et al. (2009) fits the spectrum with a Levenberg–Marquardt optimisation with fixed shapes of the spectra.\n\n'
      'Caution for the file: the combined slope of detrital and dissolved absorption is 0.015 in the QAA drawing and 0.024 in the GIOP drawing; the two models use different values.',
      'Ô bên trái cho thấy nguyên lý, khớp phổ giữa hệ số phản xạ và IOP: các phổ hấp thụ chuẩn hóa của thực vật phù du, mảnh vụn, chất hòa tan và nước, và tính tỉ lệ của hệ số phản xạ:\n\n'
      r'$$R_{rs}\propto\frac{b_b}{a+b_b}$$' '\n\n'
      'Các lưu đồ là thuật toán: QAA của Lee và cộng sự (2002) là một chuỗi đại số từ hệ số phản xạ ở vài băng tới hấp thụ và tán xạ ngược; GIOP của Werdell và cộng sự (2009) khớp phổ bằng tối ưu Levenberg–Marquardt với các dạng phổ cố định.\n\n'
      'Lưu ý cho file: độ dốc kết hợp của hấp thụ mảnh vụn và chất hòa tan là 0,015 trong hình QAA và 0,024 trong hình GIOP; hai mô hình dùng giá trị khác nhau.', v=3,
      eq=['giop'],
      ex=[E('The combined detrital and dissolved absorption at 443 nm is 0.020 m⁻¹. With an exponential spectrum, find it at 412 nm with a slope of 0.024 nm⁻¹ (GIOP drawing) and with 0.015 nm⁻¹ (QAA drawing).',
            'Hấp thụ kết hợp của mảnh vụn và chất hòa tan ở 443 nm là 0,020 m⁻¹. Với phổ mũ, tìm nó ở 412 nm với độ dốc 0,024 nm⁻¹ (hình GIOP) và 0,015 nm⁻¹ (hình QAA).',
            r'\begin{aligned}a_{dg}(412)&=a_{dg}(443)\,e^{S\times31}\\ &=0.0421\,\mathrm{m^{-1}}\ (S=0.024),\qquad 0.0318\,\mathrm{m^{-1}}\ (S=0.015)\end{aligned}',
            'The spectrum is\n\n'
            r'$$a_{dg}(\lambda)=a_{dg}(443)\,\exp\left[-S(\lambda-443)\right]$$' '\n\n'
            'At 412 nm the difference is\n\n'
            r'$$\lambda-443=-31\,\mathrm{nm}$$' '\n\n'
            'so the exponent is +31 S, and\n\n'
            r'$$\begin{aligned}\exp(31\times0.024)&=\exp(0.744)=2.104\\ \exp(31\times0.015)&=\exp(0.465)=1.592\end{aligned}$$' '\n\n'
            'Multiply by 0.020:\n\n'
            r'$$\begin{aligned}a_{dg}(412)&=0.020\times2.104=0.0421\,\mathrm{m^{-1}}\\ a_{dg}(412)&=0.020\times1.592=0.0318\,\mathrm{m^{-1}}\end{aligned}$$' '\n\n'
            'The choice of the slope changes the result by 32 percent.',
            'Phổ là\n\n'
            r'$$a_{dg}(\lambda)=a_{dg}(443)\,\exp\left[-S(\lambda-443)\right]$$' '\n\n'
            'Ở 412 nm hiệu là\n\n'
            r'$$\lambda-443=-31\,\mathrm{nm}$$' '\n\n'
            'nên số mũ là +31 S, và\n\n'
            r'$$\begin{aligned}\exp(31\times0.024)&=\exp(0.744)=2.104\\ \exp(31\times0.015)&=\exp(0.465)=1.592\end{aligned}$$' '\n\n'
            'Nhân 0,020:\n\n'
            r'$$\begin{aligned}a_{dg}(412)&=0.020\times2.104=0.0421\,\mathrm{m^{-1}}\\ a_{dg}(412)&=0.020\times1.592=0.0318\,\mathrm{m^{-1}}\end{aligned}$$' '\n\n'
            'Việc chọn độ dốc làm kết quả đổi 32 phần trăm.',
            chk=['close(0.020*exp(0.024*31), 0.0421, 0.0001)', 'close(0.020*exp(0.015*31), 0.0318, 0.0001)', 'close(exp(0.024*31)/exp(0.015*31), 1.32, 0.01)']),
         E('What is the difference in method between QAA and GIOP?',
           'QAA và GIOP khác nhau về phương pháp ở điểm nào?',
           ('QAA: an analytical chain of steps with empirical relations. GIOP: a numerical optimisation that fits the reflectance spectrum with predefined spectral shapes.',
            'QAA: một chuỗi bước giải tích có các quan hệ kinh nghiệm. GIOP: một tối ưu số khớp phổ hệ số phản xạ với các dạng phổ định trước.'),
           'See the two flow charts of the slide.',
           'Xem hai lưu đồ của slide.')]),
    S(8, ('Detecting particulate organic carbon', 'Phát hiện carbon hữu cơ dạng hạt'),
      'The same two-step method as in the remote-sensing lecture. First the particulate backscattering is retrieved from the reflectance (Loisel and Stramski, 2000). '
      'The red box warns that there are not enough data for a robust relation between backscattering and carbon at global scale, so the second step goes through the particulate scattering (Twardowski et al., 2001) and then to carbon (Loisel and Stramski, 2002; Stramska et al., 2005). '
      'The graph at the right shows the linear relations between carbon and the beam attenuation of particles at 660 nm.',
      'Cùng phương pháp hai bước như trong bài viễn thám. Trước hết tán xạ ngược của hạt được tìm từ hệ số phản xạ (Loisel và Stramski, 2000). '
      'Khung đỏ cảnh báo rằng chưa đủ dữ liệu để có quan hệ vững giữa tán xạ ngược và carbon ở thang toàn cầu, nên bước hai đi qua tán xạ của hạt (Twardowski và cộng sự, 2001) rồi tới carbon (Loisel và Stramski, 2002; Stramska và cộng sự, 2005). '
      'Đồ thị bên phải cho các quan hệ tuyến tính giữa carbon và hệ số suy giảm chùm của hạt ở 660 nm.', v=2),
    S(9, ('Chlorophyll: the historical product', 'Chlorophyll: sản phẩm lịch sử'),
      'A global map of SeaWiFS chlorophyll: low in the subtropical gyres (blue), high at high latitudes, along the coasts and in the equatorial upwellings (green to red). '
      'Use it to remind the class that this is the product that started ocean colour and the one most users still need.',
      'Bản đồ chlorophyll toàn cầu của SeaWiFS: thấp ở các vòng hoàn lưu cận nhiệt đới (xanh lam), cao ở vĩ độ cao, dọc bờ biển và ở các vùng nước trồi xích đạo (xanh lục đến đỏ). '
      'Dùng nó để nhắc lớp rằng đây là sản phẩm đã khai sinh ra màu đại dương và là sản phẩm nhiều người dùng vẫn cần nhất.', v=2),
    S(10, ('Reflectance spectra for different chlorophyll', 'Phổ hệ số phản xạ với các nồng độ chlorophyll khác nhau'),
      'The graph gives the reflectance on a logarithmic axis between 400 and 700 nm for chlorophyll concentrations from about 0.07 to 8.7 mg m⁻³ (the labels on the curves). The question mark invites the class to describe what changes. '
      'The answer: the blue part falls as chlorophyll increases, the green part rises slightly, and there is a wavelength near which the curves cross; the next slide names it.',
      'Đồ thị cho hệ số phản xạ trên trục logarit từ 400 đến 700 nm với nồng độ chlorophyll từ khoảng 0,07 đến 8,7 mg m⁻³ (các nhãn trên đường cong). Dấu chấm hỏi mời lớp mô tả điều gì thay đổi. '
      'Đáp án: phần lam giảm khi chlorophyll tăng, phần lục tăng nhẹ, và có một bước sóng gần đó các đường cong cắt nhau; slide sau đặt tên cho nó.', v=2,
      ex=[E('Describe how the reflectance spectrum changes between the lowest and the highest chlorophyll of the figure.',
            'Mô tả phổ hệ số phản xạ thay đổi thế nào giữa chlorophyll thấp nhất và cao nhất của hình.',
            ('The blue reflectance drops strongly, the green reflectance rises, the maximum moves from the blue toward the green and the spectrum looks greener.',
             'Hệ số phản xạ vùng lam giảm mạnh, vùng lục tăng, cực đại dịch từ lam về phía lục và phổ trông lục hơn.'),
            'Chlorophyll absorbs blue light, so less blue comes back.',
            'Chlorophyll hấp thụ ánh sáng lam nên ít ánh sáng lam quay lại hơn.')]),
    S(11, ('The hinge point and the OC4 algorithm', 'Điểm bản lề và thuật toán OC4'),
      'Left: reflectance spectra in which the curves pivot around a hinge point (between about 500 and 560 nm; the figure does not give the exact value); the red arrows show the blue going down and the green going up with chlorophyll (JGR 88 dashed, present model solid). '
      'Right: the OC4 version 4 relation between chlorophyll and the maximum band ratio, the maximum of the three blue reflectances divided by the green one:\n\n'
      r'$$R=\frac{\max\left[R_{rs}(443),R_{rs}(490),R_{rs}(510)\right]}{R_{rs}(555)}$$' '\n\n'
      'The ratio is large (toward 10) in clear water and small (near 1) in productive water, and the colour scale gives the relative frequency of the 2804 points.\n\n'
      'Since the 555 nm band lies close to the hinge, dividing by it cancels common errors and leaves the change due to chlorophyll.',
      'Trái: các phổ hệ số phản xạ trong đó các đường cong xoay quanh một điểm bản lề (khoảng giữa 500 và 560 nm; hình không cho giá trị chính xác); các mũi tên đỏ cho thấy vùng lam đi xuống và vùng lục đi lên theo chlorophyll (JGR 88 nét đứt, mô hình hiện tại nét liền). '
      'Phải: quan hệ OC4 phiên bản 4 giữa chlorophyll và tỉ số băng cực đại, cực đại của ba hệ số phản xạ vùng lam chia cho hệ số phản xạ vùng lục:\n\n'
      r'$$R=\frac{\max\left[R_{rs}(443),R_{rs}(490),R_{rs}(510)\right]}{R_{rs}(555)}$$' '\n\n'
      'Tỉ số lớn (về phía 10) ở nước trong và nhỏ (gần 1) ở nước giàu sinh khối, và thang màu cho tần suất tương đối của 2804 điểm.\n\n'
      'Vì băng 555 nm nằm gần điểm bản lề, chia cho nó triệt tiêu sai số chung và giữ lại thay đổi do chlorophyll.', v=3,
      why=('OC4 is the algorithm used for the standard chlorophyll product of several sensors; it is the reference band-ratio algorithm that the later slides build on.',
           'OC4 là thuật toán dùng cho sản phẩm chlorophyll chuẩn của nhiều cảm biến; đây là thuật toán tỉ số băng tham chiếu mà các slide sau dựa vào.'),
      eq=['oc4'],
      ex=[E('Use the SeaWiFS OC4 polynomial with the coefficients\n\n'
            r'$$\begin{aligned}a_0&=0.32814,& a_1&=-3.20725,& a_2&=3.22969\\ a_3&=-1.36769,& a_4&=-0.81739\end{aligned}$$' '\n\n'
            'for a maximum band ratio of 5.',
            'Dùng đa thức OC4 của SeaWiFS với các hệ số\n\n'
            r'$$\begin{aligned}a_0&=0.32814,& a_1&=-3.20725,& a_2&=3.22969\\ a_3&=-1.36769,& a_4&=-0.81739\end{aligned}$$' '\n\n'
            'cho tỉ số băng cực đại bằng 5.',
            r'\begin{aligned}X&=\log_{10}5=0.699\\ \mathrm{CHL}&=10^{\,a_0+a_1X+a_2X^{2}+a_3X^{3}+a_4X^{4}}=0.10\,\mathrm{mg\,m^{-3}}\end{aligned}',
            'For the value\n\n'
            r'$$X=0.69897$$' '\n\n'
            'the five terms of the exponent and the result are\n\n'
            r'$$\begin{aligned}\text{terms}&=0.32814,\ -2.24174,\ +1.57787,\ -0.46705,\ -0.19511\\ \text{sum}&=-0.99789\\ \mathrm{CHL}&=10^{-0.99789}=0.1005\,\mathrm{mg\,m^{-3}}\end{aligned}$$' '\n\n'
            'This is very clear water.',
            'Với giá trị\n\n'
            r'$$X=0.69897$$' '\n\n'
            'năm số hạng của số mũ và kết quả là\n\n'
            r'$$\begin{aligned}\text{terms}&=0.32814,\ -2.24174,\ +1.57787,\ -0.46705,\ -0.19511\\ \text{sum}&=-0.99789\\ \mathrm{CHL}&=10^{-0.99789}=0.1005\,\mathrm{mg\,m^{-3}}\end{aligned}$$' '\n\n'
            'Đây là nước rất trong.',
            chk='close(10**(0.32814-3.20725*log10(5)+3.22969*log10(5)**2-1.36769*log10(5)**3-0.81739*log10(5)**4), 0.1005, 0.0005)'),
         E('Why is the 555 nm band used in the denominator?',
           'Vì sao băng 555 nm được dùng ở mẫu số?',
           ('It lies close to the hinge point of the spectra, where the reflectance hardly depends on chlorophyll, so it acts as a stable reference.',
            'Nó nằm gần điểm bản lề của các phổ, nơi hệ số phản xạ hầu như không phụ thuộc chlorophyll, nên làm tham chiếu ổn định.'),
           'The slide calls it the hinge point.',
           'Slide gọi nó là điểm bản lề.')]),
    S(12, ('Which band is the maximum in OC4?', 'Băng nào là cực đại trong OC4?'),
      'Four scatter plots of chlorophyll against the ratio, on logarithmic axes, with the OC4 version 6 curve and 7959 points in panel (a). The other panels colour the subset in which the maximum is the 443 nm band (b, 3060 points), '
      'the 490 nm band (c, 1951 points) or the 510 nm band (d, 2948 points). The maximum is the 443 nm band in clear water (large ratio, low chlorophyll, the right end of the axis, where the previous slide writes "Clear water"), '
      'and the 510 nm band in the more productive water (ratio near 1). The OC4 name comes from the four bands: three blues and one green.',
      'Bốn biểu đồ phân tán của chlorophyll theo tỉ số, trên các trục logarit, với đường OC4 phiên bản 6 và 7959 điểm ở ô (a). Các ô còn lại tô màu tập con mà cực đại là băng 443 nm (b, 3060 điểm), '
      'băng 490 nm (c, 1951 điểm) hoặc băng 510 nm (d, 2948 điểm). Cực đại là băng 443 nm ở nước trong (tỉ số lớn, chlorophyll thấp, đầu bên phải của trục, nơi slide trước ghi “Clear water”), '
      'và là băng 510 nm ở nước giàu sinh khối hơn (tỉ số gần 1). Tên OC4 đến từ bốn băng: ba băng lam và một băng lục.', v=3,
      ex=[E('Check that the three subsets of panels (b), (c) and (d) add up to the 7959 points of panel (a), and find the share of each.',
            'Kiểm tra ba tập con ở các ô (b), (c) và (d) cộng lại bằng 7959 điểm của ô (a), và tìm tỉ lệ của mỗi tập.',
            r'\begin{aligned}3060+1951+2948&=7959\\ \text{shares}&=38.4\%,\ 24.5\%,\ 37.0\%\end{aligned}',
            'Add the three subsets:\n\n'
            r'$$\begin{aligned}3060+1951&=5011\\ 5011+2948&=7959\end{aligned}$$' '\n\n'
            'This equals N of panel (a). The shares are\n\n'
            r'$$\frac{3060}{7959}=0.3845,\qquad \frac{1951}{7959}=0.2451,\qquad \frac{2948}{7959}=0.3704$$',
            'Cộng ba tập con:\n\n'
            r'$$\begin{aligned}3060+1951&=5011\\ 5011+2948&=7959\end{aligned}$$' '\n\n'
            'Bằng N của ô (a). Các tỉ lệ là\n\n'
            r'$$\frac{3060}{7959}=0.3845,\qquad \frac{1951}{7959}=0.2451,\qquad \frac{2948}{7959}=0.3704$$',
            chk=['3060+1951+2948 == 7959', 'close(3060/7959, 0.3845, 0.0001) and close(1951/7959, 0.2451, 0.0001) and close(2948/7959, 0.3704, 0.0001)'])]),
    S(13, ('Alternative algorithms with neural networks', 'Các thuật toán thay thế bằng mạng nơ-ron'),
      'Three ways to estimate chlorophyll are drawn as block diagrams. 1: OC3, with the band-ratio variable\n\n'
      r'$$X=\log_{10}\frac{\max\left[R_{rs}(443),R_{rs}(488)\right]}{R_{rs}(547)}$$' '\n\n'
      'followed by a fourth-order polynomial in X. '
      '2: a neural network that takes the reflectance spectrum and returns chlorophyll. 3: a neural network that takes the reflectance together with the IOPs (backscattering of particles at 443 nm, absorption of phytoplankton, of dissolved matter) and returns chlorophyll. '
      'Both networks are trained on the NOMAD data set (Ioannou et al., 2011, 2013).',
      'Ba cách ước lượng chlorophyll được vẽ thành sơ đồ khối. 1: OC3, với biến tỉ số băng\n\n'
      r'$$X=\log_{10}\frac{\max\left[R_{rs}(443),R_{rs}(488)\right]}{R_{rs}(547)}$$' '\n\n'
      'rồi đa thức bậc bốn theo X. '
      '2: một mạng nơ-ron nhận phổ hệ số phản xạ và cho chlorophyll. 3: một mạng nơ-ron nhận hệ số phản xạ cùng với các IOP (tán xạ ngược của hạt ở 443 nm, hấp thụ của thực vật phù du, của chất hòa tan) và cho chlorophyll. '
      'Cả hai mạng được huấn luyện trên bộ dữ liệu NOMAD (Ioannou và cộng sự, 2011, 2013).', v=2,
      ex=[E('Give the inputs of the three algorithms of the slide.',
            'Nêu đầu vào của ba thuật toán trong slide.',
            ('OC3: the maximum of Rrs(443), Rrs(488) over Rrs(547). NN: the reflectance spectrum. IOP+Rrs NN: the reflectance plus bbp(443), aph(443), adg(443).',
             'OC3: cực đại của Rrs(443), Rrs(488) trên Rrs(547). NN: phổ hệ số phản xạ. IOP+Rrs NN: hệ số phản xạ cộng bbp(443), aph(443), adg(443).'),
            'Read the three blocks.',
            'Đọc ba khối.')]),
]
