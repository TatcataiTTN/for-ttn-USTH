# -*- coding: utf-8 -*-
"""Walkthrough MO2: Marine Optics slides 20-27 (pure sea water)."""
from walk_lib import S, E

LECTURE = dict(
    title=('Pure sea water', 'Nước biển tinh khiết'),
    intro=('Slides 20 to 27 deal with the reference medium of marine optics, pure sea water: the volume scattering function of Morel (1974) and its revision by Buiteveld et al. (1994), '
           'the effect of salinity and temperature, the spectra of the absorption a_w and the scattering b_w, and the successive changes in the absorption values (1994, 2007) that show that the subject is never finished. '
           'Plan: slides 20–23 (core) in 25 minutes, slides 24–27 in 20 minutes.',
           'Các slide 20 đến 27 nói về môi trường chuẩn của quang học biển, nước biển tinh khiết: hàm tán xạ thể tích của Morel (1974) và bản sửa của Buiteveld và cs. (1994), '
           'ảnh hưởng của độ mặn và nhiệt độ, các phổ hấp thụ a_w và tán xạ b_w, và những lần thay đổi liên tiếp giá trị hấp thụ (1994, 2007) cho thấy chủ đề này chưa bao giờ kết thúc. '
           'Kế hoạch dạy: slide 20–23 (trọng tâm) trong 25 phút, slide 24–27 trong 20 phút.'),
    books='Morel (1974); Buiteveld et al. (1994); Pope and Fry (1997); Morel et al. (2007), Limnology and Oceanography 52; Ocean Optics Web Book: Physics of scattering',
)

SLIDES = [
    S(20, ('Volume scattering function of pure sea water (Morel, 1974)', 'Hàm tán xạ thể tích của nước biển tinh khiết (Morel, 1974)'),
      'The VSF of pure sea water is given by Morel (1974) as β_w(θ, λ, S, T = 20 °C) = 1.38 (λ/500 nm)^−4.32 (1 + 0.3 S/37) × 10⁻⁴ × [1 + cos²θ (1 − δ)/(1 + δ)], in m⁻¹ sr⁻¹, with S the salinity, T the temperature and δ the depolarisation factor, 0.09. '
      'Boxes on the slide say that the constant 1.38 and the exponent −4.32 come from a fit using theoretical calculations, and that the factor (1 + 0.3 S/37) is fixed from laboratory experiments. The theory behind it is that of Einstein and Smoluchowski: scattering comes from the fluctuation of the density of the medium, accentuated by the fluctuation of the ionic concentration. The slide notes an impact of salinity of 30 %.\n\n'
      'Reading note: the slide prints "cos2θ"; the standard form of Morel is cos squared θ, which we use.',
      'VSF của nước biển tinh khiết theo Morel (1974) là β_w(θ, λ, S, T = 20 °C) = 1,38 (λ/500 nm)^−4,32 (1 + 0,3 S/37) × 10⁻⁴ × [1 + cos²θ (1 − δ)/(1 + δ)], đơn vị m⁻¹ sr⁻¹, với S là độ mặn, T là nhiệt độ và δ là hệ số khử cực, 0,09. '
      'Các hộp trên slide nói rằng hằng số 1,38 và số mũ −4,32 đến từ một phép khớp dùng tính toán lý thuyết, còn thừa số (1 + 0,3 S/37) được cố định từ thí nghiệm trong phòng. Lý thuyết đứng sau là của Einstein và Smoluchowski: tán xạ đến từ thăng giáng mật độ của môi trường, được tăng thêm bởi thăng giáng nồng độ ion. Slide ghi ảnh hưởng của độ mặn là 30 %.\n\n'
      'Lưu ý khi đọc: slide in “cos2θ”; dạng chuẩn của Morel là cos bình phương θ, ta dùng dạng này.', v=3,
      why=('This is the reference scattering of the ocean and the source of the λ^−4.32 law; expect a numerical question on it.',
           'Đây là tán xạ tham chiếu của đại dương và là nguồn gốc của định luật λ^−4,32; hãy chờ một câu hỏi số về nó.'),
      eq=['vsf_morel'],
      ex=[E('Compute β_w at 90° and 500 nm for salinity S = 37 with the Morel formula (δ = 0.09).',
            'Tính β_w ở 90° và 500 nm với độ mặn S = 37 theo công thức Morel (δ = 0,09).',
            r'\beta_w(90^\circ,500)=1.38\times10^{-4}\times(1+0.3)\times1=1.79\times10^{-4}\ \text{m}^{-1}\,\text{sr}^{-1}',
            'At 90° cos θ = 0, so the angular bracket is 1. With λ = 500 nm the spectral factor is 1. The salt factor is 1 + 0.3 × 37/37 = 1.3. Result: 1.38e-4 × 1.3 = 1.794e-4 m⁻¹ sr⁻¹.',
            'Ở 90° cos θ = 0 nên ngoặc góc bằng 1. Với λ = 500 nm thừa số phổ bằng 1. Thừa số muối là 1 + 0,3 × 37/37 = 1,3. Kết quả: 1,38e-4 × 1,3 = 1,794e-4 m⁻¹ sr⁻¹.',
            chk='close(1.38e-4*(1+0.3*37/37), 1.794e-4, 1e-8)'),
         E('Find the ratio β_w(450)/β_w(550) at the same angle and salinity.',
           'Tìm tỉ số β_w(450)/β_w(550) ở cùng góc và độ mặn.',
           r'\frac{\beta_w(450)}{\beta_w(550)}=\left(\frac{550}{450}\right)^{4.32}=2.38',
           'Only the spectral factor changes: (450/500)^−4.32 / (550/500)^−4.32 = (550/450)^4.32. With ln(550/450) = 0.2007 the exponent is 4.32 × 0.2007 = 0.8671 and e^0.8671 = 2.380. Blue light is scattered 2.4 times more than green light.',
           'Chỉ thừa số phổ đổi: (450/500)^−4,32 / (550/500)^−4,32 = (550/450)^4,32. Với ln(550/450) = 0,2007, số mũ là 4,32 × 0,2007 = 0,8671 và e^0,8671 = 2,380. Ánh sáng lam bị tán xạ nhiều gấp 2,4 lần ánh sáng lục.',
           chk=['close((550/450)**4.32, 2.380, 0.001)']),
         E('Where does the factor 1 + 0.3 S/37 come from, according to the boxes of the slide?',
           'Thừa số 1 + 0,3 S/37 đến từ đâu, theo các hộp trên slide?',
           ('It is fixed from laboratory experiments, whereas the constant and the exponent come from a fit using theoretical calculations.',
            'Nó được cố định từ thí nghiệm trong phòng, còn hằng số và số mũ đến từ một phép khớp dùng tính toán lý thuyết.'),
           'Read the two boxes under the formula.', 'Đọc hai hộp dưới công thức.', kind='concept')]),
    S(21, ('Effect of temperature and salinity on pure-water backscattering', 'Ảnh hưởng của nhiệt độ và độ mặn lên tán xạ ngược của nước tinh khiết'),
      'Two colour maps show the backscattering of pure water at 443 nm and 547 nm as a ratio to its value at 20 °C and a salinity of 38.4. The axes are temperature (0 to 40 °C, x) and salinity (0 to 40 g kg⁻¹, y), the colour bar goes from 0.75 to 1.10. '
      'The ratio is 1 (green) at 20 °C and a salinity near 38; it is about 0.75 (violet) at zero salinity and about 1.1 (red) at the highest salinity and lowest temperature.\n\n'
      'Reading: salinity matters more than temperature, and fresh water scatters about a quarter less than ocean water. Values are read from the colour bar, so they are approximate.',
      'Hai bản đồ màu cho tán xạ ngược của nước tinh khiết ở 443 nm và 547 nm dưới dạng tỉ số so với giá trị ở 20 °C và độ mặn 38,4. Các trục là nhiệt độ (0 tới 40 °C, x) và độ mặn (0 tới 40 g kg⁻¹, y), thanh màu đi từ 0,75 tới 1,10. '
      'Tỉ số bằng 1 (xanh lục) ở 20 °C và độ mặn gần 38; khoảng 0,75 (tím) ở độ mặn bằng không và khoảng 1,1 (đỏ) ở độ mặn cao nhất và nhiệt độ thấp nhất.\n\n'
      'Cách đọc: độ mặn quan trọng hơn nhiệt độ, và nước ngọt tán xạ ít hơn nước đại dương khoảng một phần tư. Các giá trị đọc từ thanh màu nên chỉ gần đúng.', v=2,
      ex=[E('With the salt factor of slide 20, what ratio of scattering between fresh water (S = 0) and sea water (S = 37) does the formula give? Compare with the violet end of the colour bar (about 0.75).',
            'Với thừa số muối của slide 20, công thức cho tỉ số tán xạ giữa nước ngọt (S = 0) và nước biển (S = 37) là bao nhiêu? So với đầu màu tím của thanh màu (khoảng 0,75).',
            r'\frac{1+0}{1+0.3}=0.77',
            'The salt factor is 1 for S = 0 and 1.3 for S = 37, so the ratio is 1/1.3 = 0.769. It agrees with the colour bar (≈ 0.75 read from the figure) within the accuracy of the reading.',
            'Thừa số muối là 1 với S = 0 và 1,3 với S = 37, nên tỉ số là 1/1,3 = 0,769. Nó khớp với thanh màu (≈ 0,75 đọc từ hình) trong độ chính xác của phép đọc.',
            chk='close(1/1.3, 0.769, 0.001)')]),
    S(22, ('The scattering phase function of pure sea water', 'Hàm pha tán xạ của nước biển tinh khiết'),
      'The graph shows β_w(ψ, λ) × 10⁴ in m⁻¹ sr⁻¹ on a logarithmic axis versus the scattering angle ψ from 0 to 180 degrees. Three nearly parallel U-shaped curves are drawn for 350, 450 and 550 nm: each is highest at 0 and 180 degrees, lowest at 90 degrees, and the shorter the wavelength the higher the curve. '
      'The caption (in French on the slide) says: Figure 6, scattering phase function of pure sea water for different wavelengths (in Loisel, 1999).\n\n'
      'Reading from the graph, with about 10 % accuracy: at 90 degrees β_w × 10⁴ is about 6.5 at 350 nm, 2.2 at 450 nm and 0.95 at 550 nm. '
      'The shape of the curves is the cos²θ term of the formula: the forward and backward lobes have the same height and the minimum at 90 degrees is (1 + k) times smaller than the lobes, with k = (1 − δ)/(1 + δ).',
      'Đồ thị cho β_w(ψ, λ) × 10⁴ đơn vị m⁻¹ sr⁻¹ trên trục logarit theo góc tán xạ ψ từ 0 tới 180 độ. Ba đường hình chữ U gần song song được vẽ cho 350, 450 và 550 nm: mỗi đường cao nhất ở 0 và 180 độ, thấp nhất ở 90 độ, và bước sóng càng ngắn thì đường càng cao. '
      'Chú thích (tiếng Pháp trên slide) nói: Hình 6, hàm pha tán xạ của nước biển tinh khiết cho các bước sóng khác nhau (trong Loisel, 1999).\n\n'
      'Đọc từ đồ thị, độ chính xác khoảng 10 %: ở 90 độ β_w × 10⁴ khoảng 6,5 ở 350 nm, 2,2 ở 450 nm và 0,95 ở 550 nm. '
      'Hình dạng các đường là số hạng cos²θ của công thức: thùy trước và thùy sau cao bằng nhau và cực tiểu ở 90 độ nhỏ hơn thùy (1 + k) lần, với k = (1 − δ)/(1 + δ).', v=3,
      ex=[E('With δ = 0.09, by what factor is β_w at 0° (or 180°) larger than β_w at 90°?',
            'Với δ = 0,09, β_w ở 0° (hoặc 180°) lớn hơn β_w ở 90° bao nhiêu lần?',
            r'\frac{\beta_w(0^\circ)}{\beta_w(90^\circ)}=1+\frac{1-\delta}{1+\delta}=1.83',
            'At 0° cos²θ = 1 and the bracket equals 1 + (1 − 0.09)/(1 + 0.09) = 1 + 0.8349 = 1.835; at 90° it equals 1. So the lobes are 1.83 times the minimum: a factor less than 2, which is why the scattering of pure water is nearly symmetric between forward and backward.',
            'Ở 0° cos²θ = 1 và ngoặc bằng 1 + (1 − 0,09)/(1 + 0,09) = 1 + 0,8349 = 1,835; ở 90° bằng 1. Vậy các thùy gấp 1,83 lần cực tiểu: thừa số nhỏ hơn 2, đó là lý do tán xạ của nước tinh khiết gần đối xứng giữa phía trước và phía sau.',
            chk='close(1+(1-0.09)/(1+0.09), 1.835, 0.001)'),
         E('Use the three values read from the graph at 90° (6.5, 2.2 and 0.95, ×10⁻⁴) to estimate the spectral exponent between 350 and 550 nm, and compare with −4.32.',
           'Dùng ba giá trị đọc từ đồ thị ở 90° (6,5; 2,2 và 0,95, ×10⁻⁴) để ước lượng số mũ phổ giữa 350 và 550 nm, và so với −4,32.',
           r'n=\frac{\ln(6.5/0.95)}{\ln(350/550)}=-4.3',
           'ln(6.5/0.95) = ln 6.842 = 1.923 and ln(350/550) = −0.452, so n = −4.25 (values read from a log axis, ±10 %). It is consistent with the −4.32 of the formula.',
           'ln(6,5/0,95) = ln 6,842 = 1,923 và ln(350/550) = −0,452, nên n = −4,25 (giá trị đọc từ trục log, ±10 %). Nhất quán với −4,32 của công thức.',
           chk=['close(log(6.5/0.95)/log(350/550), -4.25, 0.01)'])]),
    S(23, ('Twenty years later: Buiteveld et al. (1994)', 'Hai mươi năm sau: Buiteveld và cs. (1994)'),
      'The title is "20 years later". The formula keeps the same form but the numbers change: β_w = 1.29 (λ/500 nm)^−4.14 (1 + 0.3 S/37) × 10⁻⁴ × [1 + cos²θ (1 − δ)/(1 + δ)], with δ = 0.051, from Buiteveld et al. (1994). '
      'A box explains that the spectral dependence changes from −4.32 to −4.14 because of the reformulation of the refractive index and because it now accounts for the isothermal compressibility of water. '
      'The question written on the slide, "How much for air molecules?", is answered by the Rayleigh scattering of air, which goes as λ⁻⁴ (not written on the slide).\n\n'
      'Reading note: as on slide 20 the slide prints "cos2θ", read as cos² θ.',
      'Tiêu đề là “20 năm sau”. Công thức giữ nguyên dạng nhưng các số đổi: β_w = 1,29 (λ/500 nm)^−4,14 (1 + 0,3 S/37) × 10⁻⁴ × [1 + cos²θ (1 − δ)/(1 + δ)], với δ = 0,051, theo Buiteveld và cs. (1994). '
      'Một hộp giải thích rằng sự phụ thuộc phổ đổi từ −4,32 thành −4,14 do công thức lại chiết suất và vì nay có tính đến độ nén đẳng nhiệt của nước. '
      'Câu hỏi viết trên slide, “Còn phân tử không khí thì bao nhiêu?”, được trả lời bằng tán xạ Rayleigh của không khí, tỉ lệ theo λ⁻⁴ (không viết trên slide).\n\n'
      'Lưu ý khi đọc: như slide 20, slide in “cos2θ”, đọc là cos² θ.', v=3,
      eq=['vsf_buit'],
      ex=[E('Compute β_w at 90° and 500 nm for S = 37 with the Buiteveld constants and compare with the Morel value of slide 20.',
            'Tính β_w ở 90° và 500 nm với S = 37 bằng các hằng số của Buiteveld và so với giá trị Morel ở slide 20.',
            r'\beta_w=1.29\times10^{-4}\times1.3=1.68\times10^{-4},\qquad \frac{1.68}{1.79}=0.93',
            '1.29e-4 × 1.3 = 1.677e-4 m⁻¹ sr⁻¹, against 1.794e-4 for Morel: the newer constant is 6.5 % lower (1.677/1.794 = 0.935).',
            '1,29e-4 × 1,3 = 1,677e-4 m⁻¹ sr⁻¹, so với 1,794e-4 của Morel: hằng số mới thấp hơn 6,5 % (1,677/1,794 = 0,935).',
            chk=['close(1.29e-4*1.3, 1.677e-4, 1e-8)', 'close(1.677/1.794, 0.935, 0.001)']),
         E('Compute the total scattering b_w(500) of pure sea water (S = 37) with each set of constants, using b = 2π β(90°) (2 + (2/3) k), k = (1 − δ)/(1 + δ).',
           'Tính tán xạ toàn phần b_w(500) của nước biển tinh khiết (S = 37) với từng bộ hằng số, dùng b = 2π β(90°) (2 + (2/3) k), k = (1 − δ)/(1 + δ).',
           r'b_w^{\text{Morel}}=2.88\times10^{-3}\ \text{m}^{-1},\qquad b_w^{\text{Buiteveld}}=2.74\times10^{-3}\ \text{m}^{-1}',
           'Morel: k = 0.91/1.09 = 0.8349, (2 + 0.5566) = 2.5566, b = 2π × 1.794e-4 × 2.5566 = 2.882e-3 m⁻¹. Buiteveld: k = 0.949/1.051 = 0.9029, (2 + 0.6020) = 2.6020, b = 2π × 1.677e-4 × 2.6020 = 2.742e-3 m⁻¹. Both are about 0.003 m⁻¹ at 500 nm: the revision changes the value by 5 %.',
           'Morel: k = 0,91/1,09 = 0,8349, (2 + 0,5566) = 2,5566, b = 2π × 1,794e-4 × 2,5566 = 2,882e-3 m⁻¹. Buiteveld: k = 0,949/1,051 = 0,9029, (2 + 0,6020) = 2,6020, b = 2π × 1,677e-4 × 2,6020 = 2,742e-3 m⁻¹. Cả hai khoảng 0,003 m⁻¹ ở 500 nm: bản sửa đổi giá trị 5 %.',
           chk=['close(2*pi*1.38e-4*1.3*(2+2/3*(1-0.09)/(1+0.09)), 2.882e-3, 0.001e-3)', 'close(2*pi*1.29e-4*1.3*(2+2/3*(1-0.051)/(1+0.051)), 2.742e-3, 0.001e-3)']),
         E('How much does the wavelength dependence between 450 and 550 nm change when the exponent goes from −4.32 to −4.14?',
           'Sự phụ thuộc bước sóng giữa 450 và 550 nm thay đổi bao nhiêu khi số mũ đổi từ −4,32 thành −4,14?',
           r'\left(\frac{550}{450}\right)^{4.32}=2.38\ \to\ \left(\frac{550}{450}\right)^{4.14}=2.30',
           'The blue-to-green ratio decreases from 2.380 to 2.295 (ratio 2.30): a change of 3.6 %. The exponent is a small lever on the blue-green contrast.',
           'Tỉ số lam trên lục giảm từ 2,380 xuống 2,295: thay đổi 3,6 %. Số mũ là đòn bẩy nhỏ lên độ tương phản lam–lục.',
           chk=['close((550/450)**4.14, 2.295, 0.001)', 'close(1-2.295/2.380, 0.036, 0.001)'])]),
    S(24, ('Absorption and scattering spectra of pure sea water', 'Phổ hấp thụ và tán xạ của nước biển tinh khiết'),
      'The graph shows a_w and b_w in m⁻¹ on a log axis (10⁻³ to 10⁰) for 400 to 700 nm. The absorption a_w has a minimum of about 0.005 m⁻¹ near 415 nm and rises to about 0.6 m⁻¹ at 700 nm, with shoulders near 520–530, 575–600 and 610 nm. '
      'The scattering b_w falls smoothly from about 0.007 m⁻¹ at 400 nm to about 0.0007 m⁻¹ at 700 nm, a nearly straight line on this log plot. The two curves cross near 430–440 nm where a_w ≈ b_w ≈ 0.005. '
      'The caption gives the sources: a_w from Pope and Fry (1997), b_w from Morel (1974). The values are read from the figure, with about 10 % accuracy.\n\n'
      'Message: blue light is removed mostly by scattering and red light by absorption; water is transparent in blue-green.',
      'Đồ thị cho a_w và b_w đơn vị m⁻¹ trên trục log (10⁻³ tới 10⁰) cho 400 tới 700 nm. Hấp thụ a_w có cực tiểu khoảng 0,005 m⁻¹ gần 415 nm và tăng tới khoảng 0,6 m⁻¹ ở 700 nm, với các vai gần 520–530, 575–600 và 610 nm. '
      'Tán xạ b_w giảm đều từ khoảng 0,007 m⁻¹ ở 400 nm xuống khoảng 0,0007 m⁻¹ ở 700 nm, gần như là đường thẳng trên đồ thị log này. Hai đường cắt nhau gần 430–440 nm, nơi a_w ≈ b_w ≈ 0,005. '
      'Chú thích cho nguồn: a_w của Pope và Fry (1997), b_w của Morel (1974). Các giá trị đọc từ hình, độ chính xác khoảng 10 %.\n\n'
      'Thông điệp: ánh sáng lam bị lấy đi chủ yếu do tán xạ và ánh sáng đỏ do hấp thụ; nước trong suốt ở vùng lam–lục.', v=3,
      eq=['bw_closed'],
      ex=[E('Compute b_w at 400, 435 and 700 nm from the Morel formula for S = 37 (total scattering, δ = 0.09) and check the values read on the graph (about 0.007, 0.005 and 0.0007).',
            'Tính b_w ở 400, 435 và 700 nm từ công thức Morel với S = 37 (tán xạ toàn phần, δ = 0,09) và kiểm tra các giá trị đọc trên đồ thị (khoảng 0,007; 0,005 và 0,0007).',
            r'b_w(400)=7.6\times10^{-3},\qquad b_w(435)=5.3\times10^{-3},\qquad b_w(700)=6.7\times10^{-4}\ \text{m}^{-1}',
            'Use b_w(λ) = 4π × 1.38e-4 × (λ/500)^−4.32 × 1.3 × (1 + k/3), where k = 0.8349 so (1 + k/3) = 1.2783. The product of constants is 2.882e-3 at 500 nm; multiply by (λ/500)^−4.32, which is 2.62 at 400 nm, 1.825 at 435 nm and 0.2337 at 700 nm. The three values agree with the graph to within its accuracy.',
            'Dùng b_w(λ) = 4π × 1,38e-4 × (λ/500)^−4,32 × 1,3 × (1 + k/3), với k = 0,8349 nên (1 + k/3) = 1,2783. Tích các hằng số là 2,882e-3 ở 500 nm; nhân với (λ/500)^−4,32, bằng 2,62 ở 400 nm, 1,825 ở 435 nm và 0,2337 ở 700 nm. Ba giá trị khớp với đồ thị trong độ chính xác của nó.',
            chk=['close(2.882e-3*(400/500)**-4.32, 7.56e-3, 0.02e-3)', 'close(2.882e-3*(435/500)**-4.32, 5.26e-3, 0.02e-3)', 'close(2.882e-3*(700/500)**-4.32, 6.74e-4, 0.02e-4)']),
         E('On a plot with a logarithmic y axis and a linear wavelength axis, how does the slope of ln b_w change between 400 and 700 nm if b_w follows λ^−4.32?',
           'Trên đồ thị có trục y logarit và trục bước sóng tuyến tính, độ dốc của ln b_w đổi thế nào giữa 400 và 700 nm nếu b_w theo λ^−4,32?',
           r'\frac{d\ln b_w}{d\lambda}=\frac{-4.32}{\lambda}:\quad \frac{-4.32}{400}=-0.0108\ \text{nm}^{-1}\ \text{to}\ \frac{-4.32}{700}=-0.0062\ \text{nm}^{-1}',
           'For a power law the slope on this semi-log plot is −4.32/λ, which is 1.75 times steeper at 400 nm than at 700 nm (700/400 = 1.75). So the curve is smooth and only roughly straight over this range; it would be exactly straight on a log–log plot.',
           'Với luật lũy thừa, độ dốc trên đồ thị bán log này là −4,32/λ, dốc hơn 1,75 lần ở 400 nm so với 700 nm (700/400 = 1,75). Vậy đường cong trơn và chỉ gần thẳng trong khoảng này; nó sẽ thẳng hoàn toàn trên đồ thị log–log.',
           chk=['close(-4.32/400, -0.0108, 1e-5)', 'close(-4.32/700, -0.00617, 1e-5)', 'close(700/400, 1.75, 1e-12)'])]),
    S(25, ('New changes in 1994: the absorption of pure water', 'Thay đổi mới năm 1994: hấp thụ của nước tinh khiết'),
      'Title: "New changes in 1994!!". The graph gives the absorption of pure water from 250 to 600 nm on a log axis (0.001 to 0.1 m⁻¹) with five data sets: Zheng and Fry, Pope and Fry, Smith and Baker (dashed), Quickenden and Irvin (noisy in the UV) and Boivin et al. (points). An arrow marks the "new UV data". '
      'The Pope and Fry minimum is about 0.004–0.005 m⁻¹ near 415–420 nm, whereas Smith and Baker is systematically higher (about 0.015 at 430 nm) and about three times higher at the minimum. All data sets converge above about 520 nm. Values are read from the graph.\n\n'
      'Message: the blue values of a_w, which matter for clear waters, depended on the data set chosen.',
      'Tiêu đề: “Thay đổi mới năm 1994!!”. Đồ thị cho hấp thụ của nước tinh khiết từ 250 tới 600 nm trên trục log (0,001 tới 0,1 m⁻¹) với năm bộ dữ liệu: Zheng và Fry, Pope và Fry, Smith và Baker (nét đứt), Quickenden và Irvin (nhiễu ở UV) và Boivin và cs. (điểm). Một mũi tên chỉ “dữ liệu UV mới”. '
      'Cực tiểu của Pope và Fry khoảng 0,004–0,005 m⁻¹ gần 415–420 nm, trong khi Smith và Baker cao hơn có hệ thống (khoảng 0,015 ở 430 nm) và cao gấp khoảng ba lần ở cực tiểu. Mọi bộ dữ liệu hội tụ trên khoảng 520 nm. Các giá trị đọc từ đồ thị.\n\n'
      'Thông điệp: các giá trị a_w ở vùng lam, quan trọng với nước trong, phụ thuộc vào bộ dữ liệu được chọn.', v=3,
      ex=[E('Using the values read from the graph (Smith and Baker about 0.015 m⁻¹, Pope and Fry about 0.005 m⁻¹ near 430 nm), compute the ratio of the two data sets and the error it would make on the reflectance of a clear water where a ≈ a_w.',
            'Dùng các giá trị đọc từ đồ thị (Smith và Baker khoảng 0,015 m⁻¹, Pope và Fry khoảng 0,005 m⁻¹ gần 430 nm), tính tỉ số hai bộ dữ liệu và sai số nó gây ra cho hệ số phản xạ của nước trong nơi a ≈ a_w.',
            r'\frac{0.015}{0.005}=3,\qquad \frac{R(a=0.005)}{R(a=0.015)}\approx\frac{1/0.005}{1/0.015}=3\ \text{(if }b_b\ll a\text{)}',
            'The ratio of the two absorptions is 3. With the compact law R proportional to b_b/a (slide 18 of the IOP–AOP lecture), for b_b much smaller than a the predicted reflectance changes by the same factor 3. The readings are approximate; the lesson is the size of the effect, not the exact numbers.',
            'Tỉ số hai hấp thụ là 3. Với luật gọn R tỉ lệ b_b/a (slide 18 của bài IOP–AOP), khi b_b nhỏ hơn nhiều so với a thì hệ số phản xạ dự đoán đổi cùng thừa số 3. Các số đọc chỉ gần đúng; bài học là độ lớn của ảnh hưởng, không phải số chính xác.',
            chk=['close(0.015/0.005, 3, 1e-9)']),
         E('Which data set is systematically higher than the others in the blue, according to the slide?',
           'Bộ dữ liệu nào cao hơn các bộ khác một cách có hệ thống ở vùng lam, theo slide?',
           ('Smith and Baker (the dashed line).', 'Smith và Baker (đường nét đứt).'),
           'Compare the dashed curve to the others.', 'So đường nét đứt với các đường khác.', kind='concept')]),
    S(26, ('It is never finished: new absorption values in 2007', 'Chưa bao giờ kết thúc: giá trị hấp thụ mới năm 2007'),
      'Title: "It is never finished!! New absorption values in 2007". The slide shows the first page of Morel, Gentili, Claustre, Babin, Bricaud, Ras and Tièche, "Optical properties of the clearest natural waters" (Limnology and Oceanography, 2007), with a map inset of the South Pacific gyre (BIOSOPE cruise, between the Marquesas, Tahiti and Easter Island) and a chlorophyll colour scale. '
      'The red-boxed text of the abstract says that the total absorption has a flat minimum, about 0.007 m⁻¹, around 410–420 nm, about twice the value of pure water; and that at 310 nm the total absorption may be as low as 0.045 m⁻¹, half the value generally accepted for pure water. '
      'Particulate absorption is about 15 % of the total at 305–420 nm, and the backscattering in the UV is totally dominated by water molecules.\n\n'
      'Message: pure-water absorption in the UV and blue is still revised by measurements in the clearest waters.',
      'Tiêu đề: “Chưa bao giờ kết thúc!! Giá trị hấp thụ mới năm 2007”. Slide cho thấy trang đầu của bài Morel, Gentili, Claustre, Babin, Bricaud, Ras và Tièche, “Optical properties of the clearest natural waters” (Limnology and Oceanography, 2007), với hình nhỏ bản đồ hoàn lưu Nam Thái Bình Dương (chuyến BIOSOPE, giữa Marquesas, Tahiti và đảo Phục Sinh) và thang màu chlorophyll. '
      'Đoạn chữ khung đỏ của phần tóm tắt nói rằng hấp thụ toàn phần có cực tiểu phẳng, khoảng 0,007 m⁻¹, quanh 410–420 nm, khoảng gấp đôi giá trị nước tinh khiết; và ở 310 nm hấp thụ toàn phần có thể thấp tới 0,045 m⁻¹, bằng một nửa giá trị thường được chấp nhận cho nước tinh khiết. '
      'Hấp thụ của hạt khoảng 15 % tổng ở 305–420 nm, và tán xạ ngược ở UV hoàn toàn bị chi phối bởi phân tử nước.\n\n'
      'Thông điệp: hấp thụ của nước tinh khiết ở UV và vùng lam vẫn được sửa bằng các phép đo ở vùng nước trong nhất.', v=3,
      ex=[E('The abstract says that a_tot at 310 nm may be as low as 0.045 m⁻¹, half the generally accepted pure-water value. What value was accepted before?',
            'Phần tóm tắt nói a_tot ở 310 nm có thể thấp tới 0,045 m⁻¹, bằng một nửa giá trị nước tinh khiết thường được chấp nhận. Giá trị được chấp nhận trước đó là bao nhiêu?',
            r'0.045\times2=0.090\ \text{m}^{-1}',
            'Half of the accepted value equals 0.045, so the accepted value is 0.090 m⁻¹.',
            'Một nửa giá trị được chấp nhận bằng 0,045, nên giá trị được chấp nhận là 0,090 m⁻¹.',
            chk='close(0.045*2, 0.090, 1e-9)'),
         E('The flat minimum of a_tot, 0.007 m⁻¹, is "about twice that of pure water" near 415 nm. What pure-water value does this imply, and is it consistent with slide 24?',
           'Cực tiểu phẳng của a_tot, 0,007 m⁻¹, “khoảng gấp đôi nước tinh khiết” gần 415 nm. Điều này hàm ý giá trị nước tinh khiết là bao nhiêu, và có nhất quán với slide 24 không?',
           r'a_w\approx\frac{0.007}{2}=0.0035\ \text{m}^{-1}',
           'Half of 0.007 is 0.0035 m⁻¹, of the same order as the 0.004–0.005 m⁻¹ read on slides 24 and 25 (both are read from figures, so the agreement is at the level of 20–30 %).',
           'Một nửa của 0,007 là 0,0035 m⁻¹, cùng bậc với 0,004–0,005 m⁻¹ đọc ở slide 24 và 25 (đều đọc từ hình nên sự phù hợp chỉ ở mức 20–30 %).',
           chk=['close(0.007/2, 0.0035, 1e-9)'])]),
    S(27, ('The clearest waters on Earth', 'Vùng nước trong nhất trên Trái Đất'),
      'A collage of illustrations for the previous slide: reflectance spectra R (irradiance reflectance, logarithmic axis from 10⁻⁴ to 0.1, 300 to 700 nm) measured at stations of the clear South Pacific gyre (labels STB7/8 and GYR4/5, chlorophyll about 0.02 mg m⁻³) and compared with Crater Lake (dotted); a CTD rosette photographed at the surface; a whale; and a SeaWiFS chlorophyll map thumbnail. '
      'The message is that the clearest waters on Earth have a reflectance reaching about 0.1 near 400 nm, and such spectra constrain the pure-water absorption in the UV. Exact numbers were not read from this slide.',
      'Một ảnh ghép minh họa cho slide trước: các phổ hệ số phản xạ R (phản xạ độ rọi, trục logarit từ 10⁻⁴ tới 0,1, 300 tới 700 nm) đo tại các trạm của hoàn lưu Nam Thái Bình Dương trong suốt (nhãn STB7/8 và GYR4/5, chlorophyll khoảng 0,02 mg m⁻³) và so với hồ Crater (nét chấm); một giàn CTD chụp ở mặt nước; một con cá voi; và ảnh thu nhỏ bản đồ chlorophyll SeaWiFS. '
      'Thông điệp là vùng nước trong nhất trên Trái Đất có hệ số phản xạ đạt khoảng 0,1 gần 400 nm, và các phổ như vậy ràng buộc hấp thụ của nước tinh khiết ở UV. Không đọc số chính xác từ slide này.', v=2,
      ex=[E('Why are the clear-gyre spectra used to constrain the absorption of pure water in the ultraviolet?',
            'Vì sao các phổ của hoàn lưu trong suốt được dùng để ràng buộc hấp thụ của nước tinh khiết ở tử ngoại?',
            ('In such waters the particles and dissolved matter contribute little (about 15 % of the absorption at 305–420 nm according to slide 26), so the measured reflectance is controlled mostly by water.',
             'Trong các vùng nước này hạt và chất hòa tan đóng góp ít (khoảng 15 % hấp thụ ở 305–420 nm theo slide 26), nên hệ số phản xạ đo được chủ yếu do nước quyết định.'),
            'Link to the percentage quoted on slide 26.', 'Liên hệ với tỉ lệ phần trăm nêu ở slide 26.', kind='concept')]),
]
