import sys,os
sys.path.insert(0,os.path.dirname(__file__))
from hx import *
from qcore import Bank, audit, balance_length
from sitelib import module_page

B=Bank('m1',seed=1)
SRC='Nguyen-Le & Ngo-Duc (2025), "Modulation of PDO and the Victoria Mode on the ENSO-EASM relationship", J. Climate 38(20):5655-5670, DOI 10.1175/JCLI-D-24-0626.1 (bài #1, full-text verify) + Hartmann, Global Physical Climatology; Ding (1994), Monsoon over China + Ji et al. (2024, npj Clim Atmos Sci, DOI 10.1038/s41612-024-00599-0), Xiao & Ren (2022, Front. Earth Sci., DOI 10.3389/feart.2022.987349), Zhang et al. (2026, npj Clim Atmos Sci, DOI 10.1038/s41612-026-01360-5), Tziperman (2001) GFD Lecture Notes L1-L2 (full-text verify, cả 4 bài)'

# ---- câu hỏi gốc (bám trực tiếp nội dung paper #1 đã đọc full-text) ----
B.add('EASMI (Wang and Fan 1999) được định nghĩa dựa trên đại lượng nào?',
    'Độ lệch (shear) ngang chuẩn hoá của gió vĩ hướng 850-hPa giữa 2 vùng (5-15°N,90-130°E) và (22.5-32.5°N,110-140°E) trong JJA(0)',
    ['Áp suất mực biển trung bình JJA tại Đông Á','Lượng mưa tích luỹ mùa hè toàn Trung Quốc','Nhiệt độ mặt biển trung bình Biển Đông mùa hè'],
    'Paper #1 định nghĩa EASMI (Wang & Fan 1999; Wang et al. 2008) là độ lệch ngang chuẩn hoá của U850 giữa hai vùng nhiệt đới/cận nhiệt đới Đông Á trong JJA(0); EASMI âm = hoàn lưu nghịch đảo (anticyclonic) bất thường = gió mùa hè yếu.',level=1,topic='EASMI')
B.add('Hệ số tương quan giữa EASMI JJA(0) và chỉ số Niño-3.4 mùa đông trước NDJ(-1/0), tính trên toàn bộ 165 năm quan sát (không phân biệt pha ENSO), là bao nhiêu?',
    '-0.28 (p<0.01)',['+0.28 (p<0.01)','-0.51 (p<0.01)','+0.09 (không có ý nghĩa)'],
    'Paper #1 báo cáo tương quan âm -0.28 (p<0.01) trên toàn bộ 165 năm (COBE-SST2 + 20CRv3), xác nhận quan hệ ENSO-EASM nghịch tổng thể.',level=1,topic='ENSO-EASM')
B.add('Khi phân theo pha ENSO, tương quan EASMI-Niño3.4 mạnh hơn rõ rệt ở giai đoạn nào?',
    'Các mùa hè sau El Niño (hệ số đạt -0.51)',['Các mùa hè sau La Niña (hệ số đạt -0.51)','Cả hai pha đều bằng -0.51','Không có khác biệt giữa El Niño và La Niña'],
    'Bài báo chỉ ra r=-0.51 (p<0.01) ở các mùa hè sau El Niño, chỉ r=0.09 (không ý nghĩa) sau La Niña — thể hiện tính bất đối xứng trong tiến triển ENSO, nên phải tách riêng pha ENSO khi phân tích.',level=2,topic='ENSO-EASM')
B.add('Dữ liệu SST quan trắc dùng trong paper #1 là bộ nào, độ phân giải bao nhiêu?',
    'COBE-SST2 (Hirahara et al. 2014), lưới 1°×1°',['ERSSTv5, lưới 2°×2°','OISST, lưới 0.25°×0.25°','HadISST, lưới 1°×1°'],
    'Paper #1 dùng Centennial In Situ Observation-Based Estimates of SST version 2 (COBE-SST2; Hirahara et al. 2014) trên lưới 1°×1°.',level=1,topic='Dataset')
B.add('Dữ liệu tái phân tích hoàn lưu khí quyển dùng trong paper #1 là phiên bản nào?',
    'Ensemble mean của 20th Century Reanalysis version 3 (20CRv3)',['ERA5','JRA-55','MERRA-2'],
    'Paper #1 dùng ensemble mean của NOAA 20CRv3 cho hoàn lưu khí quyển, phối hợp với COBE-SST2 cho đại dương, trải dài 165 năm quan sát.',level=1,topic='Dataset')
B.add('4 nhóm pha tổ hợp PDO×Victoria Mode (VM) được dùng để phân tích composite trong paper #1 là gì?',
    'pPDO_pVM, pPDO_nVM, nPDO_pVM, nPDO_nVM',['pENSO_pVM, pENSO_nVM, nENSO_pVM, nENSO_nVM','pPDO_pENSO, pPDO_nENSO, nPDO_pENSO, nPDO_nENSO','Chỉ 2 nhóm: pPDO và nPDO'],
    'Bài báo chia dữ liệu thành 4 tổ hợp pha PDO (p/n) × VM (p/n) để kiểm tra quan hệ ENSO-EASM có bị điều biến bởi 2 dao động thập kỷ này không (Hình 1-8 của bài).',level=1,topic='Composite')
B.add('Phương pháp kiểm định ý nghĩa thống kê cho hệ số tương quan/hồi quy trong paper #1 dựa trên nguyên tắc nào?',
    'Kiểm định t hai phía, điều chỉnh số bậc tự do hiệu dụng N_eff theo tự tương quan trễ-1 (Bretherton et al. 1999)',['Kiểm định Mann-Kendall không tham số','Bootstrap 1000 lần không điều chỉnh tự tương quan','Kiểm định chi-bình phương trên bảng tần suất'],
    'Paper #1 dùng t-test hai phía với N_eff tính theo Bretherton et al. (1999), xét tự tương quan trễ-1 của cả 2 biến x,y — cách chuẩn để tránh phóng đại ý nghĩa khi dữ liệu khí hậu có tương quan thời gian.',level=2,topic='Statistics')
B.add('Victoria Mode (VM), giống PDO, được mô tả trong paper #1 có vai trò gì đối với tín hiệu khí quyển ngoại nhiệt đới?',
    'Đóng vai trò "cầu nối đại dương" (ocean bridge), truyền tải biến động khí quyển ngoại nhiệt đới vào vùng nhiệt đới',['Chỉ ảnh hưởng tới nhiệt độ bề mặt đất liền Trung Quốc','Không có vai trò vật lý, chỉ là chỉ số thống kê thuần','Chặn hoàn toàn tương tác ENSO-gió mùa'],
    'Theo bài báo, VM tương tự PDO, có thể hoạt động như "ocean bridge" truyền biến động ngoại nhiệt đới Thái Bình Dương vào vùng nhiệt đới, từ đó điều biến quan hệ ENSO-EASM.',level=2,topic='VM-PDO')
B.add('Ngưỡng dùng để xác định năm El Niño/La Niña trong paper #1 (dựa trên chỉ số ENSO) là gì?',
    '±0.5 (chuẩn hoá)',['±1.0','±1.5','±0.25'],
    'Paper #1 xác định El Niño và La Niña bằng ngưỡng ±0.5 trên chỉ số ENSO đã chuẩn hoá — ngưỡng phổ biến trong nhiều nghiên cứu ENSO.',level=1,topic='ENSO-EASM')
B.add('Paper #1 dùng dữ liệu mô phỏng mô hình nào để đối chiếu (so sánh quan trắc vs mô hình) cho quan hệ ENSO-EASM-PDO-VM?',
    'CESM2, ensemble 10 thành viên (CMIP5-class large ensemble)',['CMIP6 multi-model ensemble 30 mô hình','WRF khu vực độ phân giải cao','Chỉ dùng mô hình thống kê tuyến tính, không có mô hình động lực'],
    'Bài báo đối chiếu kết quả quan trắc với mô phỏng CESM2 10-member ensemble để kiểm tra tính bền vững của cơ chế điều biến PDO/VM trong mô hình động lực, không chỉ dựa vào thống kê quan trắc.',level=2,topic='Model')
# ---- kiến thức nền khí hậu (giáo trình Hartmann/kiến thức chuẩn, không trích trực tiếp số liệu bài báo) ----
B.add('Phản hồi Bjerknes (Bjerknes feedback) trong động lực ENSO mô tả cơ chế khuếch đại nào?',
    'SST ấm phía đông → yếu gió Tín phong → giảm trồi nước lạnh → SST ấm hơn (vòng khuếch đại dương-khí quyển)',['Gió mùa mùa hè mạnh lên làm giảm nhiệt độ đại dương','Băng cực tan làm tăng mực nước biển toàn cầu','Áp suất khí quyển tăng tuyến tính theo vĩ độ'],
    'Bjerknes feedback: SSTA dương ở Đông Thái Bình Dương làm yếu gió Tín phong (do giảm gradient áp suất Walker), gió yếu lại giảm trồi nước lạnh (upwelling), khiến SST ấm thêm — vòng phản hồi dương là lõi vật lý của ENSO.',level=1,topic='ENSO-theory')
B.add('Hoàn lưu Walker là hoàn lưu khí quyển theo hướng nào, liên kết vùng nào của Thái Bình Dương?',
    'Hoàn lưu theo chiều đông-tây (zonal) dọc xích đạo Thái Bình Dương, liên kết đối lưu Tây Thái Bình Dương ấm với giáng khí Đông Thái Bình Dương lạnh',['Hoàn lưu theo chiều bắc-nam (meridional) giữa 2 cực','Hoàn lưu chỉ tồn tại trong lớp biên khí quyển dưới 1km','Hoàn lưu đối lưu thẳng đứng không liên quan SST'],
    'Hoàn lưu Walker là vòng hoàn lưu đông-tây dọc xích đạo: không khí bốc lên ở vùng ấm/đối lưu mạnh (Tây TBD, Indonesia), di chuyển trên cao về phía đông, giáng xuống ở Đông TBD lạnh hơn, rồi gió Tín phong bề mặt thổi về tây khép vòng.',level=1,topic='ENSO-theory')
B.add('WNPAAC (Western North Pacific Anomalous Anticyclone) thường xuất hiện ở pha nào của ENSO và ảnh hưởng gì tới EASM?',
    'Xuất hiện ở mùa hè sau El Niño (decaying phase), gây hoàn lưu nghịch đảo bất thường làm suy yếu gió mùa hè Đông Á',['Chỉ xuất hiện độc lập với ENSO, không liên quan El Niño/La Niña','Luôn làm MẠNH gió mùa hè Đông Á bất kể pha ENSO','Chỉ ảnh hưởng tới Nam Bán cầu'],
    'WNPAAC là hoàn lưu nghịch đảo (anticyclonic) bất thường ở Tây Bắc Thái Bình Dương, thường hình thành mùa hè sau El Niño (decaying El Niño summer), góp phần gây EASMI âm (gió mùa yếu) — cơ chế được paper #1 kế thừa từ các nghiên cứu trước (Wang et al.).',level=2,topic='Teleconnection')
B.add('Hiệu ứng "IPOC" (Indo-western Pacific Ocean Capacitor) mô tả điều gì?',
    'Ấn Độ Dương tích trữ (hoạt động như "tụ điện") nhiệt từ El Niño và giải phóng chậm, kéo dài ảnh hưởng của El Niño sang mùa hè năm sau dù El Niño đã suy yếu ở Thái Bình Dương',['Ấn Độ Dương không có vai trò gì trong điều biến gió mùa','IPOC là hiện tượng chỉ xảy ra ở Đại Tây Dương','IPOC mô tả dòng điện đại dương tốc độ cao'],
    'Cơ chế IPOC (Xie et al. 2009): sau El Niño, SST ấm lan sang Ấn Độ Dương và được "tích trữ" (capacitor effect), duy trì ảnh hưởng ấm sang hè năm sau dù ENSO ở Thái Bình Dương đã trung hoà — một trong các con đường ENSO ảnh hưởng EASM mùa hè sau El Niño.',level=3,topic='Teleconnection')
B.add('Phản hồi WES (Wind-Evaporation-SST feedback) hoạt động theo chiều nào?',
    'Gió yếu → giảm bốc hơi/làm lạnh bề mặt → SST ấm hơn → duy trì/khuếch đại dị thường gió-SST ban đầu',['Gió mạnh luôn làm giảm SST không có vòng phản hồi','WES chỉ xảy ra ở vùng cực','Chỉ liên quan tới lượng mưa, không liên quan gió hay SST'],
    'WES feedback: gió bề mặt yếu đi làm giảm bốc hơi (evaporation) và giảm làm lạnh cơ học bề mặt biển, khiến SST ấm hơn; SST ấm lại có xu hướng duy trì gió yếu — một phản hồi dương quan trọng ở vùng nhiệt đới ngoài xích đạo (vd Bắc Ấn Độ Dương, liên quan IPOC).',level=3,topic='Teleconnection')
B.add('Đáp ứng Matsuno-Gill là mô hình lý thuyết mô tả điều gì?',
    'Đáp ứng hoàn lưu khí quyển nhiệt đới (gió, áp suất) đối với một nguồn nhiệt đối lưu định xứ, gồm cấu trúc sóng Kelvin phía đông và Rossby phía tây nguồn nhiệt',['Mô hình tan băng ở 2 cực','Phương trình trạng thái khí lý tưởng cho khí quyển','Mô hình lan truyền sóng âm trong đại dương'],
    'Mô hình Matsuno (1966)-Gill (1980): một nguồn nhiệt đối lưu định xứ ở xích đạo kích thích đáp ứng hoàn lưu bất đối xứng đông-tây — sóng Kelvin xích đạo lan về đông, cặp xoáy Rossby lan về tây — khung lý thuyết chuẩn để giải thích teleconnection nhiệt đới do ENSO gây ra.',level=3,topic='Teleconnection')
B.add('PDO (Pacific Decadal Oscillation) khác ENSO chủ yếu ở điểm nào?',
    'PDO là dao động với thang thời gian thập kỷ-đa thập kỷ (10-30 năm), còn ENSO có thang thời gian liên năm (2-7 năm)',['PDO chỉ xảy ra ở Nam Bán cầu, ENSO chỉ ở Bắc Bán cầu','PDO không liên quan gì tới SST Thái Bình Dương','PDO và ENSO là cùng một hiện tượng, chỉ khác tên gọi'],
    'PDO là mode biến động khí hậu thập kỷ-đa thập kỷ của SST Bắc Thái Bình Dương (pattern tương tự ENSO nhưng chậm hơn nhiều, Mantua et al. 1997), khác về thang thời gian so với ENSO liên-năm — đây là lý do paper #1 cần tách riêng pha PDO khi phân tích quan hệ ENSO-EASM liên năm.',level=1,topic='VM-PDO')
B.add('Hoàn lưu chung khí quyển (atmospheric general circulation) ở vùng nhiệt đới được duy trì chủ yếu bởi quá trình nào?',
    'Đối lưu ẩm sâu (deep moist convection) giải phóng nhiệt ngưng kết, là nguồn năng lượng chính cho hoàn lưu Hadley và Walker',['Sự chênh lệch áp suất do thuỷ triều','Dòng chảy đại dương sâu (thermohaline) duy nhất','Lực Coriolis tác động độc lập không cần nguồn nhiệt'],
    'Theo Hartmann (Global Physical Climatology), hoàn lưu nhiệt đới (Hadley, Walker) chủ yếu được "cấp năng lượng" bởi giải phóng nhiệt ẩn trong đối lưu sâu ở vùng đối lưu mạnh (ITCZ, Tây TBD ấm) — khác với vùng cực nơi cân bằng xạ chiếm ưu thế hơn.',level=2,topic='Climatology-nen-tang')
B.add('Theo Ding (1994, "Monsoon over China"), gió mùa hè Đông Á về cơ bản là kết quả của sự tương phản nhiệt nào?',
    'Tương phản nhiệt độ/áp suất giữa lục địa châu Á nóng lên nhanh và Thái Bình Dương/Ấn Độ Dương lạnh hơn vào mùa hè, tạo gradient áp suất hướng vào lục địa',['Tương phản nhiệt giữa Bắc Cực và Nam Cực','Chênh lệch độ cao giữa cao nguyên Tây Tạng và mực nước biển là nguyên nhân duy nhất','Không liên quan tới nhiệt độ, chỉ do lực Coriolis'],
    'Gió mùa cổ điển (kinh điển, Ding 1994) là hệ quả của tương phản nhiệt lục địa-đại dương theo mùa: mùa hè lục địa châu Á nóng nhanh hơn đại dương lân cận, tạo vùng áp thấp lục địa hút gió ẩm từ biển vào — đây là cơ chế nền mà các nghiên cứu hiện đại như paper #1 thêm lớp điều biến ENSO/PDO/VM lên trên.',level=1,topic='Monsoon-nen-tang')

B.add('Trong bối cảnh dự án này, vì sao chuỗi PDO/ENSO/EASMI 165 năm (COBE-SST2+20CRv3) là bài toán phù hợp để thử nghiệm QRC (Quantum Reservoir Computing) hơn là QNN phân loại không gian?',
    'Vì đây là bài toán time-series có nhớ dài hạn (teleconnection kéo dài nhiều mùa) và tính chaotic/phi tuyến — đúng đặc tính QRC khai thác (fading memory tự nhiên của reservoir), không phải bài toán phân loại không gian tĩnh',['Vì dữ liệu có dạng ảnh 2 chiều cần CNN','Vì QRC chỉ hoạt động được với dữ liệu phân loại nhị phân','Vì EASMI là biến rời rạc không có cấu trúc thời gian'],
    'Theo heuristic phân loại quantum method (đã dùng trong skill nghiên cứu QML): time-series có nhớ ngắn/dài hạn, phi tuyến/chaotic → QRC phù hợp hơn QNN/hybrid CNN-QNN (dành cho phân loại không gian tĩnh). Chuỗi PDO/ENSO/EASMI đúng dạng time-series teleconnection đa thang thời gian.',level=2,topic='Lien-he-QRC')
B.add('"Composite analysis" theo 4 tổ hợp pha PDO×VM trong paper #1 có thể gợi ý cấu trúc nào khi thiết kế reservoir QRC cho chuỗi ENSO-EASM?',
    'Có thể dùng cấu trúc "explicit register" mã hoá pha PDO/VM hiện tại (ngắn hạn, hay thay đổi) và "quantum memory register" lưu lịch sử ENSO dài hạn hơn — tương tự phân chia explicit/memory register trong paper QRC spin-chain',['Không có liên hệ nào giữa 2 bài báo','Phải bỏ hoàn toàn thông tin PDO/VM khi đưa vào QRC','Chỉ dùng được nếu chuyển toàn bộ dữ liệu sang ảnh vệ tinh'],
    'Đây là ý tưởng thiết kế mở rộng (ghi trong NOTE_hieu_va_mo_rong_QRC.md): vì paper #1 đã chứng minh quan hệ ENSO-EASM bị điều biến bởi pha PDO/VM (thang thời gian khác nhau), kiến trúc QRC có explicit register (ngắn hạn) + quantum memory register (dài hạn, không reset) của paper QRC là một ẩn dụ tự nhiên để mã hoá đúng cấu trúc đa thang thời gian này.',level=3,topic='Lien-he-QRC')
B.add('Nghiên cứu "Two Centuries of Regional Climate Extremes" (iVCEES 2025, Tam Nguyen Ngoc-Minh, Thang Luong, Thanh Ngo-Duc) dùng dataset nào của paper #1 làm boundary forcing cho mô hình WRF?',
    '20CRv3 — chính dataset tái phân tích dùng trong paper #1',['ERA5, không liên quan 20CRv3','Dữ liệu trạm quan trắc Việt Nam duy nhất','CMIP6 thô, chưa qua downscale'],
    'Nghiên cứu này dùng 20CRv3 (đúng dataset 165 năm của paper #1 trong module này) làm điều kiện biên cho WRF, chạy liên tục 200 năm ở 25km toàn SEA — một cầu nối trực tiếp giữa cách tiếp cận của paper #1 (phân tích 20CRv3 thô) và kỹ thuật dynamical downscaling của paper #2 (M5).',level=2,topic='Lien-he-hoi-nghi')
B.add('Theo nghiên cứu của Nguyen-Duc et al. (LSTM + chỉ số khí hậu cho dự báo mưa Việt Nam), ở lead time DÀI (4-6 tháng), nguồn input nào hiệu quả hơn?',
    'Chỉ số khí hậu (climate indices, kiểu ENSO/PDO) hiệu quả hơn dữ liệu trạm lân cận',['Dữ liệu trạm lân cận luôn hiệu quả hơn ở mọi lead time','Ảnh vệ tinh độ phân giải cao, không liên quan chỉ số khí hậu hay trạm','Không có input nào cải thiện được dự báo ở lead time dài'],
    'Phát hiện của Nguyen-Duc et al.: lead time ngắn (1-3 tháng) → dữ liệu trạm lân cận tốt hơn; lead time dài (4-6 tháng) → chỉ số khí hậu (ENSO/PDO) hiệu quả hơn hẳn — bằng chứng thực tiễn trực tiếp cho giá trị của việc học chuỗi PDO/ENSO/VM ở module này, không chỉ là bài toán học thuật.',level=2,topic='Lien-he-thuc-tien')

# ---- Victoria Mode đang tăng cường (Ji et al. 2024, npj Clim Atmos Sci, full-text verify) ----
B.add('Theo Ji et al. (2024), trong giai đoạn quan trắc 1920-2021, biến động tần số thấp (>8 năm) của Victoria Mode (VM) biến đổi ra sao so với PDO?',
    'VM có xu hướng TĂNG có ý nghĩa thống kê còn PDO có xu hướng GIẢM — tỉ lệ RMS(VM)/RMS(PDO) vượt ngưỡng 1.0 kể từ đầu thập niên 1990',
    ['Cả VM và PDO đều tăng với tốc độ như nhau','PDO tăng còn VM giảm','Không có xu hướng rõ rệt nào ở cả hai'],
    'Fig. 1 của Ji et al. 2024 cho thấy xu hướng tăng có ý nghĩa (p<0.01, Mann-Kendall test) của biến động tần số thấp VM, trong khi PDO giảm — tỉ lệ RMS VM/PDO vượt 1.0 sau đầu thập niên 1990, nghĩa là VM nay biến động MẠNH HƠN PDO ở Bắc Thái Bình Dương.',level=2,topic='VM-tang-cuong')
B.add('Cơ chế vật lý chính Ji et al. (2024) đề xuất để giải thích sự tăng cường biến động VM là gì?',
    'Biến động SST vùng Trung tâm Thái Bình Dương (CP) tăng cường → khuếch đại biến động áp suất mực biển (SLP) vùng Hawaii → tăng cường biến động VM qua liên kết khí quyển',
    ['Băng tan ở Bắc Cực tác động trực tiếp','Chỉ do thay đổi độ phân giải dữ liệu vệ tinh theo thời gian','Hoàn toàn độc lập với SST nhiệt đới'],
    'Cơ chế: tăng CP SST variability → tăng Hawaii SLP variability (qua liên kết khí quyển) → VM variability tăng; hệ số tương quan R=0.58 (p<0.01) giữa độ mạnh tăng CP SST và độ mạnh tăng VM trong các thành viên ensemble CESM-LE.',level=2,topic='VM-tang-cuong')
B.add('Dự phóng tương lai (2020-2100) dùng CESM1 Large Ensemble (30 thành viên) trong Ji et al. (2024) cho kết quả gì về VM?',
    '24/30 thành viên (80%) dự phóng biến động VM tăng, ensemble mean tăng 10.1% — vượt ngưỡng tin cậy 95%',
    ['Chỉ 5/30 thành viên dự phóng tăng','Toàn bộ 30/30 thành viên dự phóng giảm','Không model nào cho xu hướng rõ rệt'],
    'Theo Fig. 4a của bài báo, 24/30 (80%) thành viên CESM1-LE dự phóng VM variability tăng tới 2100, ensemble mean tăng 10.1% — vượt ngưỡng tin cậy thống kê 95%.',level=2,topic='VM-tang-cuong')
B.add('Theo Ji et al. (2024), mối liên hệ giữa VM/NPGO và các hệ thống khí hậu khác (sóng nhiệt biển MHW, ITCZ, bão TC, mưa Nam Trung Quốc) biến đổi ra sao theo thời gian gần đây?',
    'Các mối liên kết này đang MẠNH LÊN, cho thấy VM ngày càng có vai trò quan trọng hơn với khí hậu toàn vùng Bắc Thái Bình Dương',
    ['Các liên kết đang yếu đi hoàn toàn','Không có thay đổi nào được ghi nhận','Chỉ liên kết với TC, không liên kết với MHW/ITCZ/rainfall'],
    'Bài báo nhấn mạnh "noticeable strengthening of the connections between VM and various climate systems" — gồm MHW Đông Bắc TBD, SAT Bắc Mỹ, ITCZ mùa hè, SSS vùng Kuroshio-Oyashio, tần suất TC, và mưa Nam Trung Quốc mùa đông.',level=2,topic='VM-tang-cuong')
B.add('Victoria Mode là mode EOF thứ mấy của biến động SST Bắc Thái Bình Dương?',
    'EOF2 (mode thứ 2, sau PDO là EOF1)',['EOF1 (mode chính, giống PDO)','EOF3','Không liên quan khái niệm EOF'],
    'VM truyền thống là mode SST nổi bật thứ hai (EOF2) ở Bắc Thái Bình Dương, "chưa nhận được sự chú ý tương xứng" so với PDO (EOF1) — nhưng nay biến động của nó đã vượt PDO.',level=1,topic='VM-tang-cuong')
# ---- Regime shift 2013/14 (Xiao & Ren 2022, Frontiers in Earth Science, full-text verify) ----
B.add('Xiao & Ren (2022) phát hiện 1 sự chuyển pha (regime shift) MỚI trong SST trung bình năm Bắc Thái Bình Dương xảy ra vào năm nào?',
    '2013/14',['1976/77 (đã biết từ trước, không phải phát hiện mới)','1988/89','1998/99'],
    'Bài báo phát hiện 1 regime shift MỚI (khác regime shift PDO kinh điển năm 1976/77) xảy ra năm 2013/14, robust trên nhiều bộ dữ liệu SST khác nhau.',level=2,topic='Regime-shift')
B.add('Mô hình không gian (spatial pattern) của regime shift 2013/14 trong Xiao & Ren (2022) được mô tả là dạng gì?',
    'Dạng "móng ngựa" (horseshoe) — SST ấm lên dọc bờ biển Tây Bắc Mỹ và hướng về Trung tâm Thái Bình Dương',
    ['Dạng dải đồng nhất xuyên suốt toàn bộ Bắc Thái Bình Dương','Chỉ giới hạn ở vùng cực','Dạng vòng tròn khép kín quanh xích đạo'],
    'Regime shift 2013/14 thể hiện pattern "horseshoe" đặc trưng — ấm lên dọc bờ Tây Bắc Mỹ và vùng Trung tâm Thái Bình Dương, khác biệt với pattern PDO 1976/77.',level=2,topic='Regime-shift')
B.add('Theo Xiao & Ren (2022), SST vùng Xích đạo Trung-Đông Thái Bình Dương và cường độ/vị trí Aleutian Low có chuyển pha đồng thời với regime shift 2013/14 không?',
    'KHÔNG — bài báo không tìm thấy regime shift tương ứng ở SST xích đạo CE Pacific hay ở Aleutian Low quanh 2013/14',
    ['Có, cả 2 đều thay đổi đồng thời và mạnh mẽ','Chỉ Aleutian Low thay đổi, SST xích đạo giữ nguyên','Chỉ SST xích đạo thay đổi, Aleutian Low giữ nguyên'],
    'Phát hiện quan trọng: "không có regime shift ở SST Xích đạo Trung-Đông TBD và cường độ/vị trí Aleutian Low quanh 2013/14" — gợi ý regime shift 2013/14 có thể KHÔNG bắt nguồn từ biến động decadal ENSO/Aleutian Low kinh điển.',level=3,topic='Regime-shift')
# ---- Echo State Network thật áp cho ENSO (Zhang et al. 2026, npj Clim Atmos Sci, full-text verify — cầu nối trực tiếp sang M3) ----
B.add('Zhang et al. (2026) xây dựng mô hình Deep Echo State Network (DESN) "physics-guided" hoạt động trên loại input nào?',
    'Một tập nhỏ 10 chỉ số khí hậu có thể diễn giải vật lý, chọn từ khung Extended Recharge Oscillator (XRO) — KHÔNG phải dữ liệu lưới thô',
    ['Ảnh vệ tinh SST độ phân giải cao dạng lưới 2D thô','Dữ liệu văn bản tin tức thời tiết','Âm thanh đại dương (hydrophone)'],
    'DESN của Zhang et al. hoạt động trên 10 chỉ số khí hậu chọn từ khung XRO (Niño3.4, warm water volume WWV, NPMM/SPMM, IOB,...) — thiết kế "physics-guided" có thể diễn giải được, khác cách tiếp cận end-to-end trên lưới thô.',level=2,topic='ESN-ENSO')
B.add('DESN (physics-guided Deep Echo State Network) trong Zhang et al. (2026) đạt kỹ năng dự báo Niño3.4 có ý nghĩa (ACC>0.5) tới lead time bao xa?',
    '16-20 tháng',['Chỉ 3-6 tháng','1-2 tháng (ngắn hơn cả mùa)','Trên 5 năm (60 tháng)'],
    'Bài báo báo cáo DESN đạt hệ số tương quan (ACC) vượt 0.5 ở lead time 16-20 tháng — vượt xa "spring predictability barrier" kinh điển (thường giới hạn dự báo ENSO ở khoảng 6-12 tháng).',level=2,topic='ESN-ENSO')
B.add('Theo phân tích error-growth trong Zhang et al. (2026), giới hạn khả năng dự báo (predictability horizon) hữu hạn của ENSO được ước tính khoảng bao nhiêu?',
    'Khoảng 30 tháng',['Vô hạn, không có giới hạn','Khoảng 6 tháng','Khoảng 100 năm'],
    'Phân tích error-growth chỉ ra giới hạn predictability hữu hạn của ENSO xấp xỉ 30 tháng — "trần" lý thuyết mà bất kỳ mô hình nào (kể cả DESN, kể cả QRC tương lai) khó vượt qua xa hơn nhiều.',level=3,topic='ESN-ENSO')
B.add('So với 1 Echo State Network (ESN) "trơn" (minimal, không physics-guided), DESN trong Zhang et al. (2026) vượt trội ra sao khi dự báo mục tiêu tháng 6?',
    'DESN đạt lead time khả dụng 10 tháng, trong khi ESN trơn chỉ đạt 6 tháng cho cùng mục tiêu',
    ['Cả 2 cho kết quả giống hệt nhau','ESN trơn vượt trội hơn DESN','DESN chỉ tốt hơn về tốc độ tính toán, không tốt hơn về độ chính xác'],
    'Fig. 2e của bài báo: dự báo nhắm mục tiêu tháng 6, DESN đạt 10-month skillful lead so với chỉ 6 tháng của ESN minimal — bằng chứng cụ thể cho giá trị gia tăng của "physics-guided" so với reservoir thuần kinh nghiệm.',level=2,topic='ESN-ENSO')
B.add('Ngoài ENSO, DESN trong Zhang et al. (2026) còn dự báo dài hạn có kỹ năng cho các mode khí hậu khác không?',
    'Có — DESN cho kỹ năng dự báo có ý nghĩa (lead time 9-20 tháng) cho 9 mode khí hậu khác ngoài ENSO',
    ['Không, chỉ áp dụng được cho ENSO','Có nhưng chỉ cho 1 mode khác (PDO)','Có cho tất cả mode khí hậu đã biết (trên 50 mode)'],
    'Bài báo báo cáo DESN cho kỹ năng dự báo dài hạn có ý nghĩa cho 9 mode khí hậu khác (ngoài Niño3.4), lead time 9-20 tháng (Fig. S3) — cho thấy kiến trúc reservoir physics-guided khái quát hoá tốt.',level=2,topic='ESN-ENSO')
B.add('Zhang et al. (2026, DESN) thuộc nhánh kiến trúc nào trong lịch sử Reservoir Computing học ở M3?',
    'Echo State Network (ESN) — cùng gốc Jaeger (2001) với nhánh dẫn tới QRC, nhưng "deep" (nhiều lớp) và được dẫn hướng vật lý (physics-guided)',
    ['Convolutional Neural Network (CNN) thuần','Transformer/attention thuần','Không liên quan tới Reservoir Computing'],
    'DESN = Deep Echo State Network, vẫn thuộc họ ESN (Jaeger 2001) — cùng gốc lịch sử với lineage RNN→ESN→QRC học ở M3, mở rộng theo hướng "deep" + "physics-guided".',level=2,topic='ESN-ENSO')
# ---- Lý thuyết sóng xích đạo & delayed oscillator (Tziperman 2001, GFD Lecture Notes L1-L2, full-text verify) ----
B.add('Theo Tziperman (2001), thời gian sóng Kelvin xích đạo truyền ngang qua bề rộng lưu vực Thái Bình Dương (~15.000km) là khoảng bao lâu?',
    'Khoảng 2,5 tháng',['Khoảng 2,5 ngày','Khoảng 2,5 năm','Tức thời, không có độ trễ truyền sóng'],
    'Dựa trên tốc độ sóng Kelvin xích đạo, thời gian truyền ngang qua lưu vực Thái Bình Dương rộng 15.000km là khoảng 2,5 tháng — độ trễ truyền sóng này là 1 thành phần cơ học cốt lõi trong cơ chế "delayed oscillator" của ENSO.',level=2,topic='Wave-theory')
B.add('Sóng Rossby bậc 1 (n=1) truyền với tốc độ bằng bao nhiêu so với sóng Kelvin, theo Tziperman (2001)?',
    'Khoảng 1/3 tốc độ sóng Kelvin, dẫn tới thời gian truyền ngang qua lưu vực khoảng 8 tháng',
    ['Cùng tốc độ với sóng Kelvin','Nhanh gấp 3 lần sóng Kelvin','Sóng Rossby không có hướng truyền xác định'],
    'Sóng Rossby bậc 1 truyền chậm hơn Kelvin khoảng 3 lần, nên với cùng bề rộng lưu vực 15.000km, thời gian truyền mất khoảng 8 tháng — độ trễ Rossby dài hơn Kelvin đáng kể, là nguồn gốc độ trễ trong "delayed oscillator".',level=2,topic='Wave-theory')
B.add('Vị trí nhiễu động/cưỡng bức ảnh hưởng thế nào tới việc kích thích sóng Kelvin so với sóng Rossby xích đạo, theo Tziperman (2001)?',
    'Nhiễu động tập trung TẠI xích đạo thiên về kích thích Kelvin; nhiễu động có thành phần LỆCH khỏi xích đạo thiên về kích thích Rossby',
    ['Cả 2 loại sóng luôn được kích thích như nhau bất kể vị trí nhiễu động','Chỉ sóng Rossby được kích thích tại xích đạo','Vị trí nhiễu động không ảnh hưởng gì tới loại sóng được kích thích'],
    'Vì cấu trúc ngang của Kelvin wave có cực đại tại xích đạo còn Rossby có cấu trúc lệch khỏi xích đạo, nhiễu động định xứ tại xích đạo thiên về kích thích Kelvin, còn nhiễu động off-equator thiên về kích thích Rossby.',level=3,topic='Wave-theory')
B.add('Trong mô hình "delayed oscillator" (Suarez & Schopf) Tziperman (2001) trình bày, nếu lấy độ trễ Rossby ~8 tháng, chu kỳ lý thuyết (16-24 tháng) so với chu kỳ ENSO quan trắc (~48 tháng) ra sao?',
    'Chu kỳ lý thuyết NHỎ HƠN ĐÁNG KỂ so với chu kỳ quan trắc — một hạn chế đã biết của mô hình delayed-oscillator đơn giản hoá',
    ['Chu kỳ lý thuyết khớp hoàn hảo với quan trắc','Chu kỳ lý thuyết LỚN HƠN quan trắc gấp đôi','Mô hình không dự đoán được chu kỳ nào cả'],
    'Tziperman chỉ rõ: với delay time ~8 tháng, chu kỳ không ổn định thu được nằm trong khoảng 2-3 lần delay time (16-24 tháng), nhỏ hơn đáng kể so với chu kỳ quan trắc 48 tháng — bài học về hạn chế của mô hình lý thuyết đơn giản hoá quá mức.',level=3,topic='Wave-theory')
B.add('"Recharge oscillator" (Jin, 1997), được Tziperman (2001) giới thiệu như cơ chế thay thế/bổ sung cho delayed oscillator, liên hệ trực tiếp thế nào với 1 bài báo khác đã học trong module này?',
    'Là tiền thân trực tiếp của khung "Extended Recharge Oscillator" (XRO) mà Zhang et al. (2026) dùng làm cơ sở chọn input vật lý cho DESN',
    ['Không có liên hệ gì với các bài báo khác trong module','Là phiên bản cũ hơn của chính delayed oscillator, không có gì mới','Chỉ áp dụng được cho PDO, không áp dụng được cho ENSO'],
    'Liên kết lịch sử: Recharge Oscillator (Jin 1997) — mô hình thay thế delayed oscillator, dùng warm water volume/thermocline recharge thay vì chỉ độ trễ sóng Rossby — được MỞ RỘNG thành Extended Recharge Oscillator (XRO), nền tảng chọn 10 chỉ số khí hậu input cho DESN trong Zhang et al. (2026).',level=3,topic='Wave-theory')

print('M1 added:',len(B.items))
balance_length(B.items)
a=audit(B.items)
print('AUDIT (after balance):',a)

parts=[
 dict(title='Lịch sử & nền tảng khí hậu nhiệt đới',bullets=['Hoàn lưu Walker & Bjerknes feedback','Matsuno-Gill response','PDO vs ENSO: thang thời gian'],slides=[
   sl(formula('Phản hồi Bjerknes (mô tả định tính)','SSTA(Đông TBD)↑ → Gió Tín phong↓ → Upwelling↓ → SSTA↑ (vòng khuếch đại)',
      [('SSTA','dị thường nhiệt độ mặt biển'),('Upwelling','trồi nước lạnh từ sâu')])
    +'<p>Đây là lõi vật lý của ENSO: một vòng phản hồi dương giữa đại dương và khí quyển dọc xích đạo Thái Bình Dương.</p>',
    'PHẦN 1 · Nền tảng','Hoàn lưu Walker và phản hồi Bjerknes',
    explain='Khi nước biển phía đông Thái Bình Dương ấm lên bất thường, gió thổi từ đông sang tây (gió Tín phong) yếu đi. Gió yếu thì ít đẩy nước lạnh từ sâu lên mặt (upwelling), nên nước mặt lại ấm thêm — một vòng tự khuếch đại, đó là lý do El Niño một khi bắt đầu thường tự lớn lên.'),
   sl(table(['Hiện tượng','Thang thời gian','Vùng trung tâm'],
      [['ENSO','2-7 năm','Xích đạo Thái Bình Dương'],['PDO','10-30 năm','Bắc Thái Bình Dương'],['Victoria Mode (VM)','Đa năm-thập kỷ','Bắc Thái Bình Dương, liên quan PDO'],['EASM (gió mùa hè Đông Á)','Theo mùa (JJA) + biến động liên năm','Đông Á, Tây Bắc Thái Bình Dương']]),
    'PHẦN 1 · Nền tảng','So sánh thang thời gian: ENSO, PDO, VM, EASM'),
 ]),
 dict(title='Teleconnection ENSO → Đông Á',bullets=['WNPAAC','IPOC','WES feedback'],slides=[
   sl(callout('info','WNPAAC (Western North Pacific Anomalous Anticyclone)','Hoàn lưu nghịch đảo bất thường ở Tây Bắc Thái Bình Dương, hình thành điển hình vào mùa hè SAU El Niño (decaying phase) — một trong các cơ chế chính khiến El Niño để lại dấu ấn làm suy yếu EASM mùa hè năm sau.')
    +callout('info','IPOC (Indo-western Pacific Ocean Capacitor)','Ấn Độ Dương "tích trữ" nhiệt ấm từ El Niño và giải phóng chậm, qua đó kéo dài ảnh hưởng El Niño sang mùa hè năm sau dù tín hiệu ở Thái Bình Dương đã suy yếu (Xie et al. 2009).'),
    'PHẦN 2 · Teleconnection','Hai con đường chính: WNPAAC và IPOC',
    explain='Hiểu đơn giản: El Niño mùa đông không "tắt" ngay khi hết mùa đông — nó để lại 2 "dư chấn" mùa hè năm sau: (1) một xoáy khí nghịch ở Tây Bắc Thái Bình Dương (WNPAAC) làm gió mùa yếu đi, và (2) hơi ấm "trữ" trong Ấn Độ Dương tiếp tục ảnh hưởng xa hơn về thời gian.'),
   sl(formula('EASMI (Wang & Fan 1999)','EASMI = chuẩn hoá[ U850(5-15°N,90-130°E) − U850(22.5-32.5°N,110-140°E) ], tính cho JJA(0)',
      [('U850','gió vĩ hướng tại 850 hPa'),('EASMI<0','hoàn lưu nghịch đảo bất thường ⇒ gió mùa yếu')])
    +'<p>Paper #1 dùng chính xác định nghĩa này để đo cường độ EASM khi đối chiếu với Niño-3.4 mùa đông trước.</p>',
    'PHẦN 2 · Teleconnection','Định nghĩa EASMI dùng trong paper #1'),
 ]),
 dict(title='Kết quả chính paper #1: PDO/VM điều biến quan hệ ENSO-EASM',bullets=['Số liệu 165 năm','4 tổ hợp pha PDO×VM','Bất đối xứng El Niño/La Niña'],slides=[
   sl(table(['Thống kê','Giá trị','Ý nghĩa'],
      [['Tương quan EASMI-Niño3.4, toàn bộ 165 năm','-0.28 (p<0.01)','Quan hệ ENSO-EASM nghịch, có ý nghĩa tổng thể'],
       ['Tương quan, chỉ mùa hè sau El Niño','-0.51 (p<0.01)','Quan hệ mạnh hơn nhiều sau El Niño'],
       ['Tương quan, chỉ mùa hè sau La Niña','0.09 (không ý nghĩa)','Hầu như không có quan hệ sau La Niña']]),
    'PHẦN 3 · Kết quả chính','Bất đối xứng El Niño vs La Niña (số liệu thật từ paper #1)',
    explain='Đây là phát hiện thú vị: nếu chỉ nhìn số liệu trộn cả El Niño và La Niña, quan hệ ENSO-gió mùa có vẻ yếu (-0.28). Nhưng tách riêng El Niño thì quan hệ rất mạnh (-0.51) — còn La Niña gần như không để lại dấu ấn gì rõ. Paper #1 còn đi xa hơn: tách tiếp theo pha PDO/VM mới thấy đầy đủ bức tranh.'),
   sl(ul(['Dữ liệu: COBE-SST2 (1°×1°, Hirahara 2014) + 20CRv3 ensemble mean, 165 năm quan sát','4 nhóm composite: pPDO_pVM, pPDO_nVM, nPDO_pVM, nPDO_nVM','Đối chiếu bằng CESM2, 10-member ensemble (kiểm tra cơ chế có bền vững trong mô hình động lực không)','Kiểm định: t-test 2 phía, N_eff theo Bretherton et al. (1999)']),
    'PHẦN 3 · Kết quả chính','Phương pháp & dữ liệu (tóm tắt để tái tạo lại)',
    explain='Đây là danh sách những gì cần nếu muốn tự tái tạo lại composite analysis của bài báo bằng Python, bước đầu tiên của lộ trình phát triển QRC.'),
   sl(diag('../../figures/m1_m5_enso/fig2_composite_pdo_vm.png','Fig. 2, Nguyen-Le & Ngo-Duc 2025, J. Climate','4 tổ hợp pha PDO×VM: pPDO_pVM, pPDO_nVM, nPDO_pVM, nPDO_nVM — hồi quy SSTA/gió MAM(0) theo Niño-3.4 NDJ(−1/0)'),
    'PHẦN 3 · Kết quả chính','Bản đồ gốc: phản hồi SST/gió theo 4 tổ hợp pha PDO×VM'),
   sl(callout('info','Cầu nối mới: "Two Centuries of Regional Climate Extremes" (iVCEES 2025)','Tam Nguyen Ngoc-Minh, Thang M. Luong (KAUST), Thanh Ngo-Duc* — dùng CHÍNH 20CRv3 (dataset của paper #1 này) làm boundary forcing cho WRF, chạy liên tục 200 năm ở 25km toàn Đông Nam Á + nested 4km convection-permitting cho sự kiện cực đoan (bão). Mục tiêu: tái tạo lịch sử bão SEA chính xác hơn 20CRv3 thô.')
    +callout('warn','Vì sao đáng chú ý cho hướng QRC','Nếu bộ 200 năm/25km này công khai, có thể dùng làm chuỗi huấn luyện DÀI HƠN cho QRC thay vì chỉ 165 năm 20CRv3 gốc. ⚠️ CHƯA xác nhận bộ dữ liệu này công khai hay chỉ nội bộ nhóm — cần hỏi tác giả. Đây cũng là cầu nối trực tiếp giữa M1 (ENSO-EASM, 20CRv3) và M5 (dynamical downscaling, kiểu bài #2) — cùng 1 nhóm REMOSAT áp kỹ thuật bài #2 lên chính dữ liệu bài #1.'),
    'PHẦN 3 · Kết quả chính','Phát triển mới từ nhóm nghiên cứu: nối dài 20CRv3 bằng WRF 200 năm',
    explain='Abstract hội nghị (iVCEES 2025, ICISE Quy Nhơn) — KHÔNG phải journal, không gán quartile. Verify: đã đọc full-text abstract, xác nhận trang này không có hình/bảng kèm theo (chỉ 1 trang text).'),
 ]),
 dict(title='Vì sao chuỗi ENSO-EASM hợp với QRC',bullets=['Time-series chaotic vs spatial','Explicit vs memory register','Hướng mở rộng cụ thể'],slides=[
   sl(table(['Dạng bài toán','Ví dụ','Method quantum phù hợp'],
      [['Time-series, nhớ dài hạn, phi tuyến/chaotic','Chuỗi PDO/ENSO/EASMI liên năm-thập kỷ (paper #1)','QRC (reservoir cố định + readout tuyến tính)'],
       ['Phân loại không gian tĩnh','Bản đồ nguy cơ lũ/sạt lở từ ảnh vệ tinh','QNN/hybrid CNN-QNN (không phải QRC)']]),
    'PHẦN 4 · Liên hệ QRC','Heuristic phân loại: vì sao chọn QRC cho bài toán này',
    explain='Nguyên tắc chung: nếu bài toán là "dự đoán số tiếp theo trong 1 chuỗi có trí nhớ" thì QRC phù hợp; nếu là "phân loại 1 bức ảnh/bản đồ tĩnh" thì QRC không có gì để khai thác (không có chiều thời gian), nên cần quantum method khác.'),
   sl(callout('good','Tiền lệ thực tiễn Việt Nam: chỉ số khí hậu THẬT SỰ cải thiện dự báo mưa dài hạn','Nguyen-Duc et al. — dùng LSTM dự báo mưa toàn Việt Nam kết hợp CHỈ SỐ KHÍ HẬU (climate indices, kiểu ENSO/PDO) + dữ liệu trạm lân cận, lead time tới 6 tháng. Phát hiện: lead time NGẮN (1-3 tháng) → dữ liệu trạm lân cận tốt hơn; lead time DÀI (4-6 tháng) → chỉ số khí hậu (ENSO/PDO) hiệu quả hơn hẳn.')
    +callout('info','Vì sao quan trọng cho hướng QRC ở đây','Đây là bằng chứng THẬT (không chỉ suy luận lý thuyết) cho thấy việc học chuỗi PDO/ENSO/VM không chỉ là bài toán học thuật thuần tuý — nó có giá trị thực tiễn trực tiếp cho dự báo mưa dài hạn Việt Nam. Nếu QRC (vốn có "trí nhớ dài hạn" tự nhiên qua quantum memory register) cải thiện được dự báo ở đúng khoảng lead-time dài này, đó sẽ là một đóng góp có ý nghĩa thực tiễn rõ ràng, không chỉ lý thuyết.'),
    'PHẦN 4 · Liên hệ QRC','Vì sao PDO/ENSO không chỉ là bài toán học thuật'),
   sl(callout('info','Ý tưởng thiết kế (NOTE_hieu_va_mo_rong_QRC.md)','Explicit register ↔ pha PDO/VM hiện tại (thay đổi thập kỷ-niên, "làm mới" theo từng điểm thời gian lớn); Quantum memory register ↔ lịch sử ENSO tích lũy nhiều mùa trước, không bị reset — ánh xạ trực tiếp từ kiến trúc 2 vùng qubit của paper QRC spin-chain sang cấu trúc đa thang thời gian PDO/VM/ENSO.')
    +callout('warn','Việc còn phải làm (chưa chạy thật)','Thiết kế này mới ở mức ý tưởng/giấy — chưa code, chưa chạy benchmark, chưa so sánh với baseline LSTM/ARIMA. Đây là input cho Module 4 (ứng dụng paper #1 + mở rộng QRC).'),
    'PHẦN 4 · Liên hệ QRC','Ánh xạ kiến trúc QRC sang bài toán ENSO-EASM'),
 ]),
 dict(title='Victoria Mode đang "vượt mặt" PDO trong khí hậu ấm lên',bullets=['Ji et al. 2024: xu hướng 1920-2021','Cơ chế CP SST→Hawaii SLP→VM','Dự phóng CESM1-LE tới 2100'],slides=[
   sl(table(['Thống kê (Ji et al. 2024)','Giá trị','Ý nghĩa'],
      [['Tỉ lệ RMS(VM)/RMS(PDO), 1920-2021','Vượt 1.0 từ đầu 1990s','VM nay biến động mạnh hơn PDO'],
       ['Tương quan CP SST tăng ↔ VM tăng (CESM-LE)','R=0.58 (p<0.01)','Cơ chế vật lý: CP SST→Hawaii SLP→VM'],
       ['Dự phóng CESM1 Large Ensemble tới 2100','24/30 thành viên (80%) tăng, mean +10.1%','Vượt ngưỡng tin cậy 95%']]),
    'PHẦN 3bis · Victoria Mode tăng cường','Phát hiện mới: VM đã vượt PDO về cường độ biến động',
    explain='Trong 100 năm qua, "ngôi sao" truyền thống của khí hậu Bắc Thái Bình Dương là PDO — nhưng Ji et al. (2024) cho thấy "người anh em" ít được chú ý hơn của nó, Victoria Mode, nay đã biến động MẠNH HƠN PDO, và xu hướng này được dự báo còn tăng tiếp khi Trái Đất ấm lên.'),
   sl(callout('warn','Một regime shift khác: 2013/14 (Xiao & Ren 2022)','Phát hiện độc lập: 1 sự chuyển pha SST Bắc Thái Bình Dương dạng "móng ngựa" (horseshoe) xảy ra năm 2013/14 — KHÔNG đi kèm chuyển pha tương ứng ở SST xích đạo Trung-Đông TBD hay Aleutian Low, gợi ý nguồn gốc khác với regime shift PDO 1976/77 kinh điển.')
    +callout('info','Vì sao đáng chú ý cho module này','Cả 2 phát hiện (VM tăng cường + regime shift 2013/14 độc lập với ENSO/Aleutian Low) cho thấy bức tranh teleconnection Bắc Thái Bình Dương phức tạp hơn khung PDO-ENSO cổ điển — đúng là bối cảnh nhiều thang thời gian/nhiều mode chồng lấp mà kiến trúc QRC multi-register hướng tới mô phỏng.'),
    'PHẦN 3bis · Victoria Mode tăng cường','2013/14: một regime shift chưa rõ nguồn gốc'),
 ]),
 dict(title='Giới hạn dự báo ENSO & tiền lệ Echo State Network thật',bullets=['DESN physics-guided (Zhang 2026)','16-20 tháng lead time','Trần predictability ~30 tháng'],slides=[
   sl(ul(['Input: 10 chỉ số khí hậu diễn giải được từ khung Extended Recharge Oscillator (XRO) — Niño3.4, warm water volume (WWV), NPMM/SPMM, IOB...',
      'Kiến trúc: Deep Echo State Network (DESN) — nhiều lớp reservoir, cùng họ ESN (Jaeger 2001) với lineage học ở M3',
      'Kỹ năng: ACC>0.5 tới lead time 16-20 tháng (vượt "spring predictability barrier" ~6-12 tháng kinh điển)',
      'So với ESN trơn (không physics-guided): dự báo mục tiêu tháng 6 — DESN 10 tháng vs ESN 6 tháng']),
    'PHẦN 3ter · Liên hệ ESN thật','DESN (Zhang et al. 2026): Echo State Network thật cho ENSO',
    explain='Đây KHÔNG phải QRC — là Echo State Network cổ điển (phiên bản "deep"), nhưng cùng gốc lineage sẽ học ở M3. Giá trị lớn nhất: đây là bằng chứng THẬT rằng kiến trúc reservoir (không cần backprop-through-time) đã đạt kỹ năng dự báo ENSO vượt trội khi được "mớm" đúng input vật lý — đúng hướng mà thiết kế QRC cho M1/M4 muốn hướng tới.'),
   sl(callout('bad','Trần lý thuyết: predictability horizon ~30 tháng','Phân tích error-growth trong Zhang et al. (2026) ước tính giới hạn khả năng dự báo hữu hạn của ENSO khoảng 30 tháng — đây là "trần" vật lý, không phải hạn chế của riêng 1 kiến trúc học máy.')
    +callout('info','Ý nghĩa cho hướng QRC của dự án','Nếu DESN cổ điển đã đạt 16-20 tháng và trần lý thuyết chỉ ~30 tháng, "biên độ cải thiện" khả dĩ cho QRC là HẸP (tối đa thêm ~10-14 tháng) chứ không phải vô hạn — một kỳ vọng thực tế cần nêu rõ khi đề xuất hướng mở rộng QRC cho bài toán ENSO, tránh overclaim.'),
    'PHẦN 3ter · Liên hệ ESN thật','Đặt kỳ vọng đúng mức: QRC không thể vượt trần vật lý'),
 ]),
 dict(title='Nền tảng sóng xích đạo: vì sao ENSO có chu kỳ 3-7 năm',bullets=['Kelvin vs Rossby: tốc độ & kích thích','Delayed oscillator (Suarez & Schopf)','Recharge oscillator (Jin 1997) → XRO'],slides=[
   sl(table(['Loại sóng','Tốc độ tương đối','Thời gian truyền qua lưu vực (~15.000km)','Vị trí kích thích ưu tiên'],
      [['Kelvin (xích đạo)','Chuẩn (1×)','~2,5 tháng','Nhiễu động TẠI xích đạo'],
       ['Rossby bậc 1 (n=1)','~1/3 tốc độ Kelvin','~8 tháng','Nhiễu động LỆCH khỏi xích đạo']]),
    'PHẦN 1bis · Sóng xích đạo','Kelvin & Rossby: 2 "nhịp" cơ học của ENSO (Tziperman 2001)',
    explain='Hình dung lưu vực Thái Bình Dương như 1 sợi dây đàn: sóng Kelvin "gảy" nhanh (2,5 tháng để truyền hết chiều ngang), sóng Rossby "gảy" chậm hơn 3 lần (8 tháng) — chính sự chênh lệch tốc độ + thời gian truyền 2 chiều (đi rồi phản xạ) tạo ra ĐỘ TRỄ đặc trưng khiến ENSO dao động theo chu kỳ nhiều năm thay vì tắt dần ngay.'),
   sl(callout('warn','Mô hình delayed oscillator đơn giản DƯỚI-ước lượng chu kỳ thật','Suarez & Schopf: lấy delay time Rossby ~8 tháng, chu kỳ lý thuyết thu được chỉ 16-24 tháng — nhỏ hơn đáng kể so với chu kỳ ENSO quan trắc thực tế ~48 tháng. Đây là hạn chế ĐÃ ĐƯỢC CHÍNH TÁC GIẢ nêu rõ, không phải điểm yếu bị bỏ sót.')
    +callout('good','Recharge oscillator (Jin 1997) → cầu nối tới Zhang et al. (2026)','Mô hình thay thế dùng warm water volume/thermocline recharge thay vì chỉ độ trễ sóng — được MỞ RỘNG thành khung Extended Recharge Oscillator (XRO), chính là cơ sở chọn 10 chỉ số khí hậu input cho DESN đã học ở phần trên. Một đường thẳng lịch sử từ lý thuyết sóng thuần tuý (2001) tới thiết kế input cho reservoir computing thật (2026).'),
    'PHẦN 1bis · Sóng xích đạo','Vì sao mô hình lý thuyết đơn giản "đoán sai" chu kỳ — và di sản 1997→2026'),
 ]),
 dict(title='References',bullets=['Hình đã dùng trong module này'],slides=[
   sl(ul(['Fig. 2 — Nguyen-Le, D. & Ngo-Duc, T. (2025). "Modulation of PDO and the Victoria Mode on the ENSO–East Asian Summer Monsoon Relationship." <i>Journal of Climate</i>, 38(20), 5655–5670. DOI: 10.1175/JCLI-D-24-0626.1. Trang 5657 (trang 3 của file PDF).']),
    'PHẦN 5 · References','Nguồn hình ảnh'),
 ]),
]

quiz=B.items
module_page('m1','01-nen-tang-enso-pdo-easm',
  title='M1 · Nền tảng ENSO-PDO-EASM',
  subtitle='Teleconnection ENSO-gió mùa hè Đông Á, cơ sở cho thiết kế QRC mở rộng paper #1',
  source=SRC, status=f'HOÀN CHỈNH — {len(quiz)} câu quiz bám sát nội dung đã đọc full-text',
  parts=parts, quiz_items=quiz,
  notes='<h2>Ghi chú</h2><p>Toàn bộ số liệu (tương quan, ngưỡng, định nghĩa EASMI, dataset) trích trực tiếp từ bản PDF full-text paper #1 đã verify (không suy diễn từ abstract). Phần lý thuyết nền (Bjerknes, Walker, Matsuno-Gill, WNPAAC, IPOC, WES) là kiến thức khí hậu học chuẩn (Hartmann; các review ENSO kinh điển), không trích số liệu riêng của paper #1. Mục Victoria Mode/ESN/sóng xích đạo bổ sung trích từ 4 bài báo Q1 full-text verify khác (Ji 2024, Xiao & Ren 2022, Zhang 2026, Tziperman 2001 lecture notes) — đọc bằng cả pdftotext và render ảnh trang Fig. 1 (Ji 2024) để xác nhận số liệu khớp hình gốc.</p>',
  notebook_links=[('m1_verify_enso_easm.ipynb (verify N_eff Bretherton 1999 + công thức EASMI, đã chạy thật 0 lỗi)','../../notebooks/m1_verify_enso_easm.ipynb')])
print('Module 1 xong.')
