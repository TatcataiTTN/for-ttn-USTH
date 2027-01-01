# -*- coding: utf-8 -*-
"""Walkthrough MO8: Marine Optics slides 105-120 (gliders in practice, Argo and BGC-Argo, other platforms)."""
from walk_lib import S, E

LECTURE = dict(
    title=('Gliders in practice, Argo and BGC-Argo', 'Glider trong thực tế, Argo và BGC-Argo'),
    intro=('The last sixteen slides show the new platforms at work: a carbon-explorer float that follows blooms with a beam-c sensor, an observation system for a river plume, a glider transect across a front in the Ligurian Sea with satellite, current, density, chlorophyll and CDOM sections, '
           'the quenching of fluorescence seen by a glider, then the global Argo network, its biogeochemical extension BGC-Argo, and animals carrying sensors. '
           'Plan: slides 105–109 in 25 minutes, slides 110–112 in 15 minutes, slides 113–120 in 25 minutes.',
           'Mười sáu slide cuối cho thấy các nền tảng mới đang làm việc: một float “carbon explorer” theo dõi các đợt nở hoa bằng cảm biến beam-c, một hệ quan trắc cho chùm sông, một mặt cắt glider qua một front ở biển Ligure với các mặt cắt vệ tinh, dòng chảy, mật độ, chlorophyll và CDOM, '
           'sự dập tắt huỳnh quang do glider thấy, rồi mạng Argo toàn cầu, phần mở rộng sinh địa hóa BGC-Argo, và các động vật mang cảm biến. '
           'Kế hoạch dạy: slide 105–109 trong 25 phút, slide 110–112 trong 15 phút, slide 113–120 trong 25 phút.'),
    books='Bishop et al. (2002); Sackmann et al. (2008); Argo programme (argo.ucsd.edu) and biogeochemical-argo.org; Claustre et al. (2020)',
)

SLIDES = [
    S(105, ('Obtaining POC from the beam-c at 660 nm: the SOLO carbon explorer', 'Lấy POC từ beam-c ở 660 nm: SOLO carbon explorer'),
      'The title is "Obtaining POC from beam-c (660)". The SOLO float, the "carbon explorer", carries a transmissometer (a POC sensor, as the drawing says). The results are from Bishop et al. (2002): two phytoplankton blooms in the North Pacific following a dust deposition event (the slide asks whether it is iron fertilisation); '
      'the SeaWiFS chlorophyll and the POC co-vary; and the co-variation of the blooms and the stratification, with high Chl/C ratios, is noted (the slide asks whether it is a vernal bloom). '
      'The panels give the TOMS aerosol index (A), the PAR and the water column (B), temperature and salinity (C), and POC with chlorophyll (D) against the days of the year 2001.\n\n'
      'Message: the beam attenuation at 660 nm is converted into POC (slide 66), so a float can follow the carbon of a bloom.',
      'Tiêu đề là “Lấy POC từ beam-c (660)”. Float SOLO, “carbon explorer”, mang một máy đo độ truyền qua (cảm biến POC, như hình vẽ ghi). Kết quả từ Bishop và cs. (2002): hai đợt nở hoa thực vật phù du ở Bắc Thái Bình Dương sau một sự kiện lắng đọng bụi (slide hỏi có phải bón sắt hay không); '
      'chlorophyll SeaWiFS và POC biến thiên cùng nhau; và ghi nhận sự biến thiên cùng nhau của các đợt nở hoa và sự phân tầng, với tỉ số Chl/C cao (slide hỏi có phải nở hoa mùa xuân hay không). '
      'Các ô cho chỉ số aerosol TOMS (A), PAR và cột nước (B), nhiệt độ và độ mặn (C), và POC với chlorophyll (D) theo ngày trong năm 2001.\n\n'
      'Thông điệp: suy giảm chùm ở 660 nm được đổi thành POC (slide 66), nên một float có thể theo dõi carbon của một đợt nở hoa.', v=3,
      ex=[E('A float measures a POC of 50 mg C m⁻³ and a SeaWiFS chlorophyll of 0.5 mg m⁻³ in the same bloom (our numbers). Compute the ratio Chl/C and its inverse C/Chl.',
            'Một float đo POC bằng 50 mg C m⁻³ và chlorophyll SeaWiFS 0,5 mg m⁻³ trong cùng đợt nở hoa (số của chúng ta). Tính tỉ số Chl/C và nghịch đảo C/Chl.',
            r'\frac{\text{Chl}}{C}=\frac{0.5}{50}=0.010\,\mathrm{g\,g^{-1}},\qquad \frac{C}{\text{Chl}}=100',
            r'$$\frac{\text{Chl}}{C}=\frac{0.5\,\mathrm{mg}}{50\,\mathrm{mg}}=0.010\ (1\,\%),\qquad \frac{C}{\text{Chl}}=100$$' '\n\n'
            'A high Chl/C, as the slide notes during the blooms, means that the cells have more chlorophyll per unit carbon, as under low light or in a vernal bloom. The two quantities can therefore vary independently.',
            r'$$\frac{\text{Chl}}{C}=\frac{0.5\,\mathrm{mg}}{50\,\mathrm{mg}}=0.010\ (1\,\%),\qquad \frac{C}{\text{Chl}}=100$$' '\n\n'
            'Chl/C cao, như slide ghi chú trong các đợt nở hoa, nghĩa là tế bào có nhiều chlorophyll hơn trên mỗi đơn vị carbon, như khi ánh sáng yếu hoặc trong nở hoa mùa xuân. Hai đại lượng vì vậy có thể biến thiên độc lập.',
            chk=['close(0.5/50, 0.010, 1e-12)', 'close(50/0.5, 100, 1e-9)']),
         E('Why is POC from beam-c (660) more direct than POC from chlorophyll fluorescence, given slides 79 and 80?',
           'Vì sao POC từ beam-c (660) trực tiếp hơn POC từ huỳnh quang chlorophyll, xét slide 79 và 80?',
           ('The attenuation at 660 nm follows the particle load (slide 66) and is not subject to photoadaptation of the chlorophyll per cell or to non-photochemical quenching, which affect the fluorescence.',
            'Suy giảm ở 660 nm theo lượng hạt (slide 66) và không chịu thích nghi ánh sáng của chlorophyll trên mỗi tế bào hay dập tắt không quang hóa, vốn ảnh hưởng tới huỳnh quang.'),
           'Compare the factors of slide 78.', 'So các yếu tố của slide 78.', kind='concept')]),
    S(106, ('An observation system at a river mouth', 'Một hệ quan trắc ở cửa sông'),
      'Figure 2-6: an example of an observation system that could be developed at the mouth of large rivers, in order to study the export and fate of terrestrial particles in the coastal ocean. The drawing has satellites (OCM, MERIS, MODIS, a geostationary ocean colour imager) above a section from the river through the estuary to the continental margin, with the river plume, downstream and residual tidal currents and AUVs (for example a glider). '
      'The caption says that classical satellite ocean colour sensors only provide snapshots while geostationary measurements will provide repeated measurements to study the tidal processes; field measurements, for example recorded by AUVs, will provide data for calibration and validation of remote sensing products and information on the vertical structures of the river plume.',
      'Hình 2-6: ví dụ về một hệ quan trắc có thể phát triển ở cửa các sông lớn, để nghiên cứu sự xuất khẩu và số phận của các hạt lục địa trong đại dương ven bờ. Hình vẽ có các vệ tinh (OCM, MERIS, MODIS, một máy ảnh màu đại dương địa tĩnh) phía trên một mặt cắt từ sông qua cửa sông tới rìa lục địa, với chùm sông, các dòng hạ lưu và dòng triều dư và AUV (ví dụ glider). '
      'Chú thích nói các cảm biến màu đại dương vệ tinh cổ điển chỉ cho ảnh chụp nhanh trong khi các phép đo địa tĩnh sẽ cho các phép đo lặp lại để nghiên cứu các quá trình triều; các phép đo thực địa, ví dụ do AUV ghi, sẽ cho dữ liệu hiệu chuẩn và kiểm định sản phẩm viễn thám và thông tin về cấu trúc thẳng đứng của chùm sông.', v=2,
      ex=[E('What does the geostationary ocean colour imager bring that polar-orbiting sensors do not, according to the caption?',
            'Theo chú thích, máy ảnh màu đại dương địa tĩnh mang lại điều gì mà cảm biến quỹ đạo cực không có?',
            ('Repeated measurements during the day, which allows the tidal processes to be studied (polar sensors only provide snapshots).',
             'Các phép đo lặp lại trong ngày, cho phép nghiên cứu các quá trình triều (cảm biến quỹ đạo cực chỉ cho ảnh chụp nhanh).'),
            'Read the caption of the figure.', 'Đọc chú thích của hình.', kind='concept'),
         E('What do the AUVs add to the satellites in the same system?',
           'AUV bổ sung gì cho vệ tinh trong cùng hệ thống?',
           ('Vertical structure of the plume, plus data for the calibration and validation of the satellite products.',
            'Cấu trúc thẳng đứng của chùm sông, cộng dữ liệu để hiệu chuẩn và kiểm định các sản phẩm vệ tinh.'),
           'Second sentence of the caption.', 'Câu thứ hai của chú thích.', kind='concept')]),
    S(107, ('A glider transect in the Ligurian Sea: the map', 'Một mặt cắt glider ở biển Ligure: bản đồ'),
      'Figure 2 of the glider study: the deployment zone in the north-west Mediterranean. The glider transect, projected onto a black line, starts on 28 January 2007 off the coast of Nice, France (VF, triangle) and ends on 31 January 2007 at the Boussole/DYFAMED site (DF, circle). '
      'Gaps represent surface drift time and interruptions due to logistics; MF is the point between the marginal and frontal zones and FC the point between the frontal and central zones. Isobaths of 500, 1000 and 2000 m are shaded, and the inset shows the Mediterranean with the deployment area.',
      'Hình 2 của nghiên cứu glider: vùng triển khai ở tây bắc Địa Trung Hải. Mặt cắt glider, chiếu lên một đường đen, bắt đầu ngày 28 tháng 1 năm 2007 ngoài khơi Nice, Pháp (VF, tam giác) và kết thúc ngày 31 tháng 1 năm 2007 tại điểm Boussole/DYFAMED (DF, hình tròn). '
      'Các khoảng trống biểu thị thời gian trôi ở mặt nước và các gián đoạn do hậu cần; MF là điểm giữa vùng biên và vùng front và FC là điểm giữa vùng front và vùng trung tâm. Các đường đẳng sâu 500, 1000 và 2000 m được tô bóng, và hình nhỏ cho thấy Địa Trung Hải với vùng triển khai.', v=2,
      ex=[E('Read from the map the coordinates of VF (about 43.68° N, 7.30° E) and DF (about 43.42° N, 7.87° E) and estimate the length of the transect and the mean speed of the glider over 3 days (28 to 31 January). Coordinates are read to ±0.03°.',
            'Đọc trên bản đồ toạ độ của VF (khoảng 43,68° N, 7,30° E) và DF (khoảng 43,42° N, 7,87° E) và ước lượng độ dài mặt cắt và tốc độ trung bình của glider trong 3 ngày (28 đến 31 tháng 1). Toạ độ đọc với sai số ±0,03°.',
            r'\begin{aligned}\Delta y&=0.26^\circ\times111.2=28.9\,\mathrm{km}\\ \Delta x&=0.57^\circ\times111.2\times\cos43.55^\circ=46.0\,\mathrm{km}\\ d&\approx54\,\mathrm{km},\qquad v\approx0.21\,\mathrm{m\,s^{-1}}\end{aligned}',
            'In a straight line (the path is a bit longer) the distance is\n\n'
            r'$$d=\sqrt{28.9^{2}+46.0^{2}}=54.3\,\mathrm{km}$$' '\n\n'
            'Over 3 days, that is 259 200 s, the mean speed along the line is\n\n'
            r'$$v=\frac{54\,300\,\mathrm{m}}{259\,200\,\mathrm{s}}=0.21\,\mathrm{m\,s^{-1}}$$' '\n\n'
            'about 20 cm/s, consistent with the typical order of magnitude of a glider (our reading; the slide gives no speed).',
            'Theo đường thẳng (đường đi thực dài hơn một chút) khoảng cách là\n\n'
            r'$$d=\sqrt{28.9^{2}+46.0^{2}}=54.3\,\mathrm{km}$$' '\n\n'
            'Trong 3 ngày, tức 259 200 s, tốc độ trung bình dọc đường thẳng là\n\n'
            r'$$v=\frac{54\,300\,\mathrm{m}}{259\,200\,\mathrm{s}}=0.21\,\mathrm{m\,s^{-1}}$$' '\n\n'
            'khoảng 20 cm/s, phù hợp bậc độ lớn điển hình của glider (cách đọc của chúng ta; slide không cho tốc độ).',
            chk=['close(sqrt((0.26*111.2)**2+(0.57*111.2*cos(radians(43.55)))**2), 54.3, 0.2)', 'close(54300/(3*86400), 0.209, 0.002)'])]),
    S(108, ('Satellite chlorophyll and SST around the glider track', 'Chlorophyll và SST vệ tinh quanh quỹ đạo của glider'),
      'Figure 3: a MODIS-Aqua image of 30 January 2007 at 12:00 for the glider deployment zone off Nice; (a) the chlorophyll a distribution (colour scale about 0.1 to 0.45 mg m⁻³) and (b) the sea-surface temperature (about 11.5 to 15.5 °C). '
      'The actual glider trajectory is the solid black line (broken where it was at the surface); the red line is the projection of the trajectory; the stick plot is the horizontal ADCP velocity averaged over the 20–150 m layer (scale 30 cm s⁻¹), with a 10 km scale bar. '
      'The maps show a chlorophyll and SST structure that the glider crosses.',
      'Hình 3: ảnh MODIS-Aqua ngày 30 tháng 1 năm 2007 lúc 12:00 cho vùng triển khai glider ngoài khơi Nice; (a) phân bố chlorophyll a (thang màu khoảng 0,1 tới 0,45 mg m⁻³) và (b) nhiệt độ bề mặt biển (khoảng 11,5 tới 15,5 °C). '
      'Quỹ đạo thực của glider là đường đen liền (đứt ở nơi glider ở mặt nước); đường đỏ là hình chiếu của quỹ đạo; đồ thị que là vận tốc ADCP ngang trung bình trên lớp 20–150 m (thang 30 cm s⁻¹), với thanh tỉ lệ 10 km. '
      'Các bản đồ cho thấy một cấu trúc chlorophyll và SST mà glider cắt ngang.', v=2,
      ex=[E('The SST scale of panel (b) goes from 11.5 to 15.5 °C. What is the range, and what temperature change per kilometre would a front of 2 °C over 10 km (the scale bar) represent?',
            'Thang SST của ô (b) đi từ 11,5 tới 15,5 °C. Khoảng là bao nhiêu, và một front 2 °C trên 10 km (thanh tỉ lệ) ứng với thay đổi nhiệt độ bao nhiêu trên mỗi km?',
            r'15.5-11.5=4\,{}^{\circ}\mathrm{C},\qquad \frac{2\,{}^{\circ}\mathrm{C}}{10\,\mathrm{km}}=0.2\,{}^{\circ}\mathrm{C\,km^{-1}}',
            'The scale covers 4 °C. A front of 2 °C over 10 km is a gradient of 0.2 °C per km, which a satellite pixel of about 1 km can resolve but a ship cannot map in a day. The 2 °C over 10 km is our example, not a reading of the image.',
            'Thang bao phủ 4 °C. Một front 2 °C trên 10 km là gradient 0,2 °C trên mỗi km, mà một điểm ảnh vệ tinh khoảng 1 km phân giải được nhưng một tàu không vẽ được trong một ngày. 2 °C trên 10 km là ví dụ của chúng ta, không phải số đọc từ ảnh.',
            chk=['close(15.5-11.5, 4, 1e-12)', 'close(2/10, 0.2, 1e-12)'])]),
    S(109, ('Glider sections across the front', 'Các mặt cắt glider qua front'),
      'The glider sections between the marginal zone (MF) and the frontal/central zone (FC), 0 to 250 m: (a) the ADCP currents in cm s⁻¹ (colour scale 0 to 60), (b) the density anomaly δ in kg m⁻³ (28.4 to 29), (c) the salinity (38.2 to 38.5), (f) the chlorophyll a in mg m⁻³ (0.1 to 0.7) and (g) the CDOM in relative units (3.2 to 4). '
      'The vertical lines mark MF and FC. The isopycnals slope across the front, the current is a jet at the front and the chlorophyll and CDOM structures follow the same front.\n\n'
      'Message: a single glider gives, along the same track, physics (currents, density, salinity) and bio-optics (chlorophyll, CDOM) with a vertical resolution that no satellite can give.',
      'Các mặt cắt glider giữa vùng biên (MF) và vùng front/trung tâm (FC), 0 tới 250 m: (a) dòng ADCP đơn vị cm s⁻¹ (thang màu 0 tới 60), (b) dị thường mật độ δ đơn vị kg m⁻³ (28,4 tới 29), (c) độ mặn (38,2 tới 38,5), (f) chlorophyll a đơn vị mg m⁻³ (0,1 tới 0,7) và (g) CDOM theo đơn vị tương đối (3,2 tới 4). '
      'Các đường thẳng đứng đánh dấu MF và FC. Các mặt đẳng mật độ nghiêng qua front, dòng chảy là một tia ở front và các cấu trúc chlorophyll và CDOM đi theo cùng front.\n\n'
      'Thông điệp: một glider cho, dọc cùng một quỹ đạo, vật lý (dòng, mật độ, độ mặn) và quang sinh học (chlorophyll, CDOM) với độ phân giải thẳng đứng mà không vệ tinh nào cho được.', v=3,
      ex=[E('The density anomaly scale of panel (b) runs from 28.4 to 29 kg m⁻³ and the salinity scale of panel (c) from 38.2 to 38.5. Give the range of each and the ratio of the two ranges.',
            'Thang dị thường mật độ của ô (b) chạy từ 28,4 tới 29 kg m⁻³ và thang độ mặn của ô (c) từ 38,2 tới 38,5. Cho khoảng của mỗi thang và tỉ số hai khoảng.',
            r'\begin{aligned}\text{density anomaly: }&29-28.4=0.6\,\mathrm{kg\,m^{-3}}\\ \text{salinity: }&38.5-38.2=0.3\\ \text{ratio: }&\frac{0.6}{0.3}=2\end{aligned}',
            'The ranges are\n\n'
            r'$$29-28.4=0.6\,\mathrm{kg\,m^{-3}},\qquad 38.5-38.2=0.3$$' '\n\n'
            'Salinity variations of 0.3 are therefore associated with density variations of 0.6 kg m⁻³ in this window; the rest comes from temperature (not plotted in this slide).',
            'Các khoảng là\n\n'
            r'$$29-28.4=0.6\,\mathrm{kg\,m^{-3}},\qquad 38.5-38.2=0.3$$' '\n\n'
            'Vì vậy biến thiên độ mặn 0,3 gắn với biến thiên mật độ 0,6 kg m⁻³ trong cửa sổ này; phần còn lại do nhiệt độ (không vẽ trong slide này).',
            chk=['close(29-28.4, 0.6, 1e-12)', 'close(38.5-38.2, 0.3, 1e-12)']),
         E('Why is the glider section more informative than the satellite map of slide 108 for the question of what happens below the surface?',
           'Vì sao mặt cắt glider cho nhiều thông tin hơn bản đồ vệ tinh ở slide 108 với câu hỏi điều gì xảy ra dưới mặt nước?',
           ('The satellite sees only the first optical depth; the glider gives the vertical structure of currents, density, salinity, chlorophyll and CDOM down to 250 m along the track.',
            'Vệ tinh chỉ thấy độ sâu quang học đầu tiên; glider cho cấu trúc thẳng đứng của dòng chảy, mật độ, độ mặn, chlorophyll và CDOM tới 250 m dọc quỹ đạo.'),
           'Compare the panels of slides 108 and 109.', 'So các ô của slide 108 và 109.', kind='concept')]),
    S(110, ('Fluorescence quenching seen by a seaglider (Sackmann et al., 2008)', 'Dập tắt huỳnh quang do seaglider thấy (Sackmann và cs., 2008)'),
      'The title page of the article "Seaglider observations of variability in daytime fluorescence quenching of chlorophyll-a in Northeastern Pacific coastal waters" by B. S. Sackmann, M. J. Perry and C. C. Eriksen (Biogeosciences Discussions, 5, 2839–2865, 2008, a Creative Commons licence). '
      'The slide announces the topic of the next two slides: the daytime quenching of slide 80 is observed by a glider.',
      'Trang tiêu đề của bài báo “Seaglider observations of variability in daytime fluorescence quenching of chlorophyll-a in Northeastern Pacific coastal waters” của B. S. Sackmann, M. J. Perry và C. C. Eriksen (Biogeosciences Discussions, 5, 2839–2865, 2008, giấy phép Creative Commons). '
      'Slide báo trước chủ đề của hai slide sau: sự dập tắt ban ngày của slide 80 được glider quan sát.', v=1,
      ex=[E('Which of the three factors of slide 78 does this article study?',
            'Bài báo này nghiên cứu yếu tố nào trong ba yếu tố của slide 78?',
            ('The photoprotective response (quenching) of the fluorescence.', 'Đáp ứng bảo vệ quang (dập tắt) của huỳnh quang.'),
            'Read the title.', 'Đọc tiêu đề.', kind='concept')]),
    S(111, ('Quenching visible in the near-surface glider data', 'Dập tắt thấy trong dữ liệu glider gần mặt nước'),
      'Figure 2 of the article. (a) Median values of uncorrected fluorescence in the near-surface layer (0–5 m) from the April 2002 deployment. (b) The depth section of chlorophyll-a fluorescence and (c) of the optical backscattering b_bp(700), with a pink line for the depth of the mixed layer, for year days 112 to 118. '
      'Arrows point to the regions of reduced near-surface fluorescence resulting from daytime quenching; dashed lines are at midnight for temporal reference. The fluorescence in panel (a) drops every day while the backscattering in (c) does not follow it.\n\n'
      'Message: the comparison with the backscattering, which is not affected by quenching, helps to identify the fluorescence drop as quenching and not as a loss of phytoplankton.',
      'Hình 2 của bài báo. (a) Các giá trị trung vị của huỳnh quang chưa hiệu chỉnh ở lớp gần mặt (0–5 m) của đợt triển khai tháng 4 năm 2002. (b) Mặt cắt độ sâu của huỳnh quang chlorophyll-a và (c) của tán xạ ngược quang học b_bp(700), với đường hồng cho độ sâu lớp xáo trộn, cho các ngày trong năm 112 tới 118. '
      'Các mũi tên chỉ các vùng có huỳnh quang gần mặt giảm do dập tắt ban ngày; các đường đứt ở nửa đêm làm mốc thời gian. Huỳnh quang ở ô (a) giảm mỗi ngày trong khi tán xạ ngược ở (c) không theo nó.\n\n'
      'Thông điệp: so sánh với tán xạ ngược, không bị dập tắt ảnh hưởng, giúp xác định sự giảm huỳnh quang là dập tắt chứ không phải mất thực vật phù du.', v=3,
      ex=[E('The year days 112 to 118 of 2002 (not a leap year) correspond to which calendar dates?',
            'Các ngày trong năm 112 tới 118 của năm 2002 (không nhuận) ứng với những ngày lịch nào?',
            r'\text{day }112=22\ \text{April},\qquad \text{day }118=28\ \text{April}',
            'January 1 is day 1, so day 112 is January 1 plus\n\n'
            r'$$112-1=111$$' '\n\n'
            'days, that is 22 April 2002; day 118 is 28 April. It is the week of the April 2002 deployment named in the caption.',
            '1 tháng 1 là ngày 1, nên ngày 112 là 1 tháng 1 cộng\n\n'
            r'$$112-1=111$$' '\n\n'
            'ngày, tức 22 tháng 4 năm 2002; ngày 118 là 28 tháng 4. Đó là tuần của đợt triển khai tháng 4 năm 2002 nêu trong chú thích.',
            chk=['(__import__("datetime").date(2002,1,1)+__import__("datetime").timedelta(days=111)).isoformat() == "2002-04-22"', '(__import__("datetime").date(2002,1,1)+__import__("datetime").timedelta(days=117)).isoformat() == "2002-04-28"']),
         E('Why is the backscattering a useful reference to interpret a fluorescence drop?',
           'Vì sao tán xạ ngược là tham chiếu hữu ích để diễn giải sự giảm huỳnh quang?',
           ('It follows the particle load and does not depend on the photoprotective response: if the fluorescence falls while b_bp does not, the fall is quenching and not a loss of cells.',
            'Nó theo lượng hạt và không phụ thuộc đáp ứng bảo vệ quang: nếu huỳnh quang giảm mà b_bp không giảm thì đó là dập tắt chứ không phải mất tế bào.'),
           'Use slides 66 and 80.', 'Dùng slide 66 và 80.', kind='concept')]),
    S(112, ('Backscattering sections along a glider transect', 'Các mặt cắt tán xạ ngược dọc mặt cắt glider'),
      'Two glider sections of the particulate backscattering b_bp(715) (colour scale 0 to 0.9 × 10⁻³ m⁻¹) against distance over about 60 km and depth from 0 to 500 m. The vertical stripes are the zig-zag (sawtooth) sampling: the glider goes down and up, so each stripe is one dive or climb. '
      'The values are highest near the surface and along a sloping layer in the top panel, and low in the deep waters. Values are read from the colour scale.',
      'Hai mặt cắt glider của tán xạ ngược của hạt b_bp(715) (thang màu 0 tới 0,9 × 10⁻³ m⁻¹) theo khoảng cách khoảng 60 km và độ sâu từ 0 tới 500 m. Các sọc thẳng đứng là kiểu lấy mẫu zig-zag (răng cưa): glider đi xuống và đi lên, nên mỗi sọc là một lần lặn hay nổi. '
      'Giá trị cao nhất gần mặt nước và dọc một lớp nghiêng ở ô trên, và thấp ở nước sâu. Các giá trị đọc từ thang màu.', v=2,
      ex=[E('Pure sea water also backscatters at 715 nm. Using the Morel formula with\n\n'
            r'$$S=37,\qquad \delta=0.09$$' '\n\n'
            'compute\n\n'
            r'$$b_{bw}(715)=\frac{b_w(715)}{2}$$' '\n\n'
            'and compare with the maximum of the colour scale, 0.9 × 10⁻³ m⁻¹.',
            'Nước biển tinh khiết cũng tán xạ ngược ở 715 nm. Dùng công thức Morel với\n\n'
            r'$$S=37,\qquad \delta=0.09$$' '\n\n'
            'tính\n\n'
            r'$$b_{bw}(715)=\frac{b_w(715)}{2}$$' '\n\n'
            'và so với cực đại của thang màu, 0,9 × 10⁻³ m⁻¹.',
            r'b_{bw}(715)=3.1\times10^{-4}\,\mathrm{m^{-1}},\qquad \frac{0.9\times10^{-3}}{3.1\times10^{-4}}=2.9',
            r'$$\begin{aligned}b_w(715)&=2.882\times10^{-3}\left(\frac{715}{500}\right)^{-4.32}=6.15\times10^{-4}\,\mathrm{m^{-1}}\\ b_{bw}&=\frac{b_w}{2}=3.07\times10^{-4}\,\mathrm{m^{-1}}\end{aligned}$$' '\n\n'
            'The top of the scale is 2.9 times the water value: the particulate signal is not overwhelmingly larger than water in the deep ocean, which is why the water contribution must be removed exactly (slide 62). The scale maximum is a colour-bar reading.',
            r'$$\begin{aligned}b_w(715)&=2.882\times10^{-3}\left(\frac{715}{500}\right)^{-4.32}=6.15\times10^{-4}\,\mathrm{m^{-1}}\\ b_{bw}&=\frac{b_w}{2}=3.07\times10^{-4}\,\mathrm{m^{-1}}\end{aligned}$$' '\n\n'
            'Đỉnh của thang bằng 2,9 lần giá trị của nước: tín hiệu hạt không lớn áp đảo nước ở đại dương sâu, vì thế đóng góp của nước phải được loại chính xác (slide 62). Cực đại của thang là số đọc từ thanh màu.',
            chk=['close(2.882e-3*(715/500)**-4.32, 6.15e-4, 0.03e-4)', 'close(2.882e-3*(715/500)**-4.32/2, 3.07e-4, 0.02e-4)', 'close(0.9e-3/(2.882e-3*(715/500)**-4.32/2), 2.93, 0.05)'])]),
    S(113, ('The Argo floats', 'Các float Argo'),
      'A world map of the Argo floats with the title "The Argo floats": 4153 floats on 30 June 2025, as printed in red on the map, each point a float, spread over the open oceans from 60°S to 60°N. '
      'The density is nearly uniform, which is the point of the design: a regular array of profilers covering the global ocean.',
      'Bản đồ thế giới của các float Argo với tiêu đề “The Argo floats”: 4153 float vào ngày 30 tháng 6 năm 2025, như in màu đỏ trên bản đồ, mỗi điểm là một float, trải trên các đại dương khơi từ 60°N tới 60°S. '
      'Mật độ gần đồng đều, đó là điểm chính của thiết kế: một mảng đều các máy đo mặt cắt phủ toàn đại dương.', v=3,
      ex=[E('The ice-free ocean area is about 3.6 × 10⁸ km² (our assumption). With 4153 floats, what is the area per float and the mean spacing?',
            'Diện tích đại dương không băng khoảng 3,6 × 10⁸ km² (giả định của chúng ta). Với 4153 float, diện tích trên mỗi float và khoảng cách trung bình là bao nhiêu?',
            r'\frac{3.6\times10^{8}}{4153}=8.7\times10^{4}\,\mathrm{km^{2}},\qquad \sqrt{8.7\times10^{4}}\approx295\,\mathrm{km}',
            'The area per float is\n\n'
            r'$$\frac{3.61\times10^{8}}{4153}=86\,900\,\mathrm{km^{2}}$$' '\n\n'
            'that is, one float in a square of 295 km by 295 km. Each float makes a profile every few days, so the ocean is sampled at the scale of a few hundred km, which is coarse but global.',
            'Diện tích trên mỗi float là\n\n'
            r'$$\frac{3.61\times10^{8}}{4153}=86\,900\,\mathrm{km^{2}}$$' '\n\n'
            'tức một float trong hình vuông 295 km × 295 km. Mỗi float cho một mặt cắt sau vài ngày, nên đại dương được lấy mẫu ở thang vài trăm km, thô nhưng toàn cầu.',
            chk=['close(3.61e8/4153, 86925, 5)', 'close(sqrt(3.61e8/4153), 294.8, 0.2)'])]),
    S(114, ('From XBT to Argo', 'Từ XBT tới Argo'),
      'Figure 9: the locations of the XBT (red) and Argo (blue) profiles for the year 2000 (top) and 2007 (bottom) "illustrate the evolution of both networks". In 2000 the red XBT tracks follow the shipping lines and leave whole ocean basins empty; in 2007 the blue Argo points cover the global ocean evenly, including the southern hemisphere.',
      'Hình 9: vị trí các mặt cắt XBT (đỏ) và Argo (xanh lam) cho năm 2000 (trên) và 2007 (dưới) “minh họa sự phát triển của cả hai mạng”. Năm 2000 các vệt XBT đỏ đi theo tuyến hàng hải và để trống cả các bồn đại dương; năm 2007 các điểm Argo xanh lam phủ đều toàn đại dương, kể cả Nam bán cầu.', v=2,
      ex=[E('Why does the map of XBT profiles follow the shipping lanes, and what does this imply for the sampling?',
            'Vì sao bản đồ các mặt cắt XBT đi theo các tuyến hàng hải, và điều này hàm ý gì cho việc lấy mẫu?',
            ('XBTs are launched from ships of opportunity, so they are where the ships go; large regions of the southern oceans are not sampled. The floats drift freely and fill those gaps.',
             'XBT được thả từ các tàu cơ hội, nên chúng ở nơi tàu đi qua; nhiều vùng lớn của đại dương phía nam không được lấy mẫu. Các float trôi tự do và lấp các khoảng trống đó.'),
            'Compare the top and bottom maps.', 'So bản đồ trên và dưới.', kind='concept')]),
    S(115, ('BGC-Argo: the biogeochemical floats', 'BGC-Argo: các float sinh địa hóa'),
      'A map of the biogeochemical Argo floats for May 2025 (generated by ocean-ops.org on 2025-06-17, projection Plate Carrée). The legend gives the latest location of the operational floats: operational floats 788; suspended particles 551; downwelling irradiance 166; pH 451; nitrate 447; chlorophyll a 551; oxygen 782; and full BGC floats 77. '
      'The symbols carry the list of the sensors of each float, and the blue circles mark the full BGC floats. The numbers are read directly from the legend at 250 dpi.',
      'Bản đồ các float Argo sinh địa hóa cho tháng 5 năm 2025 (do ocean-ops.org tạo ngày 2025-06-17, phép chiếu Plate Carrée). Chú giải cho vị trí mới nhất của các float đang hoạt động: float hoạt động 788; hạt lơ lửng 551; độ rọi hướng xuống 166; pH 451; nitrat 447; chlorophyll a 551; oxy 782; và float BGC đầy đủ 77. '
      'Các ký hiệu mang danh sách cảm biến của mỗi float, và các vòng tròn xanh lam đánh dấu các float BGC đầy đủ. Các số đọc trực tiếp từ chú giải ở 250 dpi.', v=3,
      why=('This page lists the variables of BGC-Argo (oxygen, nitrate, pH, Chl, particles, irradiance); a quick question is "which sensors are on the float, and why".',
           'Trang này liệt kê các biến của BGC-Argo (oxy, nitrat, pH, Chl, hạt, độ rọi); một câu hỏi nhanh là “float có những cảm biến nào, và vì sao”.'),
      ex=[E('From the legend, what fraction of the 788 operational BGC floats carry an oxygen sensor, a chlorophyll sensor, an irradiance sensor, and all sensors (full BGC)?',
            'Từ chú giải, phần nào trong 788 float BGC hoạt động mang cảm biến oxy, cảm biến chlorophyll, cảm biến độ rọi, và đầy đủ cảm biến (BGC đầy đủ)?',
            r'\frac{782}{788}=99.2\ \%,\quad \frac{551}{788}=69.9\ \%,\quad \frac{166}{788}=21.1\ \%,\quad \frac{77}{788}=9.8\ \%',
            'Oxygen is on almost every float (782 of 788). Chlorophyll is on 551, that is 70 %, and irradiance on 166, 21 %. Only 77 floats (9.8 %) carry the full set of sensors. The numbers are those of the legend; the sum of sensors exceeds 788 because each float carries several.',
            'Oxy có trên gần như mọi float (782 trên 788). Chlorophyll có trên 551, tức 70 %, và độ rọi trên 166, 21 %. Chỉ 77 float (9,8 %) mang đủ bộ cảm biến. Các số là của chú giải; tổng số cảm biến vượt 788 vì mỗi float mang nhiều cảm biến.',
            chk=['close(782/788, 0.9924, 0.0001)', 'close(551/788, 0.6992, 0.0001)', 'close(166/788, 0.2107, 0.0001)', 'close(77/788, 0.0977, 0.0001)']),
         E('Compare the 788 BGC floats with the 4153 Argo floats of slide 113 (dates differ by a month, so the result is approximate). What share of the array is biogeochemical?',
           'So 788 float BGC với 4153 float Argo của slide 113 (ngày khác nhau một tháng, nên kết quả chỉ gần đúng). Mảng float có bao nhiêu phần là sinh địa hóa?',
           r'\frac{788}{4153}=19\,\%',
           'The ratio\n\n'
           r'$$\frac{788}{4153}=0.19$$' '\n\n'
           'means that about one float in five is biogeochemical. The slides come from two different dates (30 June and May 2025), so this is an estimate.',
           'Tỉ số\n\n'
           r'$$\frac{788}{4153}=0.19$$' '\n\n'
           'có nghĩa là khoảng cứ năm float thì có một là sinh địa hóa. Các slide lấy từ hai ngày khác nhau (30 tháng 6 và tháng 5 năm 2025), nên đây chỉ là ước lượng.',
           chk=['close(788/4153, 0.1897, 0.0001)'])]),
    S(116, ('The BGC-Argo web viewer', 'Bộ xem web BGC-Argo'),
      'The address https://biogeochemical-argo.org/ and a screenshot of the web viewer: a list of floats on the left (search, countries, key areas, project, status), a satellite map of the Atlantic and Africa with float positions and tracks on the right. '
      'The data of the floats are public and can be browsed like this.',
      'Địa chỉ https://biogeochemical-argo.org/ và ảnh chụp màn hình bộ xem web: danh sách float bên trái (tìm kiếm, quốc gia, khu vực chính, dự án, trạng thái), bản đồ vệ tinh Đại Tây Dương và châu Phi với vị trí và quỹ đạo float bên phải. '
      'Dữ liệu của các float là công khai và có thể xem như vậy.', v=1),
    S(117, ('A profile from a BGC-Argo float', 'Một mặt cắt từ một float BGC-Argo'),
      'The viewer with a pop-up window "Cycle 131, date 2019/03/17" showing the data from one profile: potential temperature, salinity, potential density anomaly, chlorophyll a, CDOM, b_bp at 700 nm, dissolved oxygen, and the downwelling irradiance. On the map on the right, the green track is the drift of the float. '
      'Each ascent gives all the variables of slide 97 in the same profile, which is the strength of the biogeochemical floats.',
      'Bộ xem với một cửa sổ bật lên “Cycle 131, ngày 2019/03/17” cho dữ liệu của một mặt cắt: nhiệt độ thế, độ mặn, dị thường mật độ thế, chlorophyll a, CDOM, b_bp ở 700 nm, oxy hòa tan, và độ rọi hướng xuống. Trên bản đồ bên phải, đường màu xanh lục là quỹ đạo trôi của float. '
      'Mỗi lần nổi cho mọi biến của slide 97 trong cùng một mặt cắt, đó là sức mạnh của các float sinh địa hóa.', v=2,
      ex=[E('Name six variables of the profile on the pop-up window of the slide.',
            'Kể sáu biến của mặt cắt trên cửa sổ bật lên của slide.',
            ('Potential temperature, salinity, potential density anomaly, chlorophyll a, CDOM, b_bp(700), dissolved oxygen, downwelling irradiance (any six).',
             'Nhiệt độ thế, độ mặn, dị thường mật độ thế, chlorophyll a, CDOM, b_bp(700), oxy hòa tan, độ rọi hướng xuống (sáu biến bất kỳ).'),
            'Read the panel titles.', 'Đọc các tiêu đề ô.', kind='concept')]),
    S(118, ('Sections of the variables along the life of a float', 'Các mặt cắt của các biến theo đời của một float'),
      'Example section plots from one float, against time (columns are cycles) and depth: potential temperature, salinity, potential density anomaly, chlorophyll a, CDOM, b_bp at 700 nm, dissolved oxygen, and the downwelling irradiance at 380, 412 and 490 nm and PAR, with a note "no data or no sensor" for nitrate. '
      'The panels are too small to read numbers, so we do not use any; the lesson is the richness of the data set: physical and bio-optical variables in the same coordinates from the surface to 2000 m (irradiance to 300 m).',
      'Các ô mặt cắt ví dụ của một float, theo thời gian (các cột là các chu kỳ) và độ sâu: nhiệt độ thế, độ mặn, dị thường mật độ thế, chlorophyll a, CDOM, b_bp ở 700 nm, oxy hòa tan, và độ rọi hướng xuống ở 380, 412 và 490 nm và PAR, với ghi chú “no data or no sensor” cho nitrat. '
      'Các ô quá nhỏ để đọc số nên ta không dùng số nào; bài học là sự phong phú của tập dữ liệu: các biến vật lý và quang sinh học trong cùng tọa độ từ mặt nước tới 2000 m (độ rọi tới 300 m).', v=2,
      ex=[E('Why is the irradiance plotted only to 300 m while the other variables go to 2000 m?',
            'Vì sao độ rọi chỉ được vẽ tới 300 m trong khi các biến khác đi tới 2000 m?',
            ('Light is absorbed in the upper ocean, so the irradiance is measurable only in the euphotic and upper layers (slide 101, and the IOP–AOP lecture); below that it is below the detection limit.',
             'Ánh sáng bị hấp thụ ở đại dương tầng trên, nên độ rọi chỉ đo được ở tầng quang hợp và các tầng trên (slide 101, và bài IOP–AOP); dưới đó nó nằm dưới giới hạn phát hiện.'),
            'Relate to the attenuation coefficient K_d of the IOP–AOP lecture.', 'Liên hệ với hệ số suy giảm K_d của bài IOP–AOP.', kind='concept')]),
    S(119, ('Other platforms: the elephant seal', 'Các nền tảng khác: hải cẩu voi'),
      'The title "Other biogeochemical / bio-optical platforms" and a photograph of an elephant seal, with a small tag next to a one-euro coin for scale. The sensor package is small enough to be glued on the head of the animal. '
      'The idea is to use marine mammals as platforms that go where ships and floats cannot.',
      'Tiêu đề “Các nền tảng sinh địa hóa / quang sinh học khác” và ảnh một con hải cẩu voi, với một thẻ nhỏ cạnh đồng xu một euro làm tỉ lệ. Bộ cảm biến đủ nhỏ để dán lên đầu con vật. '
      'Ý tưởng là dùng động vật biển có vú làm nền tảng đi tới nơi tàu và float không tới được.', v=1,
      ex=[E('The tag is shown next to a 1-euro coin (diameter 23.25 mm, a value we quote from general knowledge, not from the slide). If the tag is about twice the width of the coin, estimate its width.',
            'Thẻ được chụp cạnh một đồng 1 euro (đường kính 23,25 mm, giá trị ta trích từ kiến thức chung, không phải từ slide). Nếu thẻ rộng khoảng gấp đôi đồng xu, ước lượng bề rộng của nó.',
            r'2\times23.25=46.5\,\mathrm{mm}',
            'A width of about 4.7 cm: a few centimetres, which is why it can be carried by an animal. The factor 2 is a visual estimate and only an order of magnitude.',
            'Bề rộng khoảng 4,7 cm: vài xentimét, đó là lý do một con vật mang được. Hệ số 2 là ước lượng bằng mắt và chỉ là bậc độ lớn.',
            chk=['close(2*23.25, 46.5, 1e-9)'])]),
    S(120, ('Seal-borne profiles of temperature and chlorophyll', 'Các mặt cắt nhiệt độ và chlorophyll do hải cẩu mang'),
      'Left: a seal with a tag, and two globes showing the tracks of the animals around the Antarctic and the Southern Ocean. Right: two time–depth sections over about 100 days: the temperature from −2 to 12 °C down to about 1500 m, and the chlorophyll a from 0 to 3 mg m⁻³ in the upper 250 m. Values are read from the colour bars.\n\n'
      'Message: animals sample the polar regions that are inaccessible to floats and ships, and give a long time series of the structure of the water column.',
      'Trái: một con hải cẩu gắn thẻ, và hai quả cầu cho các vệt di chuyển của động vật quanh Nam Cực và Nam Đại Dương. Phải: hai mặt cắt thời gian–độ sâu trong khoảng 100 ngày: nhiệt độ từ −2 tới 12 °C tới khoảng 1500 m, và chlorophyll a từ 0 tới 3 mg m⁻³ ở 250 m trên cùng. Các giá trị đọc từ thanh màu.\n\n'
      'Thông điệp: động vật lấy mẫu các vùng cực mà float và tàu không tới được, và cho chuỗi thời gian dài về cấu trúc cột nước.', v=2,
      ex=[E('Over about 100 days a seal makes about 1000 dives to 500 m or more (our assumption). How many profiles per day is that, and how does it compare with a float cycle of 10 days?',
            'Trong khoảng 100 ngày một con hải cẩu thực hiện khoảng 1000 lần lặn tới 500 m hoặc hơn (giả định của chúng ta). Đó là bao nhiêu mặt cắt mỗi ngày, và so với chu kỳ float 10 ngày thì thế nào?',
            r'\begin{aligned}\text{seal: }&\frac{1000}{100}=10\ \text{profiles per day}\\ \text{float: }&\frac{1}{10}=0.1\ \text{profiles per day}\end{aligned}',
            'Ten per day against one every ten days: a factor of 100 more profiles in the same time, but along the path of the animal and not uniformly in space. The number of dives is an illustration, not a value from the slide.',
            'Mười mỗi ngày so với một mỗi mười ngày: nhiều gấp 100 lần mặt cắt trong cùng thời gian, nhưng dọc đường đi của con vật và không đều về không gian. Số lần lặn chỉ là minh họa, không phải giá trị từ slide.',
            chk=['close(1000/100, 10, 1e-12)', 'close(10/(1/10), 100, 1e-9)']),
         E('Why can a seal sample places that a float cannot?',
           'Vì sao hải cẩu lấy mẫu được những nơi float không làm được?',
           ('It moves actively, including under the sea ice and to the polar areas inaccessible to floats and ships; a float only drifts with the currents and cannot communicate when under ice.',
            'Nó di chuyển chủ động, kể cả dưới băng biển và tới các vùng cực mà float và tàu không tới được; float chỉ trôi theo dòng và không truyền thông được khi ở dưới băng.'),
           'Read the message of the slide.', 'Đọc thông điệp của slide.', kind='concept')]),
]
