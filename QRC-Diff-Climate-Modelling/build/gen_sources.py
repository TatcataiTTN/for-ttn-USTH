"""Sinh trang Sources/Nguồn tài liệu — tổng hợp toàn bộ tài liệu đã dùng trong dự án + errata.
Theo mẫu trang "Sources and coverage" của site tham chiếu for-USTH/Calculus-1.
Hợp nhất 2 bản viết song song (1 bản chi tiết hơn về danh sách nguồn, 1 bản có thêm errata kỹ thuật
về bug frontend đã tự phát hiện/sửa) — giữ cả 2 phần, không bỏ nội dung nào."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from hx import table, callout, ul
from sitelib import page, write

def doi(d): return f'<a href="https://doi.org/{d}" target="_blank" rel="noopener">{d}</a>'
def arxiv(a): return f'<a href="https://arxiv.org/abs/{a}" target="_blank" rel="noopener">arXiv:{a}</a>'

body = []

body.append('<div class="usth-banner"><img src="../../assets/logos/usth_logo.png"><div><div class="t">Nguồn tài liệu &amp; Errata</div>'
    '<div class="s">Toàn bộ paper/dataset/textbook/luận văn đã dùng trong dự án — trạng thái verify thật, không che giấu điểm chưa chắc chắn</div></div></div>')
body.append('<p class="lead">Mọi số liệu/công thức trong 7 module đều bắt nguồn từ các tài liệu liệt kê dưới đây — '
    'đã đọc full-text và verify (không chỉ dựa vào abstract/tên bài), trừ khi ghi chú rõ ngược lại. '
    'Quartile Q1/Q2 ghi theo nguồn cụ thể (Crossref/Unpaywall/Resurchify) — phần lớn <b>chưa verify trực tiếp qua Scimago</b>, xem mục Errata cuối trang.</p>')

body.append('<h2>1. Hai bài báo nghiên cứu chính (3 giảng viên USTH)</h2>')
body.append(table(['Bài báo','Tác giả, năm','Venue','DOI','Trạng thái'],[
    ['Modulation of PDO and the Victoria mode on the ENSO–East Asian summer monsoon relationship','Nguyen-Le, Ngo-Duc, 2025','Journal of Climate 38(20)',doi('10.1175/JCLI-D-24-0626.1'),'✅ Đã tải + verify (PDF do user cung cấp trực tiếp, bài gốc đóng truy cập) — dùng M1, M4, M5'],
    ['The CMIP6-downscaled CORDEX-Southeast Asia (SEA) ensemble','Nguyen et al., 2026','Geoscientific Model Development 19(16)',doi('10.5194/gmd-19-7653-2026'),'✅ Đã tải + verify (open access, Copernicus) — dùng M4, M5'],
    ['(Bài #3 — compound heat/precip extremes)','—, 2025','Natural Hazards','10.1007/s11069-025-07696-0 (closed access)','📦 Archived — không tải được PDF (Unpaywall: oa_status closed), chỉ còn note thiết kế lý thuyết'],
]))

body.append('<h2>2. Phương pháp nền tảng (QRC, Drifting Model)</h2>')
body.append(table(['Bài báo','Tác giả, năm','Nguồn','Trạng thái'],[
    ['From quantum reservoirs to quantum extreme learning machines through a nearest-neighbor spin chain with tunable quantum memory','Ramon-Escandell, Riera, Płodzień, 2026',arxiv('2608.28440v1'),'✅ Đã tải — preprint, chưa xác nhận qua phản biện/tạp chí chính thức — dùng M2, M3'],
    ['Generative Modeling via Drifting','Deng, Li, Li, Du, He, 2026 (MIT/Harvard)',arxiv('2602.04770v2'),'✅ Đã tải — dùng M4, M5'],
    ['Drifting to Boltzmann: Million-Fold Acceleration in Boltzmann Sampling with Force-Guided Drifting','—, 2026',arxiv('2603.05527v1'),'✅ Đã tải — ứng dụng mở rộng (Boltzmann sampling), chưa dùng chi tiết trong slide'],
    ['One-Step Sampler for Boltzmann Distributions via Drifting','—, 2026',arxiv('2603.17579v1'),'✅ Đã tải — ứng dụng mở rộng, chưa dùng chi tiết trong slide'],
]))

body.append('<h2>3. Literature review mở rộng — 16 bài xét kỹ, 13 tải thành công (2020-2026)</h2>')
body.append('<p>Nhóm 1 — ENSO/PDO/Victoria Mode/EASM teleconnection:</p>')
body.append(table(['Bài báo','Tác giả, năm','Tạp chí','Quartile','Tải?'],[
    ['Interdecadal changes in EASM-ENSO teleconnection','Fan, Yang &amp; Fu, 2024','Geophysical Research Letters · '+doi('10.1029/2024GL111723'),'Q1 (chưa verify Scimago trực tiếp)','✗ Wiley chặn tải trực tiếp dù Unpaywall báo gold OA'],
    ['Enhanced North Pacific Victoria Mode in a Warming Climate','Ji et al., 2024','npj Climate and Atmospheric Science · '+doi('10.1038/s41612-024-00599-0'),'Q1 (chưa verify Scimago trực tiếp)','✅ Đã tải + verify'],
    ['North Pacific SST regime shift 2013/14','Xiao &amp; Ren, 2022/2023','Frontiers in Earth Science · '+doi('10.3389/feart.2022.987349'),'Q2 (phần lớn category Scimago, chưa verify trực tiếp)','✅ Đã tải + verify'],
    ['Enhancing predictability limits of ENSO with physics-guided Deep Echo State Networks','Zhang, Meng, Qiu et al., 2026','npj Climate and Atmospheric Science · '+doi('10.1038/s41612-026-01360-5'),'Q1 (chưa verify Scimago trực tiếp)','✅ Đã tải + verify — baseline ESN cổ điển trực tiếp cho hướng QRC'],
]))
body.append('<p>Nhóm 3 — Quantum Reservoir Computing / QELM:</p>')
body.append(table(['Bài báo','Tác giả, năm','Nguồn','Quartile','Tải?'],[
    ['Optimizing a quantum reservoir computer for time series prediction','Kutvonen, Fujii &amp; Sagawa, 2020','Scientific Reports · '+doi('10.1038/s41598-020-71673-9'),'Q1 (chưa verify Scimago trực tiếp)','✅ Đã tải + verify'],
    ['Long-term ENSO prediction with echo-state networks','Hassanibesheli, Kurths &amp; Boers, 2022','Environmental Research: Climate · '+doi('10.1088/2752-5295/ac7f4c'),'Q2 (chưa verify trực tiếp)','✗ IOPscience chặn bằng CAPTCHA'],
    ['Opportunities in Quantum Reservoir Computing and Extreme Learning Machines','Mujal et al., 2021','Advanced Quantum Technologies · '+doi('10.1002/qute.202100027'),'Q1 (chưa verify trực tiếp)','✅ Đã tải (bản '+arxiv('2102.11831v2')+', không phải bản journal cuối)'],
    ['Potential and limitations of quantum extreme learning machines','Innocenti et al., 2023','preprint · '+arxiv('2210.00780v4'),'Không áp dụng (preprint)','✅ Đã tải + verify'],
    ['Large-scale quantum reservoir learning with an analog quantum computer','Kornjača, Hu et al. (QuEra), 2024','preprint · '+arxiv('2407.02553'),'Không áp dụng (preprint)','✅ Đã tải + verify — phần cứng neutral-atom 108 qubit thật'],
]))
body.append('<p>Nhóm 4 — Generative/Diffusion/Flow Matching cho downscaling khí hậu:</p>')
body.append(table(['Bài báo','Tác giả, năm','Nguồn','Tải?'],[
    ['Machine learning emulation of precipitation via diffusion model (CPMGEM)','—, 2024',arxiv('2407.14158')+' (submitted to JAMES)','✅ Đã tải + verify'],
    ['A Generative Framework for Probabilistic, Spatiotemporally Coherent Downscaling','—, 2024/2025',arxiv('2412.15361'),'✅ Đã tải + verify'],
    ['Generative Diffusion-Based Downscaling for Climate','Watt &amp; Mansfield, 2024',arxiv('2404.17752'),'✅ Đã tải + verify'],
    ['Generating High-Resolution Regional Precipitation Using Conditional Diffusion Model','Shidqi et al. (KAIST), 2023',arxiv('2312.07112'),'✅ Đã tải + verify'],
    ['Flow Matching for Convective-Scale Precipitation Downscaling','Wetherell, 2026',arxiv('2606.00281'),'✅ Đã tải + verify'],
    ['Physics-Constrained Adaptive Flow Matching for Climate Downscaling (PC-AFM)','Debeire, Paçal, Gentine et al., 2026',arxiv('2604.03459'),'✅ Đã tải + verify — gần nhất với ý tưởng "Drifting có ràng buộc vật lý"'],
]))
body.append('<p style="font-size:.85rem;color:var(--muted)">Nhóm 2 (CORDEX/CMIP6 Đông Nam Á): không tìm thêm được bài Q1/Q2 nào khác ngoài bài #2 gốc — không nhồi bài yếu cho đủ số lượng.</p>')

body.append('<h2>4. Dataset mới phát hiện — CMIP6-VN (nâng từ abstract hội nghị lên bài Q1 đầy đủ)</h2>')
body.append(table(['Bài báo','Tác giả, năm','Venue','Quartile','Tải?'],[
    ['A 10-km CMIP6 downscaled dataset of temperature and precipitation for historical and future Vietnam climate','Tran-Anh, Ngo-Duc, Espagne, Trinh-Tuan, 2023','Scientific Data (Nature portfolio) · '+doi('10.1038/s41597-023-02159-2'),'Q1 (Resurchify/SJR 1.867, 2024 — gián tiếp, chưa confirm trực tiếp Scimago)','✅ Đã tải + verify'],
]))

body.append('<h2>5. Textbook / lecture notes nền tảng</h2>')
body.append(table(['Tài liệu','Tác giả','Loại','Ghi chú'],[
    ['Global Physical Climatology (2 bản: 2nd ed. + 1st ed. scan archive.org)','Dennis L. Hartmann','Textbook','Đã tải cả 2 bản (khác edition, không phải 2 cuốn khác nhau) — dùng M1'],
    ['Monsoon over China','Ding Yihui, 1994','Textbook kinh điển','Đã tải — verify đúng tác giả, chưa verify ISBN/ấn bản trực tiếp — dùng M1'],
    ['Downscaling Techniques for High-Resolution Climate Projections','Hayhoe, Kotamarthi, Mearns et al., 2021 (Cambridge)','Textbook','Đã tải — dùng M5'],
    ['Statistical downscaling and bias correction (slide IS-ENES3 Autumn School 2022)','Christian Pagé','Lecture slides — <b>KHÔNG phải sách</b>','⚠️ Errata: ban đầu định tải sách Maraun &amp; Widmann, thực tế tải được là slide bài giảng cùng chủ đề — giữ lại vì vẫn hữu ích, đã ghi rõ khác loại tài liệu'],
    ['GFD Program Woods Hole 2001 — Lecture 1 (ENSO phenomenology + equatorial waves) &amp; Lecture 2 (delayed oscillator)','Eli Tziperman','Lecture notes công khai (.edu)','⚠️ Tài liệu THAY THẾ cho Clarke (2008) "An Introduction to the Dynamics of El Niño and the Southern Oscillation" — sách thương mại Elsevier, không có bản OA hợp pháp, KHÔNG tải được — chưa đưa vào module nào, để tham khảo thêm nếu cần'],
]))

body.append('<h2>6. Luận văn liên quan — Nguyễn Huy Hoàng (USTH, 2440040)</h2>')
body.append('<p>"Precipitation Estimation by Leveraging Deep Learning Method" — hướng dẫn bởi TS. Nguyễn Xuân Thành (1 trong 3 giảng viên của dự án). <b>Luận văn thạc sĩ, KHÔNG phải journal, không gán quartile.</b> Dùng RNN/LSTM/GRU/TCN dự báo mưa trên VnGAD/VnCHIRPS/VnCMORPH — khai thác sâu cho M3 (nhánh lineage ConvLSTM/TrajGRU + ví dụ so sánh 4 kiến trúc), M5 (baseline + bộ metric đánh giá POD/FAR/CSI/HSS/KGE), và trang Lab.</p>')
body.append('<div class="callout warn"><b class="t">Flags giữ nguyên từ đánh giá gốc</b>'
    '<ul><li>Dataset VnGAD dùng trong luận văn: KHÔNG có trích dẫn nguồn trong toàn văn — nghi vấn nội bộ nhóm REMOSAT, chưa xác nhận công khai hay không.</li>'
    '<li>Chưa thử cài CDO trên Kaggle thật để xác nhận recheck được hay không.</li></ul></div>')

body.append('<h2>7. Abstract hội nghị iVCEES 2025/2026 (ICISE Quy Nhơn)</h2>')
body.append(table(['Abstract','Tác giả','Dùng ở module','Trạng thái'],[
    ['Assessing Future Heat Stress in Vietnam using physically-based WBGT','Nguyen-Le, Trinh-Tuan, Nguyen-Xuan, Nguyen-Duy, Ngo-Duc','M5 (case-study)','✅ Verify text + hình thật — abstract hội nghị, không quartile'],
    ['Two Centuries of Regional Climate Extremes: Multi-Scale Dynamical Downscaling','Tam Nguyen Ngoc-Minh, Thang M. Luong, Ngo-Duc','M1 (cầu nối)','✅ Verify text — ⚠️ CHƯA xác nhận dataset 200-năm/25km có công khai hay không'],
    ['Changes in Temperature and Rainfall Extremes under GWLs (nguồn CMIP6-VN ban đầu)','Tran-Anh, Ngo-Duc, Nguyen-Xuan, Woillez','M6','✅ Đã nâng cấp lên bài Q1 đầy đủ (xem mục 4 ở trên)'],
]))
body.append('<div class="callout info"><b class="t">Theo dõi (chưa có nội dung)</b>2 bài tại iVCEES2026 (12/2026) có tên rất giống bài #1/#2 đang dùng — "CORDEX-Southeast Asia: From CMIP5 Downscaling to a Fit-for-Purpose CMIP6" (Ngo Duc Thanh) và "Interdecadal Pacific Oscillation Modulation of ... Winter ENSO" (Nguyen-Le Dzung). Agenda chỉ có tên bài, CHƯA có abstract — không suy diễn nội dung.</div>')

body.append('<h2>⚠️ Errata — toàn bộ điểm đã tự phát hiện, không che giấu</h2>')
body.append('<h3>Nội dung / trích dẫn</h3>')
body.append(callout('warn','Quartile phần lớn chưa verify trực tiếp qua Scimago','Dựa trên Crossref/Unpaywall/Resurchify (nguồn gián tiếp) hoặc uy tín tạp chí đã biết rộng rãi — không phải lỗi, nhưng cần verify lại trước khi trích dẫn chính thức trong báo cáo/luận văn.'))
body.append(callout('warn','VnGAD (dataset chính trong luận văn Nguyễn Huy Hoàng) không có trích dẫn nguồn','Không rõ đây là dataset nội bộ nhóm REMOSAT hay đã công bố riêng — ảnh hưởng khả năng tái lập/truy cập dữ liệu nếu muốn recheck.'))
body.append(callout('warn','Dataset 200-năm/25km (20CRv3+WRF, "Two Centuries of Regional Climate Extremes")','Mới chỉ tồn tại ở dạng abstract hội nghị — đã search 2 vòng, KHÔNG tìm thấy công bố journal/repo đầy đủ.'))
body.append(callout('warn','3 bài literature review không tải được','Fan/Yang/Fu 2024 (GRL, Wiley chặn), Hassanibesheli 2022 (IOPscience CAPTCHA), Wang et al. 2024 (JGR-Atmospheres, chưa resolve URL) — có lý do cụ thể, không phải bỏ sót ngẫu nhiên.'))
body.append(callout('warn','Quiz-bias &amp; số câu quiz','Tổng số câu quiz toàn site (111 câu, 7 module) vẫn dưới mục tiêu ban đầu ~150/module — ưu tiên câu có nguồn thật hơn số lượng. Correct-longest-ratio đã hiệu chỉnh về ~0-0.33 cho M1-M6 bằng thuật toán đệm độ dài có kiểm soát; M7 (0.59) chưa áp dụng thuật toán mới.'))
body.append('<h3>Kỹ thuật / frontend (đã tự phát hiện qua Chrome headless thật, không phải curl/ImageMagick)</h3>')
body.append(ul([
    'Trang bìa (cover slide) của mọi module từng có tiêu đề MÀU TRẮNG trên nền trắng (vô hình) do lỗi CSS kế thừa từ bản nháp đầu tiên — sửa tại nguồn dùng chung (<code>sitelib.py</code>), áp dụng cho cả 7 module.',
    '2 sơ đồ SVG lineage (M3, M4) từng bị lỗi XML (dấu "&amp;" trong "Fujii &amp; Nakajima" không được escape) khiến sơ đồ không hiển thị — chỉ phát hiện được qua Chrome headless thật (ImageMagick/curl không báo lỗi này) — đã sửa.',
    'Logo trong banner USTH ở thân mỗi trang module từng trỏ sai 1 cấp thư mục (404 âm thầm) từ bản deploy đầu tiên — phát hiện qua audit toàn bộ ảnh, đã sửa tại nguồn dùng chung.',
    'Dataset CMIP6-VN ban đầu chỉ trích qua abstract hội nghị (33 mô hình) — sau tìm được bài gốc Scientific Data 2023 (35 mô hình), đã nâng cấp trích dẫn, giữ nguyên giải thích vì sao 2 con số khác nhau không phải lỗi dữ liệu.',
]))

body.append('<p class="modnav"><a href="../../index.html">← Về trang chủ</a></p>')

write('vi/sources/index.html', page('Nguồn & Errata', ''.join(body), 2,
    desc='Toàn bộ paper/dataset/textbook/luận văn đã dùng trong dự án, kèm errata trung thực', scripts=['theme.js']))
print('Da ghi vi/sources/index.html')
