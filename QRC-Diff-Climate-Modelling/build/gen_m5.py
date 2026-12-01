# -*- coding: utf-8 -*-
import sys,os
sys.path.insert(0,os.path.dirname(__file__))
from hx import *
from qcore import Bank, audit, balance_length
from sitelib import module_page

B=Bank('m5',seed=5)
SRC='NOTE_hieu_va_mo_rong_QRC.md (03_Papers_3_Thay_De_Phat_Trien/01_PDO_Victoria_ENSO_EASM_QRC/) + NOTE_hieu_va_mo_rong_Drifting.md (03_Papers_3_Thay_De_Phat_Trien/02_CORDEX_SEA_Downscaling_Drifting/) — thiết kế mở rộng đã có sẵn, dựng lại thành slide+quiz, không tự nghĩ lại từ đầu'

# ---- QRC x paper 1 ----
B.add('Theo NOTE_hieu_va_mo_rong_QRC.md, bài toán cốt lõi về mặt toán học của paper #1 (PDO/VM điều biến ENSO-EASM) là gì?',
    'Quan hệ ENSO↔EASM không dừng (non-stationary) theo thời gian, thay đổi theo pha PDO/VM biến đổi chậm — một dạng điều biến phi tuyến giữa nhiều chuỗi khí hậu có thang thời gian khác nhau',
    ['Quan hệ ENSO-EASM là tuyến tính và không đổi qua mọi thời kỳ','Bài toán chỉ đơn giản là thiếu dữ liệu quan trắc, không có vấn đề toán học nào khác','PDO và VM là 2 tên gọi khác nhau của cùng 1 hiện tượng duy nhất'],
    'NOTE ghi rõ: bài toán cốt lõi là tính KHÔNG DỪNG (non-stationary) của quan hệ ENSO-EASM, bị điều biến bởi PDO/VM biến đổi ở thang thời gian thập kỷ khác hẳn ENSO (thang mùa/năm) — đây chính xác là lý do composite analysis (chia nhóm rời rạc) được paper gốc dùng, và cũng là lý do QRC được đề xuất thay thế.',level=1,topic='Bai-toan-goc')
B.add('Vấn đề/hạn chế của phương pháp "composite analysis" (chia 8 tổ hợp pha rồi tính riêng từng nhóm) mà NOTE chỉ ra là gì?',
    'Giả định quan hệ tuyến tính trong từng nhóm pha, bỏ qua khả năng có trễ phi tuyến thực sự và trí nhớ đa thang thời gian; ngoài ra 165 năm chia 8 nhóm khiến mỗi nhóm chỉ còn ~15-25 năm dữ liệu',
    ['Composite analysis không có hạn chế nào, là phương pháp hoàn hảo','Composite analysis chỉ áp dụng được cho dữ liệu vệ tinh, không áp dụng dữ liệu tái phân tích','Composite analysis yêu cầu máy tính lượng tử để tính toán'],
    'NOTE nêu 2 hạn chế cụ thể: (1) giả định tuyến tính trong từng nhóm, bỏ qua trễ phi tuyến/trí nhớ đa thang thời gian; (2) chia 165 năm thành 8 nhóm làm mỗi nhóm chỉ còn rất ít năm dữ liệu — đây chính là lý do đề xuất QRC học TRỰC TIẾP trên chuỗi liên tục, không rời rạc hoá.',level=1,topic='Han-che')
B.add('Thiết kế QRC cụ thể trong NOTE đề xuất mã hoá bao nhiêu kênh input, và là những kênh nào?',
    '3 kênh: chỉ số ENSO (Niño3.4/ONI), chỉ số PDO, chỉ số VM — mỗi kênh vào 1 nhóm qubit riêng trong explicit register',
    ['1 kênh duy nhất: chỉ gộp cả 3 chỉ số thành 1 số trung bình','5 kênh: thêm cả nhiệt độ không khí và độ ẩm','2 kênh: chỉ ENSO và EASM, bỏ qua PDO/VM'],
    'NOTE đề xuất cụ thể: 3 kênh input (ENSO, PDO, VM) mã hoá riêng vào các nhóm qubit khác nhau trong explicit register — để reservoir có thể học cách TRỘN các chuỗi có thang thời gian khác nhau, thay vì tách riêng như composite analysis gốc.',level=2,topic='Thiet-ke-QRC')
B.add('Vai trò của "quantum memory register" trong thiết kế QRC mở rộng cho paper #1 được NOTE ví như gì?',
    'Giữ "trạng thái điều biến" — đúng vai trò của PDO/VM (biến đổi chậm, thập kỷ) trong khi ENSO biến đổi nhanh (năm); lợi thế là không cần tách pha PDO rồi composite riêng, để reservoir tự học cách trộn trí nhớ nhanh/chậm',
    ['Chỉ dùng để lưu trữ tạm kết quả tính toán trung gian, không có ý nghĩa vật lý nào','Thay thế hoàn toàn vai trò của explicit register, không cần explicit register nữa','Chỉ áp dụng được nếu dữ liệu đã được rời rạc hoá thành 8 nhóm như bài gốc'],
    'Đây là điểm mạnh riêng mà NOTE nhấn mạnh: quantum memory register (không reset) tự nhiên đóng vai trò lưu "ngữ cảnh chậm" (PDO/VM) trong khi explicit register xử lý "input nhanh" (ENSO) — tránh hoàn toàn bước rời rạc hoá 8 nhóm pha của bài gốc.',level=2,topic='Thiet-ke-QRC')
B.add('NOTE yêu cầu baseline nào PHẢI có khi đánh giá thiết kế QRC mở rộng cho paper #1?',
    'Composite/SVD analysis gốc của bài báo, CỘNG THÊM ESN cổ điển (reservoir computing không lượng tử) — để tách riêng "lợi ích của QRC" khỏi "lợi ích của cách tiếp cận reservoir nói chung"',
    ['Chỉ cần so sánh với chính nó ở các siêu tham số khác nhau, không cần baseline ngoài','Chỉ cần baseline là mạng LSTM sâu 50 lớp','Không cần baseline nào, chỉ cần báo cáo kết quả QRC là đủ'],
    'NOTE nêu rõ yêu cầu 2 tầng baseline: (1) phương pháp gốc của bài báo (composite/SVD), và (2) ESN cổ điển — điều này rất quan trọng về mặt khoa học: nếu QRC chỉ thắng composite analysis nhưng thua/bằng ESN cổ điển, thì "lợi ích" chủ yếu đến từ ý tưởng reservoir computing nói chung, không phải từ phần lượng tử.',level=3,topic='Baseline')

# ---- Drifting x paper 2 ----
B.add('Theo NOTE_hieu_va_mo_rong_Drifting.md, vì sao downscaling khí hậu "đúng bài toán gốc" mà Drifting Model nhắm tới?',
    'Vì downscaling về bản chất toán học CŨNG là một pushforward: x_highres = f(x_lowres) hoặc f(ε) với điều kiện trên trường thô CMIP6 — đúng dạng bài toán Drifting Model được thiết kế để giải',
    ['Vì downscaling không có công thức toán học nào, chỉ là quy tắc kinh nghiệm','Vì Drifting Model chỉ hoạt động với dữ liệu dạng văn bản, giống downscaling xử lý text','Vì downscaling và Drifting đều cần đúng 62 lượt chạy mô hình để huấn luyện'],
    'NOTE lập luận: downscaling (biến trường thô GCM/CMIP6 thành trường chi tiết RCM) là một phép pushforward — cùng cấu trúc toán học q=f#p mà Drifting Model nhắm tới, chỉ khác "miền ứng dụng" (khí hậu thay vì ảnh tự nhiên).',level=1,topic='Bai-toan-goc')
B.add('Lợi thế thực tế quan trọng nhất của việc dùng Drifting Model thay thế 1 phần pipeline RCM, theo NOTE, là gì?',
    'Sau khi huấn luyện xong trên 62 mô phỏng RCM đã có, Drifting Model inference chỉ cần 1 bước mạng neural — không cần chạy lại RCM (tốn nhiều tuần trên siêu máy tính) cho mỗi ensemble member mới',
    ['Drifting Model cho kết quả chính xác tuyệt đối 100%, không có sai số nào','Drifting Model không cần bất kỳ dữ liệu huấn luyện nào, học hoàn toàn từ số 0','Drifting Model giúp loại bỏ hoàn toàn nhu cầu dùng CMIP6 làm input'],
    'NOTE nhấn mạnh lợi thế chi phí tính toán: bài báo gốc đã tốn kém chạy 62 mô phỏng RCM (nhiều tuần/lượt trên HPC) — nếu Drifting Model học được ánh xạ từ các mô phỏng này, việc sinh thêm ensemble member mới chỉ cần 1 lần forward pass, rẻ hơn RẤT nhiều so với chạy lại RCM.',level=1,topic='Loi-ich')
B.add('Phát hiện "các mô phỏng cùng họ RCM có cấu trúc sai lệch (bias) giống nhau" của paper #2 được NOTE liên hệ thế nào với Drifting Model?',
    'Đây là lý do để thử Drifting: nếu học được mapping thay vì chạy lại đúng RCM cụ thể, có thể tạo ensemble members đa dạng hơn (giảm phụ thuộc cấu hình RCM cụ thể) với chi phí thấp hơn',
    ['Phát hiện này cho thấy Drifting Model hoàn toàn không áp dụng được cho bài toán này','Phát hiện này không liên quan gì đến thiết kế mở rộng, chỉ là chi tiết phụ','Phát hiện này chứng minh chỉ cần dùng đúng 1 RCM duy nhất là đủ, không cần ensemble'],
    'NOTE chỉ ra: vì các RCM cùng họ chia sẻ bias hệ thống (hạn chế của paper gốc), một mapping học được (Drifting) có thể tạo đa dạng ensemble mà KHÔNG bị ràng buộc vào bias riêng của 1 cấu hình RCM cụ thể — một hướng giảm phụ thuộc cấu trúc mô hình.',level=2,topic='Lien-he-thiet-ke')
B.add('Vùng địa lý nào được NOTE xác định là "test case khó và có giá trị khoa học nhất" để đánh giá Drifting Model so với RCM truyền thống?',
    'Maritime Continent (vùng quần đảo Đông Nam Á) — nơi biến thiên không gian mưa lớn khiến RCM truyền thống khó mô phỏng nhất',
    ['Cao nguyên Tây Tạng — vùng núi cao nhất châu Á','Sa mạc Sahara — vùng khô hạn nhất thế giới','Bắc Cực — vùng có biến đổi khí hậu nhanh nhất toàn cầu'],
    'Paper #2 (gốc) đã chỉ ra Maritime Continent là vùng khó mô phỏng nhất do biến thiên không gian mưa lớn (đảo, eo biển hẹp); NOTE xác định đây chính là test case có giá trị khoa học cao nhất để xem Drifting Model có vượt được hạn chế này không.',level=2,topic='Test-case')
B.add('"Network f" trong thiết kế Drifting mở rộng cho downscaling CORDEX-SEA được NOTE đề xuất dùng kiến trúc nào làm backbone?',
    'U-Net hoặc Vision Transformer, thay cho kiến trúc ảnh tự nhiên của paper gốc',
    ['Chỉ dùng 1 lớp tuyến tính đơn giản duy nhất, không có kiến trúc deep learning nào','Buộc phải dùng chính xác kiến trúc ảnh ImageNet của paper gốc, không được thay đổi','Cây quyết định (decision tree), không dùng mạng neural'],
    'NOTE đề xuất network f có kiến trúc 1-pass (không lặp, giống paper gốc) nhưng đổi backbone phù hợp dữ liệu khí hậu dạng lưới không gian: U-Net hoặc Vision Transformer, thay cho kiến trúc tối ưu cho ảnh tự nhiên (ImageNet) của paper Drifting gốc.',level=2,topic='Kien-truc')
B.add('Việc cần làm "trước khi code" được NOTE liệt kê cho hướng Drifting-CORDEX bao gồm bước nào?',
    'Trích xuất bộ 62 (hoặc 15 đã qua benchmark) mô phỏng từ Zenodo records công bố kèm bài, và xác định đúng cặp input-output theo config đã benchmark (tránh trộn lẫn các RCM có bias khác hệ thống)',
    ['Không cần làm gì thêm, có thể code ngay lập tức mà không cần dữ liệu','Phải tự chạy lại toàn bộ 62 mô phỏng RCM từ đầu trên máy cá nhân','Phải chờ paper #2 công bố phiên bản mới trước khi bắt đầu'],
    'NOTE liệt kê rõ các bước chuẩn bị: lấy dữ liệu từ Zenodo (đã công bố kèm bài, không cần tự chạy RCM), xác định đúng cặp dữ liệu theo config đã benchmark, và trao đổi với đồng tác giả (thầy Thành) về khả năng tiếp cận dữ liệu/code gốc trước khi downscale lại.',level=1,topic='Viec-can-lam')
B.add('Case-study WBGT (iVCEES 2025, Nguyen-Le et al.) dùng nguồn dữ liệu đầu vào nào?',
    'CHÍNH dữ liệu CORDEX-SEA/CMIP6 downscaled — cùng nguồn với bài #2 của dự án',['Dữ liệu trạm quan trắc nhiệt độ duy nhất, không liên quan CORDEX','ERA5 toàn cầu, độc lập hoàn toàn với bài #2','Dữ liệu vệ tinh MODIS độ phân giải 1km'],
    'Case-study này dùng chính dữ liệu CORDEX-SEA/CMIP6 downscaled (cùng nguồn với bài #2 trong dự án) kết hợp mô hình WBGT vật lý — một ví dụ thật cho thấy nhóm nghiên cứu đã tự mở rộng downscaling sang biến dẫn xuất khác ngoài nhiệt độ/mưa thô.',level=1,topic='Case-study-WBGT')
B.add('Theo case-study WBGT, dưới kịch bản SSP5-8.5 ở far-future, vùng Đồng bằng sông Hồng/Mekong có thể cần bao nhiêu ngày/năm nghỉ 75%/giờ lao động ngoài trời?',
    '240–270 ngày/năm',['24–27 ngày/năm','2–3 ngày/năm','365 ngày/năm (toàn bộ năm)'],
    'Kết quả thật được báo cáo trong abstract: 240-270 ngày/năm dưới SSP5-8.5 ở far-future — một con số minh hoạ mức độ nghiêm trọng của heat stress chiếu theo downscaling CMIP6, đã verify qua cả text lẫn render hình Figure 1 (10 bản đồ con a-j).',level=2,topic='Case-study-WBGT')
B.add('Vì sao luận văn Nguyen Huy Hoang (dự báo mưa 3 điểm) KHÔNG thể so sánh trực tiếp 1-1 với bài toán downscaling trường lưới của bài #2?',
    'Vì khác quy mô không gian: luận văn dự báo mưa tại 3 ĐIỂM cố định (point-based), còn bài #2/thiết kế Drifting nhắm tới downscaling toàn TRƯỜNG LƯỚI không gian',['Vì luận văn dùng ngôn ngữ lập trình khác (R thay vì Python)','Vì luận văn không dùng dữ liệu Việt Nam','Vì luận văn chỉ dự báo 1 bước thời gian duy nhất'],
    'Luận văn Hoang dự báo mưa tại 3 điểm/patch 3×3 cố định — khác hẳn quy mô "toàn trường không gian SEA" mà bài #2/Drifting nhắm tới. Vai trò của nó trong module này là BASELINE tham khảo (cùng trường, cùng thầy hướng dẫn, dữ liệu Việt Nam thật), không phải đối thủ so sánh trực tiếp.',level=2,topic='Thesis-baseline')
B.add('Vì sao loss B-MSE/B-MAE dùng trọng số TĂNG DẦN theo ngưỡng mưa (1, 2.5, 10, 50) thay vì trọng số đều?',
    'Vì dữ liệu mưa lệch phân phối nặng (đa số ngày không mưa/mưa nhẹ) — nếu trọng số đều, MSE trần sẽ bị chi phối bởi đa số "dễ đoán", bỏ qua đúng sự kiện cực đoan hiếm nhưng quan trọng',['Vì trọng số cao hơn luôn làm mô hình train nhanh hơn','Vì đây là yêu cầu bắt buộc của framework PyTorch','Vì trọng số đều sẽ gây lỗi runtime khi tính gradient'],
    'Trọng số tăng dần theo ngưỡng mưa (w=1,2.5,10,50) ép mô hình chú ý nhiều hơn tới các mức mưa hiếm/cực đoan — nếu không, MSE trần chủ yếu tối ưu cho đa số "ngày không mưa", một bài học thiết kế loss áp dụng được cho mọi mô hình khí hậu lệch phân phối, kể cả QRC/Drifting.',level=2,topic='Loss-Metrics')
B.add('Trong tổng loss đa nhiệm L = λ_cls·L_cls + λ_reg·L_reg của luận văn Hoang, vì sao λ_cls (800) lớn hơn rất nhiều λ_reg (0.1)?',
    'Vì 2 loss khác thang đo hoàn toàn (L_reg tính trên mm thật, L_cls tính trên log-probability) — nếu không cân bằng, loss hồi quy sẽ lấn át hoàn toàn, mô hình bỏ qua nhiệm vụ phân loại',['Vì phân loại luôn quan trọng hơn hồi quy trong mọi bài toán','Vì đây là giá trị mặc định của PyTorch, không thể đổi','Vì λ_cls phải luôn lớn hơn 1000 lần λ_reg theo quy ước chuẩn'],
    'Hai nhánh loss (hồi quy mm thật vs. phân loại log-probability) có thang giá trị rất khác nhau — λ_cls=800/λ_reg=0.1 được DÒ BẰNG THỰC NGHIỆM để cân bằng đóng góp gradient từ cả 2 nhánh, không phải một con số tuỳ ý hay quy ước cố định.',level=3,topic='Loss-Metrics')
B.add('CSI (Critical Success Index) khác gì so với chỉ dùng riêng POD hoặc riêng FAR?',
    'CSI gộp CẢ 3 loại kết quả (Hit, Miss, False Alarm) vào 1 công thức duy nhất: Hit/(Hit+Miss+FalseAlarm) — tổng hợp cả khả năng phát hiện lẫn khả năng tránh báo nhầm',['CSI chỉ là tên gọi khác của POD, giá trị luôn bằng nhau','CSI chỉ đo tốc độ tính toán của mô hình, không liên quan độ chính xác','CSI chỉ áp dụng được cho bài toán hồi quy, không áp dụng phân loại sự kiện'],
    'POD chỉ nhìn Hit/Miss (bỏ qua báo nhầm); FAR chỉ nhìn Hit/FalseAlarm (bỏ qua bỏ sót) — CSI gộp cả 3 thành phần Hit, Miss, FalseAlarm vào 1 số duy nhất, nên phản ánh toàn diện hơn khi đánh giá một mô hình dự báo sự kiện (mưa/không mưa, cực đoan/không cực đoan).',level=2,topic='Loss-Metrics')
B.add('"Composite ranking" (luận văn Hoang dùng để chọn TCN là kiến trúc ổn định nhất) là phương pháp gì?',
    'Xếp hạng tổng hợp một mô hình qua NHIỀU metric cùng lúc (không chỉ dựa vào 1 con số duy nhất) để đưa ra kết luận công bằng hơn',['Chỉ dùng đúng 1 metric duy nhất là RMSE để xếp hạng','Xếp hạng dựa trên thời gian huấn luyện nhanh nhất','Xếp hạng theo thứ tự bảng chữ cái tên kiến trúc'],
    'Composite ranking là một PHƯƠNG PHÁP so sánh model công bằng: tổng hợp xếp hạng qua nhiều metric (RMSE, macro-F1, POD, CSI...) cùng lúc thay vì chỉ nhìn 1 con số — áp dụng được khi so sánh QRC/Drifting với baseline cổ điển sau này, tránh kết luận vội dựa trên 1 metric có thể gây hiểu lầm (xem bài học Macro-F1 ở trên).',level=2,topic='Loss-Metrics')

print('M5 added:',len(B.items))
balance_length(B.items)
print('AUDIT (after balance):',audit(B.items))

parts=[
 dict(title='Paper #1 + QRC: bài toán và hạn chế cũ',bullets=['Non-stationary ENSO-EASM','Composite analysis & hạn chế'],slides=[
   sl(callout('info','Bài toán cốt lõi (NOTE)','Quan hệ ENSO↔EASM KHÔNG DỪNG (non-stationary) theo thời gian — bị điều biến bởi PDO/VM (thang thời gian thập kỷ) trong khi ENSO biến đổi theo mùa/năm. Đây là dạng "điều biến phi tuyến giữa nhiều chuỗi khí hậu có thang thời gian khác nhau".')
    +callout('warn','Hạn chế của composite analysis gốc','(1) Giả định tuyến tính trong từng nhóm pha; (2) 165 năm chia 8 nhóm ⇒ mỗi nhóm chỉ còn ~15-25 năm dữ liệu — dữ liệu quá ít để học quan hệ phi tuyến phức tạp.'),
    'PHẦN 1 · Paper #1','Vì sao cần phương pháp mới hơn composite analysis'),
 ]),
 dict(title='Thiết kế QRC mở rộng cho paper #1',bullets=['3 kênh input','Explicit vs memory register','Baseline bắt buộc'],slides=[
   sl(table(['Thành phần thiết kế','Vai trò'],
      [['Explicit register (3 kênh)','ENSO (Niño3.4/ONI), PDO, VM — mỗi chỉ số 1 nhóm qubit riêng, giữ ký ức ngắn hạn tường minh'],
       ['Quantum memory register','Giữ "trạng thái điều biến" chậm (PDO/VM) — không cần tách pha rồi composite như bài gốc'],
       ['Readout','Hồi quy tuyến tính dự báo EASM index / mưa mùa hè, lead time 1-2 mùa'],
       ['Baseline bắt buộc','Composite/SVD gốc + ESN cổ điển (tách "lợi ích QRC" khỏi "lợi ích RC nói chung")']]),
    'PHẦN 2 · Thiết kế QRC','4 thành phần thiết kế (từ NOTE_hieu_va_mo_rong_QRC.md)',
    explain='Ý tưởng cốt lõi: để reservoir TỰ HỌC cách trộn 1 chuỗi nhanh (ENSO) với 2 chuỗi chậm (PDO, VM), thay vì nhà nghiên cứu phải tự tay chia 8 nhóm rồi phân tích riêng từng nhóm như bài gốc.'),
   sl(callout('warn','Việc chưa xong (trung thực)','Đây mới là THIẾT KẾ Ý TƯỞNG — NOTE gốc đánh dấu rõ 3 mục "chưa làm": (1) đọc Methods lấy chính xác công thức VM index + nguồn SST (HadISST hay ERSST?); (2) xác nhận train trên chuỗi liên tục 165 năm, không rời rạc hoá 8 nhóm; (3) liên hệ thầy Dũng/thầy Thành xin index đã xử lý sẵn.'),
    'PHẦN 2 · Thiết kế QRC','Checklist trước khi code (chưa hoàn thành)'),
   sl(diag('../../figures/m1_m5_enso/fig2_composite_pdo_vm.png','Fig. 2, Nguyen-Le & Ngo-Duc 2025, J. Climate','4 tổ hợp pha PDO×VM — chính là cấu trúc dữ liệu mà thiết kế QRC ở trên nhắm tới học trực tiếp, không rời rạc hoá'),
    'PHẦN 2 · Thiết kế QRC','Hình gốc: 4 tổ hợp pha PDO×VM cần học (xem lại từ M1)'),
 ]),
 dict(title='Paper #2 + Drifting: downscaling là 1 pushforward',bullets=['x_highres=f(x_lowres)','62 mô phỏng RCM có sẵn','Bias hệ thống theo họ RCM'],slides=[
   sl(formula('Downscaling như pushforward (NOTE)','x_highres = f(x_lowres)  hoặc  x_highres = f(ε | x_lowres)',
      [('x_lowres','trường CMIP6 thô (điều kiện/conditioning)'),('x_highres','trường độ phân giải cao, mục tiêu khớp RCM output thật'),('62 mô phỏng','đã có sẵn từ paper #2 — dùng làm "ground truth" huấn luyện, không cần chạy RCM lại sau khi train xong')]),
    'PHẦN 3 · Thiết kế Drifting','Downscaling = bài toán pushforward đúng dạng Drifting Model'),
   sl(diag('../../figures/m5_cordex/fig1_domain_map.png','Fig. 1, Nguyen et al. 2026, GMD 19(16)','Miền CORDEX-SEA (xanh lá) và miền mở rộng (xanh dương) dùng cho hầu hết mô phỏng CMIP6-downscaled'),
    'PHẦN 3 · Thiết kế Drifting','Hình gốc: miền không gian CORDEX-SEA'),
   sl(diag('../../figures/m5_cordex/table1_simulations.png','Table 1 (18/22 hàng đầu), Nguyen et al. 2026, GMD 19(16)','22 cấu hình RCM×GCM, mỗi hàng có thể chạy nhiều kịch bản SSP — tổng cộng paper báo cáo 62 mô phỏng (x/✓) qua 3 RCM (CCAM, HadGEM3-RA7, RegCM4/5)'),
    'PHẦN 3 · Thiết kế Drifting','Hình gốc: bảng danh sách mô phỏng (nguồn cặp input-output để train Drifting)'),
   sl(callout('good','Lợi ích chi phí tính toán','62 mô phỏng RCM (nhiều tuần/lượt trên HPC) dùng 1 LẦN để huấn luyện Drifting; sau đó sinh ensemble member mới chỉ cần 1 forward pass — rẻ hơn rất nhiều so với chạy lại RCM.')
    +callout('info','Vùng test khó nhất','Maritime Continent (quần đảo Đông Nam Á) — RCM truyền thống khó mô phỏng nhất do biến thiên không gian mưa lớn — NOTE xác định đây là test case giá trị khoa học cao nhất.'),
    'PHẦN 3 · Thiết kế Drifting','Lợi ích và test case ưu tiên'),
   sl(ul(['Network f: U-Net hoặc Vision Transformer (thay backbone ảnh tự nhiên của paper gốc)','Input: trường CMIP6 thô + conditioning (model ID, kịch bản phát thải)','Output: trường RCM (dùng 15 mô phỏng đã qua benchmark — "đáng tin cậy nhất")','Đánh giá: FID/CRPS/RMSE so với RCM thật, đặc biệt ở Maritime Continent'])
    +callout('warn','Việc chưa xong (trung thực)','Chưa trích xuất dữ liệu 62 mô phỏng từ Zenodo, chưa xác định cặp input-output đúng theo config benchmark, chưa liên hệ thầy Thành về khả năng tiếp cận dữ liệu/code gốc.'),
    'PHẦN 3 · Thiết kế Drifting','Kiến trúc cụ thể + checklist chưa hoàn thành'),
 ]),
 dict(title='Case-study thật #2: WBGT heat stress từ chính dữ liệu bài #2',bullets=['Cùng nguồn CORDEX-SEA/CMIP6','Biến dẫn xuất, không chỉ nhiệt độ/mưa thô','Baseline DL cần vượt qua'],slides=[
   sl('<p>Nguyen-Le, Trinh-Tuan, Nguyen-Xuan, Nguyen-Duy, Ngo-Duc (iVCEES 2025) — "Assessing Future Heat Stress in Vietnam using physically-based Wet-Bulb Globe Temperature..." — dùng <b>CHÍNH dữ liệu CORDEX-SEA/CMIP6 downscaled của bài #2</b>, kết hợp với mô hình WBGT vật lý để đánh giá heat stress tới 2100 theo 3 kịch bản SSP × 4 mức GWL.</p>'
    +callout('good','Kết quả thật','Đồng bằng sông Hồng/Mekong có thể lên tới 240–270 ngày/năm cần nghỉ 75%/giờ lao động ngoài trời dưới SSP5-8.5 ở far-future.'),
    'PHẦN 3bis · Case-study WBGT','Nhóm nghiên cứu đã tự mở rộng downscaling sang 1 biến dẫn xuất',
    explain='Đây gần như là một ví dụ ỨNG DỤNG THẬT của chính ý tưởng module này đang đề xuất: lấy output downscaling (nhiệt độ, độ ẩm) rồi tính tiếp 1 biến dẫn xuất khác (ở đây: WBGT, một chỉ số stress nhiệt vật lý) — đúng tinh thần "Drifting có thể sinh thêm biến khác ngoài nhiệt độ/mưa thô" mà thiết kế ở Phần 3 hướng tới, chỉ khác là ở đây họ dùng RCM dynamical thật, chưa phải Drifting.'),
   sl(diag('../../figures/m5_wbgt/fig1_wbgt_maps.png','Figure 1, Nguyen-Le et al., iVCEES 2025','(a) WBGT nền 1995-2014; (b-j) thay đổi dự báo theo NF/MF/FF × SSP1-2.6/2-4.5/5-8.5 — chỉ vẽ nơi khác biệt có ý nghĩa (p<0.05)'),
    'PHẦN 3bis · Case-study WBGT','Hình gốc: 10 bản đồ WBGT nền và dự báo'),
   sl(callout('warn','Vẫn là abstract hội nghị, không phải journal','iVCEES 2025 (ICISE Quy Nhơn) — proceedings hội nghị, KHÔNG gán quartile. Đã verify bằng cả text abstract lẫn render hình thật (Figure 1, 10 bản đồ con a-j) — khớp hoàn toàn với mô tả text, không phát hiện chi tiết lệch.')
    +callout('info','Gợi ý mở rộng cho Drifting','Nếu Drifting Model huấn luyện xong trên cặp CMIP6↔RCM, có thể thử sinh TRỰC TIẾP trường WBGT (thay vì chỉ nhiệt độ/mưa rồi tính WBGT riêng) — kiểm tra xem pushforward có giữ đúng quan hệ vật lý phi tuyến giữa nhiệt độ-độ ẩm-WBGT hay không, một bài kiểm tra khó hơn cho tính "physically-constrained" của Drifting.'),
    'PHẦN 3bis · Case-study WBGT','Ý nghĩa với hướng Drifting + nguồn trích dẫn'),
 ]),
 dict(title='Baseline Deep Learning cần vượt qua (nếu áp QRC/Drifting cho mưa)',bullets=['RNN/LSTM/GRU/TCN đã có kết quả thật','macro-F1 ≈ 0.25-0.33'],slides=[
   sl(callout('info','Luận văn Nguyen Huy Hoang (2026, USTH, GVHD Nguyễn Xuân Thành)','Đã so sánh RNN/LSTM/GRU/TCN cho dự báo mưa Việt Nam (VnGAD/VnCHIRPS/VnCMORPH, 3 điểm/vùng) — xem chi tiết đầy đủ ở Module 3. Macro-F1 ≈ 0.25-0.33, TCN nhỉnh hơn nhưng sát sao.')
    +callout('warn','Vai trò ở đây: baseline, không phải đối thủ trực tiếp','Luận văn này dự báo mưa tại 3 ĐIỂM cố định (point-based), khác quy mô không gian với bài toán downscaling trường lưới của bài #2 (M5) — KHÔNG so sánh trực tiếp 1-1 được. Nhưng nếu một ngày QRC/Drifting được áp dụng cho bài toán dự báo mưa ĐIỂM tương tự (không chỉ downscaling trường), đây là baseline DL cổ điển thật, cùng trường, cùng thầy hướng dẫn, cần vượt qua hoặc giải thích được vì sao không so sánh được.'),
    'PHẦN 3ter · Baseline cần vượt qua','Vì sao nhắc tới luận văn Nguyen Huy Hoang ở đây',
    explain='Đây là một baseline "hàng xóm" hữu ích hơn vì có hoàn cảnh giống dự án hiện tại (sinh viên USTH, dữ liệu Việt Nam, cùng nhóm nghiên cứu) — tốt hơn so với chỉ so GraphCast/Pangu-Weather (thế hệ 7, M7) vốn ở quy mô hoàn toàn khác.'),
 ]),
 dict(title='Đánh giá mô hình khí hậu dùng chung (cho cả QRC và Drifting)',bullets=['Loss xử lý mất cân bằng cực trị','POD/FAR/CSI/HSS, KGE','Bài học phương pháp luận'],slides=[
   sl('<p>Kiến thức NỀN TẢNG, không riêng 1 luận văn — rút ra từ phần Loss Function + Evaluation Metrics của Nguyen Huy Hoang (mục 3.1.6-3.1.7), áp dụng được cho MỌI mô hình dự báo khí hậu kể cả QRC/Drifting sau này.</p>'
    +formula('Loss có trọng số cho cực trị hiếm (B-MSE/B-MAE)','w = 1 (y&lt;2.5) | 2.5 (2.5≤y&lt;10) | 10 (10≤y&lt;50) | 50 (y≥50) [mm/ngày]<br>B-MSE = (1/N)Σ wₙ(ŷₙ−yₙ)² , &nbsp; B-MAE = (1/N)Σ wₙ|ŷₙ−yₙ|',
      [('wₙ','trọng số tăng dần theo ngưỡng mưa — ép mô hình chú ý sự kiện cực đoan hiếm'),('Tính trên mm thật','qua exp(ŷ_norm·σ+μ)−1, nghịch đảo phép biến đổi ln(1+x) lúc tiền xử lý')]),
    'PHẦN 4 · Đánh giá mô hình','Vì sao không thể dùng MSE trần cho dữ liệu khí hậu',
    explain='Dữ liệu khí hậu (mưa, cực đoan nhiệt...) lệch phân phối rất nặng: đa số ngày "không mưa/mưa nhẹ", sự kiện cực đoan hiếm nhưng quan trọng nhất. MSE trần sẽ bị chi phối bởi đa số "dễ đoán", bỏ qua đúng phần khó/quan trọng — bài học trực tiếp cho thiết kế loss khi huấn luyện QRC/Drifting trên dữ liệu khí hậu.'),
   sl(formula('Tổng loss đa nhiệm vụ (multi-task)','L = λ_cls·L_cls + λ_reg·L_reg , với λ_cls=800, λ_reg=0.1 (dò bằng thực nghiệm)',
      [('L_cls','cross-entropy có trọng số nghịch tần suất lớp: ωₖ = (Σⱼnⱼ)/(K·nₖ)'),('λ_cls ≫ λ_reg','bắt buộc vì 2 loss khác thang đo hoàn toàn (mm thật vs. log-probability) — không cân bằng thì loss hồi quy sẽ lấn át, mô hình bỏ qua nhiệm vụ phân loại')]),
    'PHẦN 4 · Đánh giá mô hình','Cân bằng multi-task loss — một chi tiết dễ bỏ sót'),
   sl(formula('Metric dạng sự kiện (nhị phân hoá theo ngưỡng τ)','POD = Hit/(Hit+Miss) &nbsp; FAR = FalseAlarm/(Hit+FalseAlarm) &nbsp; CSI = Hit/(Hit+Miss+FalseAlarm)',
      [('POD','Probability of Detection — phát hiện được bao nhiêu % sự kiện thật'),('FAR','False Alarm Ratio — bao nhiêu % cảnh báo là sai'),('CSI','Critical Success Index — gộp cả 2 loại lỗi thành 1 số'),('HSS','Heidke Skill Score — đo mức tốt hơn dự báo NGẪU NHIÊN bao nhiêu, không chỉ hơn 0')]),
    'PHẦN 4 · Đánh giá mô hình','Bộ metric dạng sự kiện: POD/FAR/CSI/HSS'),
   sl(formula('KGE (Kling-Gupta Efficiency) — metric hồi quy dùng rộng rãi trong thuỷ văn','KGE = 1 − √((r−1)² + (α−1)² + (β−1)²)',
      [('r','hệ số tương quan tuyến tính (hình dạng)'),('α','tỉ lệ độ biến thiên σ_model/σ_obs (biên độ dao động đúng không)'),('β','tỉ lệ thiên lệch μ_model/μ_obs (trung bình có lệch không)'),('Diễn giải hình học','khoảng cách Euclid (âm) từ điểm thực tế (r,α,β) tới điểm LÝ TƯỞNG (1,1,1) trong không gian 3 chiều')])
    +'<p>→ Thử trực tiếp cả 5 chỉ số này với số liệu của bạn ở <a href="../lab/index.html">trang Lab</a>, mục 4 "Bộ chỉ số đánh giá mô hình khí hậu".</p>',
    'PHẦN 4 · Đánh giá mô hình','KGE — một số đo, ba thành phần, một hình học trực quan'),
   sl(callout('warn','Bài học 1: Macro-F1 có thể GÂY HIỂU LẦM khi lớp mất cân bằng nặng','Trong luận văn, VnCMORPH "thắng" Macro-F1 ở vùng mưa nhiều không phải vì giỏi dự báo cực đoan, mà vì dự báo tốt lớp "không mưa" (lớp đa số, dễ đoán) — không bao giờ chỉ nhìn 1 con số tổng hợp mà không kiểm tra từng lớp riêng.')
    +callout('warn','Bài học 2: KGE âm = dấu hiệu thiên lệch hệ thống','Trong luận văn, KGE âm phản ánh đúng thực tế mô hình phóng đại mưa nhỏ, đánh giá thấp mưa cực đoan — một con số âm không chỉ là "điểm kém", mà CHỈ RÕ loại lỗi cụ thể qua việc tách r/α/β.'),
    'PHẦN 4 · Đánh giá mô hình','2 bài học phương pháp luận (giữ nguyên từ Discussion của luận văn)'),
   sl(callout('bad','Bài học 3: nội suy IDW khi đồng bộ lưới có thể làm MƯỢT dữ liệu — liên quan trực tiếp bài #2','Luận văn ghi nhận: nội suy IDW khi đồng bộ lưới CHIRPS/CMORPH về lưới VnGAD góp phần khiến 2 dataset vệ tinh kém hơn ở phát hiện cực đoan (làm mượt, mất chi tiết). Cảnh báo trực tiếp cho bài #2 (CORDEX-SEA, M5 Phần 3): MỌI bước hài hoà lưới (regrid) giữa các RCM/GCM đều có rủi ro tương tự — cần kiểm tra riêng ảnh hưởng tới các chỉ số cực đoan, không chỉ trung bình.'),
    'PHẦN 4 · Đánh giá mô hình','Bài học 3: rủi ro của bước regrid/nội suy lưới'),
 ]),
 dict(title='Sơ đồ pipeline tổng hợp',bullets=['QRC-ENSO','Drifting-CORDEX'],slides=[
   sl(diag('../../diagrams/m5_pipeline.svg','Sơ đồ tự vẽ, tổng hợp từ 2 NOTE thiết kế','5 bước mỗi hướng — xem chi tiết từng bước ở Phần 2 (QRC) và Phần 3 (Drifting) phía trên'),
    'PHẦN 5 · Pipeline','2 luồng thiết kế song song: QRC cho ENSO-EASM, Drifting cho CORDEX-SEA'),
 ]),
 dict(title='References',bullets=['Hình đã dùng trong module này'],slides=[
   sl(ul(['Fig. 2 — Nguyen-Le, D. & Ngo-Duc, T. (2025). <i>Journal of Climate</i>, 38(20), 5655–5670. DOI: 10.1175/JCLI-D-24-0626.1. Trang 5657.',
          'Fig. 1 & Table 1 — Nguyen, P. L. et al. (2026). "The CMIP6-downscaled CORDEX-Southeast Asia (SEA) ensemble." <i>Geoscientific Model Development</i>, 19(16), 7653–7685. DOI: 10.5194/gmd-19-7653-2026. Trang 7655–7656.',
          'Sơ đồ pipeline (M5): tự vẽ, tổng hợp 2 thiết kế từ NOTE_hieu_va_mo_rong_QRC.md và NOTE_hieu_va_mo_rong_Drifting.md — không phải hình trích từ paper.',
          'Case-study WBGT — Nguyen-Le, D., Trinh-Tuan, L., Nguyen-Xuan, T., Nguyen-Duy, T., Ngo-Duc, T. "Assessing Future Heat Stress in Vietnam using physically-based Wet-Bulb Globe Temperature..." iVCEES 2025 (ICISE Quy Nhơn). Abstract hội nghị — không có quartile.',
          'Baseline DL — Nguyen Huy Hoang (2440040). "Precipitation Estimation by Leveraging Deep Learning Method." Luận văn thạc sĩ USTH, GVHD TS Nguyễn Xuân Thành, 2026. Luận văn — không có quartile.']),
    'PHẦN 6 · References','Nguồn hình ảnh'),
 ]),
]

quiz=B.items
module_page('m5','05-ung-dung-mo-rong-2-bai-bao',
  title='M5 · Ứng dụng mở rộng: QRC cho paper #1, Drifting cho paper #2',
  subtitle='Dựng từ thiết kế đã có sẵn trong NOTE_hieu_va_mo_rong_QRC.md và NOTE_hieu_va_mo_rong_Drifting.md',
  source=SRC, status=f'HOÀN CHỈNH — {len(quiz)} câu quiz, dùng lại nguyên thiết kế đã có, không tự nghĩ lại',
  parts=parts, quiz_items=quiz,
  notes='<h2>Ghi chú</h2><p>Toàn bộ nội dung module này lấy TRỰC TIẾP từ 2 file NOTE đã có sẵn trong dự án (không tự thiết kế lại từ đầu). Cả 2 thiết kế đều còn ở mức Ý TƯỞNG — chưa code, chưa chạy benchmark — các checklist "việc chưa xong" được giữ nguyên trung thực trong slide, không che giấu.</p>')
print('Module 5 xong.')
