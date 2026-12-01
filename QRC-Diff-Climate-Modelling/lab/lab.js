(function(){
"use strict";

// ---------- small shared helpers ----------
function mean(a){let s=0,n=0;for(const v of a){if(v!=null&&!Number.isNaN(v)){s+=v;n++}}return n?s/n:NaN}
function std(a){const m=mean(a);let s=0,n=0;for(const v of a){if(v!=null&&!Number.isNaN(v)){s+=(v-m)*(v-m);n++}}return n?Math.sqrt(s/n):NaN}
function linreg(x,y){
  const n=x.length;let sx=0,sy=0,sxy=0,sxx=0;
  for(let i=0;i<n;i++){sx+=x[i];sy+=y[i];sxy+=x[i]*y[i];sxx+=x[i]*x[i]}
  const a=(n*sxy-sx*sy)/(n*sxx-sx*sx);
  const b=(sy-a*sx)/n;
  return {a,b};
}
function mulberry32(seed){return function(){seed|=0;seed=seed+0x6D2B79F5|0;let t=Math.imul(seed^seed>>>15,1|seed);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}
function gaussianRng(rng){let hasSpare=false,spare=0;return function(){if(hasSpare){hasSpare=false;return spare}let u,v,s;do{u=rng()*2-1;v=rng()*2-1;s=u*u+v*v}while(s>=1||s===0);const mul=Math.sqrt(-2*Math.log(s)/s);spare=v*mul;hasSpare=true;return u*mul}}
function matVec(W,v,n){const out=new Array(n).fill(0);for(let i=0;i<n;i++){let s=0;const row=W[i];for(let j=0;j<n;j++)s+=row[j]*v[j];out[i]=s}return out}
function spectralRadiusEstimate(W,n,iters){
  iters=iters||60;let v=new Array(n).fill(0).map(()=>Math.random()-0.5);
  let norm0=Math.sqrt(v.reduce((s,x)=>s+x*x,0))||1; v=v.map(x=>x/norm0);
  for(let k=0;k<iters;k++){const v2=matVec(W,v,n);const nrm=Math.sqrt(v2.reduce((s,x)=>s+x*x,0))||1;v=v2.map(x=>x/nrm)}
  const v2=matVec(W,v,n);let num=0,den=0;for(let i=0;i<n;i++){num+=v[i]*v2[i];den+=v[i]*v[i]}
  return Math.abs(num/(den||1e-12));
}
function solveLinear(A,b,n){ // Gaussian elimination, partial pivot. A is n x n (array of arrays), mutated copies used.
  const M=A.map(r=>r.slice()); const y=b.slice();
  for(let col=0;col<n;col++){
    let piv=col; for(let r=col+1;r<n;r++){if(Math.abs(M[r][col])>Math.abs(M[piv][col]))piv=r}
    if(piv!==col){const t=M[piv];M[piv]=M[col];M[col]=t;const ty=y[piv];y[piv]=y[col];y[col]=ty}
    const d=M[col][col]||1e-12;
    for(let r=col+1;r<n;r++){const f=M[r][col]/d; if(f===0)continue; for(let c=col;c<n;c++)M[r][c]-=f*M[col][c]; y[r]-=f*y[col]}
  }
  const x=new Array(n).fill(0);
  for(let r=n-1;r>=0;r--){let s=y[r];for(let c=r+1;c<n;c++)s-=M[r][c]*x[c];x[r]=s/(M[r][r]||1e-12)}
  return x;
}
function fmt(v,d){d=d==null?3:d;return Number.isFinite(v)?v.toFixed(d):"—"}

function clearCanvas(cv){const ctx=cv.getContext('2d');ctx.clearRect(0,0,cv.width,cv.height);return ctx}
function cssVar(name){return getComputedStyle(document.documentElement).getPropertyValue(name).trim()||'#888'}

// ---------- load real data, then build all widgets ----------
fetch('data/oisst_sample.json').then(r=>r.json()).then(DATA=>{
  buildW1(DATA);
  buildW2(DATA);
  buildW3(DATA);
  buildW4(DATA);
  buildW5();
}).catch(err=>{
  document.querySelectorAll('.lab-stats').forEach(el=>el.textContent='Lỗi tải data/oisst_sample.json: '+err);
});

// ============ WIDGET 1 — classical regression ============
function buildW1(DATA){
  const s=DATA.sst_series;
  const x=s.slice(0,-1), y=s.slice(1);
  const {a,b}=linreg(x,y);
  const pred=x.map(v=>a*v+b);
  const rmse=Math.sqrt(mean(x.map((v,i)=>(pred[i]-y[i])**2)));
  const xIn=document.getElementById('w1-x'), xOut=document.getElementById('w1-x-out');
  const cv=document.getElementById('w1-canvas'), stats=document.getElementById('w1-stats');
  function draw(){
    const ctx=clearCanvas(cv);
    const W=cv.width,H=cv.height,pad=38;
    const xmin=Math.min(...x)-0.5,xmax=Math.max(...x)+0.5,ymin=Math.min(...y)-0.5,ymax=Math.max(...y)+0.5;
    const X=v=>pad+(v-xmin)/(xmax-xmin)*(W-2*pad), Y=v=>H-pad-(v-ymin)/(ymax-ymin)*(H-2*pad);
    ctx.strokeStyle=cssVar('--border'); ctx.strokeRect(pad,pad- (H-2*pad),0,0); // noop keep lints quiet
    ctx.beginPath();ctx.moveTo(pad,H-pad);ctx.lineTo(W-pad,H-pad);ctx.moveTo(pad,pad);ctx.lineTo(pad,H-pad);ctx.strokeStyle=cssVar('--muted');ctx.stroke();
    // fit line
    ctx.beginPath();ctx.moveTo(X(xmin),Y(a*xmin+b));ctx.lineTo(X(xmax),Y(a*xmax+b));ctx.strokeStyle=cssVar('--accent2');ctx.lineWidth=2;ctx.stroke();ctx.lineWidth=1;
    // points
    ctx.fillStyle=cssVar('--accent');
    for(let i=0;i<x.length;i++){ctx.beginPath();ctx.arc(X(x[i]),Y(y[i]),4,0,7);ctx.fill()}
    // user point
    const xv=parseFloat(xIn.value), yv=a*xv+b;
    ctx.fillStyle=cssVar('--good');
    ctx.beginPath();ctx.arc(X(xv),Y(yv),6,0,7);ctx.fill();
    ctx.fillStyle=cssVar('--text');ctx.font='11px sans-serif';
    ctx.fillText('SST(t) →',W-pad-50,H-pad+16);
    ctx.save();ctx.translate(12,pad+40);ctx.rotate(-Math.PI/2);ctx.fillText('SST(t+1)',0,0);ctx.restore();
    stats.innerHTML=`a=<b>${fmt(a)}</b>, b=<b>${fmt(b)}</b> · RMSE (in-sample, 11 điểm)=<b>${fmt(rmse)}</b>°C<br>Dự báo: SST(${fmt(xv,1)}°C) → SST(t+1) ≈ <b>${fmt(yv,2)}</b>°C`;
  }
  xIn.addEventListener('input',()=>{xOut.textContent=parseFloat(xIn.value).toFixed(1)+'°C';draw()});
  xOut.textContent=parseFloat(xIn.value).toFixed(1)+'°C';
  draw();
}

// ============ WIDGET 2 — ESN / QRC-lite ============
function buildW2(DATA){
  const s=DATA.sst_series;
  const m=mean(s), sd=std(s);
  const uNorm=s.map(v=>(v-m)/sd);
  const nIn=document.getElementById('w2-n'),nOut=document.getElementById('w2-n-out');
  const srIn=document.getElementById('w2-sr'),srOut=document.getElementById('w2-sr-out');
  const leakIn=document.getElementById('w2-leak'),leakOut=document.getElementById('w2-leak-out');
  const reseedBtn=document.getElementById('w2-reseed');
  const cv=document.getElementById('w2-canvas'), stats=document.getElementById('w2-stats');
  let seed=7;
  function run(){
    const N=parseInt(nIn.value,10), targetSR=parseFloat(srIn.value), leak=parseFloat(leakIn.value);
    const rng=mulberry32(seed), g=gaussianRng(rng);
    const Wres=[];for(let i=0;i<N;i++){const row=new Array(N);for(let j=0;j<N;j++)row[j]=g();Wres.push(row)}
    const sr=spectralRadiusEstimate(Wres,N,60)||1e-6;
    const scale=targetSR/sr;
    for(let i=0;i<N;i++)for(let j=0;j<N;j++)Wres[i][j]*=scale;
    const Win=new Array(N).fill(0).map(()=>g());
    const input=uNorm.slice(0,-1), target=uNorm.slice(1);
    let state=new Array(N).fill(0);
    const states=[];
    for(const u of input){
      const Wx=matVec(Wres,state,N);
      const ns=new Array(N);
      for(let i=0;i<N;i++)ns[i]=(1-leak)*state[i]+leak*Math.tanh(Wx[i]+Win[i]*u);
      state=ns; states.push(state.slice());
    }
    const T=states.length;
    // ridge: (S^T S + ridge I) w = S^T target
    const ridge=1e-3;
    const StS=[];for(let i=0;i<N;i++){const row=new Array(N).fill(0);StS.push(row)}
    for(let t=0;t<T;t++){const st=states[t];for(let i=0;i<N;i++){const sti=st[i];const row=StS[i];for(let j=0;j<N;j++)row[j]+=sti*st[j]}}
    for(let i=0;i<N;i++)StS[i][i]+=ridge;
    const Sty=new Array(N).fill(0);
    for(let t=0;t<T;t++){const st=states[t];for(let i=0;i<N;i++)Sty[i]+=st[i]*target[t]}
    const Wout=solveLinear(StS,Sty,N);
    const pred=states.map(st=>st.reduce((s,v,i)=>s+v*Wout[i],0));
    const rmse=Math.sqrt(mean(pred.map((p,i)=>(p-target[i])**2)));
    draw(target,pred,rmse,sr*scale);
  }
  function draw(target,pred,rmse,actualSR){
    const ctx=clearCanvas(cv);const W=cv.width,H=cv.height,pad=38;
    const all=target.concat(pred);const ymin=Math.min(...all)-0.3,ymax=Math.max(...all)+0.3;
    const X=i=>pad+i/(target.length-1)*(W-2*pad), Y=v=>H-pad-(v-ymin)/(ymax-ymin)*(H-2*pad);
    ctx.strokeStyle=cssVar('--muted');ctx.beginPath();ctx.moveTo(pad,H-pad);ctx.lineTo(W-pad,H-pad);ctx.moveTo(pad,pad);ctx.lineTo(pad,H-pad);ctx.stroke();
    function line(arr,color){ctx.beginPath();arr.forEach((v,i)=>{const x=X(i),y=Y(v);if(i===0)ctx.moveTo(x,y);else ctx.lineTo(x,y)});ctx.strokeStyle=color;ctx.lineWidth=2;ctx.stroke();ctx.lineWidth=1}
    line(target,cssVar('--accent'));
    line(pred,cssVar('--accent2'));
    ctx.font='11px sans-serif';ctx.fillStyle=cssVar('--accent');ctx.fillText('— thực (SST chuẩn hoá)',pad,18);
    ctx.fillStyle=cssVar('--accent2');ctx.fillText('— dự báo reservoir',pad,32);
    stats.innerHTML=`Spectral radius thật sau scale=<b>${fmt(actualSR)}</b> · RMSE dự báo 1 bước (chuẩn hoá)=<b>${fmt(rmse,4)}</b><br>11 cặp huấn luyện (tháng 1→11 dự báo tháng 2→12, dữ liệu SST thật 2020)`;
  }
  [nIn,srIn,leakIn].forEach(el=>el.addEventListener('input',()=>{
    nOut.textContent=nIn.value;srOut.textContent=parseFloat(srIn.value).toFixed(2);leakOut.textContent=parseFloat(leakIn.value).toFixed(2);run();
  }));
  reseedBtn.addEventListener('click',()=>{seed=(seed*2654435761+Date.now())>>>0;run()});
  nOut.textContent=nIn.value;srOut.textContent=parseFloat(srIn.value).toFixed(2);leakOut.textContent=parseFloat(leakIn.value).toFixed(2);
  run();
}

// ============ WIDGET 3 — quantile mapping ============
function buildW3(DATA){
  const latN=DATA.grid_lat_n, lonN=DATA.grid_lon_n, grid=DATA.grid_sst; // grid[lat][lon], null = land
  const rIn=document.getElementById('w3-r'), rOut=document.getElementById('w3-r-out');
  const stats=document.getElementById('w3-stats');
  const cvObs=document.getElementById('w3-obs'), cvModel=document.getElementById('w3-model'), cvCorr=document.getElementById('w3-corrected');

  function boxBlur(radius){
    const out=[];
    for(let i=0;i<latN;i++){
      const row=new Array(lonN).fill(null);
      for(let j=0;j<lonN;j++){
        if(grid[i][j]==null){row[j]=null;continue}
        let s=0,n=0;
        for(let di=-radius;di<=radius;di++){
          const ii=i+di; if(ii<0||ii>=latN)continue;
          for(let dj=-radius;dj<=radius;dj++){
            const jj=j+dj; if(jj<0||jj>=lonN)continue;
            const v=grid[ii][jj]; if(v==null)continue;
            s+=v;n++;
          }
        }
        row[j]=n?s/n:null;
      }
      out.push(row);
    }
    return out;
  }
  function flattenValid(g){const out=[];for(const row of g)for(const v of row)if(v!=null)out.push(v);return out}
  function quantileMap(modelVals,obsVals,sample){
    const ms=modelVals.slice().sort((a,b)=>a-b), os=obsVals.slice().sort((a,b)=>a-b);
    const n=ms.length, m=os.length;
    return sample.map(v=>{
      if(v==null)return null;
      let lo=0,hi=n;while(lo<hi){const mid=(lo+hi)>>1;if(ms[mid]<v)lo=mid+1;else hi=mid}
      const rank=Math.max(0,Math.min(1,lo/n));
      const idx=Math.max(0,Math.min(m-1,Math.floor(rank*(m-1))));
      return os[idx];
    });
  }
  function heatmap(cv,g,lo,hi){
    const ctx=clearCanvas(cv);const W=cv.width,H=cv.height;
    const cw=W/lonN, ch=H/latN;
    for(let i=0;i<latN;i++){
      for(let j=0;j<lonN;j++){
        const v=g[i][j];
        if(v==null){ctx.fillStyle='#cfcac0'}
        else{
          const t=Math.max(0,Math.min(1,(v-lo)/(hi-lo)));
          const r=Math.round(255*(0.1+0.1*t)), gg=Math.round(120+100*t), b=Math.round(170+80*t);
          ctx.fillStyle=`rgb(${Math.round(30+30*t)},${Math.round(90+120*t)},${Math.round(160+80*t)})`;
        }
        ctx.fillRect(j*cw,(latN-1-i)*ch,cw+1,ch+1);
      }
    }
  }
  function run(){
    const radius=parseInt(rIn.value,10);
    const modelGrid=boxBlur(radius);
    const obsFlat=flattenValid(grid), modelFlat=flattenValid(modelGrid);
    const correctedGrid=grid.map((row,i)=>row.map((v,j)=>v==null?null:quantileMap(modelFlat,obsFlat,[modelGrid[i][j]])[0]));
    const correctedFlat=flattenValid(correctedGrid);
    const lo=Math.min(...obsFlat), hi=Math.max(...obsFlat);
    heatmap(cvObs,grid,lo,hi); heatmap(cvModel,modelGrid,lo,hi); heatmap(cvCorr,correctedGrid,lo,hi);
    const biasBefore=mean(modelFlat)-mean(obsFlat), biasAfter=mean(correctedFlat)-mean(obsFlat);
    stats.innerHTML=`Quan trắc: mean=<b>${fmt(mean(obsFlat),2)}</b>°C, std=<b>${fmt(std(obsFlat),2)}</b> · `+
      `Mô hình thô: mean=<b>${fmt(mean(modelFlat),2)}</b>°C, std=<b>${fmt(std(modelFlat),2)}</b><br>`+
      `Bias trước sửa=<b>${fmt(biasBefore,3)}</b>°C → Bias sau Quantile Mapping=<b>${fmt(biasAfter,3)}</b>°C (phải ~0, vì map đúng phân phối chính nó — self-mapping minh hoạ cơ chế, không phải map lên 1 giai đoạn độc lập khác như ứng dụng thật)`;
  }
  rIn.addEventListener('input',()=>{rOut.textContent=rIn.value+' ô lưới';run()});
  rOut.textContent=rIn.value+' ô lưới';
  run();
}

// ============ WIDGET 4 — Drifting toy field ============
function buildW4(DATA){
  const s=DATA.sst_series; const m=mean(s), sd=std(s);
  const target=s.map(v=>(v-m)/sd);
  const nParticles=150;
  const rng=mulberry32(1), g=gaussianRng(rng);
  const x0=new Array(nParticles).fill(0).map(()=>g());
  const jitter=x0.map(()=>Math.random());
  const stepsIn=document.getElementById('w4-steps'),stepsOut=document.getElementById('w4-steps-out');
  const stepIn=document.getElementById('w4-step'),stepOut=document.getElementById('w4-step-out');
  const cv=document.getElementById('w4-canvas'), stats=document.getElementById('w4-stats');
  function driftField(x,targets,stepSize){
    return x.map(xv=>{
      let num=0,den=0;
      for(const t of targets){const w=Math.exp(-0.5*(xv-t)*(xv-t));num+=w*t;den+=w}
      const pull=(den?num/den:xv)-xv;
      return xv+stepSize*pull;
    });
  }
  function run(){
    const nSteps=parseInt(stepsIn.value,10), stepSize=parseFloat(stepIn.value);
    let x=x0.slice();
    for(let k=0;k<nSteps;k++)x=driftField(x,target,stepSize);
    draw(x);
    stats.innerHTML=`Nguồn p_ε: mean=<b>${fmt(mean(x0))}</b>, std=<b>${fmt(std(x0))}</b> → Sau ${nSteps} bước: mean=<b>${fmt(mean(x))}</b>, std=<b>${fmt(std(x))}</b><br>Đích thật (SST chuẩn hoá): mean=<b>${fmt(mean(target))}</b>, std=<b>${fmt(std(target))}</b>`;
  }
  function draw(x){
    const ctx=clearCanvas(cv);const W=cv.width,H=cv.height,pad=30;
    const all=x.concat(target);const xmin=Math.min(...all)-0.3,xmax=Math.max(...all)+0.3;
    const X=v=>pad+(v-xmin)/(xmax-xmin)*(W-2*pad);
    ctx.strokeStyle=cssVar('--muted');ctx.beginPath();ctx.moveTo(pad,H/2+40);ctx.lineTo(W-pad,H/2+40);ctx.stroke();
    ctx.fillStyle=cssVar('--accent');
    target.forEach(t=>{ctx.beginPath();ctx.moveTo(X(t),H/2+30);ctx.lineTo(X(t),H/2+50);ctx.strokeStyle=cssVar('--accent');ctx.lineWidth=2;ctx.stroke();ctx.lineWidth=1});
    ctx.fillStyle=cssVar('--accent2');
    x.forEach((v,i)=>{ctx.beginPath();ctx.arc(X(v),30+jitter[i]*(H-90),3.5,0,7);ctx.fill()});
    ctx.font='11px sans-serif';ctx.fillStyle=cssVar('--text');
    ctx.fillText('● hạt (particles)',pad,16);
    ctx.fillStyle=cssVar('--accent');ctx.fillText('| 12 giá trị SST đích thật',pad,H-6);
  }
  [stepsIn,stepIn].forEach(el=>el.addEventListener('input',()=>{stepsOut.textContent=stepsIn.value;stepOut.textContent=parseFloat(stepIn.value).toFixed(2);run()}));
  stepsOut.textContent=stepsIn.value;stepOut.textContent=parseFloat(stepIn.value).toFixed(2);
  run();
}

// ============ WIDGET 5 — verification metrics ============
function buildW5(){
  const h=document.getElementById('m-h'),mi=document.getElementById('m-m'),fa=document.getElementById('m-f'),cn=document.getElementById('m-c');
  const evOut=document.getElementById('w5-event-stats');
  function runEvent(){
    const H=parseFloat(h.value)||0, M=parseFloat(mi.value)||0, F=parseFloat(fa.value)||0, C=parseFloat(cn.value)||0;
    const pod=H/((H+M)||1), far=F/((H+F)||1), csi=H/((H+M+F)||1);
    const hssDen=((H+M)*(M+C)+(H+F)*(F+C))||1;
    const hss=2*(H*C-M*F)/hssDen;
    evOut.innerHTML=`POD=<b>${fmt(pod)}</b> · FAR=<b>${fmt(far)}</b> · CSI=<b>${fmt(csi)}</b> · HSS=<b>${fmt(hss)}</b><br>Tổng N=${H+M+F+C} sự kiện`;
  }
  [h,mi,fa,cn].forEach(el=>el.addEventListener('input',runEvent));
  runEvent();

  const rIn=document.getElementById('k-r'),rOut=document.getElementById('k-r-out');
  const aIn=document.getElementById('k-a'),aOut=document.getElementById('k-a-out');
  const bIn=document.getElementById('k-b'),bOut=document.getElementById('k-b-out');
  const kgeOut=document.getElementById('w5-kge-stats'), cv=document.getElementById('w5-kge-canvas');
  function runKGE(){
    const r=parseFloat(rIn.value), a=parseFloat(aIn.value), b=parseFloat(bIn.value);
    const d=Math.sqrt((r-1)**2+(a-1)**2+(b-1)**2);
    const kge=1-d;
    kgeOut.innerHTML=`KGE = 1 − √[(r−1)²+(α−1)²+(β−1)²] = <b>${fmt(kge)}</b> (lý tưởng = 1)`;
    const ctx=clearCanvas(cv);const W=cv.width,H=cv.height;
    const comps=[['r',r],['α',a],['β',b]];
    const barH=28, gap=14, top=20;
    comps.forEach((c,i)=>{
      const [lbl,val]=c; const dev=Math.abs(val-1);
      const y=top+i*(barH+gap);
      ctx.fillStyle=cssVar('--muted');ctx.font='13px sans-serif';ctx.fillText(lbl+' (lệch='+dev.toFixed(2)+')',10,y-4);
      ctx.fillStyle=cssVar('--code');ctx.fillRect(10,y,W-20,barH*0.6);
      const w=Math.min(1,dev/1.2)*(W-20);
      ctx.fillStyle=dev<0.15?cssVar('--good'):(dev<0.4?cssVar('--warn'):cssVar('--bad'));
      ctx.fillRect(10,y,w,barH*0.6);
    });
    ctx.font='bold 16px sans-serif';ctx.fillStyle=cssVar('--accent');
    ctx.fillText('KGE = '+kge.toFixed(3),10,H-10);
  }
  [rIn,aIn,bIn].forEach(el=>el.addEventListener('input',()=>{rOut.textContent=parseFloat(rIn.value).toFixed(2);aOut.textContent=parseFloat(aIn.value).toFixed(2);bOut.textContent=parseFloat(bIn.value).toFixed(2);runKGE()}));
  rOut.textContent=parseFloat(rIn.value).toFixed(2);aOut.textContent=parseFloat(aIn.value).toFixed(2);bOut.textContent=parseFloat(bIn.value).toFixed(2);
  runKGE();
}

})();
