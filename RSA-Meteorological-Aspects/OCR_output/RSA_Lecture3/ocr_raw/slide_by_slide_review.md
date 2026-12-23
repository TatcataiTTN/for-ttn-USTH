# RSA Lecture 3 — Image Enhancement
# Soát bằng mắt từng trang (phương pháp E), đối chiếu với text layer `pdftotext_per_page.txt`
# Nguồn: RSA_Lecture3_Image_Enhancement.pdf (44 trang, Thanh Ngo-Duc, USTH)
# Mọi số trang dưới đây = số trang PDF = số hiển thị ở góc slide (khi có).
# Quy ước mô tả giống hệt file mẫu Lecture 1/2 (OCR_output/RSA_Lecture{1,2}/ocr_raw/slide_by_slide_review.md).

## Trang 1-3 — Bìa + Outline + tiêu đề "Image Enhancement" (TRÙNG với L1/L2)
Bìa giống hệt L1/L2. Trang 2 lặp lại outline 5 mục của cả môn RSA, mục 3 "Enhancement of
Meteorological satellite images" chính là bài này. Trang 3 chỉ có tiêu đề "Image Enhancement".
Không cần lecture-walkthrough card riêng cho 3 trang này (ghi gộp 1 dòng).

## Trang 4 — Digital twin of the Earth
Ảnh minh hoạ khái niệm "digital twin" của Trái Đất (nguồn sa.catapult.org.uk), dẫn nhập vào ý
tưởng ảnh số. Không có câu hỏi, không có số liệu cần verify.

## Trang 5 — Meteorological satellite image (analog vs digital)
"digital image: image acquired using electronic sensors". 2 ảnh minh hoạ đối chiếu Analog image /
Digital image (ảnh lưới điểm). Không câu hỏi.

## Trang 6 — Radiometric bit depth (2-bit example) + 3 câu hỏi Q
2-bit imager = 4 mức xám: darkest=00, dark gray=01, light gray=10, brightest=11.
**Q: 8-bits imager → how many gray shades?** đáp án: 2⁸ = 256 (verify_lecture3.py mục 5).
**Q: 16-bits → ?** đáp án: 2¹⁶ = 65 536.
**Q: 24 bits → ?** đáp án: 2²⁴ = 16 777 216.
Đây là 3 câu hỏi gốc của giảng viên, có đáp số tính được ngay, dùng làm `.ex` cho walkthrough.

## Trang 7 — Q: Human eyes can distinguish how many grey shades?
Câu hỏi mở, không có đáp án in sẵn trên slide hay trang kế tiếp. Tra cứu bên ngoài: không có một
con số chuẩn hoá trong sách giáo khoa; các nguồn phổ biến nêu khoảng 30-64 mức xám phân biệt được
trong MỘT ảnh tĩnh ở điều kiện xem thông thường, nhưng có thể lên tới ~700-900 mức khi mắt thích
nghi dần qua các dải độ sáng khác nhau theo thời gian — đây chính là lý do 256 mức (8-bit) được
chọn làm chuẩn, có biên an toàn so với nhu cầu thực tế của một lần nhìn tĩnh, không phải vì mắt cần
đến từng đó mức. Nguồn tham khảo: hướng dẫn tăng cường ảnh của Embry-Riddle
(wx.erau.edu/faculty/mullerb/Wx365/Image_enhancement/tutorial/enhance.html) và slide bài giảng
lượng tử hoá EE368 của Stanford (stanford.edu/class/ee368, mục Quantization) — cả hai đều bàn vấn
đề này nhưng không chốt một con số duy nhất. **Không khẳng định một con số chính xác khi giảng.**

## Trang 8 — Radiometric resolution (2ⁿ mức, 4 kênh AHI thật)
"An n-bit DN can represent up to 2ⁿ values." Bảng 4 cột ảnh thật: 8-bit display (256 levels),
AHI B03 (11 bits, 2 048 levels), AHI B13 (12 bits, 4 096 levels), AHI B07 (14 bits, 16 384 levels).
Tất cả 4 số liệu đã verify khớp 2ⁿ (verify_lecture3.py mục 5). Nguồn: JMA Himawari Standard Data
User's Guide. Ghi chú thêm: "mắt chỉ phân biệt được một số bước xám liền kề giới hạn — điều kiện
độ sáng/quan sát ảnh hưởng" (liên hệ trực tiếp câu hỏi mở ở trang 7).

## Trang 9 — Reading a histogram (ảnh thật + biểu đồ thật)
⚠️ Phần mô tả định lượng CHỈ thấy rõ qua ảnh (biểu đồ cột): trục hoành Display DN (0-128-255), trục
tung Pixel count (0-7000-14000), ảnh Himawari-8 B13 grayscale kèm theo — phân bố có 1 đỉnh lớn
quanh DN~35-55 (gần 14 000 pixel), giảm dần, rồi một đỉnh nhỏ thứ hai sát biên 255 (~12 500 pixel).
Chú thích trên biểu đồ: "pixels locations are absent" (lưu ý lỗi chính tả gốc "localtions"). 2 quy
tắc đọc histogram: "Toward 0 or 255 indicates a mostly dark or bright display"; "A narrow cluster
indicates a small range of displayed contrast". Không có câu hỏi trực tiếp nhưng 2 quy tắc này là
chìa khoá để trả lời Quizz Q1 ở trang 10.

## Trang 10 — ⚠️ Quizz (ảnh+biểu đồ CHỈ có trong ảnh, không có trong text layer đầy đủ)
**Q1. Match images A–C to histograms 1–3.** Quan sát trực tiếp từ ảnh:
- Image B là ảnh sáng/"cháy" nhất (phần lớn khung hình trắng/xám sáng, overexposed) → khớp
  **Histogram 3** (phân bố dồn về phía DN cao, có cột rất cao sát 255 do bão hoà).
- Image C là ảnh "phẳng"/xám đều, tương phản thấp nhất (không có vùng thật đen hay thật trắng) →
  khớp **Histogram 1** (cụm hẹp quanh ~110-180) — đúng quy tắc trang 9 "a narrow cluster indicates
  a small range of displayed contrast".
- Image A là ảnh có tương phản tốt nhất, dùng dải xám rộng nhất (đen rõ + nhiều mức xám trung gian
  của mây) → khớp **Histogram 2** (phân bố trải rộng từ gần 0 tới ~150, nhiều mức).
⚠️ Đây là suy luận thị giác có lý giải (dựa đúng 2 quy tắc trang 9), KHÔNG phải đáp án in sẵn trên
slide — cần trình bày là "lý giải hợp lý nhất", không phải sự thật tuyệt đối, vì bài tập vốn mang
tính chủ quan/thị giác.
**Q2. A raw 12-bit IR scene shows clear ocean beside a developing typhoon. Which area could lose
the most detail in a full-range 8-bit conversion?** Đáp án suy luận: vùng **đại dương quang mây**
(clear ocean) có khả năng mất chi tiết TƯƠNG ĐỐI nhiều nhất. Lý do: đại dương quang mây có dải
nhiệt độ sáng (BT) rất hẹp (biến thiên nhỏ), trong khi cơn bão đang phát triển có dải BT rất rộng
(từ đỉnh mây đối lưu rất lạnh tới nền ấm xung quanh). Khi nén tuyến tính TOÀN CẢNH (dải rộng của
bão) về 8-bit, dải hẹp của đại dương bị "ép" vào rất ít mức DN rời rạc, làm các khác biệt nhiệt độ
nhỏ (nhưng có ý nghĩa hải dương học) của đại dương biến mất hoặc dính liền nhau — trong khi bản
thân cơn bão, dù kịch tính hơn về thị giác, vẫn giữ được nhiều mức DN hơn vì nó chiếm phần lớn dải
giá trị toàn cảnh. ⚠️ Đây là câu hỏi suy luận mở, không có đáp án in sẵn — trình bày kèm lý do.

## Trang 11 — Image enhancement in Remote Sensing (mục đích)
Mục đích: làm ảnh dễ diễn giải hơn cho một ứng dụng cụ thể — tăng tương phản, làm nổi bật đặc
trưng, giảm nhiễu; "cần xác định rõ mục tiêu/kỳ vọng trước". Không câu hỏi, không số liệu.

## Trang 12 — Enhancement curve + Q mở (Derive linear transformation)
Định nghĩa "enhancement curve": biểu diễn đồ hoạ phép biến đổi áp lên giá trị pixel để cải thiện
khả năng diễn giải thị giác. Ví dụ: "Linear stretch enhancement curve", trục Input values [50-200]
→ Output values [0-255] (8-bit data). **Q. Derive the linear transformation associated with the
above enhancement curve?** → đây CHÍNH LÀ công thức φ(DN) đã cài đặt trong
`practice/L2-03-image-enhancement/` (đọc được từ ảnh chụp bảng đen trước đó, nay XÁC NHẬN là công
thức CHÍNH THỨC của bài giảng, không phải chỉ ghi tay trên bảng): φ(DN)=0 (DN<50), tuyến tính
50→200 ánh xạ 0→255, φ(DN)=255 (DN≥200). ★★★ liên kết trực tiếp tới bài thực hành đã làm.

## Trang 13 — Linear stretch exercise (bài tập có đáp số, CỐT LÕI)
Đồ thị Output DN (0-255) vs Input DN (0-50-125-200-255) + 3 yêu cầu:
1. Write f(DN) cho 3 khoảng chia tại 50 và 200 — chính là φ(DN) ở trang 12.
2. Find outputs cho input DN = 30, 125, 180, 220 — **đáp án đã verify (2 phương pháp, khớp tuyệt
   đối)**: f(30)=0, f(125)=127.5, f(180)=221.0, f(220)=255 (data/verify/verify_lecture3.py mục 1).
3. What detail disappears at either end of the stretch? — đáp án: mọi input <50 đều ánh xạ về
   cùng 1 giá trị 0, mọi input ≥200 đều ánh xạ về cùng 1 giá trị 255 → các giá trị input khác nhau
   trở nên KHÔNG thể phân biệt (bão hoà), không chỉ mờ đi mà bị MẤT HẲN thông tin phân biệt.
★★★ bài tập cốt lõi, đã áp dụng thật lên ảnh Himawari thật ở `../practice/L2-03-image-enhancement/`.

## Trang 14 — Piecewise linear stretch (ví dụ nhiệt độ)
Một ví dụ khác (không phải φ(DN) ở trang 12-13): "tăng độ dốc cho nhiều mức hiển thị hơn với một
khoảng nhiệt độ". Đỉnh mây lạnh (Cold cloud tops) −80 đến −30°C: 4 DN/°C; nền ấm hơn (Warmer
background) −30 đến +40°C: ~0.64 DN/°C. Tỉ lệ 4/0.64 ≈ 6.25 lần — đỉnh mây lạnh được cấp nhiều mức
hiển thị hơn nền ấm khoảng 6.25 lần, phù hợp mục tiêu làm nổi bật mây đối lưu sâu/lạnh.

## Trang 15 — Gamma correction
Công thức s = c×r^γ (c=1), 3 đường cong γ=0.45/1/2.2. γ<1: làm sáng ảnh, giãn vùng tối; γ>1: làm
tối ảnh, giãn vùng sáng. Giá trị mẫu đã verify (2 phương pháp: phép luỹ thừa trực tiếp vs
exp(γ·ln r)) tại r=0.5: γ=0.45→s=0.7320 (sáng hơn), γ=1→s=0.5 (identity), γ=2.2→s=0.2176 (tối hơn)
— data/verify/verify_lecture3.py mục 3.

## Trang 16 — Histogram equalization
Công thức CDF F(r) = tỉ lệ pixel có DN ≤ r; Fmin = giá trị khác 0 đầu tiên của F(r);
s = round[255×(F(r)−Fmin)/(1−Fmin)]. Minh hoạ: ảnh input tương phản thấp → output đã cân bằng.
Đã verify bằng histogram thử nghiệm tổng hợp (KHÔNG phải dữ liệu vệ tinh thật, chỉ minh hoạ công
thức): input DN tập trung hẹp [100,140] (std=11.8) → sau cân bằng trải khắp [0,255] (std=75.4), 2
phương pháp (vòng lặp tường minh vs vector hoá) khớp tuyệt đối — data/verify/verify_lecture3.py
mục 4.

## Trang 17 — Danh sách kỹ thuật tăng cường
Linear shifting; Linear stretch; User-defined enhancement curve (ZA, BD "Brightness and Darkness",
MB, etc.); Color enhancement. Đây là khung mục lục cho các trang 18-35 tiếp theo.

## Trang 18-19 — Linear enhancement (ảnh IR thật + phạm vi nhiệt độ)
Ảnh HIMAWARI IR (B13), 0430 UTC 22/11/2017, minh hoạ linear enhancement. "Temperature in
meteorological sens [sic, nên là 'sense'] is almost in between [-80°C: 40°C]" — khoảng nhiệt độ
khí tượng thường dùng khi làm enhancement curve (khớp đúng khoảng ở trang 14).

## Trang 20 — Trang trắng
Không có nội dung text hay hình ảnh đáng kể (slide chuyển cảnh). Bỏ qua khi làm walkthrough hoặc
gộp vào trang 21.

## Trang 21 — User-defined enhancement curve (ZA)
"The warm areas are darken[ed]" (lỗi ngữ pháp gốc, giữ nguyên ý: vùng ấm bị làm tối đi),
"The cold areas are brightnen[ed]" (lỗi chính tả gốc 'brightnen' → 'brightened') "để nhận diện tốt
hơn mây lạnh liên quan đối lưu sâu (deep convection)". Đây là mô tả định tính cho đường cong ZA đã
cài đặt với breakpoints x=[0,50,100,200,225,255], y=[0,0,100,200,255,255] trong
`../practice/L2-03-image-enhancement/` — breakpoints đó đọc từ ảnh chụp bảng/notebook của giảng
viên, nay được XÁC NHẬN THÊM bằng hình dạng đường cong thật ở trang 26 (xem bên dưới): đường ZA
trên trang 26 đúng là phẳng tới DN=50, dốc lên gặp đường identity tại (100,100), gần như song song
đường identity từ 100-200, dốc lên tiếp tới (225,255), rồi phẳng — khớp hoàn toàn breakpoints đã
dùng.

## Trang 22-24 — BD curve (Dvorak Hurricane Curve)
BD = "Brightness and Darkness", còn gọi "Dvorak Hurricane Curve for Tropical Cyclone
Classification" (tropic.ssec.wisc.edu). Tăng tương phản giữa mắt bão ấm/tối và đỉnh mây lạnh/sáng
→ làm mắt bão dễ thấy hơn. File lưu breakpoint dạng text "Brightness-Blue-Green-Red" (nguồn
NOAA OSPO, ospo.noaa.gov/products/imagery/enhancements.html).
Trang 24 "EU TABLE BD (excerpt)" — bảng trích đoạn CHÍNH THỨC, chỉ 4 hàng:

| Brightness | Blue | Green | Red |
|---|---|---|---|
| 199–208 | 160 | 160 | 160 |
| 209–214 | 0 | 0 | 0 |
| 215–220 | 255 | 255 | 255 |
| 221–225 | 136 | 136 | 136 |

✅ **Xác nhận chéo quan trọng**: một ảnh chụp lớp học trước đó (của notebook/tài liệu khác của
giảng viên) cho thấy một bảng BD dài hơn (11 hàng, từ Brightness 0-58 tới 226-255); 4 hàng trùng
lặp giữa ảnh chụp đó và bảng CHÍNH THỨC ở trang 24 này khớp CHÍNH XÁC từng số (160/0/255/136) —
củng cố độ tin cậy của ảnh chụp kia, nhưng các hàng KHÁC trong ảnh chụp đó (0-58, 59-67, 68-96,
97-174, 175-187, 188-198, 226-255) vẫn KHÔNG có trong slide này (chỉ là "excerpt") nên KHÔNG được
coi là đã xác minh từ nguồn chính thức — chỉ dùng 4 hàng ở trang 24 khi cần trích dẫn bảng BD chính
xác.

## Trang 25-26 — MB curve + biểu đồ so sánh ZA/MB/BD
MB = "Modified Brightness": giá trị tuỳ chỉnh cho nhiệt độ sáng < −35°C để làm nổi bật đỉnh mây
lạnh, ưu tiên dùng để theo dõi xoáy thuận nhiệt đới (tropical cyclone monitoring).
⚠️ Trang 26 — nội dung định lượng CHỈ có trong ảnh (3 biểu đồ nhỏ đặt cạnh nhau, trục In/Out
0-255): đường **ZA** (như mô tả ở trang 21, khớp breakpoints đã dùng ở Practice); đường **MB**
giống ZA ở đoạn đầu (phẳng tới 50, dốc lên gặp identity tại 100) nhưng sau đó là một hình RĂNG CƯA
phức tạp: tiếp tục tăng vượt đường identity tới ~(170,160), tụt xuống bậc thang quanh (190,120),
nhích lên lại rồi RƠI THẲNG ĐỨNG gần về 0 tại khoảng In≈210, rồi tăng vọt lên 255 tại khoảng
In≈225-230, sau đó phẳng; đường **BD** cũng có dạng răng cưa phức tạp ở đoạn In≈195-230 — các bước
nhảy quan sát được (cao→thấp→cao→trung bình) KHỚP ĐỊNH TÍNH với trình tự 160→0→255→136 của bảng
trang 24 (chính là 4 hàng 199-208/209-214/215-220/221-225). Không có trục số chính xác cho MB
(không có bảng breakpoint MB nào được cung cấp trong bài) — mô tả HÌNH DẠNG định tính, KHÔNG suy
ra số liệu MB cụ thể.

## Trang 27-30 — Color enhancement (RGB composite, tổng quan)
RGB imagery: Red/Green/Blue; "RGB from 1 channel" (gán 1 kênh grayscale vào RGB) và "RGB composite
imagery from images of 2 or 3 channels". Trang 28: minh hoạ 1 kênh → ảnh RGB. Trang 29: so sánh IR
thường vs IR có color enhancement (chỉ có ảnh, không số liệu). Trang 30: Himawari-8/AHI có 16 kênh
(nguồn: Australian Bureau of Meteorology, ảnh thật nhiều kênh xếp lưới).

## Trang 31-32 — Combination VIS+IR (CHÍNH LÀ kỹ thuật đã làm ở Practice)
"VIS + IR, 28/10/2020, 07UTC": VIS tô vàng, IR tô xanh dương, chồng 2 ảnh → phân biệt nhanh độ dày
mây: vàng-xám = mây ấm/thấp; trắng-xám = mây dày/lạnh; xám-xanh = ti (cirrus); xanh = đại dương.
Đây CHÍNH LÀ kỹ thuật "VIS yellow + IR blue" đã cài đặt thật trong `../practice/L2-02-himawari-vis-ir/`
và `../practice/L2-03-image-enhancement/` (Part I, 1.2-1.4) — liên kết 2 chiều tới các trang đó.
Trang 32 lặp lại đúng bộ ảnh với 2 nhãn "yellow"/"blue" rõ ràng hơn (không có nội dung mới).

## Trang 33 — Combination 2 VIS + 1 IR
Ví dụ khác: VIS1 0.7µm→đỏ, VIS2 0.95µm→xanh lá, IR 11µm→xanh dương. Bảng màu diễn giải: xanh
lá/vàng=đất liền; xanh dương đậm=đại dương; trắng=mây dày/cao; vàng=mây thấp/tuyết; tím/xanh=ti.
Kỹ thuật tương tự Practice nhưng dùng 3 kênh khác (2 VIS thay vì 1 VIS+1 IR) — CHƯA được cài đặt
trong Practice hiện tại (ghi chú mở rộng khả dĩ cho tương lai, không bắt buộc).

## Trang 34-35 — Band math cho Dust RGB và Night Microphysics RGB
Công thức hiệu nhiệt độ sáng (Brightness Temperature Difference, BTD) giữa 2 kênh IR cùng vị trí.
EUMETSAT SEVIRI: R=BT(12.0)−BT(10.8), G=BT(10.8)−BT(8.7), B=BT(10.8). Himawari AHI: R=BT(B15)−BT(B13),
G=BT(B13)−BT(B11), B=BT(B13). Ảnh thật minh hoạ bụi Á-Á (Asian dust), 01:20 UTC 30/4/2017 (nguồn
JMA HimawariCast Newsletter No.11 Fig.6 + EUMETSAT RGB best practices). Trang 35: sương mù/mây thấp
ban đêm, BT(B13)−BT(B07) làm nổi bật giọt nước nhỏ; Night Microphysics RGB: R=BT(B15)−BT(B13),
G=BT(B13)−BT(B07), B=BT(B13) (nguồn JMA, miền Tây Nhật Bản, 21:00 UTC 3/1/2016). Đây là các công
thức kỹ thuật thiết bị thật (band math), không phải định luật vật lý cần suy ra — trích dẫn đúng
nguyên văn, không cần verify bằng Python (giống albedo table Lecture 2).

## Trang 36 — Looping techniques (1 dòng)
"For monitoring one meteorological events [sic]" — câu duy nhất, không số liệu, không câu hỏi.

## Trang 37 — Point vs. Spatial operations (sơ đồ)
Point operation: chỉ pixel trung tâm `p` tham gia phép ánh xạ (ví dụ: linear stretch). Spatial
operation: lân cận 3×3 (đánh số 1-9) tham gia tính giá trị đầu ra tại tâm (ví dụ: mean, median,
Laplacian). Sơ đồ thuần tuý minh hoạ khái niệm, không số liệu cần verify.

## Trang 38 — Low-pass filters (mean vs median, ảnh thật)
"Mean averages nine pixels. Median selects the fifth of the nine sorted values." 3 ảnh thật
Himawari-8 IR: Added impulse noise (nhiễu xung/đốm) → 3×3 mean (làm mượt nhưng vẫn còn vệt mờ của
nhiễu, viền mây hơi nhoè) → 3×3 median (loại sạch đốm nhiễu, viền mây sắc nét hơn). Nhận xét gốc:
"Mean smooths random noise and can blur cloud boundaries"; "Median suppresses isolated spikes and
often preserves sharper edges" — khớp đúng quan sát trực quan trên 3 ảnh.

## Trang 39 — Filter a 3×3 IR window (bài tập có đáp số, CỐT LÕI)
Ma trận 3×3 nhiệt độ sáng (°C): hàng 1: −40,−42,−41; hàng 2: −43,−10,−42; hàng 3: −41,−40,−43.
Tâm −10°C là "an isolated warm error" (lỗi/nhiễu ấm đơn lẻ). 3 câu hỏi, **đáp án đã verify (2
phương pháp, khớp tuyệt đối)** — data/verify/verify_lecture3.py mục 2:
1. Giá trị tâm mới sau mean filter? → **−38.00°C** (trung bình cộng 9 giá trị).
2. Giá trị tâm mới sau median filter? → **−41.00°C** (giá trị thứ 5 trong 9 giá trị đã sắp xếp).
3. Ước lượng nào gần giá trị lân cận hơn, vì sao? → **median** gần hơn nhiều (lệch 0.50°C so với
   trung bình 8 giá trị lân cận thật ≈−41.5°C, trong khi mean lệch tới 3.50°C) — vì mean dùng CẢ 9
   giá trị nên bị kéo lệch về phía outlier −10°C, còn median (giá trị thứ 5) bỏ qua hoàn toàn giá
   trị cực đoan đơn lẻ đó. ★★★ bài tập cốt lõi, số liệu thật, minh hoạ đúng tính chất "robust to
   outlier" của median đã nêu ở trang 38.

## Trang 40 — Load a Himawari image in Python (code mẫu khởi động)
```python
from PIL import Image
import numpy as np
img = Image.open("practice.jpg").convert("RGB")
nx, ny = img.size
rgb = np.asarray(img)
```
Ghi chú gốc: "Pillow size is (width, height)." / "NumPy shape is (height, width, 3)." — đúng hành
vi PIL/NumPy thật, không cần verify bằng tính toán (là thuộc tính API, không phải công thức vật
lý). "Save this image as practice.jpg to run the example."

## Trang 41 — ⚠️ Practice #2 with Python (CHÍNH LÀ "Practice #2" đã làm, xác nhận tên gọi chính thức)
"Practice #2 with Python / 2.1. Satellite images: Color enhancement", URL
`http://ds.data.jma.go.jp/mscweb/data/himawari/sat_img.php?area=se1` (CHÍNH XÁC URL đã dùng ở
`../practice/L2-02-himawari-vis-ir/` và `../practice/L2-03-image-enhancement/`). Yêu cầu: tải ảnh
Himawari khu vực Southeast Asia 1/2 (có biển): VIS, IR, WV; mở ảnh và hiển thị bằng Python;
1. Thực hành tăng cường màu (IR vàng + VIS xanh dương) — ĐÃ LÀM thật; 2. Đối lưu mây: VIS (R&G) +
IR (B) — biến thể 3 kênh CHƯA làm (ghi chú mở rộng); 3. Bài tập về nhà: đọc tài liệu JMA, tìm dữ
liệu vệ tinh áp dụng tổ hợp màu khác. **Quan trọng**: "Practice #2" ở đây và ở Lecture 2 (trang
66, "Download some images from VIS & IR and display them using python") là CÙNG MỘT bài thực
hành được nhắc lại/nối tiếp qua 2 bài giảng, không phải 2 bài khác nhau — ghi rõ điều này trong
walkthrough để không gây hiểu lầm về đánh số.

## Trang 42 — Practice #2.2 Enhancement
Cùng URL trang 41. Yêu cầu: tải ảnh Himawari SE Asia 1/2; thực hành các kỹ thuật tăng cường ảnh:
linear shift, linear contrast (high/low), ZA curve, MB curve, BD curve, Color enhancement. Đây
chính là phần "φ(DN) + ZA scheme" đã làm trong `../practice/L2-03-image-enhancement/` (linear
contrast = φ(DN); ZA curve = ZA scheme đã cài đặt) — MB và BD curve đầy đủ CHƯA được cài đặt
(BD chỉ có 4 hàng breakpoint chính thức ở trang 24, không đủ để tái tạo toàn bộ bảng màu).

## Trang 43 — Image enhancement (breakpoint text files) + bài tập về nhà
"NOAA OSPO Imagery Enhancement Tables" (ảnh minh hoạ, không có bảng số mới ngoài trang 24).
**"After class: Do image enhancement for at least 5 curves (water vapor, visible, IR, ...)"** — bài
tập về nhà mở, không có đáp số cụ thể để verify, chỉ ghi nhận làm `.ex` dạng gợi ý thực hành thêm.

## Trang 44 — Example of Python code: linear shifting (code ĐẦY ĐỦ, đọc được rõ)
```python
# To open Himawari image
# To do image enhancement: LINEAR SHIFTING
import numpy as np
from PIL import Image

img_org = Image.open('org_pic/se1_b13_0040_20201027.jpg')
img_org.show()

nx, ny = np.size(img_org)
r2pix = img_org.load()

# to make a linear enhancement to the darker side
ln_up = np.zeros([nx, ny], 'uint8')
     # uint8: Unsigned integer (0 to 255)
for ix in range(nx):
    for iy in range(ny):
        ln_up[ix, iy] = min(255, r2pix[ix, iy][1] + 55)

ln_up = np.rollaxis(ln_up, 0, 2)
img_up = Image.fromarray(ln_up)
img_up.save('out_pic/se1_b13_0040_20201027_up55.jpg')
img_up.show()
```
Code đọc được TRỌN VẸN, rõ ràng (không mờ, khác với ảnh chụp lớp học trước đó dùng cho ZA scheme).
Phép biến đổi: `ln_up = min(255, B13 + 55)` — làm sáng kênh IR (B13) thêm tối đa 55 DN, cắt ngưỡng
tại 255 (linear shift, không phải linear stretch). Xác nhận: biến `r2pix` (tên biến dùng để đọc
pixel qua `.load()`) đúng như suy đoán thận trọng trước đó từ ảnh mờ của đoạn code ZA scheme (phần
2.3.2) — CỦNG CỐ rằng cách đọc tên biến trước đó là hợp lý, dù vẫn đúng là KHÔNG nên chép nguyên
văn đoạn code mờ đó khi chưa chắc chắn 100%.

---

## Lỗi/nghi vấn nguồn đã phát hiện (tổng hợp)

1. **Trang 7**: câu hỏi "Human eyes can distinguish how many grey shades?" không có đáp án chuẩn
   hoá duy nhất trong tài liệu nào — các nguồn tham khảo bên ngoài cho khoảng 30-64 (ảnh tĩnh) tới
   700-900 (mắt thích nghi theo thời gian); không trình bày một con số như sự thật tuyệt đối.
2. **Trang 9**: chú thích biểu đồ có lỗi chính tả gốc "pixels localtions are absent" (nên là
   "locations") — giữ nguyên khi trích dẫn, có thể chú thích lỗi gõ.
3. **Trang 10 (Quizz Q1, Q2)**: không có đáp án in sẵn trên slide hay slide kế tiếp — câu trả lời
   trong walkthrough là SUY LUẬN có lý giải dựa trên quy tắc đọc histogram ở trang 9, không phải
   trích dẫn đáp án gốc của giảng viên.
4. **Trang 19**: lỗi chính tả gốc "meteorological sens" (nên là "sense") — giữ nguyên, chú thích.
5. **Trang 20**: trang trắng hoàn toàn (không lỗi, chỉ là slide chuyển cảnh/để trống trong bản gốc)
   — không gộp số trang vào đếm nội dung thực chất.
6. **Trang 21**: lỗi chính tả gốc "The warm areas are darken" (thiếu 'ed') và "are brightnen"
   (nên là 'brightened') — giữ nguyên ý nghĩa, chú thích lỗi gõ khi trích dẫn trực tiếp.
7. **Trang 24 (bảng BD)**: chỉ là "excerpt" (trích đoạn) — 4 hàng, KHÔNG phải bảng đầy đủ. Một ảnh
   chụp lớp học khác (dự án này, trước đó) có bảng dài hơn (11 hàng) mà 4 hàng trùng khớp CHÍNH XÁC
   với bảng chính thức này — củng cố độ tin cậy ảnh chụp đó, nhưng KHÔNG dùng các hàng còn lại của
   ảnh chụp (chưa có nguồn chính thức xác nhận) cho nội dung chính thức của site.
8. **Trang 26 (biểu đồ ZA/MB/BD)**: không có trục số/bảng breakpoint cho MB — mọi mô tả về hình
   dạng đường MB chỉ là QUAN SÁT THỊ GIÁC từ biểu đồ nhỏ trên slide, không có số liệu để verify.
9. **Trang 36**: câu duy nhất có lỗi ngữ pháp gốc "For monitoring one meteorological events" (số ít
   "one" + danh từ số nhiều "events") — giữ nguyên, chú thích.
10. **Trang 41/Lecture 2 trang 66**: cùng tên "Practice #2" xuất hiện ở CẢ 2 bài giảng khác nhau —
    không phải lỗi, mà là một bài thực hành được giới thiệu lại/nối tiếp qua 2 lecture; cần nói rõ
    trong walkthrough để tránh hiểu lầm là 2 bài tập độc lập trùng số.

## Chủ đề công thức đã verify bằng Python (data/verify/verify_lecture3.py)

1. Bài tập linear-stretch φ(DN) (trang 12-13): f(30)=0, f(125)=127.5, f(180)=221.0, f(220)=255 —
   2 phương pháp (công thức từng đoạn vs np.interp) khớp tuyệt đối.
2. Bộ lọc 3×3 mean/median (trang 39): mean=−38.00°C, median=−41.00°C — 2 phương pháp (tính tay vs
   numpy) khớp tuyệt đối; median gần giá trị lân cận thật hơn mean.
3. Gamma correction (trang 15): giá trị mẫu tại r=0.5 cho γ=0.45/1/2.2 — 2 phương pháp (luỹ thừa
   trực tiếp vs exp(γ·ln r)) khớp tuyệt đối.
4. Histogram equalization (trang 16): minh hoạ công thức trên histogram tổng hợp (KHÔNG phải dữ
   liệu vệ tinh thật) — 2 phương pháp (vòng lặp tường minh vs vector hoá) khớp tuyệt đối.
5. Độ phân giải đo bức xạ 2ⁿ (trang 8): 8/11/12/14/16/24-bit — 2 phương pháp (2**n vs exp(n·ln2))
   khớp tuyệt đối, đối chiếu đúng 4 số liệu thật in trên slide (256/2048/4096/16384).
