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
B.add('Dataset "CMIP6-VN" khác bài #2 (CORDEX-SEA) ở điểm phương pháp nào?',
    'CMIP6-VN dùng BCSD — statistical downscaling (thống kê); bài #2 dùng dynamical downscaling (giải lại phương trình động lực bằng RCM)',['CMIP6-VN chỉ có 1 kịch bản SSP duy nhất, bài #2 có 5 kịch bản','CMIP6-VN không dùng mô hình CMIP6 nào, chỉ dùng CMIP5','CMIP6-VN và bài #2 dùng chung chính xác 1 phương pháp downscaling'],
    'Khác biệt cốt lõi: CMIP6-VN (Tran-Anh et al. 2023, Scientific Data) downscale 35 GCM bằng BCSD (Bias Correction and Spatial Disaggregation — statistical, rẻ hơn), còn bài #2 (Nguyen et al. 2026, GMD) downscale bằng 3 RCM động lực học (dynamical, tốn HPC) — 2 hướng khác nhau trong cùng "thế hệ 5 vs thế hệ 6" đã học ở M7.',level=2,topic='CMIP6-VN')
B.add('Dataset CMIP6-VN được công bố chính thức ở đâu, và thuộc quartile nào?',
    'Scientific Data (Nature portfolio), DOI 10.1038/s41597-023-02159-2 — Q1 (nguồn gián tiếp Resurchify/SJR, chưa confirm trực tiếp Scimago)',['Chỉ có abstract hội nghị iVCEES, chưa từng có bài journal nào','Tạp chí Journal of Climate — cùng tạp chí với bài #1','Một preprint arXiv chưa qua phản biện'],
    'Bài gốc: Tran-Anh, Ngo-Duc, Espagne, Trinh-Tuan (2023), Scientific Data 10:257, DOI 10.1038/s41597-023-02159-2 — đã tải và verify đầy đủ (gold OA, Crossref+Unpaywall khớp). Đây là một ví dụ thực hành tốt trong dự án: ban đầu chỉ biết qua abstract hội nghị (không quartile), sau đó truy tìm ra đúng bài journal gốc để nâng cấp trích dẫn.',level=1,topic='CMIP6-VN')
B.add('Vì sao số GCM của CMIP6-VN được trích dẫn khác nhau (35, 33, hay 22) ở các tài liệu khác nhau trong dự án?',
    'Bài gốc 2023 dùng 35 GCM; các báo cáo/abstract SAU chỉ dùng subset 33 hoặc 22 mô hình tuỳ mục đích phân tích cụ thể — 3 cách đếm hợp lệ trên cùng 1 dataset nền, không phải sai số liệu',['Vì bài báo gốc có lỗi đánh máy chưa được đính chính','Vì đây là 3 dataset hoàn toàn khác nhau, không liên quan nhau','Vì nhóm nghiên cứu đổi tên dataset 3 lần'],
    'Đây là flag minh bạch quan trọng: 35 là số GCM GỐC trong bài Scientific Data 2023; các công bố sau (bao gồm abstract CMIP6-VN tại iVCEES) chỉ dùng một SUBSET (33 hoặc 22) phù hợp với câu hỏi nghiên cứu cụ thể của từng bài — khi trích dẫn, luôn ghi rõ đang nói con số nào, không làm tròn về 1 số duy nhất.',level=2,topic='CMIP6-VN')
B.add('Phương pháp BCSD (dùng trong CMIP6-VN) gồm 2 bước nào?',
    'Bias Correction (sửa lệch thống kê so với quan trắc) rồi Spatial Disaggregation (phân giải không gian chi tiết hơn)',['Bootstrap rồi Cross-Spectral Decomposition','Binary Classification rồi Supervised Deep-learning','Backward Compatibility rồi Schema Design — không liên quan khí hậu'],
    'BCSD = Bias Correction and Spatial Disaggregation: trước tiên sửa lệch (bias correction) dữ liệu GCM thô so với quan trắc trạm thật (481 trạm mưa, 147 trạm nhiệt độ của VMHA), sau đó phân giải không gian (spatial disaggregation) xuống lưới 0.1°×0.1° (~10km) — đúng quy trình statistical downscaling kinh điển đã học ở M7 (thế hệ 6).',level=2,topic='CMIP6-VN')
B.add('Khung "7 vùng khí hậu phụ R1-R7" xuất hiện trong bao nhiêu công bố khác nhau của nhóm, và điều đó xác nhận điều gì?',
    'Xuất hiện trong cả bài gốc CMIP6-VN (Tran-Anh et al. 2023, Scientific Data) VÀ ít nhất 1 abstract hội nghị khác — xác nhận đây là khung phân vùng khí hậu CHUNG của cả nhóm nghiên cứu, không phải cách chia riêng của 1 bài',['Chỉ xuất hiện đúng 1 lần, chưa xác nhận được gì','Xuất hiện trong mọi bài báo khí hậu toàn thế giới, không riêng nhóm này','Đây là khung chia vùng hành chính chính thức của Chính phủ Việt Nam'],
    'Bài gốc Scientific Data 2023 định nghĩa chính thức 7 vùng (R1 Tây Bắc, R2 Đông Bắc, R3 Đồng bằng sông Hồng, R4 Bắc Trung Bộ, R5 Nam Trung Bộ, R6 Tây Nguyên, R7 Nam Bộ) dựa trên tiêu chí bức xạ/nhiệt độ/mưa — cùng khung này tái sử dụng ở các abstract hội nghị sau, xác nhận đây là chuẩn chung của nhóm REMOSAT/USTH.',level=2,topic='R1-R7')
B.add('CMIP6-VN cung cấp bao nhiêu biến khí hậu đầu ra, và đó là những biến nào?',
    '4 biến: pr (mưa ngày), tas (nhiệt độ trung bình ngày), tasmax (nhiệt độ cao nhất ngày), tasmin (nhiệt độ thấp nhất ngày)',['Chỉ 1 biến duy nhất: lượng mưa','7 biến, mỗi biến ứng với 1 trong 7 vùng khí hậu','2 biến: áp suất và độ ẩm, không có nhiệt độ hay mưa'],
    'Theo bài gốc, CMIP6-VN downscale 4 biến hàng ngày: pr, tas, tasmax, tasmin, cho cả giai đoạn lịch sử (1980-2014) và tương lai (2015-2099) — đủ để tính các chỉ số cực đoan như TXx, TX90p, TN10p đã thấy ở Figure 2 (tran_anh-218.png).',level=1,topic='CMIP6-VN')

# ---- Đào sâu từng bài đã tải trong 2 nhóm literature review (ENSO/VM + Generative/Diffusion) ----
B.add('Innocenti et al. (2023), "Potential and limitations of quantum extreme learning machines" (arXiv:2210.00780) — phát hiện lý thuyết nào về bản chất "phi tuyến" của QELM khác biệt căn bản với ELM/reservoir cổ điển?',
    'Khác với ELM cổ điển (reservoir là 1 phép biến đổi PHI TUYẾN nội tại), xác suất đo được của 1 QELM luôn TUYẾN TÍNH theo ma trận mật độ đầu vào (qua phép đo POVM) — bản thân "reservoir lượng tử" luôn có thể mô hình hoá như 1 phép đo tuyến tính duy nhất',
    ['QELM luôn phi tuyến mạnh hơn hẳn ELM cổ điển, không có ngoại lệ','QELM và ELM cổ điển có chính xác cùng 1 cơ chế toán học, không khác biệt gì','QELM không thể dùng để xử lý bất kỳ dữ liệu lượng tử nào'],
    'Phát hiện LÝ THUYẾT quan trọng (không phải số liệu thực nghiệm): bài chứng minh huấn luyện QELM tương đương hồi quy TUYẾN TÍNH trên xác suất đo (POVM) — khác căn bản so với ELM cổ điển nơi reservoir vốn PHI TUYẾN. Hiểu đúng điểm này quan trọng khi so sánh công bằng QELM/QRC với ESN cổ điển (yêu cầu baseline bắt buộc đã nêu ở Module 5).',level=3,topic='Nhom-QRC-deep')
B.add('Ji et al. (2024), "Enhanced North Pacific Victoria mode in a warming climate" (npj Clim. Atmos. Sci.) — phát hiện chính về biến thiên dài hạn của Victoria Mode (VM) là gì?',
    'Biến thiên tần số thấp của VM (chu kỳ >8 năm) đã TĂNG MẠNH qua 1 thế kỷ, và nay VƯỢT QUA biến thiên của chính PDO trong các thập kỷ gần đây',
    ['VM đã hoàn toàn biến mất trong khí hậu hiện tại, không còn quan sát được','VM và PDO luôn có biến thiên bằng nhau tuyệt đối ở mọi thời điểm lịch sử','Bài báo kết luận VM không liên quan gì tới sự nóng lên toàn cầu'],
    'Phát hiện cốt lõi: VM (SST pattern thứ 2 ở Bắc Thái Bình Dương, ít được chú ý hơn PDO) nay có biến thiên tần số thấp VƯỢT QUA PDO — quy cho biến thiên khí quyển khuếch đại ở vùng Hawaii, bắt nguồn từ SST Thái Bình Dương Trung tâm nhiệt đới (CP) tăng cường; ấm lên toàn cầu có thể làm biến thiên VM tăng thêm nữa — củng cố lý do paper #1 (M1) coi VM là kênh input NGANG HÀNG với PDO, không phải phụ.',level=2,topic='Nhom-ENSO-deep')
B.add('Xiao & Ren (2023, Frontiers in Earth Science), "A regime shift in North Pacific annual mean SST in 2013/14" — phát hiện nào cho thấy VM là MỘT MODE THỰC SỰ ĐỘC LẬP, không chỉ là biến thể phụ của PDO?',
    'Regime shift SST năm 2013/14 (dạng móng ngựa, gợi ý đảo pha VM) được phát hiện KHÔNG đi kèm bất kỳ regime shift nào ở SST Thái Bình Dương Xích đạo-Đông hay cường độ/vị trí Aleutian Low — tức VM có thể dịch chuyển pha ĐỘC LẬP với PDO/IPO',
    ['Regime shift 2013/14 luôn xảy ra ĐỒNG THỜI với mọi shift của PDO, không thể tách rời','Bài báo kết luận VM và PDO là cùng 1 hiện tượng duy nhất, chỉ đặt 2 tên khác nhau','Không có regime shift nào được phát hiện trong bài báo này'],
    'Bằng chứng THỰC NGHIỆM cho việc tách VM khỏi PDO: nếu VM chỉ là "phần phụ" của PDO, 2 mode phải luôn dịch chuyển đồng thời — nhưng Xiao & Ren (2023) tìm thấy 1 regime shift SST 2013/14 rõ ràng (ảnh hưởng cả nhiệt độ mặt đất, lượng mưa gió mùa) mà KHÔNG kèm shift tương ứng ở PDO/IPO — củng cố trực tiếp quyết định của paper #1 dùng VM như 1 kênh/chỉ số ĐỘC LẬP, không gộp chung với PDO.',level=3,topic='Nhom-ENSO-deep')
B.add('Wetherell (2026), "Flow Matching for Convective-Scale Precipitation Downscaling" (arXiv:2606.00281) — so sánh trực tiếp Flow Matching với CPMGEM (diffusion) cho downscaling mưa 8km→2km vùng Singapore, kết quả chính là gì?',
    'Flow matching đạt kỹ năng KHÔNG GIAN tốt hơn ở MỌI ngưỡng mưa/tỉ lệ lân cận (fraction skill score cao hơn, cấu trúc SAL chặt hơn) — nhưng lại ĐÁNH GIÁ THẤP đuôi phân phối mưa cực lớn, gây dry bias trong khí hậu trung bình',
    ['Flow matching thua kém diffusion ở mọi mặt, không có ưu điểm nào','Flow matching và diffusion cho kết quả giống hệt nhau ở mọi chỉ số','Flow matching chỉ hoạt động được với dữ liệu nhiệt độ, không áp dụng được mưa'],
    'Bằng chứng THỰC NGHIỆM trực tiếp cho đúng loại đánh đổi Module 5 đã cảnh báo (bài học IDW làm mượt cực đoan, HSS≈random cho sự kiện cực đoan trong luận văn Hoang): flow matching (cùng họ lý thuyết với Drifting Model) giỏi cấu trúc không gian NHƯNG có xu hướng đánh giá thấp mưa cực đoan — cảnh báo thực tế khi mở rộng Drifting cho CORDEX-SEA, không chỉ là rủi ro lý thuyết.',level=3,topic='Nhom-Generative-deep')
B.add('CPMGEM (Addison et al., JAMES) — vai trò của mô hình emulator diffusion này đối với bộ dữ liệu UKCP Local độ phân giải km của Met Office là gì?',
    'BỔ SUNG (complement), KHÔNG THAY THẾ — CPMGEM cho phép lấy mẫu mưa ngày thực tế, rẻ hơn về tính toán, để mở rộng/lấp khoảng trống của UKCP Local, chứ không nhằm thay thế hoàn toàn mô hình khí hậu vùng km-scale gốc',
    ['CPMGEM thay thế hoàn toàn RCM, UKCP Local bị ngừng phát triển','CPMGEM chỉ dùng để trực quan hoá, không tạo ra dữ liệu mưa nào','CPMGEM yêu cầu chạy lại RCM UK mỗi lần cần 1 mẫu mới, không nhanh hơn'],
    'Đúng tinh thần "lợi ích chi phí tính toán" đã nêu cho Drifting ở Phần 3 (M5): CPMGEM không thay thế RCM UK km-scale đắt đỏ, mà bổ sung khả năng sinh mẫu mưa ngày rẻ hơn, điều kiện trên biến khí hậu thô — cùng triết lý "huấn luyện 1 lần, sinh mẫu nhiều lần rẻ" mà thiết kế Drifting-CORDEX ở M5 hướng tới.',level=2,topic='Nhom-Generative-deep')
B.add('Shidqi et al. (2023, KAIST/IBS/PNU), conditional DDPM cho downscaling mưa vùng (đánh giá trên dữ liệu mô phỏng CESM) — vì sao nhóm tác giả nhấn mạnh mô hình học sâu cho downscaling "có thể không tối ưu" ở hệ số phóng đại CAO (4x, 8x)?',
    'Vì mô hình học sâu downscaling nói chung có khả năng hạn chế trong việc nắm bắt chi tiết tinh vi cần thiết để sinh dữ liệu độ phân giải cao khi hệ số phóng đại lớn — và dữ liệu khí hậu có đặc tính thống kê khác hẳn ảnh tự nhiên, cần cách tiếp cận riêng',
    ['Vì hệ số phóng đại không ảnh hưởng gì tới chất lượng mô hình downscaling','Vì mô hình học sâu chỉ hoạt động được với hệ số phóng đại đúng bằng 2x','Vì CESM không cung cấp đủ dữ liệu ở bất kỳ hệ số phóng đại nào'],
    'Bài báo (đánh giá trên dữ liệu MÔ PHỎNG CESM v1.2.2, không phải quan trắc thật — thí nghiệm model-to-model có kiểm soát) nêu hạn chế chung của deep learning downscaling ở hệ số phóng đại cao — liên quan trực tiếp bài #2/Drifting (M5): bài #2 downscale từ ~100-200km GCM xuống 12-25km RCM (hệ số ~5-15x), nên hạn chế "khó nắm chi tiết tinh vi ở hệ số cao" này là rủi ro cần lưu ý khi Drifting học ánh xạ tương tự.',level=2,topic='Nhom-Generative-deep')
B.add('Schmidt et al. (Tübingen, npj Clim. Atmos. Sci.) — đóng góp mới của khung score-based diffusion này so với phương pháp statistical downscaling trước đó là gì?',
    'Tạo ra động lực thời tiết CÓ TÍNH KẾT HỢP KHÔNG GIAN-THỜI GIAN (spatio-temporally coherent) qua NHIỀU biến cùng lúc trên khoảng thời gian dài — khác phương pháp trước chỉ suy luận hiện tượng quy mô nhỏ như các mảnh không gian TÁCH RỜI theo thời gian',
    ['Đóng góp chính là tốc độ tính toán nhanh hơn 1000 lần, không liên quan tính kết hợp dữ liệu','Đóng góp chính là độ phân giải không gian cao nhất từng đạt được, không liên quan thời gian','Đóng góp chính là loại bỏ hoàn toàn nhu cầu dữ liệu tái phân tích để huấn luyện'],
    'Nhiều phương pháp thống kê downscaling cũ xử lý từng mảnh không gian ĐỘC LẬP theo thời gian (temporally decoupled) — mất tính liên tục vật lý thực. Khung của Schmidt et al. huấn luyện trên dữ liệu tái phân tích độ phân giải cao để giữ TÍNH KẾT HỢP không gian-thời gian qua nhiều biến — đúng yêu cầu vật lý mà bài #2/Drifting (M5) cũng cần khi sinh trường nhiều biến (nhiệt độ, mưa) đồng thời, không chỉ từng biến riêng lẻ.',level=3,topic='Nhom-Generative-deep')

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
   sl(table(['Nhóm','Bài đã tải (đọc sâu hơn bài nổi bật)','Phát hiện chính'],
      [['1. ENSO/VM','Ji et al. (2024), npj Clim. Atmos. Sci.','Biến thiên VM (>8 năm) nay VƯỢT QUA PDO — thay đổi đáng kể trong khí hậu ấm lên'],
       ['1. ENSO/VM','Xiao & Ren (2023), Front. Earth Sci.','Regime shift SST 2013/14 KHÔNG kèm shift PDO/IPO — VM là mode độc lập thật'],
       ['3. QRC/QELM','Innocenti et al. (2023), arXiv:2210.00780','QELM luôn mô hình hoá được như phép đo TUYẾN TÍNH (POVM) — khác ELM cổ điển (phi tuyến)'],
       ['4. Generative','Wetherell (2026), arXiv:2606.00281','Flow matching > diffusion về cấu trúc không gian, nhưng dry bias ở mưa cực lớn'],
       ['4. Generative','Addison et al. (CPMGEM), JAMES','Emulator BỔ SUNG (không thay thế) RCM km-scale — cùng triết lý chi phí như Drifting'],
       ['4. Generative','Shidqi et al. (2023), KAIST/IBS','DL downscaling có hạn chế ở hệ số phóng đại CAO (4x, 8x) — cảnh báo cho bài #2 (~5-15x)'],
       ['4. Generative','Schmidt et al., npj Clim. Atmos. Sci.','Đóng góp cốt lõi: coherence KHÔNG GIAN-THỜI GIAN qua nhiều biến, không chỉ tốc độ']]),
    'PHẦN 2 · Bài nổi bật','7 bài khác trong 13 bài đã tải — đọc sâu hơn ngoài phần "bài nổi bật nhất" ở trên',
    explain='3 bài ở bảng trên (Zhang/Kornjača/Debeire) được chọn vì liên hệ TRỰC TIẾP nhất tới thiết kế M5; 7 bài này cũng đã tải+verify đầy đủ nhưng liên hệ gián tiếp hơn — vẫn đáng đọc kỹ vì mỗi bài có 1 phát hiện cụ thể hữu ích (không chỉ liệt kê tên cho đủ số lượng).'),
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
 dict(title='Phát hiện mới: hội nghị iVCEES + luận văn cùng nhóm',bullets=['Dataset CMIP6-VN (nay đã nâng cấp lên bài Q1)','Khung 7 vùng R1-R7','Luận văn baseline DL'],slides=[
   sl('<p>Báo cáo hội nghị <b>iVCEES 2025/2026</b> (ICISE Quy Nhơn) — nơi cả 3 thầy đều có vai trò tác giả/tổ chức (thầy Thành là Chair Special Session S9 "Atmospheric Sciences and Regional Climate") — dẫn tới phát hiện dataset "CMIP6-VN", sau đó tìm được đúng bài báo GỐC công bố chính thức.</p>'
    +table(['Mục','Chi tiết (từ full-text bài gốc, không phải abstract hội nghị nữa)'],
      [['Bài báo','Tran-Anh, Ngo-Duc, Espagne, Trinh-Tuan (2023). "A 10-km CMIP6 downscaled dataset of temperature and precipitation for historical and future Vietnam climate." <i>Scientific Data</i> (Nature portfolio) 10:257.'],
       ['DOI / Quartile','10.1038/s41597-023-02159-2 — <b>Q1</b> (nguồn gián tiếp Resurchify/SJR 1.867, 2024 — Scimago trực tiếp bị chặn fetch, CHƯA confirm trực tiếp)'],
       ['Phương pháp','BCSD (Bias Correction and Spatial Disaggregation) — statistical downscaling, KHÁC dynamical downscaling (3 RCM) của bài #2'],
       ['Độ phân giải & giai đoạn','0.1°×0.1° (~10km); lịch sử 1980-2014; tương lai 2015-2099'],
       ['Số GCM gốc','35 GCM CMIP6, 8 kịch bản SSP (tier-1: SSP1-2.6/2-4.5/3-7.0/5-8.5; tier-2: SSP1-1.9/4-3.4/4-6.0)'],
       ['4 biến đầu ra','pr (mưa ngày), tas/tasmax/tasmin (nhiệt độ TB/cao nhất/thấp nhất ngày)']]),
    'PHẦN 4 · Phát hiện mới','Dataset CMIP6-VN — ĐÃ nâng cấp từ abstract hội nghị lên bài Q1 đầy đủ',
    explain='Trước đó module này dẫn CMIP6-VN qua abstract hội nghị iVCEES (không quartile). Sau khi tìm được đúng bài báo gốc (Scientific Data, Nature portfolio), nội dung ở đây đã CẬP NHẬT sang bài Q1 đã tải+verify đầy đủ — một ví dụ thực hành tốt: luôn ưu tiên truy tìm bài gốc thay vì dừng lại ở abstract hội nghị khi có thể.'),
   sl(callout('warn','Số GCM lệch nhau giữa các công bố — KHÔNG phải sai số liệu','Bài gốc 2023 dùng 35 GCM; các báo cáo/abstract SAU dùng subset 33 hoặc 22 mô hình tuỳ mục đích phân tích — đây là 3 cách đếm khác nhau trên cùng 1 dataset nền, không phải mâu thuẫn dữ liệu. Khi trích dẫn, luôn ghi rõ đang nói tới con số nào (35 gốc / 33 hoặc 22 subset).'),
    'PHẦN 4 · Phát hiện mới','Minh bạch: vì sao bạn có thể thấy nhiều con số GCM khác nhau'),
   sl(callout('info','Khung 7 vùng khí hậu — tên chính thức xác nhận từ bài gốc','R1 Tây Bắc (Northwest) · R2 Đông Bắc (Northeast) · R3 Đồng bằng sông Hồng (Red River Delta) · R4 Bắc Trung Bộ (North Central) · R5 Nam Trung Bộ (South Central) · R6 Tây Nguyên (Central Highland) · R7 Nam Bộ (South) — phân vùng dựa trên tiêu chí bức xạ/nhiệt độ/lượng mưa, dùng CHUNG cho cả bài CMIP6-VN gốc lẫn các abstract hội nghị sau này của nhóm.')
    +callout('warn','Áp dụng cho dự án này','Các module M1/M5 hiện KHÔNG tự chia Việt Nam thành tiểu vùng (M1 là teleconnection quy mô Thái Bình Dương, M5/bài #2 dùng miền CORDEX-SEA toàn khu vực) — nên hiện tại KHÔNG có xung đột cần thay thế. Nhưng nếu dự án sau này mở rộng sang phân tích cấp tiểu vùng Việt Nam, nên DÙNG khung R1-R7 chính thức này thay vì tự nghĩ cách chia khác.'),
    'PHẦN 4 · Phát hiện mới','Khung 7 vùng khí hậu R1-R7 — tên đầy đủ, chuẩn chung của nhóm'),
   sl(diag('../../figures/m6_cmip6vn/fig1_temp_projection.png','Figure 1, Tran-Anh et al. (2023)... minh hoạ qua abstract iVCEES phái sinh','Chuỗi MME nhiệt độ Việt Nam theo 5 kịch bản SSP, mốc GWL 1.5-4°C — minh hoạ trực tiếp cho bảng dữ liệu CMIP6-VN ở trên'),
    'PHẦN 4 · Phát hiện mới','Hình minh hoạ: chuỗi nhiệt độ dự báo CMIP6-VN theo kịch bản SSP'),
   sl(diag('../../figures/m6_cmip6vn/fig2_boxplot_r1r7.png','Figure 2, abstract iVCEES phái sinh từ CMIP6-VN','Boxplot thay đổi TXx/TX90p/TN10p theo 7 vùng R1-R7 + toàn quốc VN, tại 4 mốc GWL — minh hoạ khung phân vùng R1-R7 áp dụng thực tế'),
    'PHẦN 4 · Phát hiện mới','Hình minh hoạ: boxplot cực đoan nhiệt theo khung 7 vùng R1-R7'),
   sl(callout('info','"CORDEX-Southeast Asia: From CMIP5 Downscaling to a Fit-for-Purpose CMIP6" (iVCEES2026, Ngo Duc Thanh)','Tên bài RẤT giống bài #2 đang dùng trong dự án (GMD 2026) — khả năng cao là thầy trình bày lại/mở rộng bài #2. ⚠️ CHƯA xác nhận được nội dung — agenda 2026 chỉ có tên bài, CHƯA có abstract đầy đủ.')
    +callout('info','"Interdecadal Pacific Oscillation Modulation of ... Winter ENSO" (iVCEES2026, Nguyen-Le Dzung)','Rất có thể là bài theo sau/mở rộng trực tiếp bài #1 (PDO modulation of ENSO). ⚠️ Cùng tình trạng: chỉ có tên bài, chưa có abstract — KHÔNG suy diễn nội dung chi tiết.'),
    'PHẦN 4 · Phát hiện mới','Theo dõi: 2 bài iVCEES2026 có thể là phần nối tiếp bài #1/#2'),
   sl(callout('good','Luận văn Nguyen Huy Hoang (2026) — baseline DL thật cùng nhóm','RNN/LSTM/GRU/TCN cho dự báo mưa Việt Nam, GVHD TS Nguyễn Xuân Thành — xem đầy đủ ở M3 (lịch sử RC) và M5 (vai trò baseline). Thêm vào literature review như tài liệu tham khảo, KHÔNG gán quartile (luận văn thạc sĩ, không phải journal).'),
    'PHẦN 4 · Phát hiện mới','Luận văn thạc sĩ làm tài liệu tham khảo bổ sung'),
 ]),
 dict(title='References',bullets=['Hình đã dùng trong module này'],slides=[
   sl(ul(['Fig.1/Fig.2 minh hoạ — phái sinh từ Tran-Anh, Ngo-Duc, Nguyen-Xuan, Woillez, "Changes in Temperature and Rainfall Extremes in Vietnam under Progressive GWLs", abstract iVCEES 2025 (ICISE Quy Nhơn), trang 40 của abstract book.',
          'Dataset gốc CMIP6-VN — Tran-Anh, Q., Ngo-Duc, T., Espagne, E. & Trinh-Tuan, L. (2023). "A 10-km CMIP6 downscaled dataset of temperature and precipitation for historical and future Vietnam climate." <i>Scientific Data</i> 10:257. DOI: 10.1038/s41597-023-02159-2. Q1 (nguồn gián tiếp, chưa confirm trực tiếp Scimago).',
          'Luận văn Nguyen Huy Hoang (2440040), USTH 2026, GVHD TS Nguyễn Xuân Thành — không có quartile (luận văn thạc sĩ).']),
    'PHẦN 5 · References','Nguồn hình ảnh & trích dẫn'),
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
