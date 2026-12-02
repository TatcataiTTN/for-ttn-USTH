import sys,os,json,re
sys.path.insert(0,os.path.dirname(__file__))
from hx import *
from sitelib import page, write, MODULES, ROOT

def count_quiz_per_module():
    """Dem THAT so cau quiz bang cach doc truc tiep data da nhung trong vi/<slug>/bank.html cua
    tung module (giong cach gen_bank_all.py doc) - tranh hardcode de khong bi lech lan nua."""
    counts={}
    for mid,slug,title in MODULES:
        path=os.path.join(ROOT,'vi',slug,'bank.html')
        txt=open(path,encoding='utf-8').read()
        m=re.search(r'id="bank-data"[^>]*>(.*?)</script>',txt,re.S)
        counts[mid]=len(json.loads(m.group(1))['items'])
    return counts

QUIZ_COUNT=count_quiz_per_module()
QUIZ_TOTAL=sum(QUIZ_COUNT.values())

STATUS={
 'm1':('HOÀN CHỈNH (phần lõi)',f'14 slide, {QUIZ_COUNT["m1"]} câu quiz, bám full-text paper #1 + nền tảng khí hậu + cầu nối iVCEES (20CRv3→WRF 200 năm) + tiền lệ LSTM+chỉ số khí hậu VN'),
 'm2':('HOÀN CHỈNH (phần lõi)',f'13 slide, {QUIZ_COUNT["m2"]} câu quiz, bám full-text paper QRC + lịch sử Reservoir Computing'),
 'm3':('HOÀN CHỈNH (phần lõi)',f'10 slide + 1 sơ đồ lineage SVG, {QUIZ_COUNT["m3"]} câu quiz, lịch sử RC + ví dụ thật (luận văn RNN/LSTM/GRU/TCN) + Nhánh B ConvLSTM/TrajGRU'),
 'm4':('HOÀN CHỈNH (phần lõi)',f'5 slide + 1 sơ đồ lineage SVG, {QUIZ_COUNT["m4"]} câu quiz, bám full-text paper Drifting + lịch sử generative model'),
 'm5':('HOÀN CHỈNH (phần lõi)',f'11 slide, {QUIZ_COUNT["m5"]} câu quiz, 2 thiết kế mở rộng (QRC + Drifting) + case-study WBGT thật + baseline DL + Đánh giá mô hình khí hậu dùng chung (loss/POD/FAR/CSI/HSS/KGE)'),
 'm6':('HOÀN CHỈNH (phần lõi)',f'4 phần, {QUIZ_COUNT["m6"]} câu quiz, bám bảng Q1/Q2 + 5 textbook + dataset CMIP6-VN (nay là bài Q1 đầy đủ) + khung R1-R7'),
 'm7':('HOÀN CHỈNH',f'9 phần (8 thế hệ + bảng minh bạch), {QUIZ_COUNT["m7"]} câu quiz, mỗi thế hệ có nguyên lý/giới hạn + notebook minh hoạ chạy thật + bài báo đại diện (DOI verify)'),
}
cards=''
for mid,slug,title in MODULES:
    st,desc=STATUS[mid]
    cards+=f'<a class="mod-card" href="vi/{slug}/index.html"><div class="num">{mid.upper()}</div><h3>{esc(title)}</h3><p>{esc(desc)}</p><p class="tag" data-mod-tag="{mid}">{esc(st)}</p></a>'

tool_cards=''.join(f'<a class="mod-card" href="{slug}/index.html"><div class="num">{icon}</div><h3>{esc(title)}</h3><p>{esc(desc)}</p></a>' for slug,title,icon,desc in [
 ('bank','Ngân hàng câu hỏi tổng hợp',f'📝',f'{QUIZ_TOTAL} câu cả 7 module, lọc theo module/nguồn/mức độ/chủ đề, không mất câu nào khi gom'),
 ('lab','Lab mô phỏng tương tác','🧪','5 mô phỏng chạy thật trong trình duyệt trên dữ liệu OISST thật: hồi quy SST, ESN/QRC-lite, Quantile Mapping, toy Drifting field, POD/FAR/CSI/HSS/KGE'),
 ('exam','Luyện đề có đồng hồ','⏱️','1 đề tổng hợp 42 câu/60 phút (6 câu/module), chấm điểm + giải thích từng câu khi nộp bài'),
 ('sources','Nguồn & Errata','📚','Toàn bộ nguồn đã dùng + trạng thái verify + nhật ký tự sửa lỗi'),
])

stat_tiles=''.join(f'<div class="stat-tile"><div class="v">{v}</div><div class="l">{l}</div></div>' for v,l in [
 ('7','module'),(str(QUIZ_TOTAL),'câu quiz'),('10','hình gốc đã cắt'),('5','mô phỏng Lab'),('42','câu luyện đề'),('13+','bài Q1/Q2 literature review'),
])

body=f'''<div class="usth-banner"><img src="assets/logos/usth_logo.png"><div><div class="t">QRC-Diff-Climate-Modelling</div><div class="s">Quantum Reservoir Computing &amp; Drifting Generative Model — mở rộng nghiên cứu khí hậu USTH Phenikaa</div></div></div>
<div class="stat-row">{stat_tiles}</div>

<div id="progressPanel" class="callout info" style="display:none"><b class="t">📊 Tiến độ của bạn (lưu trong trình duyệt này)</b><div id="progressBody"></div></div>

<h2>7 module học (theo dòng lịch sử kiến thức)</h2>
<p class="lead">Nền tảng khí hậu (M1) → QRC + lịch sử Reservoir Computing (M2-M3) → Generative model + Drifting (M4) → ứng dụng mở rộng 2 bài báo chính (M5) → literature review + textbook (M6) → 8 thế hệ mô hình thời tiết/khí hậu (M7).</p>
<div class="grid">{cards}</div>

<h2>Công cụ luyện tập</h2>
<div class="grid">{tool_cards}</div>

<h2>Cách luyện tập với site này</h2>
{table(['Bước','Việc cần làm'],[
 ['1. Học theo thứ tự M1→M7','Mỗi module: đọc slide-deck (có thể bật Toàn màn hình), làm 10 câu tự kiểm tra nhanh ngay trong trang'],
 ['2. Luyện sâu từng chủ đề','Mở "Ngân hàng câu hỏi tổng hợp", lọc theo module/mức độ, làm lại các câu đã sai'],
 ['3. Thực hành công thức','Qua trang "Lab mô phỏng" — chỉnh tham số thật, xem kết quả thay đổi theo công thức đã học'],
 ['4. Tự kiểm tra có giới hạn giờ','Làm đề ở "Luyện đề" (42 câu/60 phút, rút đều 6 câu/module) để mô phỏng áp lực thi thật'],
 ['5. Tra cứu nguồn gốc','Xem "Nguồn & Errata" khi cần trích dẫn chính xác hoặc muốn đọc bản gốc đầy đủ'],
])}

<h2>Trạng thái dự án (trung thực, không che giấu phần chưa xong)</h2>
<p>Cả 7 module có nội dung THẬT bám nguồn (paper full-text, thiết kế mở rộng, literature review, textbook/giáo trình, luận văn, abstract hội nghị). <b>Số câu quiz/module ({min(QUIZ_COUNT.values())}-{max(QUIZ_COUNT.values())} câu, tổng {QUIZ_TOTAL} câu) vẫn chưa đạt mốc ~150/module ban đầu</b> — ưu tiên câu có nguồn thật, không nhồi filler. Quiz-bias (correct-longest-ratio) đã hiệu chỉnh về khoảng 0-0.33 cho M1-M6 (mục tiêu ~0.25, ngẫu nhiên 1/4) bằng thuật toán đệm độ dài có kiểm soát; M7 ở 0.59 (chưa áp dụng thuật toán mới). 4 trang công cụ (Ngân hàng, Lab, Luyện đề, Nguồn) đã verify chạy được bằng Chrome headless thật nhưng CHƯA được người dùng thật sử dụng thử.</p>
<script>(function(){{try{{
  var raw=localStorage.getItem('bank:all');
  if(!raw)return;
  var d=JSON.parse(raw), ans=d.ans||{{}};
  var byMod={{}};
  Object.keys(ans).forEach(function(id){{var m=id.split('-')[0];byMod[m]=byMod[m]||{{done:0}};byMod[m].done++}});
  var totalDone=Object.keys(ans).length;
  if(!totalDone)return;
  var rows='';
  document.querySelectorAll('[data-mod-tag]').forEach(function(t){{
    var m=t.getAttribute('data-mod-tag'); var n=(byMod[m]||{{done:0}}).done;
    if(n>0) rows+='<div>'+m.toUpperCase()+': đã làm '+n+' câu</div>';
  }});
  document.getElementById('progressBody').innerHTML='Tổng: đã làm '+totalDone+' câu trong Ngân hàng câu hỏi tổng hợp.<br>'+rows;
  document.getElementById('progressPanel').style.display='block';
}}catch(e){{}}}})();</script>
'''
write('index.html',page('Trang chủ',body,0,desc='Hệ thống tự học QRC-Diff-Climate-Modelling, USTH Phenikaa',scripts=['theme.js']))
print('Index cập nhật — thêm stat tiles, progress panel, 4 trang công cụ mới.')
