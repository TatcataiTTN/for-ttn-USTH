# -*- coding: utf-8 -*-
"""Walkthrough RS4: RS intro pages 33-50 (polarisation, directionality and altimetry)."""
from walk_lib import S, E

LECTURE = dict(
    title=('Polarisation and altimetry', 'Phân cực và đo cao vệ tinh'),
    intro=('Pages 33 to 50 add two complementary sources of information. The first is polarisation and multi-angle viewing, with the POLDER instrument: cloud phase, aerosols and polarised ocean colour. '
           'The second is radar altimetry: sea surface height, the choice of orbit and frequency, the position of the satellite, the geoid and applications such as eddies and waves. The last page concludes the lecture. '
           'Plan: pages 33–43 in 35 minutes, pages 44–49 in 25 minutes, page 50 in 5 minutes.',
           'Các trang 33 đến 50 thêm hai nguồn thông tin bổ sung. Nguồn thứ nhất là phân cực và quan sát đa góc, với thiết bị POLDER: pha của mây, aerosol và màu đại dương phân cực. '
           'Nguồn thứ hai là đo cao bằng radar: độ cao mặt biển, việc chọn quỹ đạo và tần số, vị trí vệ tinh, geoid và các ứng dụng như xoáy nước và sóng. Trang cuối kết luận bài giảng. '
           'Kế hoạch dạy: trang 33–43 trong 35 phút, trang 44–49 trong 25 phút, trang 50 trong 5 phút.'),
    books='Ocean Optics Web Book (polarisation); Fu and Cazenave, Satellite Altimetry and Earth Sciences',
)

SLIDES = [
    S(33, ('Directionality and polarisation', 'Tính định hướng và phân cực'),
      'Kattawar’s quotation says that the effects of polarisation on our perception have been known for at least a thousand years; the pair of photographs is meant to show how polarisation changes the look of the same scene. '
      'Yet polarisation has been used in remote sensing only very recently. The point of the page: a sensor that records only the intensity discards two more pieces of information, the polarisation and the angular pattern.',
      'Câu trích của Kattawar nói rằng tác động của phân cực lên cảm nhận của ta đã được biết ít nhất một nghìn năm; cặp ảnh chụp nhằm cho thấy phân cực làm đổi diện mạo của cùng một cảnh. '
      'Vậy mà phân cực chỉ mới được dùng trong viễn thám gần đây. Ý của trang: cảm biến chỉ ghi cường độ đã bỏ đi thêm hai thông tin, phân cực và dạng phân bố theo góc.', v=2),
    S(34, ('The POLDER sensors', 'Các cảm biến POLDER'),
      'POLDER stands for polarisation and directionality of the Earth’s reflectances. It measures polarised reflectances at three polarisation angles and observes the same target from up to 14 viewing directions in a single pass. '
      'POLDER-1 flew on ADEOS in 1996 to 1997, POLDER-2 on ADEOS-2 in 2003, and each stopped after the failure of the solar panel, after 8 and 7 months. Parasol was a CNES microsatellite flying in formation with the Aqua train from March 2005.',
      'POLDER là viết tắt của phân cực và tính định hướng của phản xạ Trái Đất. Nó đo phản xạ phân cực ở ba góc phân cực và quan sát cùng một mục tiêu từ tới 14 hướng nhìn trong một lần bay qua. '
      'POLDER-1 bay trên ADEOS năm 1996 đến 1997, POLDER-2 trên ADEOS-2 năm 2003, và mỗi thiết bị ngừng sau khi tấm pin mặt trời hỏng, sau 8 và 7 tháng. Parasol là vi vệ tinh của CNES bay theo đội hình cùng đoàn Aqua từ tháng 3 năm 2005.', v=2,
      ex=[E('What are the two unique features of POLDER, and which part of the satellite failure story is common to POLDER-1 and POLDER-2?',
            'POLDER có hai đặc điểm riêng nào, và điểm chung của câu chuyện hỏng hóc của POLDER-1 và POLDER-2 là gì?',
            ('Polarised reflectance at three polarisation angles, and up to 14 viewing directions in one pass; both ended because of a solar panel failure of their platforms.',
             'Phản xạ phân cực ở ba góc phân cực và tới 14 hướng nhìn trong một lần bay; cả hai kết thúc vì tấm pin mặt trời của nền tảng bị hỏng.'),
            'Slide: three different polarisation angles; up to 14 different viewing directions; solar panel failure ended both.',
            'Slide: ba góc phân cực khác nhau; tới 14 hướng nhìn khác nhau; hỏng pin mặt trời làm kết thúc cả hai.')]),
    S(35, ('The polarisation measurement principle', 'Nguyên lý đo phân cực'),
      'A camera with a two-dimensional detector sees through a rotating wheel of filters: spectral filters at 443, 490, 565, 670, 763, 765, 865 and 910 nm and polarised filters at 443, 670 and 865 nm. '
      'The polarised filter is turned to three positions and the three measurements give the total and the polarised reflectance by Malus’s law:\n\n'
      r'$$I=I_0\cos^{2}\theta$$' '\n\n'
      'The transmitted intensity follows the square of the cosine of the angle θ between the polarisation and the filter axis.',
      'Một camera với detector hai chiều nhìn qua một bánh xe quay chứa các kính lọc: kính lọc phổ ở 443, 490, 565, 670, 763, 765, 865 và 910 nm và kính lọc phân cực ở 443, 670 và 865 nm. '
      'Kính lọc phân cực được xoay tới ba vị trí và ba phép đo cho hệ số phản xạ toàn phần và phân cực theo định luật Malus:\n\n'
      r'$$I=I_0\cos^{2}\theta$$' '\n\n'
      'Cường độ truyền qua tỉ lệ với bình phương cosin của góc θ giữa phân cực và trục của kính lọc.', v=3,
      eq=['malus'],
      ex=[E('A polariser is turned by 60 degrees from the polarisation direction of a fully polarised beam. What fraction of the intensity is transmitted?',
            'Một kính phân cực được xoay 60 độ so với phương phân cực của một chùm phân cực hoàn toàn. Phần cường độ truyền qua là bao nhiêu?',
            r'\frac{I}{I_0}=\cos^{2}60^{\circ}=0.25',
            'The cosine and its square are\n\n'
            r'$$\cos 60^{\circ}=0.5,\qquad \frac{I}{I_0}=\cos^{2}60^{\circ}=0.25$$' '\n\n'
            'One quarter of the intensity is transmitted. At 0° everything passes, at 90° nothing.',
            'Cosin và bình phương của nó là\n\n'
            r'$$\cos 60^{\circ}=0.5,\qquad \frac{I}{I_0}=\cos^{2}60^{\circ}=0.25$$' '\n\n'
            'Một phần tư cường độ truyền qua. Ở 0° tất cả đi qua, ở 90° không gì đi qua.',
            chk='close(cos(radians(60))**2, 0.25, 1e-9)')]),
    S(36, ('Multi-angle viewing', 'Quan sát đa góc'),
      'The images of the same band overlap along the track, so a target in the swath is seen several times as the satellite moves; in one pass any target is observed almost at the same time under up to 14 viewing angles. '
      'On the sketch, the viewing angle changes by a constant step between successive images, and the IFOV is drawn on the ground.',
      'Các ảnh của cùng một băng chồng lên nhau dọc theo đường bay, nên một mục tiêu trong dải quét được thấy nhiều lần khi vệ tinh chuyển động; trong một lần bay, bất kỳ mục tiêu nào cũng được quan sát gần như đồng thời dưới tới 14 góc nhìn. '
      'Trên hình phác, góc nhìn thay đổi một bước không đổi giữa các ảnh liên tiếp, và IFOV được vẽ trên mặt đất.', v=2,
      ex=[E('Why is a sensor with 14 viewing angles per pass useful for studying the directional reflectance of a target?',
            'Vì sao cảm biến có 14 góc nhìn trong một lần bay hữu ích để nghiên cứu phản xạ theo hướng của một mục tiêu?',
            ('The same target is seen almost at the same time under many geometries, so its angular pattern can be measured without waiting for the Sun, the atmosphere or the water to change.',
             'Cùng một mục tiêu được thấy gần như đồng thời dưới nhiều hình học, nên dạng phân bố theo góc đo được mà không phải chờ Mặt Trời, khí quyển hay nước thay đổi.'),
            'A sensor with one angle would need many days of different geometries, during which the scene changes.',
            'Cảm biến một góc cần nhiều ngày để có các hình học khác nhau, trong lúc đó cảnh đã thay đổi.')]),
    S(37, ('Cloud phase from polarisation', 'Pha của mây từ phân cực'),
      'On the left, the polarised radiance at 865 nm as a function of the scattering angle: liquid droplets (red) give a strong peak near 140 degrees, ice crystals (blue) give nothing of the kind. '
      'The maps on the right apply this to the whole globe and give the seasonal mean fraction of liquid cloud and of ice cloud. '
      'The physical reason: water droplets are spheres and produce a rainbow-like feature in the polarised light; ice crystals are not spheres.',
      'Bên trái là độ chói phân cực ở 865 nm theo góc tán xạ: giọt nước lỏng (đỏ) cho một đỉnh mạnh gần 140 độ, tinh thể băng (xanh) không cho gì tương tự. '
      'Các bản đồ bên phải áp dụng điều này cho toàn cầu và cho phần mây lỏng và mây băng trung bình theo mùa. '
      'Lý do vật lý: giọt nước là hình cầu và tạo ra nét giống cầu vồng trong ánh sáng phân cực; tinh thể băng không phải hình cầu.', v=2,
      ex=[E('Why does the polarised signal at about 140 degrees identify liquid cloud droplets?',
            'Vì sao tín hiệu phân cực ở khoảng 140 độ nhận ra giọt mây lỏng?',
            ('Liquid droplets are spherical and give a pronounced polarised peak (a "rainbow") near 140 degrees; non-spherical ice crystals do not.',
             'Giọt lỏng hình cầu và cho một đỉnh phân cực rõ (một “cầu vồng”) gần 140 độ; tinh thể băng không cầu thì không.'),
            'Compare the red and blue clouds of points on the figure.',
            'So sánh đám điểm đỏ và xanh trên hình.')]),
    S(38, ('Aerosols over the ocean: large and small', 'Aerosol trên đại dương: lớn và nhỏ'),
      'Two cases of total and polarised reflectance as a function of the scattering angle, at two wavelengths. Upper pair: large aerosols; the spectral signal is small and a bump near 150 degrees (the "arc") appears in the polarised reflectance. '
      'Lower pair: small aerosols; the reflectance has a strong spectral dependence and no arc. The reading: the spectral slope of the total reflectance tells the size of the particles, the arc tells that they are spherical.',
      'Hai trường hợp về hệ số phản xạ toàn phần và phân cực theo góc tán xạ, ở hai bước sóng. Cặp trên: aerosol lớn; tín hiệu theo phổ nhỏ và một gờ gần 150 độ (“cung”) xuất hiện trong phản xạ phân cực. '
      'Cặp dưới: aerosol nhỏ; phản xạ phụ thuộc phổ mạnh và không có cung. Cách đọc: độ dốc phổ của phản xạ toàn phần cho biết kích thước hạt, cung cho biết chúng hình cầu.', v=2),
    S(39, ('Aerosols over the ocean: spherical or not', 'Aerosol trên đại dương: cầu hay không cầu'),
      'The same reading with two more cases. A 150-degree arc shows large spherical particles, for example sea salt or sulphate droplets (the examples are ours, not on the slide). '
      'A small spectral effect with no arc shows non-spherical particles, for example desert dust (again our example). Spherical particles can be modelled with Mie theory; non-spherical ones need other models.',
      'Cách đọc tương tự với hai trường hợp nữa. Cung 150 độ cho thấy hạt cầu lớn, ví dụ muối biển hoặc giọt sulphate (ví dụ này của chúng tôi, không có trên slide). '
      'Hiệu ứng phổ nhỏ mà không có cung cho thấy hạt không cầu, ví dụ bụi sa mạc (cũng là ví dụ của chúng tôi). Hạt cầu mô hình hóa được bằng lý thuyết Mie; hạt không cầu cần mô hình khác.', v=2,
      ex=[E('Complete: an arc near 150 degrees in the polarised reflectance means ... ; a small spectral effect and no arc means ...',
            'Điền vào chỗ trống: cung gần 150 độ trong phản xạ phân cực nghĩa là ... ; hiệu ứng phổ nhỏ và không có cung nghĩa là ...',
            ('Large spherical particles; non-spherical particles.', 'Hạt cầu lớn; hạt không cầu.'),
            'These are the two comments written on the slides 38 and 39.',
            'Đây là hai nhận xét viết trên các slide 38 và 39.')]),
    S(40, ('Polarisation of the light from the sea', 'Phân cực của ánh sáng từ biển'),
      'Three curves of the degree of polarisation P as a function of the scattering angle for three values of the index j (the slide does not define it; it indexes the size distribution), with two refractive indices, 1.05 (typical of organic particles) and 1.26 (typical of mineral particles). '
      'Three statements to retain: P is usually largest around 90 degrees and decreases toward smaller and larger angles; P usually decreases from autotrophic to mineral particles; and P decreases when the proportion of small particles relative to large ones decreases.\n\n'
      'The conclusion: the degree of polarisation depends on size and refractive index, so it carries information on the type of particle that colour alone does not give.',
      'Ba đường cong về độ phân cực P theo góc tán xạ cho ba giá trị của chỉ số j (slide không định nghĩa; nó đánh số phân bố kích thước), với hai chiết suất, 1,05 (điển hình của hạt hữu cơ) và 1,26 (điển hình của hạt khoáng). '
      'Ba nhận định cần nhớ: P thường lớn nhất quanh 90 độ và giảm về phía góc nhỏ hơn và lớn hơn; P thường giảm từ hạt tự dưỡng sang hạt khoáng; và P giảm khi tỉ lệ hạt nhỏ so với hạt lớn giảm.\n\n'
      'Kết luận: độ phân cực phụ thuộc kích thước và chiết suất, nên mang thông tin về loại hạt mà chỉ màu không cho biết.', v=3,
      ex=[E('At which scattering angle is the degree of polarisation of marine particles usually largest?',
            'Độ phân cực của hạt biển thường lớn nhất ở góc tán xạ nào?',
            ('Around 90 degrees.', 'Quanh 90 độ.'),
            'Slide: P is usually maximum around 90 degrees and decreases toward smaller and greater angles.',
            'Slide: P thường cực đại quanh 90 độ và giảm về phía góc nhỏ hơn và lớn hơn.'),
         E('Which type of particle, organic (index 1.05) or mineral (index 1.26), gives the larger polarisation in the figure for the size class with j equal to 4?',
           'Loại hạt nào, hữu cơ (chiết suất 1,05) hay khoáng (chiết suất 1,26), cho độ phân cực lớn hơn trong hình với lớp kích thước có j bằng 4?',
           ('The organic particles (index 1.05, red curve), with a higher maximum.', 'Hạt hữu cơ (chiết suất 1,05, đường đỏ), với cực đại cao hơn.'),
           'The slide says: P usually decreases from autotrophic to mineral particles.',
           'Slide nói: P thường giảm từ hạt tự dưỡng sang hạt khoáng.')]),
    S(41, ('POLDER-2 scenes: Rio de la Plata and Barents Sea', 'Cảnh POLDER-2: Rio de la Plata và biển Barents'),
      'Two colour composites from POLDER-2: the Rio de la Plata estuary on 26 May 2003, with a red transect line, and the Barents Sea off Norway on 19 July 2003. '
      'They show two very different water bodies, in which polarisation may add information. The next slides map the reflectance, the polarised reflectance and P in these two areas.',
      'Hai ảnh ghép màu từ POLDER-2: cửa sông Rio de la Plata ngày 26 tháng 5 năm 2003, với đường cắt đỏ, và biển Barents ngoài khơi Na Uy ngày 19 tháng 7 năm 2003. '
      'Chúng là hai vùng nước rất khác nhau, nơi phân cực có thể thêm thông tin. Các slide sau vẽ bản đồ hệ số phản xạ, phản xạ phân cực và P ở hai vùng này.', v=1),
    S(42, ('Maps of reflectance, polarised reflectance and P', 'Bản đồ phản xạ, phản xạ phân cực và P'),
      'Six maps at 670 nm: the left column is the Rio de la Plata, the right column the Barents Sea. The rows are the total remote-sensing reflectance (a, b), the polarised reflectance (c, d) and the degree of polarisation (e, f). '
      'Compare the three rows: the polarised reflectance and P do not simply copy the pattern of the total reflectance, so polarisation brings information that the colour alone does not. The next page gives the profile along the estuary.',
      'Sáu bản đồ ở 670 nm: cột trái là Rio de la Plata, cột phải là biển Barents. Các hàng là hệ số phản xạ viễn thám toàn phần (a, b), phản xạ phân cực (c, d) và độ phân cực (e, f). '
      'Hãy so sánh ba hàng: phản xạ phân cực và P không đơn giản sao chép hình dạng của hệ số phản xạ toàn phần, nên phân cực mang thông tin mà chỉ màu không có. Trang sau cho mặt cắt dọc cửa sông.', v=2),
    S(43, ('Profile along the estuary', 'Mặt cắt dọc cửa sông'),
      'Top: the three quantities along the red transect, as a function of the pixel number: the reflectance, the polarised reflectance and P rescaled. '
      'Bottom: the reflectance as a function of P compared with simulations for refractive indices of 1.15 and 1.20 and different Junge slopes, with the POLDER-2 data in black. '
      'The data fall in the range covered by the simulations, and the reflectance falls as P rises; the comparison with the model is how a refractive index and a size distribution that fit are found.',
      'Phía trên: ba đại lượng dọc theo đường cắt đỏ, theo số thứ tự điểm ảnh: hệ số phản xạ, phản xạ phân cực và P đã đổi tỉ lệ. '
      'Phía dưới: hệ số phản xạ theo P so với mô phỏng cho chiết suất 1,15 và 1,20 và các độ dốc Junge khác nhau, dữ liệu POLDER-2 màu đen. '
      'Dữ liệu nằm trong khoảng mà mô phỏng phủ được, và hệ số phản xạ giảm khi P tăng; so sánh với mô hình là cách tìm chiết suất và phân bố kích thước phù hợp.', v=2),
    S(44, ('The sea surface height: objective and problems', 'Độ cao mặt biển: mục tiêu và vấn đề'),
      'Objective: map the variation of the sea surface height caused by geostrophic currents, tides and other phenomena. Method: a radar altimeter sends short microwave pulses vertically to the ocean surface and times the return. '
      'Two main problems: the exact position of the satellite on its orbit, and the surface of reference, the geoid. The picture shows the satellite, the ellipsoid, the geoid, the sea surface height and the range.',
      'Mục tiêu: lập bản đồ biến thiên độ cao mặt biển do dòng chảy địa chuyển, thủy triều và các hiện tượng khác. Phương pháp: máy đo cao radar phát các xung vi sóng ngắn thẳng đứng xuống mặt biển và đo thời gian phản hồi. '
      'Hai vấn đề chính: vị trí chính xác của vệ tinh trên quỹ đạo, và mặt tham chiếu, tức geoid. Hình vẽ vệ tinh, ellipsoid, geoid, độ cao mặt biển và khoảng cách đo.', v=3,
      eq=['ssh'],
      ex=[E('A satellite is 1 336 000.00 m above the reference ellipsoid and the radar range to the sea surface is 1 335 380.00 m. What is the sea surface height above the ellipsoid?',
            'Một vệ tinh cao 1 336 000,00 m so với ellipsoid tham chiếu và khoảng cách radar tới mặt biển là 1 335 380,00 m. Độ cao mặt biển so với ellipsoid là bao nhiêu?',
            r'h_{SSH}=H_{sat}-R=620.00\,\mathrm{m}',
            'Subtract the range from the satellite altitude:\n\n'
            r'$$h_{SSH}=H_{sat}-R=1\,336\,000.00\,\mathrm{m}-1\,335\,380.00\,\mathrm{m}=620.00\,\mathrm{m}$$' '\n\n'
            'This is the height of the sea surface above the ellipsoid; the part due to the geoid must be removed to get the dynamic height.',
            'Lấy độ cao vệ tinh trừ khoảng cách đo:\n\n'
            r'$$h_{SSH}=H_{sat}-R=1\,336\,000.00\,\mathrm{m}-1\,335\,380.00\,\mathrm{m}=620.00\,\mathrm{m}$$' '\n\n'
            'Đây là độ cao mặt biển so với ellipsoid; phải trừ phần do geoid để có độ cao động lực.',
            chk='close(1336000.00-1335380.00, 620.00, 1e-6)'),
         E('The range is measured from a pulse that goes down and back in 8.9 ms. Compute the range.',
           'Khoảng cách đo được từ một xung đi xuống và quay lại trong 8,9 ms. Tính khoảng cách.',
           r'R=\frac{c\,t}{2}=\frac{2.998\times10^{8}\times8.9\times10^{-3}}{2}=1334\,\mathrm{km}',
           'The round-trip distance is c t; the range is half of it:\n\n'
           r'$$\begin{aligned}c\,t&=2.998\times10^{8}\times0.0089=2.668\times10^{6}\,\mathrm{m}\\ R&=\frac{c\,t}{2}=1.334\times10^{6}\,\mathrm{m}=1334\,\mathrm{km}\end{aligned}$$',
           'Quãng đường đi và về là c t; khoảng cách bằng một nửa của nó:\n\n'
           r'$$\begin{aligned}c\,t&=2.998\times10^{8}\times0.0089=2.668\times10^{6}\,\mathrm{m}\\ R&=\frac{c\,t}{2}=1.334\times10^{6}\,\mathrm{m}=1334\,\mathrm{km}\end{aligned}$$',
           chk='close(C_LIGHT*8.9e-3/2/1e3, 1334, 1)')]),
    S(45, ('Choice of orbit and frequency', 'Chọn quỹ đạo và tần số'),
      'The orbit is not sun-synchronous, to avoid aliasing the 24-hour tides into a spurious mean displacement, and it is high to reduce the atmospheric drag. '
      'The frequency: the Ku band at 13.6 GHz, wavelength about 2 cm, is the most used (Topex/Poseidon, Jason-1, Envisat, ERS). The C band at 5.3 GHz, wavelength about 6 cm, is more sensitive to the ionosphere and less sensitive to liquid water in the atmosphere, so it is used with Ku to correct the ionospheric delay: the advantage of a dual-frequency altimeter.',
      'Quỹ đạo không đồng bộ Mặt Trời, để tránh hiện tượng răng cưa của thủy triều chu kỳ 24 giờ thành một độ dịch trung bình giả, và cao để giảm lực cản khí quyển. '
      'Tần số: băng Ku ở 13,6 GHz, bước sóng khoảng 2 cm, được dùng nhiều nhất (Topex/Poseidon, Jason-1, Envisat, ERS). Băng C ở 5,3 GHz, bước sóng khoảng 6 cm, nhạy với tầng điện ly hơn và ít nhạy với nước lỏng trong khí quyển, nên dùng cùng Ku để hiệu chỉnh trễ do tầng điện ly: ưu điểm của máy đo cao hai tần số.', v=3,
      eq=['radar_wl'],
      ex=[E('Why is the orbit of an altimeter not sun-synchronous?',
            'Vì sao quỹ đạo của máy đo cao không đồng bộ Mặt Trời?',
            ('A sun-synchronous satellite passes at the same local time and would see the daily (24-hour) tide always at the same phase; the tide would look like a constant offset instead of being averaged out.',
             'Vệ tinh đồng bộ Mặt Trời đi qua vào cùng giờ địa phương nên luôn thấy thủy triều ngày (chu kỳ 24 giờ) ở cùng một pha; thủy triều trông như một độ lệch không đổi thay vì được trung bình hóa.'),
            'Page 45 calls this aliasing of the diurnal tides.',
            'Trang 45 gọi đây là hiện tượng răng cưa của thủy triều ngày.'),
         E('By what factor is the C-band wavelength longer than the Ku-band wavelength?',
           'Bước sóng băng C dài hơn bước sóng băng Ku bao nhiêu lần?',
           r'\frac{\lambda_C}{\lambda_{Ku}}=\frac{13.6}{5.3}=2.57',
           'Wavelength is inversely proportional to frequency:\n\n'
           r'$$\frac{\lambda_C}{\lambda_{Ku}}=\frac{f_{Ku}}{f_C}=\frac{13.6}{5.3}=2.566$$' '\n\n'
           'The slide’s rounded values (6 cm and 2 cm) would suggest\n\n'
           r'$$\frac{6\,\mathrm{cm}}{2\,\mathrm{cm}}=3$$',
           'Bước sóng tỉ lệ nghịch với tần số:\n\n'
           r'$$\frac{\lambda_C}{\lambda_{Ku}}=\frac{f_{Ku}}{f_C}=\frac{13.6}{5.3}=2.566$$' '\n\n'
           'Các giá trị làm tròn của slide (6 cm và 2 cm) cho ra\n\n'
           r'$$\frac{6\,\mathrm{cm}}{2\,\mathrm{cm}}=3$$',
           chk='close(13.6/5.3, 2.566, 0.001)')]),
    S(46, ('Position of the satellite on its orbit', 'Vị trí của vệ tinh trên quỹ đạo'),
      'The orbit must be known to a few centimetres. On Topex/Poseidon three systems are combined: a laser retroreflector array for laser tracking from the ground, an on-board GPS that locates the satellite by triangulation, '
      'and the DORIS system that measures the Doppler shift of two ultra-stable frequencies sent by a network of about 50 beacons on the ground. '
      'Accurate orbit models are also needed, including knowledge of the satellite and of the forces on it: manoeuvres, fuel use, solar panel orientation, traction and atmospheric drag.',
      'Quỹ đạo phải biết với độ chính xác vài centimet. Trên Topex/Poseidon, ba hệ thống được kết hợp: một dãy gương phản xạ laser để theo dõi bằng laser từ mặt đất, một GPS trên tàu định vị vệ tinh bằng phép tam giác, '
      'và hệ DORIS đo độ dịch Doppler của hai tần số siêu ổn định do một mạng khoảng 50 đài trên mặt đất phát. '
      'Cũng cần các mô hình quỹ đạo chính xác, gồm hiểu biết về vệ tinh và các lực tác dụng lên nó: cơ động, tiêu hao nhiên liệu, hướng tấm pin, lực kéo và lực cản khí quyển.', v=2,
      ex=[E('Name the three systems that give the position of Topex/Poseidon and say what each uses.',
            'Nêu ba hệ thống cho vị trí của Topex/Poseidon và cho biết mỗi hệ dùng gì.',
            ('Laser retroreflector array (laser ranging from the ground); GPS on board (triangulation); DORIS (Doppler shift of two frequencies from ground beacons).',
             'Dãy gương phản xạ laser (đo khoảng cách bằng laser từ mặt đất); GPS trên tàu (tam giác); DORIS (độ dịch Doppler của hai tần số từ các đài mặt đất).'),
            'Page 46 lists the three.',
            'Trang 46 liệt kê ba hệ.')]),
    S(47, ('The geoid', 'Geoid'),
      'The geoid is the shape the sea surface would have in the absence of any perturbing force: it follows the gravitational field of the Earth, which varies with the mass distribution. '
      'Its height varies by about 200 m over the globe while the sea surface height has to be determined to a few centimetres. The error of the model EGM96 is 6 to 10 cm over the ocean and up to 50 cm over land. '
      'EGM96 combines airborne gravity, satellite altimetry (Geosat, ERS-1, Topex/Poseidon) and new topographic data.',
      'Geoid là hình dạng mà mặt biển sẽ có khi không có lực nhiễu nào: nó theo trường hấp dẫn của Trái Đất, thay đổi theo phân bố khối lượng. '
      'Độ cao của nó thay đổi khoảng 200 m trên toàn cầu trong khi độ cao mặt biển phải xác định tới vài centimet. Sai số của mô hình EGM96 là 6 đến 10 cm trên đại dương và tới 50 cm trên đất liền. '
      'EGM96 kết hợp trọng lực đo từ máy bay, đo cao vệ tinh (Geosat, ERS-1, Topex/Poseidon) và dữ liệu địa hình mới.', v=2,
      ex=[E('By what factor is the geoid undulation (200 m) larger than a 10 cm accuracy goal on the sea surface height?',
            'Độ nhấp nhô của geoid (200 m) lớn hơn mục tiêu chính xác 10 cm của độ cao mặt biển bao nhiêu lần?',
            r'\frac{200\,\mathrm{m}}{0.10\,\mathrm{m}}=2000',
            'Convert 10 cm to 0.10 m and divide:\n\n'
            r'$$\frac{200\,\mathrm{m}}{0.10\,\mathrm{m}}=2000$$' '\n\n'
            'The geoid must therefore be known better than one part in 2000 of its own range.',
            'Đổi 10 cm thành 0,10 m rồi chia:\n\n'
            r'$$\frac{200\,\mathrm{m}}{0.10\,\mathrm{m}}=2000$$' '\n\n'
            'Do đó phải biết geoid chính xác hơn một phần 2000 biên độ của nó.',
            chk='close(200/0.10, 2000, 1e-6)')]),
    S(48, ('GRACE and a better geoid', 'GRACE và geoid tốt hơn'),
      'GRACE, the Gravity Recovery and Climate Experiment, detects changes of the gravity field by monitoring the distance between two satellites that follow each other around the Earth. '
      'Its data give a uniform error over land and ocean, with a maximum of about 2 cm (Tapley et al., 2004), compared with 6 to 10 cm of EGM96 over the ocean. The map shows the geoid difference between a GRACE model and EGM96.\n\n'
      'Note on the file: "2002–present" refers to the date of writing of the slide.',
      'GRACE, thí nghiệm khôi phục trọng lực và khí hậu, phát hiện thay đổi của trường trọng lực bằng cách theo dõi khoảng cách giữa hai vệ tinh bay nối đuôi nhau quanh Trái Đất. '
      'Dữ liệu của nó cho sai số đồng đều trên đất liền và đại dương, tối đa khoảng 2 cm (Tapley và cộng sự, 2004), so với 6 đến 10 cm của EGM96 trên đại dương. Bản đồ cho sự khác nhau về geoid giữa một mô hình GRACE và EGM96.\n\n'
      'Ghi chú về file: “2002–nay” là thời điểm viết slide.', v=2,
      ex=[E('By what factor does GRACE reduce the error of the geoid over the ocean, taking 8 cm as the middle of the range of EGM96?',
            'GRACE giảm sai số geoid trên đại dương bao nhiêu lần, lấy 8 cm làm giá trị giữa của khoảng sai số EGM96?',
            r'\frac{8\,\mathrm{cm}}{2\,\mathrm{cm}}=4',
            'EGM96 error 6 to 10 cm, middle 8 cm; GRACE at most 2 cm:\n\n'
            r'$$\frac{8\,\mathrm{cm}}{2\,\mathrm{cm}}=4$$' '\n\n'
            'This is an improvement by a factor of about 4.',
            'Sai số EGM96 từ 6 đến 10 cm, giá trị giữa 8 cm; GRACE tối đa 2 cm:\n\n'
            r'$$\frac{8\,\mathrm{cm}}{2\,\mathrm{cm}}=4$$' '\n\n'
            'Tốt hơn khoảng 4 lần.',
            chk='close((6+10)/2/2, 4, 1e-9)')]),
    S(49, ('Applications of altimetry', 'Ứng dụng của đo cao vệ tinh'),
      'From the sea level anomaly to the geostrophic current: eddies appear as closed contours, and the arrows of the current follow them. '
      'The Hovmöller diagram on the right, longitude against time at 25 degrees south, shows the signature of the Rossby waves as slanted lines that propagate westward. '
      'A radar altimeter also gives the wave height and the wind speed, the bathymetry and plate tectonics, and the sea ice thickness and glacier topography.',
      'Từ dị thường mực nước biển đến dòng chảy địa chuyển: xoáy nước hiện ra là các đường đồng mức khép kín, và các mũi tên dòng chảy chạy quanh chúng. '
      'Giản đồ Hovmöller bên phải, kinh độ theo thời gian ở 25 độ nam, cho thấy dấu hiệu của sóng Rossby là các đường nghiêng lan truyền về phía tây. '
      'Máy đo cao radar còn cho chiều cao sóng và tốc độ gió, độ sâu đáy biển và kiến tạo mảng, độ dày băng biển và địa hình sông băng.', v=2,
      eq=['geostro'],
      ex=[E('A sea level slope of 10 cm over 100 km at 35 degrees latitude. Estimate the geostrophic surface current with\n\n'
            r'$$g=9.81\,\mathrm{m\,s^{-2}},\qquad f=2\Omega\sin\varphi,\qquad \Omega=7.292\times10^{-5}\,\mathrm{s^{-1}}$$',
            'Độ dốc mực nước biển 10 cm trên 100 km ở vĩ độ 35 độ. Ước lượng dòng mặt địa chuyển với\n\n'
            r'$$g=9.81\,\mathrm{m\,s^{-2}},\qquad f=2\Omega\sin\varphi,\qquad \Omega=7.292\times10^{-5}\,\mathrm{s^{-1}}$$',
            r'v=\frac{g}{f}\frac{\Delta\eta}{\Delta x}=\frac{9.81}{8.37\times10^{-5}}\times10^{-6}=0.117\,\mathrm{m\,s^{-1}}',
            'Compute the Coriolis parameter, the slope and the current:\n\n'
            r'$$\begin{aligned}f&=2\times7.292\times10^{-5}\times\sin35^{\circ}=8.37\times10^{-5}\,\mathrm{s^{-1}}\\ \frac{\Delta\eta}{\Delta x}&=\frac{0.10\,\mathrm{m}}{100\,000\,\mathrm{m}}=10^{-6}\\ v&=\frac{9.81}{8.37\times10^{-5}}\times10^{-6}=0.117\,\mathrm{m\,s^{-1}}\end{aligned}$$' '\n\n'
            'This is about 12 cm per second.',
            'Tính tham số Coriolis, độ dốc và dòng chảy:\n\n'
            r'$$\begin{aligned}f&=2\times7.292\times10^{-5}\times\sin35^{\circ}=8.37\times10^{-5}\,\mathrm{s^{-1}}\\ \frac{\Delta\eta}{\Delta x}&=\frac{0.10\,\mathrm{m}}{100\,000\,\mathrm{m}}=10^{-6}\\ v&=\frac{9.81}{8.37\times10^{-5}}\times10^{-6}=0.117\,\mathrm{m\,s^{-1}}\end{aligned}$$' '\n\n'
            'Khoảng 12 cm mỗi giây.',
            chk=['close(2*7.292e-5*sin(radians(35)), 8.37e-5, 0.01e-5)', 'close(9.81/(2*7.292e-5*sin(radians(35)))*1e-6, 0.117, 0.001)'])]),
    S(50, ('Concluding remarks', 'Nhận xét kết luận'),
      'Four closing messages (parts of the lines are cut off in the file). Many parameters can now be obtained from remote sensing, for example salinity with SMOS from the microwave emission near the L band at 1.4 GHz. '
      'Always remember that remote sensing involves complex procedures that convert the radiometric data at the top of the atmosphere into the final product, with an error budget made of algorithms, calibration and validation. '
      'Satellite data give a unique space and time coverage, but they only cover a limited dynamic range, so they show tendencies between parameters. And do not forget to use the products together.',
      'Bốn thông điệp kết thúc (một phần dòng chữ bị cắt trong file). Nhiều thông số nay có thể lấy từ viễn thám, ví dụ độ mặn bằng SMOS từ phát xạ vi sóng gần băng L ở 1,4 GHz. '
      'Luôn nhớ rằng viễn thám gồm các quy trình phức tạp biến dữ liệu bức xạ ở đỉnh khí quyển thành sản phẩm cuối, với ngân sách sai số gồm thuật toán, hiệu chuẩn và kiểm định. '
      'Dữ liệu vệ tinh cho độ phủ không gian và thời gian độc đáo, nhưng chỉ phủ một dải động lực hạn chế, nên chúng cho thấy các xu hướng giữa các thông số. Và đừng quên dùng các sản phẩm cùng nhau.', v=2,
      ex=[E('List the three components of the error budget named on the last page.',
            'Liệt kê ba thành phần của ngân sách sai số được nêu ở trang cuối.',
            ('Algorithms, calibration and validation.', 'Thuật toán, hiệu chuẩn và kiểm định.'),
            'The red words "error budget" are followed by the three items.',
            'Hai chữ đỏ “error budget” được theo sau bởi ba mục.')]),
]
