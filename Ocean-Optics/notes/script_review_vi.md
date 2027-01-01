# Phản biện lời giảng tiếng Việt: 212 slide, 16 bài

Phạm vi: đọc hết 212 đoạn tiếng Việt trong `work/podcast/units.json` (27 313 từ), đối chiếu với `build/lectures/w_*.py` (nguồn), với bản EN cùng slide, và với `build/podcast/speech.py`, `make_units.py`, `chunking.py`. Các con số dưới đây được đếm bằng Python trên đúng văn bản đó. Tôi không nghe thử giọng Linh, nên mọi nhận định về "máy đọc sai" là suy ra từ văn bản và quy tắc chuyển đổi; cần nghe thử vài đoạn mẫu (danh sách ở mục 8) trước khi sửa hàng loạt.

## 1. Tóm tắt (10 dòng)

1. Nội dung khoa học nhìn chung trung thành với bản EN (không lệch số nào giữa EN và VI), nhưng văn phong là "ghi chú của người dạy về cái slide", không phải lời giảng cho người học: 83/212 slide có câu nói với giảng viên hoặc về "file" (như "Sửa cho file", "Hỏi lớp", "Hãy chỉ vào", "ta không dùng", "các giá trị đọc từ đồ thị").
2. Bản podcast đọc thẳng những câu đó cho học viên nghe, nên giọng đọc đang nói với một người không có mặt.
3. Bài RS (rs1-rs4), LT và BO khá ổn (câu ngắn, ít ký hiệu). Bài MO từ mo2 đến mo6 là điểm yếu nặng nhất: trung bình 137-172 từ/slide, 7-9 con số/100 từ, 3-6,5 ký hiệu rơi vãi/slide, và nhiều slide chỉ là "đọc lại chú thích hình".
4. 34 slide có cụm "(công thức được hiển thị trên slide)" làm gãy câu; 12 slide còn rơi chữ LaTeX ("propto", "circ", "ell", "theta, phi") hoặc chỉ số dưới/trên chưa xử lý.
5. Lỗi đơn vị do `speech.py`: "30 c mét trên giây" (cm/s), "k gam trên mét khối" (kg/m³), "micrômét ol" (µmol), 38 chỗ "150 m" không đọc thành "mét", "Topex trên Poseidon", URL "trên trên", ngày "2019 trên 03 trên 17".
6. Mẫu câu lặp máy móc: "Thông điệp:" 40 lần (38 lần ở mo), nhãn "Giá trị." 31 lần (dịch sai từ "Why it matters"), "Slide + động từ" làm chủ ngữ 24-32 lần, "Các giá trị đọc từ đồ thị" 27 lần.
7. Dịch sai hoặc gượng nghĩa có thể chỉ ra: "hai chiều" cho bidirectional (phải là "hai hướng"), "đoàn Aqua" cho Aqua train (A-Train), "bỏ đi" cho discards, "lớp mỏng vô hạn" cho infinitely thin, "quy tắc kế toán" cho bookkeeping, "tìm" cho retrieve (15 lần), "độ phát xạ" cho emittance (dễ lẫn với emissivity).
8. Có ít nhất 5 chỗ nói quá hoặc dễ sai về vật lý cần kiểm lại: mo2.24, mo5.64, mo1.14, rs3.29, rs4.45; cộng với một mâu thuẫn đánh số phần bài (mo1.2/mo1.9 nói "phần 4", mo7.85 nói "Phần III").
9. Thuật ngữ chưa thống nhất: hiệu ứng gói/rời rạc, mảnh vụn/chất vụn, float/phao/phao profiling, micromet/micrômét, hấp thu/hấp thụ, "cận hồng ngoại" và "near infrared" xen trong cùng một đoạn (bo2.18).
10. Việc nên làm trước: (a) sửa `speech.py` (mục 7), (b) thêm trường lời đọc riêng cho podcast (`say=`) và viết lại khoảng 30 slide ở mục 5, (c) bỏ toàn bộ câu meta khỏi bản đọc, (d) thay nhãn "Giá trị." và "Thông điệp:" bằng lối nói tự nhiên.

## 2. Bảng điểm (1-5)

| Tiêu chí | RS (rs1-4) | MO1 | MO2-3 | MO4-6 | MO7-8 | LT + BO | Toàn khóa |
|---|---|---|---|---|---|---|---|
| Đủ ý (hình, trục, thông điệp, giới hạn) | 4 | 4 | 3,5 | 3 | 2,5 | 4 | 3,5 |
| Rõ ràng, dễ hiểu | 4 | 3,5 | 3 | 2 | 3 | 3,5 | 3 |
| Chính xác thuật ngữ | 3,5 | 3 | 3 | 3 | 3 | 3,5 | 3 |
| Tự nhiên (giọng giảng viên Việt) | 3 | 2,5 | 2 | 1,5 | 2,5 | 3 | 2,5 |
| Logic, liên kết | 3,5 | 3,5 | 3 | 2,5 | 2,5 | 4 | 3 |
| Khả năng đọc thành tiếng (bản b) | 3,5 | 2,5 | 2 | 1 | 2 | 3 | 2 |

Giải thích ngắn. "Đủ ý" của MO4-6 bị kéo xuống vì đoạn nói mô tả hình rất tỉ mỉ nhưng thiếu ý giảng (vì sao phải quan tâm, so với cái gì). "Đủ ý" của MO7-8 thấp vì khoảng 15 slide chỉ tả ảnh (mục 5.3). "Khả năng đọc" của MO4-6 là 1 vì mỗi slide trung bình có 4-6 ký hiệu rơi vãi và nhiều danh sách số liệu không thể nghe.

Số liệu nền:

| Bài | Số slide | Từ | Từ/slide | Câu dài nhất | Số câu >40 từ | Số/100 từ | Ký hiệu rơi/slide |
|---|---|---|---|---|---|---|---|
| rs1 | 10 | 1349 | 135 | 190 | 2 | 2,9 | 0,3 |
| rs2 | 8 | 1003 | 125 | 180 | 0 | 1,7 | 0,0 |
| rs3 | 14 | 1674 | 120 | 146 | 9 | 3,4 | 0,5 |
| rs4 | 18 | 1799 | 100 | 128 | 3 | 4,6 | 0,1 |
| mo1 | 19 | 2571 | 135 | 206 | 9 | 3,2 | 3,2 |
| mo2 | 8 | 1352 | 169 | 195 | 8 | 9,3 | 3,0 |
| mo3 | 18 | 2321 | 129 | 226 | 11 | 8,8 | 2,6 |
| mo4 | 13 | 1776 | 137 | 232 | 7 | 7,8 | 4,2 |
| mo5 | 13 | 2082 | 160 | 280 | 11 | 7,1 | 5,1 |
| mo6 | 13 | 2232 | 172 | 237 | 16 | 9,3 | 6,5 |
| mo7 | 20 | 2027 | 101 | 246 | 9 | 4,7 | 1,1 |
| mo8 | 16 | 1922 | 120 | 184 | 6 | 6,5 | 2,4 |
| lt1 | 15 | 1587 | 106 | 186 | 4 | 1,6 | 1,1 |
| lt2 | 9 | 1255 | 139 | 176 | 7 | 2,4 | 2,0 |
| bo1 | 13 | 1677 | 129 | 197 | 11 | 3,8 | 1,8 |
| bo2 | 5 | 686 | 137 | 191 | 2 | 3,5 | 2,4 |

Toàn khóa: trung bình 129 từ/slide (trung vị 126); 49 slide từ 160 từ trở lên, 13 slide từ 200 từ trở lên (tối đa mo5.68 với 280 từ); 23 slide từ 80 từ trở xuống (tối thiểu mo7.95 với 32 từ). Độ dài câu: trung bình 18 từ, 277/1516 câu dài hơn 30 từ, 115 câu dài hơn 40 từ, 48 câu dài hơn 50 từ, câu dài nhất 109 từ. Một đoạn nói một phút thoải mái chứa khoảng 120-150 từ tiếng Việt; vượt 190 từ thì người nghe không còn kịp nhìn slide.

## 3. Hai vấn đề gốc (đọc trước khi xem 20 mục)

Vấn đề gốc A: một văn bản phục vụ hai người đọc. Nguồn `w_*.py` được viết như "kịch bản cho giảng viên cầm slide" (có `Lưu ý cho file`, `Hỏi lớp`, `Chỉ vào thanh màu`, `Ta không dùng`), còn `make_units.py` đem nguyên văn bản đó ra đọc cho học viên nghe podcast. Hai đối tượng này cần hai văn bản khác nhau. Cách làm gọn nhất: thêm vào `S(...)` một trường tùy chọn `say=(EN, VI)` cho podcast; nếu không có thì mới dùng `vi` sau khi lọc câu meta. Các câu meta hiện nay nên chuyển sang trường `notes` chỉ hiện trên web cho giảng viên.

Vấn đề gốc B: lời giảng bám theo hình thay vì bám theo ý. Nhiều đoạn có cấu trúc "Hình X cho thấy A, B, C. Ô trái... Ô phải... Các giá trị đọc từ đồ thị. Thông điệp: ...". Người học đang nhìn slide nên không cần nghe tả từng ô; họ cần nghe: nên nhìn vào đâu, so sánh cái gì với cái gì, rút ra điều gì, điều đó nối với khái niệm nào đã học. Tả hình chỉ nên chiếm một câu.

## 4. Hai mươi vấn đề quan trọng nhất (xếp theo mức độ)

Ghi chú: các tham chiếu "mục 4.N" ở dưới nghĩa là "vấn đề N" của mục này.

Quy ước: [VI] là lỗi của lời giảng, [PC] là lỗi do bộ chuyển đổi hoặc chỉ hiện ra khi đọc thành tiếng. Mỗi mục có bản viết lại.

### 1. [VI+PC] Lời nói với giảng viên và ghi chú về "file" bị đọc cho học viên nghe (83 slide)
Đếm: 13 slide có chữ "file"; 21 slide có câu sai khiến hoặc nói với lớp ("Hãy ...", "Hỏi lớp", "Cho lớp thấy", "Chỉ vào", "Dạy cách đọc", "Nói chậm câu này", "Cảnh báo lớp"); 16 slide có "ta/chúng tôi đọc/hiểu/không dùng"; 28 slide có "các giá trị đọc từ ..."; 10 slide có "slide không định nghĩa/không ghi ..."; 6 slide có "mang tính minh họa". Hợp lại 83 slide, nhiều nhất ở mo3 (10), mo4 (8), mo5 (7), rs3/rs4/mo7 (6 mỗi bài).
Ví dụ gốc (rs1.7): "Hai chỗ sửa cho file: tên đúng là Stefan chứ không phải “Stephan”, và số mũ của định luật Planck được dàn chữ mơ hồ; số mũ đúng là (công thức được hiển thị trên slide) Giá trị. Wien và Stefan–Boltzmann giải thích vì sao ..."
Viết lại: "Định luật Planck cho độ chói phổ của vật đen, và nó chỉ phụ thuộc nhiệt độ. Cộng theo mọi bước sóng, ta có định luật Stefan–Boltzmann: năng lượng phát ra tăng theo nhiệt độ mũ bốn. Tìm cực đại theo bước sóng, ta có định luật Wien: bước sóng đỉnh bằng 2898 chia cho nhiệt độ, với nhiệt độ tính bằng kelvin và bước sóng tính bằng micrômét. Nhìn đồ thị: đường càng nóng thì càng cao và đỉnh càng lệch sang trái. Vì thế Mặt Trời ta thấy qua ánh sáng phản xạ ở vùng khả kiến, còn Trái Đất thì phát ra hồng ngoại nhiệt." (Lỗi chính tả của slide gốc chuyển vào `notes`.)
Các câu khác cần gỡ: rs1.3 "Dòng cuối của trang này bị cắt trong file"; rs2.11/rs2.12/rs2.15 "Sửa cho file"; rs4.48 "Ghi chú về file: “2002–nay” ..."; rs4.50 "(một phần dòng chữ bị cắt trong file)"; mo1.5 "Hai lưu ý cho file. Tiêu đề có lỗi chính tả"; mo1.9 "Quan trọng cho file: phần 3 ... 120 slide này"; mo2.20/mo2.23 "Lưu ý khi đọc: slide in “cos2 theta”"; mo3.42 "Nhãn trục y bị cắt trên slide"; mo4.53 "cách đọc của chúng ta"; mo6.73 "Trang không có nguồn hay chú thích"; mo7.101 "giảng viên không giải thích sự nhấn mạnh này"; lt2.16 "Lưu ý cho file: chữ rho dùng cho hai việc" (ý này có giá trị sư phạm, xem mục 17); lt2.23 "Lời giải của buổi thực hành không đăng trên trang này".

### 2. [VI+PC] Công thức bị bỏ khỏi bản đọc làm đoạn văn mất ý và gãy câu (34 slide)
Danh sách: rs1.7, rs4.35, mo1.5, mo1.18, mo1.19, mo2.20, mo2.22, mo2.23, mo3.31, mo3.33, mo3.34, mo3.38, mo3.41, mo4.48, mo4.49, mo4.51, mo4.52, mo4.53, mo5.59, mo5.62, mo5.63, mo5.68, mo6.74, mo6.83, lt1.7, lt1.14, lt2.16, lt2.18, lt2.19, bo1.3, bo1.7, bo1.11, bo1.13, bo2.18.
Nguyên nhân: `speech()` bỏ mọi khối `$$` có `\frac`, `\int`, `\sum`... hoặc dài hơn 60 ký tự, chỉ chèn câu "(công thức được hiển thị trên slide)" cho lần đầu (`seen[0] == 1`), các lần sau chèn chuỗi rỗng; khối ngắn thì được đọc thô qua `relation_words`. Khối công thức thường không có dấu chấm, nên câu sau dính vào câu trước ("... b cộng a bằng c Phương trình như in là (công thức ...) trong đó S là ...").
Hậu quả: slide có 2 công thức (mo5.68, mo4.51, mo6.84) mất luôn một công thức mà người nghe không biết; slide mà công thức là thông điệp (lt1.7, lt2.19, bo1.11) chỉ còn câu phụ.
Viết lại mẫu, mo5.59: "Một chùm song song có công suất Φ không đi vào một lớp nước mỏng. Ánh sáng mất dần vì hấp thụ và vì tán xạ ra khỏi chùm, nên hệ số suy giảm c bằng a cộng b. Với môi trường đồng nhất, công suất còn lại sau đoạn đường ℓ là Φ không nhân e mũ trừ c nhân ℓ: giảm theo hàm mũ. Đây chính là định luật Beer–Lambert, và cũng là phương trình truyền bức xạ ở slide 5 khi bỏ số hạng thu thêm."
Cách sửa hệ thống: (i) cho mỗi công thức một câu đọc bằng lời ngay trong kịch bản (`say=` hoặc chú thích dạng `<<nói: ...>>` bên cạnh khối `$$`); (ii) không dùng chung một câu đệm cho mọi công thức; nếu phải dùng, dùng "công thức này nằm trên slide" và đặt sau một câu hoàn chỉnh; (iii) bảo đảm có dấu chấm sau mỗi khối thay thế.

### 3. [PC] Ký hiệu rơi vãi: chữ cái rời, chữ LaTeX, chỉ số dưới/trên, dấu phẩy, dấu nháy (khoảng 45 slide)
Đếm trong bản đọc: "I O P" 50 lần, "b B P" 36, "C D O M" 32, "b P" 29, "c P" 23, "P O C" 20, "D O C" 10, "a C D O M" 8, "Q A", "Q B", "Q B B", "a D S", "a Y S", "a N A P", "b P N A", "Z E U", "F N(355)", "a C M(355)".
Còn lại chữ LaTeX: "propto" (mo2.20, mo2.23, mo3.41), "circ" (mo2.22, mo5.62: "beta w(90 circ )"), "ell" (mo5.59: "Phi ell bằng Phi 0 e -c ell"), "( theta, phi )" (mo1.5, mo1.17, ...: 14 slide), "phi i / phi a / phi s" (mo1.17), "chi" (chi beta p).
Chỉ số dưới/trên chưa xử lý: ₀ ₁ ₂ (mo5.59, mo7.104, mo1.13 "CO₂"), ′ (mo1.5, mo3.29, mo3.41), ⁻¹ ⁻⁴ (mo2.21 "g kg⁻¹", mo2.23, mo5.68 "ml⁻¹", mo6.80 "s⁻¹").
Ví dụ gốc (mo3.33): "Đồ thị phải trên cho Q A(440) theo tổng chlorophyll: gần 1 ở 0,03 đến 0,1 và khoảng 0,4 ở 10 đến 30 miligam trên mét khối."
Viết lại: "Ở đồ thị phải trên, Q a, tỉ số hấp thụ của tế bào so với hấp thụ của cùng lượng sắc tố hòa tan, gần bằng 1 khi chlorophyll chỉ vài phần trăm miligam trên mét khối, và chỉ còn khoảng 0,4 khi chlorophyll lên 10 đến 30. Q a càng nhỏ, hiệu ứng gói càng mạnh."
Nguyên tắc: khi ký hiệu có từ hai chữ cái trở lên, hãy nói bằng tên ("tán xạ ngược của hạt", "hấp thụ của chất hòa tan"), giới thiệu ký hiệu đúng một lần ở lần đầu, sau đó chỉ dùng tên. Bảng ánh xạ đề xuất cho `speech.py` ở mục 7.

### 4. [VI+PC] Đoạn nói thành danh sách số liệu không thể nghe (18 slide)
Ví dụ gốc (mo6.76, 227 từ): "... (Nam Mid-Atlantic Bight vào mùa hè và vào thu–đông–xuân, Hudson tháng 7 năm 2008, vịnh Delaware mùa hè 2005 trên 2006, Hudson tháng 5 và tháng 11 năm 2007 và tháng 5 năm 2009, vịnh Maine cuối tháng 5–đầu tháng 6 năm 2007 và cuối tháng 4 năm 2007)."
Viết lại: "Với mỗi vùng và mỗi mùa, D O C và hấp thụ của C D O M nằm trên một đường thẳng riêng, nhưng độ dốc các đường khác nhau. D O C trên mỗi đơn vị hấp thụ lớn nhất ở vùng Mid-Atlantic Bight vào mùa hè, nhỏ nhất ở vịnh Maine. Có hai lý do: nguồn vật liệu đổi từ bắc xuống nam, và giữa xuân và thu, quang oxy hóa làm C D O M mất màu trong khi D O C vẫn tích lũy. Kết luận thực hành: không có một công thức chung cho mọi nơi; mỗi vùng, mỗi mùa cần hiệu chỉnh riêng."
Các slide tương tự: mo3.42 (danh sách Kattegat, vịnh Mexico, 1305 mẫu, 877 mẫu), mo3.29 (danh sách 8 carotenoid), mo4.55 (10 tên loài Latin), mo4.54 (hai tựa bài báo tiếng Anh dài), mo4.56, mo5.66, mo6.75, mo6.77 (danh sách sông), mo6.84, mo7.101, mo8.110 (tựa bài báo tiếng Anh), mo8.115 (danh sách số float), bo2.17 (9 tên cờ LAND, HIGLINT, HILT, STRAYLIGHT, CLDICE, ATMFAIL, LOWLW, NAVFAIL, NAVWARN), mo5.68.
Quy tắc: mỗi slide tối đa 3-4 con số trong lời nói; số liệu chi tiết nằm trên slide hoặc trong bảng `notes`. Tên loài, tựa bài, mã cờ: nhắc tối đa một ví dụ.

### 5. [PC] Lỗi đơn vị do bộ chuyển đổi (lỗi chắc chắn, có thể sửa tức thì)
- "30 c mét trên giây" (mo8.108) và "c mét trên giây" (mo8.109): mẫu `m s⁻¹` đứng trước `cm s⁻¹` trong `UNIT_VI` nên "cm s⁻¹" bị xé thành "c" + "mét trên giây".
- "23 tới 25 k gam trên mét khối" (mo6.81), "k gam" (mo8.109): mẫu `g m⁻³` bắt được đoạn sau của `kg m⁻³`.
- "micrômét ol trên mét vuông s⁻¹" (mo6.80): "µmol m⁻² s⁻¹" bị mẫu `µm` bắt trước (cần "micrômol trên mét vuông trên giây"). Từ "s⁻¹" không được chuyển.
- "micro M" và "400 micro M C" (mo6.75, mo6.76): "µM" (micromol trên lít) bị đọc thành "micro M".
- "đơn vị micro trên mét ml⁻¹" (mo5.68): "µm⁻¹ ml⁻¹".
- Chưa có quy tắc cho đơn vị đứng trần sau số: 38 chỗ "150 m", "400 m", "0 tới 250 m" ở 19 slide (rs4.47, mo1.13, mo5.67, mo5.70, mo6.80-84, mo7.94, mo7.102, mo7.104, mo8.107-109, mo8.111, mo8.112, mo8.118, mo8.120, lt1.3); "GHz" (rs1.1, rs4.45, rs4.50), "K" (rs1.7), "g" (mo5.68), "dpi" (mo8.115), "355 foot" (mo7.91, nên đổi sang "khoảng 108 mét").
- "5 độS, 150 độW" (mo6.82) và "60 độN tới 60 độS" (mo8.113).
- Cách ghi "micromet" (rs1.1, rs1.7, rs1.8) khác "micrômét" (11 slide) và "nanômét" (113 lần).
Sửa: đặt mẫu dài trước mẫu ngắn (`kg`, `cm s⁻¹`, `µmol`), thêm quy tắc đơn vị trần sau số (`(?<=\d)\s*m\b` và các đơn vị khác), chuẩn hóa "micrômét" một kiểu.

### 6. [PC] Dấu gạch chéo bị đọc thành "trên" cho cả tên riêng, URL và ngày tháng (9 slide)
`t.replace('/', ' trên ')` áp dụng cho mọi dấu gạch chéo: "Topex trên Poseidon" (rs4.45, rs4.46, rs4.47), "R trên V Pelican", "R trên V Ocean Colour" (mo4.51), "http: trên trên marine.rutgers.edu trên cool" (mo7.92), "https: trên trên biogeochemical-argo.org trên" (mo8.116), "Cycle 131, ngày 2019 trên 03 trên 17" (mo8.117), "vịnh Delaware mùa hè 2005 trên 2006" (mo6.76), "P O C trên chlorophyll" (mo5.71, đúng nghĩa chia nhưng xem mục 15).
Sửa: chỉ đổi "/" thành "trên" khi hai bên là đơn vị; "Topex/Poseidon" đọc "Topex Poseidon"; "R/V" đọc "tàu nghiên cứu"; bỏ URL trong bản đọc và nói "địa chỉ trên slide"; ngày viết lại thành "17 tháng 3 năm 2019".

### 7. [VI] Mức lặp của mẫu câu khiến giọng như máy (xem bảng thống kê mục 6)
Ví dụ điển hình, mo6.80: "... Thông điệp: huỳnh quang chỉ là chỉ thị đại diện của chlorophyll nếu dập tắt không quang hóa được hiệu chỉnh. Giá trị. Mọi chuỗi thời gian huỳnh quang từ float và glider (slide 110 đến 111) phải được hiệu chỉnh hiệu ứng này; đó là một hiệu chỉnh chuẩn trong quang sinh học."
Viết lại: "Điều rút ra: huỳnh quang chỉ thay được chlorophyll khi ta đã hiệu chỉnh hiện tượng dập tắt này. Vì vậy mọi chuỗi huỳnh quang từ float và glider, mà ta sẽ gặp ở slide 110 và 111, đều phải hiệu chỉnh trước khi dùng. Đây là một bước chuẩn trong quang sinh học."
Sau khi chuyển về lời nói tự nhiên, bỏ nhãn "Thông điệp:" và "Giá trị." hoàn toàn, thay bằng các câu nối đa dạng: "Điều cần nhớ là ...", "Vậy ...", "Nói cách khác ...", hoặc đơn giản là câu kết luận không nhãn.

### 8. [VI] Nhãn "Giá trị." là dịch sai từ "Why it matters"
31 slide có "Giá trị. ..." ngay sau nội dung, ví dụ rs1.1 "Giá trị. Nó nối mỗi ứng dụng với dải phổ ...". Với người nghe, "Giá trị" gợi nghĩa "giá trị số" hoặc "giá cả", không phải "vì sao điều này quan trọng". Ngoài ra nhãn được đọc như một từ đơn cụt lủn giữa hai câu. `make_units.py` dòng `WHY = {'vi': 'Giá trị. %s'}` nên sửa thành câu mở tự nhiên luân phiên: "Vì sao điều này quan trọng?", "Điều này quan trọng vì ...", "Hãy nhớ điều này vì ...", hoặc bỏ nhãn và viết thẳng.
Ví dụ rs3.21: "Giá trị. Trang này giải thích vì sao màu đại dương khó: tín hiệu cần tìm là phần chênh lệch nhỏ trong một số lớn." → "Đó cũng là lý do màu đại dương khó làm: thứ ta cần là một chênh lệch nhỏ trong một con số lớn."

### 9. [VI] Dịch sai nghĩa hoặc dịch từng chữ (gượng)
- rs1.2, rs1.4, rs2.16, rs4.35: "hai chiều" cho bidirectional và two-dimensional. BRDF là "hàm phân bố phản xạ hai hướng" (bidirectional); "hệ số phản xạ hai chiều" (rs1.2) phải là "hai hướng". Ở rs2.16 ("ảnh hai chiều") và rs4.35 ("detector hai chiều") đúng nghĩa không gian, nên trong cùng bài dùng hai nghĩa của "hai chiều" dễ lẫn.
- rs4.34: "bay theo đội hình cùng đoàn Aqua" (EN: flying in formation with the Aqua train). Phải là "bay cùng đoàn vệ tinh A-Train, gần Aqua".
- rs4.33: "cảm biến chỉ ghi cường độ đã bỏ đi thêm hai thông tin" (EN: discards two more pieces of information). "Bỏ đi" là vứt; ý đúng là "bỏ lỡ" hoặc "bỏ sót".
- mo1.17: "Các định nghĩa là giới hạn cho một lớp mỏng vô hạn" (EN: infinitely thin slab). Phải là "lớp mỏng vô cùng" hoặc "lớp có bề dày tiến tới không".
- mo1.5: "quy tắc kế toán" (bookkeeping): nói "phép cộng trừ năng lượng" hoặc "quy tắc cộng".
- mo3.30: "là nguồn gốc của hiệu ứng gói bàn ở các slide sau" (EN: discussed in the next slides). "gói bàn" là câu hỏng; sửa "hiệu ứng gói, mà ta sẽ bàn ở các slide sau".
- rs3.31: "vi khuẩn lam giống Synechococcus" (Synechococcus-like cyanobacteria). Nên nói "nhóm vi khuẩn lam kiểu Synechococcus".
- mo4.46: "với tán xạ của hạt, không thể phân biệt, từ phép đo tại chỗ, đóng góp của các loại hạt khác nhau" (dịch bám cú pháp EN). Viết lại: "Từ phép đo tại chỗ, ta không tách được phần đóng góp của từng loại hạt vào tán xạ của hạt."
- bo2.14: "so sánh táo với cam" là calque từ "apples with oranges"; người Việt nói "so sánh hai thứ không cùng loại".
- mo4.53: "b P đo được thấp hơn ở đầu lam một lượng delta b P" (delta đọc thành chữ Hy Lạp).
- "tìm" dùng cho retrieve: 15 lần ở 12 slide (rs3.21, rs3.23, rs3.26, rs3.28, rs3.30, rs4.43, bo1.2, bo1.8, bo2.14...). "Tìm" nghe như search; dùng "suy ra", "ước lượng", "khôi phục" hoặc "lấy ra từ hệ số phản xạ". Riêng "phép nghịch/phương pháp nghịch" (inversion) nên nói "phép nghịch đảo (inversion)" lần đầu.
- Thuật ngữ "độ phát xạ" (rs1.3, rs1.7, lt1.8) dịch emittance. Trong nhiệt bức xạ, "độ phát xạ" thường là emissivity (hệ số phát xạ từ 0 đến 1); rs1.7 Stefan-Boltzmann có cả hai khái niệm. Đề xuất: "độ xuất xạ (radiant exitance)", định nghĩa bằng công thức một lần, đơn vị W/m², và dùng nhất quán.
- "Hấp thu" (mo1.13) và "hấp thụ" (mọi nơi khác): thống nhất "hấp thụ".

### 10. [VI] Nói quá hoặc sai vật lý ở một số chỗ cần kiểm tra
- mo2.24 (Thông điệp): "ánh sáng lam bị lấy đi chủ yếu do tán xạ và ánh sáng đỏ do hấp thụ". Trên chính số liệu của slide: a_w min khoảng 0,005 m⁻¹ ở 415 nm và b_w khoảng 0,007 ở 400 nm; hai đường cắt nhau ở 430-440 nm. Vậy chỉ đúng cho đoạn tím-lam dưới khoảng 430 nm; từ 450-480 nm trở đi hấp thụ đã lớn hơn tán xạ nhiều lần (a_w(480) khoảng 0,015 so với b_w khoảng 0,004). Đề xuất: "Dưới khoảng 430 nm, tán xạ và hấp thụ của nước tinh khiết cùng cỡ nhau; đi về bước sóng dài, hấp thụ trội hẳn và tăng nhanh. Hấp thụ nhỏ nhất ở vùng lam, đó là lý do nước trong có màu lam."
- mo5.64 (và phần Giá trị): "Hạt nhỏ: ... tán xạ Rayleigh ... tỉ lệ với thể tích" và "b P theo bề mặt hạt còn P O C theo thể tích". Với hạt rất nhỏ, tiết diện tán xạ Rayleigh tỉ lệ với bình phương thể tích (chia λ⁴); tỉ lệ với thể tích là đúng cho hấp thụ. Cũng nên tránh "bị khúc xạ và phản xạ chi phối (tán xạ Rayleigh)" vì Rayleigh là tán xạ lưỡng cực. Cần đối chiếu slide gốc; nếu slide nói vậy thì ghi "theo slide" và sửa trong phần kiểm tra.
- mo1.14 (Giá trị): "Case 1 và Case 2 là giả thuyết đứng sau mọi sản phẩm màu đại dương chuẩn". Giả thuyết Case 1 là nền của thuật toán chlorophyll tỉ số băng, không phải "mọi" sản phẩm; nên nói "nền cho sản phẩm chlorophyll chuẩn".
- rs3.29: "sai khác tương đối khoảng 40 phần trăm". Từ ba giá trị của chính bảng (1,13 ± 0,24; 1,22 ± 0,37; 0,94 ± 0,28) độ tản mạn tương đối là 21%, 30%, 30%; 40% chưa khớp. Kiểm lại nguồn slide.
- mo1.4: "vệ tinh làm trong nửa phút điều mà tàu làm trong một thế kỷ": đúng về số lượng quan trắc, nhưng so sánh nửa triệu điểm hiếm với nửa triệu điểm của một lần quét là so sánh khác loại (chỉ bề mặt, chỉ màu, không độ sâu); thêm một mệnh đề giới hạn.
- rs4.45: "để tránh hiện tượng răng cưa của thủy triều chu kỳ 24 giờ": trong lý thuyết, quỹ đạo đồng bộ mặt trời gây aliasing cho thành phần thủy triều bán nhật của Mặt Trời (S2, chu kỳ 12 giờ). Kiểm lại nội dung slide; nếu slide ghi 24 giờ thì đây là điểm cần chú thích.
- rs2.11 nói độ cao 36 000 km, rs2.13 nói 35 800 km cho cùng vệ tinh địa tĩnh. Chọn một giá trị hoặc nói "khoảng 36 000 km (chính xác hơn, 35 786 km)".
- mo2.22: các giá trị đọc ở 90° là 6,5; 2,2; 0,95. Áp dụng công thức Morel của slide 20 với S=0 cho 6,4; 2,2; 0,78; giá trị 550 nm lệch khoảng 20% (lớn hơn sai số 10% ghi trong lời giảng). Nên kiểm.

### 11. [VI] Mâu thuẫn và tham chiếu chéo
- Đánh số phần bài: mo1.2 "phần 4 của bài (nền tảng mới)", mo1.9 liệt kê bốn phần với phần 4 = nền tảng mới (và phần 3 không có slide), mo7.85 "Phần III của bài, “Hướng tới các nền tảng mới”". Ba chỗ không khớp; học viên nghe liên tục sẽ thấy lạ. Thống nhất: "phần cuối của bài (phần 4)" và ghi chú rằng slide gốc đánh số III.
- Tham chiếu giữa các bài: mo7.90 "so với slide 17 của bài I O P–A O P", rs1.3 "trang 16 của slide I O P–A O P", lt1.10 "trang 5 của bài viễn thám", mo1.12 "slide 59 đến 62". Những chỗ này đúng nhưng không có chữ "bài"/"phần" đứng trước con số. Trong podcast liền mạch, "slide 59" có thể bị hiểu là slide số 59 của bài đang nghe hay của bài khác. Nên nói "ở slide 59 của bài này" hoặc "ở bài viễn thám, slide 5".
- Phương trình truyền bức xạ được giảng ba lần: rs1.5 (kèm ghi chú thừa số 2π), mo1.5 (kèm ghi chú tương tự, nhưng ký hiệu khác), lt1.10. Nội dung lặp gần như nguyên xi, trong khi rs1.5 và mo1.5 đều có câu "thừa số 2 pi". Nên để rs1.5 giảng đầy đủ, mo1.5 và lt1.10 mở bằng "như đã gặp ở bài viễn thám" và chỉ nhấn phần mới (mo1.5: hình một lớp mỏng, lt1.10: điều kiện biên).
- Nội dung trùng giữa rs3 và bo1: bo1.1 gần như rs3.19, bo1.2 rs3.26, bo1.3 rs3.23, bo1.8 rs3.28. Nếu hai bài đứng sát nhau trong podcast sẽ nghe hai lần; nên để bo1 bắt đầu bằng "nhắc nhanh" và đi thẳng vào phần mới (QAA, GIOP, O C four).
- lt2.18 đến lt2.19: "0,085 đến 0,1" cho f'/Q nhưng ghi chú "0,54 f trên Q ở trang 18" đặt cạnh nhau dễ gây rối: người nghe có thể không biết đâu là hằng số nào. Viết rõ "f trên Q" và "f phẩy trên Q" bằng tên ("f chia Q, dạng gọn; f phẩy chia Q, dạng đầy đủ").

### 12. [VI+PC] Thuật ngữ chưa nhất quán trong cùng khóa học
Bảng đếm (số lần xuất hiện, số slide):

| Khái niệm | Các cách dùng hiện có |
|---|---|
| package effect | "hiệu ứng gói" 7 (4 slide), "hiệu ứng rời rạc" 3 (3 slide), "hiệu ứng gói bàn" (1 lỗi) |
| detritus | "mảnh vụn hữu cơ/mảnh vụn" 11 (9 slide), "chất vụn" 1 (mo3.43 "chất vụn có màu") |
| non-algal particles | "hạt phi tảo" 6 (5 slide), "hạt không phải tảo" 7 (4 slide) |
| float | "float" 44 (18 slide), "phao" 11, "phao profiling" (mo7.93), "phao float" (mo1.2) |
| glider | "glider" 36 (16 slide), đều không dịch |
| độ dài | "micromet" 3, "micrômét" 15, "nanômét" 113 |
| biểu thức đọc | "a W", "a w", "a P", "a phy", "a phi", "a ph" cho các ký hiệu khác nhau |
| ultraviolet | "tia ultraviolet" (mo1.10), "ultraviolet" (mo2.25, 2.26, 2.27, mo3.38), "tử ngoại/cực tím" không dùng |
| front | "front" 9 (4 slide), "vùng front" |
| aerosol | "aerosol" 14 (8 slide); chưa thấy dùng "sol khí" |

Đề xuất chuẩn ở mục 9.

### 13. [VI] Đoạn tả ảnh chiếm chỗ lời giảng: khoảng 15 slide mo7-mo8 và mo3 gần như không có nội dung giảng
Danh sách có ít hơn 80 từ hoặc chỉ tả ảnh: mo3.39, mo3.40, mo3.43, mo7.86, mo7.87, mo7.88, mo7.89, mo7.95, mo7.96, mo7.99, mo7.100, mo8.113, mo8.114, mo8.116, mo8.119, lt1.4, lt1.8, bo1.9, bo2.16. Một số có chữ "Slide mang tính minh họa" (mo3.30, mo3.39, mo3.40, mo7.86, mo7.95, mo7.99).
Ví dụ gốc (mo7.95, 32 từ): "Ảnh một chiếc float trong nước, hơi nghiêng với đỉnh ở mặt nước, và một tàu nghiên cứu ở phía sau. Slide mang tính minh họa."
Viết lại gộp với mo7.96: "Đây là một float đang trôi gần mặt nước, và đây là cảnh thả nó từ tàu. Chỉ cần một con tàu và vài giờ để thả; sau đó float tự làm việc nhiều tháng, thậm chí nhiều năm. Hãy nhớ điều này khi so sánh với chi phí của một chuyến tàu."
Gợi ý: gộp các slide ảnh liên tiếp (mo7.86-89 thành một đoạn về "lấy mẫu truyền thống từ tàu"; mo7.93-96 thành một đoạn về float; mo7.99-100 thành một đoạn về glider). Mỗi slide chỉ giữ lại ý giảng nối vào mạch (ví dụ "mỗi lần thả tàu cho một điểm, trong khi float cho cả một cột nước"). Đây cũng là danh sách ứng viên cho việc bỏ "bài độn" mà ban biên tập đã nhắc.

### 14. [VI] Câu quá dài và kiểu dịch máy (277 câu >30 từ, 115 câu >40 từ)
Ví dụ gốc (mo1.10, 129 từ trong một câu): "Năm lý do: I O P điều khiển sự truyền ánh sáng trong nước (sản xuất sơ cấp, tầm nhìn, tác động của tia ultraviolet, quan hệ con mồi và kẻ săn mồi, di cư thẳng đứng); chúng làm đổi tốc độ nóng lên của cột nước, ...; chúng là chỉ thị đại diện ...; chúng đo được ...; và chúng lấy lại được từ vũ trụ, ..."
Viết lại: "Có năm lý do để ta quan tâm đến I O P. Thứ nhất, I O P quyết định ánh sáng đi trong nước ra sao, nên chúng chi phối sản xuất sơ cấp, tầm nhìn, tác động của tia tử ngoại, quan hệ con mồi và kẻ săn mồi, và sự di cư thẳng đứng của động vật phù du. Thứ hai, chúng làm nước nóng lên nhanh hay chậm, nên ảnh hưởng đến độ sâu lớp xáo trộn. Thứ ba, chúng là chỉ thị gián tiếp cho chlorophyll, C D O M, P O C, kích thước hạt và cả loài thực vật phù du. Thứ tư, ta đo được chúng liên tục, ở tần suất cao. Thứ năm, ta lấy lại được chúng từ vệ tinh, với phạm vi toàn cầu và chuỗi thời gian dài."
Ví dụ khác (rs3.22, câu đầu tiên 63 từ): "Phản xạ của aerosol khi đó được ước lượng ở hai bước sóng cận hồng ngoại, cho biết loại và lượng aerosol từ các bảng tra của tính toán truyền bức xạ, rồi ngoại suy sang vùng khả kiến để trừ đi."
Viết lại: "Từ hai băng cận hồng ngoại, ta ước lượng được aerosol. Đối chiếu với bảng tra của mô hình truyền bức xạ, ta biết loại và lượng aerosol, rồi ngoại suy sang vùng khả kiến và trừ nó đi."
Mẫu dịch máy thường gặp: dùng "được" và "bị" (163 và 53 lần), lặp "của" (483 lần; nhiều câu có 3-4 "của"), "việc + động từ", mệnh đề quan hệ "mà", "nơi". Ưu tiên câu chủ động và câu ngắn 10-20 từ, tách ý bằng dấu chấm thay vì dấu chấm phẩy.

### 15. [VI] Từ "trên" vừa là phép chia vừa là giới từ
"tỉ số độ rọi hướng lên trên hướng xuống" (lt1.12) nghe như "hướng lên, ở trên hướng xuống". Tương tự "b B P trên b P", "POC trên chlorophyll", (mo5.63: "N trên V là số hạt trên mét khối", trong đó "trên" mang hai nghĩa trong cùng một câu), "tán xạ ngược trên hấp thụ".
Viết lại: "tỉ số giữa độ rọi hướng lên và độ rọi hướng xuống"; "tỉ số giữa tán xạ ngược của hạt và tán xạ toàn phần của hạt"; "tỉ số POC chia chlorophyll". Quy tắc: "trên" chỉ dùng cho đơn vị ("mét trên giây") và nói "chia" trong câu có hai đại lượng.

### 16. [VI] Đổi ngôi xưng không nhất quán
"ta" 24 lần (20 slide), "chúng tôi" 5 lần, "bạn" 5 lần, "chúng ta" 1 lần, và mệnh lệnh "Hãy" 8 lần ("Hãy giải thích cosin", "Hãy vẽ ba sơ đồ nhỏ", "Hãy chờ một câu hỏi số"). Người nghe bị chuyển đột ngột giữa "chúng tôi đọc", "ta hiểu", "bạn thấy", "hãy vẽ". Chọn một ngôi: "chúng ta" (giảng viên cùng người học) hoặc "bạn". Đề xuất: "chúng ta" mặc định, "bạn" chỉ khi gọi người học hành động ("bạn hãy thử"), bỏ hẳn "chúng tôi".

### 17. [VI] Thiếu đoạn nối mạch "thành phần → IOP → trường ánh sáng → tín hiệu"
Mạch chính chỉ được nói tường minh ở mo1.8, mo1.19, lt1.11, lt2.20, bo1.4. Các slide mo2-mo6 (nước tinh khiết, hấp thụ, tán xạ, quan hệ IOP-thành phần) gần như không có câu mở nối với slide trước và không có câu kết nối với slide sau; mỗi đoạn mở bằng "Slide N. Tiêu đề." rồi vào ngay tả hình. Ví dụ mo4.47 → mo4.48 → mo4.49: hình mô phỏng tán xạ, đo thực nghiệm, rồi công thức luật lũy thừa, mà không câu nào nói "ta đã thấy hạt lớn làm tán xạ về phía trước, bây giờ xem số liệu đo đúng như vậy không".
Đề xuất: mỗi slide mở bằng một câu nối ("Sau nước tinh khiết, ta chuyển sang hấp thụ của thực vật phù du"), và mỗi bài có một đoạn mở (lộ trình) và một đoạn tổng kết 2-3 câu nhắc lại mạch. Bản `units.json` hiện chỉ gồm slide; `LECTURE.intro` (kèm "Kế hoạch dạy: ... trong 25 phút") không có trong podcast, nên cần viết riêng một đoạn mở cho người nghe.
Một điểm tốt nên giữ: lt2.20 ("Vệ tinh cho hệ số phản xạ; mọi thứ khác phải lấy bằng phép nghịch") và bo1.4 ("Ba, thực ra hai, họ thuật toán") là các câu nói đúng giọng giảng.

### 18. [PC] Viết tắt và tên riêng được phiên âm theo cách chưa chắc đúng cho giọng Linh
- `ABBR` ánh xạ sang từ tiếng Anh dù văn bản là tiếng Việt: "UV" đọc "ultraviolet" (7 lần, 5 slide), "NIR" đọc "near infrared", "SWIR" đọc "short wave infrared" (bo2.18), "TOA" đọc "top of atmosphere", "MNDWI" đọc "modified N D W I", "OC4" đọc "O C four" (8 lần, bo1.5, bo1.11-13). Một đoạn có "cận hồng ngoại" rồi "near infrared" (bo2.18).
- Phiên âm chữ thường theo kiểu tiếng Anh: "sea wifs", "modis", "meris", "viers" (VIIRS), "polder", "smos", "enso", "flip", "cool", "nasa", "sea bass". Với giọng Việt, "sea bass" có thể thành tiếng "xi bát" hoặc bị hiểu là cá; "viers" có thể đọc hỏng. Chưa có trong `ABBR`: "BRDF", "IFOV" (rs2.18, rs4.36), "NOMAD", "GRACE", "PHYSAT", "QAA", "SOLO", "TOMS", "HOTS", "BOFS". Cần nghe thử và chọn một trong hai hướng (đánh vần từng chữ, hoặc viết lại bằng âm tiết tiếng Việt).
- "Case 1/Case 2": 33 lần (7 slide), "Case" có thể được đọc sai. Gợi ý: nói "nước loại một (Case 1)" lần đầu, sau đó "Case một, Case hai".
- "cs.": 43 lần (31 slide). Văn bản có "và cs." nên giọng đọc sẽ đọc "cờ ét" hoặc dừng; thêm nữa `chunking.py` cắt câu sau dấu chấm của "cs." nên sinh ra một khoảng lặng giữa câu ("Babin và cs." / "(2003): sự phụ thuộc phổ..."). Đổi thành "và cộng sự" trong bản đọc (chỉ 8 chỗ đang dùng dạng đầy đủ).
- Tên riêng tiếng Anh xen vào (tên tác giả, tên vùng biển/sông/vịnh, tên loài Latin) rất nhiều ở mo2-mo8. Giữ tối đa một hai tên tiêu biểu cho mỗi slide.

### 19. [VI] Đoạn nói ít hoặc không có "vì sao" và "so với cái gì"
Trong 212 slide chỉ 31 slide có phần "vì sao" (dù là nhãn sai). Nhiều slide hình ảnh hoặc dữ liệu (mo4.50, mo4.52, mo5.67, mo5.69, mo6.72-73, mo8.112) chỉ nêu đọc số liệu từ đồ thị và một "Thông điệp". Thiếu: so sánh với khái niệm lý thuyết ở slide trước, và hệ quả đối với viễn thám. Ví dụ mo4.52 ("Luật lũy thừa tốt đến đâu?"): nói đúng các con số nhưng không nói "vì sao điều đó cho phép ta dùng luật lũy thừa trong thuật toán ở bài sau".
Viết lại mo4.52: "Câu hỏi là: luật lũy thừa b P tỉ lệ λ mũ n có đủ tốt để dùng trong mô hình không? Snyder và cộng sự so các phổ đo được với đường khớp. Với b P, sai lệch tương đối phần lớn nằm trong cộng trừ 10 phần trăm; với b B P, gần bằng không, chỉ vài điểm ngoại lệ đến 0,6. Vậy ở bậc một, luật lũy thừa là một mô tả chấp nhận được, và đó là lý do các thuật toán ở bài sau có thể dùng nó."

### 20. [PC] Thiếu dấu ngắt, tiêu đề kết thúc bằng "?" và vài chi tiết nhịp đọc
- Tiêu đề kết thúc dấu hỏi tạo "?." (mo1.7, mo1.10, mo1.15, mo4.52, lt1.6, bo1.12): "Slide 52. Luật lũy thừa tốt đến đâu?." vì mã `rstrip('.')` không biết dấu hỏi.
- `= ` còn sót trong tiêu đề (mo5.63: "I O P = tổng của (N trên V) Q S"): `speech()` chỉ đổi "=" thành "bằng" trong khối công thức ngắn.
- Tiêu đề lặp lại ở câu đầu: mo1.1 "Slide tiêu đề: Marine Optics. Slide tiêu đề của bài ...", mo7.102 "Tiêu đề: giúp lấy mẫu những vùng có nhiều mây", mo1.14 và mo1.16. "Tiêu đề ..." làm mở đầu 17 lần (17 slide).
- Số thập phân chấm: 0.09, 4.32, 6.5, 2.2, 0.95, 0.051, 6.92, 0.30, 0.15, 5.38, 0.90 (20 lần, 9 slide) trong khi các số khác dùng dấu phẩy. Giọng Việt có thể đọc "0.09" như ngày, hoặc bỏ dấu. Cũng các mũ đứng sau biến kiểu "x 0.90" dễ bị hiểu là phép nhân (mo5.66 "y bằng 5.38 x 0.90" nghĩa là y = 5,38 x^0,90).
- Đặt dấu "+" trước số: "+1,3", "+1", "+0,2" (mo4.48, mo4.51, mo4.52, mo5.69) không chuyển; nên "cộng 1,3" hoặc "dương 1,3".
- Ngày tháng dạng "25 đến 29 tháng 11" (mo6.81) đọc được nhưng dễ nhầm với khoảng số; "2025 đến 06 đến 17" (mo8.115) hỏng.

## 5. Danh sách slide nên viết lại trước

Xếp theo mức khẩn (điểm tổng hợp từ ký hiệu rơi, mật độ số liệu, câu meta, độ dài, cộng cân nhắc tầm quan trọng trong mạch khóa học).

### 5.1 Ưu tiên cao nhất (viết lại hoàn toàn, có `say=`)
1. mo5.68 (280 từ, 18 ký hiệu rơi, 30 con số; tách làm hai đoạn hoặc hai slide đọc)
2. mo6.84 (237 từ; danh sách năm ô và vùng)
3. mo6.75 (214 từ, 18 ký hiệu, 3 câu meta)
4. mo6.76 (227 từ; danh sách vùng, ngày)
5. mo3.41 (212 từ, 20 ký hiệu: a D S, a Y S, S′, propto)
6. mo5.71 (227 từ, 14 ký hiệu)
7. mo4.57 (232 từ)
8. mo3.45 (226 từ, 26 con số)
9. mo2.22 (190 từ, 11 ký hiệu, kết thúc không có dấu chấm)
10. mo5.66 (200 từ)
11. mo6.77 (203 từ)
12. mo6.80 (236 từ, lỗi đơn vị "micrômét ol", "s⁻¹")
13. mo4.48 (185 từ, 23 con số, "+1,3")
14. mo5.62 (174 từ: chi, circ, nhiều câu dính)
15. mo6.79 (179 từ)
16. mo3.42 (183 từ; danh sách số mẫu)
17. mo2.20 (184 từ; "delta bằng 0.09", "propto", "Hãy chờ một câu hỏi số")
18. mo4.51, mo5.65, mo8.109, mo2.23, mo4.53

### 5.2 Ưu tiên cao vì nền tảng khái niệm (cần viết lại chính xác và rõ, dù độ dài ổn)
mo1.5 (phương trình truyền bức xạ bản MO), mo1.17 và mo1.18 (định nghĩa a, VSF, b, bB), mo1.19, mo3.33 (Q a và hiệu ứng gói), mo4.49 (luật lũy thừa của tán xạ hạt, "lambda n"), mo5.59 (Beer-Lambert), mo5.63 (phương trình chủ phần II), mo5.64 (xem mục 10), rs1.3 (các đại lượng bức xạ và "độ phát xạ"), rs1.4 (BRDF "hai chiều"), rs1.5 (RTE), rs1.7, rs4.35 (định luật Malus), lt1.7 (hệ số phản xạ tỉ lệ bb/a), lt1.14 (K d), lt2.16 (hệ số phản xạ, rho hai nghĩa), lt2.18-19, bo1.7, bo1.11, bo2.18.

### 5.3 Gộp hoặc rút gọn (slide ảnh, chỉ giữ một câu ý giảng)
mo3.39, mo3.40, mo3.43, mo7.86, mo7.87, mo7.88, mo7.89, mo7.90, mo7.91, mo7.93, mo7.95, mo7.96, mo7.99, mo7.100, mo8.113, mo8.114, mo8.116, mo8.119, lt1.4, lt1.8, bo1.9, bo2.16. (Phần lớn trùng danh sách 25-30 bài "độn" mo7/mo8 mà ban biên tập đã nhắc: có thể cân nhắc bỏ hẳn phần podcast của những slide này và giữ chúng ở dạng hình.)

### 5.4 Chỉ sửa bộ chuyển đổi (không cần viết lại)
rs1.1 (GHz, "micromet"), rs4.45-47 (Topex trên Poseidon, 200 m), mo2.21 ("g kg⁻¹"), mo7.92 (URL), mo8.108, mo8.113, mo8.115, mo8.116, mo8.117, mo1.13 ("CO₂"), mo6.81-82, bo2.17 (mã cờ).

## 6. Thống kê mẫu câu "AI hóa"

Số liệu trên 212 đoạn (bản b). "Slide" là số slide có ít nhất một lần.

| Mẫu | Lần xuất hiện | Slide | Ghi chú |
|---|---|---|---|
| Mở đầu "Slide N. Tiêu đề." | 212 | 212 | 100%; thêm tiêu đề ở câu đầu lần nữa ở 17 slide ("Tiêu đề nói/hỏi/là ...") |
| "Thông điệp:" | 40 | 40 | 38 trong mo (mo1-mo8), 1 trong lt1, 1 trong bo2; thường đứng cuối đoạn; 36 lần mở đầu một câu (sau câu đầu tiên) |
| "Giá trị." (nhãn dịch sai) | 31 | 31 | mỗi lần là một câu cụt rồi "Nó/Đây là/Trang này ..." (10 lần "Giá trị. Nó ...") |
| "(công thức được hiển thị trên slide)" | 34 | 34 | một câu đệm dùng cho mọi công thức |
| "Các giá trị đọc từ đồ thị/thang màu/..." | 27 | 27 | câu cuối mặc định của slide dữ liệu |
| "Lưu ý / Lưu ý khi đọc / Cảnh báo / Cách đọc" | 16 | 16 | "Lưu ý cho file", "Lưu ý khi đọc" |
| "file" (nói về tệp slide) | 14 | 13 | "Sửa cho file", "Quan trọng cho file" |
| "Slide + động từ" làm chủ ngữ ("Slide nói/cho/ghi/dẫn/liệt kê ...") | 32 | 30 | 24 lần viết hoa (đầu câu) |
| "Hình/Ảnh/Đồ thị/Bản đồ ... cho thấy" | 14 | 13 | cộng "cho thấy" tổng 45 lần/42 slide |
| "Tiêu đề ..." mở câu | 17 | 17 | |
| "Đây là ..." | 8 | 8 | |
| "Hãy ..." | 8 | 8 | mệnh lệnh với lớp |
| "ta/chúng tôi đọc, hiểu, không dùng, giữ" | 16 | 15 | "ví dụ này của chúng tôi, không có trên slide" |
| "mang tính minh họa" | 6 | 6 | |
| "Trái:/Phải:/Trên:/Dưới:" dạng nhãn | 22 | 11 | danh sách ô đọc tuần tự |
| "Một ảnh/một hình ..." | 11 | 11 | |
| "cộng trừ" | 11 | 5 | |
| "cho" làm động từ "cho ..." ("Đồ thị cho ..., cho thấy ...") | 262 | 136 | dấu hiệu dịch từ "gives/shows" |
| "của" | 483 | 184 | 0,4 lần/câu; chuỗi "của ... của ..." |
| "được" / "bị" | 163 / 53 | 107 / 39 | bị động dịch từ tiếng Anh |

Ghi chú:
- Câu bắt đầu thường gặp nhất (sau câu đầu): "Thông điệp:" 36, "Giá trị." 29, "Các giá [trị]" 23, "(công thức ...)" 17, "Tiêu đề" 12, "Đồ thị" 12, "Hấp thụ" 12, "Hệ số" 11. Trong 1100 câu đứng sau câu mở đầu, 5 mẫu đầu đã chiếm 117 câu (10,6%).
- Mẫu danh sách ba ý: "Một, ... Hai, ... Ba" (mo1.3), "Bốn thông điệp" (rs4.50), "Ba nhận định" (rs4.40, lt1.5), "Bốn điểm" (mo4.46), "Bảy mục" (mo7.101), "Năm lý do" (mo1.10). Các danh sách này đều đúng về nội dung nhưng bị nói thành một câu duy nhất có dấu chấm phẩy; nên đánh số bằng lời và tách câu.
- Từ đệm thiếu: người Việt giảng thường có "nhìn vào đây", "để ý", "thử hỏi", "tức là"; bản hiện nay dùng rất ít ("tức" 8 lần, "nghĩa là" 10 lần), nên nghe khô. Không cần chèn từ đệm vô nghĩa; chỉ cần nối ý bằng "vì vậy", "nhưng", "còn ... thì".

## 7. Lỗi khi đọc thành tiếng: dạng lỗi, slide, cách sửa

| Dạng lỗi | Slide | Cách sửa |
|---|---|---|
| Chữ cái rời ghép thành ký hiệu ("Q A", "b B P", "a D S", "a C D O M", "Z E U", "F N") | mo1.18, mo3.33, mo3.41, mo3.44, mo4.48, mo4.51-53, mo4.56-57, mo5.62-71, mo6.72-84 (khoảng 35 slide) | Trong kịch bản viết tên bằng lời ở lần đầu và `say=` ở các lần sau; trong `speech.py` thêm từ điển `SYM_VI = {'a_w': 'hấp thụ của nước', 'b_bp': 'tán xạ ngược của hạt', 'a_phi': 'hấp thụ của thực vật phù du', 'a_nap': 'hấp thụ của hạt phi tảo', 'a_cdom': 'hấp thụ của C D O M', ...}` |
| Công thức bị bỏ, câu đệm "(công thức được hiển thị trên slide)" làm gãy câu; không có dấu chấm | 34 slide (mục 4.2) | Câu đọc riêng cho mỗi công thức; thay câu đệm bằng "như công thức trên slide" khi thật sự cần; thêm dấu chấm sau khối thay thế |
| Chỉ chèn câu đệm lần đầu, các lần sau im lặng | mo4.51, mo5.68, mo6.84, bo1.11 | Bỏ `seen[0] == 1`, hoặc dùng `say=` |
| Chữ LaTeX rơi: propto, circ, ell, ( theta, phi ), phi i, chi | mo1.5, mo1.17, mo2.20, mo2.22, mo2.23, mo3.41, mo5.59, mo5.62 | Mở rộng bảng trong `latex_words`: `\propto` → "tỉ lệ với", `\circ` → "độ", `\ell` → "ℓ" hoặc "l", `\lambda^{n}` → "lambda mũ n"; mũ thập phân (`\^\{-?\d+\.\d+\}`) hiện không khớp nên sinh "lambda -4.32" |
| Chỉ số dưới/trên và dấu nháy còn sót: ₀ ₁ ₂ ′ ⁻¹ | mo1.5, mo1.13, mo2.21, mo2.23, mo3.29, mo3.41, mo5.59, mo5.68, mo6.80, mo7.104 | Thêm bảng `SUB = {'₀': '0', '₁': '1', '₂': '2', '′': ' phẩy'}`; dọn `⁻¹` trước khi thay đơn vị |
| Sai đơn vị: "c mét trên giây", "k gam", "micrômét ol", "micro M" | mo8.108-109, mo6.81, mo6.80, mo6.75-76, mo5.68 | Đặt mẫu dài trước mẫu ngắn trong `UNIT_VI`; thêm `(r'µmol\s*m⁻²\s*s⁻¹', 'micrômol trên mét vuông trên giây')`, `(r'\bcm\s*s⁻¹'...)` trước `m s⁻¹`, `(r'\bkg\s*m⁻³', 'ki-lô-gam trên mét khối')`, `(r'µM', 'micromol trên lít')` |
| Đơn vị trần sau số không chuyển ("150 m", "5,3 GHz", "200 K", "250 dpi") | 19 slide (mục 4.5) | `re.sub(r'(?<=\d)\s*m\b(?!\w)', ' mét', ...)`, tương tự cho GHz, K, kg, g, ml, s, dpi |
| "/" thành "trên" ở tên riêng, URL, ngày | rs4.45-47, mo4.48, mo4.51, mo6.76, mo7.92, mo8.116, mo8.117 | Chỉ đổi khi hai bên là đơn vị; xử lý riêng URL và ngày |
| "độS", "độW", "độN" | mo6.82, mo8.113 | Sửa thành "độ Nam/Tây/Bắc" trong kịch bản |
| Số thập phân chấm ("0.09", "4.32", "5.38 x 0.90") | mo2.20, mo2.22, mo2.23, mo2.24, mo3.41, mo5.65, mo5.66, mo5.68 | Chuẩn hóa sang dấu phẩy trong kịch bản; đọc mũ bằng lời ("x mũ 0,90") |
| Dấu "+" trước số | mo4.48, mo4.51, mo4.52, mo5.69 | "cộng 1,3" hoặc "dương 1,3" |
| Từ tiếng Anh do `ABBR` ghép vào: ultraviolet, near infrared, short wave infrared, modified, four, three | mo1.10, mo2.25-27, mo3.38, bo1.5, bo1.11-13, bo2.18 | `ABBR` theo ngôn ngữ (`ABBR_VI`: UV → "tử ngoại", NIR → "cận hồng ngoại", SWIR → "hồng ngoại sóng ngắn", OC4 → "O C bốn") |
| Viết tắt viết thường theo phiên âm tiếng Anh: sea wifs, modis, meris, viers, polder, flip, nasa, sea bass, cool, enso, smos | rs3.20, rs4.34, mo1.1, mo1.4, mo7.91, mo7.92, bo2.15, bo2.17 ... | Nghe thử; nếu sai, đánh vần hoặc thay bằng phiên âm Việt |
| Viết tắt chưa có trong `ABBR`: BRDF, IFOV, NOMAD, GRACE, PHYSAT, QAA, SOLO, TOMS, HOTS | rs1.4, rs2.18, rs3.25, rs4.48, rs3.31, bo1.7, mo8.105 | Thêm vào `ABBR` |
| "và cs." đọc sai và bị `chunking.py` cắt câu | 31 slide | Đổi thành "và cộng sự"; hoặc trong `split_chunks` không ngắt sau `cs.` |
| Tiêu đề kết thúc dấu hỏi thành "?." | mo1.7, mo1.10, mo1.15, mo4.52, lt1.6, bo1.12 | `rstrip('.?!')` rồi thêm dấu đúng |
| "=" còn sót trong tiêu đề | mo5.63 | Gọi `relation_words` cho tiêu đề |
| Danh sách tên tiếng Anh/Latin dài | mo3.29, mo4.54-56, mo5.66, mo6.77, mo8.110, bo2.17 | Cắt trong kịch bản |
| URL | mo7.92, mo8.116 | Bỏ, nói "địa chỉ trên slide" |
| Câu >40 từ | 115 câu (ví dụ mo1.10 129 từ, mo7.101 158 từ, mo5.68 109 từ) | Tách câu; giới hạn 30 từ; `split_chunks(text, limit=330)` chỉ cắt ở `[.!?;]` nên một câu không dấu chấm dài hơn 330 ký tự vẫn nguyên khối |
| Số "36 000", "1305", "2898" | rs2.11, mo3.42, rs1.7 | Nghe thử; đọc "ba mươi sáu nghìn" và "hai nghìn tám trăm chín mươi tám" cần kiểm |

Gợi ý kiểm thử nhanh: dựng một đoạn thử 10 câu gồm "0,005", "0.09", "150 m", "5,3 GHz", "I O P", "sea wifs", "Case 1", "cos bình phương", "beta w", "b B P" và nghe bằng Linh trước khi sửa bất cứ gì.

## 8. Đối chiếu EN và VI

- Số liệu: không có chênh lệch nào giữa EN và VI (các số chỉ lệch ở tên tháng, ví dụ "6" trong VI so với "June" trong EN). Độ dài VI dài hơn EN trung bình 17% (1,17 lần); lớn nhất rs3.23 (1,49 lần) và nhỏ nhất mo7.96 (0,97).
- Lệch nghĩa hoặc dịch sai: xem mục 9 (10 chỗ); cộng "Giá trị." (31 chỗ) cho "Why it matters".
- Lệch giữa EN và VI có chủ ý: EN "Reading note" → VI "Lưu ý khi đọc"; EN "Message for the student: ..." (rs1.4) → VI "Điều cần nhớ: ..." (tự nhiên hơn); EN "Teach the reading ..." (rs3.29) → VI "Dạy cách đọc ..." (vẫn là câu dạy giảng viên).
- Lỗi chung của cả hai ngôn ngữ (không phải lỗi dịch): rs4.34 "from up to 14 viewing directions" → VI "từ tới 14 hướng nhìn"; rs4.45 "Topex per Poseidon" → VI "Topex trên Poseidon"; cả hai bản đều sót.
- Nhiều chỗ VI giữ nguyên cấu trúc EN ("cho thấy" 45 lần, "được tìm từ"). Ngược lại có câu dịch tốt nên giữ, ví dụ rs2.18 "thu ít năng lượng hơn nên làm giảm độ phân giải bức xạ".

## 9. Bảng thuật ngữ thống nhất đề xuất (EN - VI)

| EN | Đề xuất VI | Tránh / ghi chú |
|---|---|---|
| absorption | hấp thụ | "hấp thu" |
| scattering | tán xạ | |
| backscattering | tán xạ ngược | |
| attenuation (beam attenuation coefficient c) | suy giảm; hệ số suy giảm chùm | "tắt dần" (chỉ dùng cho "tắt" trong "UVB tắt trong 20 m"); giữ "suy giảm" cho c, K |
| diffuse attenuation coefficient K_d | hệ số suy giảm khuếch tán K d | trong lt1.14 đang là "sự suy giảm khuếch tán", thiếu "hệ số" |
| radiance | độ chói | |
| irradiance (downwelling, upwelling, scalar, plane) | độ rọi (hướng xuống, hướng lên, vô hướng, phẳng) | |
| radiant exitance / emittance | độ xuất xạ (định nghĩa một lần, đơn vị W/m²) | không dùng "độ phát xạ" (dễ lẫn emissivity = hệ số phát xạ) |
| emissivity | hệ số phát xạ | |
| remote-sensing reflectance R_rs | hệ số phản xạ viễn thám | |
| irradiance reflectance | hệ số phản xạ độ rọi | |
| water-leaving radiance | độ chói rời mặt nước | |
| bidirectional reflectance distribution function (BRDF) | hàm phân bố phản xạ hai hướng | không "hai chiều" |
| inherent optical properties (IOP) | tính chất quang học nội tại (IOP) | đọc "I O P" và luôn kèm tên ở lần đầu mỗi bài |
| apparent optical properties (AOP) | tính chất quang học biểu kiến (AOP) | |
| volume scattering function (VSF) | hàm tán xạ thể tích (VSF) | |
| scattering phase function | hàm pha tán xạ | |
| package effect / flattening effect | hiệu ứng gói (nói "hiệu ứng đóng gói" khi cần rõ) | bỏ "hiệu ứng rời rạc" hoặc ghi một lần "còn gọi là" |
| detritus | mảnh vụn hữu cơ (detritus) | không "chất vụn" |
| non-algal particles (NAP) | hạt phi tảo (NAP) | chọn một trong hai cách nói |
| colored dissolved organic matter (CDOM) | chất hữu cơ hòa tan có màu (CDOM) | "chất vàng" chỉ khi nhắc đồng nghĩa |
| particulate organic carbon (POC) | carbon hữu cơ dạng hạt (POC) | |
| phytoplankton | thực vật phù du | |
| chlorophyll-a | chlorophyll a | |
| retrieval / to retrieve | suy ra, ước lượng, khôi phục | không "tìm" |
| inversion; inverse/forward model | phép nghịch; mô hình nghịch/thuận | |
| semi-analytical / empirical algorithm | thuật toán bán giải tích / kinh nghiệm | |
| band ratio | tỉ số băng | |
| matchup | cặp đối chiếu (matchup) | giữ "matchup" có định nghĩa lần đầu |
| Case 1/Case 2 waters | nước Case 1 / Case 2 | giữ nguyên tên riêng; đọc "Case một/Case hai" |
| float / profiling float | phao thăm dò (float) | chọn một: "float" hoặc "phao hồ sơ"; không "phao float" |
| glider | tàu lượn dưới nước (glider) | giữ "glider" sau lần đầu |
| drifter | phao trôi | |
| front (oceanographic) | front (mặt front, dải front) | giữ, vì đã quen |
| mixed layer | lớp xáo trộn | |
| upwelling | vùng nước trồi | |
| aerosol | aerosol | chấp nhận, định nghĩa một lần "hạt lơ lửng trong khí quyển" |
| near infrared / SWIR / thermal infrared | cận hồng ngoại / hồng ngoại sóng ngắn / hồng ngoại nhiệt | không chèn tiếng Anh |
| ultraviolet | tử ngoại (hoặc cực tím) | một dạng duy nhất |
| visible | khả kiến | "nhìn thấy" chỉ trong câu thường |
| micro-/nano-metre | micrômét, nanômét | thống nhất dấu |
| slide reference | "ở slide N của bài này / của bài X" | luôn nói bài |

## 10. Mười quy tắc văn phong để viết lại

1. Một đoạn, một đối tượng: nói cho người học, không nói với giảng viên và không nói về "file". Chuyển mọi chú thích chỉnh sửa và đọc hình sang trường `notes`.
2. Bắt đầu bằng ý, không bằng hình: câu đầu nối với slide trước và nêu câu hỏi của slide; câu hai mới chỉ vào hình.
3. Mỗi slide chỉ một thông điệp chính; có thể thêm tối đa hai ý phụ. Thông điệp nói như một câu thường ("Điều cần nhớ là ..."), không nhãn "Thông điệp:" hay "Giá trị.".
4. Câu ngắn, chủ động, 10-25 từ; không quá 30 từ. Ngắt ý bằng dấu chấm thay vì dấu chấm phẩy; một danh sách hơn ba mục thì tách thành hai đoạn.
5. Ký hiệu: giới thiệu bằng tên trước, ký hiệu sau, đúng một lần; về sau chỉ gọi bằng tên. Không đọc chỉ số dưới và chữ cái rời; không "b B P", "Q A".
6. Công thức: mỗi công thức một câu đọc bằng lời ("Φ bằng Φ không nhân e mũ trừ c ℓ"), hoặc tóm ý ("tỉ lệ thuận với ..., tỉ lệ nghịch với ...") đặt trước rồi mới "công thức nằm trên slide". Không dùng một câu đệm cho mọi công thức.
7. Số liệu: tối đa 3-4 con số mỗi slide trong lời nói; thay số rời bằng so sánh ("gấp khoảng ba lần", "thấp hơn một bậc độ lớn"); số đọc bằng dấu phẩy; đơn vị viết đầy đủ bằng tiếng Việt.
8. Thuật ngữ theo bảng mục 9, không xen từ tiếng Anh khi đã có từ Việt đã dùng trong khóa học; tiếng Anh chỉ giữ cho tên riêng, tên chương trình, và thuật ngữ chưa có từ Việt quen thuộc, kèm giải thích ở lần đầu.
9. Ngôi xưng thống nhất ("chúng ta"; "bạn" khi kêu gọi hành động); không "chúng tôi", không "Hãy" kiểu ra lệnh với lớp; dùng "Thử nhìn vào ..." thay "Hãy chỉ vào ...".
10. Nối mạch khóa học bằng câu mở và câu kết: cuối mỗi cụm slide có một câu "vì vậy" nối đến cụm sau (thành phần → IOP → trường ánh sáng → tín hiệu); nêu rõ "bài này" hay "bài viễn thám" khi tham chiếu slide.

## 11. Hành động đề xuất, theo thứ tự

1. Sửa `speech.py` (mục 7), chạy lại `make_units.py`, đếm lại các mẫu trong mục 6 để kiểm chứng (mục tiêu: 0 ký hiệu rơi, 0 "c mét", 0 "trên trên", 0 "cs.", 0 "?.").
2. Đổi `WHY['vi']` và bỏ câu meta khỏi bản đọc (mục 4.1, 4.8).
3. Thêm trường `say=` và viết lại các slide mục 5.1-5.2 (khoảng 40 slide); ước tính khoảng 6-8 giờ viết và nghe lại.
4. Chốt bảng thuật ngữ (mục 9), rồi tìm-thay có kiểm soát trong `w_*.py`.
5. Kiểm lại 8 chỗ vật lý nêu ở vấn đề 10 với slide gốc trước khi sửa.
6. Nghe thử 10-15 đoạn mẫu (một đoạn cho mỗi dạng lỗi ở mục 7) trước khi dựng lại 212 đoạn âm thanh.
