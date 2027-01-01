# -*- coding: utf-8 -*-
"""Walkthrough MO6: Marine Optics slides 72-84 (IOPs versus biogeochemistry, second part)."""
from walk_lib import S, E

LECTURE = dict(
    title=('IOPs versus biogeochemistry (2): absorption, fluorescence, diel cycles', 'IOP với sinh địa hóa (2): hấp thụ, huỳnh quang, chu kỳ ngày đêm'),
    intro=('Slides 72 to 84 continue the link between the IOPs and biogeochemical parameters: the absorption of particles and phytoplankton against chlorophyll, the particulate absorption ratio as an index of how organic the particles are, '
           'the coloured dissolved matter against chlorophyll, dissolved organic carbon and salinity, the three factors that control fluorescence (chlorophyll, pigment packaging, photoprotective quenching), '
           'the photoadaptation seen in c_p versus chlorophyll, the diel cycles of attenuation and backscattering, and a section across a bloom, a front and a nepheloid layer. '
           'Plan: slides 72–77 in 30 minutes, slides 78–84 (core) in 35 minutes.',
           'Các slide 72 đến 84 tiếp tục mối liên hệ giữa IOP và các tham số sinh địa hóa: hấp thụ của hạt và thực vật phù du theo chlorophyll, tỉ số hấp thụ của hạt như chỉ số mức độ hữu cơ của hạt, '
           'chất hòa tan có màu theo chlorophyll, carbon hữu cơ hòa tan và độ mặn, ba yếu tố điều khiển huỳnh quang (chlorophyll, đóng gói sắc tố, dập tắt bảo vệ quang), '
           'sự thích nghi ánh sáng thấy trong c_p theo chlorophyll, các chu kỳ ngày đêm của suy giảm và tán xạ ngược, và một mặt cắt qua đợt nở hoa, front và lớp nepheloid. '
           'Kế hoạch dạy: slide 72–77 trong 30 phút, slide 78–84 (trọng tâm) trong 35 phút.'),
    books='Bricaud et al. (1995, 1998); Wozniak et al. (2010); Mannino et al. (2012); Blough and Del Vecchio (2002) via Sosik (2008); Loisel and Morel (1998); Kiefer (1973); Boss et al. (2004)',
)

SLIDES = [
    S(72, ('Absorption versus chlorophyll (Bricaud et al., 1995)', 'Hấp thụ theo chlorophyll (Bricaud và cs., 1995)'),
      'Log–log scatter plots of a_p(440) (panel a, r² = 0.91) and a_φ(440) (panel b, r² = 0.90) against the mean chlorophyll concentration <Chl> from 0.01 to 30 mg m⁻³, for N = 1166 samples. The points lie along a straight line with dashed envelopes of plus or minus a factor 2. '
      'Reading: a(440) is about 0.003 m⁻¹ at Chl = 0.02 and about 0.3 m⁻¹ at Chl = 20 mg m⁻³. The slope on the log–log plot is below 1, which means that the specific absorption decreases as Chl increases (as on slide 32). Values are read from the graph.',
      'Các biểu đồ phân tán log–log của a_p(440) (ô a, r² = 0,91) và a_φ(440) (ô b, r² = 0,90) theo nồng độ chlorophyll trung bình <Chl> từ 0,01 tới 30 mg m⁻³, cho N = 1166 mẫu. Các điểm nằm dọc một đường thẳng với đường bao nét đứt cộng trừ hệ số 2. '
      'Đọc: a(440) khoảng 0,003 m⁻¹ ở Chl = 0,02 và khoảng 0,3 m⁻¹ ở Chl = 20 mg m⁻³. Độ dốc trên đồ thị log–log nhỏ hơn 1, nghĩa là hấp thụ riêng giảm khi Chl tăng (như ở slide 32). Các giá trị đọc từ đồ thị.', v=3,
      ex=[E('From the two values read on the graph (0.003 at Chl = 0.02 and 0.3 at Chl = 20) find the exponent B of a(440) = A Chl^B, and the specific absorption at both ends.',
            'Từ hai giá trị đọc trên đồ thị (0,003 ở Chl = 0,02 và 0,3 ở Chl = 20) tìm số mũ B của a(440) = A Chl^B, và hấp thụ riêng ở hai đầu.',
            r'B=\frac{\ln(0.3/0.003)}{\ln(20/0.02)}=0.667;\qquad \frac{a}{\text{Chl}}=0.15\ \text{and}\ 0.015\ \text{m}^{2}\,\text{mg}^{-1}',
            'The ratio of a is 100 and of Chl is 1000, so B = ln100/ln1000 = 2/3. The specific absorption is 0.003/0.02 = 0.15 and 0.3/20 = 0.015 m² mg⁻¹: a fall by a factor 10, in the range read on slide 32. The numbers are read from the graph, ±30 %.',
            'Tỉ số của a là 100 và của Chl là 1000, nên B = ln100/ln1000 = 2/3. Hấp thụ riêng là 0,003/0,02 = 0,15 và 0,3/20 = 0,015 m² mg⁻¹: giảm 10 lần, nằm trong khoảng đọc ở slide 32. Các số đọc từ đồ thị, ±30 %.',
            chk=['close(log(0.3/0.003)/log(20/0.02), 0.6667, 0.0001)', 'close(0.003/0.02, 0.15, 1e-9)', 'close(0.3/20, 0.015, 1e-9)']),
         E('What does the dashed envelope of ±factor 2 tell a user of such a relationship?',
           'Đường bao nét đứt ±hệ số 2 nói gì với người dùng quan hệ như vậy?',
           ('Predicting a(440) from Chl alone is uncertain by a factor of 2 up or down for most samples.',
            'Dự đoán a(440) chỉ từ Chl có bất định gấp 2 lên hoặc xuống với phần lớn mẫu.'),
           'Read the legend of the dashed lines.', 'Đọc chú giải của các đường nét đứt.', kind='concept')]),
    S(73, ('Non-algal to total particulate absorption versus chlorophyll', 'Hấp thụ của hạt không phải tảo trên tổng hấp thụ của hạt theo chlorophyll'),
      'A log–log scatter plot of the ratio a_nap(440)/a_p(440) on a vertical axis from 0.01 to 1 against <Chl> (mg m⁻³) from 0.01 to about 10. The cloud of points is wide: for most samples the ratio is between about 0.1 and 0.5, with a few samples down to 0.01 at low chlorophyll. '
      'There is no credit or caption on the page. We therefore only read the general message: the share of the non-algal particles in the particulate absorption varies a lot and is not controlled by chlorophyll alone.',
      'Biểu đồ phân tán log–log của tỉ số a_nap(440)/a_p(440) trên trục đứng từ 0,01 tới 1 theo <Chl> (mg m⁻³) từ 0,01 tới khoảng 10. Đám điểm rộng: với phần lớn mẫu tỉ số nằm giữa khoảng 0,1 và 0,5, một số ít mẫu xuống tới 0,01 ở chlorophyll thấp. '
      'Trang không có nguồn hay chú thích. Vì vậy ta chỉ đọc thông điệp chung: phần của hạt không phải tảo trong hấp thụ của hạt biến thiên nhiều và không chỉ do chlorophyll điều khiển.', v=2,
      ex=[E('For a sample with a_p(440) = 0.050 m⁻¹ and a_nap/a_p = 0.25, find a_nap(440) and a_ph(440) (assume a_p = a_ph + a_nap).',
            'Với mẫu có a_p(440) = 0,050 m⁻¹ và a_nap/a_p = 0,25, tìm a_nap(440) và a_ph(440) (giả sử a_p = a_ph + a_nap).',
            r'a_{nap}=0.25\times0.050=0.0125\ \text{m}^{-1},\qquad a_{ph}=0.0375\ \text{m}^{-1}',
            'The non-algal part is 0.0125 m⁻¹ and the phytoplankton part is the rest, 0.0375 m⁻¹ (75 %). The numbers are ours.',
            'Phần không phải tảo là 0,0125 m⁻¹ và phần thực vật phù du là phần còn lại, 0,0375 m⁻¹ (75 %). Các số là của chúng ta.',
            chk=['close(0.25*0.050, 0.0125, 1e-12)', 'close(0.050-0.0125, 0.0375, 1e-12)'])]),
    S(74, ('The red-to-green particulate absorption ratio as an index of organic content', 'Tỉ số hấp thụ đỏ trên lục của hạt như chỉ số hàm lượng hữu cơ'),
      'Wozniak et al. (2010), Figure 10: POC/SPM (0.01 to 0.5, log axis) against the spectral ratio a_p(675)/a_p(570) (0 to 3) for the Imperial Beach samples. The regression is POC/SPM = 0.0133 exp{1.27 [a_p(675)/a_p(570)]}, r² = 0.81 for the log-transformed variable, n = 44. '
      'Filled, grey and open symbols are three classes of samples, with more organic samples at the higher ratios.\n\n'
      'Message: chlorophyll absorbs at 675 nm and the other particles absorb at 570 nm; the ratio of the two is an optical index of how organic (phytoplankton-rich) the particle assemblage is.',
      'Wozniak và cs. (2010), Hình 10: POC/SPM (0,01 tới 0,5, trục log) theo tỉ số phổ a_p(675)/a_p(570) (0 tới 3) cho các mẫu Imperial Beach. Hồi quy là POC/SPM = 0,0133 exp{1,27 [a_p(675)/a_p(570)]}, r² = 0,81 cho biến đã lấy log, n = 44. '
      'Các ký hiệu đặc, xám và rỗng là ba lớp mẫu, với các mẫu hữu cơ hơn ở tỉ số cao hơn.\n\n'
      'Thông điệp: chlorophyll hấp thụ ở 675 nm còn các hạt khác hấp thụ ở 570 nm; tỉ số giữa hai là chỉ số quang học cho thấy tập hợp hạt hữu cơ (giàu thực vật phù du) đến mức nào.', v=3,
      eq=['poc_spm'],
      ex=[E('Compute POC/SPM for a_p(675)/a_p(570) = 0.5, 1 and 2.',
            'Tính POC/SPM cho a_p(675)/a_p(570) = 0,5; 1 và 2.',
            r'0.0251,\qquad 0.0474,\qquad 0.169',
            '0.0133 exp(1.27 × 0.5) = 0.0133 × 1.888 = 0.0251; 0.0133 exp(1.27) = 0.0133 × 3.561 = 0.0474; 0.0133 exp(2.54) = 0.0133 × 12.68 = 0.169. Doubling the ratio from 1 to 2 multiplies the organic fraction by e^1.27 = 3.56.',
            '0,0133 exp(1,27 × 0,5) = 0,0133 × 1,888 = 0,0251; 0,0133 exp(1,27) = 0,0133 × 3,561 = 0,0474; 0,0133 exp(2,54) = 0,0133 × 12,68 = 0,169. Tăng gấp đôi tỉ số từ 1 lên 2 nhân phần hữu cơ với e^1,27 = 3,56.',
            chk=['close(0.0133*exp(1.27*0.5), 0.0251, 0.0001)', 'close(0.0133*exp(1.27), 0.0474, 0.0001)', 'close(0.0133*exp(1.27*2), 0.1686, 0.0005)']),
         E('A water has SPM = 2.0 g m⁻³ and a ratio a_p(675)/a_p(570) = 1.5. Estimate POC.',
           'Một khối nước có SPM = 2,0 g m⁻³ và tỉ số a_p(675)/a_p(570) = 1,5. Ước lượng POC.',
           r'\frac{\text{POC}}{\text{SPM}}=0.0133\,e^{1.905}=0.0895;\qquad \text{POC}=0.18\ \text{g m}^{-3}',
           'e^(1.27 × 1.5) = e^1.905 = 6.72, so POC/SPM = 0.0895 and POC = 0.0895 × 2.0 = 0.179 g m⁻³. The regression was fitted on 44 samples of one region (Imperial Beach), so a use elsewhere is an extrapolation.',
           'e^(1,27 × 1,5) = e^1,905 = 6,72, nên POC/SPM = 0,0895 và POC = 0,0895 × 2,0 = 0,179 g m⁻³. Hồi quy được khớp trên 44 mẫu của một vùng (Imperial Beach), nên dùng ở nơi khác là ngoại suy.',
           chk=['close(0.0133*exp(1.27*1.5), 0.0895, 0.0005)', 'close(0.0133*exp(1.27*1.5)*2.0, 0.179, 0.001)'])]),
    S(75, ('CDOM versus chlorophyll and versus DOC', 'CDOM theo chlorophyll và theo DOC'),
      'The title a_cdom versus Chl and DOC ends with four question marks: the lecturer asks whether a robust relationship exists. Left: a_CDOM(443) (0.001 to 10 m⁻¹, log) against chlorophyll (0.01 to 100 mg m⁻³) for the Adriatic, Atlantic, Baltic, English Channel, Mediterranean and North Sea: positive but scattered, with about 1.5 decades of vertical spread at a given Chl, and the Baltic highest. '
      'Right: three panels of CDOM against dissolved organic carbon: A fluorescence F_n(355)/a_CM(355) against DOC, with linear trends in the mixed layer in November, March and April; B a_CDOM(355) against DOC, near zero up to about 400 µM C and then rising steeply (Rhine plume points); C a_CDOM(325) against DOC, with no clear relation. Values are read from the graphs.\n\n'
      'Answer read from the panels: relationships exist only in regional or seasonal subsets.',
      'Tiêu đề a_cdom theo Chl và DOC kết thúc bằng bốn dấu hỏi: giảng viên hỏi có tồn tại quan hệ vững chắc hay không. Trái: a_CDOM(443) (0,001 tới 10 m⁻¹, log) theo chlorophyll (0,01 tới 100 mg m⁻³) cho Adriatic, Đại Tây Dương, Baltic, eo biển Manche, Địa Trung Hải và Biển Bắc: dương nhưng phân tán, khoảng 1,5 bậc chiều thẳng đứng ở một Chl cho trước, Baltic cao nhất. '
      'Phải: ba ô của CDOM theo carbon hữu cơ hòa tan: A huỳnh quang F_n(355)/a_CM(355) theo DOC, với xu hướng tuyến tính trong lớp xáo trộn vào tháng 11, 3 và 4; B a_CDOM(355) theo DOC, gần bằng không tới khoảng 400 µM C rồi tăng dốc (điểm trong chùm sông Rhine); C a_CDOM(325) theo DOC, không có quan hệ rõ. Các giá trị đọc từ đồ thị.\n\n'
      'Câu trả lời đọc từ các ô: quan hệ chỉ tồn tại trong các tập con theo vùng hoặc mùa.', v=3,
      ex=[E('A vertical spread of 1.5 decades at a given Chl means that a_CDOM(443) can differ by what factor between two samples of the same chlorophyll?',
            'Độ phân tán thẳng đứng 1,5 bậc ở một Chl cho trước nghĩa là a_CDOM(443) có thể khác nhau bao nhiêu lần giữa hai mẫu cùng chlorophyll?',
            r'10^{1.5}=32',
            '10^1.5 = 31.6: the CDOM absorption at a given chlorophyll can differ by a factor of about 30, so chlorophyll is a poor predictor of CDOM (slide 41: no robust relationships).',
            '10^1,5 = 31,6: hấp thụ của CDOM ở một chlorophyll cho trước có thể khác nhau khoảng 30 lần, nên chlorophyll là chỉ thị dự đoán CDOM kém (slide 41: không có quan hệ vững chắc).',
            chk=['close(10**1.5, 31.62, 0.01)']),
         E('Why is the CDOM–chlorophyll link weak although both come from the biology of the ocean?',
           'Vì sao mối liên hệ CDOM–chlorophyll yếu dù cả hai đều từ sinh học đại dương?',
           ('CDOM comes from terrestrial input, from the degradation of detritus and is destroyed by photo-oxidation, with time lags relative to phytoplankton growth (slide 41).',
            'CDOM đến từ nguồn lục địa, từ phân hủy mảnh vụn và bị phá hủy bởi quang oxy hóa, với độ trễ thời gian so với sinh trưởng của thực vật phù du (slide 41).'),
           'Use the origin listed on slide 41.', 'Dùng nguồn gốc nêu ở slide 41.', kind='concept')]),
    S(76, ('Regional and seasonal DOC versus a_CDOM relationships (Mannino, 2012)', 'Quan hệ DOC theo a_CDOM theo vùng và mùa (Mannino, 2012)'),
      'DOC (µM, 0 to 300) against a_CDOM(355) (0 to 4 m⁻¹) with a linear fit for each region and season; the R² values are between 0.88 and 0.97 (Southern Mid-Atlantic Bight in summer and in fall–winter–spring, Hudson in July 2008, Delaware Bay in summer 2005/2006, Hudson in May and November 2007 and May 2009, Gulf of Maine in late May–early June 2007 and late April 2007). '
      'The slopes differ: the DOC per unit a_CDOM is highest in the Mid-Atlantic Bight in summer (steepest line) and lowest in the Gulf of Maine. Two bullets explain it: DOC per unit a_CDOM increases from north to south because of differences in source material, with more coloured terrestrial DOM exported to the Gulf of Maine, where large estuaries that degrade the DOM are absent; '
      'and a seasonal shift from the accumulation of DOC from net community production and the photo-oxidation of CDOM between spring and fall.',
      'DOC (µM, 0 tới 300) theo a_CDOM(355) (0 tới 4 m⁻¹) với một đường thẳng khớp cho mỗi vùng và mùa; giá trị R² nằm giữa 0,88 và 0,97 (Nam Mid-Atlantic Bight vào mùa hè và vào thu–đông–xuân, Hudson tháng 7 năm 2008, vịnh Delaware mùa hè 2005/2006, Hudson tháng 5 và tháng 11 năm 2007 và tháng 5 năm 2009, vịnh Maine cuối tháng 5–đầu tháng 6 năm 2007 và cuối tháng 4 năm 2007). '
      'Các độ dốc khác nhau: DOC trên mỗi đơn vị a_CDOM cao nhất ở Mid-Atlantic Bight vào mùa hè (đường dốc nhất) và thấp nhất ở vịnh Maine. Hai gạch đầu dòng giải thích: DOC trên mỗi đơn vị a_CDOM tăng từ bắc xuống nam do khác nguồn vật liệu, với nhiều DOM lục địa có màu hơn được xuất tới vịnh Maine, nơi không có các cửa sông lớn để phân hủy DOM; '
      'và sự dịch chuyển theo mùa do tích lũy DOC từ sản xuất cộng đồng thuần và quang oxy hóa CDOM giữa mùa xuân và mùa thu.', v=2,
      ex=[E('A fit has DOC = 60 + 70 a_CDOM(355) in µM (our illustrative numbers, not printed on the slide). Find DOC for a_CDOM(355) = 2 m⁻¹ and the change of DOC when a_CDOM increases by 1 m⁻¹.',
            'Một phép khớp có DOC = 60 + 70 a_CDOM(355) tính bằng µM (số minh họa của chúng ta, không in trên slide). Tìm DOC khi a_CDOM(355) = 2 m⁻¹ và sự thay đổi của DOC khi a_CDOM tăng thêm 1 m⁻¹.',
            r'\text{DOC}=60+70\times2=200\ \mu\text{M};\qquad \Delta\text{DOC}=70\ \mu\text{M per m}^{-1}',
            'The slope (70 µM per m⁻¹) is the DOC per unit of a_CDOM discussed on the slide. It differs from region to region and from season to season, so one global line would be misleading. The equation is only an example of the form of the fits.',
            'Độ dốc (70 µM trên m⁻¹) là DOC trên mỗi đơn vị a_CDOM mà slide bàn. Nó khác nhau giữa các vùng và giữa các mùa, nên một đường toàn cầu sẽ gây hiểu lầm. Phương trình chỉ là ví dụ về dạng của các phép khớp.',
            chk=['60+70*2 == 200']),
         E('Give the two explanations of the slide for the regional and seasonal differences of the slope.',
           'Nêu hai lời giải thích của slide cho sự khác nhau theo vùng và theo mùa của độ dốc.',
           ('Regional: different source materials (coloured terrestrial DOM, absence of large estuaries in the Gulf of Maine). Seasonal: accumulation of DOC from net community production and photo-oxidation of CDOM between spring and fall.',
            'Theo vùng: vật liệu nguồn khác nhau (DOM lục địa có màu, thiếu cửa sông lớn ở vịnh Maine). Theo mùa: tích lũy DOC từ sản xuất cộng đồng thuần và quang oxy hóa CDOM giữa mùa xuân và mùa thu.'),
           'The two bullets of the slide.', 'Hai gạch đầu dòng của slide.', kind='concept')]),
    S(77, ('CDOM and salinity: conservative mixing', 'CDOM và độ mặn: trộn bảo toàn'),
      'Sosik (2008), quoting Blough and Del Vecchio (2002), Figure 8.6: a_CDOM(355) in m⁻¹ against salinity for many river-to-ocean systems. Panel A (rivers and plumes: Orinoco, Gulf of Paria, Apalachicola, Suwannee, St Lawrence, Amazon and the Mid- and South Atlantic Bights) shows a_CDOM falling from 4–10 m⁻¹ at salinities 0–5 to about zero at 35–38, some curves being concave, which means non-conservative mixing. '
      'Panel B (North Sea, Baltic, East Atlantic, Tyrrhenian Sea) shows a similar drop within the first 10 ppt with an inset 0–0.2 m⁻¹ for salinities 35–39. The quoted text says that fresh water typically has much higher a_CDOM (10 m⁻¹ or more at 355 nm) than oceanic waters (0.1 m⁻¹ or less), and that for many systems the first-order variation results from near-conservative mixing of fresh and marine end members, which vary dramatically from system to system.',
      'Sosik (2008), trích Blough và Del Vecchio (2002), Hình 8.6: a_CDOM(355) đơn vị m⁻¹ theo độ mặn cho nhiều hệ từ sông ra đại dương. Ô A (sông và chùm sông: Orinoco, vịnh Paria, Apalachicola, Suwannee, St Lawrence, Amazon và các Bight Trung và Nam Đại Tây Dương) cho a_CDOM giảm từ 4–10 m⁻¹ ở độ mặn 0–5 tới khoảng không ở 35–38, một số đường lõm, nghĩa là trộn không bảo toàn. '
      'Ô B (Biển Bắc, Baltic, Đông Đại Tây Dương, biển Tyrrhenian) cho sự giảm tương tự trong 10 ppt đầu với hình nhỏ 0–0,2 m⁻¹ cho độ mặn 35–39. Đoạn văn trích nói nước ngọt thường có a_CDOM cao hơn nhiều (10 m⁻¹ hoặc hơn ở 355 nm) so với nước đại dương (0,1 m⁻¹ hoặc ít hơn), và với nhiều hệ, biến thiên bậc một là do trộn gần bảo toàn của các đầu mút nước ngọt và nước biển, vốn khác nhau rất nhiều giữa các hệ.', v=3,
      eq=['mixing'],
      ex=[E('Take a_fresh = 10 m⁻¹, a_ocean = 0.1 m⁻¹ and S_sea = 36. Find a_CDOM at S = 18 with conservative mixing, and the salinity at which a_CDOM = 1 m⁻¹.',
            'Lấy a_fresh = 10 m⁻¹, a_ocean = 0,1 m⁻¹ và S_sea = 36. Tìm a_CDOM ở S = 18 với trộn bảo toàn, và độ mặn tại đó a_CDOM = 1 m⁻¹.',
            r'a(18)=10\times0.5+0.1\times0.5=5.05\ \text{m}^{-1};\qquad S=36\,\frac{10-1}{10-0.1}=32.7',
            'At half salinity the value is the mean of the two end members, 5.05 m⁻¹. For a = 1, solve 10 (1 − S/36) + 0.1 S/36 = 1, giving S/36 = 9/9.9 and S = 32.7. With linear mixing the CDOM signal falls in proportion to the salinity: 90 % of the fresh-water signal is gone only when S reaches 32.7. A curve that falls to nearly zero within the first 10 ppt (as read in panel B) cannot come from conservative mixing of these two end members; it needs removal of CDOM or other end members.',
            'Ở nửa độ mặn giá trị là trung bình của hai đầu mút, 5,05 m⁻¹. Với a = 1, giải 10 (1 − S/36) + 0,1 S/36 = 1, cho S/36 = 9/9,9 và S = 32,7. Khi trộn tuyến tính tín hiệu CDOM giảm tỉ lệ với độ mặn: chỉ khi S đạt 32,7 thì 90 % tín hiệu nước ngọt mới mất. Một đường giảm gần về không trong 10 ppt đầu (như đọc ở ô B) không thể đến từ trộn bảo toàn của hai đầu mút này; nó cần có sự loại bỏ CDOM hoặc các đầu mút khác.',
            chk=['close(10*(1-18/36)+0.1*18/36, 5.05, 1e-9)', 'close(36*(10-1)/(10-0.1), 32.727, 0.001)']),
         E('What does a concave curve in panel A reveal, compared with a straight line?',
           'Một đường lõm ở ô A cho thấy điều gì, so với đường thẳng?',
           ('A straight line is conservative mixing of two end members; a concave curve means extra removal (or addition) of CDOM during mixing, that is non-conservative behaviour.',
            'Đường thẳng là trộn bảo toàn của hai đầu mút; đường lõm nghĩa là có thêm sự loại bỏ (hoặc bổ sung) CDOM trong khi trộn, tức ứng xử không bảo toàn.'),
           'Slide text: some systems are concave.', 'Văn bản slide: một số hệ lõm.', kind='concept')]),
    S(78, ('The three factors that influence fluorescence', 'Ba yếu tố ảnh hưởng tới huỳnh quang'),
      'A text slide: the three main factors influencing fluorescence are the chlorophyll a concentration, the pigment packaging and the photoprotective response (quenching). '
      'So the fluorescence measured by a sensor on a float or a glider is not simply proportional to chlorophyll; it must be interpreted through these three factors (next slides).',
      'Slide chữ: ba yếu tố chính ảnh hưởng tới huỳnh quang là nồng độ chlorophyll a, sự đóng gói sắc tố và đáp ứng bảo vệ quang (dập tắt). '
      'Vì vậy huỳnh quang đo bởi cảm biến trên float hay glider không đơn giản tỉ lệ với chlorophyll; phải diễn giải qua ba yếu tố này (các slide sau).', v=3,
      ex=[E('Which of the three factors is the one that changes between the morning and noon of the same day?',
            'Yếu tố nào trong ba yếu tố thay đổi giữa buổi sáng và buổi trưa của cùng một ngày?',
            ('The photoprotective response (non-photochemical quenching), which depends on the light received; see slide 80.',
             'Đáp ứng bảo vệ quang (dập tắt không quang hóa), phụ thuộc ánh sáng nhận được; xem slide 80.'),
            'Chlorophyll and packaging change slowly.', 'Chlorophyll và sự đóng gói đổi chậm.', kind='concept')]),
    S(79, ('Photoadaptation seen in c_p versus chlorophyll (Loisel and Morel, 1998)', 'Thích nghi ánh sáng thấy trong c_p theo chlorophyll (Loisel và Morel, 1998)'),
      'Four log–log panels of the particle attenuation c_p(660) against chlorophyll, under the heading "photo-adaptation process". C: OLIPAC station P1, c_p against HPLC chlorophyll, with a hook shape. D: c_p against fluorescence chlorophyll with lines of constant chlorophyll-specific attenuation c_p* = 1, 0.5, 0.2 and 0.1. '
      'E: OLIPAC station P2, with a surface plateau and the deep chlorophyll maximum (DCM) and, below it, a curve that follows c_p* ≈ 0.1. F: EUMELI 4, surface against deep layer, with the line c_p* = 0.5. '
      'Message: in the surface layer c_p stays high while chlorophyll decreases (photoadaptation lowers the chlorophyll per cell), and below the DCM chlorophyll rises again with c_p; the link between chlorophyll and c_p is therefore not unique across depth.',
      'Bốn ô log–log của suy giảm của hạt c_p(660) theo chlorophyll, dưới tiêu đề “quá trình thích nghi ánh sáng”. C: trạm OLIPAC P1, c_p theo chlorophyll HPLC, có hình móc. D: c_p theo chlorophyll huỳnh quang với các đường suy giảm riêng theo chlorophyll không đổi c_p* = 1; 0,5; 0,2 và 0,1. '
      'E: trạm OLIPAC P2, có một cao nguyên ở bề mặt và cực đại chlorophyll sâu (DCM) và, dưới nó, một đường cong theo c_p* ≈ 0,1. F: EUMELI 4, lớp mặt so với lớp sâu, với đường c_p* = 0,5. '
      'Thông điệp: ở lớp mặt c_p vẫn cao trong khi chlorophyll giảm (thích nghi ánh sáng làm giảm chlorophyll trên mỗi tế bào), và dưới DCM chlorophyll lại tăng cùng c_p; vì vậy mối liên hệ giữa chlorophyll và c_p không duy nhất theo độ sâu.', v=3,
      ex=[E('At the surface c_p(660) = 0.05 m⁻¹ with Chl = 0.10 mg m⁻³, and near the DCM c_p(660) = 0.05 m⁻¹ with Chl = 0.50 mg m⁻³ (our illustration). Compute c_p* = c_p/Chl in both layers.',
            'Ở bề mặt c_p(660) = 0,05 m⁻¹ với Chl = 0,10 mg m⁻³, và gần DCM c_p(660) = 0,05 m⁻¹ với Chl = 0,50 mg m⁻³ (minh họa của chúng ta). Tính c_p* = c_p/Chl ở cả hai lớp.',
            r'c_p^{*}=\frac{0.05}{0.10}=0.5\ \text{m}^{2}\,\text{mg}^{-1}\ \text{(surface)},\qquad \frac{0.05}{0.50}=0.1\ \text{(DCM)}',
            'With the same attenuation, the surface has five times less chlorophyll per unit attenuation: c_p* = 0.5 at the surface and 0.1 at the DCM, which are two of the reference lines of panel D and E/F. The same c_p can therefore correspond to very different chlorophyll.',
            'Với cùng suy giảm, bề mặt có chlorophyll ít gấp năm lần trên mỗi đơn vị suy giảm: c_p* = 0,5 ở bề mặt và 0,1 ở DCM, là hai trong các đường chuẩn của ô D và E/F. Cùng một c_p có thể ứng với chlorophyll rất khác nhau.',
            chk=['close(0.05/0.10, 0.5, 1e-12)', 'close(0.05/0.50, 0.1, 1e-12)']),
         E('What would be the error if chlorophyll were estimated from c_p with the single relation c_p* = 0.3 in both layers of the previous exercise?',
           'Sai số sẽ là bao nhiêu nếu chlorophyll được ước lượng từ c_p với một quan hệ duy nhất c_p* = 0,3 ở cả hai lớp của bài tập trước?',
           r'\text{Chl}_{est}=\frac{0.05}{0.3}=0.167;\quad \frac{0.167}{0.10}=1.67,\quad \frac{0.167}{0.50}=0.33',
           'Chl_est = 0.05/0.3 = 0.167 mg m⁻³ in both layers: an overestimate by 67 % at the surface (true 0.10) and an underestimate by 67 % at the DCM (true 0.50). A single relation does not hold over depth.',
           'Chl_est = 0,05/0,3 = 0,167 mg m⁻³ ở cả hai lớp: thừa 67 % ở bề mặt (thật 0,10) và thiếu 67 % ở DCM (thật 0,50). Một quan hệ duy nhất không đúng theo độ sâu.',
           chk=['close(0.05/0.3, 0.1667, 0.0001)', 'close(0.05/0.3/0.10, 1.667, 0.001)', 'close(0.05/0.3/0.50, 0.333, 0.001)'])]),
    S(80, ('Non-photochemical quenching of fluorescence', 'Dập tắt không quang hóa của huỳnh quang'),
      'Title: the quenching effect, a photoprotective response aimed at preventing high-light damage (non-photochemical quenching; Kiefer 1973b and Loftus and Seliger 1975). '
      'Left: 16 March 2008. The solar PAR (µmol m⁻² s⁻¹) peaks at about 1150 around midday; below it the chlorophyll fluorescence (small black dots, relative units) falls from about 0.7 at dawn to about 0.4 at midday, while the chlorophyll a measured by HPLC (green squares) stays near 0.75–0.9 and does not drop; the fluorescence recovers to about 0.95 at night (red arrows mark the drop). '
      'Right: chlorophyll profiles at station 7 at midday and station 4 at midnight, 0 to 150 m: at midday the fluorescence in the upper 20 m or so is far below the HPLC concentration; at night they agree. Values are read from the graphs.\n\n'
      'Message: fluorescence is a proxy of chlorophyll only if non-photochemical quenching is corrected.',
      'Tiêu đề: hiệu ứng dập tắt, một đáp ứng bảo vệ quang nhằm ngăn tổn thương do ánh sáng mạnh (dập tắt không quang hóa; Kiefer 1973b và Loftus và Seliger 1975). '
      'Trái: 16 tháng 3 năm 2008. PAR Mặt Trời (µmol m⁻² s⁻¹) đạt đỉnh khoảng 1150 quanh giữa trưa; bên dưới, huỳnh quang chlorophyll (chấm đen nhỏ, đơn vị tương đối) giảm từ khoảng 0,7 lúc bình minh xuống khoảng 0,4 lúc giữa trưa, trong khi chlorophyll a đo bằng HPLC (ô vuông xanh lục) vẫn gần 0,75–0,9 và không giảm; huỳnh quang phục hồi tới khoảng 0,95 ban đêm (mũi tên đỏ đánh dấu chỗ giảm). '
      'Phải: các mặt cắt chlorophyll ở trạm 7 giữa trưa và trạm 4 giữa đêm, 0 tới 150 m: giữa trưa huỳnh quang trong khoảng 20 m trên cùng thấp hơn nhiều so với nồng độ HPLC; ban đêm hai giá trị khớp nhau. Các giá trị đọc từ đồ thị.\n\n'
      'Thông điệp: huỳnh quang chỉ là chỉ thị đại diện của chlorophyll nếu dập tắt không quang hóa được hiệu chỉnh.', v=3,
      why=('Every fluorescence time series from floats and gliders (slides 110–111) has to be corrected for this effect; it is a standard correction in bio-optics.',
           'Mọi chuỗi thời gian huỳnh quang từ float và glider (slide 110–111) phải được hiệu chỉnh hiệu ứng này; đó là một hiệu chỉnh chuẩn trong quang sinh học.'),
      ex=[E('Using the values read from the graph (fluorescence 0.7 at dawn and 0.4 at midday, with chlorophyll by HPLC constant), by what fraction does the fluorescence drop, and by what factor would chlorophyll be underestimated if the dawn calibration were applied at midday?',
            'Dùng các giá trị đọc từ đồ thị (huỳnh quang 0,7 lúc bình minh và 0,4 lúc giữa trưa, chlorophyll HPLC không đổi), huỳnh quang giảm bao nhiêu phần, và chlorophyll sẽ bị đánh giá thấp bao nhiêu lần nếu dùng hiệu chuẩn lúc bình minh vào giữa trưa?',
            r'\frac{0.7-0.4}{0.7}=43\ \%;\qquad \frac{0.4}{0.7}=0.57',
            'The fluorescence falls by 0.3/0.7 = 43 %. With the dawn calibration the chlorophyll estimated at midday is 0.4/0.7 = 0.57 of the true value, an underestimate of 43 %. The values are read from a graph, ±10 %.',
            'Huỳnh quang giảm 0,3/0,7 = 43 %. Với hiệu chuẩn lúc bình minh, chlorophyll ước lượng lúc giữa trưa bằng 0,4/0,7 = 0,57 giá trị thật, thấp hơn 43 %. Các giá trị đọc từ đồ thị, ±10 %.',
            chk=['close((0.7-0.4)/0.7, 0.4286, 0.0001)', 'close(0.4/0.7, 0.5714, 0.0001)']),
         E('Why is the comparison of a midday profile at station 7 and a midnight profile at station 4 convincing only together with the time series on the left?',
           'Vì sao việc so một mặt cắt giữa trưa ở trạm 7 với một mặt cắt giữa đêm ở trạm 4 chỉ thuyết phục khi đi cùng chuỗi thời gian bên trái?',
           ('The two profiles are at different stations, so the difference could be geographic; the time series at one site shows that the same water has lower fluorescence at midday at constant HPLC chlorophyll.',
            'Hai mặt cắt ở hai trạm khác nhau nên sự khác biệt có thể do địa lý; chuỗi thời gian tại một điểm cho thấy cùng một khối nước có huỳnh quang thấp hơn vào giữa trưa khi chlorophyll HPLC không đổi.'),
           'Compare the left and right panels.', 'So ô trái và ô phải.', kind='concept')]),
    S(81, ('Diurnal cycles of attenuation and fluorescence', 'Chu kỳ ngày đêm của suy giảm và huỳnh quang'),
      'Diurnal cycles over five days (25–29 November) from 0 to 250 m with a day–night bar on top. Top left: the fluorescence shows a deep chlorophyll maximum at about 130–150 m without a day–night cycle. Top right: the attenuation (contours 0.015 to 0.055 m⁻¹) has a surface or subsurface maximum between 50 and 100 m that grows during the day and decays at night, and a deep maximum at 130–150 m. '
      'Bottom panels: the same data in density coordinates (density excess 23 to 25 kg m⁻³): the deep chlorophyll maximum stays at a density near 24.5, while the daytime attenuation maxima occupy 23.4 to 24.0.\n\n'
      'Message: the particle attenuation shows a diel cycle (growth by day, loss by night) that the fluorescence does not show.',
      'Các chu kỳ ngày đêm trong năm ngày (25–29 tháng 11) từ 0 tới 250 m với thanh ngày–đêm phía trên. Trên trái: huỳnh quang cho thấy cực đại chlorophyll sâu ở khoảng 130–150 m không có chu kỳ ngày đêm. Trên phải: suy giảm (đường đồng mức 0,015 tới 0,055 m⁻¹) có cực đại ở mặt hoặc dưới mặt giữa 50 và 100 m tăng trong ngày và giảm ban đêm, và một cực đại sâu ở 130–150 m. '
      'Các ô dưới: cùng dữ liệu theo tọa độ mật độ (mật độ dư 23 tới 25 kg m⁻³): cực đại chlorophyll sâu ở mật độ gần 24,5, còn các cực đại suy giảm ban ngày chiếm 23,4 tới 24,0.\n\n'
      'Thông điệp: suy giảm của hạt có chu kỳ ngày đêm (lớn lên ban ngày, mất đi ban đêm) mà huỳnh quang không có.', v=3,
      ex=[E('The attenuation at 75 m goes from 0.030 m⁻¹ at dawn to 0.045 m⁻¹ at dusk (illustrative numbers read in the range of the contours). What is the relative daytime increase and the corresponding e-folding growth rate if the increase took 12 h?',
            'Suy giảm ở 75 m đi từ 0,030 m⁻¹ lúc bình minh tới 0,045 m⁻¹ lúc hoàng hôn (số minh họa trong khoảng các đường đồng mức). Mức tăng tương đối ban ngày là bao nhiêu và tốc độ tăng theo e tương ứng nếu sự tăng xảy ra trong 12 giờ?',
            r'\frac{0.045}{0.030}=1.5\ (+50\ \%);\qquad \frac{\ln1.5}{0.5\ \text{d}}=0.81\ \text{d}^{-1}',
            'The attenuation is multiplied by 1.5, i.e. +50 %. ln 1.5 = 0.405; for 12 h = 0.5 d the rate is 0.405/0.5 = 0.81 d⁻¹ (instantaneous during daylight), which is a plausible order of magnitude for fast-growing small cells but depends entirely on the illustrative numbers.',
            'Suy giảm nhân 1,5, tức +50 %. ln 1,5 = 0,405; với 12 giờ = 0,5 ngày tốc độ là 0,405/0,5 = 0,81 ngày⁻¹ (tức thời trong ban ngày), bậc độ lớn hợp lý cho các tế bào nhỏ lớn nhanh nhưng phụ thuộc hoàn toàn vào các số minh họa.',
            chk=['close(0.045/0.030, 1.5, 1e-12)', 'close(log(1.5)/0.5, 0.811, 0.001)']),
         E('Why are the same data replotted against density in the bottom panels?',
           'Vì sao cùng dữ liệu được vẽ lại theo mật độ ở các ô dưới?',
           ('Internal waves move the isopycnals up and down; in density coordinates the vertical displacement by the waves is removed and the true diel cycle and the fixed position of the deep maximum can be seen.',
            'Sóng nội làm các mặt đẳng mật độ lên xuống; trong tọa độ mật độ sự dịch chuyển thẳng đứng do sóng được loại bỏ và có thể thấy chu kỳ ngày đêm thật và vị trí cố định của cực đại sâu.'),
           'The slide itself shows that the deep maximum stays at a density near 24.5.',
           'Bản thân slide cho thấy cực đại sâu ở mật độ gần 24,5.', kind='concept')]),
    S(82, ('Diel cycles: two possible explanations', 'Chu kỳ ngày đêm: hai cách giải thích có thể'),
      'Figure 10 (5°S, 150°W): time series over 18–22 November of the integrated fluorescence and integrated particle attenuation for 0–25 m and for the euphotic layer, both with daily cycles, the attenuation peaking late in the day; at the bottom right, the c_p contour (0 to 250 m, 12–15 November) with daily maxima at 100–150 m. '
      'The text says that the variations are believed to reflect (1) a change in the particle content from the balance between primary production and the loss terms (grazing, sinking, aggregation, nocturnal convection), and (2) a daily physiological cycle that affects the specific attenuation of the individual particles.',
      'Hình 10 (5°S, 150°W): chuỗi thời gian từ 18–22 tháng 11 của huỳnh quang tích phân và suy giảm của hạt tích phân cho 0–25 m và cho tầng quang hợp, cả hai có chu kỳ ngày, suy giảm đạt đỉnh cuối ngày; ở dưới phải, đường đồng mức c_p (0 tới 250 m, 12–15 tháng 11) với các cực đại hằng ngày ở 100–150 m. '
      'Văn bản nói rằng các biến thiên được cho là phản ánh (1) sự thay đổi hàm lượng hạt từ cân bằng giữa sản xuất sơ cấp và các số hạng mất mát (bị ăn, chìm, kết tụ, đối lưu ban đêm), và (2) một chu kỳ sinh lý hằng ngày ảnh hưởng tới suy giảm riêng của từng hạt.', v=2,
      ex=[E('Name the loss terms of the particle content listed on the slide and explain why the attenuation peaks late in the day.',
            'Kể các số hạng mất mát của hàm lượng hạt được liệt kê trên slide và giải thích vì sao suy giảm đạt đỉnh vào cuối ngày.',
            ('Grazing, sinking, aggregation and nocturnal convection. The peak occurs late in the day because production during daylight has increased the particle content and the cells have grown (physiological cycle), before the losses dominate at night.',
             'Bị ăn, chìm, kết tụ và đối lưu ban đêm. Đỉnh xảy ra vào cuối ngày vì sản xuất ban ngày đã tăng hàm lượng hạt và tế bào đã lớn lên (chu kỳ sinh lý), trước khi các mất mát chi phối ban đêm.'),
            'Combine the two explanations of the slide.', 'Kết hợp hai lời giải thích của slide.', kind='concept')]),
    S(83, ('Diel cycle of b_bp and c_p, and the POC relation', 'Chu kỳ ngày đêm của b_bp và c_p, và quan hệ với POC'),
      'Figure 12: time series over about three days at stations A and B of the vertically integrated (0 to 1.5 Z_eu) b_bp (red circles) and c_p (blue squares) with the surface irradiance (grey): both oscillate daily. '
      'A formula is printed: the integral of POC(z) from 0 to 1.5 Z_eu equals 286 times the integral of c_p(z) plus 3163, with R² = 0.42 and N = 34; the units are not legible on the slide, so we do not use the coefficients numerically.\n\n'
      'Message: the backscattering and attenuation of particles vary with the time of day and are related to POC, though with a weak R².',
      'Hình 12: chuỗi thời gian khoảng ba ngày tại các trạm A và B của b_bp (vòng tròn đỏ) và c_p (ô vuông xanh) tích phân theo chiều thẳng đứng (0 tới 1,5 Z_eu) cùng độ rọi bề mặt (xám): cả hai dao động theo ngày. '
      'Một công thức được in: tích phân POC(z) từ 0 tới 1,5 Z_eu bằng 286 nhân tích phân c_p(z) cộng 3163, với R² = 0,42 và N = 34; đơn vị không đọc được trên slide nên ta không dùng các hệ số bằng số.\n\n'
      'Thông điệp: tán xạ ngược và suy giảm của hạt đổi theo giờ trong ngày và liên quan tới POC, dù R² yếu.', v=2,
      ex=[E('R² = 0.42 for the POC–c_p relation. What share of the variance is explained and what share is not?',
            'R² = 0,42 cho quan hệ POC–c_p. Bao nhiêu phần phương sai được giải thích và bao nhiêu phần không?',
            r'42\ \%\ \text{explained},\qquad 1-0.42=58\ \%\ \text{not explained}',
            'R² is the fraction of the variance explained by the regression: 0.42. The remainder, 0.58, is due to other factors (for example the physiological variation of the specific attenuation of slide 82).',
            'R² là phần phương sai được hồi quy giải thích: 0,42. Phần còn lại, 0,58, do các yếu tố khác (ví dụ biến thiên sinh lý của suy giảm riêng ở slide 82).',
            chk=['close(1-0.42, 0.58, 1e-12)'])]),
    S(84, ('A bloom, a front and a nepheloid layer (Boss et al., 2004)', 'Một đợt nở hoa, một front và một lớp nepheloid (Boss và cs., 2004)'),
      'A section of 27 July 2000 along the bottom over 0 to 18 km, depth 0 to 20 m, with five panels: (a) c_p(440) from 1 to 3.3 m⁻¹, (b) chlorophyll (0 to 8), (c) b_bp(440) (5 to 15, in units of 10⁻³ m⁻¹ not shown on the page), (d) b_bp/b_p(440) (0.005 to 0.018) and (e) σ_T (20 to 24). '
      'Annotations: "Bloom" at the surface between 10 and 18 km, where c_p, chlorophyll and b_bp are all high and b_bp/b_p is low (about 0.006); "Frontal zone" at about 5–10 km; and "No frontal zone – Nepheloid layer" near the bottom over 5 to 10 m, where b_bp/b_p is high (0.012 to 0.018) because of resuspended inorganic particles, with a higher density. Values are read from the graphs.\n\n'
      'Message: b_bp/b_p separates phytoplankton-dominated water from sediment-dominated water.',
      'Một mặt cắt ngày 27 tháng 7 năm 2000 dọc đáy trên 0 tới 18 km, độ sâu 0 tới 20 m, với năm ô: (a) c_p(440) từ 1 tới 3,3 m⁻¹, (b) chlorophyll (0 tới 8), (c) b_bp(440) (5 tới 15, đơn vị 10⁻³ m⁻¹ không hiện trên trang), (d) b_bp/b_p(440) (0,005 tới 0,018) và (e) σ_T (20 tới 24). '
      'Chú thích: “Bloom” ở bề mặt giữa 10 và 18 km, nơi c_p, chlorophyll và b_bp đều cao còn b_bp/b_p thấp (khoảng 0,006); “Frontal zone” ở khoảng 5–10 km; và “No frontal zone – Nepheloid layer” gần đáy trong 5 tới 10 m, nơi b_bp/b_p cao (0,012 tới 0,018) do các hạt vô cơ tái lơ lửng, với mật độ cao hơn. Các giá trị đọc từ đồ thị.\n\n'
      'Thông điệp: b_bp/b_p phân biệt nước do thực vật phù du chi phối với nước do trầm tích chi phối.', v=3,
      why=('It puts slides 57 and 71 to work: the ratio b_bp/b_p is an index of the nature of the particles, and it maps blooms and resuspension.',
           'Nó đưa slide 57 và 71 vào việc: tỉ số b_bp/b_p là chỉ số bản chất của hạt, và nó vẽ bản đồ đợt nở hoa và tái lơ lửng.'),
      ex=[E('The ratio b_bp/b_p is about 0.006 in the bloom and 0.015 in the nepheloid layer (mid-values read). For the same b_p = 2.0 m⁻¹, what are the two backscattering coefficients and their ratio?',
            'Tỉ số b_bp/b_p khoảng 0,006 trong đợt nở hoa và 0,015 trong lớp nepheloid (giá trị giữa đọc được). Với cùng b_p = 2,0 m⁻¹, hai hệ số tán xạ ngược và tỉ số của chúng là bao nhiêu?',
            r'b_{bp}=0.006\times2.0=0.012\ \text{m}^{-1},\quad 0.015\times2.0=0.030\ \text{m}^{-1},\quad \text{ratio}=2.5',
            'The backscattering is the product of the ratio and b_p: 0.012 and 0.030 m⁻¹, a factor 2.5 between them at equal scattering. The numbers are illustrative; the panel range of b_bp is 5–15 × 10⁻³ m⁻¹.',
            'Tán xạ ngược là tích của tỉ số và b_p: 0,012 và 0,030 m⁻¹, gấp 2,5 lần giữa hai giá trị khi tán xạ bằng nhau. Các số mang tính minh họa; khoảng của ô b_bp là 5–15 × 10⁻³ m⁻¹.',
            chk=['close(0.006*2.0, 0.012, 1e-12)', 'close(0.015*2.0, 0.030, 1e-12)', 'close(0.015/0.006, 2.5, 1e-12)']),
         E('Why is a high density in the nepheloid layer consistent with a high b_bp/b_p?',
           'Vì sao mật độ cao trong lớp nepheloid phù hợp với b_bp/b_p cao?',
           ('Resuspended inorganic (mineral) particles have a high refractive index and are denser than phytoplankton; slide 71 shows that a high index gives a high backscattering ratio.',
            'Các hạt vô cơ (khoáng) tái lơ lửng có chiết suất cao và đặc hơn thực vật phù du; slide 71 cho thấy chiết suất cao cho tỉ số tán xạ ngược cao.'),
           'Link with slide 71.', 'Liên hệ với slide 71.', kind='concept')]),
]
