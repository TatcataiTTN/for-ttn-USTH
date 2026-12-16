# -*- coding: utf-8 -*-
import sys,os,json,re
sys.path.insert(0,os.path.dirname(__file__))
from sitelib import page, write, MODULES, ROOT

all_items=[]
for mid,slug,title in MODULES:
    p=os.path.join(ROOT,'vi',slug,'bank.html')
    txt=open(p,encoding='utf-8').read()
    m=re.search(r'<script id="bank-data" type="application/json">(.*?)</script>',txt,re.S)
    data=json.loads(m.group(1))
    all_items.extend(data['items'])

bank_data=dict(module='all',items=all_items,essays=[])
body=(f'<div class="usth-banner"><img src="../assets/logos/usth_logo.png"><div><div class="t">Ngân hàng câu hỏi tổng hợp</div>'
      f'<div class="s">{len(all_items)} câu, gộp từ 4 module</div></div></div>'
      f'<div id="bank"></div><script id="bank-data" type="application/json">'
      + json.dumps(bank_data,ensure_ascii=False).replace('</','<\\/') + '</script>')
write('bank/index.html', page('Ngân hàng câu hỏi tổng hợp', body, 1, scripts=['theme.js','bank.js']))
print('Bank aggregate:', len(all_items), 'cau')
