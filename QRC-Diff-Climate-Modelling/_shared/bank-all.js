/* Ngân hàng câu hỏi TỔNG HỢP toàn bộ module: lọc theo module/mức/chủ đề/nguồn, phân trang, chấm ngay +
   giải thích, làm lại từng câu/toàn bộ, xáo trộn, lưu tiến độ. Bản mở rộng của bank.js (per-module)
   thêm bộ lọc Module — KHÔNG sửa bank.js gốc vì 7 trang bank.html (1 trang mỗi module) đang dùng nguyên bản đó. */
(function(){
var root=document.getElementById('bank');if(!root)return;
var D=JSON.parse(document.getElementById('bank-data').textContent);
var KEY='bank:all';
var moduleCodes=[];D.items.forEach(function(i){if(moduleCodes.indexOf(i.module)<0)moduleCodes.push(i.module)});
var state={ans:{},ess:{},level:'all',topic:'all',origin:'all',module:'all',tab:'mcq',page:0,onlyWrong:false,order:D.items.map(function(_,i){return i}),size:15};
try{var s=JSON.parse(localStorage.getItem(KEY)||'null');if(s){state.ans=s.ans||{};state.ess=s.ess||{}}}catch(e){}
function save(){try{localStorage.setItem(KEY,JSON.stringify({ans:state.ans,ess:state.ess}))}catch(e){}}
var topics=[];D.items.forEach(function(i){if(topics.indexOf(i.topic)<0)topics.push(i.topic)});
function el(t,c,txt){var e=document.createElement(t);if(c)e.className=c;if(txt!==undefined)e.textContent=txt;return e}
function stats(list){var n=list.length,a=0,c=0;list.forEach(function(it){var v=state.ans[it.id];if(v!==undefined){a++;if(v===it.correct)c++}});return {n:n,a:a,c:c}}
function byModule(it){return state.module==='all'||it.module===state.module}
function filtered(){return state.order.map(function(i){return D.items[i]}).filter(function(it){
  if(!byModule(it))return false;
  if(state.origin!=='all'&&it.origin!==state.origin)return false;if(state.level!=='all'&&String(it.level)!==state.level)return false;if(state.topic!=='all'&&it.topic!==state.topic)return false;
  if(state.onlyWrong){var v=state.ans[it.id];return v!==undefined&&v!==it.correct}return true})}
function render(){
  root.innerHTML='';var st=stats(D.items.filter(byModule));
  var top=el('div','sim');top.innerHTML='<div class="simh">Bảng điều khiển — Ngân hàng câu hỏi tổng hợp '+D.items.length+' câu / 7 module</div>';
  var row=el('div','row');
  function sel(lbl,opts,val,cb){var l=el('label');l.appendChild(document.createTextNode(lbl+' '));var s=el('select');opts.forEach(function(o){var op=el('option',null,o[1]);op.value=o[0];if(o[0]===val)op.selected=true;s.appendChild(op)});s.onchange=function(){cb(s.value)};l.appendChild(s);row.appendChild(l)}
  sel('Module:',[['all','Tất cả ('+D.items.length+')']].concat(moduleCodes.map(function(m){return [m,(D.moduleTitles[m]||m.toUpperCase())+' ('+D.items.filter(function(i){return i.module===m}).length+')']})),state.module,function(v){state.module=v;state.topic='all';state.page=0;render()});
  sel('Nguồn:',[['all','Tất cả'],['goc','Câu gốc từ tài liệu'],['bo_sung','Bổ sung']],state.origin,function(v){state.origin=v;state.page=0;render()});
  sel('Mức độ:',[['all','Tất cả'],['1','Cơ bản (1)'],['2','Vừa (2)'],['3','Khó (3)']],state.level,function(v){state.level=v;state.page=0;render()});
  var topicsInScope=[];D.items.filter(byModule).forEach(function(i){if(topicsInScope.indexOf(i.topic)<0)topicsInScope.push(i.topic)});
  sel('Chủ đề:',[['all','Tất cả']].concat(topicsInScope.map(function(t){return [t,t]})),state.topic,function(v){state.topic=v;state.page=0;render()});
  var lw=el('label');var cb=el('input');cb.type='checkbox';cb.checked=state.onlyWrong;cb.onchange=function(){state.onlyWrong=cb.checked;state.page=0;render()};lw.appendChild(cb);lw.appendChild(document.createTextNode(' chỉ câu đã làm sai'));row.appendChild(lw);
  top.appendChild(row);
  var row2=el('div','row');
  var b1=el('button','btn alt','🔀 Xáo trộn thứ tự');b1.onclick=function(){var o=state.order.slice();for(var i=o.length-1;i>0;i--){var j=Math.floor(Math.random()*(i+1));var t=o[i];o[i]=o[j];o[j]=t}state.order=o;state.page=0;render()};
  var b2=el('button','btn','↺ Làm lại toàn bộ (xóa kết quả)');b2.onclick=function(){if(confirm('Xóa toàn bộ kết quả của ngân hàng tổng hợp và làm lại từ đầu?')){state.ans={};state.ess={};save();state.page=0;render()}};
  var b3=el('button','btn alt','⟲ Về thứ tự gốc');b3.onclick=function(){state.order=D.items.map(function(_,i){return i});state.page=0;render()};
  row2.appendChild(b1);row2.appendChild(b3);row2.appendChild(b2);top.appendChild(row2);
  var p=el('div','quiz-score');p.id='statline';p.textContent='Tiến độ (trong phạm vi lọc): đã làm '+st.a+'/'+st.n+' câu · đúng '+st.c+' · sai '+(st.a-st.c)+(st.a?' · tỉ lệ đúng '+Math.round(100*st.c/st.a)+'%':'');top.appendChild(p);
  root.appendChild(top);
  var list=filtered(),pages=Math.max(1,Math.ceil(list.length/state.size));if(state.page>=pages)state.page=pages-1;
  root.appendChild(el('p','lead','Hiển thị '+list.length+' câu — trang '+(state.page+1)+'/'+pages));
  list.slice(state.page*state.size,(state.page+1)*state.size).forEach(function(it){
    var box=el('div','qitem');box.id=it.id;
    var head=el('div');head.innerHTML='<span class="tag">'+(D.moduleTitles[it.module]||it.module)+'</span><span class="tag">'+it.id+'</span><span class="tag">'+it.topic+'</span><span class="tag'+(it.level===3?' exam':'')+'">mức '+it.level+'</span>';box.appendChild(head);
    var sr=el('div',null,(it.origin==='goc'?'📎 Câu gốc · ':'➕ ')+(it.src||''));sr.style.fontSize='.78rem';sr.style.color='var(--muted)';box.appendChild(sr);
    var t=el('div','qtxt');t.textContent=it.q;t.style.marginTop='6px';t.style.fontWeight='600';box.appendChild(t);
    var ex=el('div','explain');var chosen=state.ans[it.id];
    function showResult(c){
      var opts=box.querySelectorAll('.opt');[].forEach.call(opts,function(o){o.dataset.done='1'});
      opts[c].classList.add(c===it.correct?'correct':'wrong');if(c!==it.correct)opts[it.correct].classList.add('correct');
      ex.innerHTML='';var h=el('div',null,c===it.correct?'✅ Chính xác!':'❌ Chưa đúng. Đáp án đúng: '+'ABCD'[it.correct]+'.');h.style.fontWeight='800';ex.appendChild(h);ex.appendChild(document.createTextNode(it.explain));ex.classList.add('show')}
    it.opts.forEach(function(o,oi){var b=el('button','opt','ABCD'[oi]+'. '+o);b.type='button';b.onclick=function(){if(b.dataset.done)return;state.ans[it.id]=oi;save();showResult(oi);refreshStats()};box.appendChild(b)});
    box.appendChild(ex);
    var rb=el('button','btn alt','↺ Làm lại câu này');rb.type='button';rb.style.marginTop='6px';rb.onclick=function(){delete state.ans[it.id];save();render()};box.appendChild(rb);
    root.appendChild(box);
    if(chosen!==undefined)showResult(chosen);
  });
  var nav=el('div','row');
  var pv=el('button','btn alt','◀ Trang trước');pv.disabled=state.page===0;pv.onclick=function(){state.page--;render();window.scrollTo(0,0)};
  var nx=el('button','btn alt','Trang sau ▶');nx.disabled=state.page>=pages-1;nx.onclick=function(){state.page++;render();window.scrollTo(0,0)};
  nav.appendChild(pv);nav.appendChild(nx);root.appendChild(nav);
}
function refreshStats(){var p=document.getElementById('statline');if(!p)return;var st=stats(D.items.filter(byModule));p.textContent='Tiến độ (trong phạm vi lọc): đã làm '+st.a+'/'+st.n+' câu · đúng '+st.c+' · sai '+(st.a-st.c)+(st.a?' · tỉ lệ đúng '+Math.round(100*st.c/st.a)+'%':'')}
render();
})();
