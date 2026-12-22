# RSA Lecture 2 — Cloud classification; Basic interpretation of satellite images (VIS/IR/WV)
# Soát bằng mắt từng trang (phương pháp E), đối chiếu với text layer `pdftotext_per_page.txt`
# Nguồn: RSA_Lecture2_Clouds_VIS_IR_WV.pdf (66 trang, Thanh Ngo-Duc, USTH)
# Mọi số trang dưới đây = số trang PDF = số hiển thị ở góc slide (khi có).
# Quy ước mô tả giống hệt file mẫu Lecture 1 (OCR_output/RSA_Lecture1/ocr_raw/slide_by_slide_review.md).

## Trang 1-2 — Bìa + Outline (TRÙNG với Lecture 1)
Bìa "Remote sensing of the atmosphere / Meteorological Aspects", Thanh Ngo-Duc. Trang 2 lặp lại
đúng outline 5 mục của cả môn RSA (giống hệt trang 1-3 của Lecture 1). Không có nội dung riêng,
không cần lecture-walkthrough card riêng cho 2 trang này (ghi gộp 1 dòng khi viết walkthrough).

## Trang 3 — Clouds (định nghĩa WMO + cơ chế hình thành)
"WMO Definition: 'An aggregate of minute, suspended particles of water or ice, or both, that are
in sufficient concentrations to be visible'". Cơ chế hình thành: 90% do làm lạnh đoạn nhiệt
(adiabatic cooling), 10% do làm lạnh đẳng áp (isobaric cooling) hoặc bổ sung hơi nước. Liên hệ độ
ổn định khí quyển: ổn định → dạng tầng (stratiform); bất ổn định → dạng tích/vun (cumuliform).
Không có câu hỏi Q trên trang này.

## Trang 4 — Q1: Role of cloud?
**Q1: Role of cloud?** — đáp án NẰM NGAY TRÊN TRANG: điều hoà cân bằng năng lượng Trái Đất (quá
trình bức xạ, tái phân bố nhiệt); cần thiết cho mưa; chỉ thị loại quá trình khí quyển nào đang xảy
ra.

## Trang 5 — Cloud observations
Ảnh minh hoạ 3 phương pháp quan trắc mây: **ceilometer** (sơ đồ thật, có SỐ LIỆU: 2 lớp mây ở
~0.4 km — "Total travel of light: 0.8km", 13.3 µs — và ~0.7 km — "Total travel of light: 1.4km",
23.3 µs — "Backscatter signal (arb.unit.)" theo trục Altitude (km) 0-1.5); **satellite** (ảnh vệ
tinh nhìn Trái Đất từ quỹ đạo); **human observation** (ảnh mây Ci thật, người gỗ chỉ tay).
⚠️ **Lỗi/nghi vấn nguồn**: thời gian truyền ánh sáng ghi trên sơ đồ ceilometer (13.3 µs cho 0.8 km,
23.3 µs cho 1.4 km) KHÔNG khớp với vận tốc ánh sáng thật (2×400 m / 3×10^8 m/s ≈ 2.7 µs, không phải
13.3 µs — lệch khoảng gấp 5 lần, dù TỈ LỆ giữa 2 giá trị thời gian (23.3/13.3=1.75) khớp đúng tỉ lệ
giữa 2 quãng đường (1.4/0.8=1.75), tức sơ đồ tự nhất quán nội bộ nhưng không khớp hằng số vật lý
thật — nhiều khả năng đây là ảnh minh hoạ gốc (stock image) không phải số liệu riêng của giảng
viên; cần nói "ảnh minh hoạ nguyên lý ceilometer, tỉ lệ thời gian/khoảng cách tự nhất quán" thay vì
khẳng định các số khớp hằng số vận tốc ánh sáng — xem verify ở data/verify/verify_lecture2.py.

## Trang 6 — Cloud classification (3 loại cơ bản + phân loại theo độ cao)
"3 basic cloud types: Cirrus (Latin: hair) – fibrous; Stratus (Latin: flat) – sheet-like laminar
clouds; Cumulus (Latin: heaped up) - strong vertical architecture". Phân loại theo độ cao: **High
clouds**: cloud top > 400 hPa (~8-18 km); **Mid-level clouds**: giữa 600 hPa và 400 hPa (4-8 km);
**Low clouds**: cloud top < 600 hPa (<4 km). Không có hình, không câu hỏi.

## Trang 7 — ⚠️ KHÔNG có trong text layer — Bảng "CLOUD CLASSIFICATION & NOMENCLATURE"
Toàn bộ nội dung CHỈ thấy được bằng ảnh (infographic đầy đủ): tiêu đề "3 criteria: base height -
shape and thickness"; bảng 3 cột (STRATO/CUMULO/NIMBO) × 3 hàng độ cao (HIGH 8-18km (CIRRO-)/
MIDDLE 4-8km (ALTO-)/LOW 2km-surface): Cirrostratus & Cirrocumulus (cao); Altostratus & Altocumulus
(giữa); Stratus/Stratocumulus & Cumulus (thấp); cột NIMBO (rain-bearing/multi-level/vertical):
Nimbostratus & Cumulonimbus. Đây là bảng tổng hợp danh pháp 10 chi mây chuẩn nhất trong cả bài,
dùng làm khung tham chiếu xuyên suốt phần Q3-Q20 (trang 19-36).

## Trang 8 — ISCCP Cloud Classification Diagram (Cloud Top Pressure vs Optical Thickness)
⚠️ KHÔNG có trong text layer (chỉ tiêu đề "Cloud classification" + số "8"). Ảnh: "ISCCP CLOUD
CLASSIFICATION DIAGRAM — Based on Cloud Top Pressure (mb) vs. Cloud Optical Thickness". Lưới 3×3:
trục dọc Cloud Top Pressure (mb): 50/180/310 (HIGH), 310/440/560 (MIDDLE), 560/680/800/1000 (LOW);
trục ngang Cloud Optical Thickness: 0/1.3/3.6/9.4/23/60/379 (Thin/Moderate/Thick). 9 ô: CIRRUS,
CIRROSTRATUS, DEEP CONVECTION (cao); ALTOCUMULUS, ALTOSTRATUS, NIMBOSTRATUS (giữa); CUMULUS,
STRATOCUMULUS, STRATUS (thấp). Dưới ảnh: "Clouds that allow most of the sunlight hitting them to
pass through → optically thin. Clouds that reflect most of the sunlight hitting them → optically
thick." Đây là bảng số liệu ISCCP chuẩn quốc tế thật (có thể trích dẫn nguyên văn ngưỡng áp
suất/độ dày quang học).

## Trang 9 — Cloud Atlas: 4 ảnh mây thật CHƯA có nhãn (bài tập nhận diện ngầm)
⚠️ Không có trong text layer (chỉ có dòng nguồn). 4 ảnh mây trời thật cạnh nhau, không chú thích —
sẽ được gắn nhãn ở trang 10. Nguồn: "Cloud Atlas (http://www.clouds-online.com)".

## Trang 10 — Cloud Atlas: ĐÁP ÁN cho 4 ảnh ở trang 9
**Cirrus (Ci)**: "Fibrous, threadlike, white feather clouds of ice crystals, whose form resembles
hair curls". **Cirrocumulus (Cc)**: "Fleecy cloud; Cloud banks of small, white flakes." **Cirrostratus
(Cs)**: "Milky, translucent cloud veil of ice crystals, which sometimes causes halo appearances
around moon and sun." **Cumulonimbus (Cb)**: "In the middle or lower level developing
thundercloud, which mostly up-rises into the upper level". Đây là 4/10 mô tả định nghĩa chi mây
chuẩn dùng xuyên suốt bài — nguyên văn tiếng Anh của Cloud Atlas, nên trích dẫn đúng nguyên văn khi
viết lecture walkthrough.

## Trang 11 — Cloud Atlas: 3 ảnh mây thật CHƯA có nhãn khác (Ac/As/Nb)
⚠️ Không có trong text layer. 3 ảnh: mây xám dạng vảy/cuộn (sẽ = Altocumulus), ảnh mặt trời mờ qua
lớp mây xám đều (sẽ = Altostratus), ảnh mây đen tối có tia sáng xuyên qua (sẽ = Nimbostratus). Gắn
nhãn ở trang 12.

## Trang 12 — Cloud Atlas: ĐÁP ÁN cho 3 ảnh ở trang 11
**Altocumulus (Ac)**: "Grey cloud bundles, sheds or rollers, compound like rough fleecy cloud,
which are often arranged in banks." **Altostratus (As)**: "Dense, gray layer cloud, often evenly
and opaquely, which lets the sun shine through only a little." **Nimbostratus (Nb)**: "Rain cloud.
Grey, dark layer cloud, indistinct outlines". Hoàn tất 7/10 định nghĩa chi mây chuẩn (cùng trang
10).

## Trang 13 — Cloud Atlas: 3 ảnh thật khác, chưa nhãn + Q2
⚠️ Không có trong text layer đầy đủ (chỉ có dòng Cloud Atlas + "Q2"). 3 ảnh: mây tích rải rác trời
xanh (sẽ = Cumulus), mây dải sọc hoàng hôn (sẽ = Stratocumulus), mây xám đều phủ kín (sẽ = Stratus).
**Q2: What is today's cloud type?** — đây là câu hỏi THẢO LUẬN MỞ (hỏi học viên quan sát bầu trời
hôm học thực tế), KHÔNG có đáp án cố định — cần ghi rõ là câu hỏi tương tác tại lớp, không phải câu
hỏi có đáp số khi đưa vào lecture walkthrough.

## Trang 14 — Cloud Atlas: ĐÁP ÁN cho 3 ảnh ở trang 13 + lặp lại Q2
**Cumulus (Cu)**: "Heap cloud with flat basis in the middle or lower level, whose vertical
development reminds of the form of towers, cauliflower or cotton." **Stratocumulus (Sc)**: "Cloud
plaices, rollers or banks compound dark gray layer cloud." **Stratus (St)**: "Evenly grey, low
layer cloud, which causes fog or fine precipitation and is sometimes frazzled." Hoàn tất ĐỦ 10/10
định nghĩa chi mây chuẩn (Ci, Cc, Cs, Cb, Ac, As, Nb, Cu, Sc, St) rải trên 4 trang 10/12/14 + text
layer trang 6.

## Trang 15 — ⚠️ KHÔNG có trong text layer — Sơ đồ Chris Klaus CHƯA điền nhãn (bài tập ngầm)
Ảnh minh hoạ cổ điển "Chris Klaus" (mây ở các độ cao khác nhau trên nền đồng quê) với CÁC Ô CHỮ
NHẬT XANH TRỐNG thay cho tên mây — đây là phiên bản animation PowerPoint bị "đứng hình" ở bước
trước khi nhãn xuất hiện (khi xuất PDF, hoạt hoạ mất, chỉ còn khung trống). Dùng làm bài tập tự
đoán trước khi xem trang 16.

## Trang 16 — Sơ đồ Chris Klaus ĐÃ điền đủ nhãn = ĐÁP ÁN cho trang 15
Cùng hình, đầy đủ nhãn: Contrails, Cirrus, Cirrocumulus, Cirrostratus (trên cao); Altostratus,
Altocumulus (giữa); Cumulonimbus, Nimbostratus, Stratocumulus, Cumulus, Stratus, Fog (thấp/bề
mặt). Đây là hình tổng hợp trực quan tốt nhất bài về vị trí tương đối của mọi loại mây + sương mù,
nên dùng làm hình neo (anchor) khi dạy mục cloud classification.

## Trang 17 — Identification of cloud types (4 tiêu chí nhận diện)
Đầy đủ trong text layer: (1) by forms — St/Ci/Convective clouds; (2) by texture — stratiform mượt
đều, convective gồ ghề; (3) by movement — gió tầng cao mạnh hơn nên mây tầng cao (Ci) di chuyển
nhanh hơn St/Sc/Cu, mây dày/cao (Cb) di chuyển theo tốc độ gió trung bình (chậm hơn Ci); (4) by
changes with time — mây đối lưu đổi dạng/độ cao nhanh, mây tầng ít đổi, Ci ít đổi hơn Cb. Không có
hình, đây là 4 tiêu chí lý thuyết nhận diện mây từ ảnh vệ tinh — nối trực tiếp sang mục VIS/IR sau.

## Trang 18 — ⚠️ KHÔNG có trong text layer — "CLOUD TYPE IDENTIFICATION DIAGRAM" (VIS vs IR)
Sơ đồ 2 trục: trục tung "Infrared image" (Dark↔Bright), trục hoành "Visible image" (Dark↔Bright).
Các hình ellipse chồng lấp định vị 7 loại mây theo độ sáng VIS/IR: **St** (tối cả 2 trục — thấp,
ấm); **Sc** (tối-vừa); **Cu** (trung bình 2 trục); **thin Ci** (sáng IR, tối-vừa VIS — mỏng nên ít
phản xạ nhưng lạnh/cao nên IR sáng theo quy ước "âm bản"); **Cm=Altocumulus** (giữa); **Cg=Cumulus
congestus** (khá sáng cả 2); **thick Ci** và **Cb** (sáng nhất cả 2 trục — dày, cao, lạnh). Đây là
sơ đồ khái niệm tổng hợp then chốt nối 2 kênh VIS và IR — nên dùng làm hình neo cho toàn bộ phần
VIS+IR phía sau.

## Trang 19 — Q3: Which cloud type? → Cumulonimbus Cb
Ảnh mây Cb thật, cột mây vun cao điển hình trên nền thành phố + núi xa. Câu hỏi và đáp án đều trên
cùng 1 trang (giống hệt toàn bộ chuỗi Q3-Q20 bên dưới — không ghi lại format chung mỗi trang, chỉ
ghi ảnh gì + đáp án).

## Trang 20 — Q4: Which cloud type? → Altostratus As
Ảnh bầu trời xám đều, mặt trời mờ xuyên qua, có cây cọ.

## Trang 21 — Q5: Which cloud type? → Cirrus Ci
Ảnh mây Ci thật (ảnh người gỗ chỉ tay, TRÙNG với ảnh "human observation" ở trang 5).

## Trang 22 — Q6: Which cloud type? → Cirrostratus Cs
Ảnh bầu trời xanh nhạt phủ màn mây mỏng đều, mờ ảo. ⚠️ Trang này KHÔNG có số trang hiển thị trên
slide (text layer không ghi số 22, chỉ có nội dung).

## Trang 23 — Q7: Which cloud type? → Altocumulus Ac
Ảnh bầu trời phủ kín các vệt mây nhỏ xếp hàng đều, có cây.

## Trang 24 — Q8: Which cloud type? → Stratocumulus Sc
Ảnh mây dải kéo dài trên nền núi tuyết New Zealand, có đồng cỏ vàng.

## Trang 25 — Q9: Which cloud type? → Stratus St
Ảnh bầu trời xanh đậm phủ các dải mây ngang mảnh lúc hoàng hôn/bình minh.

## Trang 26 — Q10: Which cloud type? → Cumulus Cu
Ảnh mây tích trắng đẹp trên nền núi tuyết Colorado.

## Trang 27 — Q11: Which cloud type? → Nimbostratus Nb
Ảnh bầu trời xám đặc, cây trụi lá phía trước — điển hình trời âm u sắp/đang mưa nhỏ liên tục.

## Trang 28 — Q12: Which cloud type? → Cumulus
Ảnh mây tích lớn trên cánh đồng, ảnh có watermark "© Stefan Kämpfe".

## Trang 29 — Q13: Which cloud type? → Stratocumulus
Ảnh mây dải sọc phản chiếu trên mặt hồ lúc hoàng hôn (cảnh đẹp, núi xa).

## Trang 30 — Q14: Which cloud type? → Cumulonimbus
Ảnh mây dông lớn, nền tối, watermark "© Jarmo Koistinen".

## Trang 31 — Q15: Which cloud type? → Altostratus
Ảnh cầu đá cổ (Richmond Bridge) dưới bầu trời xám đều, mặt trời mờ, watermark "© Michael Bruhn".

## Trang 32 — Q16: Which cloud type? → Altocumulus
Ảnh bầu trời phủ vảy mây nhỏ đều lúc hoàng hôn, cây trụi lá, watermark "© Frank Le Blancq".

## Trang 33 — Q17: Which cloud type? → Altocumulus (lenticular clouds) ⭐
Ảnh THẬT RẤT ĐẸP về mây thấu kính (lenticular) dạng xếp lớp cong như đĩa bay, watermark "© Matthew
Clark" — ví dụ kinh điển về Ac dạng đặc biệt hình thành do sóng địa hình (orographic wave), giá trị
sư phạm cao, nên nhấn mạnh khi giảng.

## Trang 34 — Q18: Which cloud type? → Cirrus
Ảnh mây Ci dạng vệt lông chim rõ nét trên nền lá mùa thu, watermark "© Michael C. Hanna".

## Trang 35 — Q19: Which cloud type? → Cirrostratus covering the whole sky ⭐
Ảnh THẬT về quầng mặt trời 22° (halo) + 2 "sun dog" (ảo nhật) 2 bên — bằng chứng thị giác trực tiếp
cho hiện tượng khúc xạ qua tinh thể băng của Cs, watermark "© Usynina Luybov". Giá trị sư phạm rất
cao (halo là dấu hiệu Cs kinh điển, liên hệ được tới quang học tinh thể băng).

## Trang 36 — Q20: Which cloud type? → Cirrocumulus
Ảnh bầu trời gợn sóng nhỏ đều nhìn từ dưới lên qua khe tường gạch, watermark "© George Anderson".
Kết thúc chuỗi 18 câu hỏi nhận diện mây (Q3-Q20), đủ 10 chi mây được hỏi lặp lại (một số chi hỏi 2
lần: Cu, Sc, Cb, As, Ac mỗi loại xuất hiện 2 lần trong 18 câu).

## Trang 37 — 4. Basic interpretation... + Q: Channels for meteorological purposes?
⭐ Biểu đồ CHUẨN QUỐC TẾ "EARTH'S ATMOSPHERIC TRANSMISSION SPECTRUM" (0.2µm–1.0m), trục dọc %
Atmospheric transmission, đánh dấu đầy đủ UV/Visible (Blue/Green/Red)/Reflected IR/Thermal
(emitted) IR/Microwave, cùng các dải hấp thụ O2, O3, H2O, CO2. Đây CHÍNH LÀ đáp án trực quan cho
câu hỏi "Channels for meteorological purposes?": các kênh vệ tinh khí tượng đặt tại các CỬA SỔ khí
quyển (nơi % truyền qua cao) hoặc CỐ Ý đặt tại dải hấp thụ (như kênh hơi nước) tuỳ mục đích quan
trắc.

## Trang 38 — VIS: đặc trưng + Q: What time in Vietnam? (×2, có đáp án trên ảnh)
"VIS characteristics: wavelength; intensity of reflected sunlight; daytime; High/low reflectance →
bright/dark". 2 ảnh cầu Trái Đất thật (MTSAT), mỗi ảnh có đáp án IN SẴN dưới ảnh: "MTSAT, 7am VNT
29/11/2011" và "MTSAT, 4pm VNT 29/11/2011" — câu hỏi "What time in Vietnam?" đã có đáp án ngay trên
chính ảnh (không phải ẩn).

## Trang 39 — ⚠️ KHÔNG có trong text layer — Bảng ALBEDO (%) đầy đủ 8 dòng ⭐
Bảng số liệu THẬT, dùng được để verify/so sánh: 1. Large Cb: 92%; 2. Smaller Cb: 86%; 3. Cu & SC
over land: 69%; 4. St of 0.5km thickness over ocean: 60%; 5. Snow: 59%; 6. Ci over land: 36%; 7.
Sand: 27%; 8. Ocean: 8%. Đây là bộ số liệu albedo chuẩn dùng trực tiếp cho MCQ/bài tập so sánh độ
sáng VIS.

## Trang 40 — VIS: Bright/Gray/Dark + ảnh bão Damrey thật (2 nguồn vệ tinh)
"Bright: high reflectance → Cb, other thick clouds, snow, …; Gray: thin cloud ….; Dark: water,
vegetation". 2 ảnh thật: "Damrey Tropical Cyclone at 08:10 UTC on Nov 3, 2017. VIS from
JMA/Himawari-8" và "Damrey Tropical Cyclone on Nov 3, 2017. VIS from MODIS (METOP-B)" — cùng 1 cơn
bão, 2 vệ tinh khác nhau, dùng so sánh độ phân giải/góc nhìn.

## Trang 41 — Q: Which one has a higher albedo? (Thick vs Thin cloud) ⭐
Sơ đồ 2 khối hình thang xanh: "Thick cloud" (lớn) và "Thin cloud" (nhỏ), nối bằng dấu ">" (ký hiệu
toán học, KHÔNG phải chữ) chỉ hướng từ khối lớn sang khối nhỏ — đây CHÍNH LÀ đáp án trực quan: mây
dày có albedo CAO HƠN mây mỏng (khớp đúng bảng albedo trang 39: Large Cb 92% > Ci 36%).

## Trang 42 — Q: Which one has a higher albedo? (Smaller vs Bigger droplets) ⭐
Cùng mẫu sơ đồ ">": "Smaller droplets cloud" > "Bigger droplets cloud" — đáp án: mây có GIỌT NHỎ
HƠN có albedo CAO HƠN (nguyên lý vật lý mây: số lượng giọt nhiều/nhỏ tán xạ ánh sáng hiệu quả hơn
cùng lượng nước lỏng — liên quan hiệu ứng Twomey/aerosol indirect effect, có thể nhắc sơ lược khi
giảng).

## Trang 43 — Q: Which one has a higher albedo? (More water droplets vs Ice droplets) ⭐
Cùng mẫu sơ đồ ">": "More water droplets cloud" > "Ice droplets cloud" — đáp án theo đúng thiết kế
slide: mây nhiều giọt NƯỚC LỎNG có albedo cao hơn mây có tinh thể BĂNG (ở cùng bối cảnh so sánh của
giảng viên) — cần nói rõ đây là so sánh minh hoạ theo thiết kế slide (số đông giọt nước lỏng mịn),
không phải định luật tuyệt đối cho mọi trường hợp băng/nước.

## Trang 44 — Nguyên tắc kết cấu (texture): Stratiform mượt vs Convective gồ ghề + Q (Ci)
Lặp lại ảnh Chris Klaus đã nhãn đầy đủ (trang 16) kèm chú thích "Stratiform: smooth & uniform;
Convective: Rough & uneven". **Q: Can we see thin cirrus well on VIS imagery?** — không có đáp án
chữ trên trang, nhưng suy ra được từ bảng albedo trang 39 (Ci over land chỉ 36%, thấp hơn nhiều so
với mây dày 86-92%): Ci mỏng khó thấy rõ/tương phản kém trên ảnh VIS.

## Trang 45 — VIS: ảnh thật Việt Nam + Q? (bóng mây chỉ cấu trúc thẳng đứng)
Ảnh vệ tinh VIS thật phủ Việt Nam/Đông Nam Á (có đường biên giới xanh lá, lưới toạ độ xanh dương),
4 mũi tên xanh dương chỉ vào VÙNG BÓNG ĐỔ cạnh các cụm mây sáng ở góc trên-trái ảnh, nhãn "Q?" màu
đỏ. Đây là minh hoạ cách nhận biết mây phát triển thẳng đứng (Cb) qua BÓNG mây đổ trên nền mây/đất
thấp hơn khi góc chiếu mặt trời thấp — không có đáp án chữ, cần giải thích bằng lý thuyết bóng đổ
khi viết lời giảng.

## Trang 46 — 3 câu hỏi thảo luận mở (KHÔNG có đáp án trên slide) ⭐
**Q: Fog and St cloud are not as thick as some other types of cloud, however why are their albedos
relatively high?** **Q: Cb is strongly vertically developed → bright in VIS. Cu in some cases has
albedo higher than that of Cb → why?** **Q: With VIS imagery, low clouds and snow are difficult to
separate. So what should we do to separate them?** — cả 3 đều là câu hỏi tư duy mở, không có đáp án
trên slide, cần giải thích bằng kiến thức vật lý mây chuẩn khi viết lời giảng (không bịa "đáp án
trên slide" khi không có).

## Trang 47 — IR: đặc trưng + 3 câu hỏi mở (KHÔNG có đáp án trên slide)
"Thermal InfraRed (IR): 10.5-12.5µm. International convention: use the negative version of IR
images for comparison with the traditional VIS ones." 3 câu hỏi: "Q: Advantage?"; "Q: In IR, high
cloud should be bright or dark? And low cloud?"; "Q. Fog can be seen in VIS but can not be clearly
seen in IR. Why?" — không có đáp án chữ trên trang (khớp với các ảnh minh hoạ/đáp án ở các trang
sau).

## Trang 48 — Q: Which one is VIS, which one is IR? — CÓ đáp án
2 ảnh MTSAT cùng thời điểm (11:00JST 29/11/2011), đáp án ghi ngay dưới ảnh: trái = "IR MTSAT,
11:00JST", phải = "VIS MTSAT, 11:00JST". Thêm câu hỏi mở "Q: Show the common & different points?"
không có đáp án chữ.

## Trang 49 — Recall: Some Physics — CÔNG THỨC PLANCK ⭐⭐⭐ (công thức quan trọng nhất bài)
"T: real physical temperature. Tb: brightness temperature. Tb can be estimated using the Planck
function:" B(λ,Tb) = c1 / [λ^5 (e^(c2/(λTb)) − 1)], và dạng ĐẢO để tính Tb từ bức xạ đo được:
Tb = c2 / [λ ln(c1/(λ^5 B_λ) + 1)]. Hằng số cho TRONG SLIDE: **c1 = 1.191044×10⁻⁵
(mW/m²/ster/cm⁻⁴)**, **c2 = 1.438769×10⁻⁵ (cm·deg K)** ⚠️ (đơn vị c2 ghi "×10⁻⁵" trên slide nhưng
giá trị số 1.438769 với số mũ -5 không khớp quy ước thường gặp c2≈1.4388 CM·K (không nhân 10⁻⁵) —
rất có thể đây là LỖI ĐÁNH MÁY số mũ trên slide gốc (nên là c2 = 1.438769 cm·K, KHÔNG nhân thêm
10⁻⁵) vì giá trị chuẩn vật lý hc/k_B = 1.4387752 cm·K khớp gần như tuyệt đối với "1.438769" (sai
khác ở chữ số thứ 6) — trong khi "1.438769×10⁻⁵" sẽ sai lệch 5 bậc độ lớn so với hằng số vật lý
chuẩn. **CẦN VERIFY BẰNG PYTHON Ở STAGE 3** (tính c1=2hc² và c2=hc/k_B bằng hằng số CODATA, đổi đơn
vị sang cm/mW/m²/ster, so khớp với 2 số in trên slide) trước khi dùng công thức này cho bài tập —
nếu xác nhận lỗi đánh máy số mũ của c2 thì PHẢI nêu rõ trong lời giảng, không chép nguyên số mũ sai.
λ tính bằng cm, T bằng K. Mũi tên cuối: Tb → T → cloud top height (brightness temperature dùng suy
ra nhiệt độ thật rồi suy ra độ cao đỉnh mây qua profile nhiệt độ khí quyển chuẩn).

## Trang 50 — IR: Warm/cold T + ảnh bão Kammuri thật (thang màu brightness temperature) ⭐
"Warm T (0-30°C) → land or ocean with cloud-free. T decreases → cloud develop higher. Very cold T
→ a possibility of very strong convective activities." Ảnh THẬT enhanced-IR màu của Typhoon Kammuri
(30/11/2019, nguồn metoffice.gov.uk), có THANG MÀU brightness temperature chuẩn: 170 180 190 200
210 220 230 240 250 260 270 280 290 300 310 (K), màu tím/đen = lạnh nhất (mắt bão/đỉnh đối lưu sâu
nhất), đỏ/cam/vàng/lục/lam/trắng/xám theo thang tăng dần nhiệt độ (ấm dần). Rất có giá trị để minh
hoạ trực tiếp khái niệm Tb vừa học ở trang 49.

## Trang 51 — VIS vs. IR: ảnh NOAA thật có nhãn A/B/C — CÓ đầy đủ đáp án
Đã có đủ trong text layer: "A comma-shaped pattern of clouds associated with a strong low-pressure
system centered over Ohio at 18Z on 30/4/1996". VIS: A=thick clouds, B=relatively thin clouds,
C=fairly bright→Modestly thick cloud. IR: A=cold cloud tops→Cb, B=appears white→cold tops→cirrus,
C=low cloud→Sc. Đây là bài tập đối chiếu VIS/IR hoàn chỉnh nhất bài (3 điểm, đủ đáp án, đáng dùng
nguyên vẹn).

## Trang 52 — Q: Which types of E clouds? — KHÔNG có đáp án chữ
2 ảnh (IR trái, VIS phải) cùng khu vực, cùng đánh dấu "E" ở một vùng mây. IR: vùng E có tông xám
trung bình (không quá lạnh/trắng). VIS: vùng E RẤT SÁNG VÀ GỒ GHỀ (kết cấu rối, nhiều đốm trắng/đen
xen kẽ) — theo tiêu chí kết cấu đã học (trang 17, 44), kết cấu gồ ghề + không quá lạnh gợi ý TRƯỜNG
MÂY ĐỐI LƯU NÔNG dạng Cu/Sc (không phải Cb sâu, vì IR không quá lạnh) — đây là suy luận hợp lý từ
nguyên tắc đã học, KHÔNG phải đáp án có sẵn trên slide, cần ghi rõ khi viết lời giảng.

## Trang 53 — Water vapor channel: 6.2-7.3µm — TRẢ LỜI CÂU HỎI MỞ CỦA LECTURE 1! ⭐⭐
Biểu đồ phổ truyền qua khí quyển (giống trang 37) với Ô VÀNG đánh dấu dải hấp thụ H2O ở vị trí
"Thermal (emitted) IR" gần 6-7µm, ghi rõ **"6.2-7.3µm"** — đây CHÍNH LÀ câu trả lời cho câu hỏi để
mở "Wavelength channel?" ở Lecture 1 trang 12 (Meteosat-1 water vapor imaging) — PHẢI nối 2 bài khi
viết lecture walkthrough/quiz, trích dẫn rõ "trả lời ở Lecture 2, slide 53". Góc dưới-phải: biểu đồ
"Amount of radiation (Watt/cm²·µm) vs Wavelength (µm)" so sánh 2 đường phản xạ mặt trời (α=1, α=0.1)
với 3 đường phát xạ nhiệt (270K/300K/320K Planck), đánh dấu vị trí kênh "3.7-µm image" và "Infrared
1 image"/"Infrared" (~10-11µm) — đây là hình XUẤT HIỆN LẠI gần như nguyên vẹn ở trang 62/65 (phần
NIR 3.7µm), nên 3 trang này nên giảng nối tiếp nhau.

## Trang 54 — Water vapor: Low/high T → bright/dark + ảnh cầu MTSAT thật
"Low/high temperature → bright/dark; brightness of an image corresponds to the amount of water
vapor in the atm. column". Ảnh cầu Trái Đất thật kênh WV (MTSAT, 4pm VNT 29/11/2011) — khác hẳn
texture ảnh VIS/IR (mượt, dải xoáy lớn, không thấy chi tiết mặt đất).

## Trang 55 — Water vapor: cơ chế hấp thụ/tái phát xạ nhiều lớp ⭐
2 sơ đồ: (trái) mặt cắt Height vs vị trí ngang với "Downdraft region" (tối, dark gray/dark) và
"Updraft region"/"Cloud" (sáng, light gray/bright), nhãn "Water vapor" ở đáy — nối trực tiếp khái
niệm độ sáng ảnh WV với chuyển động thẳng đứng thật của khí quyển. (phải) sơ đồ 3 TẦNG hấp thụ/tái
phát xạ (Lower/Middle/Upper layer, water vapor), mỗi tầng có mũi tên "Absorption" đi vào và
"Re-emission" (a,b,c,d, độ đậm tăng dần) đi ra, tầng dưới cùng ghi "Earth" — đây là cơ chế vật lý
GIẢI THÍCH VÌ SAO kênh WV chỉ "thấy" được bức xạ từ tầng cao nhất có đủ hơi nước (các lớp dưới bị
lớp trên hấp thụ lại phần lớn bức xạ truyền lên) — nên dùng sơ đồ này làm trọng tâm giảng dạy kênh
WV.

## Trang 56 — Water vapor: Dry atm/polar/tropical + ảnh so sánh 6.2µm vs 7.3µm thật
"Dry atm. → part of radiation can come from the lower level ~ 800hPa. Lower water vapor in polar
areas→ the height of the atm. layer containing water is lower at polar. More water vapor in
tropical regions". 2 ảnh cầu Trái Đất thật cạnh nhau, "Comparison between 6.2µm (left) & 7.3µm
(right) at (1342 12/02/2003)" — 2 kênh WV hơi khác nhau (6.2µm nhạy tầng cao hơn, 7.3µm nhạy tầng
thấp hơn trong dải WV) cho texture khác nhau rõ rệt, dùng minh hoạ "2 kênh WV không giống nhau hoàn
toàn".

## Trang 57 — Water vapor: Q&A về giới hạn sử dụng (CÓ đáp án)
"Q: Can WP images be used for surface analysis? – No, can not be used for surface analysis. Q: Can
WP images be used for clouds lower than 850hPa? – No, WP images rarely are used for lower 850hPa."
(Lưu ý: slide dùng "WP" thay vì "WV" — có thể là lỗi gõ tắt của giảng viên, giữ nguyên khi trích
dẫn nhưng ghi chú "WP = water vapor, có thể là lỗi gõ tắt 'WV'→'WP'" trong lời giảng).

## Trang 58 — Water vapor: ảnh cầu thật, nhãn "GMS-5 WV" ⚠️ nghi vấn nguồn
Ảnh cầu Trái Đất thật ghi "MTSAT, 4pm VNT 29/11/2011" ở tiêu đề NHƯNG chữ in trực tiếp trên chính
ảnh vệ tinh (góc dưới) lại ghi **"GMS-5 WV"**. ⚠️ **Lỗi/nghi vấn nguồn**: GMS-5 (vệ tinh Nhật Bản)
đã NGỪNG HOẠT ĐỘNG từ năm 2003, không thể có ảnh GMS-5 thật vào năm 2011 (khi MTSAT đang vận hành)
— khả năng cao đây là ảnh MẪU/STOCK từ một bài giảng/tài liệu CŨ hơn (gốc thời GMS-5, trước 2003)
được tái sử dụng và chỉ sửa lại dòng tiêu đề ngày tháng bên ngoài mà QUÊN sửa nhãn vệ tinh in ngay
trên ảnh — cần nói rõ trong lời giảng "nhãn vệ tinh trên ảnh (GMS-5) không khớp với ngày ghi ở tiêu
đề (2011, thời MTSAT) — nhiều khả năng ảnh minh hoạ gốc cũ hơn", không khẳng định chắc chắn đây là
ảnh MTSAT thật năm 2011.

## Trang 59 — Water vapor: Upper level stream / jet stream + ảnh thật
"WV moves with wind → from WP we can identify jet stream". Ảnh WV thật (MTSAT, 4pm VNT 29/11/2011)
cho thấy dải xoáy dài đặc trưng dọc theo luồng gió tầng cao — minh hoạ trực quan cách dùng chuyển
động WV để suy ra vị trí jet stream.

## Trang 60 — WV image MTSAT-1R thật + Q: What can you see?
Ảnh WV thật phủ Đông Nam Á/Việt Nam (MTSAT-1R, 9z, 18/8/2011), có biên giới xanh lá + lưới toạ độ.
**Q: What can you see?** — câu hỏi mở, không có đáp án chữ (học viên tự mô tả texture/vùng
ẩm-khô/xoáy quan sát được).

## Trang 61 — Q: Identify the respective channels? — 3 ảnh thật (IR/VIS/WV), KHÔNG có nhãn chữ
3 ảnh MTSAT cùng khu vực/gần cùng thời điểm (29/11/2011, 11:00-13:00 JST): trái-trên = IR (nét sắc,
quy ước âm bản: mây cao/lạnh sáng), trái-dưới = VIS (tương phản mạnh, chi tiết bề mặt rõ), phải =
WV (mượt, dải xoáy lớn, không thấy chi tiết đất liền) — PHÂN BIỆT được 3 kênh chỉ bằng texture, học
viên tự nhận diện (không có đáp án chữ, nhưng có thể suy luận chắc chắn từ đặc trưng từng kênh đã
học).

## Trang 62 — NIR 3.7µm image: định nghĩa + biểu đồ phổ bức xạ ⭐
"Near infrared (NIR): Has both characteristics of VIS & IR". Biểu đồ "SPECTRAL DISTRIBUTION OF
RADIATION" (trùng với góc dưới-phải trang 53 nhưng phóng to riêng): 2 đường phản xạ mặt trời (α=1
đỉnh ~0.5µm; α=0.1 thấp hơn ~1 bậc), 3 đường phát xạ nhiệt Planck (270K/300K/320K, đỉnh ~9-10µm),
2 vạch dọc đánh dấu "3.7-µm image" và "Infrared 1 image"/"Infrared" (~10-11µm) — tại 3.7µm, đường
phản xạ mặt trời VÀ đường phát xạ nhiệt có độ lớn GẦN NHAU (điểm giao cắt của các đường cong) — đây
CHÍNH LÀ lý do vật lý "NIR 3.7µm có cả đặc trưng VIS (phản xạ) & IR (phát xạ nhiệt)".

## Trang 63 — NIR 3.7µm: Blackbody curves + Q: Tell an application? + số liệu 880/8.8 lần ⭐⭐
Biểu đồ "BLACKBODY RADIATION CURVES & SATELLITE CHANNELS" (Planck chuẩn hoá) cho 3 nhiệt độ mẫu:
**5780K** (Mặt Trời), **780K** (vật rất nóng, vd lửa/dung nham), **255K** (nhiệt độ bức xạ hiệu
dụng Trái Đất), cùng dải kênh AVHRR 1-5 đánh dấu trên trục bước sóng (0.1-100µm). **Số liệu chính:
"Temperature increases from 300 K to 780 K → radiation emissivity in 3.7 µm increases 880 times,
whereas in 10.8µm, it is multiplied by 8.8 times" → Identify hot spots: forest fires, volcano,
etc.** Đây là CON SỐ ĐỊNH LƯỢNG QUAN TRỌNG NHẤT của phần NIR, PHẢI verify bằng Python (tính tỉ số
Planck B_λ(3.7µm,780K)/B_λ(3.7µm,300K) và B_λ(10.8µm,780K)/B_λ(10.8µm,300K), so khớp ~880 và ~8.8).
Ảnh thật: "NOAA 3.7µm, 1437, 20/8/84. Hot spots" (ảnh vệ tinh thật có các đốm trắng = điểm nóng).

## Trang 64 — NIR 3.7µm: ảnh đa kênh THẬT Himawari-8 wildfire Australia (16 kênh) ⭐
"Himawari-8 hyperspectral image of a wildfire in Australia: the smoke plume in the visible
channels (blue, green, and red), & the ring indicating the current burn area in the 3.85µm band."
Lưới 4×4 = 16 ảnh cùng cảnh, mỗi ảnh 1 kênh: Blue (0.455µm), Green (0.51µm), Red (0.645µm),
0.860µm, 1.610µm, 2.260µm, 3.85µm (⭐ thấy rõ "ring" = viền cháy), 6.25µm, 6.95µm, 7.35µm, 8.60µm,
9.63µm, 10.45µm, 11.20µm, 12.35µm, 13.30µm. Nguồn:
https://blog.research.google/2023/02/real-time-tracking-of-wildfire.html (ghi chú: đây là ảnh thật
có bản quyền/nguồn web thật, cần giữ nguyên link khi trích dẫn).

## Trang 65 — NIR 3.7µm: lặp lại biểu đồ phổ + ảnh thật TC GONI 3.7µm
Biểu đồ giống trang 62/63 (thu nhỏ, góc trên-trái). Ảnh vệ tinh thật lớn: "3,7 µm Image of the GONI
TC at 11z30 (i.e., 18h30 local time), 4/8/2009" phủ Việt Nam/Biển Đông, có 1 CHẤM ĐỎ nhỏ gần vị trí
"115°E, giữa 15-20°N" (có thể đánh dấu vị trí trạm/tâm bão/điểm nóng — không đủ rõ để khẳng định ý
nghĩa chính xác của chấm đỏ, cần xem ảnh phóng to hơn nếu muốn chú thích chi tiết).

## Trang 66 — Practice #2 (bài thực hành kết thúc Lecture 2)
"http://ds.data.jma.go.jp/mscweb/data/himawari/sat_img.php?area=se1 — Download some images from
VIS & IR and display them using python". Mã mẫu: `img= Image.open('20171122_himawari.png')`,
`nx, ny= np.size(img)`, `pix= img.load()`. Ảnh minh hoạ thật: Himawari-8 B03, 27/10/2020 07:00UTC,
phủ Việt Nam/Biển Đông (ảnh đã dùng icon thu nhỏ y hệt trang trước, có bão rõ ở góc phải).

---

## Lỗi/nghi vấn nguồn đã phát hiện (tổng hợp)

1. **Trang 5**: thời gian truyền ánh sáng trên sơ đồ ceilometer (13.3µs/0.8km và 23.3µs/1.4km)
   KHÔNG khớp hằng số vận tốc ánh sáng thật (lệch ~5 lần so với 2h/c), dù 2 số liệu tự nhất quán tỉ
   lệ với nhau — khả năng là ảnh minh hoạ stock không hiệu chỉnh đơn vị, không phải số liệu riêng
   của giảng viên; không khẳng định số khớp vật lý khi giảng.
2. **Trang 49**: hằng số bức xạ Planck c2 ghi "1.438769×10⁻⁵ (cm deg K)" — nghi NGỜ LỖI ĐÁNH MÁY số
   mũ (nên là 1.438769 cm·K, không nhân thêm 10⁻⁵, vì khớp gần đúng hằng số vật lý chuẩn hc/k_B =
   1.4387752 cm·K) — PHẢI verify bằng Python trước khi dùng công thức, và nêu rõ nghi vấn này khi
   giảng nếu xác nhận.
3. **Trang 57**: câu hỏi dùng viết tắt "WP" thay vì "WV" (water vapor) — có thể là lỗi gõ tắt của
   giảng viên, giữ nguyên nhưng chú thích rõ khi trích dẫn.
4. **Trang 58**: tiêu đề ghi "MTSAT, 4pm VNT 29/11/2011" nhưng nhãn in trực tiếp trên ảnh vệ tinh
   ghi "GMS-5 WV" — GMS-5 đã ngừng hoạt động từ 2003, không thể có ảnh thật năm 2011 — nhiều khả
   năng ảnh minh hoạ gốc cũ hơn được tái sử dụng, không sửa nhãn vệ tinh in trên ảnh.
5. **Trang 65**: một chấm đỏ nhỏ trên ảnh TC GONI 3.7µm không đủ rõ ràng/không có chú thích text để
   xác định chính xác ý nghĩa (trạm quan trắc? tâm bão?) — cần ảnh phóng to hơn nếu muốn khẳng định.

## Chủ đề công thức cần verify bằng Python

1. **Hằng số bức xạ Planck** (trang 49): c1 = 2hc² và c2 = hc/k_B, tính từ hằng số CODATA (h, c,
   k_B), đổi đơn vị sang hệ (cm, mW/m²/ster/cm⁻⁴) dùng trên slide, so khớp với "c1=1.191044×10⁻⁵" và
   "c2=1.438769×10⁻⁵" (hoặc 1.438769 nếu xác nhận lỗi số mũ) in trên slide.
2. **Tỉ số emissivity 880 lần / 8.8 lần** (trang 63): tính B_λ(λ,T) theo Planck tại λ=3.7µm và
   λ=10.8µm, cho T=300K và T=780K, lấy tỉ số B(T=780K)/B(T=300K) ở mỗi bước sóng, so khớp với "880
   times" (3.7µm) và "8.8 times" (10.8µm) in trên slide.
3. **Dải kênh hơi nước 6.2-7.3µm** (trang 53): không cần verify bằng công thức (là thông số kỹ
   thuật thiết bị, không phải định luật vật lý suy ra được) — chỉ cần đối chiếu với tài liệu kỹ
   thuật vệ tinh thật (vd Meteosat/MTSAT channel specs) nếu muốn xác nhận thêm, không bắt buộc cho
   bài giảng này.
4. **Albedo bảng trang 39**: đây là số liệu đo đạc/tham khảo thực nghiệm (không phải công thức suy
   ra được từ lý thuyết thuần tuý) — không cần verify bằng Python, chỉ cần trích dẫn đúng nguyên văn
   bảng.
5. **Ceilometer trang 5** (nếu muốn dùng số liệu này cho bài tập): tính t = 2h/c cho h=0.4km và
   h=0.7km, so sánh với số liệu in trên ảnh (13.3µs/23.3µs) để XÁC NHẬN lệch pha đã nêu ở mục lỗi
   nguồn #1 — có thể dùng làm bài tập "phát hiện lỗi/đơn vị trong tài liệu minh hoạ" thay vì bài
   tập tính đúng số liệu.
