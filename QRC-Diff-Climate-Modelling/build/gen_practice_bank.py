# -*- coding: utf-8 -*-
"""Gom toan bo cau hoi 7 module thanh 1 Practice Bank dung chung, tai dung bank.js nguyen ban.
Import tung gen_mN module (da chay xong, co san B.items) thay vi doc lai HTML da sinh."""
import sys,os,json,importlib
sys.path.insert(0,os.path.dirname(__file__))
from hx import *
from sitelib import page, write, MODULES, ROOT

MOD_LABEL={'m1':'M1 · ENSO-PDO-EASM','m2':'M2 · Reservoir Computing & QRC','m3':'M3 · Lịch sử RC',
    'm4':'M4 · Generative Model & Drifting','m5':'M5 · Ứng dụng mở rộng','m6':'M6 · Literature & Textbook',
    'm7':'M7 · Các thế hệ mô hình thời tiết'}

all_items=[]
for mid in ['m1','m2','m3','m4','m5','m6','m7']:
    mod=importlib.import_module(f'gen_{mid}')
    for i,it in enumerate(mod.B.items):
        all_items.append(dict(id=f'{mid}-{i+1:03d}',q=it['q'],opts=it['opts'],correct=it['correct'],
            explain=it['explain'],level=it.get('level',1),
            topic=f"{MOD_LABEL[mid]} — {it.get('topic','')}" if it.get('topic') else MOD_LABEL[mid],
            origin=it.get('origin','goc'),src=MOD_LABEL[mid]))

print('Tong so cau Practice Bank:',len(all_items))
bank_data=dict(module='all',items=all_items,essays=[])
body=(f'<h1>Ngân hàng câu hỏi tổng hợp — {len(all_items)} câu, cả 7 module</h1>'
    f'<p class="lead">Lọc theo mức độ/chủ đề (chủ đề đã gắn tiền tố module, vd "M1 · ENSO-PDO-EASM — EASMI") hoặc chỉ xem câu đã làm sai. Toàn bộ câu bám nguồn thật (paper/thesis/textbook/GiaiThich.md) đã verify trong từng module — xem lại module gốc để có đầy đủ ngữ cảnh/công thức.</p>'
    f'<div id="bank"></div><script id="bank-data" type="application/json">'
    + json.dumps(bank_data,ensure_ascii=False).replace('</','<\\/') + '</script>'
    '<p class="modnav"><a href="../../index.html">← Về trang chủ</a></p>')
write('vi/practice-bank/index.html',page('Ngân hàng câu hỏi tổng hợp',body,2,
    desc=f'{len(all_items)} câu trắc nghiệm tổng hợp từ 7 module',scripts=['theme.js','bank.js']))
print('Da ghi vi/practice-bank/index.html')
