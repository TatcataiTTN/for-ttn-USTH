# -*- coding: utf-8 -*-
"""Walkthrough LT1: IOP-AOP slides 1-15 (light field and apparent optical properties)."""
from walk_lib import S, E

LECTURE = dict(
    title=('Light field and apparent optical properties', 'Trường ánh sáng và tính chất quang học biểu kiến'),
    intro=('Slides 1 to 15 answer one question: how can the inherent optical properties of the water be linked to the light field? They start from the colour of water, define ocean colour radiometry, '
           'recall radiance and irradiance, the radiative transfer equation and the grand scheme that connects IOPs to light and to the apparent optical properties, and end with the diffuse attenuation coefficient Kd. '
           'Plan: slides 1–7 in 15 minutes, slides 8–12 (core) in 30 minutes, slides 13–15 in 15 minutes.',
           'Các slide 1 đến 15 trả lời một câu hỏi: làm sao nối các tính chất quang học nội tại của nước với trường ánh sáng? Chúng bắt đầu từ màu của nước, định nghĩa phép đo màu đại dương, '
           'nhắc lại độ chói và độ rọi, phương trình truyền bức xạ và sơ đồ tổng thể nối IOP với ánh sáng và với các tính chất quang học biểu kiến, rồi kết thúc bằng hệ số suy giảm khuếch tán Kd. '
           'Kế hoạch dạy: slide 1–7 trong 15 phút, slide 8–12 (trọng tâm) trong 30 phút, slide 13–15 trong 15 phút.'),
    books='Mobley et al., Ocean Optics Web Book: apparent optical properties, diffuse attenuation; IOCCG Report 5 (2006)',
)

SLIDES = [
    S(1, ('Title: linking IOPs to the light field', 'Tiêu đề: nối IOP với trường ánh sáng'),
      'The title slide asks the question of the lecture: how can we easily link the inherent optical properties to the light field, with the concept of apparent optical properties? '
      'The photograph shows two waters side by side, a brown turbid water meeting a dark one, and a clear blue water with sun rays: the same sunlight, two different colours, because the IOPs are different.',
      'Slide tiêu đề đặt ra câu hỏi của bài: làm sao nối dễ dàng các tính chất quang học nội tại với trường ánh sáng, bằng khái niệm tính chất quang học biểu kiến? '
      'Ảnh cho thấy hai loại nước cạnh nhau, nước nâu đục gặp nước sẫm, và nước trong xanh có tia nắng: cùng ánh sáng mặt trời, hai màu khác nhau, vì IOP khác nhau.', v=1),
    S(2, ('Light interacting with the water constituents', 'Ánh sáng tương tác với các thành phần của nước'),
      'The sketch shows sunlight reaching the sea: part is reflected at the surface, the rest enters and meets phytoplankton and particles that scatter and absorb it. '
      'The graph gives the absorption coefficient from 400 to 700 nm of the constituents: pure water, phytoplankton, detritus and dissolved colour, and their total. '
      'The message: the solar spectrum is strongly modified as it penetrates; pure water removes the longer visible wavelengths first, and the other constituents change the spectrum at other wavelengths.',
      'Hình phác cho thấy ánh sáng mặt trời tới biển: một phần phản xạ ở mặt nước, phần còn lại đi vào và gặp thực vật phù du và các hạt tán xạ và hấp thụ nó. '
      'Đồ thị cho hệ số hấp thụ từ 400 đến 700 nm của các thành phần: nước tinh khiết, thực vật phù du, mảnh vụn và chất hòa tan có màu, và tổng của chúng. '
      'Thông điệp: phổ mặt trời bị biến đổi mạnh khi đi sâu vào nước; nước tinh khiết lấy đi các bước sóng khả kiến dài trước, và các thành phần khác làm đổi phổ ở các bước sóng khác.', v=3,
      ex=[E('Which constituent dominates the absorption in the red (650 to 700 nm), and which in the blue near 440 nm, according to the graph?',
            'Theo đồ thị, thành phần nào chi phối hấp thụ ở vùng đỏ (650 đến 700 nm), và thành phần nào ở vùng lam gần 440 nm?',
            ('Red: pure water. Blue near 440 nm: phytoplankton, detritus and dissolved colour together, which far exceed the absorption of pure water at that wavelength.',
             'Vùng đỏ: nước tinh khiết. Vùng lam gần 440 nm: thực vật phù du, mảnh vụn và chất hòa tan có màu cộng lại, vượt xa hấp thụ của nước tinh khiết ở bước sóng đó.'),
            'Read the curves at 440 and 680 nm: the water curve rises steeply beyond 600 nm; the others decrease toward the red.',
            'Đọc các đường cong ở 440 và 680 nm: đường của nước tăng dốc sau 600 nm; các đường khác giảm về phía đỏ.')]),
    S(3, ('Extremes of water transparency', 'Hai thái cực của độ trong nước'),
      'Two columns of light penetration against depth and wavelength. Clear oligotrophic water transmits violet and blue radiation deeply: UVB is gone within 20 m and UVA within 80 m. '
      'Turbid coastal water transmits the green and the penetration is short: UVB within 1 m and UVA within 7 m. The upper photograph is labelled BIOSOPE campaign (clear water); the lower one shows a turbid coast.',
      'Hai cột về độ xuyên sâu của ánh sáng theo độ sâu và bước sóng. Nước nghèo dinh dưỡng trong suốt truyền bức xạ tím và lam đi sâu: UVB tắt trong 20 m và UVA trong 80 m. '
      'Nước đục ven bờ truyền màu lục và độ xuyên ngắn: UVB trong 1 m và UVA trong 7 m. Ảnh trên có nhãn chiến dịch BIOSOPE (nước trong); ảnh dưới là một bờ biển đục.', v=2,
      ex=[E('By what factors does the penetration depth of UVB and of UVA differ between the clear and the turbid water of the slide?',
            'Độ sâu xuyên của UVB và của UVA khác nhau bao nhiêu lần giữa nước trong và nước đục của slide?',
            r'\frac{20\ \text{m}}{1\ \text{m}}=20\ (\text{UVB}),\qquad\frac{80\ \text{m}}{7\ \text{m}}=11.4\ (\text{UVA})',
            'Divide the clear-water depth by the turbid-water depth: UVB 20 / 1 = 20; UVA 80 / 7 = 11.4.',
            'Chia độ sâu của nước trong cho độ sâu của nước đục: UVB 20 / 1 = 20; UVA 80 / 7 = 11,4.',
            chk=['close(20/1, 20)', 'close(80/7, 11.43, 0.01)'])]),
    S(4, ('The surface colour is regulated by the optical properties', 'Màu mặt biển do các tính chất quang học quyết định'),
      'The same slide as page 2 with one more sentence: the surface ocean colour is regulated by the optical properties of the pure water and by those of the particulate and dissolved matter in the surface layer. '
      'Say it slowly: colour is not a property of the water alone; it is the result of what is dissolved and suspended in it.',
      'Cùng slide như trang 2 với thêm một câu: màu của mặt đại dương do các tính chất quang học của nước tinh khiết và của vật chất dạng hạt và hòa tan trong lớp mặt quyết định. '
      'Nói chậm câu này: màu không chỉ là tính chất của nước; nó là kết quả của những gì hòa tan và lơ lửng trong nước.', v=2),
    S(5, ('Blue, green and brown waters', 'Nước xanh lam, xanh lục và nâu'),
      'Three statements. The clearest sea water absorbs red and transmits and scatters the shortest wavelengths, so it is blue. Phytoplankton contains chlorophyll and accessory pigments that absorb at other wavelengths and contribute to the green colour of the ocean. '
      'In coastal waters the inorganic suspended matter backscatters light and contributes the green, yellow and brown. The image is a satellite view of a river delta with sediment plumes.',
      'Ba nhận định. Nước biển trong nhất hấp thụ màu đỏ và truyền, tán xạ các bước sóng ngắn nhất, nên có màu lam. Thực vật phù du chứa chlorophyll và các sắc tố phụ hấp thụ ở các bước sóng khác và góp phần vào màu lục của đại dương. '
      'Ở vùng ven bờ, vật chất vô cơ lơ lửng tán xạ ngược ánh sáng và góp màu lục, vàng và nâu. Ảnh là cảnh vệ tinh của một châu thổ sông với các vệt trầm tích.', v=3,
      ex=[E('Match each water with its main agent: blue open ocean, green productive water, brown coastal water.',
            'Nối mỗi loại nước với tác nhân chính: đại dương mở xanh lam, nước giàu sinh khối xanh lục, nước ven bờ nâu.',
            ('Blue: pure water (absorbs red, scatters blue). Green: phytoplankton pigments. Brown: suspended sediments and dissolved matter.',
             'Xanh lam: nước tinh khiết (hấp thụ đỏ, tán xạ lam). Xanh lục: sắc tố thực vật phù du. Nâu: trầm tích lơ lửng và chất hòa tan.'),
            'These are the three arrows of the slide.',
            'Đây là ba mũi tên của slide.')]),
    S(6, ('What is ocean colour radiometry?', 'Đo màu đại dương là gì?'),
      'Ocean colour radiometry is the spectral variation of the water-leaving signal in the visible part of the spectrum. The picture shows five boxes in a coastal scene with their water-leaving radiance spectra: each spectrum is different. '
      'The red warning: the reflection of sun and sky light changes the colour you see at the sea surface, but it is not ocean colour radiometry, because it is unrelated to interactions between photons and in-water components.',
      'Đo màu đại dương là biến thiên theo phổ của tín hiệu rời mặt nước ở vùng khả kiến. Ảnh cho thấy năm ô trong một cảnh ven biển cùng phổ độ chói rời mặt nước của chúng: mỗi phổ khác nhau. '
      'Cảnh báo đỏ: phản xạ ánh sáng mặt trời và bầu trời làm đổi màu mà bạn thấy ở mặt biển, nhưng đó không phải đo màu đại dương, vì nó không liên quan đến tương tác giữa photon và các thành phần trong nước.', v=3,
      ex=[E('A photograph of the sea shows a bright white-blue colour from the sky reflected on it. Is this ocean colour? Explain.',
            'Một bức ảnh biển có màu trắng xanh sáng do bầu trời phản chiếu trên đó. Đó có phải là màu đại dương không? Giải thích.',
            ('No: that light was reflected at the surface and never entered the water, so it carries no information about the constituents; it must be removed.',
             'Không: ánh sáng đó phản xạ ở mặt nước và chưa từng vào nước, nên không mang thông tin về các thành phần; phải loại nó đi.'),
            'Ocean colour is the light that went in, interacted with the constituents and came out: the water-leaving signal.',
            'Màu đại dương là ánh sáng đã đi vào, tương tác với các thành phần và đi ra: tín hiệu rời mặt nước.')]),
    S(7, ('A photon detected from space', 'Một photon được phát hiện từ vũ trụ'),
      'For a photon from the sea to be detected by a satellite it must first be scattered and then make it back out of the water. '
      'Absorption therefore decreases the signal, scattering increases it. This one sentence is the physics behind the formula for the reflectance: proportional to scattering and inversely proportional to absorption.',
      'Để một photon từ biển được vệ tinh phát hiện, trước hết nó phải bị tán xạ rồi thoát ra khỏi nước. '
      'Vì vậy hấp thụ làm giảm tín hiệu, tán xạ làm tăng. Câu này là vật lý đằng sau công thức của hệ số phản xạ: tỉ lệ thuận với tán xạ và tỉ lệ nghịch với hấp thụ.', v=3,
      ex=[E('The reflectance is proportional to the backscattering divided by the absorption. If the backscattering stays the same and the absorption goes from 0.05 to 0.10 m⁻¹, by what factor does the reflectance change?',
            'Hệ số phản xạ tỉ lệ với tán xạ ngược chia cho hấp thụ. Nếu tán xạ ngược giữ nguyên và hấp thụ tăng từ 0,05 lên 0,10 m⁻¹ thì hệ số phản xạ đổi bao nhiêu lần?',
            r'\frac{R_2}{R_1}=\frac{a_1}{a_2}=\frac{0.05}{0.10}=0.5',
            'With the same backscattering the reflectance is inversely proportional to the absorption: doubling the absorption halves the reflectance.',
            'Với cùng tán xạ ngược, hệ số phản xạ tỉ lệ nghịch với hấp thụ: hấp thụ tăng gấp đôi thì hệ số phản xạ giảm một nửa.',
            chk='close(0.05/0.10, 0.5, 1e-9)')]),
    S(8, ('Elements of radiometry', 'Các đại lượng bức xạ'),
      'This page repeats radiance, emittance and the downwelling irradiance of the remote-sensing lecture, with the same formulas. The sketches show a cone of directions for the radiance, arrows leaving a surface for the emittance and arrows arriving on it for the irradiance. '
      'The integral for the irradiance is over the upper hemisphere of directions; the cosine accounts for the oblique incidence.',
      'Trang này nhắc lại độ chói, độ phát xạ và độ rọi hướng xuống của bài viễn thám, với cùng công thức. Các hình phác cho thấy một nón hướng cho độ chói, các mũi tên rời bề mặt cho độ phát xạ và các mũi tên tới bề mặt cho độ rọi. '
      'Tích phân của độ rọi lấy trên nửa cầu hướng phía trên; cosin tính đến việc tới xiên.', v=2,
      eq=['rad_def'],
      ex=[E('The Sun produces a normal-incidence irradiance of 1.50 W m⁻² nm⁻¹ at some wavelength. What downwelling irradiance does a horizontal surface receive when the Sun is at a zenith angle of 60 degrees?',
            'Mặt Trời tạo độ rọi tới vuông góc 1,50 W m⁻² nm⁻¹ ở một bước sóng. Mặt phẳng ngang nhận độ rọi hướng xuống bao nhiêu khi góc thiên đỉnh Mặt Trời là 60 độ?',
            r'E_d=E_0\cos\theta_0=1.50\times0.5=0.75\ \text{W m}^{-2}\text{nm}^{-1}',
            'The beam is spread over a larger area on a horizontal surface; the factor is the cosine of the zenith angle: cos 60° = 0.5.',
            'Chùm trải ra trên diện tích lớn hơn trên mặt phẳng ngang; hệ số là cosin của góc thiên đỉnh: cos 60° = 0,5.',
            chk='close(1.50*cos(radians(60)), 0.75, 1e-9)')]),
    S(9, ('Scalar, downward and upward irradiance', 'Độ rọi vô hướng, hướng xuống và hướng lên'),
      'Three irradiances are defined by integrals of the radiance. The scalar irradiance adds the radiance from all directions with no cosine; it measures the energy available at a point, for example for photosynthesis. '
      'The downward plane irradiance integrates the downwelling hemisphere with the cosine; the upward plane irradiance does the same for the upwelling hemisphere with the absolute value of the cosine.',
      'Ba độ rọi được định nghĩa bằng tích phân của độ chói. Độ rọi vô hướng cộng độ chói từ mọi hướng không có cosin; nó đo năng lượng có sẵn tại một điểm, ví dụ cho quang hợp. '
      'Độ rọi phẳng hướng xuống lấy tích phân nửa cầu hướng xuống có cosin; độ rọi phẳng hướng lên làm tương tự cho nửa cầu hướng lên với giá trị tuyệt đối của cosin.', v=3,
      eq=['irr3'],
      ex=[E('If the radiance is uniform in all directions, L = 1 W m⁻² sr⁻¹ nm⁻¹, find the scalar irradiance, the downward and the upward plane irradiance.',
            'Nếu độ chói đều theo mọi hướng, L = 1 W m⁻² sr⁻¹ nm⁻¹, tìm độ rọi vô hướng, độ rọi phẳng hướng xuống và hướng lên.',
            r'E_o=4\pi L=12.57,\qquad E_d=E_u=\pi L=3.14\ \text{W m}^{-2}\text{nm}^{-1}',
            'The scalar irradiance integrates over the full sphere, 4π steradians. Each plane irradiance integrates over a hemisphere with the cosine, giving π L.',
            'Độ rọi vô hướng lấy tích phân trên cả mặt cầu, 4π steradian. Mỗi độ rọi phẳng lấy tích phân trên một nửa cầu với cosin, cho π L.',
            chk=['close(4*pi*1, 12.566, 0.001)', 'close(pi*1, 3.1416, 0.0001)'])]),
    S(10, ('The radiative transfer equation', 'Phương trình truyền bức xạ'),
      'The same equation as page 5 of the remote-sensing lecture: the change of the radiance along the path is minus the attenuation of the beam, plus the radiance scattered in from all directions, plus any source. '
      'The figure repeats the loss by scattering and by absorption and the gain by scattering. Here the equation is used to introduce the idea that the radiance in the water depends on the IOPs and on the boundary conditions.',
      'Cùng phương trình như trang 5 của bài viễn thám: biến thiên của độ chói dọc đường đi bằng trừ đi sự suy giảm của chùm, cộng độ chói tán xạ tới từ mọi hướng, cộng nguồn nếu có. '
      'Hình lặp lại phần mất do tán xạ và hấp thụ và phần thêm do tán xạ. Ở đây phương trình được dùng để đưa ra ý rằng độ chói trong nước phụ thuộc IOP và các điều kiện biên.', v=3,
      eq=['rte'],
      ex=[E('The absorption coefficient is 0.10 m⁻¹ and the scattering coefficient is 0.40 m⁻¹. Find the beam attenuation coefficient and the single-scattering albedo.',
            'Hệ số hấp thụ là 0,10 m⁻¹ và hệ số tán xạ là 0,40 m⁻¹. Tìm hệ số suy giảm chùm và albedo tán xạ đơn.',
            r'c=a+b=0.50\ \text{m}^{-1},\qquad \omega_0=\frac{b}{c}=0.80',
            'c = 0.10 + 0.40 = 0.50 m⁻¹. The single-scattering albedo is the share of the attenuation that is scattering: 0.40 / 0.50 = 0.80.',
            'c = 0,10 + 0,40 = 0,50 m⁻¹. Albedo tán xạ đơn là phần suy giảm do tán xạ: 0,40 / 0,50 = 0,80.',
            chk=['close(0.10+0.40, 0.50, 1e-9)', 'close(0.40/0.50, 0.80, 1e-9)'])]),
    S(11, ('The grand scheme', 'Sơ đồ tổng thể'),
      'This one picture organises the course. Blue box: the inherent optical properties, which define the absorption and scattering of the water. Orange box: the boundary conditions at the sea surface and the bottom, needed to solve the equation. '
      'Pink box: the radiative transfer equation, which relates the IOPs to the radiometric variables. Red box: the radiometric variables, the radiance and the irradiances, which describe the light. '
      'Green box: the apparent optical properties, which depend both on the IOPs and on the radiance distribution.\n\n'
      'The text at the left reads the same way: IOPs define the water; boundary conditions are needed to solve; the equation relates IOPs to light; the radiometric variables describe the light; the AOPs depend on both.',
      'Một hình này sắp xếp cả môn học. Ô xanh lam: các tính chất quang học nội tại, định nghĩa hấp thụ và tán xạ của nước. Ô cam: điều kiện biên ở mặt biển và đáy, cần để giải phương trình. '
      'Ô hồng: phương trình truyền bức xạ, liên hệ IOP với các biến bức xạ. Ô đỏ: các biến bức xạ, độ chói và độ rọi, mô tả ánh sáng. '
      'Ô xanh lục: các tính chất quang học biểu kiến, phụ thuộc cả IOP và phân bố độ chói.\n\n'
      'Chữ bên trái đọc theo cùng thứ tự: IOP định nghĩa nước; cần điều kiện biên để giải; phương trình liên hệ IOP với ánh sáng; biến bức xạ mô tả ánh sáng; AOP phụ thuộc cả hai.', v=3,
      why=('Exam questions often ask which quantities belong to which box; the arrows tell what can be computed from what.',
           'Đề thi thường hỏi đại lượng nào thuộc ô nào; các mũi tên cho biết tính được đại lượng nào từ đại lượng nào.'),
      ex=[E('Put in order the five boxes of the grand scheme, from what describes the water to what is measured in the light.',
            'Sắp xếp năm ô của sơ đồ tổng thể theo thứ tự từ cái mô tả nước đến cái được đo trong ánh sáng.',
            ('IOPs, boundary conditions, radiative transfer equation, radiometric variables, apparent optical properties.',
             'IOP, điều kiện biên, phương trình truyền bức xạ, biến bức xạ, tính chất quang học biểu kiến.'),
            'Forward direction of the scheme: the IOPs and boundary conditions go into the equation, which returns the light field, from which the AOPs are formed.',
            'Chiều thuận của sơ đồ: IOP và điều kiện biên đi vào phương trình, nó trả về trường ánh sáng, từ đó lập các AOP.'),
         E('Why are the AOPs called "apparent"?',
           'Vì sao AOP được gọi là “biểu kiến”?',
           ('Because their value depends on the geometry of the light field (Sun position, sky, depth) and not only on the water.',
            'Vì giá trị của chúng phụ thuộc hình học của trường ánh sáng (vị trí Mặt Trời, bầu trời, độ sâu) chứ không chỉ vào nước.'),
           'IOPs belong to the water only; AOPs also depend on the radiance distribution, as the green box says.',
           'IOP chỉ thuộc về nước; AOP còn phụ thuộc phân bố độ chói, như ô xanh lục nói.')]),
    S(12, ('Definition of apparent optical properties', 'Định nghĩa tính chất quang học biểu kiến'),
      'The definition has two conditions: an AOP depends both on the medium and on the directional structure of the radiance distribution, and it shows enough regular features and stability to be a useful descriptor of a water body. '
      'The diagram groups the AOPs: reflectances (the irradiance reflectance as the ratio of upward to downward irradiance, the remote-sensing reflectance, the normalised reflectance), the average cosines, and the vertical attenuation coefficients Kd, Ku, K of the radiance and of the PAR.',
      'Định nghĩa có hai điều kiện: AOP phụ thuộc cả môi trường lẫn cấu trúc hướng của phân bố độ chói, và nó có đủ nét đều đặn và ổn định để làm đại lượng mô tả hữu ích cho một khối nước. '
      'Sơ đồ nhóm các AOP: các hệ số phản xạ (hệ số phản xạ độ rọi là tỉ số độ rọi hướng lên trên hướng xuống, hệ số phản xạ viễn thám, hệ số phản xạ chuẩn hóa), các cosin trung bình, và các hệ số suy giảm theo phương thẳng đứng Kd, Ku, K của độ chói và của PAR.', v=3,
      eq=['avgcos'],
      ex=[E('Just below the surface the downward irradiance is 1.00 and the upward irradiance is 0.04 (same units). Find the irradiance reflectance R.',
            'Ngay dưới mặt nước, độ rọi hướng xuống là 1,00 và độ rọi hướng lên là 0,04 (cùng đơn vị). Tìm hệ số phản xạ độ rọi R.',
            r'R=\frac{E_u}{E_d}=\frac{0.04}{1.00}=0.04',
            'The irradiance reflectance is the ratio of the upward to the downward irradiance: 0.04 / 1.00 = 0.04, with no unit.',
            'Hệ số phản xạ độ rọi là tỉ số độ rọi hướng lên trên độ rọi hướng xuống: 0,04 / 1,00 = 0,04, không có đơn vị.',
            chk='close(0.04/1.00, 0.04, 1e-9)'),
         E('For a uniform radiance field, what is the average cosine of the downwelling light?',
           'Với trường độ chói đều, cosin trung bình của ánh sáng hướng xuống là bao nhiêu?',
           r'\bar\mu_d=\frac{E_d}{E_{od}}=\frac{\pi L}{2\pi L}=0.5',
           'The scalar irradiance of the downward hemisphere is 2πL and the plane irradiance is πL, so the ratio is one half; a collimated vertical beam would give 1.',
           'Độ rọi vô hướng của nửa cầu hướng xuống là 2πL và độ rọi phẳng là πL, nên tỉ số là một nửa; chùm song song thẳng đứng sẽ cho 1.',
           chk='close(pi/(2*pi), 0.5, 1e-9)')]),
    S(13, ('AOPs vary with depth', 'AOP thay đổi theo độ sâu'),
      'The title says it all: apparent optical properties vary with depth even when the profile of the IOPs is constant. The figure from Morel and Loisel (1998) has eight contour panels: the average cosines of the downwelling and upwelling light, the ratio Kd over a, and the reflectance, '
      'drawn for two optical depths, near the surface and at one optical length, against the scattering over absorption ratio b/a (vertical axis) and η in percent (horizontal axis, as we read it).\n\n'
      'The lesson: always say at which depth, and with which Sun angle, an AOP was measured.',
      'Tiêu đề nói hết: các tính chất quang học biểu kiến thay đổi theo độ sâu ngay cả khi mặt cắt IOP không đổi. Hình của Morel và Loisel (1998) có tám ô đường đồng mức: cosin trung bình của ánh sáng hướng xuống và hướng lên, tỉ số Kd trên a, và hệ số phản xạ, '
      'vẽ cho hai độ sâu quang học, gần mặt nước và ở một độ dài quang học, theo tỉ số tán xạ trên hấp thụ b/a (trục đứng) và η tính bằng phần trăm (trục ngang, theo cách chúng tôi đọc).\n\n'
      'Bài học: luôn nói AOP được đo ở độ sâu nào và với góc Mặt Trời nào.', v=2,
      ex=[E('Why can an AOP change with depth in a perfectly homogeneous water?',
            'Vì sao một AOP có thể đổi theo độ sâu trong nước hoàn toàn đồng nhất?',
            ('Because the angular distribution of the light changes with depth (it becomes more diffuse), and the AOPs depend on that distribution.',
             'Vì phân bố theo góc của ánh sáng đổi theo độ sâu (trở nên khuếch tán hơn), và AOP phụ thuộc phân bố đó.'),
            'The IOPs are constant, the light field is not; this is the difference between IOPs and AOPs.',
            'IOP không đổi, trường ánh sáng thì đổi; đó là điểm khác nhau giữa IOP và AOP.')]),
    S(14, ('The diffuse attenuation coefficient Kd', 'Hệ số suy giảm khuếch tán Kd'),
      'Kd is the diffuse attenuation of the downwelling irradiance: minus the relative rate of decrease of the irradiance with depth. It is a fundamental parameter for the light available to photosynthesis, for the classification of water types, '
      'for heat transfer in the upper layer and for visibility. Two models are shown: the simplified model of Sathyendranath and Platt, where Kd is the sum of absorption and backscattering divided by an average cosine, '
      'and the semi-analytical model of Lee et al. (2005), which adds a term for the Sun angle and one for the backscattering.\n\n'
      'Correction for the file: the definition is printed without the minus sign; with the minus sign Kd is positive, since the irradiance decreases with depth.',
      'Kd là sự suy giảm khuếch tán của độ rọi hướng xuống: trừ đi tốc độ giảm tương đối của độ rọi theo độ sâu. Đây là thông số cơ bản cho ánh sáng sẵn có cho quang hợp, cho phân loại loại nước, '
      'cho truyền nhiệt ở lớp trên và cho tầm nhìn. Hai mô hình được nêu: mô hình đơn giản của Sathyendranath và Platt, trong đó Kd là tổng hấp thụ và tán xạ ngược chia cho một cosin trung bình, '
      'và mô hình bán giải tích của Lee và cộng sự (2005), thêm một số hạng cho góc Mặt Trời và một số hạng cho tán xạ ngược.\n\n'
      'Sửa cho file: định nghĩa bị in thiếu dấu trừ; có dấu trừ thì Kd dương, vì độ rọi giảm theo độ sâu.', v=3,
      why=('Kd decides how deep light goes: the euphotic depth, the Secchi depth and the heating of the surface layer follow from it.',
           'Kd quyết định ánh sáng xuống sâu tới đâu: độ sâu quang hợp, độ sâu đĩa Secchi và sự đốt nóng lớp mặt đều suy ra từ nó.'),
      eq=['kd_def', 'kd_sp', 'kd_lee'],
      ex=[E('The downwelling irradiance is 1.00 at the surface and 0.37 at 10 m. Find Kd, assuming it is constant over the layer.',
            'Độ rọi hướng xuống là 1,00 ở mặt nước và 0,37 ở 10 m. Tìm Kd, giả sử nó không đổi trong lớp.',
            r'K_d=\frac{1}{\Delta z}\ln\frac{E_d(0)}{E_d(z)}=\frac{\ln(1/0.37)}{10}=0.099\ \text{m}^{-1}',
            'For a constant Kd the irradiance decays as exp(−Kd z). Then Kd = ln(1.00 / 0.37) / 10 = 0.9943 / 10 = 0.0994 m⁻¹.',
            'Với Kd không đổi, độ rọi giảm theo exp(−Kd z). Khi đó Kd = ln(1,00 / 0,37) / 10 = 0,9943 / 10 = 0,0994 m⁻¹.',
            chk='close(log(1/0.37)/10, 0.0994, 0.0001)'),
         E('With the Kd of the previous exercise, at which depth is 1 percent of the surface irradiance left, and at which 36.8 percent?',
           'Với Kd của bài trước, ở độ sâu nào còn 1 phần trăm độ rọi mặt nước, và ở độ sâu nào còn 36,8 phần trăm?',
           r'z_{1\%}=\frac{\ln100}{K_d}=46.3\ \text{m},\qquad z_{36.8\%}=\frac{1}{K_d}=10.1\ \text{m}',
           'Solve exp(−Kd z) = 0.01: z = ln(100) / 0.0994 = 4.605 / 0.0994 = 46.3 m. For 36.8 percent, exp(−1) = 0.368, so z = 1 / Kd = 10.06 m, the first optical depth.',
           'Giải exp(−Kd z) = 0,01: z = ln(100) / 0,0994 = 4,605 / 0,0994 = 46,3 m. Với 36,8 phần trăm, exp(−1) = 0,368 nên z = 1 / Kd = 10,06 m, độ sâu quang học thứ nhất.',
           chk=['close(log(100)/0.0994, 46.33, 0.05)', 'close(1/0.0994, 10.06, 0.01)']),
         E('Use the model of Lee et al. (2005) for a = 0.05 m⁻¹, bb = 0.002 m⁻¹ and a Sun zenith angle of 30 degrees.',
           'Dùng mô hình của Lee và cộng sự (2005) với a = 0,05 m⁻¹, bb = 0,002 m⁻¹ và góc thiên đỉnh Mặt Trời 30 độ.',
           r'K_d=(1+0.005\times30)\,0.05+4.18\left(1-0.52\,e^{-10.8\times0.05}\right)0.002=0.0633\ \text{m}^{-1}',
           'First term: 1.15 × 0.05 = 0.0575. Second term: exp(−0.54) = 0.5827; 1 − 0.52 × 0.5827 = 0.6970; 4.18 × 0.6970 × 0.002 = 0.00583. The sum is 0.0633 m⁻¹.',
           'Số hạng đầu: 1,15 × 0,05 = 0,0575. Số hạng thứ hai: exp(−0,54) = 0,5827; 1 − 0,52 × 0,5827 = 0,6970; 4,18 × 0,6970 × 0,002 = 0,00583. Tổng là 0,0633 m⁻¹.',
           chk='close((1+0.005*30)*0.05+4.18*(1-0.52*exp(-10.8*0.05))*0.002, 0.0633, 0.0001)')]),
    S(15, ('How the light passes through the water column', 'Ánh sáng đi qua cột nước thế nào'),
      'The IOCCG figure shows the downwelling irradiance entering the sea. In each layer part of it is absorbed by substances and particles, and part is scattered in all directions, forward and backward. '
      'The backward scattering is the origin of the upwelling radiance that leaves the water and that the satellite sees. Use the figure to close the first half of the lecture: absorption lowers the signal, backscattering creates it.',
      'Hình của IOCCG cho thấy độ rọi hướng xuống đi vào biển. Trong mỗi lớp, một phần bị hấp thụ bởi các chất và hạt, một phần bị tán xạ theo mọi hướng, tới trước và ra sau. '
      'Tán xạ ra sau là nguồn gốc của độ chói hướng lên rời khỏi nước và được vệ tinh nhìn thấy. Dùng hình để kết thúc nửa đầu bài: hấp thụ làm giảm tín hiệu, tán xạ ngược tạo ra tín hiệu.', v=2,
      ex=[E('Which of the two, forward or backward scattering, creates the water-leaving radiance, and why?',
            'Tán xạ tới trước hay tán xạ ra sau tạo nên độ chói rời mặt nước, và vì sao?',
            ('Backward scattering: it turns the downward light into upward light that can leave the sea; forward scattering keeps it going down.',
             'Tán xạ ra sau: nó biến ánh sáng hướng xuống thành hướng lên có thể thoát khỏi biển; tán xạ tới trước giữ nó tiếp tục đi xuống.'),
            'Only photons that end up travelling upward can reach the surface and the sensor.',
            'Chỉ những photon cuối cùng đi lên mới tới được mặt nước và cảm biến.')]),
]
