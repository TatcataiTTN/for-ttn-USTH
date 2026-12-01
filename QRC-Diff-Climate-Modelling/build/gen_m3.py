# -*- coding: utf-8 -*-
import sys,os
sys.path.insert(0,os.path.dirname(__file__))
from hx import *
from qcore import Bank, audit, balance_length
from sitelib import module_page

B=Bank('m3',seed=3)
SRC='Jaeger (2001, ESN), Maass et al. (2002, LSM), Fujii & Nakajima (2017, QRC) — lịch sử ngành, đối chiếu kiến trúc spin-chain đã học ở M2 (Ramon-Escandell et al. 2026, arXiv:2608.28440v1)'

B.add('Năm 2001, Herbert Jaeger đề xuất Echo State Network để giải quyết vấn đề gì của RNN?',
    'Vanishing/exploding gradient khi lan truyền ngược qua nhiều bước thời gian (BPTT)',
    ['Thiếu dữ liệu huấn luyện đủ lớn cho RNN','Chi phí lưu trữ RAM khi huấn luyện RNN trên GPU','Không có framework phần mềm nào hỗ trợ RNN khi đó'],
    'ESN (Jaeger 2001) né hoàn toàn backpropagation through time: giữ 1 "reservoir" ngẫu nhiên CỐ ĐỊNH, chỉ huấn luyện 1 lớp readout tuyến tính bằng hồi quy — loại bỏ vanishing gradient vì reservoir không bao giờ nhận gradient.',level=1,topic='ESN')
B.add('Liquid State Machine (Maass, Natschläger & Markram, 2002) khác ESN ở điểm nào về "chất liệu" reservoir?',
    'LSM dùng mạng nơ-ron xung (spiking neural network) sinh học làm reservoir, còn ESN dùng mạng nơ-ron hồi quy liên tục (continuous-valued)',
    ['LSM không có readout, chỉ có reservoir đơn thuần','LSM chỉ xử lý được ảnh tĩnh, không xử lý chuỗi thời gian','LSM yêu cầu huấn luyện toàn bộ reservoir bằng gradient descent'],
    'LSM và ESN ra đời độc lập năm 2001-2002, hội tụ về cùng 1 nguyên lý chung (reservoir cố định + readout tuyến tính) nhưng từ 2 xuất phát khác nhau: LSM lấy cảm hứng sinh học (neuron xung), ESN lấy cảm hứng kỹ thuật (mạng hồi quy liên tục) — cả 2 cùng đặt nền cho thuật ngữ chung "Reservoir Computing".',level=1,topic='LSM')
B.add('"Echo state property" là điều kiện gì đối với một reservoir?',
    'Trạng thái reservoir phải hội tụ về cùng 1 quỹ đạo, bất kể trạng thái khởi tạo ban đầu, miễn là input giống nhau đủ lâu',
    ['Reservoir phải có đúng 100 neuron để hoạt động ổn định','Reservoir phải được huấn luyện bằng gradient trước khi dùng readout','Reservoir phải chỉ nhận input nhị phân 0/1, không nhận giá trị liên tục'],
    'Echo state property đảm bảo reservoir "quên" được điều kiện khởi tạo tuỳ ý của nó — nếu không có tính chất này, output sẽ phụ thuộc vào trạng thái ban đầu ngẫu nhiên thay vì chỉ phụ thuộc vào input, khiến reservoir vô dụng cho việc huấn luyện 1 readout chung.',level=2,topic='Theory')
B.add('Vì sao "fading memory" (trí nhớ phai dần) là điều kiện CẦN cho một reservoir tốt, không phải "nhớ mãi mãi"?',
    'Vì nếu reservoir nhớ mãi mọi input cũ (không suy giảm), nó sẽ không phân biệt được trạng thái hiện tại với quá khứ xa, mất khả năng phản ứng với input mới',
    ['Vì phần cứng máy tính không đủ RAM để lưu trữ vĩnh viễn','Vì luật pháp về bảo mật dữ liệu yêu cầu xoá dữ liệu cũ','Vì "nhớ mãi mãi" chỉ khả thi với reservoir lượng tử, không khả thi với reservoir cổ điển'],
    'Một reservoir lý tưởng cần suy giảm ảnh hưởng input cũ dần (không đột ngột, không vĩnh viễn) — đây là sự cân bằng giữa "nhớ đủ để hữu ích" và "không bị kẹt vào quá khứ", khác hẳn lý do kỹ thuật về phần cứng.',level=2,topic='Theory')
B.add('Fujii & Nakajima (2017) đề xuất Quantum Reservoir Computing dựa trên ý tưởng gì?',
    'Thay reservoir cổ điển (mạng nơ-ron ngẫu nhiên) bằng một hệ lượng tử nhiều hạt tiến hoá unitary, giữ nguyên nguyên tắc "chỉ huấn luyện readout"',
    ['Thay readout tuyến tính bằng 1 mạng nơ-ron sâu nhiều lớp','Bỏ hoàn toàn khái niệm reservoir, chỉ dùng thuật toán lượng tử thuần','Dùng máy tính lượng tử để tăng tốc huấn luyện gradient của RNN cổ điển'],
    'QRC (Fujii & Nakajima 2017) là bước chuyển trực tiếp từ ESN/LSM: giữ đúng triết lý "reservoir cố định, chỉ train readout", nhưng thay "chất liệu" reservoir từ mạng nơ-ron cổ điển sang một hệ lượng tử N qubit tiến hoá theo động lực unitary, không gian trạng thái 2^N chiều.',level=1,topic='QRC-origin')
B.add('Kiến trúc spin-chain tunable memory đã học ở Module 2 (Ramon-Escandell et al. 2026) phát triển THÊM gì so với QRC gốc của Fujii & Nakajima (2017)?',
    'Thêm khả năng điều chỉnh (tunable) tỉ lệ giữa trí nhớ tường minh (explicit register) và trí nhớ lượng tử ngầm (quantum memory register) bằng cách thay đổi độ dài mã hoá lại w',
    ['Thay hoàn toàn mô hình Ising bằng mô hình Heisenberg','Loại bỏ readout tuyến tính, dùng readout phi tuyến sâu','Chuyển từ reservoir lượng tử về lại reservoir cổ điển hoàn toàn'],
    'Đây là điểm nối tiếp trực tiếp giữa M2 và M3: QRC gốc (2017) đã có ý tưởng "reservoir lượng tử", còn paper ở M2 (2026) đóng góp thêm cơ chế TUNABLE — cho phép đánh đổi linh hoạt giữa 2 dạng trí nhớ tại CÙNG kích thước hệ N, thống nhất luôn QRC và QELM vào 1 kiến trúc.',level=3,topic='Lien-ket-M2')
B.add('Dạng bài toán vật lý cổ điển nào đã dùng Reservoir Computing TRƯỚC khi có QRC (ví dụ gợi ý từ tên "Reservoir Computing trong vật lý")?',
    'Dự báo chuỗi thời gian hỗn loạn (chaotic time-series), ví dụ hệ Lorenz-63, dao động phi tuyến',
    ['Phân loại ảnh y tế 2 chiều tĩnh','Giải phương trình đại số tuyến tính thuần','Mô phỏng Monte Carlo cho bài toán tổ hợp rời rạc'],
    'RC cổ điển (ESN) được áp dụng rộng cho các hệ động lực hỗn loạn/phi tuyến (Lorenz-63, laser chaotic...) từ trước khi QRC ra đời — đây chính là lý do RC (cả cổ điển và lượng tử) phù hợp tự nhiên với chuỗi khí hậu ENSO/PDO có đặc tính chaotic tương tự.',level=2,topic='RC-physics')
B.add('Luận văn Nguyen Huy Hoang (2026, USTH, GVHD Nguyễn Xuân Thành) so sánh RNN/LSTM/GRU/TCN cho bài toán mưa Việt Nam — 4 kiến trúc này có cùng nguyên tắc huấn luyện với ESN/QRC không?',
    'Không — cả 4 đều train bằng gradient descent (backpropagation), khác hẳn nguyên tắc "reservoir cố định, chỉ train readout" của ESN/QRC',['Có — cả 4 đều dùng reservoir cố định giống hệt ESN','Có — TCN cụ thể dùng đúng kiến trúc spin-chain của QRC','Không thể so sánh vì TCN không xử lý được dữ liệu chuỗi thời gian'],
    'RNN/LSTM/GRU/TCN trong luận văn này đại diện cho nhánh "giải vanishing gradient bằng kiến trúc/cổng, vẫn train toàn bộ mạng bằng gradient" — khác hẳn nhánh ESN→QRC mà module này tập trung dạy, vốn giải vấn đề đó bằng cách KHÔNG train phần reservoir. Đây là lý do ví dụ này có giá trị: nó làm rõ ranh giới giữa 2 cách tiếp cận.',level=2,topic='Thesis-Hoang')
B.add('Kết quả macro-F1 (phân loại 5 mức mưa) của cả 4 kiến trúc trong luận văn Nguyen Huy Hoang nằm trong khoảng nào?',
    '≈ 0.25–0.33, TCN nhỉnh hơn nhưng sát sao',['≈ 0.85–0.95, gần như hoàn hảo','≈ 0.01–0.05, gần như ngẫu nhiên hoàn toàn','Không đo được macro-F1 vì bài toán chỉ có hồi quy, không có phân loại'],
    'Kết quả thật ghi trong luận văn: macro-F1 khoảng 0.25-0.33 trên cả 4 kiến trúc, nhất quán với quy mô model nhỏ (hidden=32) và dữ liệu ít (chỉ 3 điểm/patch 3×3) — không phải dấu hiệu lỗi, mà phản ánh đúng giới hạn thiết kế.',level=1,topic='Thesis-Hoang')
B.add('Vì sao dataset "VnGAD" dùng trong luận văn Nguyen Huy Hoang được đánh dấu cảnh báo (⚠️) khác với VnCHIRPS/VnCMORPH?',
    'VnGAD không có bất kỳ trích dẫn nguồn nào trong toàn văn luận văn — khác hẳn VnCHIRPS/VnCMORPH (có nguồn gốc rõ từ CHIRPS/CMORPH công khai) và khác cả dataset VNPu cùng luận văn (có trích dẫn [17])',['VnGAD có độ phân giải thấp hơn hẳn 2 dataset còn lại','VnGAD chỉ phủ 1 tỉnh duy nhất, không phủ toàn Việt Nam','VnGAD là dataset duy nhất có code công khai kèm theo'],
    'Đây là một suy luận gián tiếp (absence of evidence), không phải xác nhận chắc chắn "không công khai" — nhưng việc THIẾU trích dẫn trong khi mọi dataset khác đều có số tham chiếu [n] là một tín hiệu đáng chú ý, được giữ nguyên làm flag trung thực khi đưa vào hệ thống này.',level=2,topic='Thesis-Hoang')

print('M3 added:',len(B.items))
balance_length(B.items)
print('AUDIT (after balance):',audit(B.items))

parts=[
 dict(title='Vấn đề của RNN cổ điển',bullets=['BPTT','Vanishing/exploding gradient'],slides=[
   sl(ul(['RNN huấn luyện bằng backpropagation through time (BPTT): lan truyền gradient ngược qua MỌI bước thời gian','Chuỗi dài → gradient nhân lặp lại nhiều lần → tiến về 0 (vanishing) hoặc bùng nổ (exploding)','Hệ quả: RNN cổ điển khó học được quan hệ phụ thuộc xa (long-range dependency)']),
    'PHẦN 1 · Vấn đề gốc','Vì sao RNN cổ điển khó huấn luyện với chuỗi dài',
    explain='Hình dung: mỗi bước thời gian là 1 lớp mạng. Chuỗi 1000 bước ≈ mạng 1000 lớp — lan truyền gradient qua 1000 lớp liên tiếp hầu như luôn làm gradient "chết" hoặc "nổ" nếu không có kỹ thuật đặc biệt (LSTM/GRU cũng chỉ giảm nhẹ vấn đề, không loại bỏ hoàn toàn).'),
 ]),
 dict(title='Reservoir Computing ra đời: ESN & LSM',bullets=['Jaeger 2001','Maass 2002','Nguyên tắc chung'],slides=[
   sl(table(['','Echo State Network (Jaeger, 2001)','Liquid State Machine (Maass, 2002)'],
      [['Chất liệu reservoir','Mạng nơ-ron hồi quy liên tục, trọng số ngẫu nhiên cố định','Mạng nơ-ron xung (spiking), lấy cảm hứng sinh học'],
       ['Huấn luyện','Chỉ readout, bằng hồi quy tuyến tính (ridge regression)','Chỉ readout, tương tự ESN'],
       ['Nguyên tắc chung','"Reservoir cố định + readout tuyến tính" → tránh BPTT hoàn toàn','Giống ESN']]),
    'PHẦN 2 · ESN & LSM','Hai dòng độc lập, cùng hội tụ về 1 nguyên lý',
    explain='Điều thú vị: 2 nhóm nghiên cứu độc lập (kỹ thuật vs sinh học) cùng phát hiện ra ý tưởng giống nhau trong vòng 1 năm — dấu hiệu cho thấy đây là một nguyên lý toán học sâu, không phải trùng hợp.'),
   sl(formula('Hai điều kiện lý thuyết nền tảng','Echo state property + Fading memory',
      [('Echo State Property','trạng thái hội tụ về 1 quỹ đạo bất kể khởi tạo, khi input giống nhau đủ lâu'),('Fading memory','ảnh hưởng input cũ suy giảm dần — không mất ngay, không tồn tại vĩnh viễn')]),
    'PHẦN 2 · ESN & LSM','Điều kiện để reservoir "đáng tin cậy"'),
 ]),
 dict(title='Từ RC cổ điển trong vật lý tới QRC',bullets=['RC cho hệ chaotic','QRC (Fujii & Nakajima 2017)','Nối tiếp sang M2'],slides=[
   sl('<p>Trước QRC, Reservoir Computing cổ điển đã được dùng rộng rãi để dự báo các hệ ĐỘNG LỰC HỖN LOẠN trong vật lý (Lorenz-63, dao động phi tuyến, laser chaotic...) — cùng một lớp bài toán "time-series có trí nhớ, phi tuyến, nhạy điều kiện ban đầu" mà sau này QRC và cả chuỗi khí hậu ENSO/PDO (Module 1) đều thuộc về.</p>'
    +callout('good','Fujii & Nakajima (2017)','Thay "chất liệu" reservoir từ mạng nơ-ron cổ điển sang hệ lượng tử N qubit tiến hoá unitary — giữ NGUYÊN nguyên tắc "chỉ train readout", chỉ đổi không gian trạng thái từ N chiều (cổ điển) sang 2^N chiều (lượng tử).'),
    'PHẦN 3 · QRC','RC cổ điển trong vật lý → QRC lượng tử'),
   sl(diag('../../diagrams/rc_lineage.svg','Dòng lịch sử Reservoir Computing','RNN/BPTT (vấn đề) → ESN/LSM (2001-02) → fading memory (lý thuyết) → QRC (2017) → spin-chain tunable (2026, Module 2)')
    +callout('info','Nối tiếp Module 2','Kiến trúc spin-chain explicit/memory register đã học ở M2 (Ramon-Escandell 2026) là điểm MỚI NHẤT của dòng lịch sử này: thống nhất QRC và QELM vào 1 kiến trúc tunable — không lặp lại chi tiết Hamiltonian ở đây, xem lại M2.'),
    'PHẦN 3 · QRC','Sơ đồ dòng lịch sử đầy đủ (xem M2 để biết chi tiết Hamiltonian)'),
 ]),
 dict(title='Ví dụ thật cùng trường: 4 kiến trúc trên bài toán mưa Việt Nam',bullets=['RNN vs LSTM vs GRU vs TCN','Kết quả thật, cùng thầy hướng dẫn','Hạn chế trung thực'],slides=[
   sl('<p>Luận văn thạc sĩ USTH "Precipitation Estimation by Leveraging Deep Learning Method" (Nguyen Huy Hoang, 2440040, 2026) — <b>giảng viên hướng dẫn: TS Nguyễn Xuân Thành</b> (1 trong 3 thầy của dự án) — so sánh TRỰC TIẾP 4 kiến trúc chuỗi mà phần lịch sử trên vừa trình bày (RNN, LSTM, GRU) cộng thêm TCN, trên cùng 1 bài toán dự báo mưa Việt Nam.</p>'
    +table(['Kiến trúc','Cấu hình','Vai trò trong dòng lịch sử M3'],
      [['RNN','hidden=32, 1 layer','Điểm xuất phát — gặp vanishing gradient khi chuỗi dài'],
       ['LSTM','hidden=32, 1 layer','Giải pháp cổng (gate) cho vanishing gradient, KHÁC hướng ESN/QRC (vẫn train bằng gradient)'],
       ['GRU','hidden=32, 1 layer','Biến thể gọn hơn LSTM, cùng họ "giải bằng gate" chứ không phải "giải bằng reservoir cố định"'],
       ['TCN','causal dilated conv, kernel=3, 2 layer, residual','Hướng khác hẳn: convolution nhân quả thay vì hồi quy — không thuộc họ RNN/ESN/QRC nhưng là baseline mạnh đáng so sánh']]),
    'PHẦN 4 · Ví dụ thật','Luận văn Nguyen Huy Hoang (2026) — so sánh 4 kiến trúc chuỗi',
    explain='Đây KHÔNG phải QRC — cả 4 kiến trúc này đều là mạng nơ-ron cổ điển train bằng gradient (khác hẳn nguyên tắc "reservoir cố định" của ESN/QRC đã học ở Phần 1-3). Giá trị của ví dụ này là làm RÕ: "lịch sử RNN→LSTM→GRU" (giải vanishing gradient bằng cổng) là một nhánh phát triển SONG SONG, KHÁC với nhánh "giải vanishing gradient bằng reservoir cố định" (ESN→QRC) mà module này tập trung vào.'),
   sl(diag('../../figures/m3_thesis/fig3_9_architecture.png','Figure 3.9, Nguyen Huy Hoang (2026), trang 16','Input (B,7,1,3,3) → flatten+Linear+LeakyReLU → RNN/LSTM/GRU/TCN → feature vector → multi-task head (regression + classification)'),
    'PHẦN 4 · Ví dụ thật','Hình gốc: kiến trúc multi-task dùng chung cho cả 4 mô hình'),
   sl(table(['Dataset','Nguồn','Độ phủ thời gian','Công khai?'],
      [['VnGAD','Nội bộ nhóm REMOSAT/USTH (nghi vấn)','1961-2023, lưới 0.25°, 61×31 điểm','⚠️ KHÔNG thấy trích dẫn nguồn trong luận văn — khác hẳn các dataset khác đều có số tham chiếu'],
       ['VnCHIRPS','Crop+regrid từ CHIRPS (UCSB Climate Hazards Center)','1981-2025, 0.25°','✅ Công khai (CHIRPS gốc)'],
       ['VnCMORPH','Crop+regrid từ CMORPH (NOAA CPC)','1998-2025, 0.25°','✅ Công khai (CMORPH gốc)']]),
    'PHẦN 4 · Ví dụ thật','3 dataset mưa lưới Việt Nam dùng trong luận văn',
    explain='Flag quan trọng được giữ nguyên từ đánh giá gốc: VnGAD không có trích dẫn nào trong toàn văn — nhiều khả năng là sản phẩm nội bộ nhóm, CHƯA xác nhận công khai hay không (suy luận gián tiếp từ việc thiếu trích dẫn, không phải xác nhận chắc chắn).'),
   sl(diag('../../figures/m3_thesis/fig3_3_dataset_map.png','Figure 3.3, Nguyen Huy Hoang (2026), trang 11','Phân bố không gian lượng mưa trung bình ngày — 3 vùng được chọn: Đồng bằng sông Hồng (Hà Nội), Bắc Trung Bộ, Nam Trung Bộ, mỗi vùng trích patch 3×3'),
    'PHẦN 4 · Ví dụ thật','Hình gốc: bản đồ 3 dataset mưa + 3 vùng được chọn'),
   sl(callout('info','Kết quả thật (macro-F1, phân loại 5 mức mưa)','macro-F1 ≈ 0.25–0.33 trên cả 4 kiến trúc — TCN nhỉnh hơn nhưng SÁT SAO với RNN/LSTM/GRU, không có khoảng cách lớn. Model rất nhỏ (hidden=32), CPU-only (Intel i5 Gen 12, 16GB RAM, KHÔNG dùng GPU), chỉ 3 điểm/patch 3×3 (không mô hình hoá toàn lưới Việt Nam dù dữ liệu gốc có đủ).')
    +callout('good','Điểm hợp lý được ghi nhận','Chia tập theo thời gian (không xáo trộn) + chuẩn hoá chỉ từ tập train (đúng thực hành chống rò rỉ dữ liệu cho time-series); tự nhận định trung thực trong Abstract rằng loss có trọng số vẫn KHÔNG đủ bắt sự kiện mưa cực đoan hiếm.'),
    'PHẦN 4 · Ví dụ thật','Kết quả và đánh giá công nghệ (không thổi phồng)',
    explain='Lưu ý: đây là luận văn thạc sĩ, KHÔNG phải bài báo tạp chí — không gán quartile. macro-F1 thấp không có nghĩa phương pháp sai, mà phản ánh đúng quy mô model nhỏ + lượng dữ liệu ít (chỉ 1 điểm/vùng) — một bài học thiết kế hữu ích khi so sánh với QRC sau này: QRC cũng cần baseline đủ công bằng (cùng quy mô dữ liệu) mới so sánh có ý nghĩa.'),
 ]),
 dict(title='References',bullets=['Hình đã dùng trong module này'],slides=[
   sl(ul(['Figure 3.9, Figure 3.3 — Nguyen Huy Hoang (2440040). "Precipitation Estimation by Leveraging Deep Learning Method." Luận văn thạc sĩ USTH, GVHD TS Nguyễn Xuân Thành, 2026. Trang 16 và trang 11. Luận văn thạc sĩ — không có quartile.']),
    'PHẦN 5 · References','Nguồn hình ảnh'),
 ]),
]

quiz=B.items
module_page('m3','03-reservoir-computing-lineage',
  title='M3 · Lịch sử Reservoir Computing: RNN → ESN/LSM → QRC',
  subtitle='Dòng lịch sử đầy đủ dẫn tới kiến trúc spin-chain tunable memory đã học ở M2 — không lặp lại nội dung M2',
  source=SRC, status=f'HOÀN CHỈNH — {len(quiz)} câu quiz, bám lịch sử RC chuẩn ngành + đối chiếu paper QRC M2',
  parts=parts, quiz_items=quiz,
  notebook_links=[('m2_verify_rc_narma10.ipynb (ESN cổ điển — dùng chung với M2, minh hoạ đúng nguyên tắc "reservoir cố định + readout tuyến tính" của cả dòng lịch sử này)','../../notebooks/m2_verify_rc_narma10.ipynb')],
  notes='<h2>Ghi chú</h2><p>Module này KHÔNG lặp lại Hamiltonian/explicit-memory register đã trình bày chi tiết ở M2 — chỉ đặt kiến trúc đó vào đúng vị trí trong dòng lịch sử (1990s BPTT problem → 2001-02 ESN/LSM → 2017 QRC → 2026 spin-chain tunable). Muốn xem chi tiết công thức, quay lại M2.</p>')
print('Module 3 xong.')
