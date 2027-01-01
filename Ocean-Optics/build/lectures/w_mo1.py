# -*- coding: utf-8 -*-
"""Walkthrough MO1: Marine Optics slides 1-19 (why marine optics, the RTE and the inherent optical properties)."""
from walk_lib import S, E

LECTURE = dict(
    title=('Why marine optics, and the inherent optical properties', 'Vì sao cần quang học biển, và các tính chất quang học nội tại'),
    intro=('Slides 1 to 19 of the Marine Optics lecture (H. Loisel, LOG) explain why we want to know how light interacts with sea water, give the radiative transfer equation, '
           'separate ocean colour radiometry from a simple reflection of the sky, and then define the inherent optical properties (IOPs): the absorption a and the volume scattering function, '
           'the coefficients derived from them, the optically significant components, Case 1 and Case 2 waters, and the additivity that lets us model each component separately. '
           'Plan: slides 1–10 in 25 minutes, slides 11–16 in 20 minutes, slides 17–19 (core) in 30 minutes.',
           'Các slide 1 đến 19 của bài Marine Optics (H. Loisel, LOG) giải thích vì sao cần biết ánh sáng tương tác với nước biển ra sao, đưa ra phương trình truyền bức xạ, '
           'tách phép đo màu đại dương khỏi sự phản xạ đơn thuần của bầu trời, rồi định nghĩa các tính chất quang học nội tại (IOP): hấp thụ a và hàm tán xạ thể tích, '
           'các hệ số suy ra từ chúng, các thành phần có ý nghĩa quang học, nước Case 1 và Case 2, và tính cộng tính cho phép mô hình hóa từng thành phần riêng. '
           'Kế hoạch dạy: slide 1–10 trong 25 phút, slide 11–16 trong 20 phút, slide 17–19 (trọng tâm) trong 30 phút.'),
    books='Mobley et al., Ocean Optics Web Book (oceanopticsbook.info); IOCCG Reports; Morel and Prieur (1977); Boyce et al. (2010), Nature 466',
)

SLIDES = [
    S(1, ('Title slide: Marine Optics', 'Slide tiêu đề: Marine Optics'),
      'The title slide of the lecture "Marine Optics" by Hubert Loisel, with the logo of the Laboratoire d’Océanologie et de Géosciences (LOG). '
      'The pictures announce the two themes of the course: a satellite looking at the ocean, an aerial view of a coloured coastal water, and, on the right, the spectral bands of three ocean colour sensors (CZCS, SeaWiFS, MODIS) from the visible to the short-wave infrared.',
      'Slide tiêu đề của bài “Marine Optics” do Hubert Loisel giảng, kèm logo Phòng thí nghiệm Hải dương học và Địa khoa học (LOG). '
      'Các ảnh báo trước hai chủ đề của môn: một vệ tinh nhìn xuống đại dương, ảnh chụp từ trên cao một vùng nước ven bờ có màu, và bên phải là các băng phổ của ba cảm biến màu đại dương (CZCS, SeaWiFS, MODIS) từ vùng nhìn thấy tới hồng ngoại sóng ngắn.', v=1,
      ex=[E('Name the three ocean colour sensors whose spectral bands are drawn on the title slide.',
            'Kể tên ba cảm biến màu đại dương có băng phổ được vẽ trên slide tiêu đề.',
            ('CZCS, SeaWiFS and MODIS.', 'CZCS, SeaWiFS và MODIS.'),
            'The three column headings of the band diagram on the right of the slide.',
            'Ba tiêu đề cột của sơ đồ băng phổ bên phải slide.')]),
    S(2, ('Scales of ocean processes and platforms', 'Thang của các quá trình đại dương và các nền tảng quan trắc'),
      'The title says that the study of open and coastal waters requires strategies adapted to the space and time scales involved. The diagram has the horizontal scale on the x axis, from one millimetre to ten thousand kilometres, and the time scale on the y axis, from one second to one hundred years. '
      'The grey ovals are processes, from molecular processes and surface waves up to phytoplankton blooms, fronts and eddies, the seasonal cycle, ENSO and climate. The coloured rectangles show which platform covers which range: satellites, drifters and floats, AUVs and gliders, and the HOE-DYLAN programme, with photographs of a satellite, a glider and a buoy.\n\n'
      'Message: no single platform covers all scales, which is the motivation for part 4 of the lecture (new platforms).',
      'Tiêu đề nói rằng nghiên cứu vùng nước khơi và ven bờ cần các chiến lược phù hợp với thang không gian và thời gian liên quan. Sơ đồ có thang ngang trên trục x, từ một milimét tới mười nghìn kilômét, và thang thời gian trên trục y, từ một giây tới một trăm năm. '
      'Các hình bầu dục xám là các quá trình, từ các quá trình phân tử và sóng mặt nước tới nở hoa thực vật phù du, front và xoáy, chu kỳ mùa, ENSO và khí hậu. Các hình chữ nhật màu cho biết nền tảng nào phủ khoảng nào: vệ tinh, phao trôi và phao float, AUV và glider, và chương trình HOE-DYLAN, kèm ảnh một vệ tinh, một glider và một phao.\n\n'
      'Thông điệp: không có nền tảng nào phủ mọi thang, đó là lý do của phần 4 của bài (nền tảng mới).', v=2,
      ex=[E('Why does the slide argue that several platforms are needed?',
            'Vì sao slide lập luận rằng cần nhiều nền tảng?',
            ('Each platform (satellite, float, glider, buoy) covers only a limited range of space and time scales, while the processes span from millimetres and seconds to the whole ocean and a century.',
             'Mỗi nền tảng (vệ tinh, float, glider, phao) chỉ phủ một khoảng thang không gian và thời gian hạn chế, trong khi các quá trình trải từ milimét và giây tới cả đại dương và một thế kỷ.'),
            'The coloured rectangles cover different parts of the diagram; none covers all of it.',
            'Các hình chữ nhật màu phủ các phần khác nhau của sơ đồ; không hình nào phủ toàn bộ.')]),
    S(3, ('Why light in water matters', 'Vì sao ánh sáng trong nước quan trọng'),
      'Knowing how light interacts with the water body, that is with the optically significant matter in the water, is fundamental for three reasons. '
      'First, to study light-dependent phenomena such as marine photosynthesis, visibility, predator and prey relationships and the vertical migration of zooplankton. '
      'Second, to characterise biogeochemical and physical processes in situ at high frequency and over long periods; the picture shows an instrument and a time series with a daily oscillation. '
      'Third, to exploit the ocean colour radiometry signal from space.',
      'Biết ánh sáng tương tác với khối nước ra sao, tức với vật chất có ý nghĩa quang học trong nước, là nền tảng vì ba lý do. '
      'Một, để nghiên cứu các hiện tượng phụ thuộc ánh sáng như quang hợp biển, tầm nhìn, quan hệ con mồi và kẻ săn mồi, và sự di cư thẳng đứng của động vật phù du. '
      'Hai, để mô tả các quá trình sinh địa hóa và vật lý tại chỗ với tần suất cao và trong thời gian dài; ảnh cho thấy một thiết bị và một chuỗi thời gian có dao động theo ngày. '
      'Ba, để khai thác tín hiệu đo màu đại dương từ vũ trụ.', v=2,
      ex=[E('List the three reasons given on the slide for studying light in water.',
            'Liệt kê ba lý do slide nêu để nghiên cứu ánh sáng trong nước.',
            ('Light-dependent phenomena (photosynthesis, visibility, predators and prey, migration); in-situ characterisation of processes at high frequency over long periods; and the use of the ocean colour signal from space.',
             'Các hiện tượng phụ thuộc ánh sáng (quang hợp, tầm nhìn, con mồi và kẻ săn mồi, di cư); mô tả quá trình tại chỗ với tần suất cao trong thời gian dài; và khai thác tín hiệu màu đại dương từ vũ trụ.'),
            'These are the three dashes of the slide.',
            'Đó là ba gạch đầu dòng của slide.')]),
    S(4, ('Undersampling: field data versus a satellite', 'Lấy mẫu thiếu: dữ liệu thực địa so với vệ tinh'),
      'A compilation of field data on water transparency (Secchi depth) and chlorophyll concentration gave roughly half a million data points for the global ocean over a hundred years (Boyce et al., Nature, 2010). '
      'The top chart shows the number of observations per year and the two maps show where they are: large gaps and the bias of "pin-pricks". '
      'In contrast, a sensor such as SeaWiFS collects roughly half a million independent observations about every 30 seconds.\n\n'
      'The comparison of the two half-millions is the point of the slide: the satellite does in half a minute what ships did in a century.',
      'Một tổng hợp dữ liệu thực địa về độ trong của nước (độ sâu Secchi) và nồng độ chlorophyll cho khoảng nửa triệu điểm dữ liệu trên toàn đại dương trong một trăm năm (Boyce và cs., Nature, 2010). '
      'Biểu đồ phía trên cho số quan trắc mỗi năm và hai bản đồ cho thấy chúng ở đâu: các khoảng trống lớn và sự thiên lệch kiểu “vết kim châm”. '
      'Ngược lại, một cảm biến như SeaWiFS thu khoảng nửa triệu quan trắc độc lập cứ khoảng 30 giây.\n\n'
      'Việc so sánh hai nửa triệu là điểm chính của slide: vệ tinh làm trong nửa phút điều mà tàu làm trong một thế kỷ.', v=3,
      why=('It is the quantitative argument for satellites and later for autonomous platforms: the ocean is undersampled by ships.',
           'Đây là lập luận định lượng cho vệ tinh và sau đó cho các nền tảng tự hành: đại dương bị tàu lấy mẫu thiếu.'),
      ex=[E('Using the two numbers of the slide (about 500 000 observations in 100 years of field data, and about 500 000 every 30 seconds for SeaWiFS), how many seconds of SeaWiFS correspond to the whole century of field data?',
            'Dùng hai con số của slide (khoảng 500 000 quan trắc trong 100 năm dữ liệu thực địa, và khoảng 500 000 mỗi 30 giây với SeaWiFS), bao nhiêu giây của SeaWiFS tương ứng với cả thế kỷ dữ liệu thực địa?',
            r'\frac{500\,000}{500\,000}\times30\,\mathrm{s}=30\,\mathrm{s}',
            'The two sets have the same size, so one SeaWiFS batch of 30 s equals the whole century. In one day there are\n\n'
r'$$\frac{86\,400}{30}=2\,880$$' '\n\n'
'such batches, about 1.44 billion observations.',
            'Hai tập có cùng cỡ, nên một lô 30 giây của SeaWiFS bằng cả thế kỷ. Trong một ngày có\n\n'
r'$$\frac{86\,400}{30}=2\,880$$' '\n\n'
'lô như vậy, khoảng 1,44 tỉ quan trắc.',
            chk=['close(500000/500000*30, 30, 1e-9)', 'close(86400/30, 2880, 1e-9)', 'close(86400/30*500000, 1.44e9, 1e3)']),
         E('Give two limits of the field compilation shown by the maps.',
           'Nêu hai hạn chế của bộ dữ liệu thực địa mà các bản đồ cho thấy.',
           ('Large geographical gaps and a strong spatial and temporal bias (the slide says "pin-pricks").',
            'Các khoảng trống địa lý lớn và thiên lệch mạnh về không gian và thời gian (slide nói “vết kim châm”).'),
           'White cells on the maps mean no data.',
           'Các ô trắng trên bản đồ nghĩa là không có dữ liệu.')]),
    S(5, ('The radiative transfer equation', 'Phương trình truyền bức xạ'),
      'The radiative transfer equation is the theoretical frame to understand the interaction of light and matter in the water body. '
      'The sketch shows a thin slab of thickness dr crossed by a radiance L in direction (θ, φ). Three processes change the beam: loss by absorption (a), loss by scattering out of the beam (b), and gain by scattering from another direction (θ′, φ′) into the beam (also b). '
      'The brace on the right gives the bookkeeping rule:\n\n'
r'$$b+a=c$$' '\n\n'
'The equation as printed is\n\n'
r'$$\frac{dL}{dr}=-c\,L+2\pi\int\beta\,L\,\mathrm{d}\omega^{\prime}+S$$' '\n\n'
'where S is an internal source such as fluorescence.\n\n'
      'Two remarks for the file. The title contains a typo ("is the water body" for "in the water body"). And the textbook writes the in-scattering integral without the factor 2π; we keep the slide form here and flag the difference.',
      'Phương trình truyền bức xạ là khung lý thuyết để hiểu sự tương tác giữa ánh sáng và vật chất trong khối nước. '
      'Hình phác cho một lớp mỏng dày dr bị xuyên qua bởi độ chói L theo hướng (θ, φ). Ba quá trình làm thay đổi chùm sáng: mất do hấp thụ (a), mất do tán xạ ra khỏi chùm (b), và thu do tán xạ từ hướng khác (θ′, φ′) vào chùm (cũng là b). '
      'Dấu ngoặc nhọn bên phải cho quy tắc kế toán:\n\n'
r'$$b+a=c$$' '\n\n'
'Phương trình như in là\n\n'
r'$$\frac{dL}{dr}=-c\,L+2\pi\int\beta\,L\,\mathrm{d}\omega^{\prime}+S$$' '\n\n'
'trong đó S là nguồn nội tại như huỳnh quang.\n\n'
      'Hai lưu ý cho file. Tiêu đề có lỗi chính tả (“is the water body” thay cho “in the water body”). Và sách giáo khoa viết tích phân tán xạ vào mà không có thừa số 2π; ở đây ta giữ dạng của slide và ghi nhận sự khác biệt.', v=3,
      why=('Every later slide of the course is a piece of this equation: a, b, β, and the light field L that the equation links.',
           'Mọi slide sau của môn học là một mảnh của phương trình này: a, b, β, và trường ánh sáng L mà phương trình nối lại.'),
      eq=['rte'],
      ex=[E('Ignore the gain by scattering and the source. A collimated beam crosses 10 m of water with an attenuation coefficient of 0.15 m⁻¹. What fraction of the power is left?',
            'Bỏ qua phần thu do tán xạ và nguồn. Một chùm song song đi qua 10 m nước có hệ số suy giảm 0,15 m⁻¹. Còn lại bao nhiêu phần công suất?',
            r'\frac{L(r)}{L(0)}=e^{-c\,r}=e^{-0.15\times10}\approx0.223',
            'Without gain and source the equation becomes\n\n'
r'$$\frac{dL}{dr}=-c\,L$$' '\n\n'
'whose solution is an exponential:\n\n'
r'$$\frac{L(r)}{L(0)}=e^{-c\,r}=e^{-1.5}=0.2231$$' '\n\n'
'About 22 % of the beam survives, 78 % is removed by absorption and scattering.',
            'Khi không có phần thu và nguồn, phương trình thành\n\n'
r'$$\frac{dL}{dr}=-c\,L$$' '\n\n'
'nghiệm là hàm mũ:\n\n'
r'$$\frac{L(r)}{L(0)}=e^{-c\,r}=e^{-1.5}=0.2231$$' '\n\n'
'Khoảng 22 % chùm sáng còn lại, 78 % bị lấy đi bởi hấp thụ và tán xạ.',
            chk=['close(exp(-0.15*10), 0.2231, 0.0001)']),
         E('Which three terms of the equation describe a loss, a gain and a source? Name the physical process of each.',
           'Ba số hạng nào của phương trình mô tả một mất mát, một phần thu và một nguồn? Nêu quá trình vật lý của từng số hạng.',
           ('Loss: −cL, absorption plus scattering out of the beam. Gain: the integral of β L, scattering from other directions into the beam. Source: S, emission inside the water such as fluorescence.',
            'Mất mát: −cL, hấp thụ cộng tán xạ ra khỏi chùm. Thu: tích phân của β L, tán xạ từ các hướng khác vào chùm. Nguồn: S, phát xạ trong nước như huỳnh quang.'),
           'Read the three terms from left to right.',
           'Đọc ba số hạng từ trái sang phải.', kind='concept')]),
    S(6, ('The colour of oceanic and coastal waters', 'Màu của nước đại dương và ven bờ'),
      'A mosaic of photographs of sea water in many colours, from deep blue to green and brown, with a rosette sampler, a satellite image of the Caribbean and Florida, and a small global map. '
      'The title asks what the colour of oceanic and coastal waters is about. The bottom line says that ocean colour is now considered an Essential Climate Variable (ECV).',
      'Một bức khảm ảnh nước biển nhiều màu, từ xanh thẫm tới xanh lục và nâu, cùng một giàn lấy mẫu, một ảnh vệ tinh vùng Caribe và Florida và một bản đồ toàn cầu nhỏ. '
      'Tiêu đề hỏi màu của nước đại dương và ven bờ nói lên điều gì. Dòng cuối nói rằng màu đại dương nay được coi là một Biến khí hậu thiết yếu (ECV).', v=2,
      ex=[E('What status does the last line of the slide give to ocean colour?',
            'Dòng cuối của slide gán cho màu đại dương vị thế nào?',
            ('It is an Essential Climate Variable (ECV).', 'Nó là một Biến khí hậu thiết yếu (ECV).'),
            'The text at the bottom of the slide.',
            'Dòng chữ ở cuối slide.', kind='concept')]),
    S(7, ('What is ocean colour radiometry?', 'Đo bức xạ màu đại dương là gì?'),
      'Ocean colour radiometry is the measurement of the spectral variations of the water-leaving signal in the visible part of the spectrum. The blue block lists the components that change it: pure sea water and salt, phytoplankton, zooplankton, bacteria, viruses, detritus, mineral particles and dissolved carbon.\n\n'
      'The red warning box at the bottom is important: the reflection of sun and sky light changes the colour you observe at the sea surface, but this is not ocean colour radiometry, because it is not related to interactions between photons and in-water components.',
      'Đo bức xạ màu đại dương là đo các biến thiên phổ của tín hiệu rời mặt nước trong vùng nhìn thấy của phổ. Khối màu xanh liệt kê các thành phần làm thay đổi nó: nước biển tinh khiết và muối, thực vật phù du, động vật phù du, vi khuẩn, virus, mảnh vụn hữu cơ, hạt khoáng và carbon hòa tan.\n\n'
      'Hộp cảnh báo đỏ ở cuối rất quan trọng: sự phản xạ ánh sáng Mặt Trời và bầu trời làm đổi màu bạn quan sát ở mặt biển, nhưng đó không phải là đo màu đại dương, vì nó không liên quan tới tương tác giữa photon và các thành phần trong nước.', v=3,
      why=('A classic confusion: sun glint and sky reflection are not ocean colour.', 'Một nhầm lẫn kinh điển: chói Mặt Trời và phản xạ bầu trời không phải màu đại dương.'),
      ex=[E('A student says: "the sea looks grey today, so the ocean colour signal is grey". Using the red box of the slide, what is wrong?',
            'Một sinh viên nói: “hôm nay biển xám, nên tín hiệu màu đại dương là xám”. Dựa vào hộp đỏ của slide, sai ở đâu?',
            ('The colour seen at the surface can come from the reflection of sun and sky light, which is not related to photon–water-component interactions and is therefore not the ocean colour signal.',
             'Màu thấy ở mặt biển có thể đến từ sự phản xạ ánh sáng Mặt Trời và bầu trời, không liên quan tới tương tác photon–thành phần nước và vì vậy không phải tín hiệu màu đại dương.'),
            'Only the water-leaving signal carries information on the content of the water.',
            'Chỉ tín hiệu rời mặt nước mới mang thông tin về thành phần của nước.', kind='concept'),
         E('Name five of the eight in-water components listed on the slide.',
           'Kể năm trong tám thành phần trong nước mà slide liệt kê.',
           ('For example pure sea water and salt, phytoplankton, zooplankton, bacteria, virus, detritus, mineral particles, dissolved carbon.',
            'Ví dụ nước biển tinh khiết và muối, thực vật phù du, động vật phù du, vi khuẩn, virus, mảnh vụn hữu cơ, hạt khoáng, carbon hòa tan.'),
           'Any five of the list are correct.',
           'Bất kỳ năm thành phần nào trong danh sách đều đúng.', kind='concept')]),
    S(8, ('Marine optics links components, IOPs and the light field', 'Quang học biển nối các thành phần, IOP và trường ánh sáng'),
      'The top sentence says that marine optics does not only focus on ocean colour radiometry, it deals with the link between the optically significant components, the inherent optical properties and the light field. '
      'The same list of components as on the previous slide is now followed by two arrows: the components modify the absorption and scattering properties of the water body within the visible part of the spectrum, and this in turn modifies the spectrum of the underwater light and of the leaving signal.\n\n'
      'This is the chain that organises the whole course: components, then IOPs, then the light field and the signal.',
      'Câu ở trên cùng nói rằng quang học biển không chỉ tập trung vào đo màu đại dương, mà nói về mối liên hệ giữa các thành phần có ý nghĩa quang học, các tính chất quang học nội tại và trường ánh sáng. '
      'Danh sách thành phần như slide trước, nay có hai mũi tên: các thành phần làm đổi các tính chất hấp thụ và tán xạ của khối nước trong vùng nhìn thấy, và điều này lại làm đổi phổ ánh sáng dưới nước và tín hiệu rời mặt nước.\n\n'
      'Đó là chuỗi sắp xếp cả môn học: thành phần, rồi IOP, rồi trường ánh sáng và tín hiệu.', v=3,
      ex=[E('Write the chain of the slide in three links.',
            'Viết chuỗi của slide thành ba mắt xích.',
            ('Optically significant components → inherent optical properties (absorption and scattering) → light field (underwater and leaving signal).',
             'Thành phần có ý nghĩa quang học → tính chất quang học nội tại (hấp thụ và tán xạ) → trường ánh sáng (ánh sáng dưới nước và tín hiệu rời mặt nước).'),
            'Follow the two arrows of the slide.',
            'Đi theo hai mũi tên của slide.', kind='concept')]),
    S(9, ('Outline of the lecture', 'Dàn ý của bài giảng'),
      'The outline has four parts: 1 the inherent optical properties (IOPs); 2 the link between IOPs and biogeochemical parameters; 3 the link between IOPs and the light field; 4 towards new platforms. The two web addresses are the IOCCG site and the Ocean Optics Web Book, the textbook of reference.\n\n'
      'Important for the file: part 3 is announced but has no slides in this 120-slide file; on this site the content of part 3 comes from the textbook and the IOP–AOP slides, and is labelled as such.',
      'Dàn ý có bốn phần: 1 các tính chất quang học nội tại (IOP); 2 mối liên hệ giữa IOP và các tham số sinh địa hóa; 3 mối liên hệ giữa IOP và trường ánh sáng; 4 hướng tới các nền tảng mới. Hai địa chỉ web là trang IOCCG và Ocean Optics Web Book, sách giáo khoa tham chiếu.\n\n'
      'Quan trọng cho file: phần 3 được báo trước nhưng không có slide nào trong file 120 slide này; trên site này nội dung phần 3 lấy từ sách giáo khoa và bộ slide IOP–AOP, và được gán nhãn rõ.', v=2,
      ex=[E('In which slides of the file do parts 1, 2 and 4 of the outline begin?',
            'Các phần 1, 2 và 4 của dàn ý bắt đầu ở những slide nào của file?',
            ('Part 1 (IOPs) from slide 11, part 2 (IOPs and biogeochemistry) from slide 63, part 4 (new platforms) from slide 85; part 3 has no slide in this file.',
             'Phần 1 (IOP) từ slide 11, phần 2 (IOP và sinh địa hóa) từ slide 63, phần 4 (nền tảng mới) từ slide 85; phần 3 không có slide trong file này.'),
            'Look at the small header at the top of the later slides (I, II, III).',
            'Nhìn tiêu đề nhỏ ở đầu các slide sau (I, II, III).', kind='concept')]),
    S(10, ('Why do we care about IOPs?', 'Vì sao ta quan tâm đến IOP?'),
      'Five reasons: IOPs control the propagation of light in water (primary production, visibility, the impact of UV, predator and prey relations, vertical migration); they modify the heating rate of the water column, with an impact on the mixed-layer depth and the dynamics of the upper ocean; '
      'they are proxies of biogeochemical parameters (Chl, CDOM, POC, PIC, size, detritus, mineral or organic nature, phytoplankton species); they can be measured at high frequency and continuously; and they can be retrieved from space, with global coverage and long time series.',
      'Năm lý do: IOP điều khiển sự truyền ánh sáng trong nước (sản xuất sơ cấp, tầm nhìn, tác động của tia UV, quan hệ con mồi và kẻ săn mồi, di cư thẳng đứng); chúng làm đổi tốc độ nóng lên của cột nước, ảnh hưởng tới độ sâu lớp xáo trộn và động lực tầng trên của đại dương; '
      'chúng là chỉ thị đại diện cho các tham số sinh địa hóa (Chl, CDOM, POC, PIC, kích thước, mảnh vụn, bản chất khoáng hay hữu cơ, loài thực vật phù du); chúng đo được liên tục với tần suất cao; và chúng lấy lại được từ vũ trụ, với phạm vi toàn cầu và chuỗi thời gian dài.', v=2,
      ex=[E('Which reason of the slide explains why IOPs help to study processes, and which explains why they help climate records?',
            'Lý do nào của slide giải thích vì sao IOP giúp nghiên cứu các quá trình, và lý do nào giúp các chuỗi ghi khí hậu?',
            ('Processes: they can be measured at high frequency and continuously. Climate records: they can be retrieved from space with global coverage and long time series.',
             'Các quá trình: đo được liên tục với tần suất cao. Chuỗi khí hậu: lấy lại được từ vũ trụ với phạm vi toàn cầu và chuỗi thời gian dài.'),
            'The last two bullets of the slide.',
            'Hai gạch đầu dòng cuối của slide.', kind='concept')]),
    S(11, ('Definition of IOPs: independent of illumination and additive', 'Định nghĩa IOP: không phụ thuộc chiếu sáng và có tính cộng'),
      'Two properties define the IOPs. First, by definition, they depend only on the constituents of the water and not on the illumination above the water: for a given water body the IOPs are the same for a Sun at the zenith and at 60 degrees. '
      'Second, they are additive: the IOP of a mixture is the sum of the IOPs of its components.\n\n'
      'This is what separates them from the apparent optical properties (AOPs) of the IOP–AOP lecture, which change with the Sun.',
      'Hai tính chất xác định các IOP. Thứ nhất, theo định nghĩa, chúng chỉ phụ thuộc các thành phần của nước và không phụ thuộc chiếu sáng phía trên mặt nước: với một khối nước cho trước, IOP như nhau khi Mặt Trời ở thiên đỉnh và ở 60 độ. '
      'Thứ hai, chúng có tính cộng: IOP của một hỗn hợp là tổng các IOP của các thành phần.\n\n'
      'Đó là điều phân biệt chúng với các tính chất quang học biểu kiến (AOP) của bài IOP–AOP, vốn đổi theo Mặt Trời.', v=3,
      ex=[E('The Sun moves from the zenith to 60° from the vertical over the same water. Which of these change: a, b, the downwelling irradiance? Explain.',
            'Mặt Trời dời từ thiên đỉnh tới 60° so với phương thẳng đứng trên cùng khối nước. Đại lượng nào đổi: a, b, độ rọi hướng xuống? Giải thích.',
            ('a and b do not change (they are IOPs); the downwelling irradiance changes because it depends on the illumination.',
             'a và b không đổi (chúng là IOP); độ rọi hướng xuống đổi vì nó phụ thuộc chiếu sáng.'),
            'Use the definition of an IOP given on the slide.',
            'Dùng định nghĩa IOP trên slide.', kind='concept')]),
    S(12, ('Optically significant components of natural waters', 'Các thành phần có ý nghĩa quang học của nước tự nhiên'),
      'Four classes of components: pure sea water; suspended particles, bigger than about 0.2 µm (phytoplankton, bacteria, detritus, mineral particles and so on); dissolved matter, the coloured dissolved organic matter (CDOM) or yellow substance; and air bubbles.\n\n'
      'The limit of 0.2 µm is also the practical limit of the filters used to separate "particulate" from "dissolved" in the measurements of slides 59–62.',
      'Bốn lớp thành phần: nước biển tinh khiết; các hạt lơ lửng, lớn hơn khoảng 0,2 µm (thực vật phù du, vi khuẩn, mảnh vụn hữu cơ, hạt khoáng…); vật chất hòa tan, chất hữu cơ hòa tan có màu (CDOM) hay chất vàng; và bọt khí.\n\n'
      'Giới hạn 0,2 µm cũng là giới hạn thực tế của các bộ lọc dùng để tách “hạt” khỏi “hòa tan” trong các phép đo của slide 59–62.', v=2,
      ex=[E('A filter with 0.2 µm pores is placed on the inlet of an instrument. Which optically significant components still pass through?',
            'Một bộ lọc lỗ 0,2 µm được đặt ở cửa vào của thiết bị. Các thành phần có ý nghĩa quang học nào vẫn đi qua?',
            ('Pure sea water and the dissolved matter (CDOM); the particles bigger than 0.2 µm are retained.',
             'Nước biển tinh khiết và vật chất hòa tan (CDOM); các hạt lớn hơn 0,2 µm bị giữ lại.'),
            'Use the size limit on the slide.',
            'Dùng giới hạn kích thước trên slide.', kind='concept')]),
    S(13, ('The biological pump', 'Bơm sinh học'),
      'A schematic of the biological pump (credit: United States Joint Global Ocean Flux Study). Phytoplankton take up CO₂ at the surface; the carbon goes through grazing, aggregate formation, respiration and excretion, zooplankton migration, bacterial decomposition of dissolved organic carbon, and the sinking of particles with a carbon flux at 100 m. Physical mixing exchanges water with the deep.\n\n'
      'The slide sets the biogeochemical stage: the optically significant components of slide 12 are the players of this cycle, so measuring them optically is a way to follow the carbon cycle.',
      'Sơ đồ bơm sinh học (nguồn: United States Joint Global Ocean Flux Study). Thực vật phù du hấp thu CO₂ ở bề mặt; carbon đi qua quá trình bị ăn, tạo hạt kết tụ, hô hấp và bài tiết, di cư của động vật phù du, vi khuẩn phân hủy carbon hữu cơ hòa tan, và sự chìm của các hạt với thông lượng carbon ở 100 m. Xáo trộn vật lý trao đổi nước với tầng sâu.\n\n'
      'Slide dựng bối cảnh sinh địa hóa: các thành phần có ý nghĩa quang học của slide 12 là các nhân vật của chu trình này, nên đo chúng bằng quang học là cách theo dõi chu trình carbon.', v=2,
      ex=[E('In which two ways does the slide show carbon leaving the surface layer towards depth?',
            'Slide cho thấy carbon rời lớp mặt xuống sâu theo hai cách nào?',
            ('By the sinking of particles (aggregates, a carbon flux at 100 m) and by physical mixing and zooplankton migration.',
             'Bằng sự chìm của các hạt (kết tụ, thông lượng carbon ở 100 m) và bằng xáo trộn vật lý và di cư của động vật phù du.'),
            'Look at the arrows pointing downwards in the drawing.',
            'Nhìn các mũi tên hướng xuống trong hình.', kind='concept')]),
    S(14, ('Case 1 and Case 2 waters', 'Nước Case 1 và Case 2'),
      'The basic concept of optical Case 1 and Case 2 waters of Morel and Prieur (1977), with the credit IOCCG 2000. The ternary diagram has three corners: P for phytoplankton (top), Y for yellow substances, that is CDOM (bottom left), and S for suspended material (bottom right). '
      'The top band is Case 1; the rest of the triangle is Case 2. The right triangle shows how to read the diagram with 20 % grid lines and a point x.\n\n'
      'Message: in Case 1 waters the optical properties covary with phytoplankton (P corner); in Case 2 waters the yellow substances and the suspended material vary independently of the phytoplankton.',
      'Khái niệm cơ bản về nước quang học Case 1 và Case 2 của Morel và Prieur (1977), nguồn IOCCG 2000. Giản đồ tam giác có ba đỉnh: P cho thực vật phù du (trên), Y cho chất vàng, tức CDOM (dưới trái), và S cho vật chất lơ lửng (dưới phải). '
      'Dải trên cùng là Case 1; phần còn lại của tam giác là Case 2. Tam giác bên phải chỉ cách đọc giản đồ với các đường lưới 20 % và một điểm x.\n\n'
      'Thông điệp: ở nước Case 1 các tính chất quang học biến thiên cùng với thực vật phù du (đỉnh P); ở nước Case 2 chất vàng và vật chất lơ lửng biến thiên độc lập với thực vật phù du.', v=3,
      why=('Case 1 and Case 2 is the hypothesis behind every standard ocean colour product.',
           'Case 1 và Case 2 là giả thuyết đứng sau mọi sản phẩm màu đại dương chuẩn; đó là một khái niệm nền của môn học.'),
      ex=[E('A water sample has the composition\n\n'
r'$$P=90\,\%,\qquad Y=5\,\%,\qquad S=5\,\%$$' '\n\n'
'on the ternary diagram. Which case is it, using the position of the top band of the slide?',
            'Một mẫu nước có thành phần\n\n'
r'$$P=90\,\%,\qquad Y=5\,\%,\qquad S=5\,\%$$' '\n\n'
'trên giản đồ tam giác. Nó thuộc trường hợp nào, dựa vào vị trí dải trên cùng của slide?',
            ('Case 1: it lies near the P corner, inside the top band, where the optical properties covary with phytoplankton.',
             'Case 1: nó nằm gần đỉnh P, trong dải trên cùng, nơi các tính chất quang học biến thiên cùng với thực vật phù du.'),
            'The fractions are only an example of ours; the exact boundary of the band is not given in percent on the slide.',
            'Các tỉ lệ chỉ là ví dụ của chúng ta; ranh giới chính xác của dải không ghi bằng phần trăm trên slide.', kind='concept'),
         E('Give the one-sentence difference between Case 1 and Case 2 waters.',
           'Nêu một câu sự khác nhau giữa nước Case 1 và Case 2.',
           ('Case 1: optical properties covary with phytoplankton. Case 2: yellow substances and suspended material vary independently of phytoplankton.',
            'Case 1: các tính chất quang học biến thiên cùng thực vật phù du. Case 2: chất vàng và vật chất lơ lửng biến thiên độc lập với thực vật phù du.'),
           'Read the message of the triangle.',
           'Đọc thông điệp của tam giác.', kind='concept')]),
    S(15, ('Where are Case 1 and Case 2 waters?', 'Nước Case 1 và Case 2 nằm ở đâu?'),
      'Four global maps (spring 2003, summer 2003, autumn 2003 and winter 2004) from Matsushita et al. (2012) classify the ocean into Case 1 waters (blue) and Case 2 waters (green); land is pale grey. '
      'The printed percentage of Case 1 waters is 83 % in spring, 81 % in summer and 87 % in both autumn and winter. The green Case 2 areas are mostly along the coasts and at high latitudes.\n\n'
      'Message: most of the ocean is Case 1, but the Case 2 zones are where people live and fish, and where the standard algorithms are least reliable.',
      'Bốn bản đồ toàn cầu (xuân 2003, hè 2003, thu 2003 và đông 2004) của Matsushita và cs. (2012) phân loại đại dương thành nước Case 1 (xanh lam) và nước Case 2 (xanh lục); đất liền màu xám nhạt. '
      'Tỉ lệ nước Case 1 được ghi là 83 % vào mùa xuân, 81 % vào mùa hè và 87 % cả mùa thu lẫn mùa đông. Các vùng Case 2 màu xanh lục chủ yếu dọc bờ biển và ở vĩ độ cao.\n\n'
      'Thông điệp: phần lớn đại dương là Case 1, nhưng các vùng Case 2 là nơi con người sống và đánh cá, và là nơi các thuật toán chuẩn kém tin cậy nhất.', v=2,
      ex=[E('Average the four printed percentages of Case 1 waters and give the share of Case 2 waters as the complement.',
            'Lấy trung bình bốn tỉ lệ nước Case 1 được ghi và cho tỉ lệ nước Case 2 là phần bù.',
            r'\begin{aligned}\frac{83+81+87+87}{4}&=84.5\,\%\\ 100\,\%-84.5\,\%&=15.5\,\%\end{aligned}',
            'The four percentages add up to 338, and the mean and its complement are\n\n'
r'$$\begin{aligned}83+81+87+87&=338\\ \frac{338}{4}&=84.5\,\%\\ 100\,\%-84.5\,\%&=15.5\,\%\end{aligned}$$' '\n\n'
'This is a simple mean of the four seasons, not an area-weighted value.',
            'Bốn tỉ lệ cộng lại là 338, còn trung bình và phần bù của nó là\n\n'
r'$$\begin{aligned}83+81+87+87&=338\\ \frac{338}{4}&=84.5\,\%\\ 100\,\%-84.5\,\%&=15.5\,\%\end{aligned}$$' '\n\n'
'Đây là trung bình đơn giản của bốn mùa, không có trọng số theo diện tích.',
            chk=['close((83+81+87+87)/4, 84.5, 1e-9)', 'close(100-84.5, 15.5, 1e-9)']),
         E('Where are the Case 2 waters found on the maps?', 'Các vùng nước Case 2 nằm ở đâu trên bản đồ?',
           ('Mostly along the coasts and at high latitudes.', 'Chủ yếu dọc bờ biển và ở vĩ độ cao.'),
           'The green areas.', 'Các vùng màu xanh lục.', kind='concept')]),
    S(16, ('Optical water classes', 'Các lớp nước quang học'),
      'The Optical Water Class framework is more suitable to account for the optical variability and complexity of natural waters (Loisel et al., 2023). The global map uses three-lobe projection and colours from 1 to 17; the colour bar goes from black and red (1 and 2) through brown, then green and yellow-green (3 to 8), then blue to violet and magenta (9 to 17).\n\n'
      'Reading of the map (qualitative): the violet and magenta classes fill the subtropical gyres, the blue classes the open ocean at mid latitudes, the green classes the coastal zones and upwellings, and the red classes the polar and most turbid areas. '
      'The numerical meaning of each class (for example its chlorophyll range) is not on the slide, so we do not quote one.',
      'Khung Lớp nước Quang học phù hợp hơn để tính đến sự biến thiên và phức tạp quang học của nước tự nhiên (Loisel và cs., 2023). Bản đồ toàn cầu dùng phép chiếu ba thùy và các màu từ 1 đến 17; thanh màu đi từ đen và đỏ (1 và 2) qua nâu, rồi xanh lục và lục vàng (3 đến 8), rồi xanh lam tới tím và đỏ tươi (9 đến 17).\n\n'
      'Cách đọc bản đồ (định tính): các lớp tím và đỏ tươi phủ các hoàn lưu cận nhiệt đới, các lớp xanh lam là đại dương khơi ở vĩ độ trung bình, các lớp xanh lục là vùng ven bờ và vùng nước trồi, các lớp đỏ là vùng cực và vùng đục nhất. '
      'Ý nghĩa số của từng lớp (ví dụ khoảng chlorophyll) không có trên slide nên ta không trích dẫn.', v=3,
      ex=[E('Why does the slide propose 17 classes instead of the two cases of Morel and Prieur?',
            'Vì sao slide đề xuất 17 lớp thay vì hai trường hợp của Morel và Prieur?',
            ('Because two cases do not describe the optical variability and complexity of natural waters well; a continuum of classes follows the variability better.',
             'Vì hai trường hợp không mô tả tốt sự biến thiên và phức tạp quang học của nước tự nhiên; một dãy các lớp bám sát sự biến thiên tốt hơn.'),
            'Read the sentence at the top of the slide.',
            'Đọc câu ở đầu slide.', kind='concept')]),
    S(17, ('The two main IOPs: a and the volume scattering function', 'Hai IOP chính: a và hàm tán xạ thể tích'),
      'The two main IOPs are the absorption coefficient a, in m⁻¹, and the volume scattering function (VSF) β, in m⁻¹ sr⁻¹, which is the angular distribution of the scattered power. '
      'The definitions are limits for an infinitely thin slab. Imagine a small volume ΔV of thickness Δr with an incident flux Φi. The absorbed flux Φa is the part lost inside; a is the absorbed fraction per unit path. '
      'The VSF β(ψ, λ) is the flux Φs scattered at angle ψ into a small solid angle ΔΩ, divided by the incident flux, the thickness and the solid angle.',
      'Hai IOP chính là hệ số hấp thụ a, đơn vị m⁻¹, và hàm tán xạ thể tích (VSF) β, đơn vị m⁻¹ sr⁻¹, tức phân bố góc của công suất tán xạ. '
      'Các định nghĩa là giới hạn cho một lớp mỏng vô hạn. Hãy hình dung một thể tích nhỏ ΔV dày Δr với thông lượng tới Φi. Thông lượng hấp thụ Φa là phần mất bên trong; a là phần hấp thụ trên một đơn vị đường đi. '
      'VSF β(ψ, λ) là thông lượng Φs tán xạ ở góc ψ vào một góc khối nhỏ ΔΩ, chia cho thông lượng tới, bề dày và góc khối.', v=3,
      eq=['iop_def'],
      ex=[E('A slab 0.10 m thick absorbs 2 % of the incident flux. Find a.',
            'Một lớp dày 0,10 m hấp thụ 2 % thông lượng tới. Tìm a.',
            r'a=\frac{\Phi_a/\Phi_i}{\Delta r}=\frac{0.02}{0.10\,\mathrm{m}}=0.20\,\mathrm{m^{-1}}',
            'The definition divides the absorbed fraction by the thickness:\n\n'
r'$$a=\frac{0.02}{0.10\,\mathrm{m}}=0.20\,\mathrm{m^{-1}}$$' '\n\n'
'For a thin slab this is a good approximation; for a thick one use the exponential of slide 59.',
            'Định nghĩa chia phần hấp thụ cho bề dày:\n\n'
r'$$a=\frac{0.02}{0.10\,\mathrm{m}}=0.20\,\mathrm{m^{-1}}$$' '\n\n'
'Với lớp mỏng đây là xấp xỉ tốt; với lớp dày dùng hàm mũ của slide 59.',
            chk='close(0.02/0.10, 0.20, 1e-9)'),
         E('The same slab scatters 0.001 % of the incident flux, 1e-5, into a solid angle of 0.01 sr at angle ψ. Find β(ψ).',
           'Cũng lớp đó tán xạ 0,001 % thông lượng tới, 1e-5, vào một góc khối 0,01 sr ở góc ψ. Tìm β(ψ).',
           r'\beta=\frac{\Phi_s/\Phi_i}{\Delta r\,\Delta\Omega}=\frac{10^{-5}}{0.10\times0.01}=0.010\,\mathrm{m^{-1}\,sr^{-1}}',
           'Divide the scattered fraction by the thickness and by the solid angle:\n\n'
r'$$\beta=\frac{10^{-5}}{0.10\times0.01}=0.010\,\mathrm{m^{-1}\,sr^{-1}}$$' '\n\n'
'The numbers are ours; they only illustrate the units.',
           'Chia phần tán xạ cho bề dày và cho góc khối:\n\n'
r'$$\beta=\frac{10^{-5}}{0.10\times0.01}=0.010\,\mathrm{m^{-1}\,sr^{-1}}$$' '\n\n'
'Các số là của chúng ta; chỉ để minh họa đơn vị.',
           chk='close(1e-5/(0.10*0.01), 0.010, 1e-9)'),
         E('Why does a have the unit m⁻¹ while the VSF has m⁻¹ sr⁻¹?',
           'Vì sao a có đơn vị m⁻¹ còn VSF có m⁻¹ sr⁻¹?',
           ('The VSF is also divided by the solid angle ΔΩ into which the power is scattered, which is in steradians.',
            'VSF còn được chia cho góc khối ΔΩ mà công suất tán xạ vào, tính bằng steradian.'),
           'Compare the two definitions.', 'So sánh hai định nghĩa.', kind='concept')]),
    S(18, ('The other IOPs derived from a and the VSF', 'Các IOP khác suy ra từ a và VSF'),
      'All the other IOPs derive from a and β. The total scattering coefficient b is the integral of the VSF over all directions. With symmetry of revolution it becomes\n\n'
r'$$b=2\pi\int_0^{\pi}\beta(\theta)\sin\theta\,\mathrm{d}\theta$$' '\n\n'
      'Splitting at 90 degrees gives the forward scattering b_f and the backscattering b_b, with the total as their sum:\n\n'
r'$$\begin{aligned}b_f&=2\pi\int_0^{\pi/2}\beta(\theta)\sin\theta\,\mathrm{d}\theta\\ b_b&=2\pi\int_{\pi/2}^{\pi}\beta(\theta)\sin\theta\,\mathrm{d}\theta\\ b&=b_f+b_b\end{aligned}$$' '\n\n'
'Finally the attenuation coefficient is the sum:\n\n'
r'$$c=a+b$$' '\n\n'
      'The backscattering coefficient b_b is the one that matters most for ocean colour, because it is the part of the scattered light that can come back toward a sensor.',
      'Mọi IOP khác đều suy ra từ a và β. Hệ số tán xạ toàn phần b là tích phân của VSF trên mọi hướng. Với đối xứng quay nó thành\n\n'
r'$$b=2\pi\int_0^{\pi}\beta(\theta)\sin\theta\,\mathrm{d}\theta$$' '\n\n'
      'Chia ở 90 độ cho tán xạ tiến b_f và tán xạ ngược b_b, với b bằng tổng của chúng:\n\n'
r'$$\begin{aligned}b_f&=2\pi\int_0^{\pi/2}\beta(\theta)\sin\theta\,\mathrm{d}\theta\\ b_b&=2\pi\int_{\pi/2}^{\pi}\beta(\theta)\sin\theta\,\mathrm{d}\theta\\ b&=b_f+b_b\end{aligned}$$' '\n\n'
'Cuối cùng hệ số suy giảm là tổng:\n\n'
r'$$c=a+b$$' '\n\n'
      'Hệ số tán xạ ngược b_b là hệ số quan trọng nhất cho màu đại dương, vì đó là phần ánh sáng tán xạ có thể quay trở lại về phía cảm biến.', v=3,
      eq=['iop_b'],
      ex=[E('For an isotropic VSF of 0.003 m⁻¹ sr⁻¹ find b, b_b and the backscattering ratio, that is b_b divided by b.',
            'Với VSF đẳng hướng bằng 0,003 m⁻¹ sr⁻¹ tìm b, b_b và tỉ số tán xạ ngược, tức b_b chia cho b.',
            r'\begin{aligned}b&=4\pi\beta=0.0377\,\mathrm{m^{-1}}\\ b_b&=2\pi\beta=0.0188\,\mathrm{m^{-1}}\\ \frac{b_b}{b}&=0.5\end{aligned}',
            'An isotropic β does not depend on the angle, so it comes out of the integral:\n\n'
r'$$b=2\pi\beta\int_0^{\pi}\sin\theta\,\mathrm{d}\theta=4\pi\beta=0.03770\,\mathrm{m^{-1}}$$' '\n\n'
'In the backward half the integral equals 1, which gives\n\n'
r'$$\int_{\pi/2}^{\pi}\sin\theta\,\mathrm{d}\theta=1\quad\Longrightarrow\quad b_b=2\pi\beta=0.01885\,\mathrm{m^{-1}}$$' '\n\n'
'and the ratio is exactly one half. Real sea water is strongly forward-peaked, with a backscattering ratio of a few percent.',
            'β đẳng hướng không phụ thuộc góc nên đứng ra ngoài tích phân:\n\n'
r'$$b=2\pi\beta\int_0^{\pi}\sin\theta\,\mathrm{d}\theta=4\pi\beta=0.03770\,\mathrm{m^{-1}}$$' '\n\n'
'Ở nửa sau tích phân bằng 1, nên\n\n'
r'$$\int_{\pi/2}^{\pi}\sin\theta\,\mathrm{d}\theta=1\quad\Longrightarrow\quad b_b=2\pi\beta=0.01885\,\mathrm{m^{-1}}$$' '\n\n'
'và tỉ số đúng bằng một nửa. Nước biển thật thiên mạnh về phía trước, với tỉ số tán xạ ngược chỉ vài phần trăm.',
            chk=['close(4*pi*0.003, 0.0377, 0.00005)', 'close(2*pi*0.003, 0.01885, 0.00005)', 'close(2*pi*0.003/(4*pi*0.003), 0.5, 1e-12)']),
         E('Given the values\n\n'
r'$$a=0.05\,\mathrm{m^{-1}},\qquad b=0.20\,\mathrm{m^{-1}}$$' '\n\n'
'find c, then the single-scattering albedo, which is b divided by c.',
           'Cho các giá trị\n\n'
r'$$a=0.05\,\mathrm{m^{-1}},\qquad b=0.20\,\mathrm{m^{-1}}$$' '\n\n'
'hãy tìm c, rồi albedo tán xạ đơn, bằng b chia cho c.',
           r'\begin{aligned}c&=a+b=0.25\,\mathrm{m^{-1}}\\ \frac{b}{c}&=0.80\end{aligned}',
           'The attenuation is the sum and the albedo is the ratio:\n\n'
r'$$\begin{aligned}c&=0.05+0.20=0.25\,\mathrm{m^{-1}}\\ \frac{b}{c}&=\frac{0.20}{0.25}=0.80\end{aligned}$$' '\n\n'
'The ratio says that 80 % of the interactions are scatterings (a typical value for turbid water; the numbers are ours).',
           'Suy giảm là tổng còn albedo là tỉ số:\n\n'
r'$$\begin{aligned}c&=0.05+0.20=0.25\,\mathrm{m^{-1}}\\ \frac{b}{c}&=\frac{0.20}{0.25}=0.80\end{aligned}$$' '\n\n'
'Tỉ số này nói rằng 80 % tương tác là tán xạ (giá trị thường gặp ở nước đục; số là của chúng ta).',
           chk=['close(0.05+0.20, 0.25, 1e-12)', 'close(0.20/0.25, 0.80, 1e-12)'])]),
    S(19, ('Additivity of the IOPs', 'Tính cộng của các IOP'),
      'Because IOPs are additive, each one is the sum of the contributions of the components: the absorption adds the terms of water, coloured dissolved matter, phytoplankton and non-algal particles, the scattering adds water and particles, and the backscattering likewise:\n\n'
r'$$\begin{aligned}a&=a_w+a_{\mathrm{CDOM}}+a_{\mathrm{ph}}+a_{\mathrm{NAP}}\\ b&=b_w+b_p\\ b_b&=b_{bw}+b_{bp}\end{aligned}$$' '\n\n'
      'The slide concludes that this additivity allows the development of separate models for the IOPs of the various constituents of sea water.\n\n'
      'This sentence is the plan of the next parts: pure water (slides 20–27), absorption (28–45), particle scattering (46–58).',
      'Vì IOP có tính cộng, mỗi IOP là tổng đóng góp của các thành phần: hấp thụ cộng các số hạng của nước, chất hòa tan có màu, thực vật phù du và hạt không phải tảo, tán xạ cộng nước và hạt, và tán xạ ngược cũng vậy:\n\n'
r'$$\begin{aligned}a&=a_w+a_{\mathrm{CDOM}}+a_{\mathrm{ph}}+a_{\mathrm{NAP}}\\ b&=b_w+b_p\\ b_b&=b_{bw}+b_{bp}\end{aligned}$$' '\n\n'
      'Slide kết luận rằng tính cộng này cho phép xây dựng các mô hình riêng cho IOP của từng thành phần của nước biển.\n\n'
      'Câu này là kế hoạch cho các phần tiếp theo: nước tinh khiết (slide 20–27), hấp thụ (28–45), tán xạ hạt (46–58).', v=3,
      why=('The whole course is organised around this sum; "compute a(λ) from its components" is the basic calculation of the part that follows.',
           'Cả môn học được tổ chức quanh tổng này; “tính a(λ) từ các thành phần” là phép tính cơ bản của phần tiếp theo.'),
      eq=['additivity'],
      ex=[E('At one wavelength the four terms are\n\n'
r'$$\begin{aligned}a_w&=0.0145\,\mathrm{m^{-1}}, & a_{\mathrm{CDOM}}&=0.020\,\mathrm{m^{-1}},\\ a_{\mathrm{ph}}&=0.030\,\mathrm{m^{-1}}, & a_{\mathrm{NAP}}&=0.010\,\mathrm{m^{-1}}\end{aligned}$$' '\n\n'
'(numbers ours, for practice). Find a and the share of the phytoplankton.',
            'Ở một bước sóng bốn số hạng là\n\n'
r'$$\begin{aligned}a_w&=0.0145\,\mathrm{m^{-1}}, & a_{\mathrm{CDOM}}&=0.020\,\mathrm{m^{-1}},\\ a_{\mathrm{ph}}&=0.030\,\mathrm{m^{-1}}, & a_{\mathrm{NAP}}&=0.010\,\mathrm{m^{-1}}\end{aligned}$$' '\n\n'
'(số của chúng ta, để luyện tập). Tìm a và tỉ lệ của thực vật phù du.',
            r'\begin{aligned}a&=0.0145+0.020+0.030+0.010=0.0745\,\mathrm{m^{-1}}\\ \frac{a_{\mathrm{ph}}}{a}&=0.40\end{aligned}',
            'The sum is 0.0745 m⁻¹. The phytoplankton share is\n\n'
r'$$\frac{a_{\mathrm{ph}}}{a}=\frac{0.030}{0.0745}=0.4027$$' '\n\n'
'that is, about 40 %.',
            'Tổng là 0,0745 m⁻¹. Tỉ lệ của thực vật phù du là\n\n'
r'$$\frac{a_{\mathrm{ph}}}{a}=\frac{0.030}{0.0745}=0.4027$$' '\n\n'
'tức khoảng 40 %.',
            chk=['close(0.0145+0.020+0.030+0.010, 0.0745, 1e-9)', 'close(0.030/0.0745, 0.4027, 0.0001)']),
         E('Which IOP is not given as a sum with a CDOM term, and why?',
           'IOP nào không được viết thành tổng có số hạng CDOM, và vì sao?',
           ('The scattering b (and b_b): the slide lists only water and particles, because dissolved matter scatters very little.',
            'Tán xạ b (và b_b): slide chỉ liệt kê nước và hạt, vì vật chất hòa tan tán xạ rất ít.'),
           'Compare the three sums of the slide.', 'So sánh ba tổng của slide.', kind='concept')]),
]
