# -*- coding: utf-8 -*-
"""Walkthrough RS1: RS intro pages 1-10 (H. Loisel, 'Introduction to remote sensing')."""
from walk_lib import S, E

LECTURE = dict(
    title=('Physics of remote sensing', 'Vật lý của viễn thám'),
    intro=('This lecture covers the first ten pages of the remote-sensing lecture: which part of the spectrum answers which ocean question, the three angles of observation, '
           'the radiometric quantities (radiance, emittance, irradiance, reflectance), the radiative transfer equation, the three spectral processes, '
           'black-body radiation and the effect of the atmosphere. Plan: pages 1–2 in 5 minutes, pages 3–5 (the core, 25 minutes), pages 6–10 in 15 minutes.',
           'Bài này gồm mười trang đầu của bài giảng viễn thám: phần nào của phổ trả lời câu hỏi nào về đại dương, ba góc quan sát, '
           'các đại lượng bức xạ (độ chói, độ xuất xạ, độ rọi, hệ số phản xạ), phương trình truyền bức xạ, ba quá trình phổ, '
           'bức xạ vật đen và ảnh hưởng của khí quyển. Kế hoạch dạy: trang 1–2 trong 5 phút, trang 3–5 (trọng tâm, 25 phút), trang 6–10 trong 15 phút.'),
    books='Ocean Optics Web Book (Mobley et al.), chapters on radiometry; Sabins, Remote Sensing: Principles and Interpretation',
)

SLIDES = [
    S(1, ('Spectral ranges of the applications', 'Dải phổ của từng ứng dụng'),
      'Each remote-sensing question is asked in its own part of the electromagnetic spectrum. Ocean colour radiometry uses 400 to 865 nm, atmospheric applications 700 to 3500 nm, '
      'sea surface temperature the thermal infrared from 3.5 to 20 micrometres, and sea surface height microwaves: the Ku band at 13.6 GHz and the C band at 5.3 GHz.\n\n'
      'The rule behind the table: visible light and the near infrared give reflected sunlight, the thermal infrared gives the heat that the surface itself emits, and microwaves give a radar echo. '
      'The colour bar shows that the visible range is only a narrow slice, 400 to 700 nm.',
      'Mỗi câu hỏi của viễn thám được đặt ra ở một vùng riêng của phổ điện từ. Đo màu đại dương dùng 400 đến 865 nm, các ứng dụng khí quyển dùng 700 đến 3500 nm, '
      'nhiệt độ mặt biển dùng hồng ngoại nhiệt từ 3,5 đến 20 micrômét, còn độ cao mặt biển dùng vi sóng: băng Ku ở 13,6 GHz và băng C ở 5,3 GHz.\n\n'
      'Quy tắc đằng sau bảng này: ánh sáng khả kiến và cận hồng ngoại cho ta ánh sáng mặt trời phản xạ, hồng ngoại nhiệt cho ta nhiệt mà chính bề mặt phát ra, và vi sóng cho ta tiếng vọng của radar. '
      'Thanh màu cho thấy vùng khả kiến chỉ là một dải hẹp từ 400 đến 700 nm.', v=2,
      why=('It links each application to its spectral range and to what is measured there (reflected, emitted or echo).',
           'Nó nối mỗi ứng dụng với dải phổ và với đại lượng đo được ở đó: phản xạ, phát xạ hay tiếng vọng.'),
      ex=[E('Convert the two altimeter frequencies of the slide into wavelengths: the Ku band at 13.6 GHz and the C band at 5.3 GHz. Use the speed of light\n\n' r'$$c=2.998\times10^{8}\,\mathrm{m\,s^{-1}}$$',
            'Đổi hai tần số của máy đo cao trên slide sang bước sóng: băng Ku 13,6 GHz và băng C 5,3 GHz. Dùng tốc độ ánh sáng\n\n' r'$$c=2.998\times10^{8}\,\mathrm{m\,s^{-1}}$$',
            r'\begin{aligned}\lambda_{\mathrm{Ku}}&=\frac{c}{f}=2.20\,\mathrm{cm}\\ \lambda_{\mathrm{C}}&=5.66\,\mathrm{cm}\end{aligned}',
            'Wavelength is the speed of light divided by the frequency. For the Ku band:\n\n'
            r'$$\lambda_{\mathrm{Ku}}=\frac{2.998\times10^{8}}{13.6\times10^{9}}=0.0220\,\mathrm{m}$$' '\n\n'
            'For the C band:\n\n'
            r'$$\lambda_{\mathrm{C}}=\frac{2.998\times10^{8}}{5.3\times10^{9}}=0.0566\,\mathrm{m}$$' '\n\n'
            'Page 45 rounds them to 2 cm and 6 cm.',
            'Bước sóng bằng tốc độ ánh sáng chia cho tần số. Băng Ku:\n\n'
            r'$$\lambda_{\mathrm{Ku}}=\frac{2.998\times10^{8}}{13.6\times10^{9}}=0.0220\,\mathrm{m}$$' '\n\n'
            'Băng C:\n\n'
            r'$$\lambda_{\mathrm{C}}=\frac{2.998\times10^{8}}{5.3\times10^{9}}=0.0566\,\mathrm{m}$$' '\n\n'
            'Trang 45 làm tròn thành 2 cm và 6 cm.',
            chk=['close(C_LIGHT/13.6e9*100, 2.20, 0.005)', 'close(C_LIGHT/5.3e9*100, 5.66, 0.005)'])]),
    S(2, ('Geometry of observation', 'Hình học quan sát'),
      'Three angles fix the geometry of every observation. The source zenith angle is measured from the vertical to the Sun, from 0 to 90 degrees. '
      'The viewing zenith angle is measured from the vertical to the sensor direction, also from 0 to 90 degrees. The azimuth difference is the angle between the two vertical planes and runs all the way round, from 0 to 360 degrees.\n\n'
      'Nothing in the water changes, yet radiance changes with all three angles and with wavelength. This is why later pages talk about a bidirectional reflectance.',
      'Ba góc xác định hình học của mọi phép quan sát. Góc thiên đỉnh của nguồn đo từ phương thẳng đứng tới Mặt Trời, từ 0 đến 90 độ. '
      'Góc thiên đỉnh quan sát đo từ phương thẳng đứng tới hướng của cảm biến, cũng từ 0 đến 90 độ. Hiệu phương vị là góc giữa hai mặt phẳng thẳng đứng và chạy trọn vòng, từ 0 đến 360 độ.\n\n'
      'Nước không đổi, nhưng độ chói đổi theo cả ba góc và theo bước sóng. Vì vậy các trang sau nói đến hệ số phản xạ hai hướng.', v=3,
      ex=[E('Why do the two zenith angles stop at 90 degrees while the azimuth difference goes to 360 degrees?',
            'Vì sao hai góc thiên đỉnh chỉ tới 90 độ còn hiệu phương vị đi tới 360 độ?',
            ('A zenith angle above 90 degrees would point below the horizon, where the Sun is not visible and the sensor looks into the sea; the azimuth is a rotation around the vertical and can be any value.',
             'Góc thiên đỉnh lớn hơn 90 độ sẽ hướng xuống dưới đường chân trời, nơi không thấy Mặt Trời và cảm biến nhìn vào mặt biển; phương vị là phép quay quanh phương thẳng đứng nên nhận mọi giá trị.'),
            'Zenith angles are measured from the vertical in the upper half space, so 0 to 90 degrees covers everything above the horizon. The azimuth difference is a rotation about the vertical axis; a full turn is 360 degrees.',
            'Góc thiên đỉnh đo từ phương thẳng đứng trong nửa không gian phía trên nên 0 đến 90 độ phủ hết phần trên đường chân trời. Hiệu phương vị là phép quay quanh trục thẳng đứng; một vòng đầy là 360 độ.')]),
    S(3, ('Elements of radiometry', 'Các đại lượng bức xạ'),
      'Four quantities appear in almost every formula of the course. Radiance is power per unit area, per unit solid angle, in one direction, in watts per square metre per steradian. '
      'Emittance (radiant exitance) is the integral of radiance times the cosine of the angle over the half space, in watts per square metre. '
      'The downwelling irradiance Ed has the same form, but for light arriving from the Sun and sky. The remote-sensing reflectance is the ratio of the water-leaving radiance to the downwelling irradiance, in inverse steradians.\n\n'
      'The cosine is there because a beam at a slant spreads over a larger area, so the weight is the cosine of the angle. The last line of this page is cut off on the slide; the full definition is given on page 16 of the IOP–AOP slides.',
      'Bốn đại lượng có mặt trong hầu hết công thức của môn học. Độ chói là công suất trên một đơn vị diện tích, trên một đơn vị góc khối, theo một hướng, đơn vị oát trên mét vuông trên steradian. '
      'Độ xuất xạ (emittance, một số giáo trình gọi là độ phát xạ) là tích phân của độ chói nhân với cosin của góc trên nửa không gian, đơn vị oát trên mét vuông. '
      'Độ rọi hướng xuống Ed có cùng dạng nhưng cho ánh sáng tới từ Mặt Trời và bầu trời. Hệ số phản xạ viễn thám là tỉ số giữa độ chói rời mặt nước và độ rọi hướng xuống, đơn vị nghịch đảo steradian.\n\n'
      'Có cosin vì chùm xiên trải ra trên diện tích lớn hơn nên trọng số là cosin của góc. Dòng cuối của trang này bị cắt trên slide; định nghĩa đầy đủ nằm ở trang 16 của slide IOP–AOP.', v=3,
      why=('Radiance, irradiance and the reflectance are used in every later formula; mixing up their units is the most common error.',
           'Độ chói, độ rọi và hệ số phản xạ có mặt trong mọi công thức sau này; nhầm đơn vị của chúng là lỗi phổ biến nhất.'),
      eq=['rad_def', 'rrs_def'],
      ex=[E('A surface radiates with the same radiance\n\n' r'$$L=100\,\mathrm{W\,m^{-2}\,sr^{-1}}$$' '\n\n' 'in every direction of the upper half space. What is its emittance?',
            'Một bề mặt bức xạ với cùng độ chói\n\n' r'$$L=100\,\mathrm{W\,m^{-2}\,sr^{-1}}$$' '\n\n' 'theo mọi hướng của nửa không gian phía trên. Độ phát xạ của nó là bao nhiêu?',
            r'M=\pi L=314\,\mathrm{W\,m^{-2}}',
            'With L constant, the emittance is L times the integral of cos θ over the half space:\n\n'
            r'$$M=L\int_{2\pi}\cos\theta\,d\Omega=\pi L$$' '\n\n'
            'The integral equals π, so\n\n'
            r'$$M=\pi\times100=314.2\,\mathrm{W\,m^{-2}}$$',
            'Với L không đổi, độ phát xạ bằng L nhân tích phân của cos θ trên nửa không gian:\n\n'
            r'$$M=L\int_{2\pi}\cos\theta\,d\Omega=\pi L$$' '\n\n'
            'Tích phân này bằng π nên\n\n'
            r'$$M=\pi\times100=314.2\,\mathrm{W\,m^{-2}}$$',
            chk='close(pi*100, 314.2, 0.05)'),
         E('At one wavelength the downwelling irradiance just above the sea is 1.50 W m⁻² nm⁻¹ and the water-leaving radiance is 0.012 W m⁻² sr⁻¹ nm⁻¹. Find the remote-sensing reflectance.',
           'Ở một bước sóng, độ rọi hướng xuống ngay trên mặt biển là 1,50 W m⁻² nm⁻¹ và độ chói rời mặt nước là 0,012 W m⁻² sr⁻¹ nm⁻¹. Tính hệ số phản xạ viễn thám.',
           r'R_{rs}=\frac{L_w}{E_d}=0.0080\,\mathrm{sr^{-1}}',
           'Divide the two numbers:\n\n'
           r'$$R_{rs}=\frac{0.012}{1.50}=0.0080\,\mathrm{sr^{-1}}$$' '\n\n'
           'The unit is sr⁻¹ because the radiance carries one inverse steradian and the irradiance none.',
           'Chia hai số:\n\n'
           r'$$R_{rs}=\frac{0.012}{1.50}=0.0080\,\mathrm{sr^{-1}}$$' '\n\n'
           'Đơn vị là sr⁻¹ vì độ chói mang một nghịch đảo steradian còn độ rọi thì không.',
           chk='close(0.012/1.50, 0.0080, 1e-6)')]),
    S(4, ('The bidirectional reflectance distribution function', 'Hàm phân bố phản xạ hai hướng (BRDF)'),
      'The BRDF is the ratio of radiance to irradiance, and it describes how the same surface looks different from different directions. '
      'The polar diagrams show the upward radiance divided by the upward irradiance just under the surface, for a Sun overhead and a Sun at 60 degrees. '
      'With only two scattering events on average the pattern is irregular and depends strongly on the Sun; after 121 events it becomes smooth. The grey sector is the Snell cone: only light inside it can leave the water.\n\n'
      'Remember: one reflectance number is meaningless without the geometry that goes with it.',
      'BRDF là tỉ số giữa độ chói và độ rọi, và nó mô tả việc cùng một bề mặt trông khác nhau khi nhìn từ các hướng khác nhau. '
      'Các giản đồ cực cho thấy độ chói hướng lên chia cho độ rọi hướng lên ngay dưới mặt nước, với Mặt Trời ở thiên đỉnh và với Mặt Trời ở 60 độ. '
      'Khi trung bình chỉ có hai lần tán xạ, hình dạng không đều và phụ thuộc mạnh vào Mặt Trời; sau 121 lần nó trở nên trơn. Vùng xám là nón Snell: chỉ ánh sáng nằm trong nón mới thoát khỏi nước.\n\n'
      'Điều cần nhớ: một con số hệ số phản xạ không có nghĩa nếu thiếu hình học đi kèm.', v=2,
      ex=[E('What changes in the polar diagrams when the mean number of scattering events goes from 2 to 121, and what does it say about turbid and clear water?',
            'Giản đồ cực thay đổi thế nào khi số lần tán xạ trung bình tăng từ 2 lên 121, và điều đó nói gì về nước đục và nước trong?',
            ('The pattern becomes smoother and depends less on the Sun: a water body with much scattering (turbid) forgets the direction of the incident light, a clear water keeps it.',
             'Hình dạng trơn hơn và ít phụ thuộc vào Mặt Trời: nước có nhiều tán xạ (đục) “quên” hướng của ánh sáng tới, nước trong thì giữ lại.'),
            'Each scattering event randomises the direction a little. After many events the radiance distribution is close to the same whatever the Sun position, so the BRDF correction is smaller.',
            'Mỗi lần tán xạ làm hướng đi ngẫu nhiên hơn một chút. Sau nhiều lần, phân bố độ chói gần như như nhau dù Mặt Trời ở đâu, nên hiệu chỉnh BRDF nhỏ hơn.')]),
    S(5, ('The radiative transfer equation', 'Phương trình truyền bức xạ'),
      'This is the equation behind the whole course. A beam of radiance L travels a small distance dr in the water. It loses light by scattering out of the beam, which is b, and by absorption, which is a. '
      'The two losses add up to the beam attenuation coefficient c. It also gains light that other beams scatter into its direction, written as the integral of the volume scattering function, plus a source term S for light created in the water.\n\n'
      'In the figure, the black arrow L enters, the thin arrows show the two losses, the lower arrow the gain. Note that the slide prints a factor 2π in front of the integral while the textbook writes the integral over the whole sphere without it; the two conventions differ in how β is defined.',
      'Đây là phương trình nền tảng của cả môn học. Một chùm có độ chói L đi một đoạn nhỏ dr trong nước. Nó mất ánh sáng do tán xạ ra khỏi chùm, ký hiệu b, và do hấp thụ, ký hiệu a. '
      'Hai phần mất cộng lại thành hệ số suy giảm chùm c. Nó cũng nhận thêm ánh sáng do các chùm khác tán xạ vào hướng của nó, viết thành tích phân của hàm tán xạ thể tích, cộng với số hạng nguồn S cho ánh sáng sinh ra trong nước.\n\n'
      'Trên hình, mũi tên đen L đi vào, các mũi tên mảnh là hai phần mất, mũi tên phía dưới là phần được thêm. Lưu ý slide in thừa số 2π trước tích phân còn giáo trình viết tích phân trên cả mặt cầu mà không có thừa số đó; hai quy ước khác nhau ở cách định nghĩa β.', v=3,
      why=('The coefficients a, b and c, the basic optical properties of the course, are defined by this equation.',
           'Các hệ số a, b và c, những tính chất quang học cơ bản của môn học, được định nghĩa từ phương trình này.'),
      eq=['rte', 'beer'],
      ex=[E('The absorption coefficient is 0.05 m⁻¹ and the scattering coefficient is 0.30 m⁻¹. Find c, and the fraction of a collimated beam that is still unscattered and unabsorbed after 10 m.',
            'Hệ số hấp thụ là 0,05 m⁻¹ và hệ số tán xạ là 0,30 m⁻¹. Tính c và phần của một chùm song song vẫn chưa bị tán xạ hay hấp thụ sau 10 m.',
            r'\begin{aligned}c&=a+b=0.35\,\mathrm{m^{-1}}\\ \frac{L(10)}{L_0}&=e^{-3.5}=0.030\end{aligned}',
            r'$$c=a+b=0.05+0.30=0.35\,\mathrm{m^{-1}}$$' '\n\n'
            'Without the gain term the beam decays exponentially with the distance r:\n\n'
            r'$$\frac{L(r)}{L_0}=e^{-cr}=e^{-0.35\times10}=e^{-3.5}=0.0302$$' '\n\n'
            'which is about 3 percent.',
            r'$$c=a+b=0.05+0.30=0.35\,\mathrm{m^{-1}}$$' '\n\n'
            'Khi bỏ số hạng thêm vào, chùm giảm theo hàm mũ của khoảng cách r:\n\n'
            r'$$\frac{L(r)}{L_0}=e^{-cr}=e^{-0.35\times10}=e^{-3.5}=0.0302$$' '\n\n'
            'tức khoảng 3 phần trăm.',
            chk=['close(0.05+0.30, 0.35)', 'close(exp(-0.35*10), 0.0302, 0.0001)']),
         E('In which sense is the relation\n\n' r'$$b+a=c$$' '\n\n' 'read from the figure of page 5?',
           'Đẳng thức\n\n' r'$$b+a=c$$' '\n\n' 'đọc từ hình của trang 5 theo nghĩa nào?',
           ('The two losses of the beam, by scattering (b) and by absorption (a), add to the total loss c; the gain by scattering is not part of c.',
            'Hai phần mất của chùm, do tán xạ (b) và do hấp thụ (a), cộng thành tổng mất c; phần được thêm do tán xạ không nằm trong c.'),
           'Only the arrows that leave the beam count in c. The arrow pointing into the beam from another direction is the gain term inside the integral.',
           'Chỉ những mũi tên đi ra khỏi chùm được tính vào c. Mũi tên đi vào chùm từ hướng khác là số hạng thêm vào trong tích phân.')]),
    S(6, ('The three main spectral processes', 'Ba quá trình phổ chính'),
      'Light meets matter in three ways. Scattering changes its direction and covers reflection, refraction and diffraction. Absorption removes the photon, and most of its energy becomes heat. '
      'Emission can follow absorption at a longer wavelength, for example fluorescence of chlorophyll. The three small diagrams show the reflection at a surface between two media, the bending of the ray when it enters the second medium, and the spreading behind an edge.\n\n'
      'Precision: the slide says that absorption "is followed by" emission; in reality only a small part of the absorbed energy comes back as light.',
      'Ánh sáng gặp vật chất theo ba cách. Tán xạ đổi hướng của nó, gồm phản xạ, khúc xạ và nhiễu xạ. Hấp thụ lấy mất photon và phần lớn năng lượng của nó thành nhiệt. '
      'Phát xạ có thể xảy ra sau hấp thụ ở bước sóng dài hơn, ví dụ huỳnh quang của chlorophyll. Ba sơ đồ nhỏ cho thấy phản xạ ở mặt phân cách hai môi trường, tia bị gãy khi vào môi trường thứ hai, và sự loe ra sau một mép chắn.\n\n'
      'Lưu ý độ chính xác: slide nói hấp thụ “được theo sau bởi” phát xạ; thực tế chỉ một phần nhỏ năng lượng hấp thụ quay lại thành ánh sáng.', v=2,
      ex=[E('A photon of wavelength 440 nm is absorbed and a photon of longer wavelength is re-emitted. Compute the energy of the absorbed photon and explain why the emitted wavelength cannot be shorter.',
            'Một photon bước sóng 440 nm bị hấp thụ và một photon bước sóng dài hơn được phát lại. Tính năng lượng photon bị hấp thụ và giải thích vì sao bước sóng phát ra không thể ngắn hơn.',
            r'E=\frac{hc}{\lambda}=4.52\times10^{-19}\,\mathrm{J}\;(2.82\,\mathrm{eV})',
            'The photon energy is\n\n'
            r'$$E=\frac{hc}{\lambda}=\frac{6.626\times10^{-34}\times2.998\times10^{8}}{440\times10^{-9}}=4.515\times10^{-19}\,\mathrm{J}$$' '\n\n'
            'Part of the energy is lost as heat, so the emitted photon has less energy, hence a longer wavelength.',
            'Năng lượng photon là\n\n'
            r'$$E=\frac{hc}{\lambda}=\frac{6.626\times10^{-34}\times2.998\times10^{8}}{440\times10^{-9}}=4.515\times10^{-19}\,\mathrm{J}$$' '\n\n'
            'Một phần năng lượng mất thành nhiệt nên photon phát ra có ít năng lượng hơn, tức bước sóng dài hơn.',
            chk=['close(H_PLANCK*C_LIGHT/440e-9, 4.515e-19, 0.01e-19)', 'close(H_PLANCK*C_LIGHT/440e-9/1.602176634e-19, 2.82, 0.01)'])]),
    S(7, ('Black-body radiation: Planck, Stefan and Wien', 'Bức xạ vật đen: Planck, Stefan và Wien'),
      'Planck’s law gives the spectral radiance of a black body, and it depends on the temperature only. Integrating it over all wavelengths gives the Stefan–Boltzmann law: the emittance grows with the fourth power of the temperature. '
      'Differentiating it gives Wien’s law: the wavelength of the maximum is 2898 micrometre kelvin divided by the temperature.\n\n'
      'On the plot, the curves at 200, 250, 300 and 350 K get higher as they warm and peak further to the left. The slide spells Stefan as “Stephan” and typesets the exponent of Planck’s law ambiguously; the correct exponent is\n\n'
      r'$$\frac{hc}{\lambda kT}$$',
      'Định luật Planck cho độ chói phổ của vật đen, và nó chỉ phụ thuộc nhiệt độ. Lấy tích phân theo mọi bước sóng ta được định luật Stefan–Boltzmann: độ xuất xạ tăng theo lũy thừa bốn của nhiệt độ. '
      'Lấy đạo hàm ta được định luật Wien: bước sóng cực đại bằng 2898 micrômét kelvin chia cho nhiệt độ.\n\n'
      'Trên đồ thị, các đường 200, 250, 300 và 350 K cao dần khi nóng lên và đỉnh lệch sang trái. Slide viết tên Stefan thành “Stephan” và dàn chữ số mũ của định luật Planck mơ hồ; số mũ đúng là\n\n'
      r'$$\frac{hc}{\lambda kT}$$', v=3,
      why=('Wien and Stefan–Boltzmann explain why the Sun is seen by reflection in the visible and the Earth is seen by its own emission in the thermal infrared.',
           'Wien và Stefan–Boltzmann giải thích vì sao Mặt Trời được nhìn qua phản xạ ở vùng khả kiến còn Trái Đất được nhìn qua phát xạ riêng ở hồng ngoại nhiệt.'),
      eq=['planck', 'stefan_wien'],
      ex=[E('Find the wavelength of maximum emission of a black body at 300 K (the sea surface) and of a black body at 5778 K (the Sun; the temperature is not in the slides).',
            'Tìm bước sóng phát xạ cực đại của vật đen ở 300 K (mặt biển) và của vật đen ở 5778 K (Mặt Trời; nhiệt độ này không có trong slide).',
            r'\begin{aligned}\lambda_{\max}(300\,\mathrm{K})&=\frac{2898}{300}=9.66\,\mu\mathrm{m}\\ \lambda_{\max}(5778\,\mathrm{K})&=0.50\,\mu\mathrm{m}\end{aligned}',
            'Wien’s law gives the wavelength of the maximum in micrometres when T is in kelvin:\n\n'
            r'$$\lambda_{\max}=\frac{2898}{T}$$' '\n\n'
            'For the sea surface (thermal infrared):\n\n'
            r'$$\lambda_{\max}=\frac{2898}{300}=9.66\,\mu\mathrm{m}$$' '\n\n'
            'For the Sun (visible green):\n\n'
            r'$$\lambda_{\max}=\frac{2898}{5778}=0.502\,\mu\mathrm{m}$$',
            'Định luật Wien cho bước sóng cực đại theo micromet khi T tính bằng kelvin:\n\n'
            r'$$\lambda_{\max}=\frac{2898}{T}$$' '\n\n'
            'Với mặt biển (hồng ngoại nhiệt):\n\n'
            r'$$\lambda_{\max}=\frac{2898}{300}=9.66\,\mu\mathrm{m}$$' '\n\n'
            'Với Mặt Trời (lục khả kiến):\n\n'
            r'$$\lambda_{\max}=\frac{2898}{5778}=0.502\,\mu\mathrm{m}$$',
            chk=['close(2898/300, 9.66, 0.005)', 'close(2898/5778, 0.502, 0.0005)']),
         E('Compute the emittance of a black body at 300 K, and by what factor it changes if the temperature doubles.',
           'Tính độ phát xạ của vật đen ở 300 K và hệ số thay đổi của nó khi nhiệt độ tăng gấp đôi.',
           r'\begin{aligned}M&=\sigma T^{4}=459\,\mathrm{W\,m^{-2}}\\ \frac{M(2T)}{M(T)}&=2^{4}=16\end{aligned}',
           'The Stefan–Boltzmann constant is\n\n'
           r'$$\sigma=5.670\times10^{-8}\,\mathrm{W\,m^{-2}\,K^{-4}}$$' '\n\n'
           'and the fourth power of the temperature gives\n\n'
           r'$$\begin{aligned}300^{4}&=8.1\times10^{9}\\ M=\sigma T^{4}&=5.670\times10^{-8}\times8.1\times10^{9}=459.3\,\mathrm{W\,m^{-2}}\end{aligned}$$' '\n\n'
           'Doubling T multiplies M by\n\n'
           r'$$\frac{M(2T)}{M(T)}=2^{4}=16$$',
           'Hằng số Stefan–Boltzmann là\n\n'
           r'$$\sigma=5.670\times10^{-8}\,\mathrm{W\,m^{-2}\,K^{-4}}$$' '\n\n'
           'và lũy thừa bốn của nhiệt độ cho\n\n'
           r'$$\begin{aligned}300^{4}&=8.1\times10^{9}\\ M=\sigma T^{4}&=5.670\times10^{-8}\times8.1\times10^{9}=459.3\,\mathrm{W\,m^{-2}}\end{aligned}$$' '\n\n'
           'Nhiệt độ tăng gấp đôi thì M nhân với\n\n'
           r'$$\frac{M(2T)}{M(T)}=2^{4}=16$$',
           chk=['close(SIGMA*300**4, 459.3, 0.05)', 'close(2**4, 16)']),
         E('At what temperature would the emission peak be at 0.55 µm, the green light to which the eye is most sensitive?',
           'Ở nhiệt độ nào thì đỉnh phát xạ nằm ở 0,55 µm, ánh sáng lục mà mắt nhạy nhất?',
           r'T=\frac{2898}{0.55}=5270\,\mathrm{K}',
           'Rearrange Wien’s law:\n\n'
           r'$$T=\frac{2898}{\lambda_{\max}}=\frac{2898}{0.55}=5269\,\mathrm{K}$$' '\n\n'
           'close to the temperature of the solar surface.',
           'Đổi vế định luật Wien:\n\n'
           r'$$T=\frac{2898}{\lambda_{\max}}=\frac{2898}{0.55}=5269\,\mathrm{K}$$' '\n\n'
           'gần nhiệt độ bề mặt Mặt Trời.',
           chk='close(2898/0.55, 5269, 1)')]),
    S(8, ('Light through the atmosphere', 'Ánh sáng đi qua khí quyển'),
      'The upper figure shows the solar spectrum outside the atmosphere and at sea level; the dips are absorption by ozone, oxygen, water vapour and carbon dioxide. '
      'The lower figure shows the percentage of light transmitted across the whole spectrum. Where the transmission is high we have a window: the visible, parts of the near infrared, the thermal infrared between about 8 and 12 micrometres, and the microwaves.\n\n'
      'Sensors are designed to look through the windows. This is why the bands of ocean-colour sensors are placed between the absorption features.',
      'Hình trên cho thấy phổ Mặt Trời ngoài khí quyển và ở mực nước biển; các chỗ lõm là hấp thụ của ozone, oxy, hơi nước và carbon dioxide. '
      'Hình dưới cho thấy phần trăm ánh sáng truyền qua trên toàn phổ. Nơi độ truyền qua cao là một cửa sổ: vùng khả kiến, một số đoạn cận hồng ngoại, hồng ngoại nhiệt khoảng từ 8 đến 12 micrômét, và vi sóng.\n\n'
      'Cảm biến được thiết kế để nhìn qua các cửa sổ. Vì thế các băng của cảm biến màu đại dương nằm giữa các vạch hấp thụ.', v=2,
      ex=[E('Why does a sea-surface-temperature sensor use the window between 8 and 12 micrometres rather than the visible?',
            'Vì sao cảm biến nhiệt độ mặt biển dùng cửa sổ từ 8 đến 12 micromet mà không dùng vùng khả kiến?',
            ('Because a surface at about 300 K emits its maximum near 10 micrometres (Wien), and the atmosphere is transparent there; in the visible the signal is reflected sunlight, which says nothing about temperature.',
             'Vì bề mặt khoảng 300 K phát cực đại gần 10 micromet (Wien), và khí quyển trong suốt ở đó; ở vùng khả kiến tín hiệu là ánh sáng mặt trời phản xạ, không cho biết nhiệt độ.'),
            'Combine two facts: the peak wavelength of a 300 K body is 9.66 micrometres, and the transmission curve of page 8 is high between about 8 and 12 micrometres.',
            'Kết hợp hai dữ kiện: bước sóng đỉnh của vật 300 K là 9,66 micromet, và đường truyền qua ở trang 8 cao trong khoảng 8 đến 12 micromet.')]),
    S(9, ('Radiative agents of the atmosphere', 'Các tác nhân bức xạ của khí quyển'),
      'Six agents act on the light: free electrons of the ionosphere, water vapour, ozone, carbon dioxide, aerosols and cloud crystals. The first four are gases or plasma and act at specific wavelengths. '
      'Aerosols and cloud crystals are particles: their effect depends on size, shape, heterogeneity and vertical structure, so they are the hardest to model.\n\n'
      'The temperature profile on the left shows the layers: troposphere, stratosphere with the ozone maximum, mesosphere, thermosphere.',
      'Sáu tác nhân tác động lên ánh sáng: electron tự do của tầng điện ly, hơi nước, ozone, carbon dioxide, aerosol và tinh thể mây. Bốn tác nhân đầu là khí hoặc plasma và tác động ở những bước sóng riêng. '
      'Aerosol và tinh thể mây là hạt: tác động phụ thuộc kích thước, hình dạng, tính không đồng nhất và cấu trúc thẳng đứng nên khó mô hình hóa nhất.\n\n'
      'Đường nhiệt độ bên trái cho thấy các tầng: đối lưu, bình lưu với cực đại ozone, trung quyển, nhiệt quyển.', v=2,
      ex=[E('Which of the six agents are particles and why are they the hardest to correct?',
            'Trong sáu tác nhân, những tác nhân nào là hạt và vì sao chúng khó hiệu chỉnh nhất?',
            ('Aerosols and cloud crystals; their size, shape, heterogeneity and vertical structure vary from place to place and day to day, unlike the well-known absorption lines of gases.',
             'Aerosol và tinh thể mây; kích thước, hình dạng, tính không đồng nhất và cấu trúc thẳng đứng của chúng thay đổi theo nơi và theo ngày, khác với các vạch hấp thụ đã biết rõ của chất khí.'),
            'The page itself says that size, shape, heterogeneity and vertical structure matter. A gas has a fixed absorption spectrum; an aerosol population does not.',
            'Chính trang này nói kích thước, hình dạng, tính không đồng nhất và cấu trúc thẳng đứng đều quan trọng. Chất khí có phổ hấp thụ cố định, còn tập hợp aerosol thì không.')]),
    S(10, ('Aerosols and cloud crystals', 'Aerosol và tinh thể mây'),
      'Electron-microscope images show how varied the particles are: mineral grains, soot clusters, sea-salt crystals, and the star-shaped ice crystals of cirrus clouds below. '
      'There is nothing to compute here; the point is that a single spherical particle is a poor model for most of them, which will matter again for the polarisation of pages 38 and 39.',
      'Ảnh kính hiển vi điện tử cho thấy các hạt đa dạng thế nào: hạt khoáng, cụm bồ hóng, tinh thể muối biển, và các tinh thể băng hình sao của mây ti ở phía dưới. '
      'Không có gì để tính ở đây; điều cần nhớ là một hạt cầu đơn lẻ là mô hình nghèo nàn cho phần lớn chúng, điều này sẽ quay lại ở phần phân cực ở trang 38 và 39.', v=1),
]
