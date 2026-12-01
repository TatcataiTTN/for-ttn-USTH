# -*- coding: utf-8 -*-
import sys,os
sys.path.insert(0,os.path.dirname(__file__))
from hx import *
from qcore import Bank, audit, balance_length
from sitelib import module_page

B=Bank('m4',seed=4)
SRC='Deng, Li, Li, Du, He (2026), arXiv:2602.04770v2, "Generative Modeling via Drifting" (full-text verify) + lịch sử generative model chuẩn ngành (Kingma&Welling 2013, Goodfellow 2014, Sohl-Dickstein 2015, Lipman 2022) + 6 bài literature review downscaling khí hậu bằng generative model (Addison 2024 CPMGEM, Schmidt 2024, Watt&Mansfield 2024, Shidqi 2023, Wetherell 2026, Debeire 2026 PCAFM) — full-text verify'

B.add('"Pushforward" trong generative modeling, theo định nghĩa paper Drifting, nghĩa là gì?',
    'q = f#pε — mạng f biến đổi phân phối nguồn (noise) pε thành phân phối q, với mục tiêu q xấp xỉ phân phối dữ liệu p_data',
    ['f là một phép chiếu từ không gian 3D xuống 2D để giảm chiều dữ liệu','f#pε là ký hiệu cho đạo hàm của f theo tham số ε','Pushforward chỉ áp dụng được cho phân phối rời rạc, không áp dụng phân phối liên tục'],
    'Paper định nghĩa chính xác: với f:R^C→R^D, x=f(ε)~q, ta gọi q=f#pε là pushforward distribution của pε dưới f — mục tiêu generative modeling là tìm f sao cho f#pε ≈ p_data.',level=1,topic='Pushforward')
B.add('Diffusion Model và Flow Matching thực hiện pushforward theo cách nào, khác Drifting Model ra sao?',
    'Diffusion/Flow Matching thực hiện pushforward LẶP LẠI NHIỀU BƯỚC tại thời điểm inference (sinh mẫu); Drifting Model học sự tiến hoá của pushforward trong lúc HUẤN LUYỆN, nên chỉ cần 1 bước (1-NFE) khi inference',
    ['Diffusion không hề thực hiện pushforward, chỉ Drifting mới có khái niệm này','Cả hai đều cần đúng 1000 bước inference, không có sự khác biệt','Flow Matching chỉ áp dụng được cho dữ liệu dạng văn bản, không áp dụng ảnh'],
    'Đây là sự khác biệt triết lý cốt lõi: Diffusion/Flow Matching phân rã 1 phép biến đổi phức tạp thành NHIỀU bước nhỏ dễ học hơn, thực hiện LẶP LẠI khi sinh mẫu; Drifting chuyển sự "lặp lại" đó sang quá trình HUẤN LUYỆN (các iteration SGD), nên mạng f cuối cùng chỉ cần áp dụng 1 lần duy nhất để sinh mẫu.',level=2,topic='Drifting-vs-Diffusion')
B.add('"Drift" của một mẫu x tại iteration huấn luyện i, theo định nghĩa paper, là gì?',
    'Δxᵢ := f_{i+1}(ε) − f_i(ε) — độ dịch chuyển của mẫu do cập nhật tham số của mạng f qua 1 bước huấn luyện',
    ['Δxᵢ là nhiễu Gaussian cộng thêm vào x ở mỗi bước lấy mẫu','Δxᵢ là gradient của loss function theo tham số θ','Δxᵢ là sai số làm tròn số học khi tính trên GPU'],
    'Khi mạng f được cập nhật từ bước i sang i+1 (do SGD), một mẫu x=f_i(ε) cố định ε sẽ dịch chuyển thành f_{i+1}(ε) — paper gọi độ dịch chuyển này là "drift" của mẫu, hệ quả trực tiếp của việc cập nhật tham số, KHÔNG phải một bước lấy mẫu lặp riêng biệt.',level=2,topic='Drift-definition')
B.add('"Drifting field" Vp,q(x) được paper định nghĩa dưới dạng kỳ vọng nào?',
    'Vp,q(x) = E_{y+~p} E_{y-~q} [K(x, y+, y-)] — kỳ vọng của 1 kernel K theo cả phân phối đích p và phân phối hiện tại q',
    ['Vp,q(x) = p(x) - q(x) (hiệu trực tiếp 2 hàm mật độ)','Vp,q(x) = ∇log p(x) (score function của phân phối đích, giống diffusion)','Vp,q(x) là 1 hằng số không đổi cho mọi x'],
    'Paper định nghĩa trường drift qua kỳ vọng kép trên mẫu dương y+ từ p (thường là p_data) và mẫu âm y- từ q (phân phối hiện tại của mạng): Vp,q(x)=E_{y+~p}E_{y-~q}[K(x,y+,y-)] — khác hẳn score function ∇log p(x) của diffusion (không cần ước lượng gradient log-density).',level=2,topic='Drifting-field')
B.add('Tính chất "anti-symmetric" (Proposition 3.1) của trường drift, Vp,q(x) = −Vq,p(x), dẫn tới điều gì khi p=q?',
    'Khi p=q thì V=0 — các mẫu ngừng "trôi" (dừng cập nhật), đạt trạng thái cân bằng vì mạng đã tạo ra đúng phân phối dữ liệu',
    ['Khi p=q thì V tiến tới vô cực, mạng phát nổ (diverge)','Tính chất này chỉ đúng cho dữ liệu rời rạc, không đúng cho ảnh liên tục','Anti-symmetric nghĩa là trường luôn âm, không bao giờ dương'],
    'Đây là điều kiện "điểm cân bằng" cốt lõi của thiết kế: Vp,q=-Vq,p kéo theo V=0 khi q=p (đổi vai trò 2 phân phối giống nhau phải cho kết quả đối nhau, chỉ 0 thoả mãn cả 2 chiều) — đúng mục tiêu generative modeling: mạng "ngừng học thêm" khi đã khớp đúng phân phối dữ liệu.',level=3,topic='Theory')
B.add('Loss function huấn luyện Drifting Model dùng kỹ thuật "stop-gradient" ở đâu, và vì sao?',
    'Stop-gradient áp lên phần Vp,q(fθ(ε)) trong công thức loss — vì back-propagate trực tiếp qua 1 trường phụ thuộc vào phân phối (q) là rất khó/không khả thi',
    ['Stop-gradient áp lên toàn bộ input ε, khiến mạng không học được gì cả','Stop-gradient chỉ dùng khi huấn luyện trên GPU, không cần khi dùng CPU','Stop-gradient thay thế hoàn toàn cho thuật toán SGD, không cần tối ưu hoá nào khác'],
    'Vì V phụ thuộc vào q_θ (phân phối sinh ra bởi chính mạng đang huấn luyện) nên lan truyền gradient trực tiếp QUA V là không đơn giản (gradient qua một phân phối). Giải pháp: dùng stop-gradient trên phần "đích" (fθ(ε)+V), chỉ để gradient chảy qua fθ(ε) ở phần "dự đoán" — khiến việc huấn luyện trở thành bài toán hồi quy đơn giản: kéo fθ(ε) về gần đích đã bị "đóng băng gradient".',level=3,topic='Loss-function')
B.add('Trên benchmark ImageNet 256×256, paper Drifting đạt FID bao nhiêu ở cấu hình latent và pixel?',
    'FID 1.54 (latent) / 1.61 (pixel)',['FID 15.4 (latent) / 16.1 (pixel)','FID 0.154 (latent) / 0.161 (pixel)','FID không được báo cáo cho ImageNet, chỉ có CIFAR-10'],
    'Paper báo cáo FID 1.54 (không gian latent) và 1.61 (không gian pixel) trên ImageNet 256×256 — tốt nhất trong nhóm phương pháp sinh một bước (1-NFE) tại thời điểm công bố, cạnh tranh với các phương pháp đa bước.',level=1,topic='Benchmark')
B.add('VAE (Kingma & Welling, 2013) huấn luyện bằng cách tối ưu hoá đại lượng gì?',
    'ELBO (Evidence Lower Bound) — gồm 1 số hạng reconstruction loss và 1 số hạng KL divergence',['Chỉ tối ưu reconstruction loss thuần, không có số hạng nào khác','Adversarial loss giữa generator và discriminator (giống GAN)','Score matching loss (giống diffusion/score-based model)'],
    'VAE tối ưu ELBO = reconstruction loss (dữ liệu tái tạo gần dữ liệu gốc) + KL divergence (phân phối latent gần phân phối tiên nghiệm, thường Gaussian chuẩn) — khác biệt rõ với GAN (đối kháng) và Diffusion (score/denoising).',level=1,topic='Lineage-VAE')
B.add('GAN (Goodfellow et al., 2014) khác Drifting Model ở điểm nào về cách huấn luyện?',
    'GAN huấn luyện qua tối ưu hoá đối kháng (minimax) giữa generator và discriminator; Drifting KHÔNG dùng tối ưu hoá đối kháng, chỉ dùng 1 loss hồi quy đơn (có stop-gradient)',
    ['GAN và Drifting dùng chung đúng 1 loss function, không có khác biệt','GAN không có khái niệm generator, chỉ có discriminator','Drifting cũng cần 1 discriminator riêng như GAN'],
    'Bài báo Drifting nêu rõ: "unlike GANs, our method does not rely on adversarial optimization" — đây là một trong những điểm khác biệt được paper tự nhấn mạnh khi so sánh với GAN.',level=2,topic='Lineage-GAN')

# ---- CPMGEM (Addison et al. 2024, Bristol, JAMES, full-text verify) ----
B.add('CPMGEM (Addison et al. 2024, Bristol, JAMES) dùng diffusion model để làm gì?',
    'Giả lập (emulate) mưa từ mô phỏng khí hậu khu vực độ phân giải km (km-scale UK regional climate simulation) với chi phí tính toán thấp hơn nhiều',
    ['Dự báo thời tiết thời gian thực (nowcasting) cho 1 giờ tới','Phân loại ảnh vệ tinh mây','Tạo dữ liệu tổng hợp hoàn toàn không liên quan tới mô hình khí hậu thật nào'],
    'CPMGEM là bộ giả lập (emulator) bằng diffusion model, học tái tạo đầu ra mưa của 1 mô hình khí hậu khu vực (CPM) độ phân giải 2.2km mà không cần chạy lại mô hình vật lý đầy đủ (rất tốn tính toán).',level=1,topic='CPMGEM')
B.add('CPMGEM (Addison et al. 2024) downscale mưa từ độ phân giải nào xuống độ phân giải nào?',
    'Từ 60km (độ phân giải GCM điều khiển) xuống 8.8km',['Từ 8.8km xuống 60km (ngược hướng)','Từ 1km xuống 100m','Không có downscale, chỉ emulate cùng 1 độ phân giải'],
    'CPMGEM nhận input ở độ phân giải 60km (của GCM điều khiển) và downscale xuống 8.8km, độ phân giải thời gian ngày (daily-mean) — giả lập đầu ra mô hình khí hậu khu vực (CPM) gốc 2.2km.',level=1,topic='CPMGEM')
B.add('Vai trò của CPMGEM trong câu chuyện lineage generative model của M4 là gì?',
    'Một ví dụ THẬT của việc áp dụng Diffusion Model (nhánh "nhiều bước lúc inference" ở Phần 2) cho đúng bài toán downscaling khí hậu — không phải ảnh tự nhiên/dữ liệu tổng hợp',
    ['Một ví dụ của chính paper Drifting','Một ví dụ không liên quan gì tới Diffusion Model','Một ví dụ của VAE/GAN, không phải Diffusion'],
    'CPMGEM minh hoạ cụ thể Diffusion Model (đã học lý thuyết ở Phần 2) áp dụng CHO ĐÚNG lĩnh vực dự án (downscaling mưa khí hậu) — cầu nối giữa lý thuyết generative model trừu tượng và ứng dụng khí hậu thực tế.',level=2,topic='CPMGEM')
# ---- ScoreBased2024 (Schmidt et al., Tübingen, full-text verify) ----
B.add('Schmidt et al. (2024/2025, Tübingen) đề xuất khung sinh dữ liệu gì cho downscaling mô phỏng khí hậu?',
    'Khung sinh xác suất (probabilistic), đảm bảo tính NHẤT QUÁN THEO KHÔNG GIAN-THỜI GIAN (spatiotemporally coherent)',
    ['Khung xác định (deterministic) duy nhất, không có yếu tố xác suất','Khung chỉ áp dụng cho 1 điểm đơn lẻ, không xử lý được trường không gian','Khung chỉ hoạt động trên dữ liệu đã downscale sẵn, không tự downscale được'],
    '1 generative framework (score-based diffusion) tạo downscaling PROBABILISTIC (nhiều mẫu khả dĩ) nhưng vẫn nhất quán không gian-thời gian — quan trọng vì downscale "mù" từng điểm/khung hình riêng lẻ dễ tạo chuỗi phi vật lý.',level=2,topic='ScoreBased')
B.add('"Spatiotemporally coherent" (nhất quán không gian-thời gian) là yêu cầu quan trọng khi dùng generative model cho downscaling vì lý do gì?',
    'Vì nếu sinh từng khung hình/điểm độc lập, kết quả có thể tạo ra chuỗi thời gian/trường không gian phi vật lý (vd mưa "nhấp nháy" giữa các bước liền kề không có nguyên nhân khí tượng)',
    ['Vì lý do duy nhất là tiết kiệm bộ nhớ RAM','Vì các mô hình khí hậu không bao giờ có cấu trúc không gian-thời gian','Đây chỉ là yêu cầu thẩm mỹ, không ảnh hưởng tính đúng đắn khoa học'],
    'Dữ liệu khí hậu có cấu trúc vật lý nội tại theo không gian (mưa lan truyền liên tục qua ô lưới lân cận) và thời gian (hệ thống thời tiết tiến triển mượt) — generative model sinh "mù" từng điểm dễ phá vỡ ràng buộc vật lý ngầm này.',level=2,topic='ScoreBased')
# ---- WattMansfield2024 (Stanford, full-text verify) ----
B.add('Watt & Mansfield (2024, Stanford) nghiên cứu ứng dụng nào của diffusion model cho dữ liệu khí hậu?',
    'Downscaling (super-resolution) dữ liệu khí hậu bằng diffusion model',['Nén dữ liệu khí hậu để lưu trữ','Dịch ngôn ngữ tự nhiên cho báo cáo thời tiết','Phát hiện bất thường trong cảm biến vệ tinh'],
    'Bài báo thuộc nhóm nghiên cứu downscaling bằng diffusion (cùng dòng CPMGEM, ScoreBased2024) — cung cấp thông tin chi tiết độ phân giải cao cho nhà hoạch định chính sách từ dữ liệu mô hình thô độ phân giải thấp.',level=1,topic='WattMansfield')
B.add('Điểm chung giữa CPMGEM (Addison 2024), ScoreBased (Schmidt 2024), và WattMansfield (2024) là gì?',
    'Cả 3 đều dùng họ Diffusion Model (không phải GAN hay VAE) để giải bài toán downscaling khí hậu — cùng 1 "làn sóng" nghiên cứu downscaling-bằng-diffusion giai đoạn 2024',
    ['Cả 3 đều dùng chính xác kiến trúc Drifting Model','Cả 3 không liên quan gì tới generative model','Cả 3 là cùng 1 nhóm tác giả duy nhất'],
    '3 nghiên cứu độc lập (Bristol, Tübingen, Stanford) cùng hội tụ về Diffusion Model cho downscaling khí hậu cùng giai đoạn 2024 — xu hướng nghiên cứu mạnh, đúng bối cảnh "Diffusion là phương pháp dẫn đầu hiện tại" mà bài FlowMatching2026 sau này tự nhận định.',level=2,topic='WattMansfield')
# ---- ConditionalDDPM2023 (Shidqi et al., KAIST/IBS, full-text verify) ----
B.add('Shidqi et al. (2023, KAIST/IBS) dùng Conditional Diffusion Model sinh dữ liệu mưa khu vực độ phân giải cao, với input điều kiện (condition) lấy từ đâu?',
    'Từ mô phỏng mô hình khí hậu CESM (Community Earth System Model)',
    ['Từ ảnh vệ tinh thời gian thực duy nhất, không dùng mô hình khí hậu nào','Từ dữ liệu văn bản báo cáo thời tiết','Không có điều kiện nào, mô hình sinh ngẫu nhiên hoàn toàn không điều kiện'],
    '"Conditional" nghĩa là quá trình sinh mẫu (denoising) được ĐIỀU KIỆN HOÁ trên đầu ra mô phỏng CESM độ phân giải thô — mô hình "vẽ thêm chi tiết" độ phân giải cao phù hợp điều kiện lớn đã cho, không sinh ngẫu nhiên tự do.',level=2,topic='ConditionalDDPM')
B.add('Vì sao cả ConditionalDDPM2023 (CESM) VÀ CPMGEM2024 (UK regional model) đều chọn diffusion CÓ ĐIỀU KIỆN thay vì diffusion KHÔNG điều kiện cho downscaling?',
    'Vì mục tiêu là tái tạo đúng trường mưa độ phân giải cao ỨNG VỚI 1 trạng thái khí hậu lớn cụ thể đã cho — downscaling về bản chất là 1 bài toán có điều kiện',
    ['Vì diffusion không điều kiện không tồn tại về mặt lý thuyết','Vì diffusion có điều kiện luôn nhanh hơn không điều kiện ở mọi trường hợp','Lý do ngẫu nhiên, không có cơ sở kỹ thuật nào'],
    'Downscaling là ánh xạ có điều kiện (low-res→high-res cùng 1 thời điểm/trạng thái cụ thể), khác bài toán sinh ảnh tự do (unconditional) — cần mô hình "biết" trạng thái lớn đầu vào để sinh chi tiết PHÙ HỢP, không phải chi tiết "đẹp nhưng sai bối cảnh".',level=3,topic='ConditionalDDPM')
# ---- FlowMatching2026 (Wetherell, Met Office, full-text verify — bài so sánh trực tiếp quan trọng nhất) ----
B.add('Wetherell (2026, Met Office) so sánh Flow Matching với phương pháp nào làm baseline cho downscaling mưa đối lưu (convective-scale)?',
    'CPMGEM — chính bài diffusion model đã học ở phần này (Addison et al. 2024)',['Chỉ so sánh với nội suy tuyến tính đơn giản','Chỉ so sánh với GAN, không so sánh với diffusion nào','Không so sánh với baseline nào, chỉ báo cáo kết quả tuyệt đối'],
    'Wetherell (2026) benchmark TRỰC TIẾP Flow Matching so với CPMGEM (score-based diffusion, Addison et al. 2024) trên cùng miền dữ liệu (Singapore, downscale 8km→2km) — so sánh công bằng, cùng bài toán, cùng vùng địa lý.',level=2,topic='FlowMatching-vs-CPMGEM')
B.add('Kết quả CRPS (Continuous Ranked Probability Score, thấp hơn=tốt hơn) của Flow Matching so với CPMGEM trong Wetherell (2026) là bao nhiêu?',
    'Flow Matching 4,59 mm/ngày so với CPMGEM 4,70 mm/ngày — Flow Matching tốt hơn',
    ['Flow Matching 47,0 so với CPMGEM 4,59 — CPMGEM tốt hơn nhiều','Cả 2 đạt CRPS bằng nhau tuyệt đối','CRPS không đo được cho bài toán này'],
    'Table 1 của bài báo: Flow Matching đạt CRPS=4.59 mm/ngày, CPMGEM đạt CRPS=4.70 mm/ngày (tính trên tập test 2050-2059, ensemble 32 thành viên) — Flow Matching nhỉnh hơn.',level=2,topic='FlowMatching-vs-CPMGEM')
B.add('Ngoài CRPS thấp hơn, Flow Matching còn vượt trội CPMGEM ở khía cạnh chi phí tính toán nào?',
    'Chi phí lấy mẫu (sampling cost) chỉ bằng 1/3 — 100 lượt tính mạng (network evaluations) so với 300 lượt của CPMGEM, cho mỗi mẫu sinh ra',
    ['Chi phí huấn luyện (training) rẻ hơn 100 lần','Chi phí lưu trữ dữ liệu rẻ hơn','Không có khác biệt nào về chi phí tính toán, chỉ khác độ chính xác'],
    'Flow Matching đạt CRPS thấp hơn VỚI chi phí lấy mẫu chỉ 1/3 CPMGEM (100 vs 300 network evaluations/mẫu) — vừa chính xác hơn vừa rẻ hơn, kết quả thuyết phục cho việc cân nhắc Flow Matching/Drifting thay Diffusion thuần.',level=2,topic='FlowMatching-vs-CPMGEM')
B.add('Vùng địa lý cụ thể được Wetherell (2026) chọn làm miền thử nghiệm downscaling convective-scale là ở đâu?',
    'Singapore (và vùng lân cận bán đảo Mã Lai/Đông Nam Á), dùng dữ liệu Third National Climate Change Study của Singapore (V3)',
    ['Vương quốc Anh (giống CPMGEM gốc)','Việt Nam','Toàn bộ bề mặt Trái Đất (global)'],
    'Bài báo dùng dữ liệu V3 — 6 GCM CMIP6 downscale xuống 8km bao phủ phần lớn Đông Nam Á, rồi xuống 2km cho vùng quanh Singapore — đáng chú ý vì đây là khu vực ĐỊA LÝ GẦN với Việt Nam/Biển Đông của chính dự án này.',level=2,topic='FlowMatching-vs-CPMGEM')
B.add('Vì sao kết quả Wetherell (2026) — Flow Matching vượt CPMGEM (Diffusion) — có ý nghĩa trực tiếp cho hướng "Drifting Model" (trọng tâm M4) của dự án?',
    'Vì cho bằng chứng THẬT rằng phương pháp "họ hàng" Flow Matching (ít bước hơn Diffusion truyền thống) có thể VỪA chính xác hơn VỪA rẻ hơn cho đúng bài toán downscaling mưa — củng cố động lực thử Drifting (còn "rẻ" hơn nữa, chỉ 1-NFE) cho bài toán tương tự',
    ['Không có ý nghĩa gì, Flow Matching và Drifting hoàn toàn không liên quan','Kết quả này chứng minh Diffusion luôn tốt hơn mọi phương pháp khác','Kết quả này chỉ áp dụng được cho ảnh tự nhiên, không áp dụng được cho khí hậu'],
    'Mảnh ghép nối M4 (lý thuyết Drifting) với ứng dụng khí hậu thật: Flow Matching (ít bước hơn Diffusion) đã THẮNG Diffusion về cả độ chính xác (CRPS) lẫn chi phí (1/3 sampling cost) cho downscaling mưa — xu hướng "ít bước hơn, tốt hơn" đúng hướng Drifting (1-NFE) tiếp tục đẩy xa hơn.',level=3,topic='FlowMatching-vs-CPMGEM')
# ---- PCAFM2026 (Debeire et al., DLR/TUM/Columbia, full-text verify) ----
B.add('PCAFM (Physics-Constrained Adaptive Flow Matching, Debeire et al. 2026) bổ sung ràng buộc gì vào Flow Matching cho downscaling khí hậu?',
    'Ràng buộc bảo toàn (conservation constraints) — đảm bảo đầu ra downscale ở độ phân giải cao, khi tổng hợp lại, phải NHẤT QUÁN với giá trị quy mô lớn ban đầu',
    ['Ràng buộc về màu sắc hiển thị của bản đồ','Ràng buộc về định dạng file lưu trữ (NetCDF vs HDF5)','Không có ràng buộc nào, chỉ là Flow Matching thuần'],
    'PCAFM thêm "soft conservation losses" phạt khi việc tổng hợp không gian của dự báo chi tiết không khớp giá trị thô ban đầu — đảm bảo NHẤT QUÁN VẬT LÝ giữa 2 độ phân giải, vấn đề chung của downscaling thống kê/ML thuần tuý.',level=2,topic='PCAFM')
B.add('PCAFM (2026) báo cáo mức giảm sai số bảo toàn (conservation error) bao nhiêu so với baseline?',
    'Giảm 41% (và lên tới 52% trong 1 số cấu hình)',['Giảm 4,1% (rất nhỏ, không đáng kể)','Tăng 41% (tệ hơn baseline)','Giảm 100% (loại bỏ hoàn toàn sai số)'],
    'Bài báo báo cáo PCAFM giảm sai số bảo toàn 41% nói chung, tới 52% trong 1 số thiết lập cụ thể, đồng thời giảm MỘT NỬA (halves) độ lệch ướt (wet bias) của mưa so với baseline Flow Matching thuần không ràng buộc vật lý.',level=2,topic='PCAFM')
B.add('"ConFIG operator" được PCAFM (2026) dùng để giải quyết vấn đề gì khi kết hợp 2 mục tiêu huấn luyện (loss sinh mẫu + loss bảo toàn vật lý)?',
    'Đảm bảo tiến triển KHÔNG ÂM (non-negative progress) đồng thời cho CẢ HAI mục tiêu khi chúng xung đột nhau',
    ['Tăng tốc độ huấn luyện lên gấp 10 lần, không liên quan tới xung đột gradient','Chỉ áp dụng cho giai đoạn inference, không áp dụng lúc huấn luyện','Loại bỏ hoàn toàn 1 trong 2 loss, chỉ giữ lại 1 cái'],
    'Khi có nhiều mục tiêu (vừa khớp phân phối dữ liệu vừa bảo toàn vật lý), gradient 2 loss có thể xung đột — ConFIG operator tìm hướng cập nhật đảm bảo CẢ HAI mục tiêu đều tiến triển, tránh 1 loss "lấn át" hoàn toàn loss kia.',level=3,topic='PCAFM')
B.add('PCAFM (2026, Apr) là bước mới nhất trong dòng "Diffusion→Flow Matching→Physics-Constrained Flow Matching" cho downscaling khí hậu — nó cho thấy xu hướng cải tiến nào?',
    'Xu hướng tích hợp RÀNG BUỘC VẬT LÝ TƯỜNG MINH (không chỉ dựa thuần dữ liệu) vào kiến trúc generative hiện đại — hướng "physics-informed generative modeling" ngày càng quan trọng cho khoa học khí hậu',
    ['Xu hướng loại bỏ hoàn toàn yếu tố vật lý, chỉ dựa vào dữ liệu thuần tuý','Xu hướng quay lại dùng GAN thay vì Flow Matching','Không có xu hướng rõ rệt nào, mỗi bài báo là 1 hướng ngẫu nhiên riêng lẻ'],
    'Dòng phát triển CPMGEM/ScoreBased/WattMansfield (Diffusion thuần, 2024) → FlowMatching (ít bước hơn, 2026) → PCAFM (Flow Matching + ràng buộc bảo toàn, 2026): generative model cho khoa học khí hậu ngày càng cần tích hợp vật lý miền, không chỉ tối ưu thống kê thuần — bài học quan trọng nếu dự án tự thiết kế ứng dụng Drifting cho ENSO/downscaling.',level=2,topic='PCAFM')

print('M4 added:',len(B.items))
balance_length(B.items)
print('AUDIT (after balance):',audit(B.items))

parts=[
 dict(title='Lịch sử Generative Model: VAE → GAN → Flow',bullets=['VAE (ELBO)','GAN (đối kháng)','Normalizing Flows'],slides=[
   sl(table(['Phương pháp','Năm','Cách huấn luyện chính'],
      [['VAE (Kingma & Welling)','2013','Tối ưu ELBO = reconstruction + KL divergence'],
       ['GAN (Goodfellow et al.)','2014','Minimax đối kháng generator vs discriminator'],
       ['Normalizing Flows','~2015-2018','Chuỗi ánh xạ khả nghịch, tính exact likelihood']]),
    'PHẦN 1 · Lịch sử','Ba hướng đầu tiên của generative modeling hiện đại',
    explain='VAE dễ huấn luyện ổn định nhưng ảnh sinh ra thường mờ hơn GAN; GAN sinh ảnh sắc nét nhưng huấn luyện bất ổn định (mode collapse); Normalizing Flows cho phép tính likelihood chính xác nhưng kiến trúc bị hạn chế vì cần khả nghịch.'),
 ]),
 dict(title='Diffusion & Flow Matching: pushforward nhiều bước',bullets=['DDPM/score-based','Flow Matching','Hạn chế: nhiều bước inference'],slides=[
   sl(formula('Pushforward (định nghĩa chung, Eq.1 paper Drifting)','q = f#pε  (mạng f biến noise ε thành phân phối q, mục tiêu q ≈ p_data)',
      [('pε','phân phối nguồn, vd Gaussian'),('f','mạng neural, input noise, output dữ liệu'),('f#','ký hiệu pushforward do f gây ra')])
    +'<p>Diffusion (Sohl-Dickstein 2015, Ho 2020) và Flow Matching (Lipman 2022) đều thực hiện pushforward này bằng cách PHÂN RÃ thành nhiều bước nhỏ tại thời điểm <b>inference</b> (sinh mẫu) — mỗi bước biến đổi nhẹ mẫu nhiễu thành mẫu sạch hơn.</p>',
    'PHẦN 2 · Diffusion/Flow','Pushforward kiểu "nhiều bước lúc sinh mẫu"',
    explain='Hình dung: giống việc đi từ A đến B bằng nhiều bước nhỏ an toàn, mỗi bước dễ "tính toán đúng hướng" hơn là nhảy thẳng 1 bước lớn — đổi lại phải lặp hàng chục/hàng trăm bước mỗi lần sinh ảnh, rất chậm.'),
 ]),
 dict(title='Drifting Model: pushforward lúc huấn luyện',bullets=['Trường drift Vp,q','Tính chất anti-symmetric','Loss với stop-gradient'],slides=[
   sl(diag('../../diagrams/generative_lineage.svg','Dòng lịch sử Generative Model','VAE/GAN (2013-14) → Diffusion/Flow (2015-22) → Drifting (2026, 1-NFE)'),
    'PHẦN 3 · Drifting','Sơ đồ dòng lịch sử: từ VAE tới Drifting'),
   sl(formula('Trường drift (Eq.2, paper)','Vp,q(x) = E_{y+~p} E_{y-~q} [K(x, y+, y-)]',
      [('p','phân phối đích, thường = p_data'),('q','phân phối hiện tại của mạng'),('Tính chất','anti-symmetric: Vp,q = −Vq,p ⇒ V=0 khi p=q (điểm cân bằng)')]),
    'PHẦN 3 · Drifting','Trường drift và điểm cân bằng'),
   sl(formula('Loss huấn luyện (Eq. gần Eq.5, paper, rút gọn)','L = E_ε [ ‖ fθ(ε) − stopgrad( fθ(ε) + Vp,q(fθ(ε)) ) ‖² ]',
      [('stopgrad','chặn gradient chảy qua phần "đích" vì V phụ thuộc phân phối q, khó lan truyền ngược trực tiếp'),('Giá trị loss','bằng chính E‖V(f(ε))‖² — bình phương chuẩn của trường drift')])
    +callout('good','Kết quả','Mạng f cuối cùng chỉ cần 1 lần forward pass (1-NFE) để sinh mẫu — vì toàn bộ "sự lặp lại" đã xảy ra trong các bước SGD lúc huấn luyện, không phải lúc inference.'),
    'PHẦN 3 · Drifting','Loss function và vì sao sinh mẫu chỉ cần 1 bước'),
   sl(diag('../../figures/m4_drifting/fig1_pushforward.png','Fig. 1, Deng, Li, Li, Du & He 2026','q=f#p_prior (cam) tiến dần về p_data (xanh) qua các iteration huấn luyện 0→80; loss (trục y, log-scale) giảm tương ứng'),
    'PHẦN 3 · Drifting','Hình gốc: pushforward tiến hoá theo iteration huấn luyện'),
 ]),
 dict(title='Generative model cho downscaling khí hậu: 6 bài literature review',bullets=['Diffusion thuần (2024): 4 bài','Flow Matching thắng Diffusion (2026)','Physics-constrained Flow Matching (2026)'],slides=[
   sl(table(['Bài báo','Phương pháp','Bài toán & phát hiện chính'],
      [['Addison et al. (2024, CPMGEM)','Diffusion (score-based)','Emulate mưa CPM Anh 2.2km từ GCM 60km→8.8km'],
       ['Schmidt et al. (2024)','Diffusion (score-based)','Downscaling xác suất, nhất quán không gian-thời gian'],
       ['Watt & Mansfield (2024)','Diffusion','Downscaling/super-resolution khí hậu, Stanford'],
       ['Shidqi et al. (2023)','Conditional DDPM','Mưa khu vực độ phân giải cao, điều kiện hoá trên CESM'],
       ['Wetherell (2026)','Flow Matching vs CPMGEM','CRPS 4.59 vs 4.70 (thắng), 1/3 chi phí lấy mẫu (100 vs 300 NFE), miền Singapore'],
       ['Debeire et al. (2026, PCAFM)','Physics-Constrained Flow Matching','Giảm 41-52% sai số bảo toàn, giảm 1/2 wet bias, dùng ConFIG operator']]),
    'PHẦN 3bis · Literature review downscaling','4 bài Diffusion (2023-24) → Flow Matching thắng thế (2026) → thêm ràng buộc vật lý (2026)',
    explain='Đây chính là bức tranh THẬT của "Phần 2" (Diffusion/Flow Matching, lý thuyết trừu tượng) khi áp dụng cho ĐÚNG bài toán downscaling mưa khí hậu: làn sóng đầu (2023-24) dùng Diffusion thuần; làn sóng sau (2026) chuyển sang Flow Matching vì NHANH HƠN và CHÍNH XÁC HƠN; mới nhất (2026) còn thêm ràng buộc vật lý tường minh. Drifting (trọng tâm M4) tiếp nối đúng xu hướng "ít bước hơn" này, đẩy tới giới hạn 1-NFE.'),
   sl(callout('good','Vì sao quan trọng cho hướng mở rộng Drifting-climate của dự án','Wetherell (2026) chứng minh bằng SỐ LIỆU THẬT rằng giảm số bước sinh mẫu (Flow Matching ít bước hơn Diffusion) không đánh đổi độ chính xác — thậm chí CẢI THIỆN cả CRPS lẫn chi phí. Đây là bằng chứng thực nghiệm trực tiếp (không chỉ lý thuyết) ủng hộ việc thử Drifting (1-NFE, ít bước nhất có thể) cho bài toán downscaling/dự báo khí hậu của dự án.')
    +callout('warn','Giới hạn cần nêu rõ khi đề xuất','Cả 6 bài đều downscale KHÔNG GIAN TĨNH (ảnh/trường tại 1 thời điểm hoặc chuỗi ngắn) — CHƯA có bài nào trong 6 bài áp dụng Flow Matching/Drifting cho bài toán CHUỖI DÀI nhiều năm như ENSO/PDO (M1); đây vẫn là khoảng trống nghiên cứu thật, không phải đã có người làm.'),
    'PHẦN 3bis · Literature review downscaling','Bằng chứng ủng hộ Drifting + 1 khoảng trống nghiên cứu thật'),
 ]),
 dict(title='References',bullets=['Hình đã dùng trong module này'],slides=[
   sl(ul(['Fig. 1 — Deng, M., Li, H., Li, T., Du, Y. & He, K. (2026). "Generative Modeling via Drifting." arXiv:2602.04770v2. Trang 1.',
      'Addison et al. (2024, JAMES, arXiv:2407.14158); Schmidt et al. (2024/25, arXiv:2412.15361); Watt & Mansfield (2024, arXiv:2404.17752); Shidqi et al. (2023, arXiv:2312.07112); Wetherell (2026, arXiv:2606.00281); Debeire et al. (2026, arXiv:2604.03459) — 6 bài full-text verify, xem `06_Literature_Review_Mo_Rong/Generative_Drifting_Climate/`.']),
    'PHẦN 4 · References','Nguồn hình ảnh & bài báo'),
 ]),
]

quiz=B.items
module_page('m4','04-generative-model-drifting',
  title='M4 · Lịch sử Generative Model & Drifting',
  subtitle='VAE → GAN → Normalizing Flows → Diffusion/Flow Matching → Drifting Model (pushforward train-time, 1-NFE)',
  source=SRC, status=f'HOÀN CHỈNH — {len(quiz)} câu quiz bám full-text paper Drifting + lịch sử generative model chuẩn ngành',
  parts=parts, quiz_items=quiz,
  notes='<h2>Ghi chú</h2><p>Pushforward q=f#pε, trường drift Vp,q, tính chất anti-symmetric (Prop 3.1), loss với stop-gradient, FID 1.54/1.61 ImageNet: trích trực tiếp từ bản PDF full-text arXiv:2602.04770v2 đã verify. Lịch sử VAE/GAN/Flow là kiến thức chuẩn ngành (Kingma&Welling 2013; Goodfellow 2014; Lipman 2022), không trích số liệu riêng của paper Drifting. Mục literature review downscaling bổ sung trích từ 6 bài full-text verify khác (CPMGEM, ScoreBased, WattMansfield, ConditionalDDPM, FlowMatching2026, PCAFM2026).</p>')
print('Module 4 xong.')
