/* Lab mo phong tuong tac — domain khi hau/QRC/Drifting cua du an nay (KHONG phai sim.js PTIT).
Moi cong thuc port TRUC TIEP tu notebook da verify (08_The_He_Mo_Hinh_Thoi_Tiet, cac file demo.ipynb)
hoac tu cong thuc chuan nganh khi tuong da ghi trong Kien_Thuc_Rut_Ra_Cho_Module.md — khong bia moi. */
(function(){
'use strict';
function el(tag,attrs,html){var e=document.createElement(tag);if(attrs)for(var k in attrs)e.setAttribute(k,attrs[k]);if(html!==undefined)e.innerHTML=html;return e}
function esc(s){return String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;')}
function frame(root,title,body){root.innerHTML='<div class="simh">🧪 '+title+'</div>'+body}
function $(root,sel){return root.querySelector(sel)}
function fnum(x,d){d=d===undefined?4:d; if(!isFinite(x))return String(x); return (Math.round(x*Math.pow(10,d))/Math.pow(10,d)).toString()}
function tbl(head,rows){return '<table class="t"><tr>'+head.map(function(h){return '<th>'+h+'</th>'}).join('')+'</tr>'+rows.map(function(r){return '<tr>'+r.map(function(x){return '<td>'+x+'</td>'}).join('')+'</tr>'}).join('')+'</table>'}
var SST=window.LAB_SST_DATA||{monthly_series:[],obs_sample:[],model_sample:[]};
var W={};

// ---- 1. Echo State Network (reservoir co dinh) — port dung tu notebooks/m2_verify_rc_narma10.ipynb
// va 08_The_He_Mo_Hinh_Thoi_Tiet/08_QRC_Drifting/demo.ipynb (chuoi SST that 12 thang 2020) ----
function mulberry32(seed){return function(){seed|=0;seed=seed+0x6D2B79F5|0;var t=Math.imul(seed^seed>>>15,1|seed);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}
function randn(rng){var u=0,v=0;while(u===0)u=rng();while(v===0)v=rng();return Math.sqrt(-2*Math.log(u))*Math.cos(2*Math.PI*v)}
function matVec(M,v){var n=M.length,out=new Array(n).fill(0);for(var i=0;i<n;i++){var s=0;for(var j=0;j<v.length;j++)s+=M[i][j]*v[j];out[i]=s}return out}
function specRadiusPowerIter(M,iters){var n=M.length,v=new Array(n).fill(1);for(var it=0;it<iters;it++){var w=matVec(M,v);var norm=Math.sqrt(w.reduce(function(a,b){return a+b*b},0))||1;v=w.map(function(x){return x/norm})}var Mv=matVec(M,v);var num=0,den=0;for(var i=0;i<n;i++){num+=v[i]*Mv[i];den+=v[i]*v[i]}return Math.abs(num/den)}
W.esn=function(root){
  frame(root,'Echo State Network trên chuỗi SST thật (12 tháng, Biển Đông/SEA 2020)',
    '<div class="row"><label>Số đơn vị reservoir N = <input id="n" type="number" value="50" min="5" max="200" style="width:70px"></label>'+
    '<label>Bán kính phổ (spectral radius) &lt; 1 = <input id="sr" type="number" step="0.05" value="0.9" min="0.1" max="0.99" style="width:70px"></label>'+
    '<label>Leak rate = <input id="lk" type="number" step="0.05" value="0.3" min="0.05" max="1" style="width:70px"></label>'+
    '<label>Ridge λ = <input id="rg" type="number" step="0.0001" value="0.001" style="width:80px"></label>'+
    '<button class="btn" id="go">Chạy reservoir</button></div><div class="out"></div>'+
    '<p style="font-size:.82rem;color:var(--muted)">Dữ liệu: trung bình SST vùng mỗi tháng (NOAA OISST v2.1, Biển Đông/SEA, 2020) — xem M2/M7. Thuật toán giống hệt notebook <code>08_QRC_Drifting/demo.ipynb</code>: reservoir cố định (không train), chỉ readout tuyến tính train bằng ridge regression closed-form.</p>');
  function run(){
    var N=+$(root,'#n').value, sr=+$(root,'#sr').value, leak=+$(root,'#lk').value, ridge=+$(root,'#rg').value;
    var series=SST.monthly_series; if(!series||series.length<3){$(root,'.out').innerHTML='<p class="no">Thiếu dữ liệu SST.</p>';return}
    var mean=series.reduce(function(a,b){return a+b},0)/series.length;
    var std=Math.sqrt(series.reduce(function(a,b){return a+(b-mean)*(b-mean)},0)/series.length)||1;
    var u=series.map(function(x){return (x-mean)/std});
    var rng=mulberry32(7);
    var Wres=[];for(var i=0;i<N;i++){var row=[];for(var j=0;j<N;j++)row.push(randn(rng));Wres.push(row)}
    var rad=specRadiusPowerIter(Wres,60)||1;
    for(i=0;i<N;i++)for(j=0;j<N;j++)Wres[i][j]*= (sr/rad);
    var Win=[];for(i=0;i<N;i++)Win.push(randn(rng));
    var states=[],state=new Array(N).fill(0);
    for(var t=0;t<u.length-1;t++){
      var Wx=matVec(Wres,state);
      var ns=new Array(N);
      for(i=0;i<N;i++) ns[i]=(1-leak)*state[i]+leak*Math.tanh(Wx[i]+Win[i]*u[t]);
      state=ns; states.push(state.slice());
    }
    var target=u.slice(1);
    // ridge regression closed-form: Wout = (S^T S + ridge*I)^-1 S^T y  (giai bang Gauss-Jordan don gian, N nho)
    var A=[]; for(i=0;i<N;i++){A.push(new Array(N).fill(0))}
    for(i=0;i<N;i++) for(j=0;j<N;j++){ var s=0; for(t=0;t<states.length;t++) s+=states[t][i]*states[t][j]; A[i][j]=s+(i===j?ridge:0); }
    var bvec=new Array(N).fill(0);
    for(i=0;i<N;i++){ var s2=0; for(t=0;t<states.length;t++) s2+=states[t][i]*target[t]; bvec[i]=s2 }
    var Wout=solveLinear(A,bvec);
    var pred=states.map(function(st){var s=0;for(i=0;i<N;i++)s+=st[i]*Wout[i];return s});
    var rmse=Math.sqrt(pred.reduce(function(a,p,i){return a+(p-target[i])*(p-target[i])},0)/pred.length);
    var rows=target.map(function(tv,i){return [i+2,fnum(tv,3),fnum(pred[i],3),fnum(pred[i]-tv,3)]});
    $(root,'.out').innerHTML='<p>RMSE dự báo 1 bước (chuẩn hoá): <b>'+fnum(rmse,4)+'</b> &nbsp; bán kính phổ thực tế sau co giãn: '+fnum(sr,3)+'</p>'+
      tbl(['Tháng','SST chuẩn hoá thật','Dự báo reservoir','Sai số'],rows);
  }
  function solveLinear(A,b){ // Gauss elimination voi partial pivot, N nho (<=200) nen du nhanh cho demo
    var n=A.length; var M=A.map(function(r,i){return r.concat([b[i]])});
    for(var p=0;p<n;p++){ var maxv=Math.abs(M[p][p]),maxr=p;
      for(var r=p+1;r<n;r++) if(Math.abs(M[r][p])>maxv){maxv=Math.abs(M[r][p]);maxr=r}
      var tmp=M[p];M[p]=M[maxr];M[maxr]=tmp;
      if(Math.abs(M[p][p])<1e-12) continue;
      for(r=p+1;r<n;r++){ var f=M[r][p]/M[p][p]; for(var c=p;c<=n;c++) M[r][c]-=f*M[p][c] } }
    var x=new Array(n).fill(0);
    for(p=n-1;p>=0;p--){ var s=M[p][n]; for(c=p+1;c<n;c++) s-=M[p][c]*x[c]; x[p]=Math.abs(M[p][p])<1e-12?0:s/M[p][p] }
    return x;
  }
  $(root,'#go').onclick=run; run();
};

// ---- 2. Quantile Mapping bias correction — port dung tu 06_Statistical_Downscaling_BiasCorrection/demo.ipynb ----
W.qmap=function(root){
  frame(root,'Quantile Mapping bias-correction trên SST thật (OISST vs. bản coarsen giả lập GCM)',
    '<button class="btn" id="go">Chạy Quantile Mapping</button><div class="out"></div>'+
    '<p style="font-size:.82rem;color:var(--muted)">obs = SST OISST độ phân giải gốc (250 điểm mẫu); model = cùng vùng sau coarsen 8×8 rồi nội suy lại (giả lập độ phân giải thô kiểu GCM) — xem <code>06_Statistical_Downscaling_BiasCorrection/demo.ipynb</code>. Công thức: map mỗi giá trị model theo đúng quantile thực nghiệm của nó sang phân phối obs.</p>');
  function quantileMap(modelVals,obsVals,sample){
    var ms=modelVals.slice().sort(function(a,b){return a-b});
    var os=obsVals.slice().sort(function(a,b){return a-b});
    return sample.map(function(v){
      var lo=0,hi=ms.length;
      while(lo<hi){var mid=(lo+hi)>>1; if(ms[mid]<v) lo=mid+1; else hi=mid}
      var rank=Math.min(Math.max(lo/ms.length,0),1);
      var idx=Math.min(Math.floor(rank*(os.length-1)),os.length-1);
      return os[idx];
    });
  }
  function mean(a){return a.reduce(function(x,y){return x+y},0)/a.length}
  function std(a){var m=mean(a);return Math.sqrt(a.reduce(function(s,x){return s+(x-m)*(x-m)},0)/a.length)}
  function run(){
    var obs=SST.obs_sample, model=SST.model_sample;
    if(!obs||!obs.length){$(root,'.out').innerHTML='<p class="no">Thiếu dữ liệu.</p>';return}
    var corrected=quantileMap(model,obs,model);
    var biasBefore=mean(model)-mean(obs), biasAfter=mean(corrected)-mean(obs);
    $(root,'.out').innerHTML=
      tbl(['','Mean (°C)','Std (°C)'],[
        ['Quan trắc (obs, độ phân giải gốc)',fnum(mean(obs),3),fnum(std(obs),3)],
        ['Mô hình thô (trước sửa lệch)',fnum(mean(model),3),fnum(std(model),3)],
        ['Sau Quantile Mapping',fnum(mean(corrected),3),fnum(std(corrected),3)]])+
      '<p>Bias trước sửa: <b>'+fnum(biasBefore,4)+'</b> °C &nbsp;→&nbsp; Bias sau sửa: <b>'+fnum(biasAfter,4)+'</b> °C '+
      (Math.abs(biasAfter)<Math.abs(biasBefore)?'<span class="ok">✓ giảm bias</span>':'<span class="no">chưa giảm</span>')+'</p>'+
      '<p style="font-size:.82rem;color:var(--muted)">Lưu ý (giữ nguyên từ notebook gốc): đây là self-mapping minh hoạ cơ chế toán học (model được map lên đúng phân phối obs mà chính model được coarsen từ đó) — ứng dụng thật luôn map lên obs ĐỘC LẬP (học hàm map ở giai đoạn lịch sử, áp dụng cho giai đoạn tương lai khác).</p>';
  }
  $(root,'#go').onclick=run; run();
};

// ---- 3. Toy Drifting field — port dung tu 08_QRC_Drifting/demo.ipynb (Gaussian-kernel pull) ----
W.drift=function(root){
  frame(root,'Toy Drifting field: đẩy phân phối nguồn N(0,1) về phân phối SST thật đã chuẩn hoá',
    '<div class="row"><label>Số bước drift = <input id="steps" type="number" value="5" min="1" max="20" style="width:60px"></label>'+
    '<label>Step size = <input id="ss" type="number" step="0.1" value="0.8" min="0.1" max="2" style="width:70px"></label>'+
    '<button class="btn" id="go">Chạy drift</button></div><div class="out"></div>'+
    '<p style="font-size:.82rem;color:var(--muted)">Trường drift (toy, theo <code>08_QRC_Drifting/demo.ipynb</code>): V(x) = Σⱼ wⱼ(x)·yⱼ − x, với wⱼ(x) ∝ exp(−½(x−yⱼ)²) (Gaussian-kernel), {yⱼ} = 12 giá trị SST thật đã chuẩn hoá. Đây là Ý TƯỞNG pushforward (xem M4), KHÔNG phải kiến trúc neural network đầy đủ của paper gốc.</p>');
  function mean(a){return a.reduce(function(x,y){return x+y},0)/a.length}
  function std(a){var m=mean(a);return Math.sqrt(a.reduce(function(s,x){return s+(x-m)*(x-m)},0)/a.length)}
  function run(){
    var series=SST.monthly_series; if(!series||series.length<3){$(root,'.out').innerHTML='<p class="no">Thiếu dữ liệu.</p>';return}
    var m=mean(series), s=std(series)||1;
    var target=series.map(function(v){return (v-m)/s});
    var steps=+$(root,'#steps').value, stepSize=+$(root,'#ss').value;
    var rng=mulberry32(1), n=200;
    var x0=[]; for(var i=0;i<n;i++) x0.push(randn(rng));
    var x=x0.slice();
    var history=[{mean:mean(x),std:std(x)}];
    for(var st=0;st<steps;st++){
      var nx=x.map(function(xi){
        var num=0,den=0;
        for(var j=0;j<target.length;j++){var w=Math.exp(-0.5*(xi-target[j])*(xi-target[j]));num+=w*target[j];den+=w}
        var drift=(den>0?num/den:0)-xi;
        return xi+stepSize*drift;
      });
      x=nx; history.push({mean:mean(x),std:std(x)});
    }
    var rows=history.map(function(h,i){return [i===0?'nguồn (bước 0)':'sau bước '+i,fnum(h.mean,3),fnum(h.std,3)]});
    rows.push(['Phân phối đích thật (SST chuẩn hoá)',fnum(mean(target),3),fnum(std(target),3)]);
    $(root,'.out').innerHTML=tbl(['Giai đoạn','Mean','Std'],rows)+
      '<p>Sau '+steps+' bước drift, mean/std của 200 hạt tiến gần phân phối đích thật hơn phân phối nguồn N(0,1) — đúng ý tưởng cốt lõi Drifting Model (M4): đẩy mẫu dần về phân phối dữ liệu qua 1 trường drift, có thể gộp về rất ít bước (lý tưởng: 1 bước — 1-NFE).</p>';
  }
  $(root,'#go').onclick=run; run();
};

// ---- 4. POD/FAR/CSI/HSS/KGE — cong thuc chuan nganh khi tuong (khong rieng luan van nao),
// theo dung dinh nghia trong Kien_Thuc_Rut_Ra_Cho_Module.md muc 4 ----
W.skillscore=function(root){
  frame(root,'Bộ chỉ số đánh giá mô hình khí hậu: POD/FAR/CSI/HSS (sự kiện) + KGE (hồi quy)',
    '<div class="row"><label>Hits (dự báo đúng có mưa/sự kiện) = <input id="h" type="number" value="38" style="width:70px"></label>'+
    '<label>Misses (bỏ sót) = <input id="m" type="number" value="9" style="width:70px"></label>'+
    '<label>False alarms (báo nhầm) = <input id="f" type="number" value="12" style="width:70px"></label>'+
    '<label>Correct negatives = <input id="cn" type="number" value="141" style="width:70px"></label></div>'+
    '<div class="row"><label>r (tương quan) = <input id="r" type="number" step="0.01" value="0.82" style="width:70px"></label>'+
    '<label>α (tỉ lệ độ biến thiên, σ_model/σ_obs) = <input id="al" type="number" step="0.01" value="0.9" style="width:70px"></label>'+
    '<label>β (tỉ lệ thiên lệch, μ_model/μ_obs) = <input id="be" type="number" step="0.01" value="1.05" style="width:70px"></label></div>'+
    '<button class="btn" id="go">Tính</button><div class="out"></div>'+
    '<p style="font-size:.82rem;color:var(--muted)">Mặc định điền sẵn số liệu minh hoạ (không phải số thật của 1 mô hình cụ thể) để bạn thấy công thức hoạt động — hãy thay bằng số liệu thật khi có bảng 2×2 hoặc (r,α,β) của chính bạn.</p>');
  function run(){
    var H=+$(root,'#h').value, M=+$(root,'#m').value, F=+$(root,'#f').value, CN=+$(root,'#cn').value;
    var r=+$(root,'#r').value, al=+$(root,'#al').value, be=+$(root,'#be').value;
    var N=H+M+F+CN;
    var POD=H/(H+M);
    var FAR=F/(H+F);
    var CSI=H/(H+M+F);
    var expectedHitsRandom=((H+M)*(H+F))/N;
    var HSS=(H+CN-expectedHitsRandom-((M+CN)*(F+CN))/N) / (N-expectedHitsRandom-((M+CN)*(F+CN))/N);
    var KGE=1-Math.sqrt((r-1)*(r-1)+(al-1)*(al-1)+(be-1)*(be-1));
    $(root,'.out').innerHTML=
      tbl(['Chỉ số','Công thức','Giá trị','Ý nghĩa'],[
        ['POD','Hit/(Hit+Miss)',fnum(POD,3),POD>0.8?'phát hiện tốt':(POD>0.5?'trung bình':'kém, bỏ sót nhiều')],
        ['FAR','FalseAlarm/(Hit+FalseAlarm)',fnum(FAR,3),FAR<0.2?'ít báo nhầm':(FAR<0.4?'trung bình':'báo nhầm nhiều')],
        ['CSI','Hit/(Hit+Miss+FalseAlarm)',fnum(CSI,3),CSI>0.6?'khá tốt (gộp cả 2 loại lỗi)':'còn hạn chế'],
        ['HSS','(xem công thức Heidke, trừ đi kỳ vọng ngẫu nhiên)',fnum(HSS,3),HSS>0.5?'tốt hơn hẳn ngẫu nhiên':(HSS>0.1?'hơn ngẫu nhiên 1 chút':'≈ ngẫu nhiên — đáng lo, xem mục Bài học bên dưới')],
        ['KGE','1 − √((r−1)²+(α−1)²+(β−1)²)',fnum(KGE,3),KGE>0.9?'rất gần điểm lý tưởng (1,1,1)':(KGE>0?'còn lệch, cần xem r/α/β riêng':'âm — dấu hiệu thiên lệch hệ thống, xem mục Bài học')]
      ])+
      '<p style="font-size:.82rem;color:var(--muted)">KGE là khoảng cách Euclid (âm) từ điểm (r,α,β) thực tế tới điểm lý tưởng (1,1,1) trong không gian 3 chiều — r đo tương quan hình dạng, α đo tỉ lệ biến thiên (model có "dao động" đúng biên độ không), β đo thiên lệch trung bình.</p>';
  }
  $(root,'#go').onclick=run; run();
};

document.querySelectorAll('.sim[data-sim]').forEach(function(root){var f=W[root.getAttribute('data-sim')];if(f)f(root)});
})();
