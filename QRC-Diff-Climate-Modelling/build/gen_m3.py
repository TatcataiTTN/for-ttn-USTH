# -*- coding: utf-8 -*-
import sys,os
sys.path.insert(0,os.path.dirname(__file__))
from hx import *
from qcore import Bank, audit, balance_length
from sitelib import module_page

B=Bank('m3',seed=3)
SRC='Jaeger (2001, ESN), Maass et al. (2002, LSM), Fujii & Nakajima (2017, QRC) — lịch sử ngành, đối chiếu kiến trúc spin-chain đã học ở M2 (Ramon-Escandell et al. 2026, arXiv:2608.28440v1) + Zhang et al. (2026, DESN-ENSO), Mujal et al. (2021), Kutvonen et al. (2020) — full-text verify, xem chi tiết ở M1/M2'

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
B.add('ConvLSTM cải tiến gì so với ghép rời CNN+LSTM?',
    'Thay phép nhân ma trận trong các cổng (gate) của LSTM bằng phép TÍCH CHẬP — trạng thái 1 ô lưới phụ thuộc cả input lẫn trạng thái của các ô LÂN CẬN KHÔNG GIAN',['Bỏ hoàn toàn thành phần LSTM, chỉ còn CNN thuần','Tăng số lớp CNN lên gấp đôi, giữ nguyên LSTM','Thay CNN bằng Transformer, giữ nguyên LSTM'],
    'CNN+LSTM ghép rời xử lý không gian và thời gian TÁCH BIỆT; ConvLSTM tích hợp chúng bằng cách thay phép nhân ma trận trong cổng LSTM bằng tích chập không gian — cho phép trạng thái tại 1 ô lưới "nhìn thấy" trạng thái các ô lân cận, phù hợp hơn với dữ liệu khí hậu dạng lưới 2D theo thời gian.',level=2,topic='Nhanh-B-ConvLSTM')
B.add('TrajGRU giải quyết hạn chế nào của ConvLSTM?',
    '"Location-invariance" — ConvLSTM dùng bộ lọc tích chập CỐ ĐỊNH giống nhau ở mọi vị trí, không tự thích nghi theo hướng chuyển động vật lý thật (vd hướng xoay bão)',['ConvLSTM chạy quá chậm, TrajGRU chỉ tăng tốc độ tính toán','ConvLSTM không xử lý được dữ liệu màu (RGB)','ConvLSTM yêu cầu GPU, TrajGRU chạy được trên CPU'],
    'TrajGRU thêm 1 subnetwork tự học "quỹ đạo" kết nối hồi quy — thay vì dùng kernel tích chập cố định như ConvLSTM, TrajGRU cho phép mô hình tự học hướng liên kết phù hợp với chuyển động vật lý thật của hiện tượng (vd dõi theo hướng di chuyển một cơn bão), giải đúng hạn chế "location-invariance".',level=3,topic='Nhanh-B-TrajGRU')
B.add('Vì sao ConvLSTM/TrajGRU được gọi là "đối thủ thật" của QRC cho dữ liệu khí hậu, trong khi ESN/QRC (Phần 1-3) thì không?',
    'Vì QRC/ESN được thiết kế cho time-series TẠI 1 ĐIỂM, còn ConvLSTM/TrajGRU xử lý được cả cấu trúc KHÔNG GIAN lẫn THỜI GIAN cùng lúc — đúng dạng dữ liệu trường lưới (SST toàn vùng, trường downscaling) mà bài #1/#2 của dự án gặp phải',['Vì ConvLSTM chạy nhanh hơn QRC trên mọi phần cứng','Vì QRC không thể implement được trên máy tính cổ điển','Vì ConvLSTM không cần dữ liệu huấn luyện'],
    'Đây là một phân biệt quan trọng: nếu áp QRC trực tiếp cho dữ liệu khí hậu dạng LƯỚI, phải tự giải bài toán mã hoá không gian vào qubit — một vấn đề CHƯA giải trong paper QRC gốc (vốn benchmark trên NARMA-10/Santa Fe, cả 2 đều là chuỗi 1 chiều). ConvLSTM/TrajGRU đã giải bài toán không gian-thời gian này cho mạng cổ điển từ trước — chuẩn so sánh công bằng hơn khi mở rộng QRC sang dữ liệu trường.',level=3,topic='Nhanh-B-QRC')

# ---- Figure 3.7/3.8 thật của luận văn (page-20/page-21, render ảnh + đọc text verify) ----
B.add('Theo Figure 3.7b (LSTM) trong luận văn Nguyen Huy Hoang, cổng nào kiểm soát "bao nhiêu thông tin mới được thêm vào" trạng thái cell?',
    'Input Gate (Iₜ)',['Forget Gate (Fₜ)','Output Gate (Oₜ)','Candidate hidden state'],
    'Input Gate Iₜ=σ(...) kiểm soát lượng thông tin MỚI được thêm vào cell state; Forget Gate Fₜ kiểm soát thông tin CŨ bị quên; Output Gate Oₜ kiểm soát cell state ảnh hưởng bao nhiêu tới output hiện tại.',level=2,topic='Fig3.7-LSTM')
B.add('GRU (Chung et al., trích trong luận văn) đơn giản hoá LSTM bằng cách dùng bao nhiêu cổng (gate) thay vì 3?',
    '2 cổng (Reset gate Rₜ và Update gate Zₜ)',['1 cổng duy nhất','4 cổng (nhiều hơn LSTM)','0 cổng, chỉ dùng tanh thuần'],
    'GRU dùng 2 gate: Reset gate Rₜ (kiểm soát bao nhiêu trạng thái ẩn CŨ được "nhớ" khi kết hợp input hiện tại) và Update gate Zₜ (kiểm soát trạng thái mới giống trạng thái cũ bao nhiêu) — giảm chi phí tính toán so với 3 cổng của LSTM.',level=1,topic='Fig3.7-GRU')
B.add('"Dilated Convolution" trong TCN (Figure 3.8b) cho phép receptive field tăng theo quy luật nào khi hệ số dilation d tăng (d=1,2,4,8,...)?',
    'Tăng theo cấp số NHÂN (exponential) mà KHÔNG cần tăng độ sâu mạng (số lớp)',
    ['Tăng tuyến tính theo độ sâu mạng, giống convolution thường','Giảm dần theo d','Không thay đổi, receptive field luôn cố định'],
    'Causal convolution thường chỉ tăng receptive field TUYẾN TÍNH theo số lớp xếp chồng; Dilated convolution (khoảng cách d giữa các phần tử kernel) cho phép tăng theo cấp SỐ NHÂN (d=1,2,4,8,...) mà không cần thêm lớp.',level=2,topic='Fig3.8-TCN')
B.add('"Causal Convolution" (Figure 3.8a) trong TCN đảm bảo tính chất gì để tránh rò rỉ dữ liệu (data leakage)?',
    'Chỉ cho phép mô hình "nhìn thấy" các bước thời gian HIỆN TẠI và QUÁ KHỨ, không bao giờ truy cập bước thời gian TƯƠNG LAI',
    ['Chỉ cho phép nhìn thấy tương lai, không nhìn thấy quá khứ','Cho phép nhìn toàn bộ chuỗi (cả quá khứ lẫn tương lai) cùng lúc','Không liên quan tới thứ tự thời gian'],
    'Convolution 1 chiều thông thường có thể vô tình dùng thông tin tương lai nếu kernel căn giữa; Causal convolution giới hạn receptive field CHỈ về phía quá khứ — bắt buộc cho bài toán dự báo để không "gian lận" bằng cách nhìn trước đáp án.',level=1,topic='Fig3.8-TCN')
B.add('Residual Block của TCN (Figure 3.8c) tính output theo công thức nào?',
    'o = activation(x + F(x)), với x là ánh xạ đồng nhất (skip connection) và F(x) là hàm biến đổi được học',
    ['o = F(x) thuần, không có thành phần x','o = x thuần, bỏ qua F(x) hoàn toàn','o = F(x) × x (nhân thay vì cộng)'],
    'o=activation(x+F(x)) — residual/skip connection giúp gradient lan truyền trực tiếp qua phép cộng x, hỗ trợ huấn luyện mạng sâu hơn (quen thuộc từ ResNet, áp dụng vào TCN).',level=2,topic='Fig3.8-TCN')
B.add('Trong Residual Block TCN (Figure 3.8c), khối "1x1 Conv (optional)" trên đường skip connection được dùng khi nào?',
    'Khi số kênh (channel) đầu vào x khác số kênh đầu ra của nhánh chính F(x) — cần chiếu x về đúng số chiều để phép cộng x+F(x) hợp lệ',
    ['Luôn luôn bắt buộc dùng, không có trường hợp ngoại lệ','Chỉ dùng khi muốn làm mạng chạy chậm hơn','Thay thế hoàn toàn cho Dilated Causal Conv'],
    'Đánh dấu "(optional)" vì chỉ cần khi có sự không khớp số chiều (kênh) giữa input x và output nhánh chính — nếu số chiều đã khớp, phép cộng trực tiếp x+F(x) không cần biến đổi gì thêm.',level=3,topic='Fig3.8-TCN')
# ---- Zhang2026 DESN như 1 điểm trên lineage ESN (bổ sung góc nhìn khác M1) ----
B.add('Trong lineage RNN→ESN→QRC của module này, Zhang et al. (2026, DESN cho ENSO, đã học ở M1) đóng vai trò gì?',
    'Một ví dụ THẬT, hiện đại (2026) của nhánh ESN cổ điển — chứng minh Echo State Network vẫn đang được dùng/cải tiến tích cực cho bài toán khí hậu thật, không phải công nghệ "đã lỗi thời" bị QRC thay thế hoàn toàn',
    ['Một ví dụ của Nhánh B (ConvLSTM/TrajGRU)','Một ví dụ của chính kiến trúc QRC lượng tử','Không liên quan gì tới lineage của module này'],
    'DESN vẫn là ESN cổ điển (Jaeger 2001), chỉ "deep" hơn + physics-guided — minh chứng nhánh ESN KHÔNG biến mất sau khi QRC xuất hiện (2017), mà tiếp tục phát triển song song, đạt kết quả thật ấn tượng (16-20 tháng lead time ENSO) ngay năm 2026.',level=2,topic='Lineage-tong-hop')
B.add('So với ví dụ luận văn Nguyen Huy Hoang (RNN/LSTM/GRU/TCN, train bằng gradient) VÀ Zhang et al. 2026 (DESN, reservoir cố định), 2 ví dụ này minh hoạ sự khác biệt nào trong lineage?',
    'Nguyen Huy Hoang minh hoạ nhánh "giải vanishing gradient bằng cổng/kiến trúc, vẫn train toàn bộ mạng"; Zhang et al. minh hoạ nhánh "giải vanishing gradient bằng reservoir cố định, chỉ train readout" — đúng 2 nhánh song song của Phần 1-3',
    ['Cả 2 ví dụ hoàn toàn giống nhau về nguyên tắc huấn luyện','Zhang et al. cũng train bằng gradient giống luận văn Hoàng','Không có sự khác biệt nào đáng chú ý giữa 2 ví dụ'],
    'Tổng kết trực quan cho Phần 1-4: 2 ví dụ THẬT, cùng áp dụng cho dữ liệu khí hậu/thời tiết, nhưng đại diện đúng 2 triết lý huấn luyện khác nhau đã học — giúp phân biệt rõ 2 nhánh lịch sử dễ nhầm lẫn.',level=3,topic='Lineage-tong-hop')
B.add('Lịch sử hội tụ độc lập của ESN (Jaeger, kỹ thuật) và LSM (Maass, sinh học) về cùng 1 nguyên lý "reservoir cố định + readout tuyến tính" có điểm gì tương đồng với phát hiện của Mujal et al. (2021, đã học ở M2) về QRC/QELM?',
    'Cả 2 trường hợp cho thấy nguyên lý "reservoir computing" mang tính PHỔ QUÁT qua nhiều "chất liệu" khác nhau (cổ điển liên tục, xung sinh học, VÀ nhiều nền tảng lượng tử — siêu dẫn/ion bẫy/photonics) — không gắn với 1 công nghệ cụ thể',
    ['Không có điểm tương đồng nào','Mujal et al. phủ nhận hoàn toàn tính phổ quát của reservoir computing','ESN/LSM chỉ hội tụ tình cờ, không phản ánh nguyên lý toán học nào'],
    'Mô-típ lặp lại xuyên suốt lịch sử RC: nguyên lý "reservoir cố định + readout tuyến tính" liên tục được tái hiện thực hoá trên NHIỀU chất liệu vật lý khác nhau — từ ESN/LSM tới các nền tảng lượng tử đa dạng (Mujal et al. 2021) — gợi ý đây là 1 nguyên lý tính toán sâu, không phụ thuộc chất liệu.',level=3,topic='Lineage-tong-hop')
B.add('Vì sao Kutvonen et al. (2020, Ising fully-connected, đã học ở M2) có thể coi là 1 "điểm" khác trên cùng lineage với kiến trúc spin-chain tunable (M2 chính) và QRC gốc Fujii & Nakajima (2017)?',
    'Cả 3 đều GIỮ nguyên tắc cốt lõi "reservoir lượng tử cố định, chỉ train readout tuyến tính" nhưng khác nhau ở chi tiết CẤU TRÚC Hamiltonian cụ thể — minh hoạ lineage là 1 CÂY phân nhánh các biến thể Hamiltonian, không phải 1 đường thẳng đơn nhất',
    ['3 bài này hoàn toàn độc lập, không có nguyên tắc chung nào','Chỉ bài Fujii & Nakajima mới là "QRC thật", 2 bài kia không phải QRC','Thứ tự thời gian của 3 bài không quan trọng'],
    'Fujii & Nakajima (2017, ý tưởng gốc) → Kutvonen et al. (2020, Ising fully-connected + OTOC) → Ramon-Escandell et al. (2026, M2 chính, Ising lân cận gần + tunable memory) — cả 3 đều là QRC THẬT, chỉ khác lựa chọn Hamiltonian cụ thể.',level=3,topic='Lineage-tong-hop')
B.add('Việc TCN (không thuộc họ RNN/ESN nào) vẫn được luận văn Nguyen Huy Hoang đưa vào so sánh TRỰC TIẾP với RNN/LSTM/GRU gợi ý bài học phương pháp luận nào cho module này?',
    'Khi đánh giá 1 kiến trúc mới (như QRC) cho 1 bài toán cụ thể, nên so sánh với NHIỀU baseline thuộc nhiều "họ" kiến trúc khác nhau, vì kiến trúc tốt nhất cho 1 bài toán không nhất thiết cùng gốc lịch sử',
    ['Chỉ nên so sánh các kiến trúc cùng 1 họ lịch sử với nhau','TCN không nên được đưa vào so sánh vì không liên quan','Baseline càng ít càng tốt để đơn giản hoá đánh giá'],
    'TCN (dòng dõi convolution, không phải RNN/ESN) vẫn là baseline mạnh đáng so sánh trong luận văn — bài học: khi dự án tự đánh giá QRC cho ENSO, nên đặt cạnh baseline đa dạng (LSTM, TCN, cả ESN/DESN) chứ không chỉ "họ hàng" lịch sử gần nhất của QRC.',level=2,topic='Lineage-tong-hop')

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
   sl(diag('../../figures/m3_thesis/fig3_7_rnn_lstm_gru.png','Figure 3.7, Nguyen Huy Hoang (2026), trang 15','Cấu trúc cổng bên trong: RNN (chỉ 1 hàm f thuần), LSTM (Forget/Input/Output gate + Memory Cell), GRU (Reset/Update gate, không có memory cell riêng)'),
    'PHẦN 4 · Ví dụ thật','Hình gốc: bên trong 3 kiến trúc cổng RNN/LSTM/GRU',
    explain='So sánh trực quan: RNN chỉ có 1 hàm biến đổi f đơn giản (dễ vanishing gradient nhất); LSTM thêm "memory cell" Cₜ riêng + 3 cổng kiểm soát luồng thông tin (phức tạp nhất, ít vanishing gradient nhất); GRU gộp cell state vào hidden state, chỉ 2 cổng (cân bằng giữa đơn giản và hiệu quả).'),
   sl(diag('../../figures/m3_thesis/fig3_8_tcn_components.png','Figure 3.8, Nguyen Huy Hoang (2026), trang 16','Causal Convolution (không nhìn tương lai) → Dilated Causal Convolution (receptive field tăng theo cấp số nhân với d=1,2,4,8) → TCN Residual Block (skip connection + 1×1 Conv optional khi số kênh không khớp)'),
    'PHẦN 4 · Ví dụ thật','Hình gốc: 3 thành phần cốt lõi của TCN — vì sao TCN không cần "reservoir" lẫn "cổng" mà vẫn xử lý được chuỗi dài',
    explain='TCN đại diện cho 1 hướng giải vanishing-gradient HOÀN TOÀN KHÁC: không dùng gate (như LSTM/GRU) và không dùng reservoir cố định (như ESN/QRC), mà dùng CẤU TRÚC MẠNG (dilated convolution + residual) để vừa có receptive field dài vừa giữ gradient ổn định khi lan truyền ngược qua ít lớp hơn nhiều so với 1 RNN có cùng receptive field.'),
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
 dict(title='Nhánh B: kiến trúc không gian-thời gian riêng cho khí hậu',bullets=['CNN+LSTM → ConvLSTM → TrajGRU','Song song với nhánh RNN→ESN→QRC','Đối thủ thật của QRC cho dữ liệu dạng trường'],slides=[
   sl('<p>Luận văn Nguyen Huy Hoang (Chương 2.1.2) tổng hợp một NHÁNH LỊCH SỬ KHÁC, song song với nhánh RNN→ESN→QRC đã trình bày ở Phần 1-3 — đi theo hướng kiến trúc không gian-thời gian, phù hợp hơn với dữ liệu khí hậu dạng LƯỚI 2D theo thời gian (khác RNN/ESN/QRC vốn chỉ xử lý 1 chuỗi tại 1 điểm).</p>'
    +table(['Bước','Ý tưởng cốt lõi'],
      [['CNN + LSTM (ghép rời)','CNN học đặc trưng không gian từng khung hình, LSTM học phụ thuộc thời gian giữa các khung — 2 mô-đun tách biệt'],
       ['ConvLSTM','Thay phép nhân ma trận trong CÁC CỔNG của LSTM bằng phép TÍCH CHẬP — trạng thái tương lai của 1 ô lưới phụ thuộc cả input lẫn trạng thái quá khứ của các ô LÂN CẬN KHÔNG GIAN, không chỉ chính nó'],
       ['TrajGRU','Giải hạn chế "location-invariance" của ConvLSTM (bộ lọc tích chập cố định, không đổi theo từng vị trí) bằng 1 subnetwork tự học "quỹ đạo" kết nối — cho phép đi theo đúng hướng chuyển động vật lý thật (vd hướng xoay của 1 cơn bão)'],
       ['+ Attention (biến thể sau)','Gắn thêm cơ chế attention để mô hình tự học trọng số ưu tiên vùng/thời điểm quan trọng hơn']]),
    'PHẦN 6 · Nhánh B','Dòng lịch sử: CNN+LSTM → ConvLSTM → TrajGRU → +Attention',
    explain='Khác nhánh RNN→ESN→QRC (giải vanishing gradient bằng gate hoặc bằng reservoir cố định, nhưng vẫn xử lý 1 chuỗi 1 chiều), nhánh này giải một vấn đề KHÁC: làm sao học được cả cấu trúc KHÔNG GIAN (ô lưới nào ảnh hưởng ô lưới nào) lẫn THỜI GIAN cùng lúc — đúng bài toán của dữ liệu khí hậu dạng bản đồ lưới (SST, mưa, nhiệt độ trải khắp một vùng) mà paper #1/#2 của dự án đều gặp phải.'),
   sl(callout('warn','Vì sao đây mới là "đối thủ thật" của QRC cho dữ liệu trường không gian','QRC (M2) được thiết kế cho time-series TẠI 1 ĐIỂM (giống RNN/ESN cổ điển) — nếu áp QRC trực tiếp cho dữ liệu khí hậu dạng LƯỚI (như trường SST toàn Thái Bình Dương ở bài #1, hay trường downscaling ở bài #2), phải tự thiết kế cách mã hoá không gian vào qubit, một bài toán CHƯA giải trong paper QRC gốc. ConvLSTM/TrajGRU đã giải được bài toán không gian-thời gian này cho mạng nơ-ron cổ điển — là chuẩn so sánh thực tế, công bằng hơn, khi mở rộng QRC sang dữ liệu dạng trường.')
    +callout('info','Liên hệ ORBIT-2 (Chương 2.1.1 luận văn)','Một foundation model downscaling tới 10 TỶ tham số, chạy trên 65,536 GPU — đối lập hoàn toàn với mô hình 32-hidden-unit CPU-only của chính luận văn này. Nhắc ở đây để thấy phổ quy mô rất rộng của các kiến trúc không gian-thời gian: từ ConvLSTM nhẹ tới foundation model khổng lồ — QRC hiện tại gần với đầu "nhẹ" hơn.'),
    'PHẦN 6 · Nhánh B','So sánh với QRC + đối chiếu quy mô (ORBIT-2)'),
 ]),
 dict(title='References',bullets=['Hình đã dùng trong module này'],slides=[
   sl(ul(['Figure 3.7 (trang 15), Figure 3.8 (trang 16), Figure 3.9 (trang 16), Figure 3.3 (trang 11) — Nguyen Huy Hoang (2440040). "Precipitation Estimation by Leveraging Deep Learning Method." Luận văn thạc sĩ USTH, GVHD TS Nguyễn Xuân Thành, 2026. Luận văn thạc sĩ — không có quartile. Tất cả đã verify bằng render ảnh trực tiếp (pdftoppm), không chỉ pdftotext.',
      'Zhang et al. (2026, DESN-ENSO), Mujal et al. (2021), Kutvonen et al. (2020) — xem chi tiết trích dẫn đầy đủ ở M1/M2, không lặp lại ở đây.']),
    'PHẦN 5 · References','Nguồn hình ảnh & bài báo'),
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
