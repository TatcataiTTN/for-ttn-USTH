# -*- coding: utf-8 -*-
"""Walkthrough RS2: RS intro pages 11-18 (orbits and sensors)."""
from walk_lib import S, E

LECTURE = dict(
    title=('Orbits and sensors', 'Quỹ đạo và cảm biến'),
    intro=('Pages 11 to 18 explain how a satellite moves and how its instrument sees the Earth: Kepler’s laws, the six orbital elements, the names of orbits, the classification of sensors, '
           'passive and active instruments, whiskbroom and pushbroom scanners and the four resolutions with their trade-off. Plan: pages 11–13 in 20 minutes, 14–16 in 15 minutes, 17–18 in 15 minutes.',
           'Các trang 11 đến 18 giải thích vệ tinh chuyển động ra sao và thiết bị của nó nhìn Trái Đất thế nào: các định luật Kepler, sáu yếu tố quỹ đạo, tên các quỹ đạo, phân loại cảm biến, '
           'thiết bị thụ động và chủ động, máy quét chổi quét và chổi đẩy, bốn loại độ phân giải và sự đánh đổi giữa chúng. Kế hoạch dạy: trang 11–13 trong 20 phút, 14–16 trong 15 phút, 17–18 trong 15 phút.'),
    books='Sabins, Remote Sensing: Principles and Interpretation; NASA Earth Observatory orbit pages',
)

SLIDES = [
    S(11, ('Kepler’s laws', 'Các định luật Kepler'),
      'Satellite orbits are chosen to match the instrument. Kepler described them in the seventeenth century for planets. Law 1: the orbit is an ellipse with the central body at one focus, and for Earth-observing satellites it is nearly a circle. '
      'Law 2: the line joining the satellite and the Earth sweeps equal areas in equal times, so the satellite is fastest when it is closest to the Earth. '
      'Law 3: the square of the period is proportional to the cube of the semi-major axis.\n\n'
      'Note that law 3 is written with H on the slide, but it holds for the semi-major axis, which is the Earth’s radius plus the altitude for a circle. The last remark of the slide follows: period and altitude are not independent.',
      'Quỹ đạo vệ tinh được chọn cho khớp với thiết bị. Kepler mô tả chúng vào thế kỷ mười bảy cho các hành tinh. Định luật 1: quỹ đạo là một elip với vật trung tâm ở một tiêu điểm, và với vệ tinh quan sát Trái Đất nó gần như tròn. '
      'Định luật 2: đường nối vệ tinh với Trái Đất quét những diện tích bằng nhau trong những khoảng thời gian bằng nhau, nên vệ tinh nhanh nhất khi gần Trái Đất nhất. '
      'Định luật 3: bình phương chu kỳ tỉ lệ với lập phương bán trục lớn.\n\n'
      'Lưu ý: slide viết định luật 3 với H, nhưng nó đúng cho bán trục lớn, tức bán kính Trái Đất cộng độ cao khi quỹ đạo tròn. Nhận xét cuối slide: chu kỳ và độ cao không độc lập.', v=3,
      why=('The period of a sun-synchronous satellite (about 100 minutes) and the altitude of a geostationary one, about 36 000 km (35 786 km exactly), both follow from this single law.',
           'Chu kỳ của vệ tinh đồng bộ mặt trời (khoảng 100 phút) và độ cao của vệ tinh địa tĩnh, khoảng 36 000 km (chính xác là 35 786 km), đều suy ra từ một định luật này.'),
      eq=['kepler3'],
      ex=[E('Find the period of a satellite on a circular orbit 800 km above the Earth, with Earth radius 6371 km and gravitational parameter\n\n'
            r'$$\mu=3.986\times10^{14}\,\mathrm{m^{3}\,s^{-2}}$$',
            'Tìm chu kỳ của vệ tinh trên quỹ đạo tròn cao 800 km so với mặt đất, với bán kính Trái Đất 6371 km và tham số hấp dẫn\n\n'
            r'$$\mu=3.986\times10^{14}\,\mathrm{m^{3}\,s^{-2}}$$',
            r'T=2\pi\sqrt{\frac{a^{3}}{\mu}}=6040\,\mathrm{s}\approx100.7\,\mathrm{min}',
            'The semi-major axis is the Earth radius plus the altitude:\n\n'
            r'$$a=6371+800=7171\,\mathrm{km}=7.171\times10^{6}\,\mathrm{m}$$' '\n\n'
            'Cube it and divide by μ:\n\n'
            r'$$\frac{a^{3}}{\mu}=\frac{3.688\times10^{20}}{3.986\times10^{14}}=9.25\times10^{5}\,\mathrm{s^{2}}$$' '\n\n'
            'The square root is 962 s; multiplying by 2π gives\n\n'
            r'$$T=2\pi\times962=6044\,\mathrm{s}=100.7\,\mathrm{min}$$',
            'Bán trục lớn bằng bán kính Trái Đất cộng độ cao:\n\n'
            r'$$a=6371+800=7171\,\mathrm{km}=7.171\times10^{6}\,\mathrm{m}$$' '\n\n'
            'Lập phương nó rồi chia cho μ:\n\n'
            r'$$\frac{a^{3}}{\mu}=\frac{3.688\times10^{20}}{3.986\times10^{14}}=9.25\times10^{5}\,\mathrm{s^{2}}$$' '\n\n'
            'Căn bậc hai là 962 s; nhân 2π được\n\n'
            r'$$T=2\pi\times962=6044\,\mathrm{s}=100.7\,\mathrm{min}$$',
            chk='close(2*pi*sqrt((R_EARTH+800e3)**3/MU_EARTH)/60, 100.7, 0.1)'),
         E('If the period of a circular orbit is doubled, by what factor does the semi-major axis grow?',
           'Nếu chu kỳ của quỹ đạo tròn tăng gấp đôi thì bán trục lớn tăng bao nhiêu lần?',
           r'\frac{a_2}{a_1}=\left(\frac{T_2}{T_1}\right)^{2/3}=2^{2/3}=1.587',
           'Kepler’s third law says that the square of the period is proportional to the cube of the axis, so\n\n'
           r'$$T^{2}\propto a^{3}\quad\Rightarrow\quad a\propto T^{2/3}$$' '\n\n'
           'Doubling the period multiplies the axis by\n\n'
           r'$$2^{2/3}=1.587$$' '\n\n'
           'that is, the axis grows by 59 percent.',
           'Định luật Kepler ba nói bình phương chu kỳ tỉ lệ với lập phương bán trục, nên\n\n'
           r'$$T^{2}\propto a^{3}\quad\Rightarrow\quad a\propto T^{2/3}$$' '\n\n'
           'Chu kỳ tăng gấp đôi thì bán trục nhân với\n\n'
           r'$$2^{2/3}=1.587$$' '\n\n'
           'tức là bán trục tăng 59 phần trăm.',
           chk='close(2**(2/3), 1.587, 0.001)'),
         E('Why does the second law make a satellite move fastest when it is closest to the Earth?',
           'Vì sao định luật hai làm vệ tinh chạy nhanh nhất khi gần Trái Đất nhất?',
           ('The line to the Earth must sweep the same area per unit time; near the Earth the line is short, so the satellite must cover more arc length per second.',
            'Đường nối tới Trái Đất phải quét cùng một diện tích mỗi đơn vị thời gian; ở gần Trái Đất đường này ngắn nên vệ tinh phải đi được cung dài hơn mỗi giây.'),
           'Area swept per second is half the distance times the speed across the line. Constant area rate with a short distance means a high speed.',
           'Diện tích quét mỗi giây bằng một nửa khoảng cách nhân với tốc độ vuông góc với đường nối. Tốc độ quét không đổi với khoảng cách ngắn nghĩa là tốc độ lớn.')]),
    S(12, ('The six orbital elements', 'Sáu yếu tố quỹ đạo'),
      'Six numbers describe an orbit in space, plus the repeat period. The semi-major axis a fixes the size and the eccentricity e the shape. '
      'The inclination i is the tilt of the orbital plane to the equator; the longitude of the ascending node places the plane in space; the argument of periapsis says where the closest point lies in that plane; and the mean anomaly at epoch says where the satellite is at a reference time.\n\n'
      'Note: the slide prints the Greek letter Ω for both the ascending node and the argument of periapsis; the second one is normally written with a small omega.',
      'Sáu con số mô tả một quỹ đạo trong không gian, cộng với chu kỳ lặp lại. Bán trục lớn a quyết định kích thước và độ lệch tâm e quyết định hình dạng. '
      'Độ nghiêng i là góc nghiêng của mặt phẳng quỹ đạo so với xích đạo; kinh độ điểm nút lên đặt mặt phẳng trong không gian; đối số cận điểm cho biết điểm gần nhất nằm ở đâu trong mặt phẳng đó; và dị thường trung bình tại thời điểm gốc cho biết vệ tinh ở đâu vào lúc tham chiếu.\n\n'
      'Lưu ý: slide in chữ Hy Lạp Ω cho cả điểm nút lên và đối số cận điểm; chữ thứ hai thường được viết bằng omega nhỏ.', v=2,
      ex=[E('Which elements describe the size and the shape of the orbit, and which one describes its tilt with respect to the equator?',
            'Yếu tố nào mô tả kích thước và hình dạng quỹ đạo, yếu tố nào mô tả độ nghiêng so với xích đạo?',
            ('Size: semi-major axis a. Shape: eccentricity e. Tilt: inclination i.', 'Kích thước: bán trục lớn a. Hình dạng: độ lệch tâm e. Độ nghiêng: góc nghiêng i.'),
            'The other three elements place the orbit and the satellite: the ascending node, the argument of periapsis and the mean anomaly.',
            'Ba yếu tố còn lại định vị quỹ đạo và vệ tinh: điểm nút lên, đối số cận điểm và dị thường trung bình.')]),
    S(13, ('Names of satellite orbits', 'Tên các quỹ đạo vệ tinh'),
      'The table on the left classifies orbits by shape (circular, elliptic), by inclination (equatorial, slant, polar), by period (Earth-synchronous, sun-synchronous) and by recurrence. '
      'The three families of Earth-observation orbits are geosynchronous, sun-synchronous and near-equatorial low-inclination. '
      'A geostationary satellite stays above one point of the equator at about 36 000 km (35 786 km exactly; the slide rounds it to 35 800 km). A sun-synchronous orbit is near polar and crosses the equator at the same local solar time every day, so the illumination is similar from one pass to the next; the swath is the strip seen on each pass.',
      'Bảng bên trái phân loại quỹ đạo theo hình dạng (tròn, elip), theo độ nghiêng (xích đạo, xiên, cực), theo chu kỳ (đồng bộ Trái Đất, đồng bộ Mặt Trời) và theo tính lặp lại. '
      'Ba họ quỹ đạo quan sát Trái Đất là địa đồng bộ, đồng bộ Mặt Trời và quỹ đạo gần xích đạo nghiêng thấp. '
      'Vệ tinh địa tĩnh đứng yên trên một điểm của xích đạo ở độ cao khoảng 36 000 km (chính xác là 35 786 km; slide làm tròn thành 35 800 km). Quỹ đạo đồng bộ Mặt Trời gần như đi qua hai cực và cắt xích đạo vào cùng một giờ mặt trời địa phương mỗi ngày, nên ánh sáng giống nhau giữa các lần bay qua; dải quét là dải mặt đất thấy được trong mỗi lần bay qua.', v=3,
      ex=[E('A geostationary satellite has a period of one sidereal day, 86 164 s. Find its semi-major axis and its altitude above the equator (equatorial radius 6378 km).',
            'Vệ tinh địa tĩnh có chu kỳ một ngày thiên văn, 86 164 s. Tìm bán trục lớn và độ cao trên xích đạo của nó (bán kính xích đạo 6378 km).',
            r'\begin{aligned}a&=\left(\frac{\mu T^{2}}{4\pi^{2}}\right)^{1/3}=42\,164\,\mathrm{km}\\ h&=a-R=35\,786\,\mathrm{km}\end{aligned}',
            'From Kepler’s third law:\n\n'
            r'$$a^{3}=\frac{\mu T^{2}}{4\pi^{2}}$$' '\n\n'
            'With the period of one sidereal day:\n\n'
            r'$$T=86\,164\,\mathrm{s},\qquad T^{2}=7.425\times10^{9}\,\mathrm{s^{2}},\qquad 4\pi^{2}=39.48$$' '\n\n'
            'so\n\n'
            r'$$a^{3}=\frac{3.986\times10^{14}\times7.425\times10^{9}}{39.48}=7.497\times10^{22}\,\mathrm{m^{3}}\quad\Rightarrow\quad a=4.2164\times10^{7}\,\mathrm{m}$$' '\n\n'
            'Subtract the radius 6378 km:\n\n'
            r'$$h=a-R=42\,164-6378=35\,786\,\mathrm{km}$$' '\n\n'
            'which the slide rounds to 35 800 km.',
            'Từ định luật Kepler ba:\n\n'
            r'$$a^{3}=\frac{\mu T^{2}}{4\pi^{2}}$$' '\n\n'
            'Với chu kỳ một ngày thiên văn:\n\n'
            r'$$T=86\,164\,\mathrm{s},\qquad T^{2}=7.425\times10^{9}\,\mathrm{s^{2}},\qquad 4\pi^{2}=39.48$$' '\n\n'
            'nên\n\n'
            r'$$a^{3}=\frac{3.986\times10^{14}\times7.425\times10^{9}}{39.48}=7.497\times10^{22}\,\mathrm{m^{3}}\quad\Rightarrow\quad a=4.2164\times10^{7}\,\mathrm{m}$$' '\n\n'
            'Trừ bán kính 6378 km:\n\n'
            r'$$h=a-R=42\,164-6378=35\,786\,\mathrm{km}$$' '\n\n'
            'slide làm tròn thành 35 800 km.',
            chk=['close((MU_EARTH*(86164.0/(2*pi))**2)**(1/3)/1e3, 42164, 2)', 'close((MU_EARTH*(86164.0/(2*pi))**2)**(1/3)/1e3-6378.137, 35786, 2)']),
         E('Why is a sun-synchronous orbit well suited to ocean-colour sensors?',
           'Vì sao quỹ đạo đồng bộ Mặt Trời phù hợp với cảm biến màu đại dương?',
           ('It passes at the same local solar time every day, so the Sun’s height is similar from day to day and images can be compared; its near-polar track covers almost the whole globe.',
            'Nó đi qua vào cùng giờ mặt trời địa phương mỗi ngày nên độ cao Mặt Trời tương tự từ ngày này sang ngày khác, ảnh so sánh được; đường bay gần cực phủ hầu như toàn cầu.'),
           'Ocean colour needs sunlight and a stable geometry (page 2). A fixed local time gives both.',
           'Màu đại dương cần ánh sáng mặt trời và hình học ổn định (trang 2). Giờ địa phương cố định cho cả hai.')]),
    S(14, ('Classification of sensors', 'Phân loại cảm biến'),
      'The tree sorts instruments by three questions: does it carry its own source (passive or active), does it scan, and does it form an image. '
      'Passive imaging scanners such as the optical mechanical scanner give ocean-colour images; active non-imaging instruments such as the microwave altimeter give profiles of height; active imaging instruments such as radars with synthetic aperture give images of the sea state.\n\n'
      'Follow one path through the tree, for example Sensor, Passive, Scanning, Imaging, Object plane scanning, Optical mechanical scanner.',
      'Cây phân loại sắp xếp thiết bị theo ba câu hỏi: nó có nguồn riêng không (thụ động hay chủ động), nó có quét không, và nó có tạo ảnh không. '
      'Máy quét ảnh thụ động như máy quét cơ quang cho ảnh màu đại dương; thiết bị chủ động không tạo ảnh như máy đo cao vi sóng cho mặt cắt độ cao; thiết bị chủ động tạo ảnh như radar khẩu độ tổng hợp cho ảnh trạng thái mặt biển.\n\n'
      'Thử đi theo một nhánh của cây, ví dụ Sensor, Passive, Scanning, Imaging, Object plane scanning, Optical mechanical scanner.', v=2,
      ex=[E('Place a radar altimeter, an ocean-colour scanner and a camera on the classification tree.',
            'Đặt máy đo cao radar, máy quét màu đại dương và máy ảnh vào cây phân loại.',
            ('Radar altimeter: active, non-scanning, non-imaging. Ocean-colour scanner: passive, scanning, imaging. Camera: passive, non-scanning, imaging.',
             'Máy đo cao radar: chủ động, không quét, không tạo ảnh. Máy quét màu đại dương: thụ động, quét, tạo ảnh. Máy ảnh: thụ động, không quét, tạo ảnh.'),
            'Ask the three questions in order: own source? scans? image?',
            'Hỏi ba câu theo thứ tự: có nguồn riêng không? có quét không? có tạo ảnh không?')]),
    S(15, ('Passive and active sensors', 'Cảm biến thụ động và chủ động'),
      'A passive sensor measures energy that is naturally emitted, reflected or transmitted by the target; the Sun is generally the source. An active sensor sends its own energy, as radar, lidar and scatterometers do, so it can work at night and through clouds. '
      'A sensor that records only reflected sunlight can image only the sunlit side of the Earth.\n\n'
      'Note: the slide says that some passive sensors work at night "in the near infrared". At night there is no reflected sunlight in the near infrared; what a passive sensor can use at night is the thermal infrared and microwave radiation that the Earth itself emits.',
      'Cảm biến thụ động đo năng lượng do mục tiêu tự phát, phản xạ hoặc truyền qua; nguồn thường là Mặt Trời. Cảm biến chủ động tự phát năng lượng, như radar, lidar và máy đo tán xạ, nên làm việc được ban đêm và xuyên mây. '
      'Cảm biến chỉ ghi ánh sáng mặt trời phản xạ thì chỉ chụp được phía Trái Đất đang có nắng.\n\n'
      'Lưu ý: slide nói một số cảm biến thụ động làm việc ban đêm “ở cận hồng ngoại”. Ban đêm không có ánh sáng mặt trời phản xạ ở cận hồng ngoại; thứ cảm biến thụ động dùng được ban đêm là hồng ngoại nhiệt và vi sóng do chính Trái Đất phát ra.', v=3,
      ex=[E('Which kind of sensor can observe the sea at night under clouds, and which can not?',
            'Loại cảm biến nào quan sát được mặt biển ban đêm dưới mây và loại nào không?',
            ('A radar (active, microwave) can; a visible or near-infrared scanner can not, because there is no sunlight and clouds block those wavelengths.',
             'Radar (chủ động, vi sóng) làm được; máy quét khả kiến hoặc cận hồng ngoại thì không, vì không có ánh sáng mặt trời và mây chắn các bước sóng đó.'),
            'Active sensors bring their own energy and microwaves cross clouds (page 8). Ocean-colour bands need the Sun.',
            'Cảm biến chủ động mang theo năng lượng và vi sóng xuyên được mây (trang 8). Các băng màu đại dương cần Mặt Trời.')]),
    S(16, ('Whiskbroom and pushbroom scanners', 'Máy quét chổi quét và chổi đẩy'),
      'The whiskbroom scanner builds a two-dimensional image from the motion of the platform and a rotating mirror that sweeps across the track, one pixel at a time. '
      'The pushbroom scanner has no moving mirror: a linear array of solid-state detectors records a whole line of the image at once, and the motion of the platform pushes the line forward.\n\n'
      'The pushbroom can integrate light for longer on each pixel and has no moving parts; the price is that thousands of detectors must be calibrated against each other.',
      'Máy quét chổi quét tạo ảnh hai chiều nhờ chuyển động của nền tảng và một gương quay quét ngang đường bay, từng điểm ảnh một. '
      'Máy quét chổi đẩy không có gương chuyển động: một dãy tuyến tính các detector bán dẫn ghi cả một dòng ảnh cùng lúc, và chuyển động của nền tảng đẩy dòng đó tiến lên.\n\n'
      'Chổi đẩy có thể tích lũy ánh sáng lâu hơn cho mỗi điểm ảnh và không có bộ phận chuyển động; cái giá là phải hiệu chuẩn hàng nghìn detector với nhau.', v=3,
      ex=[E('A pushbroom sensor has 6000 detectors, each seeing 30 m on the ground, on a platform moving at 6.8 km/s over the ground. Find the swath width and the time available for each line.',
            'Một cảm biến chổi đẩy có 6000 detector, mỗi detector nhìn 30 m trên mặt đất, nền tảng chuyển động 6,8 km/s so với mặt đất. Tìm bề rộng dải quét và thời gian cho mỗi dòng ảnh.',
            r'\begin{aligned}\text{swath}&=6000\times30\,\mathrm{m}=180\,\mathrm{km}\\ t_{\mathrm{line}}&=\frac{30\,\mathrm{m}}{6.8\,\mathrm{km\,s^{-1}}}=4.4\,\mathrm{ms}\end{aligned}',
            'One line covers 6000 pixels of 30 m:\n\n'
            r'$$\text{swath}=6000\times30\,\mathrm{m}=180\,000\,\mathrm{m}=180\,\mathrm{km}$$' '\n\n'
            'The platform advances one pixel (30 m) while a line is recorded:\n\n'
            r'$$t_{\mathrm{line}}=\frac{30\,\mathrm{m}}{6800\,\mathrm{m\,s^{-1}}}=0.00441\,\mathrm{s}$$',
            'Một dòng phủ 6000 điểm ảnh 30 m:\n\n'
            r'$$\text{swath}=6000\times30\,\mathrm{m}=180\,000\,\mathrm{m}=180\,\mathrm{km}$$' '\n\n'
            'Nền tảng tiến một điểm ảnh (30 m) trong lúc ghi một dòng:\n\n'
            r'$$t_{\mathrm{line}}=\frac{30\,\mathrm{m}}{6800\,\mathrm{m\,s^{-1}}}=0.00441\,\mathrm{s}$$',
            chk=['close(6000*30/1000, 180)', 'close(30/6800*1000, 4.41, 0.01)'])]),
    S(17, ('Spatial, temporal, spectral and radiometric resolution', 'Độ phân giải không gian, thời gian, phổ và bức xạ'),
      'Four resolutions describe a sensor. Spatial resolution is the pixel size on the ground, the instantaneous field of view times the altitude. Temporal resolution is how often the same place is observed again. '
      'Spectral resolution is the width of the channels. Radiometric resolution is the number of levels into which the signal is divided, set by the number of bits.\n\n'
      'The right margin of the slide is cut; the temporal resolution line reads in full: "repetitive coverage of the ground by the platform".',
      'Bốn loại độ phân giải mô tả một cảm biến. Độ phân giải không gian là kích thước điểm ảnh trên mặt đất, bằng góc nhìn tức thời nhân với độ cao. Độ phân giải thời gian là tần suất quan sát lại cùng một nơi. '
      'Độ phân giải phổ là độ rộng của các kênh. Độ phân giải bức xạ là số mức mà tín hiệu được chia, do số bit quyết định.\n\n'
      'Lề phải của slide bị cắt; dòng độ phân giải thời gian đầy đủ là: “việc nền tảng lặp lại phủ cùng một vùng mặt đất”.', v=3,
      eq=['gsd'],
      ex=[E('A sensor at 705 km altitude has an instantaneous field of view of 42.5 microradians. What is its ground resolution?',
            'Một cảm biến ở độ cao 705 km có góc nhìn tức thời 42,5 microradian. Độ phân giải mặt đất của nó là bao nhiêu?',
            r'\mathrm{GSD}=\mathrm{IFOV}\times h=42.5\times10^{-6}\times705\times10^{3}\,\mathrm{m}=30\,\mathrm{m}',
            'Multiply the angle in radians by the altitude in metres:\n\n'
            r'$$\mathrm{GSD}=42.5\times10^{-6}\times705\,000\,\mathrm{m}=29.96\,\mathrm{m}$$' '\n\n'
            'about 30 m.',
            'Nhân góc tính bằng radian với độ cao tính bằng mét:\n\n'
            r'$$\mathrm{GSD}=42.5\times10^{-6}\times705\,000\,\mathrm{m}=29.96\,\mathrm{m}$$' '\n\n'
            'khoảng 30 m.',
            chk='close(42.5e-6*705e3, 29.96, 0.01)'),
         E('How many levels can a 12-bit detector distinguish, and how many an 8-bit detector?',
           'Một detector 12 bit phân biệt được bao nhiêu mức, và detector 8 bit được bao nhiêu?',
           r'2^{12}=4096,\qquad 2^{8}=256',
           'Each extra bit doubles the number of levels, so for n bits\n\n'
           r'$$N=2^{n}$$',
           'Mỗi bit thêm vào làm số mức gấp đôi, nên với n bit\n\n'
           r'$$N=2^{n}$$',
           chk=['2**12 == 4096', '2**8 == 256']),
         E('Why can a geostationary satellite have a very fine temporal resolution but a coarse spatial one?',
           'Vì sao vệ tinh địa tĩnh có độ phân giải thời gian rất mịn nhưng độ phân giải không gian thô?',
           ('It stares at the same disc, so it can repeat every few minutes; but it is at 36 000 km, so the ground pixel is the IFOV times a very large altitude.',
            'Nó nhìn chằm chằm vào cùng một đĩa Trái Đất nên lặp lại sau vài phút; nhưng nó ở độ cao 36 000 km nên điểm ảnh mặt đất bằng IFOV nhân với độ cao rất lớn.'),
           'The ground pixel is\n\n'
           r'$$\mathrm{GSD}=\mathrm{IFOV}\times h$$' '\n\n'
           'so for the same IFOV, 50 times the altitude gives a 50 times larger pixel.',
           'Điểm ảnh mặt đất là\n\n'
           r'$$\mathrm{GSD}=\mathrm{IFOV}\times h$$' '\n\n'
           'nên với cùng IFOV, độ cao lớn gấp 50 lần thì điểm ảnh lớn gấp 50 lần.')]),
    S(18, ('Finding the trade-off', 'Tìm sự đánh đổi'),
      'A sensor cannot have everything. A high spatial resolution means a small IFOV, which collects less energy and so lowers the radiometric resolution. '
      'To keep both a small pixel and a good radiometric resolution the detector must collect light over a wider range of wavelengths, which lowers the spectral resolution. '
      'This is why ocean-colour sensors use pixels of a few hundred metres to a kilometre, with narrow bands, while land sensors use pixels of tens of metres with wide bands.',
      'Một cảm biến không thể có mọi thứ. Độ phân giải không gian cao nghĩa là IFOV nhỏ, thu ít năng lượng hơn nên làm giảm độ phân giải bức xạ. '
      'Để giữ cả điểm ảnh nhỏ lẫn độ phân giải bức xạ tốt, detector phải thu ánh sáng trên dải bước sóng rộng hơn, điều này làm giảm độ phân giải phổ. '
      'Vì vậy cảm biến màu đại dương dùng điểm ảnh vài trăm mét đến một kilômét với các băng hẹp, còn cảm biến đất liền dùng điểm ảnh hàng chục mét với các băng rộng.', v=2,
      ex=[E('Explain in three steps why a sensor with 30 m pixels and narrow 10 nm bands would have a poor signal-to-noise ratio over the ocean.',
            'Giải thích trong ba bước vì sao cảm biến có điểm ảnh 30 m và băng hẹp 10 nm sẽ có tỉ số tín hiệu trên nhiễu kém trên đại dương.',
            ('Small pixel: little area; narrow band: little spectrum; the sea is dark: the signal is weak (about 10 percent of what reaches the sensor), so the noise dominates.',
             'Điểm ảnh nhỏ: ít diện tích; băng hẹp: ít phổ; biển tối: tín hiệu yếu (khoảng 10 phần trăm lượng tới cảm biến), nên nhiễu chiếm ưu thế.'),
            'Collected energy is proportional to area, bandwidth and exposure time. The page 21 remark that the water signal is only about 10 percent of the total makes it worse.',
            'Năng lượng thu tỉ lệ với diện tích, độ rộng băng và thời gian phơi sáng. Ghi chú ở trang 21 rằng tín hiệu nước chỉ khoảng 10 phần trăm tổng càng làm tình hình xấu hơn.')]),
]
