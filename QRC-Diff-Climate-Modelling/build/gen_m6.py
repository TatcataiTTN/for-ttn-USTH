# -*- coding: utf-8 -*-
import sys,os
sys.path.insert(0,os.path.dirname(__file__))
from hx import *
from qcore import Bank, audit, balance_length
from sitelib import module_page

B=Bank('m6',seed=6)
SRC='06_Literature_Review_Mo_Rong/Bang_Danh_Gia_Q1_Q2.md (16 bài xét, 13 tải thành công) + 07_Giao_Trinh_Nen_Tang/ (Hartmann, Ding 1994, Hayhoe 2021, slide Page 2022)'

B.add('Trong literature review mở rộng, nhóm "ENSO/PDO/Victoria Mode/EASM Teleconnection" tải thành công bao nhiêu bài, và bài nào được đánh giá "quan trọng nhất" vì dùng đúng kiến trúc reservoir computing?',
    '4 bài tải thành công trong nhóm; quan trọng nhất là Zhang, Meng, Qiu et al. (2026) "Enhancing predictability limits of ENSO with physics-guided Deep Echo State Networks" (npj Climate and Atmospheric Science)',
    ['6 bài tải thành công; quan trọng nhất là Fan, Yang & Fu (2024, GRL)','4 bài tải thành công; quan trọng nhất là Ji et al. (2024) về Victoria Mode','2 bài tải thành công; không có bài nào liên quan reservoir computing'],
    'Bảng đánh giá liệt kê 4 bài (Ji 2024, Xiao&Ren 2022, Zhang 2026 đã tải; Fan 2024 và Wang 2024 không tải được) — Zhang et al. (2026) được đánh dấu "quan trọng" vì dùng CHÍNH kiến trúc Deep Echo State Network cho bài toán ENSO/Niño-3.4, là baseline cổ điển trực tiếp để so sánh với QRC.',level=1,topic='Nhom-ENSO')
B.add('Tại sao nhóm "CORDEX/CMIP6 Regional Downscaling Đông Nam Á" KHÔNG có bài mới nào được thêm vào ngoài bài #2 gốc?',
    'Vì search chỉ trả về đúng bài #2 (Nguyen et al. 2026, GMD) và bản preprint EGUsphere của chính nó — không nhồi thêm bài yếu/không liên quan cho đủ số lượng',
    ['Vì nhóm này không được search, bị bỏ sót hoàn toàn','Vì mọi bài tìm được đều bị chặn tải, dù có liên quan','Vì chủ đề CORDEX-SEA không còn ai nghiên cứu sau bài #2'],
    'Bảng đánh giá ghi rõ đây là "khoảng trống thật của search, không phải do bỏ sót" — nguyên tắc chất lượng hơn số lượng được tuân thủ: không nhồi bài không liên quan chỉ để có số lượng.',level=2,topic='Nhom-CORDEX')
B.add('Bài nào trong nhóm "Generative/Diffusion/Flow Matching cho khí hậu" được đánh giá "quan trọng nhất nhóm" vì thêm ràng buộc vật lý?',
    'Debeire, Paçal, Gentine, Medrano-Navarro, Thuerey & Eyring (2026), "Physics-Constrained Adaptive Flow Matching for Climate Downscaling" (PC-AFM), arXiv:2604.03459',
    ['Watt & Mansfield (2024), "Generative Diffusion-Based Downscaling for Climate"','Shidqi et al. (2023), KAIST, conditional diffusion model','Wetherell (2026), "Flow Matching for Convective-Scale Precipitation Downscaling"'],
    'Bảng đánh giá đánh dấu PC-AFM "quan trọng nhất nhóm" vì thêm ràng buộc bảo toàn vật lý (conservation constraints) vào flow matching — hướng thiết kế rất gần với đề xuất "Drifting có ràng buộc vật lý" cho downscaling khí hậu mà dự án đang nhắm tới.',level=2,topic='Nhom-Generative')
B.add('Vì sao quartile trong bảng đánh giá literature review mở rộng được ghi là "chưa verify trực tiếp qua Scimago"?',
    'Vì phiên làm việc đó không fetch trực tiếp Scimago, ưu tiên thời gian cho việc xác minh DOI qua Crossref và tải file — quartile chỉ dựa trên uy tín tạp chí đã biết rộng rãi',
    ['Vì Scimago không tồn tại, không có trang web nào như vậy','Vì mọi tạp chí trong bảng đều không có quartile chính thức','Vì quartile chỉ áp dụng được cho sách, không áp dụng tạp chí'],
    'Bảng đánh giá tự ghi rõ: "không fetch được Scimago trực tiếp trong phiên này (không thử, ưu tiên thời gian cho verify DOI + tải file)" — đây là một flag minh bạch, không phải lỗi che giấu; quartile ghi trong bảng cần verify lại trước khi trích dẫn chính thức.',level=2,topic='Flag-minh-bach')
B.add('Tổng kết số liệu literature review mở rộng: bao nhiêu bài đã xét kỹ, bao nhiêu tải thành công, bao nhiêu thất bại?',
    '16 bài xét kỹ, 13 tải thành công & verify, 3 bài thất bại (có lý do cụ thể, không bịa)',
    ['50 bài xét kỹ, 50 bài tải thành công, không có bài thất bại nào','16 bài xét kỹ, 16 bài tải thành công, không có thất bại','13 bài xét kỹ, 3 bài tải thành công, 10 bài thất bại'],
    'Mục Tổng kết của bảng đánh giá ghi rõ: 16 bài xét, 13 tải & verify thành công, 3 thất bại có lý do cụ thể (Wiley chặn dù Unpaywall báo gold OA; IOPscience chặn CAPTCHA; 1 bài chưa kịp xử lý do giới hạn thời gian) — không đạt mốc 40-50 bài ban đầu nhưng ưu tiên chất lượng.',level=1,topic='Tong-ket')
B.add('Textbook nào trong 07_Giao_Trinh_Nen_Tang/ là nguồn kinh điển cho East Asian Summer Monsoon (EASM), dùng trong cả paper #1 và module M1?',
    'Ding Yihui (1994), "Monsoon over China", Kluwer Academic Publishers',
    ['Hartmann, "Global Physical Climatology"','Hayhoe et al. (2021), "Downscaling Techniques for High-Resolution Climate Projections"','Maraun & Widmann (2017), "Statistical Downscaling and Bias Correction"'],
    'Ding (1994) "Monsoon over China" là textbook kinh điển về EASM đã tải và verify (file `Ding1994_Monsoon_over_China.pdf`, 07_Giao_Trinh_Nen_Tang/EASM_Monsoon/) — nguồn nền cho phần lý thuyết gió mùa cổ điển trong Module 1.',level=1,topic='Textbook')
B.add('Hartmann, "Global Physical Climatology" được dùng trong hệ thống này để cung cấp nền tảng gì?',
    'Nền tảng vật lý khí quyển-đại dương chung (hoàn lưu Hadley/Walker, cân bằng năng lượng, động lực khí hậu cơ bản) — không đặc thù riêng cho ENSO hay downscaling',
    ['Chỉ cung cấp số liệu thống kê về Victoria Mode, không liên quan gì khác','Chỉ là sách hướng dẫn dùng phần mềm thống kê SPSS','Chỉ liên quan tới Reservoir Computing, không liên quan khí hậu học'],
    'Hartmann cung cấp kiến thức nền chung (atmospheric & ocean general circulation) — dùng trong Module 1 để giải thích Bjerknes feedback, hoàn lưu Walker, và cơ chế đối lưu nhiệt đới làm nền cho cả 2 hướng QRC (ENSO) và Drifting (downscaling).',level=1,topic='Textbook')
B.add('File "Page2022_Statistical_Downscaling_BiasCorrection_LectureSlides_IS-ENES3.pdf" trong 07_Giao_Trinh_Nen_Tang/Downscaling/ thực chất là loại tài liệu gì?',
    'Slide bài giảng (lecture slides) từ trường thu IS-ENES3 Autumn School 2022, KHÔNG phải sách Maraun & Widmann (2017) như đề xuất ban đầu',
    ['Đúng là bản PDF đầy đủ của sách Maraun & Widmann (2017)','Một bài báo tạp chí Q1 về bias correction','Mã nguồn Python cho thuật toán Quantile Mapping'],
    'Khi verify nội dung thật (pdftotext), file này là slide bài giảng của Christian Pagé tại IS-ENES3 Central&Eastern Europe Autumn School (Prague, 2022), không phải sách đã đề xuất — một trường hợp minh bạch đã ghi lại: "tải lộn tài liệu khác nhưng cùng chủ đề", không phải tài liệu đã yêu cầu ban đầu.',level=2,topic='Flag-minh-bach')
B.add('Dataset "CMIP6-VN" mới phát hiện từ iVCEES khác bài #2 (CORDEX-SEA) ở điểm phương pháp nào?',
    'CMIP6-VN dùng statistical downscaling (thống kê); bài #2 dùng dynamical downscaling (giải lại phương trình động lực bằng RCM)',['CMIP6-VN chỉ có 1 kịch bản SSP duy nhất, bài #2 có 5 kịch bản','CMIP6-VN không dùng mô hình CMIP6 nào, chỉ dùng CMIP5','CMIP6-VN và bài #2 dùng chung chính xác 1 phương pháp downscaling'],
    'Khác biệt cốt lõi: CMIP6-VN (Tran-Anh et al.) downscale 33 GCM bằng phương pháp THỐNG KÊ (statistical downscaling, rẻ hơn), còn bài #2 (Nguyen et al. 2026, GMD) downscale bằng 3 RCM động lực học (dynamical downscaling, tốn HPC) — 2 hướng khác nhau trong cùng "thế hệ 5 vs thế hệ 6" đã học ở M7.',level=2,topic='CMIP6-VN')
B.add('Hai con số "33 mô hình" và "96 lượt mô phỏng" trong abstract CMIP6-VN có mâu thuẫn nhau không?',
    'Không mâu thuẫn — chỉ đếm 2 đơn vị khác nhau: 33 là số GCM gốc duy nhất (unique), 96 là tổng tổ hợp mô hình×kịch bản SSP',['Có mâu thuẫn — 1 trong 2 con số chắc chắn sai','Không mâu thuẫn vì 96 = 33 × 3 đúng theo công thức cố định','Chỉ có 33 là đúng, 96 là lỗi đánh máy trong abstract'],
    'Đây là phát hiện khi đối chiếu text abstract với hình Figure 1 thật: 96 = 10(SSP1-1.9)+23(SSP1-2.6)+22(SSP2-4.5)+18(SSP3-7.0)+23(SSP5-8.5), tổng số LƯỢT mô phỏng qua 5 kịch bản, trong khi 33 đếm số GCM GỐC duy nhất (nhiều GCM chạy nhiều hơn 1 kịch bản) — 2 cách đếm hợp lệ, không mâu thuẫn.',level=3,topic='CMIP6-VN')
B.add('Khung "7 vùng khí hậu phụ R1-R7" xuất hiện trong bao nhiêu abstract khác nhau tại iVCEES, và điều đó xác nhận điều gì?',
    'Xuất hiện trong ít nhất 2 abstract khác nhau (CMIP6-VN và "Compound Drought-Heatwave") — xác nhận đây là khung phân vùng khí hậu CHUNG của cả nhóm nghiên cứu, không phải cách chia riêng của 1 bài',['Chỉ xuất hiện đúng 1 lần, chưa xác nhận được gì','Xuất hiện trong mọi abstract của hội nghị, kể cả các bài không liên quan khí hậu','Đây là khung chia vùng hành chính chính thức của Chính phủ Việt Nam'],
    'Việc cùng 1 khung R1-R7 xuất hiện ở 2 abstract độc lập (khác tác giả chính) là bằng chứng đây là chuẩn phân vùng khí hậu dùng CHUNG trong nhóm REMOSAT/USTH — hữu ích nếu dự án cần chia vùng Việt Nam sau này, dù hiện tại M1/M5 chưa cần dùng tới (M1 là teleconnection toàn Thái Bình Dương, M5 dùng miền CORDEX-SEA toàn khu vực).',level=2,topic='R1-R7')

print('M6 added:',len(B.items))
balance_length(B.items)
print('AUDIT (after balance):',audit(B.items))

parts=[
 dict(title='4 nhóm literature review mở rộng',bullets=['ENSO/PDO/VM/EASM','CORDEX/CMIP6 SEA','QRC/QELM','Generative/Drifting khí hậu'],slides=[
   sl(table(['Nhóm','Bài xét','Tải thành công','Bài nổi bật'],
      [['1. ENSO/PDO/VM/EASM Teleconnection','5','4','Zhang et al. 2026 — Deep ESN cho ENSO (baseline RC trực tiếp)'],
       ['2. CORDEX/CMIP6 SEA Downscaling','—','0 (không có bài mới)','Không nhồi bài yếu — khoảng trống search thật'],
       ['3. Quantum Reservoir Computing/QELM','5','4','Kornjača et al. 2024 — QRC phần cứng thật 108 qubit (neutral-atom)'],
       ['4. Generative/Diffusion/Flow/Drifting khí hậu','6','6','Debeire et al. 2026 — Physics-Constrained Flow Matching (PC-AFM)']]),
    'PHẦN 1 · Tổng quan','4 nhóm từ khoá, 16 bài xét, 13 tải thành công (số liệu thật từ Bang_Danh_Gia_Q1_Q2.md)',
    explain='Nhóm 2 (CORDEX-SEA) không có bài mới không phải vì bỏ sót mà vì search thật sự không ra kết quả — nguyên tắc "chất lượng hơn số lượng" được áp dụng xuyên suốt, không nhồi bài không liên quan.'),
   sl(callout('warn','Flags minh bạch quan trọng','Quartile CHƯA verify trực tiếp qua Scimago (chỉ dựa uy tín tạp chí đã biết); 3 bài thất bại có lý do cụ thể (Wiley chặn dù Unpaywall báo gold OA; IOPscience CAPTCHA; 1 bài chưa kịp xử lý) — không bịa, không che giấu các điểm chưa chắc.'),
    'PHẦN 1 · Tổng quan','Flags trung thực (giữ nguyên từ Bang_Danh_Gia_Q1_Q2.md)'),
 ]),
 dict(title='Bài nổi bật từng nhóm',bullets=['Deep ESN cho ENSO','QRC phần cứng thật','PC-AFM'],slides=[
   sl(ul(['<b>Zhang, Meng, Qiu et al. (2026)</b>, npj Climate and Atmospheric Science — Deep Echo State Network áp dụng TRỰC TIẾP cho dự báo ENSO/Niño-3.4 — baseline reservoir computing cổ điển quan trọng nhất để so sánh với thiết kế QRC ở Module 5.',
       '<b>Kornjača, Hu et al. (2024)</b>, QuEra, arXiv:2407.02553 — Quantum reservoir learning trên MÁY TÍNH LƯỢNG TỬ ANALOG THẬT (neutral-atom, 108 qubit) — bằng chứng khả thi phần cứng, không chỉ mô phỏng.',
       '<b>Debeire et al. (2026)</b>, arXiv:2604.03459 — Physics-Constrained Adaptive Flow Matching: thêm ràng buộc bảo toàn vật lý vào flow matching cho downscaling — hướng rất gần với ý tưởng "Drifting có ràng buộc vật lý" ở Module 5.']),
    'PHẦN 2 · Bài nổi bật','3 bài có liên hệ trực tiếp nhất tới thiết kế mở rộng của dự án'),
 ]),
 dict(title='5 textbook/tài liệu nền tảng',bullets=['Hartmann','Ding 1994','Hayhoe 2021','Page 2022 (slide, không phải sách)'],slides=[
   sl(table(['Tài liệu','Loại','Vai trò trong hệ thống'],
      [['Hartmann, Global Physical Climatology','Textbook (2 bản, 1st/2nd ed)','Nền vật lý khí quyển-đại dương chung — dùng ở M1 (Bjerknes, Walker)'],
       ['Ding (1994), Monsoon over China','Textbook kinh điển','Nền lý thuyết EASM cổ điển — dùng ở M1'],
       ['Hayhoe et al. (2021), Downscaling Techniques','Textbook','Bao quát dynamical+statistical downscaling — liên hệ M5 (Drifting-CORDEX)'],
       ['Page (2022), IS-ENES3 Autumn School','⚠️ Slide bài giảng, KHÔNG phải sách Maraun&Widmann như đề xuất ban đầu','Cùng chủ đề statistical downscaling/bias correction, dùng thay thế có ghi chú rõ']]),
    'PHẦN 3 · Textbook nền tảng','Bảng tổng hợp (đã verify nội dung thật từng file bằng pdftotext)',
    explain='Lưu ý quan trọng: khi tải tài liệu ngoài, LUÔN verify nội dung thật trang đầu — trường hợp Page (2022) cho thấy tên file có thể không khớp đúng cuốn sách dự kiến, cần đọc để biết chính xác.'),
 ]),
 dict(title='Phát hiện mới: hội nghị iVCEES + luận văn cùng nhóm',bullets=['Dataset CMIP6-VN','Khung 7 vùng R1-R7','Luận văn baseline DL'],slides=[
   sl('<p>Báo cáo hội nghị <b>iVCEES 2025/2026</b> (ICISE Quy Nhơn) — nơi cả 3 thầy đều có vai trò tác giả/tổ chức (thầy Thành là Chair Special Session S9 "Atmospheric Sciences and Regional Climate") — phát hiện 1 dataset chưa có trong literature review trước đó.</p>'
    +table(['Dataset','Quy mô','Phương pháp','Trạng thái trong dự án'],
      [['CMIP6-VN (Tran-Anh, Ngo-Duc, Nguyen-Xuan, Woillez)','96 lượt mô phỏng = 33 GCM gốc × 5 kịch bản SSP (SSP1-1.9:10, SSP1-2.6:23, SSP2-4.5:22, SSP3-7.0:18, SSP5-8.5:23)','Statistical downscaling (KHÁC dynamical downscaling 62-sim của bài #2)','Mới phát hiện — CHƯA có trong Dataset_Catalog.md hay Bang_Danh_Gia_Q1_Q2.md trước đây']]),
    'PHẦN 4 · Phát hiện mới','Dataset CMIP6-VN — 96 mô phỏng statistical downscaling',
    explain='Lưu ý số liệu: "33 mô hình" (abstract text) và "96 lượt mô phỏng" (đếm từ Figure 1 thật) KHÔNG mâu thuẫn — chỉ đếm 2 đơn vị khác nhau (số GCM gốc duy nhất vs. tổng tổ hợp mô hình×kịch bản). Cả 2 số liệu đều đúng, cần nói rõ cả 2 để tránh hiểu lầm — xác nhận bằng cách đọc lại hình Figure 1 thật (tran_anh-218.png), không chỉ tin vào text abstract.'),
   sl(callout('info','Khung 7 vùng khí hậu phụ R1-R7 + toàn quốc "VN"','Xuất hiện trong CẢ 2 abstract khác nhau (CMIP6-VN và "Compound Drought-Heatwave") — xác nhận đây là khung phân vùng khí hậu CHUNG của nhóm nghiên cứu Việt Nam (REMOSAT/USTH), không phải cách chia riêng của 1 bài.')
    +callout('warn','Áp dụng cho dự án này','Các module M1/M5 hiện KHÔNG tự chia Việt Nam thành tiểu vùng (M1 là teleconnection quy mô Thái Bình Dương, M5/bài #2 dùng miền CORDEX-SEA toàn khu vực) — nên hiện tại KHÔNG có xung đột cần thay thế. Nhưng nếu dự án sau này mở rộng sang phân tích cấp tiểu vùng Việt Nam, nên DÙNG khung R1-R7 có sẵn của nhóm thay vì tự nghĩ cách chia khác, để nhất quán với các nghiên cứu khác của chính 3 thầy.'),
    'PHẦN 4 · Phát hiện mới','Khung 7 vùng khí hậu R1-R7 — chuẩn chung của nhóm, chưa cần áp dụng ngay'),
   sl(callout('info','"CORDEX-Southeast Asia: From CMIP5 Downscaling to a Fit-for-Purpose CMIP6" (iVCEES2026, Ngo Duc Thanh)','Tên bài RẤT giống bài #2 đang dùng trong dự án (GMD 2026) — khả năng cao là thầy trình bày lại/mở rộng bài #2. ⚠️ CHƯA xác nhận được nội dung — agenda 2026 chỉ có tên bài, CHƯA có abstract đầy đủ.')
    +callout('info','"Interdecadal Pacific Oscillation Modulation of ... Winter ENSO" (iVCEES2026, Nguyen-Le Dzung)','Rất có thể là bài theo sau/mở rộng trực tiếp bài #1 (PDO modulation of ENSO). ⚠️ Cùng tình trạng: chỉ có tên bài, chưa có abstract — KHÔNG suy diễn nội dung chi tiết.'),
    'PHẦN 4 · Phát hiện mới','Theo dõi: 2 bài iVCEES2026 có thể là phần nối tiếp bài #1/#2'),
   sl(callout('good','Luận văn Nguyen Huy Hoang (2026) — baseline DL thật cùng nhóm','RNN/LSTM/GRU/TCN cho dự báo mưa Việt Nam, GVHD TS Nguyễn Xuân Thành — xem đầy đủ ở M3 (lịch sử RC) và M5 (vai trò baseline). Thêm vào literature review như tài liệu tham khảo, KHÔNG gán quartile (luận văn thạc sĩ, không phải journal).'),
    'PHẦN 4 · Phát hiện mới','Luận văn thạc sĩ làm tài liệu tham khảo bổ sung'),
 ]),
]

quiz=B.items
module_page('m6','06-literature-textbook',
  title='M6 · Literature review mở rộng & Textbook nền tảng',
  subtitle='13 bài Q1/Q2 (2020-2026) tải thành công + 5 tài liệu nền tảng (Hartmann, Ding 1994, Hayhoe 2021, slide Page 2022)',
  source=SRC, status=f'HOÀN CHỈNH — {len(quiz)} câu quiz bám sát bảng đánh giá thật + nội dung textbook đã verify',
  parts=parts, quiz_items=quiz,
  notes='<h2>Ghi chú</h2><p>Toàn bộ số liệu (16 bài xét, 13 tải thành công, lý do 3 bài thất bại, flag quartile chưa verify Scimago) trích trực tiếp từ Bang_Danh_Gia_Q1_Q2.md. Vai trò từng textbook xác nhận bằng cách đọc trang đầu PDF thật (pdftotext) ở phiên tải trước — phát hiện Page (2022) là slide bài giảng, không phải sách Maraun&Widmann như dự định ban đầu, được giữ nguyên minh bạch trong bảng.</p>')
print('Module 6 xong.')
