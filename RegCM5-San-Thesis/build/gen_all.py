# -*- coding: utf-8 -*-
import sys,os
sys.path.insert(0,os.path.dirname(__file__))
from hx import *
from qcore import Bank, balance_length
from sitelib import module_page, write, page, MODULES

SRC_THESIS='Phạm Tuấn San (2025), "Performance Evaluation of RegCM5 Simulations with Different Resolution Configurations over Vietnam", Bachelor Thesis, USTH, GVHD TS Nguyễn Xuân Thành, phản biện TS Nguyễn Lê Dũng.'

# ============================================================ M1 ============================================================
def build_m1():
    B=Bank('m1',seed=101)
    parts=[
      {'title':'Vì sao cần Regional Climate Model (RCM)','bullets':['GCM quá thô (>100km)','RCM hạ quy mô động lực (dynamical downscaling)','RegCM5 (ICTP) & lõi MOLOCH'],
       'slides':[
        sl('<h2>GCM toàn cầu quá thô cho quy mô vùng/địa phương</h2>'
           +table(['Hạn chế GCM (>100km)','Hệ quả'],
                 [['1 đô thị lớn chỉ nằm trong 1 ô lưới','Không phân giải mưa địa hình (orographic), gió biển-đất, đối lưu cục bộ'],
                  ['Tham số hoá vật lý dưới lưới','Mất chi tiết quan trọng với Đông Nam Á']]),
           explain='GCM (Global Climate Model) mô phỏng hoàn lưu khí quyển toàn cầu nhưng độ phân giải ngang thường >100km — một thành phố lớn chỉ chiếm 1 phần của 1 ô lưới duy nhất, nên các hiện tượng khí hậu đặc thù địa phương hoàn toàn không được giải tường minh.'),
        sl('<h2>RCM: hạ quy mô động lực (dynamical downscaling)</h2>'
           +callout('info','Khái niệm','RCM lấy biên (lateral boundary) từ GCM thô, GIẢI LẠI đầy đủ phương trình động lực học trên lưới mịn hơn, chỉ trong 1 vùng giới hạn.')
           +ul(['RegCM5 — hệ thống mô hình khí hậu khu vực do ICTP (Ý) phát triển, cấu trúc module','Dùng rộng rãi trong nghiên cứu khí hậu phân giải cao']),
           explain='RegCM5 là phiên bản thế hệ 5 của Regional Climate Model, phát triển bởi International Centre for Theoretical Physics (ICTP). Giorgi et al. (2023) mô tả đầy đủ hệ thống này.'),
        sl('<h2>Lõi động lực MOLOCH: phi thuỷ tĩnh (non-hydrostatic)</h2>'
           +table(['Đặc điểm','MOLOCH'],
                 [['Phương trình','Navier-Stokes đầy đủ (compressible, non-hydrostatic)'],
                  ['Phát triển bởi','CNR-ISAC, Ý (Malguzzi et al., 2006)'],
                  ['Sơ đồ số','Semi-implicit, semi-Lagrangian → ổn định ở địa hình dốc'],
                  ['Bước thời gian','dt có thể tới 5× độ phân giải ngang (ds, km)']]),
           explain='Mô hình thuỷ tĩnh (hydrostatic) giả định cân bằng áp suất-trọng lực theo chiều thẳng đứng, không hợp lệ ở quy mô <10km nơi gia tốc thẳng đứng đáng kể (vd ổ đối lưu mạnh). MOLOCH giải đầy đủ Navier-Stokes nên mô phỏng đúng các quá trình này — điều kiện bắt buộc để chạy ở độ phân giải "convection-permitting" (<3km).'),
        sl('<h2>Convection-permitting (CP): giải trực tiếp đối lưu sâu</h2>'
           +callout('good','Ý nghĩa','Ở ≤3km, đối lưu sâu (deep convection) được GIẢI TRỰC TIẾP bởi hệ phương trình động lực, không cần tham số hoá (parameterization) — giảm sai số hệ thống vốn có của sơ đồ tham số hoá đối lưu.')
           +ex('Nghiên cứu trước','Torma et al. (2015): CP cải thiện đáng kể mô phỏng mưa cực đoan ở dãy Alps. Ban et al. (2014): độ phân giải cao có giá trị cho mưa cực đoan dưới ngày (sub-daily), quan trọng cho rủi ro lũ quét vùng gió mùa.'),
           explain='Đây là lý do khoa học cốt lõi khiến convection-permitting resolution được ưu tiên cho các hiện tượng cực đoan, đặc biệt ở vùng gió mùa/địa hình phức tạp như Việt Nam.')]},
      {'title':'Khu vực & thời kỳ nghiên cứu','bullets':['Việt Nam: 8-23°N, 102-110°E','Gió mùa hè 05-08/2022','Địa hình phức tạp: Trường Sơn, đồng bằng, 3200km bờ biển'],
       'slides':[
        sl('<h2>Việt Nam — đối tượng nghiên cứu thách thức</h2>'
           +ul(['Trải dài 8°-23°N, 102°-110°E, hình chữ S hẹp','Dãy Trường Sơn phía tây, đồng bằng sông Hồng/Mê Kông','Bờ biển dài >3200km dọc Biển Đông','Khí hậu nhiệt đới gió mùa: hè nóng ẩm (5-9), đông mát khô (10-4)']),
           explain='Tính đa dạng địa hình + khí hậu khiến Việt Nam là mục tiêu vừa hấp dẫn vừa thách thức cho mô hình hoá khí hậu khu vực độ phân giải cao — chính xác lý do thesis chọn giai đoạn gió mùa hè làm trọng tâm.'),
        sl('<h2>Thời kỳ phân tích: 01/05 – 31/08/2022</h2>'
           +callout('info','Vì sao chọn giai đoạn này','Đây là lõi mùa gió mùa hè — giai đoạn quan trọng nhất để đánh giá khả năng mô hình nắm bắt biến động mưa tần suất cao và quá trình đối lưu, cả hai đều then chốt cho thuỷ văn/nông nghiệp/rủi ro thiên tai.'),
           explain='Phạm vi thời gian ngắn (4 tháng) là một giới hạn thực tế của thesis cử nhân — cần lưu ý khi diễn giải tính đại diện thống kê của kết quả.')]}]
    B.add('RegCM5 do tổ chức nào phát triển?','International Centre for Theoretical Physics (ICTP)',['NASA Goddard Institute','ECMWF','Viện Hàn lâm Khoa học Trung Quốc'],'Giorgi et al. (2023) công bố RegCM5 — hệ thống mô hình khí hậu khu vực do ICTP (Ý) phát triển.',1,'RegCM5')
    B.add('Lõi động lực MOLOCH được phát triển bởi đơn vị nào?','CNR-ISAC (Ý)',['NCAR (Mỹ)','Met Office (Anh)','JMA (Nhật)'],'Malguzzi et al. (2006) mô tả MOLOCH, phát triển tại CNR-ISAC, Ý.',1,'MOLOCH')
    B.add('MOLOCH khác mô hình thuỷ tĩnh truyền thống ở điểm nào?','Giải đầy đủ phương trình Navier-Stokes (phi thuỷ tĩnh, compressible)',['Chỉ giải phương trình 1 chiều','Bỏ qua hoàn toàn chuyển động thẳng đứng','Chỉ dùng cho đại dương, không dùng cho khí quyển'],'MOLOCH dùng phương trình Navier-Stokes đầy đủ, phi thuỷ tĩnh, để biểu diễn chính xác gia tốc thẳng đứng và các quá trình khí quyển quy mô nhỏ — cần thiết cho mô phỏng convection-permitting.',1,'MOLOCH')
    B.add('Vì sao GCM toàn cầu (>100km) không đủ cho nghiên cứu khí hậu đô thị/địa phương?','Vì 1 đô thị/vùng địa phương chỉ nằm trong 1 phần của 1 ô lưới, các quá trình đặc thù (mưa địa hình, gió biển-đất, đối lưu cục bộ) không được phân giải',['Vì GCM chỉ chạy được trên máy tính cũ','Vì GCM không có dữ liệu cho châu Á','Vì GCM chỉ mô phỏng được nhiệt độ, không mô phỏng được mưa'],'Ở độ phân giải >100km của GCM, tín hiệu khí hậu đặc thù địa phương hoàn toàn không được giải tường minh — đây là động lực chính cho downscaling bằng RCM.',1,'GCM-RCM')
    B.add('"Convection-permitting" nghĩa là gì?','Độ phân giải đủ mịn (thường ≤3km) để giải trực tiếp đối lưu sâu bằng động lực học mô hình, không cần tham số hoá',['Chỉ cho phép mưa đối lưu, cấm mưa tầng','Một chế độ chỉ dùng được ở vùng không có núi','Thuật ngữ chỉ việc mô hình cho phép người dùng chọn sơ đồ đối lưu bất kỳ'],'Convection-permitting (CP) là độ phân giải đủ mịn để các ổ đối lưu được giải trực tiếp bởi hệ phương trình động lực, không cần sơ đồ tham số hoá — khác hẳn các mô tả nhiễu trên.',2,'CP')
    B.add('Torma et al. (2015) và Ban et al. (2014) được trích dẫn trong thesis để minh chứng điều gì?','Giá trị gia tăng thực sự của mô phỏng convection-permitting ở vùng địa hình phức tạp (Alps) và cho mưa cực đoan dưới ngày',['RegCM5 không hoạt động tốt ở châu Âu','Việt Nam chưa từng được mô phỏng bằng RCM trước đây','MOLOCH không tương thích với RegCM5'],'Torma et al. (2015): CP cải thiện mô phỏng mưa cực đoan ở Alps. Ban et al. (2014): độ phân giải cao quan trọng cho mưa cực đoan dưới ngày — cả hai làm tiền đề cho việc áp dụng CP ở Việt Nam.',2,'Lit')
    B.add('Thời kỳ phân tích chính của thesis là khi nào?','01/05/2022 – 31/08/2022 (mùa gió mùa hè)',['Cả năm 2022','01/2020-12/2022 (3 năm)','Mùa đông 2022-2023'],'Thesis tập trung đúng giai đoạn gió mùa hè 2022 để đánh giá khả năng mô hình nắm bắt biến động mưa tần suất cao.',1,'StudyArea')
    B.add('Việt Nam trải dài trong khoảng toạ độ nào theo thesis?','~8°–23°N, 102°–110°E',['0°–10°N, 90°–100°E','20°–40°N, 100°–120°E','8°–23°S, 102°–110°W'],'Mục Study Area ghi rõ khoảng toạ độ này cho lãnh thổ Việt Nam.',1,'StudyArea')
    B.add('MOLOCH cho phép bước thời gian (dt) lớn tới mức nào so với độ phân giải ngang?','Tới 5 lần độ phân giải ngang (ds, tính bằng km)',['Bằng đúng độ phân giải ngang','Không liên quan tới độ phân giải, cố định 1 giây','Chỉ 1/10 độ phân giải ngang'],'Nhờ sơ đồ semi-implicit/semi-Lagrangian, MOLOCH ổn định với dt lớn hơn nhiều so với sơ đồ hiện truyền thống — hiệu quả tính toán hơn mà vẫn ổn định số.',2,'MOLOCH')
    for it in B.items: pass
    quiz=balance_length(B.items)
    module_page('m1','01-boi-canh-regcm5-moloch','Bối cảnh & RegCM5/MOLOCH','Vì sao cần Regional Climate Model phân giải cao cho Việt Nam', SRC_THESIS,
        f'HOÀN CHỈNH — {len(quiz)} câu quiz, bám sát Introduction + mục II.1-II.2 của thesis',parts,quiz)
    print('M1:',len(quiz),'cau')

# ============================================================ M2 ============================================================
def build_m2():
    B=Bank('m2',seed=102)
    parts=[
      {'title':'3 cấu hình thực nghiệm','bullets':['Direct 3-km (miền nhỏ, Bắc Bộ)','2 bước: 15km→3km','3 bước: 30km→10km→3km (miền lớn, cả nước)'],
       'slides':[
        sl('<h2>3 cấu hình độ phân giải được so sánh</h2>'
           +table(['Cấu hình','Số bước','Miền tính'],
                 [['Direct 3-km','1 (chạy thẳng)','NHỎ — chỉ Bắc Bộ, tâm Hà Nội'],
                  ['15km → 3km','2','LỚN — cả nước + vùng đệm'],
                  ['30km → 10km → 3km','3','LỚN — cả nước + vùng đệm']]),
           explain='Đây là điểm THEN CHỐT dễ bị bỏ sót: Direct 3-km chạy trên 1 miền NHỎ HƠN HẲN 2 cấu hình lồng — không phải cùng 1 miền chạy ở độ phân giải khác nhau.'),
        diag('../../figures/fig5_domain.png','Study Domain of the Experiments','Figure 5 (Annex A, thesis) — khung đỏ: miền Direct 3-km (chỉ Bắc Bộ); khung xanh: miền ban đầu 15-km & 30-km (phủ cả nước + vùng đệm Đông Nam Á)'),
        sl('<h2>Vì sao điều này quan trọng khi đọc kết quả?</h2>'
           +callout('warn','Lưu ý trung thực','Vì Direct 3-km không phủ toàn quốc, Taylor diagram "cả nước" (Figure 4) KHÔNG có điểm Direct 3-km — kết luận "Direct 3-km tốt nhất" trong Abstract chỉ được chứng minh trong phạm vi miền của chính nó (Bắc Bộ), KHÔNG phải ở quy mô cả nước.'),
           explain='Đây là 1 bài học phương pháp luận thực tế: khi so sánh các cấu hình mô hình có MIỀN TÍNH khác nhau, phải luôn kiểm tra phạm vi không gian trước khi so sánh trực tiếp các chỉ số thống kê.')]},
      {'title':'Nguồn dữ liệu đầu vào','bullets':['ERA5 (biên + SST)','GMTED2010 (địa hình)','ESACCI (độ ẩm đất)'],
       'slides':[
        sl('<h2>3 bộ dữ liệu đầu vào</h2>'
           +table(['Dataset','Nguồn','Độ phân giải gốc','Vai trò'],
                 [['ERA5 Reanalysis','ECMWF','~31km/0.25°, giờ','Điều kiện biên/ban đầu + SST'],
                  ['GMTED2010 DEM','USGS/EROS','~1km','Địa hình cho mọi miền tính'],
                  ['ESACCI Soil Moisture','ESA CCI','~27km/0.25°','Độ ẩm đất bề mặt ban đầu']]),
           explain='Tất cả dữ liệu tải từ ICTP RegCM Data Archive — kho dữ liệu toàn cầu chuẩn hoá sẵn cho RegCM, không dùng trực tiếp được mà phải qua tiền xử lý (reproject/nội suy/định dạng lại theo miền từng thí nghiệm).')]},
      {'title':'Pipeline xử lý thật','bullets':['4 công cụ PreProc','3 nhánh RegCM5 song song','Post-processing & Analyze'],
       'slides':[
        diag('../../figures/fig1_workflow.png','Workflow Schematic','Figure 1 (thesis, trang 9) — toàn bộ pipeline từ thu thập dữ liệu tới phân tích'),
        sl('<h2>4 công cụ tiền xử lý (PreProc)</h2>'
           +table(['Công cụ','Chức năng'],
                 [['mksurfdataCLM45','Chuẩn bị trường thuộc tính bề mặt đất từ dữ liệu toàn cầu'],
                  ['terrainCLM45','Nội suy DEM thành địa hình sẵn sàng cho mô hình'],
                  ['sstCLM45','Chuyển ERA5 SST thành file biên khớp lịch mô hình'],
                  ['icbcCLM45','Sinh điều kiện ban đầu + biên ngang từ ERA5']]),
           explain='4 công cụ chạy TUẦN TỰ, output lưu trong thư mục input*/ riêng biệt cho từng thí nghiệm để tránh xung đột.'),
        sl('<h2>Thông số kỹ thuật thật (namelist)</h2>'
           +table(['Độ phân giải','dt (giây)','Đối lưu (icup)'],
                 [['3 km','15','-1 (TẮT, giải trực tiếp)'],
                  ['10 km','75','6 (Kain-Fritsch, BẬT)'],
                  ['15 km','125','6 (Kain-Fritsch, BẬT)'],
                  ['30 km','150','6 (Kain-Fritsch, BẬT)']])
           +callout('info','Vi vật lý mây','WSM5 (ipptls=3) dùng cho MỌI thí nghiệm — Hong et al. (2004), phù hợp mô phỏng CP.'),
           explain='Quy tắc bắt buộc: ở 3km đối lưu sâu phải TẮT tham số hoá (icup=-1) vì mô hình tự giải trực tiếp — bật cả hai cùng lúc sẽ đếm trùng (double-counting) quá trình đối lưu.'),
        sl('<h2>Hạ tầng tính toán thật</h2>'
           +table(['Thành phần','Giá trị'],
                 [['Cluster','HILO/REMOSAT (dự án LOTUS, USTH)'],
                  ['Số node / CPU','25 node / 1100 CPU'],
                  ['RAM','~5400 GB'],
                  ['Quản lý job','SLURM, chạy song song MPI (mpirun)']]),
           explain='Annex C của thesis ghi chi tiết đầy đủ môi trường tính toán thật — đây chính là cụm HPC mà sinh viên M2 xin tài khoản để tiếp tục công việc liên quan RegCM5.')]}]
    B.add('Miền tính của cấu hình Direct 3-km khác gì so với 2 cấu hình lồng (nested)?','Direct 3-km dùng miền NHỎ HƠN HẲN, chỉ phủ Bắc Bộ; 2 cấu hình lồng phủ cả nước + vùng đệm',['Cả 3 cấu hình dùng chung đúng 1 miền tính','Direct 3-km phủ miền LỚN HƠN 2 cấu hình lồng','Direct 3-km chỉ chạy trên biển, không chạy trên đất liền'],'Figure 5 (Annex A) cho thấy rõ: khung đỏ (Direct 3-km) nhỏ hơn nhiều so với khung xanh (miền ban đầu 15/30-km) — đây là khác biệt THIẾT KẾ quan trọng, không chỉ là độ phân giải.',1,'Domain')
    B.add('Vì sao Taylor diagram "cả nước" (Figure 4) của thesis không có điểm Direct 3-km?','Vì miền tính của Direct 3-km không phủ toàn bộ lãnh thổ Việt Nam, nên không thể tính thống kê so sánh ở quy mô cả nước',['Vì Direct 3-km cho kết quả quá tệ nên bị loại bỏ khỏi so sánh','Vì CHIRPS không có dữ liệu cho Bắc Bộ','Vì tác giả quên vẽ thêm điểm đó'],'Đây là hệ quả trực tiếp của khác biệt miền tính đã nêu — một điểm cần đọc kỹ, không được bỏ qua khi diễn giải kết luận của thesis.',2,'Domain')
    B.add('ERA5 reanalysis có độ phân giải gốc khoảng bao nhiêu?','~31 km / 0.25°',['~1 km','~100 km','~300 km'],'Bảng 1 (Table 1: Datasets Information) của thesis ghi rõ ERA5 ~31km/0.25°, cập nhật hàng giờ, từ 1979-nay.',1,'Data')
    B.add('GMTED2010 cung cấp loại dữ liệu gì cho mô hình?','Mô hình số độ cao (địa hình), ~1km độ phân giải',['Độ ẩm đất','Nhiệt độ bề mặt biển','Lượng mưa quan trắc'],'GMTED2010 (Global Multi-resolution Terrain Elevation Data, USGS/EROS) cung cấp địa hình ~1km, dùng bởi công cụ terrainCLM45.',1,'Data')
    B.add('ESACCI Soil Moisture dùng để làm gì trong pipeline RegCM5?','Cung cấp trường độ ẩm đất bề mặt ban đầu, kết hợp quan trắc vệ tinh+in-situ',['Dùng làm biên khí quyển trên cao','Dùng để hiệu chỉnh nhiệt độ bề mặt biển','Dùng thay thế hoàn toàn cho ERA5'],'ESACCI (ESA Climate Change Initiative) cung cấp độ ẩm đất bề mặt blended vệ tinh+in-situ, ~27km/0.25°, dùng khi bật tuỳ chọn lsmoist.',2,'Data')
    B.add('4 công cụ PreProc của RegCM5 chạy theo thứ tự nào?','mksurfdataCLM45 → terrainCLM45 → sstCLM45 → icbcCLM45',['icbcCLM45 → sstCLM45 → terrainCLM45 → mksurfdataCLM45','Cả 4 công cụ chạy song song, không có thứ tự','Chỉ cần chạy icbcCLM45, 3 công cụ còn lại là tuỳ chọn'],'Thesy mô tả đúng thứ tự tuần tự này trong mục 4.1 Data Acquisition and Pre-processing.',2,'Pipeline')
    B.add('Ở độ phân giải 3km, tham số hoá đối lưu sâu (deep convection) được thiết lập thế nào?','Tắt hoàn toàn (icup_lnd=icup_ocn=-1) vì mô hình giải trực tiếp',['Bật mạnh hơn bình thường để bù sai số','Giữ nguyên như ở 30km','Chuyển sang sơ đồ Kain-Fritsch tăng cường'],'Ở 3km (convection-permitting), đối lưu sâu được giải trực tiếp bởi động lực học — bật tham số hoá đồng thời sẽ gây đếm trùng quá trình, nên bắt buộc tắt (icup=-1).',2,'Physics')
    B.add('Sơ đồ vi vật lý mây (microphysics) nào được dùng cho TẤT CẢ thí nghiệm trong thesis?','WSM5 (ipptls=3)',['SUBEX (ipptls=1)','Nogherotto/Tompkins (ipptls=2)','Không dùng sơ đồ vi vật lý nào'],'Thesis chọn WSM5 vì phù hợp mô phỏng CP, theo Hong et al. (2004) — dùng thống nhất cho cả 3 cấu hình để so sánh công bằng.',2,'Physics')
    B.add('Cụm máy tính nào được dùng để chạy các mô phỏng RegCM5 của thesis?','HILO/REMOSAT HPC cluster (dự án LOTUS, USTH)',['Google Colab','Cụm siêu máy tính quốc gia Việt Nam','AWS EC2'],'Annex C ghi rõ: 25 node, 1100 CPU, ~5400GB RAM, SLURM job scheduler — hạ tầng tính toán thật của USTH.',1,'HPC')
    B.add('Hệ thống quản lý job nào được dùng để chạy các mô phỏng trên cluster?','SLURM',['PBS','Kubernetes','Cron'],'Thesis mô tả rõ: job được submit bằng sbatch, chạy song song qua mpirun — SLURM là workload manager của cluster HILO/REMOSAT.',1,'HPC')
    quiz=balance_length(B.items)
    module_page('m2','02-thiet-ke-thi-nghiem-du-lieu','Thiết kế thí nghiệm & Dữ liệu','3 cấu hình độ phân giải, dữ liệu đầu vào, pipeline xử lý thật',SRC_THESIS,
        f'HOÀN CHỈNH — {len(quiz)} câu quiz, bám sát mục II.1, II.3-4.2 của thesis',parts,quiz)
    print('M2:',len(quiz),'cau')

# ============================================================ M3 ============================================================
def build_m3():
    B=Bank('m3',seed=103)
    parts=[
     {'title':'CHIRPS làm chuẩn quan trắc','bullets':['0.05°, vệ tinh + trạm','Funk et al. (2015)'],
      'slides':[
       sl('<h2>CHIRPS — bộ dữ liệu mưa quan trắc tham chiếu</h2>'
          +callout('info','CHIRPS là gì','Climate Hazards Group InfraRed Precipitation with Station data — bộ dữ liệu mưa lưới gần toàn cầu, độ phân giải cao (0.05°), kết hợp ước lượng hồng ngoại vệ tinh với quan trắc trạm mưa thật (Funk et al., 2015), có từ 1981-nay.')
          +ul(['Phù hợp vùng thưa trạm quan trắc như Việt Nam','Bắt được chi tiết mưa địa hình (Trường Sơn) và biến động không gian (Đồng bằng sông Cửu Long)']),
          explain='CHIRPS được chọn vì độ phân giải mịn hơn nhiều so với CMORPH/TRMM thông thường, giảm sai số nội suy khi so sánh với mô phỏng RegCM5 độ phân giải cao.')]},
     {'title':'Difference Map (bản đồ sai số không gian)','bullets':['bias = mô phỏng − quan trắc','Đơn vị mm/ngày'],
      'slides':[
       sl('<h2>Difference Map: định nghĩa</h2>'
          +formula('Sai số không gian','bias(x,y) = PR_mô phỏng(x,y) − PR_CHIRPS(x,y)',
                   [('Dương (+)','mô hình ƯỚC TÍNH CAO HƠN quan trắc (overestimate)'),('Âm (−)','mô hình ƯỚC TÍNH THẤP HƠN quan trắc (underestimate)')]),
          explain='Difference map cho thấy PHÂN BỐ KHÔNG GIAN của sai số — khác với 1 con số bias trung bình duy nhất, nó lộ ra những vùng cụ thể mô hình làm tốt/kém.'),
       diag('../../figures/fig2_diffmap.png','Difference Maps of Experiment Output versus Observation Data','Figure 2 (thesis, trang 14) — 3 bản đồ sai số (a,b,c) cho 3 cấu hình, thang màu ±20mm/ngày')]},
     {'title':'Taylor Diagram — 3 chỉ số trong 1 biểu đồ','bullets':['Tương quan không gian','Độ lệch chuẩn chuẩn hoá','RMSD có tâm'],
      'slides':[
       sl('<h2>Taylor Diagram: 3 thống kê cùng lúc</h2>'
          +table(['Trục/vị trí','Ý nghĩa'],
                 [['Góc (từ trục đứng)','Hệ số tương quan không gian giữa mô phỏng và CHIRPS'],
                  ['Khoảng cách gốc (bán kính)','Độ lệch chuẩn đã chuẩn hoá theo CHIRPS'],
                  ['Khoảng cách tới điểm CHIRPS','RMSD có tâm (centered root-mean-square difference)']])
          +callout('good','Vì sao hữu ích','Biểu diễn được đồng thời 3 khía cạnh hiệu năng mô hình (tương quan, biên độ biến động, sai số tổng hợp) trên CÙNG 1 điểm — dễ so sánh nhiều cấu hình.'),
          explain='Điểm quan trắc CHIRPS tự so với chính nó luôn nằm ở (tương quan=1, std chuẩn hoá=1, RMSD=0) — càng gần điểm này, cấu hình mô phỏng càng khớp quan trắc.'),
       diag('../../figures/fig3_taylor_north.png','Taylor Diagram — Northern Vietnam','Figure 3 (thesis, trang 16) — so sánh 3 cấu hình với CHIRPS, riêng Bắc Bộ')]}]
    B.add('Trong difference map, giá trị bias DƯƠNG có nghĩa là gì?','Mô hình ước tính CAO HƠN quan trắc (overestimate)',['Mô hình ước tính thấp hơn quan trắc','Mô hình và quan trắc khớp hoàn toàn','Dữ liệu bị lỗi, không có ý nghĩa'],'Theo định nghĩa bias = mô phỏng − quan trắc, giá trị dương nghĩa là mô hình cho giá trị mưa lớn hơn thực tế đo được (overestimate).',1,'DiffMap')
    B.add('CHIRPS được dùng trong thesis với vai trò gì?','Bộ dữ liệu quan trắc tham chiếu để đánh giá độ chính xác RegCM5',['Một trong 3 cấu hình RegCM5 cần so sánh','Dữ liệu biên đầu vào cho mô hình','Công cụ tối ưu hoá cấu hình mô hình'],'CHIRPS không phải đầu vào mô hình — nó là chuẩn quan trắc độc lập (observational benchmark) để kiểm chứng kết quả mô phỏng.',1,'CHIRPS')
    B.add('CHIRPS có độ phân giải không gian khoảng bao nhiêu?','0.05°',['0.25°','1°','5km×5km cố định, không theo độ'],'Thesis ghi rõ CHIRPS là sản phẩm "quasi-global, high-resolution (0.05°)".',1,'CHIRPS')
    B.add('Trên Taylor diagram, điểm biểu diễn chính quan trắc CHIRPS (so với chính nó) nằm ở đâu?','Tương quan = 1, độ lệch chuẩn hoá = 1, RMSD = 0',['Tương quan = 0, độ lệch chuẩn hoá = 0','Ở gốc toạ độ (0,0)','Vị trí ngẫu nhiên, không cố định'],'Điểm tham chiếu luôn có tương quan hoàn hảo với chính nó (=1), độ lệch chuẩn chuẩn hoá =1 (bằng chính nó), và RMSD=0 — mọi điểm mô phỏng khác được so với vị trí lý tưởng này.',2,'Taylor')
    B.add('Taylor diagram thể hiện đồng thời bao nhiêu chỉ số thống kê trên cùng 1 điểm?','3 (tương quan không gian, độ lệch chuẩn chuẩn hoá, RMSD có tâm)',['1 (chỉ tương quan)','2 (tương quan và RMSE thường)','5'],'Đây chính là giá trị cốt lõi của Taylor diagram — gói gọn 3 khía cạnh hiệu năng mô hình trong 1 hình duy nhất, dễ so sánh nhiều cấu hình.',1,'Taylor')
    B.add('Vì sao thesis chọn PHÂN TÍCH MƯA (precipitation rate) làm biến trọng tâm thay vì nhiệt độ hay áp suất?','Mưa có biến động không gian lớn, nhạy với độ phân giải, và có dữ liệu quan trắc chất lượng cao (CHIRPS) sẵn sàng',['Vì mưa dễ tính toán hơn các biến khác','Vì nhiệt độ và áp suất không có dữ liệu quan trắc nào','Vì RegCM5 chỉ mô phỏng được mưa, không mô phỏng được biến khác'],'Mục III ghi rõ: mưa "đặc biệt hiệu quả trong việc làm nổi bật ngay cả khác biệt tinh tế" giữa các cấu hình, nhờ tính biến động không gian cao và sẵn có observational benchmark chất lượng.',2,'Method')
    B.add('Difference map và Taylor diagram khác nhau cơ bản ở điểm nào?','Difference map cho PHÂN BỐ KHÔNG GIAN chi tiết của sai số; Taylor diagram TÓM TẮT hiệu năng tổng thể bằng 3 con số duy nhất',['Difference map chỉ dùng cho nhiệt độ, Taylor diagram chỉ dùng cho mưa','Cả hai hoàn toàn giống nhau, chỉ khác tên gọi','Difference map dùng cho dữ liệu vệ tinh, Taylor diagram dùng cho dữ liệu trạm'],'Hai công cụ bổ sung cho nhau: difference map lộ rõ VỊ TRÍ sai số (vd vùng núi/đồng bằng), Taylor diagram tóm tắt hiệu năng TỔNG THỂ bằng 3 chỉ số trong 1 điểm.',2,'Method')
    quiz=balance_length(B.items)
    module_page('m3','03-phuong-phap-danh-gia','Phương pháp đánh giá','Difference Map & Taylor Diagram — công cụ định lượng sai số mô hình',SRC_THESIS,
        f'HOÀN CHỈNH — {len(quiz)} câu quiz, bám sát mục III.1-III.2 của thesis',parts,quiz)
    print('M3:',len(quiz),'cau')

# ============================================================ M4 ============================================================
def build_m4():
    B=Bank('m4',seed=104)
    parts=[
     {'title':'Kết quả định lượng thật (Annex D)','bullets':['Bias domain-mean','Taylor Bắc Bộ','Taylor cả nước'],
      'slides':[
       sl('<h2>Bias trung bình toàn miền (Table 3, Annex D)</h2>'
          +table(['Cấu hình','Mean bias (%)','RMSE (%)'],
                 [['Direct 3-km','−79.29','82.03'],['15km→3km','−51.29','62.57'],['30km→10km→3km','−52.19','63.46']])
          +callout('warn','Đọc đúng con số','Direct 3-km có bias trung bình (%) ÂM LỚN HƠN (lệch xa hơn) 2 cấu hình lồng ở chỉ số NÀY — bias domain-mean không nhất thiết đồng thuận với Taylor diagram, vì 2 chỉ số đo khía cạnh khác nhau (sai số trung bình vs. cấu trúc không gian).'),
          explain='Đây là 1 điểm tinh tế dễ bị đọc nhầm nếu chỉ nhìn tiêu đề thesis: trên chỉ số bias %, Direct 3-km KHÔNG phải tốt nhất — phải xem đúng Taylor diagram (mục sau) mới thấy lý do thesis kết luận nó "tốt nhất" (ở khía cạnh tương quan/cấu trúc không gian, trong phạm vi miền riêng của nó).'),
       sl('<h2>Taylor Bắc Bộ (Table 4) — SỐ LIỆU THẬT</h2>'
          +table(['Cấu hình','Tương quan','Std chuẩn hoá','RMSD'],
                 [['Direct 3-km','0.138','1.475','1.664'],['15km→3km','−0.031','2.624','2.837'],['30km→10km→3km','−0.040','2.638','2.858']])
          +callout('warn','Trung thực về độ lớn','TẤT CẢ hệ số tương quan đều RẤT THẤP (0.138) hoặc ÂM (−0.031, −0.040). "Direct 3-km tốt nhất" là so sánh TƯƠNG ĐỐI (ít tệ nhất trong 3), KHÔNG phải mô phỏng tốt theo nghĩa tuyệt đối.'),
          explain='Tương quan dương yếu + 2 cấu hình kia tương quan ÂM cho thấy cả 3 cấu hình đều gặp khó khăn thực sự trong việc tái tạo đúng cấu trúc không gian mưa quan trắc ở giai đoạn 4 tháng này — đây là 1 bài học trung thực khoa học: so sánh tương đối không đồng nghĩa với "tốt".'),
       sl('<h2>Taylor cả nước (Table 5) — LƯU Ý QUAN TRỌNG VỀ MIỀN</h2>'
          +table(['Cấu hình','Tương quan','Std chuẩn hoá','RMSD'],
                 [['15km→3km','0.038','1.686','1.927'],['30km→10km→3km','0.054','1.696','1.923'],['Direct 3-km','— (không có, xem M2)','—','—']])
          +callout('bad','Không thể so sánh trực tiếp Direct 3-km ở quy mô cả nước','Vì miền Direct 3-km không phủ toàn quốc (xem M2) — kết luận "Direct 3-km là lựa chọn tối ưu cho Việt Nam" trong Abstract CHƯA được chứng minh ở bảng này, chỉ đúng trong phạm vi Bắc Bộ.'),
          explain='Đây là flag phương pháp luận quan trọng nhất của toàn bộ thesis — một ví dụ thực tế cho bài học "luôn kiểm tra phạm vi không gian trước khi so sánh chỉ số giữa các mô hình có miền tính khác nhau".'),
       diag('../../figures/fig4_taylor_vn.png','Taylor Diagram — Vietnam (full domain)','Figure 4 (thesis, trang 17) — chỉ có 2 cấu hình lồng, không có Direct 3-km')]},
     {'title':'Kết luận & đề xuất cải thiện','bullets':['3 bước > 2 bước (ổn định hơn)','Đề xuất cải thiện kỹ thuật thật'],
      'slides':[
       sl('<h2>Kết luận thực tế của thesis (đọc đúng sắc thái)</h2>'
          +ul(['Trong phạm vi MIỀN RIÊNG (Bắc Bộ): Direct 3-km có tương quan/bias không gian tốt nhất',
               'Ở quy mô CẢ NƯỚC (chỉ so được 2 cấu hình lồng): cấu hình 3 bước (30→10→3km) ổn định hơn, tương quan nhỉnh hơn 2 bước (15→3km)',
               'Lựa chọn thực tế phụ thuộc chi phí tính toán: Direct 3-km chính xác nhất nhưng tốn tài nguyên nhất']),
          explain='Thesis đề xuất: nếu đủ tài nguyên và chỉ cần vùng nhỏ → Direct 3-km; nếu cần miền lớn hoặc hạn chế tài nguyên → 3 bước là lựa chọn cân bằng hợp lý hơn 2 bước.'),
       sl('<h2>5 đề xuất cải thiện kỹ thuật thật (mục III.3)</h2>'
          +table(['Đề xuất','Cách làm'],
                 [['Địa hình phân giải cao hơn','tersrc=1km_DEM.nc (vd Copernicus 30″), chạy lại terrainCLM45'],
                  ['Hiệu chỉnh phân tầng theo độ cao','Chia dải độ cao (0-500m, 500-1000m, >1000m), hiệu chỉnh PR bằng bảng tra trạm'],
                  ['Spectral nudging','Bật trên 2000m để neo hội tụ ẩm quy mô lớn theo tái phân tích'],
                  ['Tinh chỉnh sơ đồ đối lưu','Giảm tốc độ entrainment (c_ent=0.5) ở nest 15/30km để tăng cường uplift ở địa hình dốc'],
                  ['Cập nhật biên ngang thường xuyên hơn','Giảm ibdyfrq từ 6h xuống 3h để bám sát ERA5 hơn khi đối lưu biến đổi nhanh trên núi']]),
          explain='Đây là các đề xuất CỤ THỂ, có tên tham số namelist thật — một ví dụ tốt về cách thesis chuyển kết quả phân tích thành khuyến nghị kỹ thuật khả thi cho nghiên cứu tiếp theo.')]}]
    B.add('Theo Table 3 (Annex D), cấu hình nào có |bias trung bình| LỚN NHẤT?','Direct 3-km (−79.29%)',['15km→3km (−51.29%)','30km→10km→3km (−52.19%)','Cả 3 bằng nhau'],'Table 3 ghi rõ: Direct 3-km có mean bias −79.29%, lớn hơn đáng kể so với 2 cấu hình lồng (~−51 đến −52%).',1,'Table3')
    B.add('Theo Table 4 (Taylor Bắc Bộ), cấu hình nào có hệ số tương quan ÂM?','Cả 2 cấu hình lồng (15km→3km: −0.031; 30km→10km→3km: −0.040)',['Chỉ Direct 3-km','Không có cấu hình nào âm','Cả 3 cấu hình đều âm'],'Direct 3-km có tương quan dương yếu (0.138); 2 cấu hình lồng đều có tương quan ÂM ở Bắc Bộ — đây là lý do Direct 3-km được xem là "tốt nhất" trong phạm vi miền riêng của nó.',2,'Table4')
    B.add('Vì sao Table 5 (Taylor cả nước) KHÔNG có dòng dữ liệu cho Direct 3-km?','Vì miền tính Direct 3-km không phủ toàn bộ Việt Nam, không đủ dữ liệu để tính thống kê trên toàn miền',['Vì Direct 3-km cho kết quả quá tệ nên bị loại khỏi báo cáo','Vì CHIRPS thiếu dữ liệu cho miền Nam','Lỗi đánh máy của tác giả, đáng lẽ phải có'],'Đây là hệ quả trực tiếp của việc Direct 3-km dùng miền tính nhỏ hơn hẳn (chỉ Bắc Bộ) — không đủ phạm vi không gian để tính thống kê so sánh ở quy mô cả nước.',2,'Table5')
    B.add('Kết luận "Direct 3-km là cấu hình tối ưu cho Việt Nam" trong Abstract có được chứng minh đầy đủ ở quy mô CẢ NƯỚC không?','KHÔNG — chỉ được chứng minh trong phạm vi miền riêng của nó (Bắc Bộ), vì không có dữ liệu Direct 3-km ở Table 5 để so sánh cả nước',['Có, Table 5 đã chứng minh đầy đủ ở quy mô cả nước','Có, vì Direct 3-km luôn tốt hơn ở mọi miền có thể so sánh','Không liên quan, Abstract không đưa ra kết luận nào về phạm vi không gian'],'Đây là điểm cần đọc trung thực: Abstract khái quát hoá "cho Việt Nam" nhưng bằng chứng định lượng đầy đủ nhất (Table 4) chỉ giới hạn ở Bắc Bộ — một bài học phản biện khoa học quan trọng khi đọc bất kỳ nghiên cứu nào.',3,'Critical')
    B.add('Trong 2 cấu hình lồng (so ở cả nước, Table 5), cấu hình nào có tương quan cao hơn?','30km→10km→3km (0.054) nhỉnh hơn 15km→3km (0.038)',['15km→3km cao hơn hẳn','Bằng nhau tuyệt đối','Không thể so sánh vì đơn vị khác nhau'],'Table 5: 30→10→3km có corr=0.054 so với 15→3km corr=0.038 — nhất quán với kết luận thesis rằng cấu hình 3 bước ổn định hơn 2 bước.',2,'Table5')
    B.add('Đề xuất cải thiện nào liên quan tới việc bật spectral nudging?','Bật trên 2000m để neo hội tụ ẩm quy mô lớn theo tái phân tích, tránh trôi dạt ở miền mẹ',['Tắt hoàn toàn mọi nudging để mô hình tự do hơn','Chỉ áp dụng nudging ở vùng biển','Tăng bước thời gian dt lên gấp đôi'],'Mục III.3 đề xuất bật spectral nudging (nudge_spectral=.true.) trên 2000m — giữ hội tụ ẩm quy mô lớn trên núi khớp với ERA5, hạn chế trôi dạt trong miền mẹ.',2,'Improve')
    B.add('Đề xuất cải thiện nào liên quan tới tần suất cập nhật biên ngang?','Giảm ibdyfrq từ 6 giờ xuống 3 giờ để bám sát ERA5 tốt hơn khi đối lưu trên núi biến đổi nhanh',['Tăng ibdyfrq lên 12 giờ để tiết kiệm tài nguyên','Loại bỏ hoàn toàn điều kiện biên ngang','Chỉ cập nhật biên ngang 1 lần duy nhất khi bắt đầu chạy'],'Mục "Periodic Lateral Refresh" đề xuất giảm ibdyfrq (boundary condition interval) từ 6h xuống 3h.',2,'Improve')
    B.add('Nhìn tổng thể, thesis khuyến nghị gì khi tài nguyên tính toán bị giới hạn hoặc cần miền lớn?','Dùng cấu hình 3 bước (30km→10km→3km) như một lựa chọn cân bằng giữa độ chính xác và hiệu quả tính toán',['Luôn dùng Direct 3-km bất kể chi phí','Bỏ hoàn toàn ý tưởng downscaling, chỉ dùng GCM thô','Dùng cấu hình 2 bước vì rẻ nhất, bỏ qua độ ổn định'],'Kết luận thực tế (mục IV): 3 bước kém chính xác hơn Direct 3-km đôi chút nhưng ổn định hơn 2 bước và hiệu quả hơn nhiều về tính toán — lựa chọn thực tế hợp lý khi có ràng buộc tài nguyên/miền lớn.',2,'Conclusion')
    quiz=balance_length(B.items)
    module_page('m4','04-ket-qua-thao-luan','Kết quả & Thảo luận','Số liệu thật (Table 3-5) + lưu ý trung thực về phạm vi so sánh miền',SRC_THESIS,
        f'HOÀN CHỈNH — {len(quiz)} câu quiz, bám sát mục III (kết quả) + Annex D + đề xuất cải thiện của thesis',parts,quiz)
    print('M4:',len(quiz),'cau')

if __name__=='__main__':
    build_m1(); build_m2(); build_m3(); build_m4()
