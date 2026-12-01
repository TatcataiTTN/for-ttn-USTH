# -*- coding: utf-8 -*-
import sys,os,json
sys.path.insert(0,os.path.dirname(__file__))
from hx import *
from sitelib import page, write, ROOT

sst=json.load(open(os.path.join(ROOT,'data','lab_sst_data.json'),encoding='utf-8'))
data_script=f"<script>window.LAB_SST_DATA={json.dumps(sst)};</script>"

body=f'''<h1>Lab mô phỏng — QRC, Drifting, Reservoir Computing, Bias Correction</h1>
<p class="lead">4 mô phỏng tương tác chạy 100% trong trình duyệt (JS thuần, không backend). Mọi công thức port TRỰC TIẾP từ notebook đã verify chạy thật trong <code>08_The_He_Mo_Hinh_Thoi_Tiet/*/demo.ipynb</code> hoặc công thức chuẩn ngành khí tượng — không có công thức nào tự bịa cho riêng trang này.</p>
<div class="callout warn"><b class="t">⚠️ Quy mô rút gọn, không phải mô hình đầy đủ</b>Đúng tinh thần minh bạch của M7: Echo State Network ở đây là reservoir cổ điển (không phải mạch lượng tử qiskit thật theo Hamiltonian MFIM của paper QRC — xem M2); trường Drifting là toy Gaussian-kernel (không phải mạng neural đầy đủ — xem M4); dữ liệu SST chỉ 12 tháng của năm 2020 (không phải 165 năm của bài #1).</div>

<h2>1. Echo State Network trên chuỗi SST thật</h2>
<p>Chỉnh số đơn vị reservoir, bán kính phổ, leak rate, hệ số ridge — xem RMSE dự báo 1 bước thay đổi ra sao. Đúng nguyên tắc QRC/ESN: reservoir KHÔNG được huấn luyện, chỉ readout tuyến tính train thật.</p>
<div class="sim" data-sim="esn"></div>

<h2>2. Quantile Mapping bias-correction</h2>
<p>Thuật toán downscaling thống kê kinh điển (M7 thế hệ 6) chạy trên chính dữ liệu SST thật.</p>
<div class="sim" data-sim="qmap"></div>

<h2>3. Toy Drifting field</h2>
<p>Minh hoạ trực quan cách một trường drift đẩy dần 200 hạt từ phân phối nguồn về phân phối đích thật — xem công thức đầy đủ ở M4.</p>
<div class="sim" data-sim="drift"></div>

<h2>4. Bộ chỉ số đánh giá mô hình khí hậu (POD/FAR/CSI/HSS/KGE)</h2>
<p>Công thức chuẩn ngành dùng chung để đánh giá MỌI mô hình dự báo khí hậu (cổ điển lẫn QRC/Drifting) — xem thêm lý thuyết đầy đủ ở M5 "Đánh giá mô hình khí hậu dùng chung".</p>
<div class="sim" data-sim="skillscore"></div>

<p class="modnav"><a href="../../index.html">← Về trang chủ</a></p>
'''
write('vi/lab/index.html',page('Lab mô phỏng tương tác',data_script+body,2,
    desc='4 mô phỏng tương tác: ESN, Quantile Mapping, Drifting, POD/FAR/CSI/HSS/KGE',
    scripts=['theme.js','sim_climate.js']))
print('Da ghi vi/lab/index.html')
