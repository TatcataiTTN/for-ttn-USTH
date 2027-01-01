# -*- coding: utf-8 -*-
"""Walkthrough BO2: Bio-optical models slides 14-18 (validation and practice)."""
from walk_lib import S, E

LECTURE = dict(
    title=('Validation and practice', 'Kiểm định và thực hành'),
    intro=('The last five slides of the bio-optical lecture are about trusting a product: the end-to-end validation with its error in logarithmic units, the strategy for developing a model and the bands of each sensor, '
           'the need for in-situ measurements, the matchup search of the SeaBASS database with its criteria and flags, and the water indices that a student can compute from a Landsat-8 image. '
           'Plan: slides 14–15 in 15 minutes, slides 16–17 in 15 minutes, slide 18 in 10 minutes.',
           'Năm slide cuối của bài quang sinh học nói về việc tin vào một sản phẩm: kiểm định đầu cuối với sai số theo đơn vị logarit, chiến lược phát triển mô hình và các băng của từng cảm biến, '
           'nhu cầu đo tại chỗ, tìm matchup trong cơ sở dữ liệu SeaBASS với các tiêu chí và cờ, và các chỉ số nước mà sinh viên có thể tính từ ảnh Landsat-8. '
           'Kế hoạch dạy: slide 14–15 trong 15 phút, slide 16–17 trong 15 phút, slide 18 trong 10 phút.'),
    books='Gregg and Casey (2004), Remote Sensing of Environment 93; Bailey and Werdell (2006); McFeeters (1996); Xu (2006)',
)

SLIDES = [
    S(14, ('End-to-end validation', 'Kiểm định đầu cuối'),
      'End-to-end validation compares the satellite retrievals with coincident field data in a matchup exercise. The map shows the global distribution of the SeaWiFS and in-situ matchup points; the scatter plot compares the in-situ chlorophyll with the SeaWiFS chlorophyll on logarithmic axes. '
      'The error is written in red: the root-mean-square error in log units is 0.31 (Gregg and Casey, 2004). Two warnings from the slide: such comparisons will never be perfect, they compare two different kinds of measurement, because a point measurement is compared with a pixel of a kilometre; and it is more complex in coastal waters.',
      'Kiểm định đầu cuối so sánh các kết quả suy ra từ vệ tinh với dữ liệu thực địa trùng thời điểm trong một bài tập matchup. Bản đồ cho thấy phân bố toàn cầu của các điểm matchup SeaWiFS và tại chỗ; biểu đồ phân tán so sánh chlorophyll tại chỗ với chlorophyll SeaWiFS trên các trục logarit. '
      'Sai số được viết màu đỏ: sai số căn quân phương theo đơn vị logarit là 0,31 (Gregg và Casey, 2004). Hai cảnh báo của slide: các so sánh như vậy không bao giờ hoàn hảo, vì phải so sánh hai thứ không cùng loại, một phép đo điểm với một điểm ảnh một kilômét; và ở vùng ven bờ phức tạp hơn.', v=3,
      eq=['rmslog'],
      ex=[E('Interpret an RMS log error of 0.31 as a factor.',
            'Diễn giải sai số RMS logarit 0,31 thành một hệ số.',
            r'10^{0.31}=2.04',
            'The error is in log10 units, so a typical satellite value lies above or below the in-situ value by the factor\n\n'
            r'$$10^{0.31}=2.04$$' '\n\n'
            'which is about a factor of two.',
            'Sai số tính theo log10 nên giá trị vệ tinh điển hình lệch trên hoặc dưới giá trị tại chỗ một hệ số\n\n'
            r'$$10^{0.31}=2.04$$' '\n\n'
            'tức khoảng gấp đôi.',
            chk='close(10**0.31, 2.04, 0.005)'),
         E('Four matchups give satellite chlorophyll of 0.5, 1.2, 0.3 and 2.0 and in-situ chlorophyll of 0.4, 1.0, 0.5 and 1.5 mg m⁻³. Compute the RMS error in log10 units.',
           'Bốn matchup cho chlorophyll vệ tinh 0,5; 1,2; 0,3 và 2,0 và chlorophyll tại chỗ 0,4; 1,0; 0,5 và 1,5 mg m⁻³. Tính sai số RMS theo đơn vị log10.',
           r'\mathrm{RMSE_{log}}=\sqrt{\frac{1}{4}\sum\left[\log_{10}(\text{sat})-\log_{10}(\text{in situ})\right]^{2}}=0.142',
           'The four log differences, their squares and the sum are\n\n'
           r'$$\begin{aligned}d_i&=\log_{10}(\text{sat}_i)-\log_{10}(\text{in situ}_i)=+0.0969,\ +0.0792,\ -0.2218,\ +0.1249\\ d_i^{2}&=0.00939,\ 0.00627,\ 0.04920,\ 0.01560\\ \sum d_i^{2}&=0.08046\end{aligned}$$' '\n\n'
           'Divide by 4 and take the square root:\n\n'
           r'$$\mathrm{RMSE_{log}}=\sqrt{\frac{0.08046}{4}}=\sqrt{0.02012}=0.1419$$' '\n\n'
           'This is a factor of\n\n'
           r'$$10^{0.142}=1.39$$',
           'Bốn hiệu logarit, bình phương của chúng và tổng là\n\n'
           r'$$\begin{aligned}d_i&=\log_{10}(\text{sat}_i)-\log_{10}(\text{in situ}_i)=+0.0969,\ +0.0792,\ -0.2218,\ +0.1249\\ d_i^{2}&=0.00939,\ 0.00627,\ 0.04920,\ 0.01560\\ \sum d_i^{2}&=0.08046\end{aligned}$$' '\n\n'
           'Chia 4 rồi lấy căn:\n\n'
           r'$$\mathrm{RMSE_{log}}=\sqrt{\frac{0.08046}{4}}=\sqrt{0.02012}=0.1419$$' '\n\n'
           'Tức là hệ số\n\n'
           r'$$10^{0.142}=1.39$$',
           chk=['close(sqrt(sum((log10(s)-log10(i))**2 for s, i in zip([0.5,1.2,0.3,2.0],[0.4,1.0,0.5,1.5]))/4), 0.1419, 0.0001)', 'close(10**0.1419, 1.386, 0.001)']),
         E('Why are the matchup comparisons "apples and oranges"?',
           'Vì sao các so sánh matchup là “táo với cam”?',
           ('A ship sample is a point measurement at one time; a satellite pixel is an average over about a kilometre, with a different time and depth of sensing.',
            'Mẫu trên tàu là phép đo điểm ở một thời điểm; điểm ảnh vệ tinh là trung bình trên khoảng một kilômét, với thời điểm và độ sâu cảm nhận khác.'),
           'Differences in scale, time and depth always remain, even for a perfect algorithm.',
           'Sự khác nhau về thang, thời gian và độ sâu luôn còn, kể cả với thuật toán hoàn hảo.')]),
    S(15, ('General strategy of model development', 'Chiến lược chung phát triển mô hình'),
      'The plot shows reflectance spectra from 400 to 800 nm with the spectral bands of the sensors drawn as coloured bars: MERIS, MODIS and VIIRS, SeaWiFS and CZCS. At the top, in black, the products that each part of the spectrum helps to retrieve: '
      'coloured dissolved matter and chlorophyll in the blue, pigments and turbidity, total suspended matter, chlorophyll with red-edge fluorescence, and the atmospheric correction in the near infrared.\n\n'
      'So a model is built for a given sensor, so the choice of bands decides which products are possible. A sensor with more bands, such as MERIS, can resolve more.',
      'Đồ thị cho các phổ hệ số phản xạ từ 400 đến 800 nm với các băng phổ của cảm biến vẽ thành các thanh màu: MERIS, MODIS và VIIRS, SeaWiFS và CZCS. Phía trên, chữ đen, là các sản phẩm mà mỗi đoạn phổ giúp tìm: '
      'chất hòa tan có màu và chlorophyll ở vùng lam, sắc tố và độ đục, tổng chất lơ lửng, chlorophyll với huỳnh quang gờ đỏ, và hiệu chỉnh khí quyển ở cận hồng ngoại.\n\n'
      'Vì vậy mô hình được xây cho một cảm biến nhất định, nên việc chọn băng quyết định sản phẩm nào khả thi. Cảm biến có nhiều băng hơn, như MERIS, phân giải được nhiều hơn.', v=3,
      ex=[E('Why does a sensor with more bands in the red and near infrared allow more products, and which products does the slide mention in that range?',
            'Vì sao cảm biến có nhiều băng hơn ở vùng đỏ và cận hồng ngoại cho phép nhiều sản phẩm hơn, và slide nêu những sản phẩm nào ở vùng đó?',
            ('The extra bands resolve narrow features (the red-edge fluorescence, the sediment signal) and help the atmospheric correction; the slide mentions chlorophyll with red-edge fluorescence, total suspended matter and the atmospheric correction.',
             'Các băng thêm phân giải được các nét hẹp (huỳnh quang gờ đỏ, tín hiệu trầm tích) và giúp hiệu chỉnh khí quyển; slide nêu chlorophyll với huỳnh quang gờ đỏ, tổng chất lơ lửng và hiệu chỉnh khí quyển.'),
            'Read the black labels above the spectra.',
            'Đọc các nhãn đen phía trên các phổ.')]),
    S(16, ('In-situ measurements are essential', 'Đo tại chỗ là thiết yếu'),
      'A collage of the means of in-situ observation: laboratory work, instruments deployed from a pier and from a boat, a ship, a glider and a sampling rosette. '
      'Without field data there is nothing to develop an algorithm on and nothing to validate it against; the slide stresses it.',
      'Một ảnh ghép các phương tiện quan trắc tại chỗ: làm việc trong phòng thí nghiệm, thiết bị thả từ cầu tàu và từ thuyền, một con tàu, một glider và giàn lấy mẫu. '
      'Không có dữ liệu thực địa thì không có gì để phát triển thuật toán và không có gì để kiểm định; slide nhấn mạnh điều đó.', v=2,
      ex=[E('Give two roles of the in-situ measurements in the life of an algorithm.',
            'Nêu hai vai trò của các phép đo tại chỗ trong vòng đời của một thuật toán.',
            ('They provide the data to develop the model (the 70 percent) and the independent data to validate it and to build the matchups (the 30 percent and the matchups).',
             'Chúng cung cấp dữ liệu để phát triển mô hình (70 phần trăm) và dữ liệu độc lập để kiểm định và lập matchup (30 phần trăm và các matchup).'),
            'Refer to slide 5.',
            'Tham chiếu slide 5.')]),
    S(17, ('SeaBASS: searching for matchups', 'SeaBASS: tìm matchup'),
      'The screenshot is the satellite validation search of the NASA SeaBASS database (Bailey and Werdell, 2006). The three red circles are the three groups of settings: the sensor selection (here Aqua), the exclusion criteria and the products. '
      'The settings in the form are: at least 50 percent of valid pixels in the box, Sun zenith angle at most 75 degrees, satellite zenith angle at most 60 degrees, time difference at most 3 hours, coefficient of variation at most 0.15, '
      'difference between measured and modelled irradiance at most 20 percent, wind speed at most 35 m/s. '
      'The table at the top right lists the flags: LAND, HIGLINT, HILT, STRAYLIGHT, CLDICE, ATMFAIL, LOWLW, NAVFAIL and NAVWARN, each of which says why a pixel is not reliable.',
      'Ảnh chụp là phần tìm kiếm kiểm định vệ tinh của cơ sở dữ liệu SeaBASS của NASA (Bailey và Werdell, 2006). Ba vòng tròn đỏ là ba nhóm thiết lập: chọn cảm biến (ở đây là Aqua), tiêu chí loại trừ và các sản phẩm. '
      'Các thiết lập trong biểu mẫu là: ít nhất 50 phần trăm điểm ảnh hợp lệ trong ô, góc thiên đỉnh Mặt Trời tối đa 75 độ, góc thiên đỉnh vệ tinh tối đa 60 độ, chênh lệch thời gian tối đa 3 giờ, hệ số biến thiên tối đa 0,15, '
      'chênh lệch giữa độ rọi đo và độ rọi mô hình tối đa 20 phần trăm, tốc độ gió tối đa 35 m/s. '
      'Bảng ở trên bên phải liệt kê các cờ: LAND, HIGLINT, HILT, STRAYLIGHT, CLDICE, ATMFAIL, LOWLW, NAVFAIL và NAVWARN, mỗi cờ cho biết vì sao một điểm ảnh không đáng tin.', v=3,
      why=('These limits make a matchup trustworthy: the satellite pixel and the ship must see the same water, at nearly the same time, under acceptable viewing conditions.',
           'Các giới hạn này làm cho một cặp matchup đáng tin: điểm ảnh vệ tinh và tàu phải thấy cùng một khối nước, gần cùng thời điểm, trong điều kiện quan sát chấp nhận được.'),
      ex=[E('A ship measured chlorophyll at 10:15. Which satellite overpasses are acceptable if the time difference must not exceed 3 hours?',
            'Một tàu đo chlorophyll lúc 10:15. Những lượt vệ tinh bay qua nào chấp nhận được nếu chênh lệch thời gian không được vượt quá 3 giờ?',
            r'07{:}15\ \text{to}\ 13{:}15',
            'Subtract and add 3 hours to 10:15:\n\n'
            r'$$\begin{aligned}10{:}15-3\,\mathrm{h}&=07{:}15\\ 10{:}15+3\,\mathrm{h}&=13{:}15\end{aligned}$$' '\n\n'
            'An overpass at 13:30 would be rejected.',
            'Trừ và cộng 3 giờ vào 10:15:\n\n'
            r'$$\begin{aligned}10{:}15-3\,\mathrm{h}&=07{:}15\\ 10{:}15+3\,\mathrm{h}&=13{:}15\end{aligned}$$' '\n\n'
            'Lượt bay lúc 13:30 sẽ bị loại.',
            chk=['10*60+15-3*60 == 7*60+15', '10*60+15+3*60 == 13*60+15']),
         E('Match three flags with their meaning: CLDICE, ATMFAIL, LOWLW.',
           'Nối ba cờ với ý nghĩa của chúng: CLDICE, ATMFAIL, LOWLW.',
           ('CLDICE: probable cloud or ice contamination. ATMFAIL: the atmospheric correction failed. LOWLW: very low water-leaving radiance.',
            'CLDICE: có thể bị mây hoặc băng nhiễm. ATMFAIL: hiệu chỉnh khí quyển thất bại. LOWLW: độ chói rời mặt nước rất thấp.'),
           'Table of flags at the top right of the slide.',
           'Bảng các cờ ở góc trên bên phải của slide.'),
         E('Why is the Sun zenith angle limited to 75 degrees and the satellite zenith angle to 60 degrees?',
           'Vì sao góc thiên đỉnh Mặt Trời bị giới hạn ở 75 độ và góc thiên đỉnh vệ tinh ở 60 độ?',
           ('At large angles the path through the atmosphere is long (the atmospheric correction is less certain) and the glint and the pixel size are larger.',
            'Ở góc lớn, đường đi qua khí quyển dài (hiệu chỉnh khí quyển kém chắc chắn hơn), ánh chói và kích thước điểm ảnh lớn hơn.'),
           'Our reading of the reason; the slide only gives the limits.',
           'Đây là cách chúng tôi lý giải; slide chỉ cho các giới hạn.')]),
    S(18, ('Water indices: NDWI and MNDWI', 'Chỉ số nước: NDWI và MNDWI'),
      'A practical addition: ratios of Landsat-8 bands that separate water from land. NDWI of McFeeters (1996) is green minus near infrared over green plus near infrared, bands B3 and B5:\n\n'
      r'$$\mathrm{NDWI}=\frac{B_3-B_5}{B_3+B_5}$$' '\n\n'
      'Water is typically above zero, but the threshold depends on the scene. '
      'MNDWI of Xu (2006) uses the shortwave infrared band B6 instead of B5:\n\n'
      r'$$\mathrm{MNDWI}=\frac{B_3-B_6}{B_3+B_6}$$' '\n\n'
      'It is more robust against built-up areas and suspended sediment. '
      'An even simpler test is to threshold the near-infrared or SWIR reflectance, since water absorbs strongly there: in clear water the NIR reflectance is near zero; in turbid coastal water the NIR is no longer negligible and MNDWI or a SWIR threshold works better.',
      'Một bổ sung thực hành: tỉ số của các băng Landsat-8 tách nước khỏi đất liền. NDWI của McFeeters (1996) là (lục trừ cận hồng ngoại) chia (lục cộng cận hồng ngoại), các băng B3 và B5:\n\n'
      r'$$\mathrm{NDWI}=\frac{B_3-B_5}{B_3+B_5}$$' '\n\n'
      'Nước thường lớn hơn không, nhưng ngưỡng phụ thuộc cảnh. '
      'MNDWI của Xu (2006) dùng băng hồng ngoại sóng ngắn B6 thay cho B5:\n\n'
      r'$$\mathrm{MNDWI}=\frac{B_3-B_6}{B_3+B_6}$$' '\n\n'
      'Chỉ số này bền hơn với khu xây dựng và trầm tích lơ lửng. '
      'Phép thử còn đơn giản hơn là đặt ngưỡng cho hệ số phản xạ cận hồng ngoại hoặc hồng ngoại sóng ngắn, vì nước hấp thụ mạnh ở đó: ở nước trong, phản xạ cận hồng ngoại gần bằng không; ở nước đục ven bờ, cận hồng ngoại không còn nhỏ và MNDWI hoặc ngưỡng hồng ngoại sóng ngắn hiệu quả hơn.', v=2,
      eq=['ndwi'],
      ex=[E('A pixel has reflectances of 0.10 (B3, green), 0.03 (B5, near infrared) and 0.02 (B6, SWIR1). Compute NDWI and MNDWI.',
            'Một điểm ảnh có hệ số phản xạ 0,10 (B3, lục), 0,03 (B5, cận hồng ngoại) và 0,02 (B6, SWIR1). Tính NDWI và MNDWI.',
            r'\begin{aligned}\mathrm{NDWI}&=\frac{0.10-0.03}{0.10+0.03}=0.54\\ \mathrm{MNDWI}&=\frac{0.10-0.02}{0.10+0.02}=0.67\end{aligned}',
            'Substitute the reflectances:\n\n'
            r'$$\begin{aligned}\mathrm{NDWI}&=\frac{0.07}{0.13}=0.538\\ \mathrm{MNDWI}&=\frac{0.08}{0.12}=0.667\end{aligned}$$' '\n\n'
            'Both are above zero: the pixel is water.',
            'Thay các hệ số phản xạ:\n\n'
            r'$$\begin{aligned}\mathrm{NDWI}&=\frac{0.07}{0.13}=0.538\\ \mathrm{MNDWI}&=\frac{0.08}{0.12}=0.667\end{aligned}$$' '\n\n'
            'Cả hai lớn hơn không: điểm ảnh là nước.',
            chk=['close((0.10-0.03)/(0.10+0.03), 0.538, 0.001)', 'close((0.10-0.02)/(0.10+0.02), 0.667, 0.001)']),
         E('In a turbid coastal water the NIR reflectance is 0.08 instead of 0.03 (green and SWIR as before). Recompute both indices and say which still identifies water better.',
           'Ở nước ven bờ đục, hệ số phản xạ NIR là 0,08 thay vì 0,03 (lục và SWIR như trước). Tính lại cả hai chỉ số và cho biết chỉ số nào còn nhận ra nước tốt hơn.',
           r'\begin{aligned}\mathrm{NDWI}&=\frac{0.10-0.08}{0.18}=0.11\\ \mathrm{MNDWI}&=0.67\end{aligned}',
           'Recompute with the new NIR reflectance:\n\n'
           r'$$\begin{aligned}\mathrm{NDWI}&=\frac{0.02}{0.18}=0.111\\ \mathrm{MNDWI}&=\frac{0.08}{0.12}=0.667\end{aligned}$$' '\n\n'
           'NDWI drops close to zero and the pixel could be taken for land with a stricter threshold. MNDWI does not use the NIR and stays at 0.667. In turbid water MNDWI is the more robust index, as the slide says.',
           'Tính lại với hệ số phản xạ NIR mới:\n\n'
           r'$$\begin{aligned}\mathrm{NDWI}&=\frac{0.02}{0.18}=0.111\\ \mathrm{MNDWI}&=\frac{0.08}{0.12}=0.667\end{aligned}$$' '\n\n'
           'NDWI giảm gần về không và điểm ảnh có thể bị coi là đất với ngưỡng chặt hơn. MNDWI không dùng NIR và giữ 0,667. Ở nước đục MNDWI bền hơn, như slide nói.',
           chk=['close((0.10-0.08)/(0.10+0.08), 0.111, 0.001)', 'close((0.10-0.02)/(0.10+0.02), 0.667, 0.001)'])]),
]
