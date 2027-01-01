# -*- coding: utf-8 -*-
"""Walkthrough MO7: Marine Optics slides 85-104 (new platforms: ships, profiling floats and gliders)."""
from walk_lib import S, E

LECTURE = dict(
    title=('New platforms: ships, profiling floats and gliders', 'Nền tảng mới: tàu, phao profiling và glider'),
    intro=('Slides 85 to 104 open part III of the lecture, "Towards new platforms". The ocean is critically undersampled (Munk, 2000); ships, the Floating Instrument Platform FLIP and coastal observatories give precise but sparse data; '
           'the profiling float and the glider, equipped with bio-optical sensors, increase the spatio-temporal coverage. Slide 101 lists seven contributions of autonomous platforms, and slides 102 to 104 give three examples: '
           'sampling under clouds, the winter bloom of the South Pacific gyre and the backscattering signature of an eddy. Plan: slides 85–92 in 20 minutes, slides 93–100 in 20 minutes, slides 101–104 (core) in 20 minutes.',
           'Các slide 85 đến 104 mở phần III của bài, “Hướng tới các nền tảng mới”. Đại dương bị lấy mẫu thiếu nghiêm trọng (Munk, 2000); tàu, Bệ thiết bị nổi FLIP và các đài quan sát ven bờ cho dữ liệu chính xác nhưng thưa; '
           'phao profiling và glider, được trang bị cảm biến quang sinh học, làm tăng phạm vi không–thời gian. Slide 101 liệt kê bảy đóng góp của các nền tảng tự hành, và slide 102 đến 104 cho ba ví dụ: '
           'lấy mẫu dưới mây, đợt nở hoa mùa đông của hoàn lưu Nam Thái Bình Dương và dấu hiệu tán xạ ngược của một xoáy. Kế hoạch dạy: slide 85–92 trong 20 phút, slide 93–100 trong 20 phút, slide 101–104 (trọng tâm) trong 20 phút.'),
    books='Munk (2000); Claustre et al. (2011); Taylor et al. (Ocean Optics 2006); Boss et al. (2008); Ocean Optics Web Book: platforms',
)

SLIDES = [
    S(85, ('The ocean is critically undersampled', 'Đại dương bị lấy mẫu thiếu nghiêm trọng'),
      'Part III of the lecture, "Towards new platforms". The slide quotes Munk (2000): "if I were to choose a single phrase for the first century of modern oceanography, it would be a century of undersampling". '
      'The pictures show the classical means: a small rowing boat with a sampler, an oceanographic ship (a French research vessel), and a rosette of sampling bottles being lowered.',
      'Phần III của bài, “Hướng tới các nền tảng mới”. Slide trích Munk (2000): “nếu phải chọn một cụm từ cho thế kỷ đầu của hải dương học hiện đại, đó sẽ là một thế kỷ lấy mẫu thiếu”. '
      'Các ảnh cho thấy các phương tiện cổ điển: một chiếc thuyền chèo nhỏ với dụng cụ lấy mẫu, một con tàu hải dương học (tàu nghiên cứu Pháp), và một giàn chai lấy mẫu đang được thả xuống.', v=2,
      ex=[E('Link this quotation with slide 4: which number of that slide illustrates the undersampling?',
            'Nối câu trích này với slide 4: con số nào ở slide đó minh họa sự lấy mẫu thiếu?',
            ('About half a million field data points of transparency and chlorophyll in a century, against about half a million observations of SeaWiFS every 30 seconds.',
             'Khoảng nửa triệu điểm dữ liệu thực địa về độ trong và chlorophyll trong một thế kỷ, so với khoảng nửa triệu quan trắc của SeaWiFS mỗi 30 giây.'),
            'See the exercise of slide 4.', 'Xem bài tập của slide 4.', kind='concept')]),
    S(86, ('The research ship and the rosette', 'Tàu nghiên cứu và giàn chai lấy mẫu'),
      'A collage: a research vessel, a rosette sampler with its bottles in the blue water and a scene on the deck of a small boat with a shipboard laboratory. The big picture shows the rosette just under the surface, with a stream of bubbles. '
      'The slide is illustrative: the ship and the rosette give precise and complete measurements at a point.',
      'Ảnh ghép: một tàu nghiên cứu, một giàn lấy mẫu với các chai trong nước xanh và một cảnh trên boong một chiếc thuyền nhỏ với phòng thí nghiệm trên tàu. Ảnh lớn cho thấy giàn chai ngay dưới mặt nước, với một dòng bọt khí. '
      'Slide mang tính minh họa: tàu và giàn chai cho các phép đo chính xác và đầy đủ tại một điểm.', v=1,
      ex=[E('A research ship steams at 10 knots (1 knot is 1.852 km/h). How long does it need to cross 1000 km, and how far does it go in one day? (Illustration of ship sampling; the numbers are not on the slide.)',
            'Một tàu nghiên cứu chạy 10 hải lý/giờ (1 hải lý/giờ bằng 1,852 km/h). Tàu cần bao lâu để đi 1000 km và đi được bao xa trong một ngày? (Minh họa việc lấy mẫu bằng tàu; các số không có trên slide.)',
            r'\begin{aligned}t&=\frac{1000}{18.52}=54\,\mathrm{h}\\ d&=18.52\times24=444\,\mathrm{km}\ \text{per day}\end{aligned}',
            '10 knots is 18.52 km/h, so, without stopping for stations, the time needed for 1000 km and the distance covered in one day are\n\n' r'$$\begin{aligned}t&=\frac{1000}{18.52}=54.0\,\mathrm{h}=2.25\,\mathrm{days}\\ d&=18.52\times24=444\,\mathrm{km}\end{aligned}$$' '\n\nA satellite swath of 1000 km is imaged in a fraction of a second.',
            '10 hải lý/giờ là 18,52 km/h nên, chưa kể dừng ở các trạm, thời gian cần cho 1000 km và quãng đường đi được trong một ngày là\n\n' r'$$\begin{aligned}t&=\frac{1000}{18.52}=54.0\,\mathrm{h}=2.25\,\mathrm{days}\\ d&=18.52\times24=444\,\mathrm{km}\end{aligned}$$' '\n\nMột dải quét vệ tinh 1000 km được chụp trong một phần giây.',
            chk=['close(1000/18.52, 54.0, 0.05)', 'close(18.52*24, 444.5, 0.1)'])]),
    S(87, ('Lowering instruments from the ship', 'Thả thiết bị từ tàu'),
      'A large photograph of three people handling a frame of instruments at the side of a ship, with a small inset of the CTD rosette coming out of the water and under the water surface; the caption says CTD means conductivity, temperature, depth. '
      'The slide shows the practical side of ship work: heavy instruments are lowered by crane, station after station.',
      'Một ảnh lớn ba người thao tác một khung thiết bị ở mạn tàu, với hình nhỏ giàn CTD đang ra khỏi nước và dưới mặt nước; chú thích nói CTD là độ dẫn, nhiệt độ, độ sâu. '
      'Slide cho thấy mặt thực tế của công việc trên tàu: các thiết bị nặng được thả bằng cần cẩu, hết trạm này đến trạm khác.', v=1),
    S(88, ('The CTD profile on the screen and the rosette on deck', 'Mặt cắt CTD trên màn hình và giàn chai trên boong'),
      'A computer screen showing vertical profiles (temperature, salinity and other curves against depth) during a CTD cast, a team handling the rosette on deck and a view from above of a circular rosette with its bottles. '
      'The profiles are read in real time and the bottles are closed at chosen depths to take water.',
      'Một màn hình máy tính hiển thị các mặt cắt thẳng đứng (nhiệt độ, độ mặn và các đường khác theo độ sâu) trong một lần thả CTD, một nhóm xử lý giàn chai trên boong và một góc nhìn từ trên xuống của giàn chai tròn với các chai. '
      'Các mặt cắt được đọc theo thời gian thực và các chai được đóng ở những độ sâu chọn để lấy nước.', v=1),
    S(89, ('Laboratory work on board: filtering samples', 'Làm việc phòng thí nghiệm trên tàu: lọc mẫu'),
      'A scientist filters water samples in the shipboard laboratory, with bottles, filtration funnels and foil-wrapped filters. This is where, for example, the chlorophyll (HPLC or fluorometric) and the particulate absorption on filters (slide 35) are prepared.',
      'Một nhà khoa học lọc các mẫu nước trong phòng thí nghiệm trên tàu, với các chai, phễu lọc và màng lọc bọc giấy bạc. Đây là nơi chuẩn bị, chẳng hạn, chlorophyll (HPLC hoặc huỳnh quang kế) và hấp thụ của hạt trên màng lọc (slide 35).', v=1,
      ex=[E('Give two measurements of the lecture that need filters prepared on board.',
            'Nêu hai phép đo của bài giảng cần màng lọc chuẩn bị trên tàu.',
            ('The particulate absorption measured on filters (Kishino technique, slide 35) and the chlorophyll or pigment concentration (HPLC); also the 0.2 µm filtration used to separate CDOM (slides 12 and 61).',
             'Hấp thụ của hạt đo trên màng lọc (kỹ thuật Kishino, slide 35) và nồng độ chlorophyll hoặc sắc tố (HPLC); ngoài ra là lọc 0,2 µm dùng để tách CDOM (slide 12 và 61).'),
            'Look for the words "filters" in earlier slides.', 'Tìm chữ “filters” ở các slide trước.', kind='concept')]),
    S(90, ('Deploying an instrument frame and a hand-held measurement', 'Thả một khung thiết bị và một phép đo cầm tay'),
      'Left: a metal frame with instruments hanging in clear green-blue water from a cable. Right: a person on the deck of a ship, with a safety helmet and a life jacket, holding a small instrument to the sky or to the sea. '
      'The two pictures illustrate the in-water and above-water measurements (compare slide 17 of the IOP–AOP lecture).',
      'Trái: một khung kim loại có thiết bị treo trong nước xanh lam–lục trong suốt bằng một sợi cáp. Phải: một người trên boong tàu, đội mũ bảo hộ và mặc áo phao, cầm một thiết bị nhỏ hướng lên trời hoặc ra biển. '
      'Hai ảnh minh họa phép đo trong nước và phép đo trên mặt nước (so với slide 17 của bài IOP–AOP).', v=1),
    S(91, ('FLIP: the Floating Instrument Platform', 'FLIP: Bệ thiết bị nổi'),
      'Two photographs of R/P FLIP of the Scripps Institution of Oceanography. The caption says that FLIP is a 355-foot non-propelled research platform used to support a variety of oceanographic research projects; the second photograph shows it flipping from horizontal to vertical. '
      'It is a special platform: stable, because most of its length is under water, so instruments can be kept at fixed depths for long periods.',
      'Hai ảnh của R/P FLIP của Viện Hải dương học Scripps. Chú thích nói FLIP là một bệ nghiên cứu dài 355 foot không có động cơ đẩy dùng để hỗ trợ nhiều dự án nghiên cứu hải dương học; ảnh thứ hai cho thấy nó đang lật từ nằm ngang sang thẳng đứng. '
      'Đó là một bệ đặc biệt: ổn định vì phần lớn chiều dài chìm dưới nước, nên thiết bị có thể giữ ở các độ sâu cố định trong thời gian dài.', v=1,
      ex=[E('Convert the length of FLIP, 355 feet, to metres (1 ft is 0.3048 m).',
            'Đổi chiều dài của FLIP, 355 foot, sang mét (1 ft bằng 0,3048 m).',
            r'355\,\mathrm{ft}\times0.3048\,\mathrm{m\,ft^{-1}}=108.2\,\mathrm{m}',
            'In metres,\n\n' r'$$355\times0.3048=108.2\,\mathrm{m}$$' '\n\nThe "355-foot" of the caption is therefore a platform as long as a big ship.',
            'Tính ra mét,\n\n' r'$$355\times0.3048=108.2\,\mathrm{m}$$' '\n\n“355 foot” trong chú thích là một bệ dài như một con tàu lớn.',
            chk=['close(355*0.3048, 108.2, 0.05)'])]),
    S(92, ('A coastal observatory: the COOL system', 'Một đài quan sát ven bờ: hệ COOL'),
      'A schematic of the Rutgers coastal observatory (http://marine.rutgers.edu/cool): satellites (SeaWiFS, NOAA polar orbiters and others), aircraft, a helicopter, ships, moorings, AUV gliders under water, a field station and a control centre, with an inset map of New Jersey and the LEO-15 site. '
      'The message is that a coastal observatory combines many platforms, each covering different scales (compare the diagram of slide 2).',
      'Sơ đồ đài quan sát ven bờ của Rutgers (http://marine.rutgers.edu/cool): các vệ tinh (SeaWiFS, các vệ tinh quỹ đạo cực NOAA và khác), máy bay, trực thăng, tàu, các neo, glider AUV dưới nước, một trạm thực địa và một trung tâm điều khiển, với bản đồ nhỏ của New Jersey và địa điểm LEO-15. '
      'Thông điệp là một đài quan sát ven bờ kết hợp nhiều nền tảng, mỗi nền tảng phủ các thang khác nhau (so với sơ đồ ở slide 2).', v=2,
      ex=[E('Name four types of platform that appear in the schematic of the coastal observatory.',
            'Kể bốn loại nền tảng xuất hiện trong sơ đồ của đài quan sát ven bờ.',
            ('For example satellites, aircraft (or a helicopter), ships and boats, moorings and buoys, and underwater gliders (AUVs).',
             'Ví dụ vệ tinh, máy bay (hoặc trực thăng), tàu và thuyền, neo và phao, và glider dưới nước (AUV).'),
            'Read the drawing.', 'Đọc hình vẽ.', kind='concept')]),
    S(93, ('New autonomous vehicles: the profiling float and the glider', 'Phương tiện tự hành mới: phao profiling và glider'),
      'The title slide of the new platforms: two arrows point to a photograph of a float at the surface among ice floes and to a glider at the surface of the sea. '
      'Both are autonomous: they work for weeks to years without a ship, and are the subject of the next slides (float: slides 94–97; glider: slides 98–100).',
      'Slide tiêu đề của các nền tảng mới: hai mũi tên chỉ tới ảnh một float ở mặt nước giữa các tảng băng và một glider trên mặt biển. '
      'Cả hai đều tự hành: làm việc từ nhiều tuần tới nhiều năm không cần tàu, và là chủ đề của các slide tiếp theo (float: slide 94–97; glider: slide 98–100).', v=2,
      ex=[E('Which slides of the lecture present the float and which the glider?',
            'Những slide nào của bài giảng trình bày float và những slide nào trình bày glider?',
            ('The profiling float: slides 94–97 (and 104–105, 113–118 for Argo); the glider: slides 98–100 (and 107–112).',
             'Phao profiling: slide 94–97 (và 104–105, 113–118 cho Argo); glider: slide 98–100 (và 107–112).'),
            'Use the titles of the slides.', 'Dùng tiêu đề các slide.', kind='concept')]),
    S(94, ('The profiling float cycle', 'Chu kỳ của phao profiling'),
      'The drawing shows the cycle of a profiling float. At the surface it transmits its data to a satellite; it then submerges and sinks to 2000 m (the layers are marked at 1000 m and 2000 m), drifts, and rises to the surface while measuring temperature and salinity. '
      'A photograph shows a person holding a float, about as tall as a human (credit: Commonwealth of Australia 2004).\n\n'
      'The float is a vertical profiler: it gives profiles in depth at the position where the currents carry it.',
      'Hình vẽ cho thấy chu kỳ của một phao profiling. Ở mặt nước nó truyền dữ liệu lên vệ tinh; rồi chìm xuống 2000 m (các lớp được đánh dấu ở 1000 m và 2000 m), trôi, và nổi lên mặt nước trong khi đo nhiệt độ và độ mặn. '
      'Một ảnh cho thấy một người cầm một chiếc float, cao cỡ một người (nguồn: Commonwealth of Australia 2004).\n\n'
      'Float là một máy đo mặt cắt thẳng đứng: cho các mặt cắt theo độ sâu tại vị trí mà dòng chảy đưa nó tới.', v=3,
      ex=[E('A float rises from 2000 m to the surface at 0.10 m s⁻¹ (our assumption, typical order of magnitude). How long does the ascent last?',
            'Một float nổi từ 2000 m lên mặt nước với 0,10 m s⁻¹ (giả định của chúng ta, bậc độ lớn điển hình). Lần nổi kéo dài bao lâu?',
            r't=\frac{2000\,\mathrm{m}}{0.10\,\mathrm{m\,s^{-1}}}=20\,000\,\mathrm{s}=5.6\,\mathrm{h}',
            'The duration of the ascent is\n\n' r'$$t=\frac{2000}{0.10}=20\,000\,\mathrm{s}=5.56\,\mathrm{h}$$' '\n\nSuch a profile takes about six hours: the float measures slowly but for a long time, with no ship.',
            'Thời gian nổi là\n\n' r'$$t=\frac{2000}{0.10}=20\,000\,\mathrm{s}=5.56\,\mathrm{h}$$' '\n\nMột mặt cắt như vậy mất khoảng sáu giờ: float đo chậm nhưng lâu dài, không cần tàu.',
            chk=['close(2000/0.10/3600, 5.556, 0.001)']),
         E('Why does the float need to come to the surface at every cycle?',
           'Vì sao float cần nổi lên mặt nước ở mỗi chu kỳ?',
           ('To transmit its data by satellite to the shore and to be localised (the drawing shows the data transmission at the surface).',
            'Để truyền dữ liệu qua vệ tinh về bờ và để được định vị (hình vẽ cho thấy việc truyền dữ liệu ở mặt nước).'),
           'Look at the top of the drawing.', 'Nhìn phần trên của hình vẽ.', kind='concept')]),
    S(95, ('A float at sea', 'Một float trên biển'),
      'A photograph of a float in the water, slightly inclined with its top at the surface, and a research ship in the background. The slide is illustrative.',
      'Ảnh một chiếc float trong nước, hơi nghiêng với đỉnh ở mặt nước, và một tàu nghiên cứu ở phía sau. Slide mang tính minh họa.', v=1),
    S(96, ('Deployment of a float', 'Thả một float'),
      'The word "Deployment" heads a series of photographs: a float in its yellow transport box on deck, then lowered over the side of the ship on a cable and released in the water. '
      'One ship and a few hours are enough to put a float in the water; afterwards it works alone.',
      'Chữ “Deployment” (thả) đứng đầu một loạt ảnh: một float trong hộp vận chuyển màu vàng trên boong, rồi được thả qua mạn tàu bằng cáp và thả vào nước. '
      'Một con tàu và vài giờ là đủ để thả một float xuống nước; sau đó nó làm việc một mình.', v=1),
    S(97, ('The bio-optical profiling float', 'Phao profiling quang sinh học'),
      'The slide lists the sensors of a bio-optical profiling float, shown with its drawing and a photograph: a radiometer at 412, 490 and 532 nm; a transmissometer at 660 nm; a chlorophyll a fluorometer, a CDOM fluorometer and a backscattering meter at 555 nm. The red cross on the left photograph marks a configuration that is not the one described.\n\n'
      'These sensors measure, respectively, a light-field property (irradiance), c_p (which follows particle load, slide 66), the chlorophyll and the CDOM fluorescence (with quenching, slide 80) and b_bp (slide 62).',
      'Slide liệt kê các cảm biến của một phao profiling quang sinh học, kèm hình vẽ và ảnh: một máy đo bức xạ ở 412, 490 và 532 nm; một máy đo độ truyền qua ở 660 nm; một huỳnh quang kế chlorophyll a, một huỳnh quang kế CDOM và một máy đo tán xạ ngược ở 555 nm. Dấu gạch chéo đỏ ở ảnh bên trái đánh dấu một cấu hình không phải cấu hình được mô tả.\n\n'
      'Các cảm biến này đo lần lượt một tính chất của trường ánh sáng (độ rọi), c_p (theo lượng hạt, slide 66), chlorophyll và huỳnh quang CDOM (có dập tắt, slide 80) và b_bp (slide 62).', v=3,
      ex=[E('A transmissometer on the float has a path length of 0.25 m (our assumption) and c_p(660) of 0.05 m⁻¹. What transmission does it see, and what change of transmission corresponds to a change of c_p of 0.005 m⁻¹?',
            'Một máy đo độ truyền qua trên float có đường quang 0,25 m (giả định của chúng ta) và c_p(660) là 0,05 m⁻¹. Nó thấy độ truyền qua bao nhiêu, và thay đổi độ truyền qua nào ứng với thay đổi c_p 0,005 m⁻¹?',
            r'\begin{aligned}T&=e^{-0.05\times0.25}=0.9876\\ \Delta T&\approx T\,\Delta c\,\ell=0.0012\end{aligned}',
            'The transmission and its change are\n\n' r'$$\begin{aligned}T&=e^{-c_p\ell}=e^{-0.0125}=0.98758\\ \Delta c\,\ell&=0.005\times0.25=0.00125\\ \Delta T&\approx T\,\Delta c\,\ell=0.0012\ (0.12\,\%)\end{aligned}$$' '\n\nA change of 0.005 m⁻¹ changes the exponent by 0.00125, i.e. T by 0.0012. This shows why the drift and the calibration of a transmissometer must be controlled at the 0.1 % level to see a small c_p signal.',
            'Độ truyền qua và thay đổi của nó là\n\n' r'$$\begin{aligned}T&=e^{-c_p\ell}=e^{-0.0125}=0.98758\\ \Delta c\,\ell&=0.005\times0.25=0.00125\\ \Delta T&\approx T\,\Delta c\,\ell=0.0012\ (0.12\,\%)\end{aligned}$$' '\n\nThay đổi 0,005 m⁻¹ làm đổi số mũ 0,00125, tức T đổi 0,0012. Điều này cho thấy vì sao độ trôi và hiệu chuẩn của máy đo độ truyền qua phải được kiểm soát ở mức 0,1 % để thấy một tín hiệu c_p nhỏ.',
            chk=['close(exp(-0.05*0.25), 0.98758, 0.00001)', 'close(exp(-0.05*0.25)*0.005*0.25, 0.00123, 0.00001)']),
         E('Which two sensors of the float give a quantity related to the particles, and which one to the dissolved matter?',
           'Hai cảm biến nào của float cho đại lượng liên quan tới hạt, và cái nào cho vật chất hòa tan?',
           ('The transmissometer (660 nm) and the backscattering meter (555 nm) relate to the particles; the CDOM fluorometer relates to the dissolved matter. The chlorophyll fluorometer relates to phytoplankton.',
            'Máy đo độ truyền qua (660 nm) và máy đo tán xạ ngược (555 nm) liên quan tới hạt; huỳnh quang kế CDOM liên quan tới vật chất hòa tan. Huỳnh quang kế chlorophyll liên quan tới thực vật phù du.'),
           'Use the additivity of slide 19.', 'Dùng tính cộng ở slide 19.', kind='concept')]),
    S(98, ('The bio-optical glider', 'Glider quang sinh học'),
      'The slide labels the sensors on a glider: backscatter at two wavelengths and chlorophyll (and CDOM) fluorescence, downwelling irradiance at four wavelengths, upwelling radiance at four wavelengths, conductivity, temperature and pressure, and the oxygen concentration. '
      'Compared with the float of slide 97, the glider adds the radiance and oxygen and moves horizontally with its wings, so it can be steered.',
      'Slide ghi nhãn các cảm biến trên một glider: tán xạ ngược ở hai bước sóng và huỳnh quang chlorophyll (và CDOM), độ rọi hướng xuống ở bốn bước sóng, độ chói hướng lên ở bốn bước sóng, độ dẫn, nhiệt độ và áp suất, và nồng độ oxy. '
      'So với float ở slide 97, glider có thêm độ chói và oxy và di chuyển theo phương ngang nhờ cánh nên có thể điều khiển được.', v=3,
      ex=[E('Which two quantities of the glider, measured at four wavelengths each, allow a remote-sensing reflectance to be built in the water?',
            'Hai đại lượng nào của glider, mỗi đại lượng đo ở bốn bước sóng, cho phép dựng hệ số phản xạ viễn thám trong nước?',
            ('The upwelling radiance and the downwelling irradiance; their ratio is a reflectance (see the definition of R_rs in the IOP–AOP lecture).',
             'Độ chói hướng lên và độ rọi hướng xuống; tỉ số của chúng là một hệ số phản xạ (xem định nghĩa R_rs trong bài IOP–AOP).'),
            'Read the labels on the drawing.', 'Đọc các nhãn trên hình.', kind='concept')]),
    S(99, ('Gliders at the surface and under water', 'Glider ở mặt nước và dưới nước'),
      'Two photographs of yellow gliders: one floating at the surface with its tail fin up, another seen from below the surface. The slide is illustrative, with a credit to D. Luquet printed along the edge.',
      'Hai ảnh các glider màu vàng: một chiếc nổi ở mặt nước với vây đuôi dựng lên, chiếc khác nhìn từ dưới mặt nước lên. Slide mang tính minh họa, có ghi nguồn D. Luquet in dọc mép ảnh.', v=1),
    S(100, ('Glider missions', 'Các nhiệm vụ của glider'),
      'A collection: a small boat with a glider being handled, a glider track drawn as a white line on a colour map of the sea (which we read as the Mediterranean) and two photographs of gliders with fish swimming around them. The message is that gliders work in the open sea and even attract fish.',
      'Một bộ sưu tập: một thuyền nhỏ đang xử lý một glider, một quỹ đạo glider vẽ bằng đường trắng trên bản đồ màu của biển (mà ta đọc là Địa Trung Hải) và hai ảnh glider với cá bơi quanh. Thông điệp là glider làm việc ở biển khơi và còn thu hút cả cá.', v=1),
    S(101, ('Seven contributions of autonomous platforms', 'Bảy đóng góp của các nền tảng tự hành'),
      'The sentence at the top: by increasing the spatio-temporal coverage, autonomous platforms would support various scientific or operational activities. Seven items are listed: '
      '1 the extension of the satellite signal to the ocean interior; 2 the validation of several level-2 and level-3 products derived from ocean colour measurements; 3 the validation of two main kinds of bio-optical models of primary production, based on Chl a or on phytoplankton carbon; '
      '4 the validation of global circulation models coupled to global biogeochemical models with key variables; 5 the assimilation of data into future global biogeochemical operational models; 6 the extraction of statistical biogeochemical or bio-optical trends, with possible applications to climate sciences, from the dense databases; '
      'and 7 the identification of pattern processes in the ocean interior missed by ocean colour. On the page items 1, 3, 5 and 7 are black and items 2, 4 and 6 are grey; the lecturer does not explain this emphasis.',
      'Câu ở đầu: bằng cách tăng phạm vi không–thời gian, các nền tảng tự hành sẽ hỗ trợ nhiều hoạt động khoa học hoặc vận hành. Bảy mục được liệt kê: '
      '1 mở rộng tín hiệu vệ tinh vào bên trong đại dương; 2 kiểm định nhiều sản phẩm cấp 2 và cấp 3 suy ra từ đo màu đại dương; 3 kiểm định hai loại mô hình quang sinh học chính của sản xuất sơ cấp, dựa trên Chl a hoặc trên carbon thực vật phù du; '
      '4 kiểm định các mô hình hoàn lưu toàn cầu kết hợp với mô hình sinh địa hóa toàn cầu với các biến then chốt; 5 đồng hóa dữ liệu vào các mô hình sinh địa hóa vận hành toàn cầu (trong tương lai); 6 trích xuất các xu hướng thống kê sinh địa hóa hay quang sinh học, có thể ứng dụng cho khoa học khí hậu, từ các cơ sở dữ liệu dày đặc; '
      'và 7 nhận diện các quá trình theo mẫu ở bên trong đại dương mà màu đại dương bỏ sót. Trên trang các mục 1, 3, 5 và 7 màu đen còn 2, 4 và 6 màu xám; giảng viên không giải thích sự nhấn mạnh này.', v=3,
      why=('A good self-test: "give three contributions of autonomous platforms to ocean colour science".',
           'Một câu tự kiểm tra tốt: “nêu ba đóng góp của các nền tảng tự hành cho khoa học màu đại dương”.'),
      ex=[E('Group the seven contributions into three families: (i) improving the satellite products, (ii) improving models, (iii) new knowledge. Give the numbers of the items in each family.',
            'Gom bảy đóng góp vào ba nhóm: (i) cải thiện sản phẩm vệ tinh, (ii) cải thiện mô hình, (iii) tri thức mới. Nêu số thứ tự các mục trong mỗi nhóm.',
            ('(i) 1 and 2 (interior extension and validation of products); (ii) 3, 4 and 5 (validation of primary production models, of circulation and biogeochemical models, data assimilation); (iii) 6 and 7 (trends for climate, processes missed by ocean colour).',
             '(i) 1 và 2 (mở rộng vào bên trong và kiểm định sản phẩm); (ii) 3, 4 và 5 (kiểm định mô hình sản xuất sơ cấp, mô hình hoàn lưu và sinh địa hóa, đồng hóa dữ liệu); (iii) 6 và 7 (xu hướng cho khí hậu, các quá trình mà màu đại dương bỏ sót).'),
            'The grouping is ours; the slide only lists the seven items.', 'Cách gom nhóm là của chúng ta; slide chỉ liệt kê bảy mục.', kind='concept'),
         E('Which item explains why a float is useful when the satellite sees only the surface layer?',
           'Mục nào giải thích vì sao float hữu ích khi vệ tinh chỉ thấy lớp mặt?',
           ('Item 1, the extension of the satellite signal to the ocean interior (and item 7, processes in the interior missed by ocean colour).',
            'Mục 1, mở rộng tín hiệu vệ tinh vào bên trong đại dương (và mục 7, các quá trình ở bên trong mà màu đại dương bỏ sót).'),
           'The first and last items.', 'Mục đầu và mục cuối.', kind='concept')]),
    S(102, ('Sampling areas with intense cloud coverage', 'Lấy mẫu những vùng có nhiều mây'),
      'Title: help to sample areas with intense cloud coverage. The figure (Taylor et al., Ocean Optics 2006) shows the surface chlorophyll of the North Atlantic from a profiling float (blue points, 5–11 m), with SeaWiFS (green) and MODIS (red) values extracted along the track of the float, from June 2004 to June 2005. '
      'The caption says that in spring 2005 (late May and early June) the satellite data from the current low-Earth-orbit missions were unable to detect the blooming event in this highly cloudy area. Values are read from the plot; the float points reach several mg m⁻³.\n\n'
      'Message: a float keeps measuring under clouds where ocean colour sensors are blind.',
      'Tiêu đề: giúp lấy mẫu những vùng có nhiều mây. Hình (Taylor và cs., Ocean Optics 2006) cho chlorophyll bề mặt Bắc Đại Tây Dương từ một phao profiling (điểm xanh lam, 5–11 m), với các giá trị SeaWiFS (xanh lục) và MODIS (đỏ) lấy dọc quỹ đạo của float, từ tháng 6 năm 2004 đến tháng 6 năm 2005. '
      'Chú thích nói vào mùa xuân 2005 (cuối tháng 5 và đầu tháng 6) dữ liệu vệ tinh của các sứ mệnh quỹ đạo thấp hiện nay không phát hiện được sự kiện nở hoa ở vùng nhiều mây này. Các giá trị đọc từ đồ thị; các điểm của float đạt vài mg m⁻³.\n\n'
      'Thông điệp: float tiếp tục đo dưới mây ở nơi cảm biến màu đại dương bị mù.', v=3,
      ex=[E('Why can a float see a bloom that SeaWiFS and MODIS cannot, in the same area and period?',
            'Vì sao float thấy được một đợt nở hoa mà SeaWiFS và MODIS không thấy, trong cùng vùng và thời kỳ?',
            ('Ocean colour sensors cannot see through clouds and the area is highly cloudy in spring; the float measures in the water and does not depend on the sky.',
             'Cảm biến màu đại dương không nhìn xuyên mây và vùng này rất nhiều mây vào mùa xuân; float đo trong nước và không phụ thuộc bầu trời.'),
            'Read the caption of the figure.', 'Đọc chú thích của hình.', kind='concept'),
         E('A satellite gives one cloud-free image every 10 days over the area (our assumption), and a bloom lasts 6 days. What is the chance that a single image falls within the bloom, if its date is random?',
           'Một vệ tinh cho một ảnh không mây mỗi 10 ngày trên vùng này (giả định của chúng ta), và một đợt nở hoa kéo dài 6 ngày. Xác suất một ảnh rơi vào trong đợt nở hoa là bao nhiêu, nếu ngày của nó là ngẫu nhiên?',
           r'P=\frac{6\,\text{days}}{10\,\text{days}}=0.6',
           'With images 10 days apart and a 6-day bloom, the fraction of the possible image dates that falls inside the bloom is the chance for one image; if clouds leave only one image per 30 days the chance falls:\n\n' r'$$\begin{aligned}P&=\frac{6}{10}=0.6\\ P&=\frac{6}{30}=0.2\end{aligned}$$' '\n\nthat is 60 % and 20 %. This is a toy model, not from the slide.',
           'Với các ảnh cách nhau 10 ngày và đợt nở hoa 6 ngày, phần các ngày ảnh có thể rơi vào trong đợt nở hoa là xác suất cho một ảnh; nếu mây chỉ để lại một ảnh mỗi 30 ngày thì xác suất giảm:\n\n' r'$$\begin{aligned}P&=\frac{6}{10}=0.6\\ P&=\frac{6}{30}=0.2\end{aligned}$$' '\n\ntức 60 % và 20 %. Đây là mô hình đồ chơi, không có trên slide.',
           chk=['close(6/10, 0.6, 1e-12)', 'close(6/30, 0.2, 1e-12)'])]),
    S(103, ('The winter bloom of the South Pacific gyre (Claustre et al., 2011)', 'Đợt nở hoa mùa đông của hoàn lưu Nam Thái Bình Dương (Claustre và cs., 2011)'),
      'Figure 1 of Claustre et al. (2011): the mixed-layer thickness Z_m (red, in m, 0 to 200) and the SeaWiFS surface chlorophyll a (green, in mg m⁻³, 0 to 0.08) from October 2004 to October 2007 at the centre of the South Pacific Gyre. '
      'The caption says that in the most oligotrophic waters of the open ocean a seasonality in the surface chlorophyll is observed: the winter values exceed the summer values (0.02 mg m⁻³) by a factor of about 3 to 4. '
      'The analysis of the temperature and salinity of an Argo float deployed in the area at the same period shows a clear cycle in the mixed layer thickness (red line). The comparison highlights the process of winter mixing that erodes the deep nutricline, which allows the phytoplankton growth limitation to be alleviated and the biomass to increase in these clear waters.',
      'Hình 1 của Claustre và cs. (2011): độ dày lớp xáo trộn Z_m (đỏ, m, 0 tới 200) và chlorophyll a bề mặt SeaWiFS (xanh lục, mg m⁻³, 0 tới 0,08) từ tháng 10 năm 2004 tới tháng 10 năm 2007 ở trung tâm Hoàn lưu Nam Thái Bình Dương. '
      'Chú thích nói ở các vùng nước nghèo dinh dưỡng nhất của đại dương khơi quan sát được tính mùa của chlorophyll bề mặt: giá trị mùa đông vượt giá trị mùa hè (0,02 mg m⁻³) khoảng 3 tới 4 lần. '
      'Phân tích nhiệt độ và độ mặn của một phao Argo thả trong vùng cùng thời kỳ cho thấy một chu kỳ rõ của độ dày lớp xáo trộn (đường đỏ). So sánh làm nổi bật quá trình xáo trộn mùa đông xói mòn nutricline sâu, cho phép giảm bớt giới hạn sinh trưởng của thực vật phù du và sinh khối tăng lên ở vùng nước trong này.', v=3,
      ex=[E('The summer chlorophyll is 0.02 mg m⁻³ and the winter value is 3 to 4 times larger. Give the winter range and check it against the 0 to 0.08 axis of the figure.',
            'Chlorophyll mùa hè là 0,02 mg m⁻³ và giá trị mùa đông lớn hơn 3 tới 4 lần. Cho khoảng giá trị mùa đông và kiểm tra với trục 0 tới 0,08 của hình.',
            r'\begin{aligned}0.02\times3&=0.06\,\mathrm{mg\,m^{-3}}\\ 0.02\times4&=0.08\,\mathrm{mg\,m^{-3}}\end{aligned}',
            'The winter values are between 0.06 and 0.08 mg m⁻³, exactly the upper part of the axis printed on the figure (0 to 0.08): the winter maxima touch the top of the plot.',
            'Giá trị mùa đông nằm giữa 0,06 và 0,08 mg m⁻³, đúng phần trên của trục in trên hình (0 tới 0,08): các cực đại mùa đông chạm đỉnh của đồ thị.',
            chk=['close(0.02*3, 0.06, 1e-12)', 'close(0.02*4, 0.08, 1e-12)']),
         E('Explain in three steps why deeper winter mixing increases surface chlorophyll in this gyre.',
           'Giải thích bằng ba bước vì sao xáo trộn mùa đông sâu hơn làm tăng chlorophyll bề mặt ở hoàn lưu này.',
           ('(1) Winter mixing deepens the mixed layer (red line). (2) It erodes the deep nutricline and brings nutrients into the surface layer. (3) The nutrient limitation of the phytoplankton is alleviated, so growth and biomass, hence chlorophyll, increase.',
            '(1) Xáo trộn mùa đông làm sâu lớp xáo trộn (đường đỏ). (2) Nó xói mòn nutricline sâu và đưa chất dinh dưỡng vào lớp mặt. (3) Giới hạn dinh dưỡng của thực vật phù du được giảm bớt, nên sinh trưởng và sinh khối, do đó chlorophyll, tăng.'),
           'Use the caption of the figure.', 'Dùng chú thích của hình.', kind='concept')]),
    S(104, ('Backscattering at depth: the signature of an eddy (Boss et al., 2008)', 'Tán xạ ngược ở độ sâu: dấu hiệu của một xoáy (Boss và cs., 2008)'),
      'Boss et al. (2008): a float time series from June 2004 to June 2007. The top panels show the surface chlorophyll (mg m⁻³) and the particulate backscattering b_bp (m⁻¹, ×10⁻³) from float 0005 (blue circles) compared with MODIS (black crosses), both with a strong seasonal cycle. '
      'The middle panels are depth sections to 400 m of log₁₀ Chl and log₁₀ b_bp, with the mixed-layer depth as a black line; the bottom panels show the values below 950 m. '
      'The text says that at the end of 2006 the increase in backscattering at depth was associated with the float being trapped in an eddy, and that the signature of the eddy was not discernible in surface data.\n\n'
      'Message: the float gives the vertical dimension, and reveals structures that satellites cannot see (slide 101, item 7).',
      'Boss và cs. (2008): chuỗi thời gian của một float từ tháng 6 năm 2004 đến tháng 6 năm 2007. Các ô trên cho chlorophyll bề mặt (mg m⁻³) và tán xạ ngược của hạt b_bp (m⁻¹, ×10⁻³) từ float 0005 (vòng tròn xanh) so với MODIS (dấu chéo đen), cả hai có chu kỳ mùa mạnh. '
      'Các ô giữa là mặt cắt theo độ sâu tới 400 m của log₁₀ Chl và log₁₀ b_bp, với độ sâu lớp xáo trộn là đường đen; các ô dưới cho các giá trị dưới 950 m. '
      'Văn bản nói rằng cuối năm 2006 sự tăng tán xạ ngược ở độ sâu gắn với việc float bị mắc kẹt trong một xoáy, và dấu hiệu của xoáy không nhận ra được trong dữ liệu bề mặt.\n\n'
      'Thông điệp: float cho chiều thẳng đứng và phát hiện các cấu trúc mà vệ tinh không thấy (slide 101, mục 7).', v=3,
      ex=[E('The slide states that the eddy was not discernible in surface data. Which of the seven contributions of slide 101 does it illustrate?',
            'Slide nói rằng xoáy không nhận ra được trong dữ liệu bề mặt. Nó minh họa đóng góp nào trong bảy đóng góp của slide 101?',
            ('Item 7, the identification of pattern processes in the ocean interior missed by ocean colour (and item 1, the extension of the satellite signal to the interior).',
             'Mục 7, nhận diện các quá trình theo mẫu bên trong đại dương mà màu đại dương bỏ sót (và mục 1, mở rộng tín hiệu vệ tinh vào bên trong).'),
            'Compare the quoted sentence with the list of slide 101.', 'So câu được trích với danh sách ở slide 101.', kind='concept'),
         E('The log₁₀ colour scale of b_bp runs from −3.5 to −2. What are the corresponding b_bp values?',
           'Thang màu log₁₀ của b_bp chạy từ −3,5 tới −2. Các giá trị b_bp tương ứng là bao nhiêu?',
           r'\begin{aligned}10^{-3.5}&=3.2\times10^{-4}\,\mathrm{m^{-1}}\\ 10^{-2}&=1.0\times10^{-2}\,\mathrm{m^{-1}}\end{aligned}',
           'The two limits are\n\n' r'$$10^{-3.5}=3.16\times10^{-4}\,\mathrm{m^{-1}},\qquad 10^{-2}=1.0\times10^{-2}\,\mathrm{m^{-1}}$$' '\n\nso the colour scale spans a factor of about 32, which is why a logarithmic scale is used.',
           'Hai giới hạn là\n\n' r'$$10^{-3.5}=3.16\times10^{-4}\,\mathrm{m^{-1}},\qquad 10^{-2}=1.0\times10^{-2}\,\mathrm{m^{-1}}$$' '\n\nnên thang màu trải khoảng 32 lần, vì thế dùng thang logarit.',
           chk=['close(10**-3.5, 3.162e-4, 1e-7)', 'close(10**-2/10**-3.5, 31.62, 0.01)'])]),
]
