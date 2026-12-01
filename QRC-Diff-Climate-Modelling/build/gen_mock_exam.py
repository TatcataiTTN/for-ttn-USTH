# -*- coding: utf-8 -*-
"""Luyen de: tai dung exam.js nguyen ban (he thong da co san trong ptit-interactive/shared/exam.js,
dung cho mon Toan roi rac PTIT — frame o day KHONG doi, chi doi du lieu cau hoi).
exam.js doi hoi dung 15 cau/de, co field q/opts/correct/explain/src."""
import sys,os,json,importlib,random
sys.path.insert(0,os.path.dirname(__file__))
from hx import *
from sitelib import page, write

MOD_LABEL={'m1':'M1','m2':'M2','m3':'M3','m4':'M4','m5':'M5','m6':'M6','m7':'M7'}
pool={}
for mid in ['m1','m2','m3','m4','m5','m6','m7']:
    mod=importlib.import_module(f'gen_{mid}')
    pool[mid]=[dict(q=it['q'],opts=it['opts'],correct=it['correct'],explain=it['explain'],
        src=f"{MOD_LABEL[mid]} · {it.get('topic','')}") for it in mod.B.items]

rng=random.Random(42)
all_items=[]
for mid in pool: all_items+=pool[mid]
rng.shuffle(all_items)

def make_set(items,n=15):
    return items[:n] if len(items)>=n else items

# De 1: tron deu ca 7 module (random nhung deterministic nho seed co dinh)
set1=make_set(all_items,15)
# De 2: uu tien 2 bai bao chinh + thiet ke mo rong (M1, M2, M4, M5) — "de chuyen sau QRC/Drifting"
focus=[]
for mid in ['m1','m2','m4','m5']: focus+=pool[mid]
rng2=random.Random(7); rng2.shuffle(focus)
set2=make_set(focus,15)

sets=[set1,set2]
exam_data=dict(sets=sets)
body=f'''<h1>Luyện đề tổng hợp — 2 đề, 15 câu/đề, 30 phút</h1>
<p class="lead">Đề 1: trộn đều cả 7 module. Đề 2: tập trung QRC/Drifting + 2 bài báo chính (M1, M2, M4, M5). Câu hỏi lấy từ ngân hàng {sum(len(v) for v in pool.values())} câu đã verify nguồn — xem lại module gốc nếu cần ngữ cảnh/công thức đầy đủ.</p>
<div id="exam"></div>
<script id="exam-data" type="application/json">{json.dumps(exam_data,ensure_ascii=False).replace('</','<\\/')}</script>
<p class="modnav"><a href="../../index.html">← Về trang chủ</a></p>'''
write('vi/mock-exam/index.html',page('Luyện đề có đồng hồ',body,2,
    desc='2 đề thi thử tổng hợp, 15 câu/đề, đồng hồ 30 phút',scripts=['theme.js','exam.js']))
print('Da ghi vi/mock-exam/index.html, de1=',len(set1),'cau, de2=',len(set2),'cau')
