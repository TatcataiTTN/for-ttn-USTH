# -*- coding: utf-8 -*-
"""Walkthrough MO4: Marine Optics slides 46-58 (scattering by particles)."""
from walk_lib import S, E

LECTURE = dict(
    title=('Scattering by particles', 'Tán xạ bởi hạt'),
    intro=('Slides 46 to 58 cover scattering by particles: the volume scattering function of sea water and its strong forward peak, the patterns of Rayleigh and Mie scattering, the spectral dependence b_p(λ) and b_bp(λ) as power laws of wavelength, '
           'the effect of particle absorption on b_p, and the question of the contribution of phytoplankton to the backscattering, answered with cultures. The part closes with a summary of scattering for Case 1 and Case 2 waters. '
           'Plan: slides 46–48 in 15 minutes, slides 49–53 (core) in 30 minutes, slides 54–58 in 25 minutes.',
           'Các slide 46 đến 58 nói về tán xạ bởi hạt: hàm tán xạ thể tích của nước biển và đỉnh tiến mạnh của nó, các dạng tán xạ Rayleigh và Mie, sự phụ thuộc phổ b_p(λ) và b_bp(λ) dưới dạng luật lũy thừa của bước sóng, '
           'ảnh hưởng của hấp thụ của hạt lên b_p, và câu hỏi về đóng góp của thực vật phù du vào tán xạ ngược, được trả lời bằng các mẻ nuôi cấy. Phần kết thúc bằng tóm tắt tán xạ cho nước Case 1 và Case 2. '
           'Kế hoạch dạy: slide 46–48 trong 15 phút, slide 49–53 (trọng tâm) trong 30 phút, slide 54–58 trong 25 phút.'),
    books='Morel (1973); Snyder et al. (2008); Babin et al. (2003); Doxaran et al. (2009); Vaillancourt et al. (2004); Whitmire et al.; Dall’Olmo et al. (2009); Stramski et al. (2001)',
)

SLIDES = [
    S(46, ('Volume scattering function of sea water: pure water plus particles', 'Hàm tán xạ thể tích của nước biển: nước tinh khiết cộng hạt'),
      'The volume scattering function of sea water (pure water plus particles), after Morel (1973). Four points are made: for the particulate scattering it is impossible to distinguish, from an in-situ measurement, the contributions of the different types of particles; '
      'the scattering by particles is strongly forward, mainly because of diffraction, so it is very sensitive to size; the shapes are similar, but there are notable differences in the backward direction (above 90 degrees); and there are still very few in-situ measurements, although this is starting to change.',
      'Hàm tán xạ thể tích của nước biển (nước tinh khiết cộng hạt), theo Morel (1973). Bốn điểm được nêu: với tán xạ của hạt, không thể phân biệt, từ phép đo tại chỗ, đóng góp của các loại hạt khác nhau; '
      'tán xạ của hạt rất thiên về phía trước, chủ yếu do nhiễu xạ, nên rất nhạy với kích thước; các hình dạng giống nhau, nhưng có khác biệt đáng kể ở hướng sau (trên 90 độ); và vẫn còn rất ít phép đo tại chỗ, dù điều này đang bắt đầu thay đổi.', v=2,
      ex=[E('Why is the forward scattering very sensitive to the size of the particles?',
            'Vì sao tán xạ tiến rất nhạy với kích thước của hạt?',
            ('Because it is mainly due to diffraction, and the diffraction lobe gets narrower and stronger as the particle gets larger compared with the wavelength.',
             'Vì nó chủ yếu do nhiễu xạ, và thùy nhiễu xạ càng hẹp và mạnh khi hạt càng lớn so với bước sóng.'),
            'Second bullet of the slide.', 'Gạch đầu dòng thứ hai của slide.', kind='concept')]),
    S(47, ('Rayleigh scattering and Mie scattering', 'Tán xạ Rayleigh và tán xạ Mie'),
      'A cartoon on a dark background shows three angular patterns for a plane wave arriving from the left: Rayleigh scattering, nearly symmetric between forward and backward; Mie scattering by a small particle, with a forward lobe larger than the backward one; and Mie scattering by a large particle, with a very strong and narrow forward lobe and few arrows backwards.\n\n'
      'Message: the larger the particle compared with the wavelength, the more forward-peaked the volume scattering function.',
      'Một hình hoạt họa trên nền tối cho ba dạng góc của một sóng phẳng đến từ bên trái: tán xạ Rayleigh, gần đối xứng giữa phía trước và phía sau; tán xạ Mie của một hạt nhỏ, với thùy trước lớn hơn thùy sau; và tán xạ Mie của một hạt lớn, với thùy trước rất mạnh và hẹp và ít mũi tên ra phía sau.\n\n'
      'Thông điệp: hạt càng lớn so với bước sóng thì hàm tán xạ thể tích càng nhọn về phía trước.', v=3,
      ex=[E('Compute the size parameter\n\n' r'$$x=\frac{2\pi\,r\,n_w}{\lambda_0}$$' '\n\n' 'for particles of radius 0.05 µm, 0.5 µm and 5 µm at a wavelength λ₀ of 550 nm in sea water (refractive index n_w of 1.34), and say which pattern of the slide each is close to. (The size parameter is standard Mie theory, not written on the slide.)',
            'Tính tham số kích thước\n\n' r'$$x=\frac{2\pi\,r\,n_w}{\lambda_0}$$' '\n\n' 'cho các hạt bán kính 0,05 µm, 0,5 µm và 5 µm ở bước sóng λ₀ bằng 550 nm trong nước biển (chiết suất n_w bằng 1,34), và nói mỗi hạt gần với dạng nào của slide. (Tham số kích thước là lý thuyết Mie chuẩn, không ghi trên slide.)',
            r'x=\frac{2\pi r\,n_w}{\lambda_0}\approx0.77,\ \ 7.6,\ \ 76',
            'With the wavelength expressed as 0.55 µm, the three radii give:\n\n' r'$$\begin{aligned}x&=\frac{2\pi\times0.05\times1.34}{0.55}=0.765\\ x&=\frac{2\pi\times0.5\times1.34}{0.55}=7.65\\ x&=\frac{2\pi\times5\times1.34}{0.55}=76.5\end{aligned}$$' '\n\n' 'The first is small: close to Rayleigh, nearly symmetric. The second is intermediate, with a clear forward lobe. The third is large, with a very narrow and strong forward lobe, geometric optics. The classes are qualitative and the limits are not on the slide.',
            'Với bước sóng biểu thị là 0,55 µm, ba bán kính cho:\n\n' r'$$\begin{aligned}x&=\frac{2\pi\times0.05\times1.34}{0.55}=0.765\\ x&=\frac{2\pi\times0.5\times1.34}{0.55}=7.65\\ x&=\frac{2\pi\times5\times1.34}{0.55}=76.5\end{aligned}$$' '\n\n' 'Hạt thứ nhất nhỏ: gần Rayleigh, gần đối xứng. Hạt thứ hai trung bình, thùy trước rõ. Hạt thứ ba lớn, thùy trước rất hẹp và mạnh, quang hình học. Các lớp chỉ định tính và ranh giới không ghi trên slide.',
            chk=['close(2*pi*0.05*1.34/0.55, 0.765, 0.001)', 'close(2*pi*0.5*1.34/0.55, 7.65, 0.01)', 'close(2*pi*5*1.34/0.55, 76.5, 0.1)'])]),
    S(48, ('Measured versus Mie volume scattering function of particles', 'Hàm tán xạ thể tích đo được so với Mie của hạt'),
      'Left, Figure 1: a comparison of the measured volume scattering function (circles) with Mie theory (line) for monodispersed 3 µm spheres at 490 nm. Log β_p in m⁻¹ sr⁻¹ falls from about +1.3 at 0 degrees to a minimum of about −2.8 near 90–100 degrees, with a small rise to about −1.6 near 170 degrees and oscillations that the data reproduce. '
      'Top right: β_p(θ, λ) measured at 443, 490 and 555 nm on a log axis from 10⁻³ to 10²: nearly the same curve for the three wavelengths, with four to five orders of magnitude between 0 degrees and the minimum. '
      'Bottom right: the spectral ratio of the phase function at 140 degrees (443/555) falls linearly with a_NAP/a_ph(400) (between 2 and 7):\n\n' r'$$R=-0.060\,\frac{a_\mathrm{NAP}}{a_\mathrm{ph}(400)}+0.99,\qquad r^{2}=0.72$$' '\n\n' 'All values are read from the graphs.',
      'Trái, Hình 1: so sánh hàm tán xạ thể tích đo được (vòng tròn) với lý thuyết Mie (đường) cho các quả cầu đơn phân tán 3 µm ở 490 nm. Log β_p đơn vị m⁻¹ sr⁻¹ giảm từ khoảng +1,3 ở 0 độ xuống cực tiểu khoảng −2,8 gần 90–100 độ, với một chỗ tăng nhẹ tới khoảng −1,6 gần 170 độ và các dao động mà dữ liệu tái hiện được. '
      'Trên phải: β_p(θ, λ) đo ở 443, 490 và 555 nm trên trục log từ 10⁻³ tới 10²: gần như cùng một đường cho ba bước sóng, với bốn đến năm bậc độ lớn giữa 0 độ và cực tiểu. '
      'Dưới phải: tỉ số phổ của hàm pha ở 140 độ (443/555) giảm tuyến tính theo a_NAP/a_ph(400) (giữa 2 và 7):\n\n' r'$$R=-0.060\,\frac{a_\mathrm{NAP}}{a_\mathrm{ph}(400)}+0.99,\qquad r^{2}=0.72$$' '\n\n' 'Mọi giá trị đọc từ đồ thị.', v=3,
      eq=['phase_ratio'],
      ex=[E('From the values read in the left panel (log β_p about +1.3 at 0° and −2.8 at the minimum), how many times larger is the forward value than the minimum?',
            'Từ các giá trị đọc ở ô trái (log β_p khoảng +1,3 ở 0° và −2,8 ở cực tiểu), giá trị phía trước lớn hơn cực tiểu bao nhiêu lần?',
            r'10^{1.3-(-2.8)}=10^{4.1}\approx1.3\times10^{4}',
            'The difference of the logarithms is 4.1, so the ratio is\n\n' r'$$10^{4.1}=12\,600$$' '\n\n' 'This is more than four orders of magnitude, in agreement with the "four to five" of the right panel and in contrast with the factor 1.83 of pure water (slide 22).',
            'Hiệu các logarit là 4,1 nên tỉ số là\n\n' r'$$10^{4.1}=12\,600$$' '\n\n' 'Đó là hơn bốn bậc độ lớn, phù hợp với “bốn đến năm” ở ô phải và trái ngược với hệ số 1,83 của nước tinh khiết (slide 22).',
            chk=['close(10**4.1, 12589, 5)']),
         E('Compute the size parameter of the 3 µm spheres (diameter) at 490 nm in water (refractive index n_w of 1.34) and say why oscillations appear in the VSF.',
           'Tính tham số kích thước của các quả cầu 3 µm (đường kính) ở 490 nm trong nước (chiết suất n_w bằng 1,34) và nói vì sao có dao động trong VSF.',
           r'x=\frac{2\pi\,(1.5\,\mu\mathrm{m})\times1.34}{0.49\,\mu\mathrm{m}}=25.8',
           'The radius is half the diameter, so the size parameter is\n\n' r'$$x=\frac{2\pi\times1.5\times1.34}{0.49}=25.8$$' '\n\n' 'For identical spheres of this size the interference between rays gives ripples in the angular pattern, which the monodispersed sample reproduces. In a real mixture of sizes the ripples are averaged out.',
           'Bán kính bằng một nửa đường kính, nên tham số kích thước là\n\n' r'$$x=\frac{2\pi\times1.5\times1.34}{0.49}=25.8$$' '\n\n' 'Với các quả cầu giống hệt nhau cỡ này, giao thoa giữa các tia tạo gợn trong dạng góc, mà mẫu đơn phân tán tái hiện được. Trong hỗn hợp thực gồm nhiều kích thước các gợn bị trung bình hóa.',
           chk=['close(2*pi*1.5*1.34/0.49, 25.8, 0.1)']),
         E('With the fit of the slide,\n\n' r'$$R=-0.060\,\frac{a_\mathrm{NAP}}{a_\mathrm{ph}(400)}+0.99$$' '\n\n' 'find the ratio of the phase functions 443/555 at 140° when a_NAP/a_ph(400) is 4.',
           'Với phép khớp của slide,\n\n' r'$$R=-0.060\,\frac{a_\mathrm{NAP}}{a_\mathrm{ph}(400)}+0.99$$' '\n\n' 'tìm tỉ số các hàm pha 443/555 ở 140° khi a_NAP/a_ph(400) bằng 4.',
           r'R=-0.060\times4+0.99=0.75',
           r'$$R=0.99-0.24=0.75$$' '\n\n' 'The larger the absorption by non-algal particles, the lower the blue-to-green ratio of the scattering (the fit is valid in the range 2 to 7 of the data, with r² of 0.72).',
           r'$$R=0.99-0.24=0.75$$' '\n\n' 'Hấp thụ của hạt không phải tảo càng lớn thì tỉ số lam trên lục của tán xạ càng thấp (phép khớp chỉ đúng trong khoảng 2 tới 7 của dữ liệu, với r² bằng 0,72).',
           chk=['close(-0.060*4+0.99, 0.75, 1e-9)'])]),
    S(49, ('Spectral dependence of particle scattering: b_p ∝ λ^n', 'Sự phụ thuộc phổ của tán xạ hạt: b_p ∝ λ^n'),
      'The particulate scattering coefficient is written as a power law:\n\n' r'$$b_p(\lambda)=b_p(550)\left(\frac{\lambda}{550}\right)^{n}$$' '\n\n' 'The slide states that n varies between 0 and −3 in the ocean with a mean value around −1, and lists many references (Sathyendranath 1989 to Loisel 2006). '
      'It adds two remarks: in the absence of absorption this spectral dependence is related to size (see later, slide 68), and absorption can affect the spectral shape of the scattering coefficients (slide 53).',
      'Hệ số tán xạ của hạt được viết dưới dạng luật lũy thừa:\n\n' r'$$b_p(\lambda)=b_p(550)\left(\frac{\lambda}{550}\right)^{n}$$' '\n\n' 'Slide nêu rằng n biến thiên giữa 0 và −3 trong đại dương với giá trị trung bình khoảng −1, và liệt kê nhiều tài liệu (Sathyendranath 1989 tới Loisel 2006). '
      'Slide thêm hai nhận xét: khi không có hấp thụ thì sự phụ thuộc phổ này liên quan tới kích thước (xem sau, slide 68), và hấp thụ có thể ảnh hưởng tới hình dạng phổ của các hệ số tán xạ (slide 53).', v=3,
      why=('The exponent n is the one number that describes the colour of the particle scattering; every bio-optical model uses it.',
           'Số mũ n là một con số mô tả “màu” của tán xạ hạt; mọi mô hình quang sinh học đều dùng nó.'),
      eq=['bp_power'],
      ex=[E('Take b_p(550) of 0.30 m⁻¹. Compute b_p(440) for n equal to 0, −1 and −3.',
            'Lấy b_p(550) bằng 0,30 m⁻¹. Tính b_p(440) cho n bằng 0, −1 và −3.',
            r'\begin{aligned}n=0&:\ b_p(440)=0.30\,\mathrm{m^{-1}}\\ n=-1&:\ b_p(440)=0.375\,\mathrm{m^{-1}}\\ n=-3&:\ b_p(440)=0.586\,\mathrm{m^{-1}}\end{aligned}',
            'The wavelength ratio gives the factor for each exponent; the results are in m⁻¹:\n\n' r'$$\begin{aligned}\frac{440}{550}&=0.8\\ n=0:\quad 0.8^{0}&=1,\quad b_p(440)=0.30\times1=0.30\\ n=-1:\quad 0.8^{-1}&=\frac{1}{0.8}=1.25,\quad b_p(440)=0.30\times1.25=0.375\\ n=-3:\quad 0.8^{-3}&=\frac{1}{0.512}=1.953,\quad b_p(440)=0.30\times1.953=0.586\end{aligned}$$' '\n\n' 'Larger negative n means a much bluer scattering.',
            'Tỉ số bước sóng cho thừa số ứng với từng số mũ; kết quả tính bằng m⁻¹:\n\n' r'$$\begin{aligned}\frac{440}{550}&=0.8\\ n=0:\quad 0.8^{0}&=1,\quad b_p(440)=0.30\times1=0.30\\ n=-1:\quad 0.8^{-1}&=\frac{1}{0.8}=1.25,\quad b_p(440)=0.30\times1.25=0.375\\ n=-3:\quad 0.8^{-3}&=\frac{1}{0.512}=1.953,\quad b_p(440)=0.30\times1.953=0.586\end{aligned}$$' '\n\n' 'n âm lớn hơn nghĩa là tán xạ “xanh” hơn nhiều.',
            chk=['close(0.30*(440/550)**0, 0.30, 1e-9)', 'close(0.30*(440/550)**-1, 0.375, 1e-9)', 'close(0.30*(440/550)**-3, 0.586, 0.001)']),
         E('Two measurements give b_p(440) of 0.42 m⁻¹ and b_p(670) of 0.30 m⁻¹. Find the exponent n.',
           'Hai phép đo cho b_p(440) bằng 0,42 m⁻¹ và b_p(670) bằng 0,30 m⁻¹. Tìm số mũ n.',
           r'n=\frac{\ln\frac{0.30}{0.42}}{\ln\frac{670}{440}}=-0.80',
           'The exponent follows from the two values:\n\n' r'$$n=\frac{\ln\frac{b_2}{b_1}}{\ln\frac{\lambda_2}{\lambda_1}}=\frac{\ln0.7143}{\ln1.5227}=\frac{-0.3365}{0.4205}=-0.80$$' '\n\n' 'This is within the −3 to 0 range of the slide and near its mean of −1.',
           'Số mũ suy ra từ hai giá trị:\n\n' r'$$n=\frac{\ln\frac{b_2}{b_1}}{\ln\frac{\lambda_2}{\lambda_1}}=\frac{\ln0.7143}{\ln1.5227}=\frac{-0.3365}{0.4205}=-0.80$$' '\n\n' 'Giá trị này nằm trong khoảng −3 tới 0 của slide và gần giá trị trung bình −1.',
           chk=['close(log(0.30/0.42)/log(670/440), -0.80, 0.005)'])]),
    S(50, ('Babin et al. (2003): measured spectral dependence of b_p', 'Babin và cs. (2003): sự phụ thuộc phổ đo được của b_p'),
      'Panel a shows b_p(λ) divided by its spectral mean for several stations between 400 and 750 nm: the curves lie between about 0.85 and 1.1 and mostly decrease with wavelength, but weakly. '
      'Panel b compares averages from Barnard (1998), Gould (1999) and this study (open circles) with the red curve of exponent −1, which is steeper (from about 1.35 to 0.78). Values are read from the graphs.\n\n'
      'Message: the measured spectral dependence is weaker than an exponent of −1, closer to flat.',
      'Ô a cho b_p(λ) chia cho trung bình phổ của nó ở nhiều trạm giữa 400 và 750 nm: các đường nằm giữa khoảng 0,85 và 1,1 và phần lớn giảm theo bước sóng, nhưng yếu. '
      'Ô b so các trung bình của Barnard (1998), Gould (1999) và nghiên cứu này (vòng tròn rỗng) với đường đỏ có số mũ −1, dốc hơn (từ khoảng 1,35 xuống 0,78). Các giá trị đọc từ đồ thị.\n\n'
      'Thông điệp: sự phụ thuộc phổ đo được yếu hơn số mũ −1, gần với phẳng.', v=3,
      ex=[E('Compare the blue-to-red ratio of b_p between 440 and 700 nm for an exponent n of −1 with the ratio read from a measured curve falling from about 1.1 to 0.85.',
            'So tỉ số lam trên đỏ của b_p giữa 440 và 700 nm với số mũ n bằng −1 và tỉ số đọc từ một đường đo được giảm từ khoảng 1,1 xuống 0,85.',
            r'\left(\frac{440}{700}\right)^{-1}=1.59,\qquad \frac{1.1}{0.85}=1.29',
            'For an exponent of −1 the ratio is\n\n' r'$$\frac{700}{440}=1.59$$' '\n\n' 'For the measured curves it is about\n\n' r'$$\frac{1.1}{0.85}=1.29$$' '\n\n' 'which corresponds to a spectral exponent of about\n\n' r'$$n=-\frac{\ln1.29}{\ln\frac{700}{440}}=-0.55$$' '\n\n' 'The measured dependence is weaker than an exponent of −1, as the slide states (values read from a graph).',
            'Với số mũ −1 tỉ số là\n\n' r'$$\frac{700}{440}=1.59$$' '\n\n' 'Với đường đo được tỉ số khoảng\n\n' r'$$\frac{1.1}{0.85}=1.29$$' '\n\n' 'tức số mũ phổ khoảng\n\n' r'$$n=-\frac{\ln1.29}{\ln\frac{700}{440}}=-0.55$$' '\n\n' 'Sự phụ thuộc đo được yếu hơn số mũ −1, như slide nêu (giá trị đọc từ đồ thị).',
            chk=['close(700/440, 1.59, 0.01)', 'close(1.1/0.85, 1.29, 0.01)', 'close(-log(1.1/0.85)/log(700/440), -0.555, 0.01)'])]),
    S(51, ('Snyder et al. (2008): exponents of b_p and b_bp', 'Snyder và cs. (2008): số mũ của b_p và b_bp'),
      'The form is\n\n' r'$$f(\lambda)=f_{550}\left(\frac{\lambda}{550}\right)^{\gamma}$$' '\n\n' 'Left: the power-law exponent of b_p against b_p(550) (0.01 to 100 m⁻¹): the points scatter between −1 and +1 and are centred on about −0.3, for several data sets (Monterey Bay 2003, R/V Pelican 2002, R/V Ocean Colour 2002, LEO-15). '
      'Right: the exponent of b_bp against b_bp(550) (0.001 to 1 m⁻¹): clusters around −1, with a range from −2 to 0. Values are read from the graphs.\n\n'
      'Message: the backscattering is spectrally steeper than the total scattering, with a typical exponent near −1.',
      'Dạng là\n\n' r'$$f(\lambda)=f_{550}\left(\frac{\lambda}{550}\right)^{\gamma}$$' '\n\n' 'Trái: số mũ luật lũy thừa của b_p theo b_p(550) (0,01 tới 100 m⁻¹): các điểm phân tán giữa −1 và +1 và tập trung quanh khoảng −0,3, với nhiều bộ dữ liệu (vịnh Monterey 2003, R/V Pelican 2002, R/V Ocean Colour 2002, LEO-15). '
      'Phải: số mũ của b_bp theo b_bp(550) (0,001 tới 1 m⁻¹): tập trung quanh −1, trong khoảng từ −2 tới 0. Các giá trị đọc từ đồ thị.\n\n'
      'Thông điệp: tán xạ ngược dốc về phổ hơn tán xạ toàn phần, với số mũ điển hình gần −1.', v=3,
      ex=[E('Using the typical exponents read on the slide (−0.3 for b_p and −1 for b_bp), compute the change from 550 to 440 nm of b_p, b_bp and of the backscattering ratio b_bp/b_p.',
            'Dùng các số mũ điển hình đọc trên slide (−0,3 cho b_p và −1 cho b_bp), tính sự thay đổi từ 550 tới 440 nm của b_p, b_bp và của tỉ số tán xạ ngược b_bp/b_p.',
            r'\left(\frac{440}{550}\right)^{-0.3}=1.069,\quad \left(\frac{440}{550}\right)^{-1}=1.25,\quad \frac{1.25}{1.069}=1.17',
            'The wavelength ratio and the two factors give:\n\n' r'$$\begin{aligned}\frac{440}{550}&=0.8\\ (0.8)^{-0.3}&=1.069\\ (0.8)^{-1}&=1.25\\ \frac{1.25}{1.069}&=1.17\end{aligned}$$' '\n\n' 'The ratio b_bp/b_p therefore rises by 17 % from 550 to 440 nm. The backscattering ratio is not spectrally flat, a point that matters for the IOP–AOP inversion.',
            'Tỉ số bước sóng và hai thừa số cho:\n\n' r'$$\begin{aligned}\frac{440}{550}&=0.8\\ (0.8)^{-0.3}&=1.069\\ (0.8)^{-1}&=1.25\\ \frac{1.25}{1.069}&=1.17\end{aligned}$$' '\n\n' 'Vậy tỉ số b_bp/b_p tăng 17 % từ 550 tới 440 nm. Tỉ số tán xạ ngược không phẳng về phổ, một điểm quan trọng cho phép nghịch đảo IOP–AOP.',
            chk=['close(0.8**-0.3, 1.069, 0.001)', 'close(0.8**-1, 1.25, 1e-9)', 'close(0.8**-1/0.8**-0.3, 1.169, 0.001)'])]),
    S(52, ('How good is the power law?', 'Luật lũy thừa tốt đến đâu?'),
      'Snyder et al. (2008), continued: the fractional difference between the observed spectra and the power-law fit,\n\n' r'$$\frac{f_\mathrm{obs}-f_\mathrm{pred}}{f_\mathrm{pred}}$$' '\n\n' 'is shown for b_p (left) and for b_bp (right). For b_p the differences lie between about −0.2 and +0.2, mostly within ±0.1; for b_bp they are near zero with a few outliers up to 0.6. Values are read from the graphs.\n\n'
      'Message: a power law describes the spectra of b_p and b_bp well to first order.',
      'Snyder và cs. (2008), tiếp theo: hiệu số tương đối giữa các phổ quan trắc và phép khớp luật lũy thừa,\n\n' r'$$\frac{f_\mathrm{obs}-f_\mathrm{pred}}{f_\mathrm{pred}}$$' '\n\n' 'được vẽ cho b_p (trái) và b_bp (phải). Với b_p các hiệu số nằm giữa khoảng −0,2 và +0,2, phần lớn trong ±0,1; với b_bp chúng gần bằng không với vài điểm ngoại lệ tới 0,6. Các giá trị đọc từ đồ thị.\n\n'
      'Thông điệp: luật lũy thừa mô tả tốt các phổ b_p và b_bp ở bậc một.', v=2,
      ex=[E('The power law predicts b_bp(440) of 0.0040 m⁻¹. A fractional difference of +0.08 is observed. What is the observed value, and is it inside the ±0.1 band?',
            'Luật lũy thừa dự đoán b_bp(440) bằng 0,0040 m⁻¹. Quan sát được hiệu số tương đối +0,08. Giá trị quan sát là bao nhiêu và có nằm trong dải ±0,1 không?',
            r'f_\mathrm{obs}=f_\mathrm{pred}(1+0.08)=0.0040\times1.08=0.00432\,\mathrm{m^{-1}}',
            'The definition gives\n\n' r'$$f_\mathrm{obs}=f_\mathrm{pred}\times(1+\text{difference})=0.00432\,\mathrm{m^{-1}}$$' '\n\n' 'and 0.08 is inside ±0.1.',
            'Định nghĩa cho\n\n' r'$$f_\mathrm{obs}=f_\mathrm{pred}\times(1+\text{difference})=0.00432\,\mathrm{m^{-1}}$$' '\n\n' 'và 0,08 nằm trong ±0,1.',
            chk=['close(0.0040*1.08, 0.00432, 1e-9)'])]),
    S(53, ('Effect of particle absorption on the scattering spectrum', 'Ảnh hưởng của hấp thụ của hạt lên phổ tán xạ'),
      'Doxaran et al. (2009). The graph has b_p (m⁻¹, left axis, from 4.95 to 6.55) and a_p (m⁻¹, right axis, from 0 to 2) between 400 and 900 nm. The dotted line is b_pna, the scattering extrapolated from the near infrared (715–870 nm) with a power law; the measured b_p lies lower at the blue end by Δb_p, and the measured a_p decreases with wavelength. '
      'The text says that particulate absorption systematically leads to b_p values 5 to 30 % lower than values predicted with a power-law function fitted in the near infrared and extrapolated to 440 nm. The correction procedure is\n\n' r'$$\frac{\Delta b_p}{a_p}=1-\tanh\!\left(0.5\,\gamma^{2}\right)$$' '\n\n' 'The slide does not define γ, which we take as the spectral exponent of the power law (our reading).',
      'Doxaran và cs. (2009). Đồ thị có b_p (m⁻¹, trục trái, từ 4,95 tới 6,55) và a_p (m⁻¹, trục phải, từ 0 tới 2) giữa 400 và 900 nm. Đường chấm là b_pna, tán xạ ngoại suy từ cận hồng ngoại (715–870 nm) bằng luật lũy thừa; b_p đo được thấp hơn ở đầu lam một lượng Δb_p, và a_p đo được giảm theo bước sóng. '
      'Văn bản nói rằng hấp thụ của hạt luôn làm b_p thấp hơn 5 tới 30 % so với giá trị dự đoán bằng hàm lũy thừa khớp ở cận hồng ngoại và ngoại suy tới 440 nm. Quy trình hiệu chỉnh là\n\n' r'$$\frac{\Delta b_p}{a_p}=1-\tanh\!\left(0.5\,\gamma^{2}\right)$$' '\n\n' 'Slide không định nghĩa γ, ta hiểu là số mũ phổ của luật lũy thừa (cách đọc của chúng ta).', v=3,
      eq=['bp_abs'],
      ex=[E('Evaluate the factor\n\n' r'$$1-\tanh\!\left(0.5\,\gamma^{2}\right)$$' '\n\n' 'for γ equal to 0.5, 1 and 2, and find Δb_p for a_p(440) of 1.0 m⁻¹ with γ equal to 1.',
            'Tính thừa số\n\n' r'$$1-\tanh\!\left(0.5\,\gamma^{2}\right)$$' '\n\n' 'cho γ bằng 0,5; 1 và 2, và tìm Δb_p với a_p(440) bằng 1,0 m⁻¹ và γ bằng 1.',
            r'\begin{aligned}1-\tanh\!\left(0.5\,\gamma^{2}\right)&=0.876,\ \ 0.538,\ \ 0.036\\ \Delta b_p&=0.538\times1.0=0.54\,\mathrm{m^{-1}}\end{aligned}',
            'The hyperbolic tangents are\n\n' r'$$\begin{aligned}\tanh(0.125)&=0.1244\\ \tanh(0.5)&=0.4621\\ \tanh(2)&=0.9640\end{aligned}$$' '\n\n' 'so the factor is 0.876, 0.538 and 0.036. For γ equal to 1 and a_p of 1.0 m⁻¹,\n\n' r'$$\Delta b_p=0.538\times1.0=0.538\,\mathrm{m^{-1}}$$' '\n\n' '(the sizes are for practice; the relative 5–30 % of the text depends on the values of b_p itself).',
            'Các tang hyperbolic là\n\n' r'$$\begin{aligned}\tanh(0.125)&=0.1244\\ \tanh(0.5)&=0.4621\\ \tanh(2)&=0.9640\end{aligned}$$' '\n\n' 'nên thừa số là 0,876; 0,538 và 0,036. Với γ bằng 1 và a_p bằng 1,0 m⁻¹,\n\n' r'$$\Delta b_p=0.538\times1.0=0.538\,\mathrm{m^{-1}}$$' '\n\n' '(các độ lớn chỉ để luyện tập; tỉ lệ 5–30 % trong văn bản phụ thuộc vào giá trị của chính b_p).',
            chk=['close(1-tanh(0.5*0.5**2), 0.876, 0.001)', 'close(1-tanh(0.5*1**2), 0.538, 0.001)', 'close(1-tanh(0.5*2**2), 0.036, 0.001)']),
         E('Explain in words why absorption lowers the measured scattering at 440 nm.',
           'Giải thích bằng lời vì sao hấp thụ làm thấp tán xạ đo được ở 440 nm.',
           ('Measured scattering is obtained from the attenuation minus the absorption, and it is also affected by the absorption inside the particles, which reduces the light scattered in the blue where particles absorb more; the slide reports a reduction of 5 to 30 % with respect to a power-law extrapolation from the near infrared.',
            'Tán xạ đo được thu từ suy giảm trừ hấp thụ, và còn chịu ảnh hưởng của hấp thụ bên trong hạt, làm giảm ánh sáng tán xạ ở vùng lam nơi hạt hấp thụ nhiều hơn; slide báo cáo mức giảm 5 tới 30 % so với ngoại suy luật lũy thừa từ cận hồng ngoại.'),
           'Link with the measurement principle of slides 59–61.', 'Liên hệ với nguyên lý đo của slide 59–61.', kind='concept')]),
    S(54, ('Phytoplankton backscattering: the big question', 'Tán xạ ngược của thực vật phù du: câu hỏi lớn'),
      'The slide says that the data are very new because the appropriate sensors appeared only recently, and asks the big question: what is the contribution of phytoplankton to b_bp? '
      'Two papers are shown as the sources: Vaillancourt et al. (2004), "Light backscattering properties of marine phytoplankton: relationships to cell size, chemical composition and taxonomy" (Journal of Plankton Research 26), and a paper titled "Spectral backscattering properties of marine phytoplankton cultures" by Whitmire, Pegau, Karp-Boss, Boss and Cowles.',
      'Slide nói rằng dữ liệu rất mới vì các cảm biến phù hợp mới xuất hiện gần đây, và đặt câu hỏi lớn: thực vật phù du đóng góp bao nhiêu vào b_bp? '
      'Hai bài báo được hiển thị làm nguồn: Vaillancourt và cs. (2004), “Light backscattering properties of marine phytoplankton: relationships to cell size, chemical composition and taxonomy” (Journal of Plankton Research 26), và một bài có tựa “Spectral backscattering properties of marine phytoplankton cultures” của Whitmire, Pegau, Karp-Boss, Boss và Cowles.', v=2,
      ex=[E('What experimental approach do the two papers on the slide use to answer the question?',
            'Hai bài báo trên slide dùng cách tiếp cận thực nghiệm nào để trả lời câu hỏi?',
            ('They measure the backscattering of phytoplankton cultures of known species, cell size and composition (as the titles say), instead of natural mixtures.',
             'Chúng đo tán xạ ngược của các mẻ nuôi cấy thực vật phù du có loài, kích thước tế bào và thành phần đã biết (như tựa đề nói), thay vì các hỗn hợp tự nhiên.'),
            'Read the two titles.', 'Đọc hai tựa đề.', kind='concept')]),
    S(55, ('Phytoplankton cultures: species, sizes and backscattering (table 1)', 'Các mẻ nuôi cấy thực vật phù du: loài, kích thước và tán xạ ngược (bảng 1)'),
      'Table 1 of the culture study summarises the phytoplankton characteristics with optical data at 442 nm: the culture (for example Ceratium longipes, Chlorella sp., Coscinodiscus radiatus, Cryptomonas profunda, Thalassiosira species), the strain, the algal class, the shape, the equivalent spherical diameter (ESD in µm, from about 4 to 160) and the mass-specific backscattering b*_bp × 10³. '
      'The slide is a table of about fifteen cultures; we do not use the individual numbers.\n\n'
      'Message: cultures cover very different classes, shapes and sizes, which is what is needed to test the link between backscattering and the cell characteristics.',
      'Bảng 1 của nghiên cứu nuôi cấy tóm tắt các đặc điểm của thực vật phù du với số liệu quang ở 442 nm: mẻ nuôi cấy (ví dụ Ceratium longipes, Chlorella sp., Coscinodiscus radiatus, Cryptomonas profunda, các loài Thalassiosira), chủng, lớp tảo, hình dạng, đường kính cầu tương đương (ESD, µm, từ khoảng 4 tới 160) và tán xạ ngược riêng theo khối lượng b*_bp × 10³. '
      'Slide là một bảng khoảng mười lăm mẻ nuôi cấy; ta không dùng các số riêng lẻ.\n\n'
      'Thông điệp: các mẻ nuôi cấy bao phủ các lớp, hình dạng và kích thước rất khác nhau, đúng là điều cần để kiểm tra mối liên hệ giữa tán xạ ngược và đặc điểm tế bào.', v=1,
      ex=[E('Why does a study of the backscattering of cultures need cells of very different sizes and classes?',
            'Vì sao một nghiên cứu về tán xạ ngược của các mẻ nuôi cấy cần tế bào có kích thước và lớp rất khác nhau?',
            ('To separate the effect of size, shape, composition and taxonomy on the backscattering, which natural mixtures cannot do.',
             'Để tách tác dụng của kích thước, hình dạng, thành phần và phân loại lên tán xạ ngược, điều mà các hỗn hợp tự nhiên không làm được.'),
            'Think of the title of slide 54.', 'Nghĩ tới tựa đề ở slide 54.', kind='concept')]),
    S(56, ('Backscattering ratio and efficiency factors of the cultures (table 2)', 'Tỉ số tán xạ ngược và hệ số hiệu suất của các mẻ nuôi cấy (bảng 2)'),
      'The second part of the table gives, for each culture, the backscattering ratio b_bp/b_p, the backscattering cross-section σ_bb and the efficiency factors Q_a, Q_b, Q_c and Q_bb. The backscattering ratio goes from 0.0035 (Phaeodactylum tricornutum) to 0.0290 (a Coscinodiscus radiatus culture). '
      'Message: the ratio of the cultures spans almost one order of magnitude and is not determined by size alone.',
      'Phần thứ hai của bảng cho, với mỗi mẻ nuôi cấy, tỉ số tán xạ ngược b_bp/b_p, tiết diện tán xạ ngược σ_bb và các hệ số hiệu suất Q_a, Q_b, Q_c và Q_bb. Tỉ số tán xạ ngược đi từ 0,0035 (Phaeodactylum tricornutum) đến 0,0290 (một mẻ Coscinodiscus radiatus). '
      'Thông điệp: tỉ số của các mẻ nuôi cấy trải gần một bậc độ lớn và không chỉ do kích thước quyết định.', v=2,
      ex=[E('Compute the ratio of the largest to the smallest backscattering ratio in the table (0.0290 and 0.0035).',
            'Tính tỉ số giữa tỉ số tán xạ ngược lớn nhất và nhỏ nhất trong bảng (0,0290 và 0,0035).',
            r'\frac{0.0290}{0.0035}=8.3',
            'The ratio is 8.29, a factor of about 8: the backscattering ratio is far from constant between cultures.',
            'Tỉ số là 8,29, khoảng gấp 8 lần: tỉ số tán xạ ngược khác xa hằng số giữa các mẻ.',
            chk=['close(0.0290/0.0035, 8.286, 0.001)']),
         E('A culture has b_p of 0.50 m⁻¹ and a backscattering ratio b_bp/b_p of 0.0035. Find b_bp, and compare with a culture of the same b_p and ratio 0.0290.',
           'Một mẻ có b_p bằng 0,50 m⁻¹ và tỉ số tán xạ ngược b_bp/b_p bằng 0,0035. Tìm b_bp, và so với một mẻ cùng b_p và tỉ số 0,0290.',
           r'\begin{aligned}b_{bp}&=0.0035\times0.50=0.00175\,\mathrm{m^{-1}}\\ b_{bp}&=0.0290\times0.50=0.0145\,\mathrm{m^{-1}}\end{aligned}',
           'The backscattering is the product of the ratio and b_p:\n\n' r'$$\begin{aligned}0.0035\times0.50&=1.75\times10^{-3}\,\mathrm{m^{-1}}\\ 0.0290\times0.50&=1.45\times10^{-2}\,\mathrm{m^{-1}}\end{aligned}$$' '\n\n' 'For the same scattering, the second culture backscatters 8.3 times more, and an ocean colour signal would be 8 times higher for the same b_p.',
           'Tán xạ ngược là tích của tỉ số và b_p:\n\n' r'$$\begin{aligned}0.0035\times0.50&=1.75\times10^{-3}\,\mathrm{m^{-1}}\\ 0.0290\times0.50&=1.45\times10^{-2}\,\mathrm{m^{-1}}\end{aligned}$$' '\n\n' 'Với cùng tán xạ, mẻ thứ hai tán xạ ngược nhiều gấp 8,3 lần, và tín hiệu màu đại dương sẽ cao gấp 8 lần với cùng b_p.',
           chk=['close(0.0035*0.50, 0.00175, 1e-9)', 'close(0.0290*0.50, 0.0145, 1e-9)'])]),
    S(57, ('Contribution of phytoplankton to b_bp', 'Đóng góp của thực vật phù du vào b_bp'),
      'The contribution of phytoplankton to b_bp is much higher than expected using Mie theory (only a few percent). Based on fractionation experiments, particles larger than 3 µm contributed a median of 50 % of b_bp (Dall’Olmo et al., 2009). '
      'Figure 7 has four panels over 350 to 750 nm with logarithmic y axes: A the absorption cross-section per cell σ_a, B the scattering cross-section σ_b, C the backscattering cross-section σ_bb and D the backscattering ratio b_bp/b_p. Red lines are the cultures of the study, black lines are Stramski et al. (2001). '
      'In panels C and D the red values are 10 to 100 times above the black model values; the ratio b_bp/b_p of the cultures is near 10⁻² while the model gives 10⁻⁴ to 10⁻³ (read from the graph).',
      'Đóng góp của thực vật phù du vào b_bp cao hơn nhiều so với dự đoán bằng lý thuyết Mie (chỉ vài phần trăm). Dựa trên các thí nghiệm phân đoạn, các hạt lớn hơn 3 µm đóng góp trung vị 50 % của b_bp (Dall’Olmo và cs., 2009). '
      'Hình 7 có bốn ô trên 350 tới 750 nm với trục y logarit: A tiết diện hấp thụ trên mỗi tế bào σ_a, B tiết diện tán xạ σ_b, C tiết diện tán xạ ngược σ_bb và D tỉ số tán xạ ngược b_bp/b_p. Các đường đỏ là các mẻ nuôi cấy của nghiên cứu, đường đen là Stramski và cs. (2001). '
      'Ở ô C và D giá trị đỏ cao hơn 10 tới 100 lần giá trị mô hình đen; tỉ số b_bp/b_p của các mẻ gần 10⁻² trong khi mô hình cho 10⁻⁴ tới 10⁻³ (đọc từ đồ thị).', v=3,
      why=('It overturns the simple view that only small mineral or detrital particles backscatter; the result feeds the later discussion of b_bp/b_p (slides 71 and 84).',
           'Nó lật ngược quan niệm đơn giản rằng chỉ hạt khoáng hoặc mảnh vụn nhỏ mới tán xạ ngược; kết quả này nuôi dưỡng phần bàn về b_bp/b_p sau đó (slide 71 và 84).'),
      ex=[E('The total b_bp is 0.0020 m⁻¹. If the median 50 % of it comes from particles larger than 3 µm (Dall’Olmo et al.), what is their contribution?',
            'Tổng b_bp là 0,0020 m⁻¹. Nếu trung vị 50 % của nó đến từ các hạt lớn hơn 3 µm (Dall’Olmo và cs.), đóng góp của chúng là bao nhiêu?',
            r'0.50\times0.0020=0.0010\,\mathrm{m^{-1}}',
            'Half of 0.0020 is 0.0010 m⁻¹. The number 0.0020 is ours; the 50 % is the median of the slide, and individual samples vary.',
            'Một nửa của 0,0020 là 0,0010 m⁻¹. Số 0,0020 là của chúng ta; 50 % là trung vị của slide, các mẫu riêng lẻ thay đổi.',
            chk=['close(0.50*0.0020, 0.0010, 1e-12)']),
         E('Mie theory for such cells predicts a backscattering ratio of 10⁻³ while the cultures give about 10⁻². For b_p of 0.30 m⁻¹, what are the two predicted values of b_bp?',
           'Lý thuyết Mie cho các tế bào như vậy dự đoán tỉ số tán xạ ngược 10⁻³ trong khi các mẻ cho khoảng 10⁻². Với b_p bằng 0,30 m⁻¹, hai giá trị b_bp dự đoán là bao nhiêu?',
           r'\begin{aligned}10^{-3}\times0.30&=3\times10^{-4}\,\mathrm{m^{-1}}\\ 10^{-2}\times0.30&=3\times10^{-3}\,\mathrm{m^{-1}}\end{aligned}',
           'The difference is a factor 10, as read from the graph (the range 10⁻⁴ to 10⁻³ of the model gives a factor up to 100). If the model were used in an algorithm, it would underestimate the backscattering of phytoplankton-rich waters by a factor of 10 or more.',
           'Khác nhau một hệ số 10, như đọc từ đồ thị (khoảng 10⁻⁴ tới 10⁻³ của mô hình cho hệ số tới 100). Nếu dùng mô hình trong thuật toán, nó sẽ đánh giá thấp tán xạ ngược của vùng nước giàu thực vật phù du từ 10 lần trở lên.',
           chk=['close(1e-3*0.30, 3e-4, 1e-12)', 'close(1e-2*0.30, 3e-3, 1e-12)'])]),
    S(58, ('Summary for scattering: Case 1 and Case 2', 'Tóm tắt về tán xạ: Case 1 và Case 2'),
      'Two panels of the scattering coefficient b against wavelength from 400 to 700 nm. Case 1 (left, b from 0 to 0.30 m⁻¹): the total is about 0.18 at 400 nm and falls smoothly to about 0.08 at 700 nm, almost equal to the chlorophyll (particles) curve; water is about 0.005 and nearly invisible. '
      'Case 2 (right, b from 0 to 3.0 m⁻¹, ten times larger): the total is about 2.5 and flat up to 600 nm, then about 1.7 at 700 nm; minerals are about 1.2–1.6, the chlorophyll curve about 1.3 falling to 0.6 and water is near zero. Values are read from the graph.\n\n'
      'Message: scattering is dominated by particles in both cases; water contributes less than 5 %. Remember the different y scales.',
      'Hai ô của hệ số tán xạ b theo bước sóng từ 400 tới 700 nm. Case 1 (trái, b từ 0 tới 0,30 m⁻¹): tổng khoảng 0,18 ở 400 nm và giảm đều xuống khoảng 0,08 ở 700 nm, gần bằng đường chlorophyll (hạt); nước khoảng 0,005 và gần như không thấy. '
      'Case 2 (phải, b từ 0 tới 3,0 m⁻¹, lớn hơn mười lần): tổng khoảng 2,5 và phẳng tới 600 nm, rồi khoảng 1,7 ở 700 nm; khoáng khoảng 1,2–1,6, đường chlorophyll khoảng 1,3 giảm xuống 0,6 và nước gần bằng không. Các giá trị đọc từ đồ thị.\n\n'
      'Thông điệp: tán xạ bị hạt chi phối ở cả hai trường hợp; nước đóng góp dưới 5 %. Nhớ các thang y khác nhau.', v=3,
      ex=[E('In the Case 1 panel the total at 400 nm is about 0.18 m⁻¹ and water is about 0.0076 m⁻¹ (Morel formula of slide 24; the graph shows about 0.005–0.008). What is the share of water, and is the claim "less than 5 %" true?',
            'Ở ô Case 1 tổng ở 400 nm khoảng 0,18 m⁻¹ và nước khoảng 0,0076 m⁻¹ (công thức Morel của slide 24; đồ thị cho khoảng 0,005–0,008). Tỉ lệ của nước là bao nhiêu, và phát biểu “dưới 5 %” có đúng không?',
            r'\frac{0.0076}{0.18}=4.2\,\%',
            r'$$\frac{0.0076}{0.18}=0.042=4.2\,\%$$' '\n\n' 'This is just below 5 % (with 0.005 read from the graph it would be 2.8 %). At 700 nm the water share is larger in relative terms, because the particle scattering falls: the value 0.0007 for water over about 0.08 in total gives about 1 %, still small (values read from graphs).',
            r'$$\frac{0.0076}{0.18}=0.042=4.2\,\%$$' '\n\n' 'Đó là vừa dưới 5 % (với 0,005 đọc từ đồ thị thì là 2,8 %). Ở 700 nm tỉ lệ nước lớn hơn về tương đối vì tán xạ của hạt giảm: giá trị 0,0007 của nước trên khoảng 0,08 tổng cho khoảng 1 %, vẫn nhỏ (giá trị đọc từ đồ thị).',
            chk=['close(0.0076/0.18, 0.0422, 0.0002)']),
         E('The Case 2 total b is flat at about 2.5 m⁻¹ while the Case 1 total falls from 0.18 to 0.08. Compute the Case 1 decrease as an exponent n of the power law\n\n' r'$$b\propto\lambda^{n}$$' '\n\n' 'between 400 and 700 nm.',
           'Tổng b của Case 2 phẳng ở khoảng 2,5 m⁻¹ trong khi tổng của Case 1 giảm từ 0,18 xuống 0,08. Tính mức giảm của Case 1 dưới dạng số mũ n của luật lũy thừa\n\n' r'$$b\propto\lambda^{n}$$' '\n\n' 'giữa 400 và 700 nm.',
           r'n=\frac{\ln\frac{0.08}{0.18}}{\ln\frac{700}{400}}=-1.45',
           'The logarithms and the exponent are:\n\n' r'$$\begin{aligned}\ln\frac{0.08}{0.18}&=-0.811\\ \ln1.75&=0.5596\\ n&=\frac{-0.811}{0.5596}=-1.45\end{aligned}$$' '\n\n' 'Case 1 waters, dominated by small phytoplankton and detritus, scatter more in the blue; in Case 2 waters large mineral particles give a much flatter spectrum (the total reads about 2.5 to 1.7 over the same range, an exponent of about −0.7).',
           'Các logarit và số mũ là:\n\n' r'$$\begin{aligned}\ln\frac{0.08}{0.18}&=-0.811\\ \ln1.75&=0.5596\\ n&=\frac{-0.811}{0.5596}=-1.45\end{aligned}$$' '\n\n' 'Nước Case 1, do thực vật phù du nhỏ và mảnh vụn chi phối, tán xạ nhiều hơn ở vùng lam; ở nước Case 2 các hạt khoáng lớn cho phổ phẳng hơn nhiều (tổng đọc từ khoảng 2,5 xuống 1,7 trên cùng khoảng, số mũ khoảng −0,7).',
           chk=['close(log(0.08/0.18)/log(700/400), -1.449, 0.005)'])]),
]
