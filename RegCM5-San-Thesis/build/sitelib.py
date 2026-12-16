import os, json
from hx import *
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),'..'))
SITE_TITLE='RegCM5 Resolution Study · USTH'
MODULES=[
 ('m1','01-boi-canh-regcm5-moloch','M1 · Bối cảnh & RegCM5/MOLOCH'),
 ('m2','02-thiet-ke-thi-nghiem-du-lieu','M2 · Thiết kế thí nghiệm & Dữ liệu'),
 ('m3','03-phuong-phap-danh-gia','M3 · Phương pháp đánh giá (Difference Map & Taylor)'),
 ('m4','04-ket-qua-thao-luan','M4 · Kết quả & Thảo luận'),
]
NAV=[('Trang chủ','{r}index.html'),('Ngân hàng câu hỏi','{r}bank/index.html')]
def page(title,body,depth,desc='',scripts=(),extra_head=''):
    r='../'*depth
    nav=''.join(f'<a href="{u.format(r=r)}">{t}</a>' for t,u in NAV)
    sc=''.join(f'<script src="{r}_shared/{s}"></script>' for s in scripts)
    logo=f'<img src="{r}assets/logos/usth_logo.png" alt="USTH">'
    return f'''<!doctype html><html lang="vi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)} · {SITE_TITLE}</title><meta name="description" content="{esc(desc)}">
<script>(function(){{try{{var t=localStorage.getItem('site-theme');if(t&&t!=='light')document.documentElement.setAttribute('data-theme',t);var f=localStorage.getItem('site-font');if(f)document.documentElement.style.fontSize=f}}catch(e){{}}}})();</script>
<link rel="stylesheet" href="{r}_shared/common.css"><link rel="stylesheet" href="{r}_shared/usth_theme.css">{extra_head}</head><body>
<header class="top"><div class="wrap"><a class="brand" href="{r}index.html">{logo} RegCM5 Resolution Study</a><nav>{nav}
<details class="menu"><summary>🎨 Giao diện</summary><div class="pop"><button data-set-theme="light">Sáng</button><button data-set-theme="dark">Tối</button><button data-set-theme="sepia">Sepia</button><hr><button data-set-font="14px">Chữ nhỏ</button><button data-set-font="16px">Chữ vừa</button><button data-set-font="19px">Chữ lớn</button></div></details></nav></div></header>
<main class="wrap">{body}</main>
<footer class="foot"><div class="wrap"><p><b>Site tự học riêng:</b> dựa trên khoá luận cử nhân "Performance Evaluation of RegCM5 Simulations with Different Resolution Configurations over Vietnam" — Phạm Tuấn San (2025), GVHD TS Nguyễn Xuân Thành, phản biện TS Nguyễn Lê Dũng, USTH. Tài liệu tự học không chính thức, mọi số liệu/hình trích trực tiếp từ bản PDF luận văn gốc. Logo USTH chính thức, xác minh bằng đọc pixel thật: xanh #273896, đỏ #ED1C24.</p></div></footer>
<script src="{r}_shared/theme.js"></script>{sc}</body></html>'''
def write(relpath,content):
    p=os.path.join(ROOT,relpath); os.makedirs(os.path.dirname(p),exist_ok=True)
    open(p,'w',encoding='utf-8').write(content)
def module_page(mid,slug,title,subtitle,source,status,parts,quiz_items,notes='',notebook_links=None):
    s=[]
    cover=sl(f'<h1>{esc(title)}</h1><p style="color:var(--muted)">{esc(subtitle)}</p>'
             f'<p style="font-size:.8em;color:var(--muted)">Nguồn: {esc(source)}</p>','','', '')
    s.append((cover,False))
    for p_i,part in enumerate(parts,1):
        s.append((divider(p_i,len(parts),part['title'],part['bullets']),True))
        for sh in part['slides']:
            s.append((sh,False))
    deck_html=deck(s,deck_id=mid+'-deck')
    qb=quiz_block(mid+'-qz',quiz_items[:10],title='Tự kiểm tra nhanh (10/{} câu, xem đầy đủ ở Ngân hàng câu hỏi)'.format(len(quiz_items)))
    nb_html=''
    if notebook_links:
        items=''.join(f'<li><a href="{href}" target="_blank" rel="noopener">{esc(lbl)}</a></li>' for lbl,href in notebook_links)
        nb_html=f'<h2>Thực hành</h2><ul>{items}</ul>'
    body=f'''<div class="usth-banner"><img src="../../assets/logos/usth_logo.png"><div><div class="t">{esc(title)}</div><div class="s">{esc(subtitle)} · {esc(status)}</div></div></div>
<p class="lead">Nguồn: {esc(source)}</p>
{deck_html}
<h2>Ngân hàng câu hỏi ({len(quiz_items)} câu)</h2>
{qb}
<p><a href="bank.html">→ Mở ngân hàng đầy đủ {len(quiz_items)} câu (lọc/làm lại)</a></p>
{nb_html}
{notes}
<p class="modnav"><a href="../index.html">← Về trang chủ các module</a></p>'''
    write(f'vi/{slug}/index.html',page(title,body,2,desc=subtitle,scripts=['theme.js','deck.js','quiz.js']))
    os.makedirs(os.path.join(ROOT,'data','qbank'),exist_ok=True)
    bank_items=[]
    for i,it in enumerate(quiz_items):
        bank_items.append(dict(id=f'{mid}-{i+1:03d}',q=it['q'],opts=it['opts'],correct=it['correct'],explain=it['explain'],
            level=it.get('level',1),topic=it.get('topic',''),origin=it.get('origin','goc'),src=it.get('src','')))
    bank_data=dict(module=mid,items=bank_items,essays=[])
    bank_body=(f'<h1>Ngân hàng câu hỏi — {esc(title)}</h1><p class="lead">{len(bank_items)} câu, {esc(status)}.</p>'
        f'<div id="bank"></div><script id="bank-data" type="application/json">'
        + json.dumps(bank_data,ensure_ascii=False).replace('</','<\\/') + '</script>')
    write(f'vi/{slug}/bank.html',page('Ngân hàng câu hỏi · '+title,bank_body,2,scripts=['theme.js','bank.js']))
    return bank_items
