import sys,os
sys.path.insert(0,os.path.dirname(__file__))
from hx import *
from qcore import Bank, audit, balance_length
from sitelib import module_page

B=Bank('m2',seed=2)
SRC='Ramon-Escandell, Riera & Płodzień (2026), arXiv:2608.28440v1, "From quantum reservoirs to quantum extreme learning machines through a nearest-neighbor spin chain with tunable quantum memory" (full-text verify) + lịch sử Reservoir Computing (Jaeger 2001, Maass 2002) + Kutvonen, Fujii & Sagawa (2020, Sci. Rep.), Mujal et al. (2021, Adv. Quantum Technol., arXiv:2102.11831), Innocenti et al. (2023, arXiv:2210.00780), Kornjača et al. (2024, QuEra, arXiv:2407.02553) — 4 bài full-text verify khác'

B.add('Hamiltonian của quantum reservoir trong paper (Mixed-Field Ising Model, Eq.1) có dạng nào?',
    'H = J·Σ XᵢXᵢ₊₁ + h_z·Σ Zᵢ + h_x·Σ Xᵢ (tương tác lân cận gần nhất + 2 trường đồng nhất)',
    ['H = J·Σ ZᵢZᵢ₊₁ (chỉ tương tác Ising thuần, không có trường ngoài)','H = Σ Xᵢ⊗Xⱼ cho mọi cặp i,j (tương tác toàn kết nối, không phải lân cận gần)','H = h·Σ Yᵢ (chỉ có 1 trường theo trục Y)'],
    'Paper định nghĩa chính xác H=JΣXᵢXᵢ₊₁+h_zΣZᵢ+h_xΣXᵢ — mô hình Mixed-Field Ising (MFIM) 1 chiều, biên hở (open boundary), với J là coupling lân cận gần theo trục x, h_x/h_z là 2 trường đồng nhất.',level=1,topic='Hamiltonian')
B.add('"Explicit register" trong kiến trúc QRC của paper này dùng để làm gì?',
    'Giữ w qubit bị ghi đè (reset) mỗi bước thời gian, mã hoá tường minh các input gần nhất (trí nhớ ngắn hạn)',['Lưu trữ vĩnh viễn toàn bộ lịch sử input từ đầu tới cuối, không bao giờ reset','Chỉ dùng để đo lường kết quả cuối cùng, không tham gia mã hoá input','Là một register cổ điển (classical register), không phải qubit'],
    'Explicit register gồm w qubit được ghi đè lại (re-encode) ở MỖI bước — giữ "trí nhớ tường minh" về các input gần nhất; phần còn lại (N-w qubit) không bị reset, tạo thành "quantum memory register" giữ trí nhớ dài hạn qua trạng thái lượng tử tiến hoá.',level=1,topic='Architecture')
B.add('Khi độ dài mã hoá w tăng (explicit register rộng hơn), điều gì xảy ra với "quantum memory register"?',
    'Quantum memory register hẹp lại (N-w qubit), đánh đổi trí nhớ lượng tử ngầm lấy trí nhớ tường minh ngắn hạn',['Quantum memory register không đổi vì 2 phần độc lập hoàn toàn','Toàn bộ hệ chuyển thành classical reservoir','Số qubit tổng N tự động tăng lên để bù lại'],
    'Ở kích thước hệ N cố định, w (explicit) và N-w (memory) là 2 phần bù nhau của cùng N qubit — tăng w nghĩa là giảm memory register, đánh đổi trực tiếp giữa 2 dạng lưu trữ trí nhớ.',level=2,topic='Architecture')
B.add('Paper phát hiện trí nhớ lượng tử ngầm (quantum memory register) là "essential" (cần thiết) khi nào?',
    'Khi bài toán cần "nhìn xa vào quá khứ" (long-range memory task)',['Luôn luôn cần thiết, bất kể đặc tính bài toán','Chỉ cần thiết khi N nhỏ hơn 4 qubit','Không bao giờ cần thiết, giới hạn reset luôn tốt hơn'],
    'Kết quả chính: với tác vụ cần trí nhớ dài (long memory), reservoir cần quantum memory register (N-w lớn); với tác vụ chỉ cần lịch sử ngắn, giới hạn "memoryless reset" (w=N, không còn memory register) đã đủ tốt.',level=2,topic='Architecture')
B.add('Hai benchmark chuẩn được dùng để đánh giá QRC trong paper này là gì?',
    'NARMA-10 và Santa Fe laser series',['MNIST và CIFAR-10','ImageNet và COCO','ENSO index và PDO index (dữ liệu khí hậu)'],
    'Paper dùng 2 benchmark time-series kinh điển của reservoir computing: NARMA-10 (chuỗi phi tuyến tổng hợp bậc 10) và Santa Fe laser series (chuỗi hỗn loạn thực nghiệm) — KHÔNG phải dữ liệu khí hậu; việc áp dụng sang ENSO/PDO là phần MỞ RỘNG của dự án này, chưa có trong paper gốc.',level=1,topic='Benchmark')
B.add('Phương pháp tối ưu siêu tham số (Δt, J, h_x, h_z) dùng trong paper là gì?',
    'Bayesian Optimization qua Tree-Parzen Estimator (TPE)',['Grid search toàn bộ không gian tham số','Random search thuần','Thuật toán di truyền (genetic algorithm)'],
    'Paper dùng Bayesian Optimization (cây Tree-Parzen) để tối ưu riêng thời gian tiến hoá Δt và các tham số Hamiltonian cho MỖI độ dài mã hoá w khác nhau, đảm bảo so sánh công bằng giữa các cấu hình.',level=2,topic='Optimization')
B.add('Toán tử tiến hoá thời gian U trong 1 bước QRC được biểu diễn như thế nào?',
    'U = e^(−iHΔt), với H là Hamiltonian cố định của reservoir, Δt là thời gian tiến hoá giữa các bước input',['U = H·Δt (toán tử tuyến tính đơn giản, không có mũ)','U là ma trận ngẫu nhiên thay đổi mỗi bước, không liên quan H','U chỉ áp dụng cho explicit register, không áp dụng cho memory register'],
    'Toàn bộ chuỗi qubit (cả explicit và memory register) tiến hoá CÙNG dưới U=e^{-iHΔt} theo cùng 1 Hamiltonian cố định — đây chính là nguyên lý "fixed reservoir" của QRC: không có tham số nào trong H/U được huấn luyện bằng gradient, chỉ phần readout tuyến tính phía sau được huấn luyện.',level=2,topic='Hamiltonian')

# ---- lineage RC (kiến thức nền, không trích riêng số liệu paper) ----
B.add('Reservoir Computing (RC) ra đời để giải quyết vấn đề gì của huấn luyện RNN truyền thống?',
    'Vanishing/exploding gradient khi lan truyền ngược qua nhiều bước thời gian (backpropagation through time)',['Thiếu dữ liệu huấn luyện','Chi phí lưu trữ RAM của GPU','Không có framework nào hỗ trợ RNN'],
    'RNN cổ điển huấn luyện bằng BPTT (backpropagation through time) gặp vanishing/exploding gradient khi chuỗi dài. Reservoir Computing né vấn đề này bằng cách CỐ ĐỊNH phần "reservoir" (không huấn luyện gradient), chỉ huấn luyện 1 lớp đọc (readout) tuyến tính phía sau — ý tưởng gốc của Echo State Network (Jaeger 2001) và Liquid State Machine (Maass 2002).',level=1,topic='RC-lineage')
B.add('Echo State Network (Jaeger, 2001) và Liquid State Machine (Maass, 2002) có điểm chung nền tảng nào?',
    'Cả hai dùng một mạng động lực cố định (không huấn luyện) làm reservoir, chỉ huấn luyện lớp đọc tuyến tính — đặt nền cho khái niệm Reservoir Computing nói chung',['Cả hai đều là mô hình lượng tử','Cả hai chỉ hoạt động trên ảnh tĩnh, không xử lý chuỗi thời gian','Cả hai yêu cầu huấn luyện end-to-end bằng gradient descent'],
    'ESN (mạng nơ-ron hồi quy ngẫu nhiên, liên tục) và LSM (mạng nơ-ron xung sinh học) là 2 dòng độc lập cùng dẫn tới khái niệm chung "Reservoir Computing": một hệ động lực phức tạp, cố định, có "fading memory" (trí nhớ phai dần), kết hợp 1 readout tuyến tính dễ huấn luyện.',level=1,topic='RC-lineage')
B.add('"Fading memory" (trí nhớ phai dần) là thuộc tính gì của một reservoir tốt?',
    'Ảnh hưởng của input cũ giảm dần theo thời gian nhưng không biến mất đột ngột — đủ "nhớ" quá khứ gần mà không "kẹt" vào trạng thái cũ mãi mãi',['Reservoir quên hoàn toàn mọi input ngay sau 1 bước','Reservoir nhớ y nguyên mọi input từ đầu tới cuối, không suy giảm','Thuộc tính chỉ áp dụng cho dữ liệu hình ảnh, không áp dụng chuỗi thời gian'],
    'Fading memory (cùng với echo state property) là điều kiện lý thuyết để 1 reservoir hoạt động ổn định: ảnh hưởng của input ở xa quá khứ phải suy giảm dần, không được khuếch đại vô hạn hay đứng yên vĩnh viễn — nếu không hệ sẽ hỗn loạn (chaotic, mất khả năng dự đoán) hoặc "đông cứng" (mất khả năng phân biệt input mới).',level=2,topic='RC-lineage')
B.add('Quantum Reservoir Computing (QRC, Fujii & Nakajima 2017) khác Echo State Network cổ điển ở điểm cốt lõi nào?',
    'Reservoir là một hệ lượng tử nhiều hạt tiến hoá unitary (không gian Hilbert tăng theo 2^N), thay cho mạng nơ-ron cổ điển với không gian trạng thái tuyến tính theo kích thước',['QRC không có readout, chỉ có reservoir','QRC không xử lý được chuỗi thời gian, chỉ xử lý ảnh tĩnh','QRC luôn cần huấn luyện gradient toàn bộ reservoir như RNN'],
    'QRC thay "biển neuron cổ điển" bằng một hệ lượng tử N qubit tiến hoá theo động lực unitary cố định — không gian trạng thái khả dụng tăng theo 2^N (lợi thế biểu diễn tiềm năng), trong khi vẫn giữ nguyên tắc RC cốt lõi: reservoir cố định, chỉ readout được huấn luyện.',level=2,topic='RC-lineage')
B.add('Quantum Extreme Learning Machine (QELM) liên hệ với QRC như thế nào, theo paper đang xét?',
    'QRC và QELM là 2 giới hạn của CÙNG một kiến trúc spin-chain, chỉ khác nhau ở độ dài mã hoá lại (re-encoding length) w',['QELM và QRC là 2 phương pháp hoàn toàn tách biệt, không có liên hệ toán học','QELM chỉ dùng cho bài toán phân loại ảnh, QRC chỉ dùng cho time-series, không thể thống nhất','QELM là phiên bản cổ điển (không lượng tử) của QRC'],
    'Đây là một trong những đóng góp lý thuyết quan trọng của paper: cùng kiến trúc explicit/memory register, khi w=N (reset toàn bộ mỗi bước, không có memory register) hệ trở thành QELM (extreme learning machine lượng tử — không có trí nhớ qua các bước); khi w<N có giữ lại memory register, hệ là QRC đầy đủ.',level=3,topic='Architecture')

# ---- Kutvonen, Fujii & Sagawa (2020, Scientific Reports, full-text verify) ----
B.add('Kutvonen, Fujii & Sagawa (2020, Scientific Reports) nghiên cứu QRC dựa trên mô hình spin nào?',
    'Mô hình Ising trường ngang (transverse field Ising) kết nối ĐẦY ĐỦ (fully connected), không giới hạn lân cận gần',
    ['Mô hình Heisenberg 1 chiều lân cận gần','Mô hình hạt tự do không tương tác','Mô hình mạng nơ-ron cổ điển không lượng tử'],
    'Khác paper chính M2 (Mixed-Field Ising 1D lân cận gần), Kutvonen et al. nghiên cứu biến thể fully-connected transverse field Ising — khảo sát nhiều dạng tương tác liên spin khác nhau.',level=2,topic='QRC-lit')
B.add('Kutvonen et al. (2020) phát hiện biến đổi loại tương tác liên-spin ảnh hưởng thế nào tới memory capacity?',
    'Có thể tăng cường đáng kể — dùng tương tác suy giảm theo luật lũy thừa (Jᵏ) có thể tăng capacity tới 50%',
    ['Không có ảnh hưởng nào tới memory capacity','Luôn làm giảm memory capacity bất kể cấu hình','Chỉ ảnh hưởng tốc độ tính toán, không ảnh hưởng capacity'],
    'Bài báo: memory capacity có thể tăng tới 50% bằng cách thiết kế đúng dạng tương tác liên spin (Jᵏ, k trung gian cho capacity cao nhất) — kỹ thuật Hamiltonian ảnh hưởng trực tiếp tới hiệu năng QRC.',level=2,topic='QRC-lit')
B.add('Out-of-Time-Ordered Correlator (OTOC) được Kutvonen et al. (2020) dùng để làm gì?',
    'Liên hệ tốc độ "scrambling" thông tin lượng tử (đo bằng OTOC) với độ chính xác trí nhớ (memory accuracy) — OTOC suy giảm nhanh hơn ứng với trí nhớ chính xác hơn',
    ['Đo nhiệt độ vật lý của hệ','Thay thế hoàn toàn cho readout tuyến tính','Chỉ dùng để debug code, không có ý nghĩa vật lý'],
    'OTOC là đại lượng chuẩn trong vật lý thống kê lượng tử đo mức độ scrambling; bài báo tìm ra liên hệ giữa tốc độ decay OTOC và độ chính xác memory — cầu nối giữa tính chất vật lý cơ bản và hiệu năng tính toán.',level=3,topic='QRC-lit')
B.add('Theo Kutvonen et al. (2020), có tồn tại 1 "thời gian tiến hoá tối ưu" (optimal input timescale) duy nhất để tối đa hoá memory capacity không?',
    'Có — tồn tại 1 timescale tối ưu tại đó memory capacity đạt cực đại, phụ thuộc cấu hình tương tác được chọn',
    ['Không, memory capacity luôn tăng đơn điệu theo thời gian tiến hoá','Memory capacity không phụ thuộc thời gian tiến hoá','Chỉ có ý nghĩa với hệ trên 100 qubit'],
    'Memory capacity là hàm KHÔNG đơn điệu của input timescale t, đạt cực đại tại 1 t_opt cụ thể tuỳ cấu hình — bài học thiết kế chung: "chạy nhanh hơn" không phải lúc nào cũng tốt hơn cho QRC.',level=2,topic='QRC-lit')
B.add('Kutvonen et al. (2020) minh hoạ ứng dụng thực tế của QRC bằng bài toán nào?',
    'Dự báo giá cổ phiếu (stock value prediction)',['Dự báo nhiệt độ khí hậu','Phân loại ảnh y tế','Nhận diện giọng nói'],
    'Paper dùng dữ liệu thị trường chứng khoán thật minh hoạ ứng dụng ngoài đời của QRC — không chỉ benchmark tổng hợp (NARMA) mà cả dữ liệu thời gian thực có nhiễu, phi tuyến.',level=1,topic='QRC-lit')
B.add('Việc Kutvonen et al. (2020) dùng Ising fully-connected thay vì lân cận gần (như paper chính M2) gợi ý điều gì về không gian thiết kế QRC?',
    'Không có 1 kiến trúc Hamiltonian "chuẩn" duy nhất cho QRC — kết nối (lân cận gần vs đầy đủ) là 1 lựa chọn thiết kế ảnh hưởng memory capacity, cần tối ưu riêng cho từng bài toán',
    ['2 bài báo mâu thuẫn nhau, chỉ 1 bài đúng','Mô hình fully-connected luôn tốt hơn lân cận gần trong mọi trường hợp','Loại kết nối không ảnh hưởng gì tới hiệu năng'],
    'QRC là 1 HỌ kiến trúc rộng (đa dạng Hamiltonian/kết nối khả dĩ), không phải 1 công thức cố định — bài học khi tự thiết kế QRC cho ENSO/climate: cần khảo sát không gian thiết kế, không chỉ sao chép 1 cấu hình có sẵn.',level=3,topic='QRC-lit')
# ---- Mujal et al. (2021, Adv. Quantum Technol., arXiv:2102.11831, full-text verify — review) ----
B.add('Mujal et al. (2021, Advanced Quantum Technologies) là loại bài báo gì?',
    'Bài báo tổng quan (review/perspective) về cơ hội trong QRC và QELM, không phải 1 thực nghiệm/mô phỏng cụ thể đơn lẻ',
    ['Báo cáo thực nghiệm đo đạc trên phần cứng lượng tử thật','Luận văn thạc sĩ','Sách giáo khoa nhập môn'],
    'Bài báo mang tính review/perspective, tổng hợp bức tranh cơ hội và thách thức của cả QRC lẫn QELM qua nhiều nền tảng vật lý khác nhau (NISQ devices).',level=1,topic='QRC-lit')
B.add('Theo Mujal et al. (2021), vì sao nền tảng lượng tử NISQ lại phù hợp tự nhiên với vai trò reservoir trong QRC?',
    'QRC không cần huấn luyện gradient qua reservoir (chỉ cần động lực đủ phức tạp), nên chịu nhiễu tốt hơn nhiều so với thuật toán lượng tử biến phân (VQE/QAOA) cần gradient chính xác',
    ['NISQ hoàn toàn không phù hợp với QRC, chỉ phù hợp máy tính lượng tử fault-tolerant','QRC yêu cầu độ chính xác cổng lượng tử tuyệt đối 100%','NISQ chỉ phù hợp mô phỏng cổ điển, không liên quan QRC'],
    'Luận điểm trung tâm: vì readout tuyến tính cổ điển và reservoir không cần "đúng chính xác", QRC ít nhạy cảm với nhiễu/lỗi phần cứng hơn thuật toán lượng tử biến phân cần gradient chính xác — một trong các ứng dụng NISQ-friendly sớm nhất.',level=2,topic='QRC-lit')
B.add('Mujal et al. (2021) mô tả QRC/QELM có thể hiện thực hoá trên những nền tảng vật lý nào?',
    'Đa dạng — mạch siêu dẫn, ion bẫy, photonics, hệ spin — không giới hạn ở 1 công nghệ phần cứng duy nhất',
    ['Chỉ duy nhất mạch siêu dẫn của IBM','Chỉ phần cứng mô phỏng cổ điển, không có phần cứng lượng tử thật nào','Chỉ áp dụng được trên máy tính lượng tử quang học'],
    'Bài review nhấn mạnh tính "platform-agnostic" của QRC/QELM — áp dụng được trên nhiều nền tảng vật lý miễn hệ có đủ động lực phức tạp, không khoá vào 1 công nghệ phần cứng cụ thể.',level=1,topic='QRC-lit')
B.add('Theo khung Mujal et al. (2021), QELM khác QRC chủ yếu ở việc có/không có thành phần nào?',
    'QELM xử lý input KHÔNG có cấu trúc thời gian tuần tự (1 lần, đọc ra ngay), còn QRC xử lý chuỗi thời gian có nhớ qua nhiều bước',
    ['QELM luôn cần phần cứng lớn hơn QRC','QELM không bao giờ dùng readout tuyến tính','QELM chỉ là tên gọi khác của QRC, không có khác biệt kỹ thuật'],
    'Nhất quán với kiến trúc paper chính M2 (w=N ⇒ không memory ⇒ QELM): QELM là "extreme learning machine" lượng tử xử lý dữ liệu TĨNH, còn QRC thêm chiều "nhớ qua thời gian".',level=2,topic='QRC-lit')
B.add('Một thách thức chung Mujal et al. (2021) nêu cho cả QRC và QELM khi mở rộng quy mô (scale up) là gì?',
    'Đọc (readout/measurement) trạng thái lượng tử đầy đủ của hệ nhiều qubit tốn chi phí tăng theo cấp số nhân với số qubit, giới hạn khả năng mở rộng thực tế',
    ['Không có thách thức nào, QRC mở rộng tuyến tính hoàn hảo','Chi phí giảm dần theo số qubit','Chỉ có thách thức về phần mềm, không có thách thức phần cứng'],
    'Dù reservoir không cần huấn luyện, việc TRÍCH XUẤT đủ thông tin hữu ích (qua đo lường) từ không gian Hilbert 2^N tăng theo cấp số nhân là nút thắt cổ chai thực sự khi N lớn.',level=3,topic='QRC-lit')
# ---- Innocenti et al. (2023, arXiv:2210.00780, full-text verify) ----
B.add('Innocenti et al. (2023) đóng góp khung lý thuyết gì cho QELM?',
    'Chỉ ra QELM có thể được mô tả cô đọng bằng 1 phép đo hiệu dụng (single effective measurement) duy nhất, và đặc trưng hoá chính xác thông tin có thể khôi phục từ giao thức này',
    ['Chứng minh QELM không thể hoạt động trên phần cứng thật','Đề xuất 1 kiến trúc phần cứng QELM hoàn toàn mới','Phủ nhận hoàn toàn các kết quả QRC trước đó'],
    'Đóng góp chính: mọi QELM đều có thể quy giản về mô tả bằng 1 effective measurement — giúp hiểu rõ GIỚI HẠN thông tin QELM trích xuất được, khung phân tích nền tảng hơn là tối ưu thực nghiệm.',level=3,topic='QRC-lit')
B.add('Theo Innocenti et al. (2023), quá trình huấn luyện 1 QELM có thể hiểu tương đương với việc gì?',
    'Tương đương (gần) với việc TÁI TẠO LẠI (reconstructing) phép đo hiệu dụng đặc trưng cho chính thiết bị lượng tử đang dùng',
    ['Tương đương huấn luyện 1 mạng nơ-ron cổ điển không liên quan gì tới thiết bị','Không có điểm tương đồng nào với bất kỳ bài toán nào khác','Tương đương với việc đo nhiệt độ của thiết bị'],
    '"Huấn luyện" 1 QELM (tìm trọng số readout tối ưu) có thể hiểu như đang gián tiếp học lại đặc trưng phép đo hiệu dụng của chính thiết bị — liên kết QELM với "system identification"/hiệu chỉnh thiết bị.',level=3,topic='QRC-lit')
B.add('Ứng dụng tiềm năng nào được Innocenti et al. (2023) đề xuất cho khung QELM của họ, ngoài machine learning thuần tuý?',
    'Ước lượng trạng thái lượng tử (quantum state estimation) chống nhiễu tốt hơn — dùng QELM như 1 "measurement paradigm" mới',
    ['Chỉ có ứng dụng duy nhất là nhận diện hình ảnh','Không có ứng dụng thực tế nào được đề xuất','Chỉ dùng để tăng tốc độ clock của CPU cổ điển'],
    'Đề xuất framework QELM có thể thành 1 "measurement paradigm" mạnh cho ước lượng trạng thái/quá trình lượng tử, chống chịu nhiễu/thiết bị không hiệu chỉnh tốt hơn — mở rộng ứng dụng ra ngoài "ML task" thông thường.',level=3,topic='QRC-lit')
B.add('Vì sao nên đọc Innocenti et al. (2023) CÙNG với Mujal et al. (2021) và Kutvonen et al. (2020), thay vì chỉ đọc 1 trong 3?',
    '3 bài bổ sung nhau theo 3 góc nhìn — Kutvonen (thực nghiệm/cơ chế vật lý OTOC), Mujal (tổng quan cơ hội/thách thức đa nền tảng), Innocenti (giới hạn lý thuyết/khung phân tích hình thức) — chỉ đọc 1 bài sẽ phiến diện',
    ['3 bài hoàn toàn trùng lặp nội dung, chỉ cần đọc 1 bài là đủ','Chỉ bài Innocenti có giá trị, 2 bài kia không liên quan','Thứ tự đọc không quan trọng vì nội dung độc lập hoàn toàn'],
    'Bài học đọc literature review cân bằng: kết hợp nghiên cứu thực nghiệm cụ thể, tổng quan cơ hội, VÀ phân tích giới hạn/khung lý thuyết cho bức tranh đầy đủ — tránh overclaim hoặc quá bi quan.',level=2,topic='QRC-lit')
B.add('"Potential and limitations" trong tiêu đề Innocenti et al. (2023) phản ánh cách tiếp cận khoa học nào dự án này nên noi theo khi đánh giá QRC cho ENSO/climate?',
    'Đánh giá cân bằng cả tiềm năng VÀ giới hạn cụ thể, dựa trên khung lý thuyết rõ ràng — không chỉ quảng bá ưu điểm mà bỏ qua ràng buộc thực tế (đo lường, scale-up, nhiễu)',
    ['Chỉ cần liệt kê ưu điểm, bỏ qua nhược điểm để thuyết phục hội đồng','Chỉ cần liệt kê nhược điểm để từ bỏ hướng nghiên cứu','Không cần đánh giá gì, chỉ cần chạy thử nghiệm'],
    'Chuẩn mực tốt cho báo cáo dự án khi đề xuất QRC cho ENSO/Drifting: trình bày cả lý do kỳ vọng phù hợp (time-series, NISQ-friendly) VÀ giới hạn cụ thể (chi phí đo lường mũ, trần predictability vật lý đã học ở M1).',level=2,topic='QRC-lit')
# ---- Kornjača et al. (2024, QuEra, arXiv:2407.02553, full-text verify) ----
B.add('Kornjača et al. (2024, QuEra Computing) hiện thực QRC trên nền tảng phần cứng lượng tử nào?',
    'Máy tính lượng tử tương tự (analog) dùng nguyên tử trung hoà (neutral-atom), không phải mạch số (digital gate-based)',
    ['Mạch siêu dẫn số (digital superconducting) của IBM','Máy tính lượng tử quang học thuần tuý','Mô phỏng cổ điển thuần tuý trên CPU, không có phần cứng lượng tử thật'],
    'Điểm khác biệt thú vị: dùng ĐỘNG LỰC TỰ NHIÊN (analog dynamics) của mảng nguyên tử trung hoà làm reservoir trực tiếp, thay vì mô phỏng Hamiltonian bằng cổng lượng tử số rời rạc.',level=2,topic='QRC-lit')
B.add('Quy mô hệ lượng tử lớn nhất Kornjača et al. (2024) thực nghiệm QRC là bao nhiêu qubit?',
    '108 qubit — mô tả là thực nghiệm quantum machine learning lớn nhất tính tới thời điểm công bố',
    ['8 qubit','1024 qubit','Không có giới hạn cụ thể nào được báo cáo'],
    'Thực nghiệm với hệ thống lên tới 108 qubit — mốc quy mô đáng chú ý; quan trọng hơn: hiệu năng học TĂNG (không suy giảm) khi quy mô hệ tăng, tín hiệu tích cực cho khả năng mở rộng.',level=2,topic='QRC-lit')
B.add('Thuật toán QRC "gradient-free" của Kornjača et al. (2024) né được vấn đề gì của các phương pháp lượng tử biến phân phổ biến khác?',
    'Vấn đề "vanishing gradient"/"barren plateaus" khi tối ưu tham số biến phân qua mạch lượng tử sâu bằng gradient descent',
    ['Vấn đề tốc độ truyền dữ liệu mạng Internet','Không liên quan tới vấn đề gradient, chỉ là tên gọi marketing','Vấn đề làm mát phần cứng (cooling)'],
    'Bài báo nêu rõ động lực: đa số phương pháp lượng tử hiện tại cần tối ưu biến phân tốn kém và gặp vanishing gradient — QRC gradient-free né hoàn toàn vì reservoir cố định, chỉ readout cổ điển được tối ưu.',level=2,topic='QRC-lit')
B.add('Kornjača et al. (2024) thử nghiệm QRC trên những loại tác vụ nào?',
    'Đa dạng — phân loại nhị phân/đa lớp (vd MNIST, bệnh lá cà chua) VÀ dự báo chuỗi thời gian',
    ['Chỉ duy nhất time-series prediction, không thử classification','Chỉ duy nhất classification ảnh, không thử time-series','Chỉ thử trên dữ liệu văn bản (NLP)'],
    'Thử QRC trên cả 2 nhóm bài toán — classification (MNIST 3/8 binary, 10-class; bệnh lá cà chua 3-class) và time-series prediction — minh hoạ tính linh hoạt của khung QRC.',level=1,topic='QRC-lit')
B.add('Trên bài toán phân loại nhị phân chữ số 3/8 từ MNIST, QRC trong Kornjača et al. (2024) đạt độ chính xác test bao nhiêu?',
    '0,935 (93,5%)',['0,5 (ngang mức đoán ngẫu nhiên)','0,99 (gần như hoàn hảo tuyệt đối)','0,2'],
    'Kết quả 0.935 — con số cụ thể xác nhận QRC trên phần cứng analog neutral-atom hoạt động tốt cho tác vụ phân loại ảnh cơ bản, không chỉ là mô phỏng lý thuyết.',level=2,topic='QRC-lit')
B.add('Kornjača et al. (2024) quan sát "quantum kernel advantage" bằng phương pháp nào?',
    'Xây dựng bộ dữ liệu tổng hợp (synthetic) dựa trên sự khác biệt hình học (geometric difference) giữa kernel lượng tử và kernel cổ điển, rồi so sánh hiệu năng học',
    ['Chỉ dựa vào tốc độ đồng hồ (clock speed) của phần cứng','Chỉ dựa vào cảm nhận chủ quan của người thực nghiệm','Không có phương pháp cụ thể, chỉ là tuyên bố marketing'],
    'Xây dựng bộ dữ liệu tổng hợp có chủ đích dựa trên "geometric difference" giữa kernel lượng tử/cổ điển — phương pháp luận chặt chẽ để tách lợi thế thật của tính lượng tử khỏi hiệu năng do kiến trúc/dữ liệu.',level=3,topic='QRC-lit')

print('M2 added:',len(B.items))
balance_length(B.items)
print('AUDIT (after balance):',audit(B.items))

parts=[
 dict(title='Lịch sử Reservoir Computing',bullets=['Vấn đề BPTT/vanishing gradient','ESN & LSM','Fading memory & echo state property'],slides=[
   sl(ul(['RNN cổ điển huấn luyện bằng BPTT → vanishing/exploding gradient khi chuỗi dài','Echo State Network (Jaeger, 2001): reservoir ngẫu nhiên cố định + readout tuyến tính huấn luyện bằng hồi quy tuyến tính (ridge regression)','Liquid State Machine (Maass, 2002): mạng nơ-ron xung sinh học làm reservoir, cùng nguyên lý "chỉ huấn luyện readout"','Cả 2 hội tụ về khái niệm chung: Reservoir Computing']),
    'PHẦN 1 · Lịch sử','Từ vanishing gradient tới Reservoir Computing',
    explain='Ý tưởng cốt lõi của RC rất đơn giản: thay vì cố huấn luyện TOÀN BỘ mạng (dễ gặp vanishing gradient), ta giữ phần "não giữa" (reservoir) cố định ngẫu nhiên — chỉ cần nó đủ "giàu" về động lực — rồi chỉ huấn luyện 1 lớp đọc tuyến tính rất đơn giản ở cuối.'),
   sl(formula('Điều kiện lý thuyết cho reservoir tốt','Fading memory + Echo State Property',
      [('Fading memory','ảnh hưởng input cũ suy giảm dần, không biến mất đột ngột, không khuếch đại vô hạn'),('Echo State Property','trạng thái reservoir hội tụ về 1 quỹ đạo duy nhất bất kể trạng thái khởi tạo, khi đủ thời gian')]),
    'PHẦN 1 · Lịch sử','Hai điều kiện lý thuyết nền tảng'),
 ]),
 dict(title='Từ Echo State Network tới QRC',bullets=['Hệ lượng tử nhiều hạt làm reservoir','QRC (Fujii & Nakajima 2017)','QRC ↔ QELM: cùng 1 kiến trúc'],slides=[
   sl('<p>QRC thay mạng nơ-ron cổ điển bằng một hệ lượng tử N qubit tiến hoá unitary — không gian Hilbert 2^N tăng theo cấp lũy, lợi thế biểu diễn tiềm năng cho cùng N "đơn vị tính toán".</p>'+table(['','Reservoir cổ điển (ESN)','Quantum Reservoir (QRC)'],
      [['Không gian trạng thái','N chiều (tuyến tính)','2^N chiều (Hilbert space)'],['Động lực','Mạng nơ-ron ngẫu nhiên cố định','Hamiltonian cố định, tiến hoá unitary'],['Huấn luyện','Chỉ readout tuyến tính (ridge regression)','Chỉ readout tuyến tính (giống ESN)']]),
    'PHẦN 2 · QRC','So sánh ESN cổ điển và QRC'),
   sl(callout('good','Kết nối lý thuyết của paper đang xét','QRC và Quantum Extreme Learning Machine (QELM) là 2 giới hạn CÙNG một kiến trúc spin-chain, khác nhau ở độ dài mã hoá lại w: w=N (reset toàn bộ) ⇒ QELM (không trí nhớ); w<N (giữ memory register) ⇒ QRC đầy đủ.'),
    'PHẦN 2 · QRC','QRC ↔ QELM: một kiến trúc, hai giới hạn'),
 ]),
 dict(title='Hamiltonian & kiến trúc explicit/memory register',bullets=['Mixed-Field Ising Model','Explicit vs memory register','Bayesian Optimization siêu tham số'],slides=[
   sl(formula('Hamiltonian reservoir (Eq. 1, paper)','H = J·Σᵢ XᵢXᵢ₊₁ + h_z·Σᵢ Zᵢ + h_x·Σᵢ Xᵢ',
      [('J','coupling lân cận gần theo trục x'),('h_x, h_z','2 trường đồng nhất (longitudinal/transverse)'),('N qubit, biên hở','Mixed-Field Ising Model 1 chiều')])
    +formula('Toán tử tiến hoá 1 bước','U = e^{-iHΔt}',[('Δt','thời gian tiến hoá giữa 2 bước input, tối ưu bằng Bayesian Optimization')]),
    'PHẦN 3 · Hamiltonian','Hamiltonian MFIM và toán tử tiến hoá',
    explain='H ở đây đóng vai trò giống "trọng số cố định ngẫu nhiên" của ESN cổ điển, nhưng thay vì là ma trận số thực, nó là một toán tử lượng tử — việc "chạy reservoir 1 bước" là cho hệ tiến hoá theo U trong thời gian Δt.'),
   sl('<p>Trong mỗi bước: w qubit gần nhất (<b>explicit register</b>) bị RESET và mã hoá lại input mới; N−w qubit còn lại (<b>quantum memory register</b>) KHÔNG bị reset, mang trạng thái lượng tử đã tiến hoá từ các bước trước — đây là nơi "trí nhớ dài hạn ngầm" được lưu trữ.</p>'
    +callout('warn','Phát hiện chính của paper','Quantum memory register là THIẾT YẾU khi tác vụ cần nhớ xa vào quá khứ (ví dụ Santa Fe laser); với tác vụ chỉ cần lịch sử ngắn, giới hạn w=N (không còn memory register, tương đương QELM) đã đủ tốt.'),
    'PHẦN 3 · Hamiltonian','Explicit register và Quantum memory register'),
   sl(diag('../../figures/m2_qrc/fig1_architecture.png','Fig. 1, Ramon-Escandell, Riera & Płodzień 2026','(a) Kết quả dự báo NARMA-10/Santa Fe; (b) Pipeline 1 bước QRC: encoding → reservoir update → measurement → readout tuyến tính'),
    'PHẦN 3 · Hamiltonian','Hình gốc: kiến trúc spin-chain và kết quả benchmark'),
 ]),
 dict(title='QRC không phải 1 công thức cố định — 4 bài literature review',bullets=['Kutvonen 2020: kỹ thuật Hamiltonian','Mujal 2021: cơ hội đa nền tảng','Innocenti 2023 & Kornjača 2024: giới hạn & quy mô thật'],slides=[
   sl(table(['Bài báo','Góc nhìn','Phát hiện chính (số liệu thật)'],
      [['Kutvonen, Fujii & Sagawa (2020)','Kỹ thuật Hamiltonian (Ising fully-connected)','Tương tác Jᵏ tăng memory capacity tới 50%; OTOC liên hệ scrambling↔độ chính xác trí nhớ; demo thật trên giá cổ phiếu'],
       ['Mujal et al. (2021)','Tổng quan cơ hội đa nền tảng (review)','QRC "NISQ-friendly" vì không cần gradient qua reservoir; platform-agnostic (siêu dẫn/ion bẫy/photonics/spin); thách thức đo lường tăng mũ theo N'],
       ['Innocenti et al. (2023)','Giới hạn lý thuyết hình thức','QELM ≡ 1 effective measurement; huấn luyện QELM ≈ tái tạo đặc trưng đo của thiết bị'],
       ['Kornjača et al. (2024, QuEra)','Thực nghiệm quy mô lớn trên phần cứng thật','108 qubit analog neutral-atom (thí nghiệm QML lớn nhất khi công bố); MNIST 3/8 accuracy=0.935; gradient-free, né barren plateaus']]),
    'PHẦN 3bis · Literature review QRC/QELM','4 góc nhìn bổ sung nhau: kỹ thuật, cơ hội, giới hạn, quy mô thật',
    explain='Đọc 1 bài QRC duy nhất dễ cho cái nhìn phiến diện. Bộ 4 bài này cho bức tranh cân bằng: Kutvonen chỉ ra CÁCH tối ưu Hamiltonian; Mujal giải thích TẠI SAO QRC hợp NISQ; Innocenti cảnh báo GIỚI HẠN lý thuyết; Kornjača chứng minh đã chạy THẬT ở quy mô 108 qubit — không chỉ là ý tưởng trên giấy.'),
   sl(callout('good','Bài học thiết kế cho hướng mở rộng QRC-ENSO của dự án','(1) Loại kết nối Hamiltonian (lân cận gần vs. fully-connected vs. Jᵏ suy giảm) là 1 siêu tham số cần khảo sát, không có công thức "đúng" sẵn (Kutvonen). (2) QRC hợp NISQ vì gradient-free — đúng hướng khả thi gần hạn cho 1 dự án master (Mujal, Kornjača). (3) Chi phí readout tăng mũ theo N là giới hạn thực tế khi mở rộng số qubit mã hoá chuỗi ENSO dài (Mujal, Innocenti).')
    +callout('warn','Tránh overclaim','108 qubit (Kornjača) là kỷ lục quy mô CHO BÀI TOÁN CLASSIFICATION/benchmark chuẩn — KHÔNG đồng nghĩa QRC đã được chứng minh ở quy mô đó cho bài toán ENSO/climate cụ thể của dự án; đây vẫn là hướng NGHIÊN CỨU MỞ, cần tự thực nghiệm.'),
    'PHẦN 3bis · Literature review QRC/QELM','Áp dụng vào hướng mở rộng QRC-ENSO: 3 bài học + 1 lời cảnh báo'),
 ]),
 dict(title='References',bullets=['Hình đã dùng trong module này'],slides=[
   sl(ul(['Fig. 1 — Ramon-Escandell, Riera & Płodzień (2026). "From quantum reservoirs to quantum extreme learning machines through a nearest-neighbor spin chain with tunable quantum memory." arXiv:2608.28440v1. Trang 2.']),
    'PHẦN 4 · References','Nguồn hình ảnh'),
 ]),
]

quiz=B.items
module_page('m2','02-reservoir-computing-qrc',
  title='M2 · Reservoir Computing & QRC',
  subtitle='Từ vanishing gradient tới spin-chain lượng tử có trí nhớ điều chỉnh được',
  source=SRC, status=f'HOÀN CHỈNH phần lõi — {len(quiz)} câu quiz bám sát nội dung đã đọc full-text',
  parts=parts, quiz_items=quiz,
  notes='<h2>Ghi chú</h2><p>Hamiltonian Eq.(1), kiến trúc explicit/memory register, 2 benchmark NARMA-10/Santa Fe, phương pháp Bayesian Optimization: trích trực tiếp từ bản PDF full-text đã verify. Phần lịch sử RC (BPTT, ESN, LSM, fading memory) là kiến thức chuẩn ngành (Jaeger 2001; Maass 2002), không trích số liệu riêng của paper. Mục literature review QRC/QELM bổ sung trích từ 4 bài full-text verify khác (Kutvonen 2020, Mujal 2021, Innocenti 2023, Kornjača 2024).</p>',
  notebook_links=[('m2_verify_rc_narma10.ipynb (ESN cổ điển train thật trên NARMA-10, đã chạy 0 lỗi)','../../notebooks/m2_verify_rc_narma10.ipynb')])
print('Module 2 xong.')
