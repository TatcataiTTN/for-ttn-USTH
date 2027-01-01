# -*- coding: utf-8 -*-
"""Walkthrough MO3: Marine Optics slides 28-45 (absorption by phytoplankton, non-algal particles and CDOM)."""
from walk_lib import S, E

LECTURE = dict(
    title=('Absorption by phytoplankton, particles and CDOM', 'Hấp thụ bởi thực vật phù du, hạt và CDOM'),
    intro=('Slides 28 to 45 cover the absorption coefficient component by component: phytoplankton (pigments, the package effect and the variability of the specific absorption), '
           'non-algal particles (exponential spectrum and the role of iron), coloured dissolved organic matter (spectral slope, fulvic and humic acids), the combined coloured detrital matter a_cdm, and a summary for Case 1 and Case 2 waters. '
           'Plan: slides 28–34 (phytoplankton) in 30 minutes, slides 35–38 in 15 minutes, slides 39–45 in 30 minutes.',
           'Các slide 28 đến 45 trình bày hệ số hấp thụ theo từng thành phần: thực vật phù du (sắc tố, hiệu ứng gói và sự biến thiên của hấp thụ riêng), '
           'hạt không phải tảo (phổ hàm mũ và vai trò của sắt), chất hữu cơ hòa tan có màu (độ dốc phổ, axit fulvic và humic), chất vụn có màu gộp a_cdm, và tổng kết cho nước Case 1 và Case 2. '
           'Kế hoạch dạy: slide 28–34 (thực vật phù du) trong 30 phút, slide 35–38 trong 15 phút, slide 39–45 trong 30 phút.'),
    books='Bricaud et al. (1995, 2004, 2012); Babin and Stramski (2004); Twardowski et al. (2004); Siegel et al. (2002); Kishino et al. (1985); Morel and Bricaud (1981)',
)

SLIDES = [
    S(28, ('What controls absorption by phytoplankton', 'Điều gì chi phối hấp thụ của thực vật phù du'),
      'Absorption by phytoplankton is due to the absorption of the different pigments, which depends on the species and on depth, and to the size and shape of the cells through the package (or discretisation) effect. '
      'Some pigments are listed with their peaks: chlorophyll a at 443 and 675 nm; carotenoids between 450 and 500 nm, in a variable proportion responsible for the blue-to-green change from oligotrophic waters (Chl below 0.1 mg m⁻³) to eutrophic waters (Chl above 1 mg m⁻³); chlorophyll c at 465 and 635 nm; and phaeopigments, which are degradation products.',
      'Hấp thụ của thực vật phù du do sự hấp thụ của các sắc tố khác nhau, phụ thuộc loài và độ sâu, và do kích thước và hình dạng tế bào thông qua hiệu ứng gói (hay hiệu ứng rời rạc). '
      'Một số sắc tố được liệt kê với đỉnh của chúng: chlorophyll a ở 443 và 675 nm; carotenoid giữa 450 và 500 nm, với tỉ lệ thay đổi chịu trách nhiệm cho sự đổi từ lam sang lục khi đi từ nước nghèo dinh dưỡng (Chl dưới 0,1 mg m⁻³) tới nước giàu dinh dưỡng (Chl trên 1 mg m⁻³); chlorophyll c ở 465 và 635 nm; và phaeopigment, là sản phẩm phân hủy.', v=3,
      ex=[E('Name the pigment responsible for the red absorption peak at 675 nm and the two wavelengths of its blue and red peaks.',
            'Nêu sắc tố chịu trách nhiệm cho đỉnh hấp thụ đỏ ở 675 nm và hai bước sóng của đỉnh lam và đỏ của nó.',
            ('Chlorophyll a, with peaks at 443 nm (blue) and 675 nm (red).', 'Chlorophyll a, với các đỉnh ở 443 nm (lam) và 675 nm (đỏ).'),
            'First line of the list of pigments.', 'Dòng đầu tiên của danh sách sắc tố.', kind='concept'),
         E('Which pigment class explains the change of the blue-to-green ratio between oligotrophic and eutrophic waters?',
           'Lớp sắc tố nào giải thích sự đổi tỉ số lam–lục giữa nước nghèo và giàu dinh dưỡng?',
           ('The carotenoids (450–500 nm), present in a variable proportion.', 'Các carotenoid (450–500 nm), có mặt với tỉ lệ thay đổi.'),
           'Read the carotenoid line of the slide.', 'Đọc dòng carotenoid của slide.', kind='concept')]),
    S(29, ('Absorption spectra of the pigments', 'Phổ hấp thụ của các sắc tố'),
      'The figure is from Bricaud et al. (2004): the weight-specific absorption spectra a*_sol,i(λ), in m² mg⁻¹, of the pigments in solvent from 400 to 700 nm, with photosynthetic carotenoids in red and non-photosynthetic ones in blue. '
      'Chlorophyll a has peaks near 440 and 675 nm (about 0.033 at 675). Chlorophyll c1 and c2 have a very high narrow peak (about 0.076) near 460 nm and small bumps near 585 and 635 nm. Chlorophyll b peaks near 470 and 650 nm. '
      'The carotenoids (fucoxanthin, peridinin, carotenes, zeaxanthin, alloxanthin, diadinoxanthin, 19′-BF and 19′-HF) absorb broadly between 450 and 520 nm and nearly nothing above 550 nm. Values are read from the graph.\n\n'
      'Consequence: everything absorbs in the blue, but only the chlorophylls absorb in the red.',
      'Hình từ Bricaud và cs. (2004): các phổ hấp thụ riêng theo khối lượng a*_sol,i(λ), đơn vị m² mg⁻¹, của các sắc tố trong dung môi từ 400 tới 700 nm, với carotenoid quang hợp màu đỏ và không quang hợp màu lam. '
      'Chlorophyll a có đỉnh gần 440 và 675 nm (khoảng 0,033 ở 675). Chlorophyll c1 và c2 có đỉnh rất cao và hẹp (khoảng 0,076) gần 460 nm và các gờ nhỏ gần 585 và 635 nm. Chlorophyll b có đỉnh gần 470 và 650 nm. '
      'Các carotenoid (fucoxanthin, peridinin, carotene, zeaxanthin, alloxanthin, diadinoxanthin, 19′-BF và 19′-HF) hấp thụ rộng giữa 450 và 520 nm và gần như không gì trên 550 nm. Các giá trị đọc từ đồ thị.\n\n'
      'Hệ quả: mọi sắc tố đều hấp thụ ở vùng lam, nhưng chỉ các chlorophyll hấp thụ ở vùng đỏ.', v=3,
      ex=[E('A sample contains only chlorophyll a at 0.5 mg m⁻³. With the solvent value a*(675) ≈ 0.033 m² mg⁻¹ read from the slide, estimate its absorption at 675 nm.',
            'Một mẫu chỉ chứa chlorophyll a với 0,5 mg m⁻³. Với giá trị trong dung môi a*(675) ≈ 0,033 m² mg⁻¹ đọc từ slide, ước lượng hấp thụ của nó ở 675 nm.',
            r'a_{sol}(675)=C\,a^{*}_{sol}(675)=0.5\times0.033=0.0165\ \text{m}^{-1}',
            'Pigment absorption is the concentration times the specific absorption: 0.5 × 0.033 = 0.0165 m⁻¹. This is the value in solvent; in living cells the package effect of slides 32–33 lowers it.',
            'Hấp thụ của sắc tố là nồng độ nhân hấp thụ riêng: 0,5 × 0,033 = 0,0165 m⁻¹. Đây là giá trị trong dung môi; trong tế bào sống hiệu ứng gói của slide 32–33 làm nó giảm.',
            chk='close(0.5*0.033, 0.0165, 1e-9)'),
         E('Which pigment classes still absorb above 600 nm?', 'Lớp sắc tố nào còn hấp thụ trên 600 nm?',
           ('Only chlorophylls (a near 675, b near 650, c near 635 nm); the carotenoids are close to zero above about 550 nm.',
            'Chỉ các chlorophyll (a gần 675, b gần 650, c gần 635 nm); carotenoid gần bằng không trên khoảng 550 nm.'),
           'Compare the coloured curves above 550 nm.', 'So các đường màu trên 550 nm.', kind='concept')]),
    S(30, ('Phytoplankton: shapes and sizes', 'Thực vật phù du: hình dạng và kích thước'),
      'Photographs and microscope images of phytoplankton: coccolithophores covered with calcite plates (electron micrographs), diatoms of many shapes, a chain-forming diatom and a cell colony. The slide is illustrative: it shows that phytoplankton cells differ in size, shape and structure, which is the origin of the package effect discussed in the next slides.',
      'Ảnh chụp và ảnh kính hiển vi của thực vật phù du: coccolithophore phủ các tấm canxit (ảnh hiển vi điện tử), tảo silic nhiều hình dạng, một tảo silic dạng chuỗi và một quần thể tế bào. Slide mang tính minh họa: cho thấy tế bào thực vật phù du khác nhau về kích thước, hình dạng và cấu trúc, là nguồn gốc của hiệu ứng gói bàn ở các slide sau.', v=1,
      ex=[E('Which property of the cells shown on this slide matters most for the package effect?',
            'Tính chất nào của các tế bào trên slide này quan trọng nhất với hiệu ứng gói?',
            ('Their size (and shape): the larger the cell and its pigment content, the stronger the self-shading of the pigments.',
             'Kích thước (và hình dạng) của chúng: tế bào và hàm lượng sắc tố càng lớn thì các sắc tố càng tự che khuất.'),
            'Link with slide 33, where the size index grows with chlorophyll.', 'Liên hệ với slide 33, nơi chỉ số kích thước tăng theo chlorophyll.', kind='concept')]),
    S(31, ('Chlorophyll-specific absorption of different taxa', 'Hấp thụ riêng theo chlorophyll của các nhóm khác nhau'),
      'The slide defines the chlorophyll-specific absorption, a*_ph(λ) = a_ph(λ)/Chl. The plot shows normalised spectra A*(λ) between 0 and 1 from 400 to 700 nm, with French labels translated here: Prochlorococcus, Synechococcus (with an extra peak near 550 nm from phycoerythrin), the mean spectrum of 14 species and diatoms (mean of 3 species). '
      'All spectra share the blue peak near 440 nm and the red peak near 675 nm; the shapes differ between 480 and 550 nm, where the accessory pigments absorb.',
      'Slide định nghĩa hấp thụ riêng theo chlorophyll, a*_ph(λ) = a_ph(λ)/Chl. Đồ thị cho các phổ chuẩn hóa A*(λ) giữa 0 và 1 từ 400 tới 700 nm, với nhãn tiếng Pháp được dịch ở đây: Prochlorococcus, Synechococcus (có thêm đỉnh gần 550 nm do phycoerythrin), phổ trung bình của 14 loài và tảo silic (trung bình 3 loài). '
      'Mọi phổ đều có đỉnh lam gần 440 nm và đỉnh đỏ gần 675 nm; hình dạng khác nhau giữa 480 và 550 nm, nơi các sắc tố phụ hấp thụ.', v=2,
      ex=[E('A water sample has a_ph(440) = 0.060 m⁻¹ and Chl = 1.5 mg m⁻³. Compute a*_ph(440).',
            'Một mẫu nước có a_ph(440) = 0,060 m⁻¹ và Chl = 1,5 mg m⁻³. Tính a*_ph(440).',
            r'a^{*}_{ph}(440)=\frac{a_{ph}(440)}{\text{Chl}}=\frac{0.060}{1.5}=0.040\ \text{m}^{2}\,\text{mg}^{-1}',
            '0.060 / 1.5 = 0.040 m² mg⁻¹. The units follow from m⁻¹ divided by mg m⁻³. The value is of the order of the ones of slide 32 for intermediate chlorophyll.',
            '0,060 / 1,5 = 0,040 m² mg⁻¹. Đơn vị đến từ m⁻¹ chia cho mg m⁻³. Giá trị cùng bậc với các giá trị ở slide 32 cho chlorophyll trung bình.',
            chk='close(0.060/1.5, 0.040, 1e-9)'),
         E('Which group shows an extra peak near 550 nm and which pigment explains it?',
           'Nhóm nào có thêm đỉnh gần 550 nm và sắc tố nào giải thích nó?',
           ('Synechococcus, because of phycoerythrin.', 'Synechococcus, do phycoerythrin.'),
           'Read the label written next to the bump.', 'Đọc nhãn ghi cạnh gờ đó.', kind='concept')]),
    S(32, ('Variability of the specific absorption (a factor of 4)', 'Biến thiên của hấp thụ riêng (gấp 4 lần)'),
      'The title asks whether the variability of a*_phy, a factor of 4, comes from the discretisation (package) effect or from the internal pigment concentration. '
      'The top-left panel (Bricaud et al., 2004) plots a_φ(440) in m⁻¹ against the total chlorophyll a on log–log axes from 0.01 to 30 mg m⁻³: the points fall on a straight line (solid for this study, dashed for Bricaud 1995), for HPLC data only. '
      'The bottom panel (Bricaud et al., 1995) shows a*_ph(412) and a*_ph(443) against Chl from 0.01 to 100 mg m⁻³: the specific absorption is high (0.1 to 0.15 m² mg⁻¹) at low Chl and falls to about 0.01–0.02 at Chl of 10–20 mg m⁻³. Values are read from the graph.\n\n'
      'Message: the specific absorption is not constant; it decreases when chlorophyll increases.',
      'Tiêu đề hỏi sự biến thiên của a*_phy, gấp 4 lần, đến từ hiệu ứng rời rạc (gói) hay từ nồng độ sắc tố bên trong. '
      'Ô trên trái (Bricaud và cs., 2004) vẽ a_φ(440) đơn vị m⁻¹ theo tổng chlorophyll a trên trục log–log từ 0,01 tới 30 mg m⁻³: các điểm nằm trên một đường thẳng (nét liền cho nghiên cứu này, nét đứt cho Bricaud 1995), chỉ dữ liệu HPLC. '
      'Ô dưới (Bricaud và cs., 1995) cho a*_ph(412) và a*_ph(443) theo Chl từ 0,01 tới 100 mg m⁻³: hấp thụ riêng cao (0,1 tới 0,15 m² mg⁻¹) ở Chl thấp và giảm xuống khoảng 0,01–0,02 ở Chl 10–20 mg m⁻³. Các giá trị đọc từ đồ thị.\n\n'
      'Thông điệp: hấp thụ riêng không hằng; nó giảm khi chlorophyll tăng.', v=3,
      ex=[E('From the values read from the bottom panel, a*_ph(443) ≈ 0.15 at low Chl and ≈ 0.015 at Chl ≈ 10–20. By what factor does the specific absorption fall?',
            'Từ các giá trị đọc ở ô dưới, a*_ph(443) ≈ 0,15 ở Chl thấp và ≈ 0,015 ở Chl ≈ 10–20. Hấp thụ riêng giảm bao nhiêu lần?',
            r'\frac{0.15}{0.015}=10',
            'The ratio is 10 across three orders of magnitude of Chl. It is larger than the "factor of 4" of the title, which refers to the scatter at a given Chl, not to the trend with Chl. Both values are read from the graph (about ±30 %).',
            'Tỉ số là 10 trên ba bậc độ lớn của Chl. Nó lớn hơn “gấp 4” của tiêu đề, vốn nói về độ phân tán ở một Chl cho trước chứ không phải xu hướng theo Chl. Cả hai giá trị đều đọc từ đồ thị (khoảng ±30 %).',
            chk='close(0.15/0.015, 10, 1e-9)'),
         E('If the points of the top-left panel follow a_φ(440) = A × Chl^B on a straight log–log line, what does B < 1 say about a*?',
           'Nếu các điểm của ô trên trái theo a_φ(440) = A × Chl^B trên đường thẳng log–log, B < 1 nói gì về a*?',
           ('Since a* = a/Chl = A × Chl^(B−1), an exponent B below 1 means a* decreases when Chl increases.',
            'Vì a* = a/Chl = A × Chl^(B−1), số mũ B nhỏ hơn 1 nghĩa là a* giảm khi Chl tăng.'),
           'Divide both sides by Chl.', 'Chia hai vế cho Chl.', kind='concept')]),
    S(33, ('The discretisation (package) effect', 'Hiệu ứng rời rạc (hiệu ứng gói)'),
      'Equation (3): Q*_a(λ) = a_φ(λ)/a_sol(λ), the ratio of the absorption of the cells to the absorption of the same pigments dissolved in a solvent. It decreases from 1 (no package effect) to 0 (maximal package effect). '
      'Equation (4): a_sol(λ) = Σ C_i a*_sol,i(λ), the sum over the pigments, each shifted to its in-vivo position. The top-right graph shows Q*_a(440) against the total chlorophyll: close to 1 at 0.03–0.1 and about 0.4 at 10–30 mg m⁻³. '
      'The bottom-right graph shows the size index, from 1–3 µm (100 % picoplankton) at low Chl up to 10–30 µm and more (100 % microplankton) at high Chl.\n\n'
      'Message: the package effect grows with chlorophyll because the cells are larger.',
      'Phương trình (3): Q*_a(λ) = a_φ(λ)/a_sol(λ), tỉ số hấp thụ của tế bào trên hấp thụ của cùng các sắc tố hòa tan trong dung môi. Nó giảm từ 1 (không có hiệu ứng gói) xuống 0 (hiệu ứng gói cực đại). '
      'Phương trình (4): a_sol(λ) = Σ C_i a*_sol,i(λ), tổng trên các sắc tố, mỗi sắc tố dịch về vị trí trong cơ thể sống. Đồ thị phải trên cho Q*_a(440) theo tổng chlorophyll: gần 1 ở 0,03–0,1 và khoảng 0,4 ở 10–30 mg m⁻³. '
      'Đồ thị phải dưới cho chỉ số kích thước, từ 1–3 µm (100 % picoplankton) ở Chl thấp tới 10–30 µm trở lên (100 % microplankton) ở Chl cao.\n\n'
      'Thông điệp: hiệu ứng gói tăng theo chlorophyll vì tế bào lớn hơn.', v=3,
      why=('The package effect explains why a* is not a constant of the pigment, and it appears in most problems on phytoplankton absorption.',
           'Hiệu ứng gói giải thích vì sao a* không phải hằng số của sắc tố, và xuất hiện trong hầu hết bài toán về hấp thụ của thực vật phù du.'),
      eq=['package'],
      ex=[E('A bloom has 10 mg m⁻³ of chlorophyll a. The specific absorption of all its pigments in solvent at 440 nm is taken as 0.07 m² mg⁻¹, the middle of the 0.05–0.09 scatter of the left panel of slide 34 (chlorophyll a alone is only about 0.03). With Q*_a(440) = 0.4 (slide 33), find a_φ(440) and the specific absorption of the cells.',
            'Một đợt nở hoa có 10 mg m⁻³ chlorophyll a. Hấp thụ riêng của mọi sắc tố trong dung môi ở 440 nm lấy bằng 0,07 m² mg⁻¹, giữa khoảng phân tán 0,05–0,09 của ô trái slide 34 (riêng chlorophyll a chỉ khoảng 0,03). Với Q*_a(440) = 0,4 (slide 33), tìm a_φ(440) và hấp thụ riêng của tế bào.',
            r'a_{sol}=10\times0.07=0.70,\qquad a_\varphi=0.4\times0.70=0.28\ \text{m}^{-1},\qquad a^{*}_\varphi=0.028\ \text{m}^{2}\,\text{mg}^{-1}',
            'a_sol = Σ C a* = 10 × 0.07 = 0.70 m⁻¹. Then a_φ = Q* × a_sol = 0.4 × 0.70 = 0.28 m⁻¹ and a*_φ = 0.28 / 10 = 0.028 m² mg⁻¹. Slide 32 shows about 0.01–0.02 at this chlorophyll, so the result is the same order, within a factor of 2, which is the accuracy allowed by values read from three different figures (about ±30 % each). The example shows how the package effect brings the solvent value of 0.07 down to the cell value.',
            'a_sol = Σ C a* = 10 × 0,07 = 0,70 m⁻¹. Rồi a_φ = Q* × a_sol = 0,4 × 0,70 = 0,28 m⁻¹ và a*_φ = 0,28 / 10 = 0,028 m² mg⁻¹. Slide 32 cho khoảng 0,01–0,02 ở chlorophyll này, nên kết quả cùng bậc, trong hệ số 2, là độ chính xác cho phép của các giá trị đọc từ ba hình khác nhau (khoảng ±30 % mỗi giá trị). Ví dụ cho thấy hiệu ứng gói kéo giá trị trong dung môi 0,07 xuống giá trị của tế bào.',
            chk=['close(10*0.07, 0.70, 1e-9)', 'close(0.4*0.70, 0.28, 1e-9)', 'close(0.28/10, 0.028, 1e-9)']),
         E('For homogeneous spheres the sphere formula Q* = (3/2ρ)[1 + 2e^−ρ/ρ + 2(e^−ρ − 1)/ρ²] (Morel and Bricaud, 1981; not on the slide) depends on ρ = a_cell d, the product of the cell absorption and the diameter. Compute Q* for ρ = 0.1, 1 and 5.',
           'Với các quả cầu đồng nhất, công thức cầu Q* = (3/2ρ)[1 + 2e^−ρ/ρ + 2(e^−ρ − 1)/ρ²] (Morel và Bricaud, 1981; không có trên slide) phụ thuộc ρ = a_cell d, tích của hấp thụ tế bào và đường kính. Tính Q* cho ρ = 0,1; 1 và 5.',
           r'Q^{*}(0.1)=0.963,\qquad Q^{*}(1)=0.707,\qquad Q^{*}(5)=0.277',
           'Evaluate the formula: for ρ = 0.1 the bracket is 1 + 2(0.9048)/0.1 + 2(0.9048 − 1)/0.01 = 1 + 18.097 − 19.033 = 0.0642 (the terms nearly cancel, so keep many digits) and the prefactor 3/(2ρ) is 15, giving 0.963. For ρ = 1 the value is 0.707 and for ρ = 5 it is 0.277. A larger cell or a stronger absorber (larger ρ) means a lower Q*: the same as the trend with Chl of slide 33.',
           'Tính công thức: với ρ = 0,1 ngoặc là 1 + 2(0,9048)/0,1 + 2(0,9048 − 1)/0,01 = 1 + 18,097 − 19,033 = 0,0642 (các số hạng gần triệt tiêu nhau nên phải giữ nhiều chữ số) và thừa số 3/(2ρ) là 15, cho 0,963. Với ρ = 1 giá trị là 0,707 và với ρ = 5 là 0,277. Tế bào lớn hơn hay chất hấp thụ mạnh hơn (ρ lớn hơn) cho Q* thấp hơn: cùng xu hướng theo Chl của slide 33.',
           chk=['close((3/(2*0.1))*(1+2*exp(-0.1)/0.1+2*(exp(-0.1)-1)/0.01), 0.963, 0.001)', 'close((3/2)*(1+2*exp(-1)+2*(exp(-1)-1)), 0.707, 0.001)', 'close((3/10)*(1+2*exp(-5)/5+2*(exp(-5)-1)/25), 0.277, 0.001)'])]),
    S(34, ('Pigment composition and photoadaptation', 'Thành phần sắc tố và thích nghi ánh sáng'),
      'The slide separates two other sources of variability. Left: a*_pigm(λ) = Σ C_i a*_sol,i(λ) at 440 nm, plotted against the total chlorophyll a; the values scatter between about 0.05 and 0.09 m² mg⁻¹, and an arrow marks the level of chlorophyll a alone (about 0.03). The pigment composition changes the value moderately, much less than the package effect. '
      'Right: "Photoadaptation", four spectra of a*_φ(λ) from 350 to 750 nm; the "High light" spectrum is the lowest (about 0.014 at 440 nm against about 0.035 for the top curve). Cells acclimated to high light absorb less per unit of chlorophyll. Values are read from the graph.',
      'Slide tách hai nguồn biến thiên khác. Trái: a*_pigm(λ) = Σ C_i a*_sol,i(λ) ở 440 nm, vẽ theo tổng chlorophyll a; các giá trị phân tán giữa khoảng 0,05 và 0,09 m² mg⁻¹, và một mũi tên đánh dấu mức của riêng chlorophyll a (khoảng 0,03). Thành phần sắc tố làm đổi giá trị vừa phải, ít hơn nhiều so với hiệu ứng gói. '
      'Phải: “Thích nghi ánh sáng”, bốn phổ a*_φ(λ) từ 350 tới 750 nm; phổ “High light” thấp nhất (khoảng 0,014 ở 440 nm so với khoảng 0,035 của đường cao nhất). Tế bào thích nghi với ánh sáng mạnh hấp thụ ít hơn trên mỗi đơn vị chlorophyll. Các giá trị đọc từ đồ thị.', v=3,
      ex=[E('By what factor does photoadaptation change a*_φ(440) between the top curve (about 0.035) and the "High light" curve (about 0.014)?',
            'Thích nghi ánh sáng làm đổi a*_φ(440) bao nhiêu lần giữa đường cao nhất (khoảng 0,035) và đường “High light” (khoảng 0,014)?',
            r'\frac{0.035}{0.014}=2.5',
            'The ratio is 2.5 (values read from the graph, ±20 %). Together with the package effect (factor 1 to 2.5 for Q*) this gives the total variability of a*_φ.',
            'Tỉ số là 2,5 (giá trị đọc từ đồ thị, ±20 %). Cùng với hiệu ứng gói (Q* thay đổi 1 tới 2,5 lần) điều này cho biến thiên tổng của a*_φ.',
            chk='close(0.035/0.014, 2.5, 1e-9)'),
         E('Name three sources of variability of the specific absorption of phytoplankton discussed in slides 32–34.',
           'Kể tên ba nguồn biến thiên của hấp thụ riêng của thực vật phù du được bàn ở slide 32–34.',
           ('The package (discretisation) effect linked to cell size, the pigment composition, and photoadaptation to the light level.',
            'Hiệu ứng gói (rời rạc) gắn với kích thước tế bào, thành phần sắc tố, và sự thích nghi với mức ánh sáng.'),
           'Titles of the three parts of slides 33–34.', 'Tiêu đề của ba phần ở slide 33–34.', kind='concept')]),
    S(35, ('Absorption by non-algal particles', 'Hấp thụ của hạt không phải tảo'),
      'Non-algal particles (NAP) come from detritus, heterotrophic bacteria and mineral particles; their absorption can be used to follow degradation processes. It is generally measured on filters with the technique of Kishino et al. (1985). '
      'The spectrum increases exponentially from long to short wavelengths; on average the slope is S = 0.011 nm⁻¹ (Roesler et al., 1989; Bricaud et al., 1998).',
      'Hạt không phải tảo (NAP) đến từ mảnh vụn hữu cơ, vi khuẩn dị dưỡng và hạt khoáng; hấp thụ của chúng có thể dùng để theo dõi các quá trình phân hủy. Nó thường được đo trên màng lọc bằng kỹ thuật của Kishino và cs. (1985). '
      'Phổ tăng theo hàm mũ từ bước sóng dài tới ngắn; trung bình độ dốc là S = 0,011 nm⁻¹ (Roesler và cs., 1989; Bricaud và cs., 1998).', v=3,
      eq=['expabs'],
      ex=[E('A filter measurement gives a_nap(412) = 0.050 m⁻¹. With the mean slope S = 0.011 nm⁻¹ find a_nap(443).',
            'Một phép đo trên màng lọc cho a_nap(412) = 0,050 m⁻¹. Với độ dốc trung bình S = 0,011 nm⁻¹ tìm a_nap(443).',
            r'a_{nap}(443)=0.050\,e^{-0.011\times31}=0.050\times0.711=0.0355\ \text{m}^{-1}',
            'The exponent is 0.011 × 31 = 0.341 and e^−0.341 = 0.7111, so 0.0355 m⁻¹: the absorption decreases by 29 % over 31 nm.',
            'Số mũ là 0,011 × 31 = 0,341 và e^−0,341 = 0,7111, nên 0,0355 m⁻¹: hấp thụ giảm 29 % trên 31 nm.',
            chk=['close(0.050*exp(-0.011*31), 0.0356, 0.0001)']),
         E('Why is the spectrum of a_nap monotonic (exponential), without the chlorophyll peaks?',
           'Vì sao phổ a_nap đơn điệu (hàm mũ), không có các đỉnh chlorophyll?',
           ('The non-algal particles are mostly detritus and minerals whose absorption is broad and increases towards the blue and UV; the pigment peaks belong to living phytoplankton.',
            'Hạt không phải tảo chủ yếu là mảnh vụn và khoáng có hấp thụ rộng và tăng về phía lam và UV; các đỉnh sắc tố thuộc thực vật phù du sống.'),
           'Compare with slide 29.', 'So với slide 29.', kind='concept')]),
    S(36, ('Spectra of non-algal particle absorption', 'Phổ hấp thụ của hạt không phải tảo'),
      'Figure 3: the chlorophyll-specific absorption a*_nap(λ), in m² mg⁻¹ from 0 to 0.08, between 400 and 700 nm, for many spectra obtained with the Kishino (1985) method. All decrease roughly exponentially with wavelength, and at 400 nm the envelope of the spectra spans about 0.01 to 0.08 m² mg⁻¹ (read from the graph).\n\n'
      'Message: the shape is the same (exponential) but the level varies by almost one order of magnitude from sample to sample.',
      'Hình 3: hấp thụ riêng theo chlorophyll a*_nap(λ), đơn vị m² mg⁻¹ từ 0 tới 0,08, giữa 400 và 700 nm, cho nhiều phổ lấy bằng phương pháp Kishino (1985). Tất cả giảm gần như theo hàm mũ theo bước sóng, và ở 400 nm đường bao các phổ trải khoảng 0,01 tới 0,08 m² mg⁻¹ (đọc từ đồ thị).\n\n'
      'Thông điệp: hình dạng giống nhau (hàm mũ) nhưng mức thay đổi gần một bậc độ lớn giữa các mẫu.', v=2,
      ex=[E('Why is a*_nap normalised by chlorophyll on this slide although non-algal particles are not chlorophyll-bearing?',
            'Vì sao a*_nap được chuẩn hóa theo chlorophyll ở slide này dù hạt không phải tảo không chứa chlorophyll?',
            ('It is a practical convention that allows comparison with the phytoplankton absorption and with the chlorophyll-based algorithms; it does not mean the chlorophyll causes the absorption.',
             'Đó là quy ước thực tế cho phép so sánh với hấp thụ của thực vật phù du và với các thuật toán dựa trên chlorophyll; không có nghĩa chlorophyll gây ra hấp thụ.'),
            'Think of how the quantity is used in the algorithms of the bio-optical lecture.',
            'Nghĩ tới cách dùng đại lượng này trong các thuật toán của bài quang sinh học.', kind='concept')]),
    S(37, ('Mineral particles: absorption spectra', 'Hạt khoáng: phổ hấp thụ'),
      'Babin and Stramski (2004). Left: the mass-specific absorption a*_m in m² g⁻¹ for 250 to 850 nm for mineral particles in suspension: samples ICE (Spitsbergen), SAH1 and SAH2 (south of France coast) and AUS (Australia). '
      'The curves decrease with wavelength roughly exponentially, about 0.3–0.35 at 250–300 nm and near zero above 600–700 nm; AUS has a shoulder up to about 500 nm before it falls, which is the signature of iron oxides. Right: dust samples from North Africa and Kuwait with the same type of decay. '
      'The caption stresses that even within one region (Kongsfjord, two batches) the shapes of the ICE spectra differ: significant variability within a single region.',
      'Babin và Stramski (2004). Trái: hấp thụ riêng theo khối lượng a*_m đơn vị m² g⁻¹ cho 250 tới 850 nm của các hạt khoáng lơ lửng: các mẫu ICE (Spitsbergen), SAH1 và SAH2 (bờ nam nước Pháp) và AUS (Úc). '
      'Các đường giảm theo bước sóng gần như hàm mũ, khoảng 0,3–0,35 ở 250–300 nm và gần bằng không trên 600–700 nm; AUS có một vai tới khoảng 500 nm rồi mới giảm, là dấu hiệu của oxit sắt. Phải: các mẫu bụi từ Bắc Phi và Kuwait với cùng kiểu suy giảm. '
      'Chú thích nhấn mạnh rằng ngay trong một vùng (Kongsfjord, hai đợt) hình dạng phổ ICE cũng khác nhau: biến thiên đáng kể trong cùng một vùng.', v=3,
      ex=[E('The mineral absorption is about 0.3 m² g⁻¹ at 300 nm and nearly zero above 600 nm. For a suspended mineral mass of 2 g m⁻³, what is the absorption at 300 nm?',
            'Hấp thụ của khoáng khoảng 0,3 m² g⁻¹ ở 300 nm và gần bằng không trên 600 nm. Với khối lượng khoáng lơ lửng 2 g m⁻³, hấp thụ ở 300 nm là bao nhiêu?',
            r'a_{m}(300)=a^{*}_m\times M=0.3\times2=0.6\ \text{m}^{-1}',
            'The mass-specific absorption (m² g⁻¹) times the mass concentration (g m⁻³) gives m⁻¹: 0.3 × 2 = 0.6 m⁻¹ (order of magnitude, because 0.3 is read from the graph).',
            'Hấp thụ riêng theo khối lượng (m² g⁻¹) nhân nồng độ khối lượng (g m⁻³) cho m⁻¹: 0,3 × 2 = 0,6 m⁻¹ (bậc độ lớn, vì 0,3 đọc từ đồ thị).',
            chk='close(0.3*2, 0.6, 1e-9)'),
         E('What does the shoulder of the AUS spectrum up to 500 nm suggest?',
           'Vai của phổ AUS tới 500 nm gợi ý điều gì?',
           ('An iron-oxide-rich mineral: slide 38 shows that the iron content explains most of the variability of the mineral absorption.',
            'Một khoáng giàu oxit sắt: slide 38 cho thấy hàm lượng sắt giải thích phần lớn biến thiên của hấp thụ khoáng.'),
           'Link with the next slide.', 'Liên hệ với slide kế tiếp.', kind='concept')]),
    S(38, ('Mineral absorption and iron content', 'Hấp thụ của khoáng và hàm lượng sắt'),
      'Babin and Stramski (2004), continued. Left: the same spectra. Right: three scatter plots of the mass-specific absorption a*_m at 300, 400 and 500 nm against the iron content [Fe] in per cent (0 to 30 %), each with a straight-line fit: '
      'a*(300) = 0.033 [Fe] + 0.052 (R² = 0.88); a*(400) = 0.031 [Fe] − 0.043 (R² = 0.84); a*(500) = 0.017 [Fe] − 0.036 (R² = 0.59).\n\n'
      'Message: iron explains most of the variability of mineral absorption in the UV and blue, and less at 500 nm.',
      'Babin và Stramski (2004), tiếp theo. Trái: các phổ như trước. Phải: ba biểu đồ phân tán của hấp thụ riêng theo khối lượng a*_m ở 300, 400 và 500 nm theo hàm lượng sắt [Fe] tính bằng phần trăm (0 tới 30 %), mỗi biểu đồ có một đường thẳng khớp: '
      'a*(300) = 0,033 [Fe] + 0,052 (R² = 0,88); a*(400) = 0,031 [Fe] − 0,043 (R² = 0,84); a*(500) = 0,017 [Fe] − 0,036 (R² = 0,59).\n\n'
      'Thông điệp: sắt giải thích phần lớn biến thiên của hấp thụ khoáng ở UV và vùng lam, và ít hơn ở 500 nm.', v=3,
      eq=['nap_fe'],
      ex=[E('For minerals with 10 % iron, compute a*_m at 300, 400 and 500 nm from the three fits.',
            'Với khoáng chứa 10 % sắt, tính a*_m ở 300, 400 và 500 nm từ ba phép khớp.',
            r'a^{*}_m(300)=0.382,\qquad a^{*}_m(400)=0.267,\qquad a^{*}_m(500)=0.134\ \text{m}^{2}\,\text{g}^{-1}',
            '0.033 × 10 + 0.052 = 0.382; 0.031 × 10 − 0.043 = 0.267; 0.017 × 10 − 0.036 = 0.134 m² g⁻¹. The ratios 300/400 = 1.43 and 400/500 = 2.0 show that a mineral rich in iron absorbs much more in the blue than in the green.',
            '0,033 × 10 + 0,052 = 0,382; 0,031 × 10 − 0,043 = 0,267; 0,017 × 10 − 0,036 = 0,134 m² g⁻¹. Các tỉ số 300/400 = 1,43 và 400/500 = 2,0 cho thấy khoáng giàu sắt hấp thụ ở vùng lam nhiều hơn hẳn vùng lục.',
            chk=['close(0.033*10+0.052, 0.382, 1e-9)', 'close(0.031*10-0.043, 0.267, 1e-9)', 'close(0.017*10-0.036, 0.134, 1e-9)']),
         E('The 400-nm fit has a negative intercept. At which iron content does the fit give zero absorption, and what does it say about the fit?',
           'Phép khớp ở 400 nm có hệ số chặn âm. Ở hàm lượng sắt nào phép khớp cho hấp thụ bằng không, và điều này nói gì về phép khớp?',
           r'[\mathrm{Fe}]=\frac{0.043}{0.031}=1.39\ \%',
           'Setting 0.031 [Fe] − 0.043 = 0 gives [Fe] = 1.39 %. Below this value the fit would predict a negative absorption, which is not physical: the straight line is valid only in the range of the data, and the fit is not to be extrapolated to very low iron.',
           'Đặt 0,031 [Fe] − 0,043 = 0 cho [Fe] = 1,39 %. Dưới giá trị này phép khớp dự đoán hấp thụ âm, không có ý nghĩa vật lý: đường thẳng chỉ đúng trong khoảng dữ liệu, và không được ngoại suy tới hàm lượng sắt rất thấp.',
           chk=['close(0.043/0.031, 1.387, 0.001)'])]),
    S(39, ('Coloured water at a river mouth', 'Nước có màu ở cửa sông'),
      'An aerial photograph of a river mouth where dark, tea-coloured water rich in coloured dissolved organic matter meets the green and turquoise coastal water. The slide is an illustration: CDOM can be seen with the naked eye.',
      'Ảnh chụp từ trên cao một cửa sông nơi nước sẫm màu như trà, giàu chất hữu cơ hòa tan có màu, gặp nước ven bờ xanh lục và xanh ngọc. Slide mang tính minh họa: có thể thấy CDOM bằng mắt thường.', v=1,
      ex=[E('Why does the river water in the photograph look brown rather than green?',
            'Vì sao nước sông trong ảnh trông nâu chứ không xanh lục?',
            ('It is rich in CDOM, which absorbs strongly in the blue and leaves the longer wavelengths (yellow-brown).',
             'Nó giàu CDOM, vốn hấp thụ mạnh ở vùng lam và để lại các bước sóng dài hơn (vàng nâu).'),
            'Use the exponential spectrum of slide 41.', 'Dùng phổ hàm mũ của slide 41.', kind='concept')]),
    S(40, ('CDOM: a colour analogy', 'CDOM: phép so sánh với màu'),
      'A photograph of beakers of water from pale yellow to dark brown, next to beer glasses from pale to dark. It is a colour analogy for the concentration of coloured dissolved matter: the darker the liquid, the larger the absorption. The slide is an illustration only.',
      'Ảnh các cốc nước từ vàng nhạt tới nâu sẫm, cạnh các cốc bia từ nhạt tới sẫm. Đó là phép so sánh màu cho nồng độ chất hòa tan có màu: chất lỏng càng sẫm thì hấp thụ càng lớn. Slide chỉ mang tính minh họa.', v=1,
      ex=[E('If the absorption of CDOM at 443 nm doubles, what happens to the absorption of the solution at the same wavelength?',
            'Nếu hấp thụ của CDOM ở 443 nm tăng gấp đôi thì hấp thụ của dung dịch ở cùng bước sóng thế nào?',
            ('It doubles too, because the absorption of dissolved matter is proportional to its concentration (additivity).',
             'Nó cũng tăng gấp đôi, vì hấp thụ của chất hòa tan tỉ lệ với nồng độ (tính cộng).'),
            'Think of the beaker analogy.', 'Nghĩ tới phép so sánh với cốc.', kind='concept')]),
    S(41, ('Absorption by CDOM', 'Hấp thụ của CDOM'),
      'Absorption by coloured dissolved organic matter, a_ds (or a_ys, or a_cdom), concerns matter with a diameter below 0.2 µm. Its origin is terrigenous or produced locally, mainly by degradation of detrital particulate matter, and it is also affected by photo-oxidation. '
      'The slide says there are no robust relationships with chlorophyll (or a_phy) except locally, and that the spectral behaviour is the same as for a_nap. A high slope S′ means CDOM dominated by fulvic acid (marine origin); a low S′ means it is dominated by humic acid (terrestrial). The average is S′ = 0.014 nm⁻¹ (Bricaud et al., 1981). '
      'The formula is a_ds(λ) = a_ds(λ₀) exp[−S′ (λ − λ₀)]. A recent study showed that a_ds can also be modelled as a power law λ^−6.92 (Twardowski et al., 2004).',
      'Hấp thụ của chất hữu cơ hòa tan có màu, a_ds (hay a_ys, hay a_cdom), liên quan tới vật chất có đường kính dưới 0,2 µm. Nguồn gốc của nó là từ lục địa hoặc sinh ra tại chỗ, chủ yếu do phân hủy chất vụn dạng hạt, và cũng chịu ảnh hưởng của quang oxy hóa. '
      'Slide nói không có quan hệ vững chắc với chlorophyll (hay a_phy) trừ cục bộ, và ứng xử phổ giống như a_nap. S′ cao nghĩa là CDOM bị chi phối bởi axit fulvic (nguồn biển); S′ thấp nghĩa là bị chi phối bởi axit humic (lục địa). Giá trị trung bình là S′ = 0,014 nm⁻¹ (Bricaud và cs., 1981). '
      'Công thức là a_ds(λ) = a_ds(λ₀) exp[−S′ (λ − λ₀)]. Một nghiên cứu gần đây cho thấy a_ds cũng có thể được mô hình hóa bằng luật lũy thừa λ^−6,92 (Twardowski và cs., 2004).', v=3,
      why=('CDOM is the third absorber of the additivity sum; the exponential law with its slope S′ is the most used formula of this part.',
           'CDOM là chất hấp thụ thứ ba của tổng cộng tính; luật hàm mũ với độ dốc S′ là công thức dùng nhiều nhất của phần này.'),
      eq=['expabs', 'cdom_twar'],
      ex=[E('With S′ = 0.014 nm⁻¹ and a_cdom(412) = 0.100 m⁻¹ find a_cdom(443). Then find the value from the power law λ^−6.92 for comparison.',
            'Với S′ = 0,014 nm⁻¹ và a_cdom(412) = 0,100 m⁻¹ tìm a_cdom(443). Rồi tìm giá trị theo luật lũy thừa λ^−6,92 để so sánh.',
            r'a(443)=0.100\,e^{-0.014\times31}=0.0648\ \text{m}^{-1};\qquad 0.100\left(\frac{443}{412}\right)^{-6.92}=0.0605\ \text{m}^{-1}',
            'Exponential: 0.014 × 31 = 0.434, e^−0.434 = 0.6479, so 0.0648 m⁻¹. Power law: (443/412)^−6.92 = 0.6053, so 0.0605 m⁻¹. The two models differ by 7 % over this short interval, which is why both are accepted.',
            'Hàm mũ: 0,014 × 31 = 0,434, e^−0,434 = 0,6479, nên 0,0648 m⁻¹. Luật lũy thừa: (443/412)^−6,92 = 0,6053, nên 0,0605 m⁻¹. Hai mô hình khác nhau 7 % trên khoảng ngắn này, vì thế cả hai đều được chấp nhận.',
            chk=['close(0.100*exp(-0.014*31), 0.0648, 0.0001)', 'close(0.100*(443/412)**-6.92, 0.0605, 0.0001)']),
         E('What does a high S′ versus a low S′ tell about the origin of the CDOM?',
           'S′ cao so với S′ thấp nói gì về nguồn gốc của CDOM?',
           ('High S′: dominated by fulvic acid, of marine origin. Low S′: dominated by humic acid, of terrestrial origin.',
            'S′ cao: bị chi phối bởi axit fulvic, nguồn biển. S′ thấp: bị chi phối bởi axit humic, nguồn lục địa.'),
           'Two lines of the slide.', 'Hai dòng của slide.', kind='concept')]),
    S(42, ('Spectral slope of CDOM: values and variability', 'Độ dốc phổ của CDOM: giá trị và biến thiên'),
      'Left: Table 1 of Twardowski et al. (2004), the spectral slope values (nm⁻¹) from many references and places, typically 0.013 to 0.025, with the spectral range, the range of a_g(412) and the precision. '
      'Examples read on the table: Kattegat–Skagerrak 0.0234 ± 0.0036 (n = 1305), Gulf of Mexico 0.017 ± 0.002, Danish fjords 0.0194, and the "globally representative" value of Schwarz et al. (2002), 0.01725 ± 0.0034 (n = 877). '
      'Right: a scatter plot (Loisel et al., 2009) of the slope against a_cdom(443) from 0 to 0.8 m⁻¹ with a decreasing curve: the slope is about 0.033 near zero absorption and about 0.015–0.02 for a_cdom of 0.3–0.8 m⁻¹. The label of the y axis is cut off on the slide; we read it as the slope of CDOM.\n\n'
      'Message: the slope is not constant; it tends to decrease when the CDOM absorption increases.',
      'Trái: Bảng 1 của Twardowski và cs. (2004), các giá trị độ dốc phổ (nm⁻¹) từ nhiều tài liệu và địa điểm, thường 0,013 tới 0,025, kèm khoảng phổ, khoảng a_g(412) và độ chính xác. '
      'Ví dụ đọc trên bảng: Kattegat–Skagerrak 0,0234 ± 0,0036 (n = 1305), vịnh Mexico 0,017 ± 0,002, các vịnh hẹp Đan Mạch 0,0194, và giá trị “đại diện toàn cầu” của Schwarz và cs. (2002), 0,01725 ± 0,0034 (n = 877). '
      'Phải: biểu đồ phân tán (Loisel và cs., 2009) của độ dốc theo a_cdom(443) từ 0 tới 0,8 m⁻¹ với một đường cong giảm: độ dốc khoảng 0,033 gần hấp thụ bằng không và khoảng 0,015–0,02 với a_cdom từ 0,3–0,8 m⁻¹. Nhãn trục y bị cắt trên slide; ta đọc nó là độ dốc của CDOM.\n\n'
      'Thông điệp: độ dốc không hằng; nó có xu hướng giảm khi hấp thụ của CDOM tăng.', v=3,
      ex=[E('Compute the ratio a_cdom(350)/a_cdom(440) for S′ = 0.014 nm⁻¹ and for S′ = 0.0234 nm⁻¹ (Kattegat–Skagerrak).',
            'Tính tỉ số a_cdom(350)/a_cdom(440) cho S′ = 0,014 nm⁻¹ và cho S′ = 0,0234 nm⁻¹ (Kattegat–Skagerrak).',
            r'e^{0.014\times90}=3.53,\qquad e^{0.0234\times90}=8.22',
            'The ratio is exp[S′ (440 − 350)] = exp(90 S′). For 0.014: e^1.26 = 3.525; for 0.0234: e^2.106 = 8.215. The steeper the slope, the more the UV rises compared with the blue: the ratio is a quick index of the slope.',
            'Tỉ số là exp[S′ (440 − 350)] = exp(90 S′). Với 0,014: e^1,26 = 3,525; với 0,0234: e^2,106 = 8,215. Độ dốc càng lớn thì UV tăng so với vùng lam càng nhiều: tỉ số là chỉ số nhanh của độ dốc.',
            chk=['close(exp(0.014*90), 3.525, 0.001)', 'close(exp(0.0234*90), 8.215, 0.001)']),
         E('What error would you make on a_cdom(350) if you extrapolate from 440 nm with S′ = 0.014 while the true slope is 0.0234? (True value taken as reference.)',
           'Bạn mắc sai số nào với a_cdom(350) nếu ngoại suy từ 440 nm với S′ = 0,014 trong khi độ dốc thật là 0,0234? (Lấy giá trị thật làm chuẩn.)',
           r'\frac{3.525}{8.215}=0.43\ (\text{an underestimate of }57\ \%)',
           'The predicted factor from 440 to 350 is 3.525 against a true 8.215: the extrapolated value is 0.429 of the true one, a 57 % underestimate. Using a mean slope is dangerous when the true slope varies, as the right panel shows.',
           'Thừa số dự đoán từ 440 tới 350 là 3,525 so với thật 8,215: giá trị ngoại suy bằng 0,429 giá trị thật, thấp hơn 57 %. Dùng độ dốc trung bình là nguy hiểm khi độ dốc thật biến thiên, như ô phải cho thấy.',
           chk=['close(exp(0.014*90)/exp(0.0234*90), 0.429, 0.001)'])]),
    S(43, ('Coloured detrital matter a_cdm', 'Chất vụn có màu a_cdm'),
      'Coloured detrital matter a_cdm: because their spectral shapes are similar, a_cdom and a_nap are gathered into a_cdm for algorithm applications. At global scale a_cdm is dominated at 90 % by CDOM (Siegel et al., 2002).',
      'Chất vụn có màu a_cdm: vì hình dạng phổ giống nhau, a_cdom và a_nap được gộp thành a_cdm cho các ứng dụng thuật toán. Ở quy mô toàn cầu a_cdm bị chi phối 90 % bởi CDOM (Siegel và cs., 2002).', v=3,
      ex=[E('A satellite algorithm retrieves a_cdm(443) = 0.020 m⁻¹. Using the 90 % global share of CDOM, estimate a_cdom(443) and a_nap(443).',
            'Một thuật toán vệ tinh tìm được a_cdm(443) = 0,020 m⁻¹. Dùng tỉ lệ 90 % của CDOM ở quy mô toàn cầu, ước lượng a_cdom(443) và a_nap(443).',
            r'a_{cdom}=0.9\times0.020=0.018\ \text{m}^{-1},\qquad a_{nap}=0.002\ \text{m}^{-1}',
            'The share of 90 % is a global average; in a coastal area with many minerals the share of NAP can be much larger, so the split is only an order-of-magnitude estimate.',
            'Tỉ lệ 90 % là trung bình toàn cầu; ở vùng ven bờ nhiều khoáng thì tỉ lệ NAP có thể lớn hơn nhiều, nên cách tách chỉ là ước lượng bậc độ lớn.',
            chk=['close(0.9*0.020, 0.018, 1e-9)', 'close(0.020-0.018, 0.002, 1e-9)']),
         E('Why can a_cdom and a_nap be merged in an algorithm, and what information is lost?',
           'Vì sao có thể gộp a_cdom và a_nap trong thuật toán, và mất thông tin gì?',
           ('Their spectra are almost the same exponential, so a passive sensor cannot separate them; the merge loses the distinction between dissolved and particulate non-algal matter.',
            'Phổ của chúng gần như cùng một hàm mũ, nên cảm biến thụ động không tách được; việc gộp làm mất sự phân biệt giữa chất không phải tảo dạng hòa tan và dạng hạt.'),
           'Compare slides 35 and 41.', 'So slide 35 và 41.', kind='concept')]),
    S(44, ('a_cdm in the global ocean', 'a_cdm trên toàn đại dương'),
      'Four global monthly maps for May 2007 from Bricaud et al. (2012): the chlorophyll concentration (0.01–60 mg m⁻³), a quantity called S_f (its meaning is not explained on the slide, so we do not use it), a_cdm(443) (0–0.3 m⁻¹) and the slope S_cdm (0–0.03 nm⁻¹). '
      'Pattern: the gyres have the lowest chlorophyll, the lowest a_cdm (under 0.01 m⁻¹) and the highest slopes (about 0.02–0.03 nm⁻¹); coastal and high-latitude waters have high a_cdm and lower slopes (about 0.005–0.015 nm⁻¹). Values are read from the colour scales.',
      'Bốn bản đồ toàn cầu theo tháng cho tháng 5 năm 2007 từ Bricaud và cs. (2012): nồng độ chlorophyll (0,01–60 mg m⁻³), một đại lượng gọi là S_f (ý nghĩa không được giải thích trên slide nên ta không dùng), a_cdm(443) (0–0,3 m⁻¹) và độ dốc S_cdm (0–0,03 nm⁻¹). '
      'Quy luật: các hoàn lưu có chlorophyll thấp nhất, a_cdm thấp nhất (dưới 0,01 m⁻¹) và độ dốc cao nhất (khoảng 0,02–0,03 nm⁻¹); vùng ven bờ và vĩ độ cao có a_cdm cao và độ dốc thấp hơn (khoảng 0,005–0,015 nm⁻¹). Các giá trị đọc từ thang màu.', v=3,
      ex=[E('Using the pattern of the maps, explain why the slope S_cdm is high where a_cdm is low.',
            'Dựa vào quy luật của các bản đồ, giải thích vì sao độ dốc S_cdm cao ở nơi a_cdm thấp.',
            ('In the gyres the coloured matter is old, photo-oxidised and of marine origin (fulvic-type), so it has a steep slope and is present in small amounts; near the coasts fresh terrestrial matter (humic-type) gives a flatter slope and a larger absorption, as slides 41–42 say.',
             'Ở các hoàn lưu chất có màu đã cũ, bị quang oxy hóa và có nguồn biển (kiểu fulvic) nên dốc và có ít; gần bờ chất lục địa mới (kiểu humic) cho độ dốc thoải hơn và hấp thụ lớn hơn, như slide 41–42 nói.'),
            'This is an interpretation consistent with slides 41–42; the slide itself shows only the maps.',
            'Đây là cách diễn giải nhất quán với slide 41–42; bản thân slide chỉ cho các bản đồ.', kind='concept'),
         E('What are the approximate ranges of a_cdm(443) and S_cdm printed on the colour scales?',
           'Khoảng xấp xỉ của a_cdm(443) và S_cdm in trên các thang màu là bao nhiêu?',
           ('a_cdm(443): 0 to 0.3 m⁻¹; S_cdm: 0 to 0.03 nm⁻¹.', 'a_cdm(443): 0 tới 0,3 m⁻¹; S_cdm: 0 tới 0,03 nm⁻¹.'),
           'Read the colour bars.', 'Đọc các thanh màu.', kind='concept')]),
    S(45, ('Summary for absorption: Case 1 and Case 2', 'Tóm tắt về hấp thụ: Case 1 và Case 2'),
      'Two panels with the same layout, λ from 350 to 750 nm. Case 1 (left, y axis 0 to 0.08 m⁻¹): the total absorption has a minimum of about 0.03 at 400–420 nm, a small bump near 440–450 nm due to chlorophyll, then rises steeply from about 550 nm because of water; the chlorophyll curve has peaks near 440 and 675 nm; CDOM decays with wavelength. '
      'Case 2 (right, y axis 0 to 0.8 m⁻¹, ten times larger): the total is about 0.55 at 360 nm and decreases to a minimum of about 0.2 near 570 nm, not at 410; minerals (NAP) and CDOM are large in the blue. Values are read from the graph.\n\n'
      'Message: in Case 1 waters the minimum lies in the blue-green where water absorbs least, although most of its value comes from the other constituents (see the exercise); in Case 2 waters CDOM and NAP raise the blue absorption and move the minimum to green–yellow. Be careful: the two panels have different y scales.',
      'Hai ô cùng bố cục, λ từ 350 tới 750 nm. Case 1 (trái, trục y 0 tới 0,08 m⁻¹): hấp thụ toàn phần có cực tiểu khoảng 0,03 ở 400–420 nm, một gờ nhỏ gần 440–450 nm do chlorophyll, rồi tăng dốc từ khoảng 550 nm do nước; đường chlorophyll có đỉnh gần 440 và 675 nm; CDOM giảm theo bước sóng. '
      'Case 2 (phải, trục y 0 tới 0,8 m⁻¹, lớn hơn mười lần): tổng khoảng 0,55 ở 360 nm và giảm tới cực tiểu khoảng 0,2 gần 570 nm, không phải ở 410; khoáng (NAP) và CDOM lớn ở vùng lam. Các giá trị đọc từ đồ thị.\n\n'
      'Thông điệp: ở nước Case 1 cực tiểu nằm ở vùng lam–lục nơi nước hấp thụ ít nhất, dù phần lớn giá trị của nó đến từ các thành phần khác (xem bài tập); ở nước Case 2 CDOM và NAP nâng hấp thụ vùng lam và dời cực tiểu sang lục–vàng. Cẩn thận: hai ô có thang y khác nhau.', v=3,
      why=('This page summarises the whole absorption part and is the natural way to review the whole absorption part.',
           'Trang này tóm tắt cả phần hấp thụ và là cách tự nhiên để ôn lại cả phần hấp thụ.'),
      ex=[E('At the Case 1 minimum the total absorption is about 0.03 m⁻¹ and the pure-water value there is about 0.005 m⁻¹ (slide 24). What fraction of the total is not water, and what does it say?',
            'Ở cực tiểu của Case 1 hấp thụ toàn phần khoảng 0,03 m⁻¹ và giá trị nước tinh khiết ở đó khoảng 0,005 m⁻¹ (slide 24). Phần nào của tổng không phải nước, và nó nói lên điều gì?',
            r'\frac{0.03-0.005}{0.03}=0.83',
            'About 83 % of the total absorption at the minimum is due to the other constituents (CDOM, phytoplankton, NAP), even in Case 1 water: water alone does not set the minimum absorption. Both numbers are read from figures, so the fraction is approximate; the slide-26 paper finds a minimum of about twice the pure-water value for the clearest waters.',
            'Khoảng 83 % hấp thụ toàn phần ở cực tiểu do các thành phần khác (CDOM, thực vật phù du, NAP), ngay cả ở nước Case 1: nước một mình không đặt ra hấp thụ cực tiểu. Cả hai số đều đọc từ hình nên tỉ lệ chỉ gần đúng; bài báo ở slide 26 thấy cực tiểu khoảng gấp đôi giá trị nước tinh khiết cho vùng nước trong nhất.',
            chk=['close((0.03-0.005)/0.03, 0.833, 0.001)']),
         E('Why should one not compare the two panels by eye?',
           'Vì sao không nên so hai ô bằng mắt?',
           ('They have different y scales (0–0.08 versus 0–0.8 m⁻¹, a factor of 10).', 'Chúng có thang y khác nhau (0–0,08 so với 0–0,8 m⁻¹, hệ số 10).'),
           'Read the axes.', 'Đọc các trục.', kind='concept'),
         E('Where is the minimum of the total absorption in Case 2 water and why does it move?',
           'Cực tiểu của hấp thụ toàn phần ở nước Case 2 nằm ở đâu và vì sao nó dời?',
           ('Near 570 nm (green–yellow) instead of 400–420 nm, because CDOM and non-algal particles absorb strongly in the blue.',
            'Gần 570 nm (lục–vàng) thay vì 400–420 nm, vì CDOM và hạt không phải tảo hấp thụ mạnh ở vùng lam.'),
           'Right panel.', 'Ô bên phải.', kind='concept')]),
]
