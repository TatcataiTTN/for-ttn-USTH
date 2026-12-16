# -*- coding: utf-8 -*-
import sys,os,json,glob
sys.path.insert(0,os.path.dirname(__file__))
from sitelib import page, write, MODULES, ROOT

def count_quiz(mid):
    p=os.path.join(ROOT,'vi',[s for m,s,_ in MODULES if m==mid][0],'bank.html')
    try:
        txt=open(p,encoding='utf-8').read()
        import re
        m=re.search(r'"items":\s*\[(.*?)\]\s*,\s*"essays"',txt,re.S)
        return txt.count('"q":')
    except Exception:
        return 0

cards=''
total=0
for mid,slug,title in MODULES:
    n=count_quiz(mid)
    total+=n
    cards+=f'''<div class="card"><h3>{title}</h3><p>{n} câu quiz</p>
<p><a href="vi/{slug}/index.html">Học module →</a> · <a href="vi/{slug}/bank.html">Ngân hàng câu hỏi →</a></p></div>'''

body=f'''<div class="usth-banner"><img src="assets/logos/usth_logo.png"><div><div class="t">RegCM5 Resolution Study</div>
<div class="s">Site tự học riêng — dựa trên khoá luận cử nhân của Phạm Tuấn San (2025), GVHD TS Nguyễn Xuân Thành, USTH</div></div></div>
<p class="lead">4 module, {total} câu quiz — đánh giá hiệu năng mô hình khí hậu khu vực RegCM5 (lõi MOLOCH) với 3 cấu hình độ phân giải khác nhau trên Việt Nam, mùa gió mùa hè 2022.</p>
<div class="cards">{cards}</div>
<h2>Vì sao site này tồn tại</h2>
<p>Đây là tài liệu tự học không chính thức dựng từ 1 khoá luận cử nhân thật (không bịa số liệu — mọi bảng/hình trích trực tiếp từ PDF gốc, đã verify bằng cả đọc text lẫn render ảnh trang thật). Mục đích: giúp sinh viên mới (vd thực tập sinh M2 cùng nhóm nghiên cứu) làm quen nhanh với RegCM5/MOLOCH, pipeline xử lý dữ liệu khí hậu khu vực, và 2 công cụ đánh giá mô hình kinh điển (difference map, Taylor diagram) — trước khi bắt tay vào các đề tài lớn hơn cùng nhóm (vd BM-04 hạn chớp nhoáng, Q1.02 khí hậu đô thị).</p>
<h2>Nguồn</h2>
<p>Phạm Tuấn San (2025), "Performance Evaluation of RegCM5 Simulations with Different Resolution Configurations over Vietnam", Khoá luận cử nhân, USTH. GVHD: TS Nguyễn Xuân Thành. Phản biện: TS Nguyễn Lê Dũng.</p>'''
write('index.html', page('Trang chủ', body, 0, desc='Site tự học về luận văn RegCM5 của Phạm Tuấn San'))
print('Homepage done, total quiz:', total)
