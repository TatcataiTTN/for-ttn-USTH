/* Quiz, blind interpretation and mock exam. Data: data/bank.json. Progress kept in localStorage only. */
(function(){
"use strict";
var root = document.getElementById("app"); if(!root) return;
var MODE = root.dataset.mode;
var LANG = localStorage.getItem("gis:qlang") || "both";
var store = {get:function(k,d){try{var v=JSON.parse(localStorage.getItem(k));return v===null?d:v}catch(e){return d}}, set:function(k,v){try{localStorage.setItem(k,JSON.stringify(v))}catch(e){}}};
function h(tag, attrs, kids){var e=document.createElement(tag);for(var k in (attrs||{})){if(k==="html")e.innerHTML=attrs[k];else if(k.slice(0,2)==="on")e.addEventListener(k.slice(2),attrs[k]);else e.setAttribute(k,attrs[k])}(kids||[]).forEach(function(c){if(c!=null)e.append(c)});return e}
function pair(p, cls){var d=h("span",{"class":cls||""});if(LANG!=="vi")d.append(h("span",{html:p[0]}));if(LANG==="both")d.append(document.createElement("br"));if(LANG!=="en")d.append(h("span",{"class":"vi",html:p[1]}));return d}
function shuffle(a){for(var i=a.length-1;i>0;i--){var j=Math.floor(Math.random()*(i+1)),t=a[i];a[i]=a[j];a[j]=t}return a}
function langBar(redraw){var s=h("select",{onchange:function(){LANG=this.value;localStorage.setItem("gis:qlang",LANG);redraw()}},[["en","English"],["both","English + Việt"],["vi","Tiếng Việt"]].map(function(o){var op=h("option",{value:o[0]},[o[1]]);if(o[0]===LANG)op.selected=true;return op}));return h("label",{},["Language ",s])}
function mark(math){ if(window.renderMathInElement) renderMathInElement(math,{delimiters:[{left:"$$",right:"$$",display:true},{left:"$",right:"$",display:false}],throwOnError:false}) }

var LECMAP=[];
function srcLine(src){ var span=h("span",{},["Source: "+src]); var seen={}, links=[], re=/\b(SS|RA|CC|GE)\s*(\d+)/g, m;
  while((m=re.exec(src))){ var d=m[1], n=+m[2], lid=null; LECMAP.forEach(function(r){if(r[0]===d&&n>=r[1]&&n<=r[2])lid=r[3]}); var k=d+n; if(lid&&!seen[k]){seen[k]=1; links.push(h("a",{href:"lectures/"+lid+".html#s"+n,"class":"studylink"},[d+" "+n]))} }
  if(links.length){ span.append("  ·  Study this: "); links.forEach(function(l,i){if(i)span.append(", "); span.append(l)}); span.append(" · Học kỹ ở slide") }
  return span }

function picture(q){ if(!q.img) return null; var im=h("img",{"class":"qpic",src:q.img,alt:"Image to interpret"}); im.addEventListener("click",function(){im.classList.toggle("zoom")}); return im; }

/* ---------- practice (quiz + blind) ---------- */
function practice(items){
  var sel={topic:"all",lec:"all",n:MODE==="blind"?15:20,only:false}, queue=[], i=0, score=0, done=0, seen=store.get("gis:"+MODE,{});
  var topics=Array.from(new Set(items.map(function(q){return q.topic}).filter(Boolean))).sort();
  var lecs=Array.from(new Set(items.map(function(q){return q.lec}))).sort();
  function select(list,key){var s=h("select",{onchange:function(){sel[key]=this.value}},[h("option",{value:"all"},["all"])].concat(list.map(function(v){return h("option",{value:v},[v])})));s.value=sel[key];return s}
  function setup(){
    root.innerHTML="";
    var nsel=h("select",{onchange:function(){sel.n=+this.value}},[10,15,20,30,50,100].map(function(n){var o=h("option",{value:n},[String(n)]);if(n===sel.n)o.selected=true;return o}));
    var chk=h("input",{type:"checkbox",onchange:function(){sel.only=this.checked}}); chk.checked=sel.only;
    var right=Object.keys(seen).filter(function(k){return seen[k]===1}).length, wrong=Object.keys(seen).filter(function(k){return seen[k]===0}).length;
    root.append(h("div",{"class":"panel"},[h("div",{"class":"controls"},[h("label",{},["Topic ",select(topics,"topic")]),h("label",{},["Lecture ",select(lecs,"lec")]),h("label",{},["Questions ",nsel]),h("label",{},[chk," only unseen or wrong"]),langBar(setup)]),
      h("button",{"class":"btn",onclick:start},["Start"]),h("p",{"class":"muted"},[items.length+" questions in total. Your record: "+right+" right, "+wrong+" wrong."]),
      h("button",{"class":"btn alt",onclick:function(){seen={};store.set("gis:"+MODE,seen);setup()}},["Reset my record"])]));
  }
  function start(){ queue=shuffle(items.filter(function(q){return (sel.topic==="all"||q.topic===sel.topic)&&(sel.lec==="all"||q.lec===sel.lec)&&(!sel.only||seen[q.id]!==1)})).slice(0,sel.n); i=0;score=0;done=0; if(!queue.length){alert("No question matches this filter.");return} show(); }
  function show(){
    var q=queue[i]; root.innerHTML="";
    var box=h("div",{"class":"panel"},[h("p",{"class":"muted"},["Question "+(i+1)+" / "+queue.length+" · score "+score+" / "+done]), picture(q), h("p",{},[pair(q.q)])]);
    var order=shuffle(q.o.map(function(_,k){return k}));
    var answered=false;
    order.forEach(function(k){
      var b=h("button",{"class":"opt",onclick:function(){
        if(answered) return; answered=true; done++; var ok=k===q.c; if(ok){score++} seen[q.id]=ok?1:0; store.set("gis:"+MODE,seen);
        box.querySelectorAll("button.opt").forEach(function(x){if(+x.dataset.k===q.c)x.classList.add("right")}); if(!ok) b.classList.add("wrong");
        box.append(h("div",{"class":"expl"},[h("b",{},[ok?"Correct. ":"Not correct. "]),pair(q.why),h("div",{"class":"muted"},[srcLine(q.src)])]));
        box.append(h("button",{"class":"btn",onclick:function(){i++; if(i<queue.length) show(); else end()}},[i+1<queue.length?"Next":"See result"])); mark(box);
      }},[pair(q.o[k])]); b.dataset.k=k; box.append(b);
    });
    root.append(box); mark(box); window.scrollTo({top:0});
  }
  function end(){ root.innerHTML=""; root.append(h("div",{"class":"panel"},[h("h2",{},["Result: "+score+" / "+done+" ("+Math.round(100*score/Math.max(1,done))+"%)"]),h("button",{"class":"btn",onclick:setup},["New session"])])); }
  setup();
}

/* ---------- mock exam in the format of the final: I essays 4, II optical interpretation 12, III MCQ 4 ---------- */
function mock(bank){
  var timer=null;
  function setup(){ root.innerHTML=""; root.append(h("div",{"class":"panel"},[
    h("p",{html:"Same structure as the 2025 final exam, drawn at random: <b>I.</b> two essay questions (4 points), <b>II.</b> blind interpretation of 8 images (4 points) and two written interpretation questions (8 points), <b>III.</b> 10 multiple-choice questions (+0.5 right, -0.5 wrong, 0 blank, capped at 4 points). Duration 1 h 30, no material."}),
    h("div",{"class":"controls"},[langBar(setup),h("button",{"class":"btn",onclick:run},["Start the exam"])])])); }
  function run(){
    var essays=shuffle(bank.essay.slice()), geo=essays.filter(function(e){return e.topic==="geography"}), opt=essays.filter(function(e){return e.topic!=="geography"});
    var p1=geo.slice(0,2); while(p1.length<2) p1.push(opt.pop());
    var p2=shuffle(bank.blind.slice()).slice(0,8), p2e=opt.slice(0,2), p3=shuffle(bank.mcq.slice()).slice(0,10);
    var ans={}, ticks={}, end=Date.now()+90*60*1000;
    root.innerHTML=""; var clock=h("div",{id:"timer"},["90:00"]); root.append(clock);
    function essayBlock(e,pts,key){var d=h("div",{"class":"panel"},[h("p",{},[h("b",{},["("+pts+" points) "]),pair(e.q)]),h("textarea",{"class":"ans",placeholder:"Write your answer here (not saved)."})]); d.dataset.key=key; d._e=e; d._pts=pts; return d}
    function choice(q,key,withPic){var d=h("div",{"class":"panel"},[withPic?picture(q):null,h("p",{},[pair(q.q)])]); var order=shuffle(q.o.map(function(_,k){return k}));
      order.forEach(function(k){var b=h("button",{"class":"opt",onclick:function(){if(d.dataset.locked)return; if(ans[key]===k){delete ans[key];b.classList.remove("sel")}else{ans[key]=k;d.querySelectorAll(".opt").forEach(function(x){x.classList.remove("sel")});b.classList.add("sel")}}},[pair(q.o[k])]);b.dataset.k=k;d.append(b)}); d._q=q; return d}
    var s1=p1.map(function(e,i){return essayBlock(e,2,"a"+i)}), s2=p2.map(function(q,i){return choice(q,"b"+i,true)}), s2e=p2e.map(function(e,i){return essayBlock(e,4,"c"+i)}), s3=p3.map(function(q,i){return choice(q,"d"+i,false)});
    root.append(h("h2",{},["I. Geographical information (4 points)"])); s1.forEach(function(x){root.append(x)});
    root.append(h("h2",{},["II. Optical and radar remote sensing (12 points)"])); s2.forEach(function(x){root.append(x)}); s2e.forEach(function(x){root.append(x)});
    root.append(h("h2",{},["III. Multiple-choice questions (4 points)"])); s3.forEach(function(x){root.append(x)});
    var btn=h("button",{"class":"btn",onclick:finish},["Finish and correct"]); root.append(btn); mark(root);
    timer=setInterval(function(){var r=Math.max(0,Math.round((end-Date.now())/1000));clock.textContent="Time left "+Math.floor(r/60)+":"+("0"+r%60).slice(-2);if(!r)finish()},1000);
    function finish(){
      clearInterval(timer); btn.remove(); var auto=0;
      s2.forEach(function(d,i){d.dataset.locked=1;var q=d._q,a=ans["b"+i];if(a===q.c)auto+=0.5;reveal(d,q,a)});
      var neg=0; s3.forEach(function(d,i){d.dataset.locked=1;var q=d._q,a=ans["d"+i];if(a===q.c)neg+=0.5;else if(a!==undefined)neg-=0.5;reveal(d,q,a)});
      neg=Math.min(4,Math.max(0,neg));
      var total=h("div",{"class":"panel",id:"total"});
      function update(){var w=0;Object.keys(ticks).forEach(function(k){w+=ticks[k]});total.innerHTML="";total.append(h("h2",{},["Mark: "+(auto+neg+w).toFixed(1)+" / 20"]),h("p",{},["Images "+auto.toFixed(1)+" / 4 · multiple choice "+neg.toFixed(1)+" / 4 · written (self-marked) "+w.toFixed(1)+" / 12"]),h("p",{"class":"muted"},["Mark your written answers with the items under each model answer."]))}
      s1.concat(s2e).forEach(function(d){var e=d._e,pts=d._pts,per=pts/e.rubric.length,got={};
        var det=h("details",{"class":"ans",open:""},[h("summary",{},["Model answer and marking"]),pair(e.model,"model")]);
        e.rubric.forEach(function(r,j){var c=h("input",{type:"checkbox",onchange:function(){got[j]=this.checked?per:0;ticks[d.dataset.key]=Object.values(got).reduce(function(a,b){return a+b},0);update()}});det.append(h("label",{},[c," ",pair(r)]),document.createElement("br"))});
        det.append(h("div",{"class":"muted"},[srcLine(e.src)])); d.append(det); mark(d)});
      root.insertBefore(total,root.children[1]); update(); window.scrollTo({top:0});
    }
    function reveal(d,q,a){d.querySelectorAll(".opt").forEach(function(x){var k=+x.dataset.k;if(k===q.c)x.classList.add("right");else if(k===a)x.classList.add("wrong")});d.append(h("div",{"class":"expl"},[pair(q.why),h("div",{"class":"muted"},[srcLine(q.src)])]));mark(d)}
  }
  setup();
}


/* ---------- fill in the blank ---------- */
function norm(s){ s=String(s).toLowerCase().replace(/đ/g,"d").replace(/µ/g,"u").normalize("NFD").replace(/[̀-ͯ]/g,"").trim();
  s=s.replace(/^(band|bang|kenh|channel)\s*/,"").replace(/^b(?=\d)/,""); return s.replace(/[^a-z0-9]/g,"") }
function num(s){ var m=String(s).replace(/(\d),(\d)/g,"$1.$2").match(/-?\d+(\.\d+)?/); return m?parseFloat(m[0]):NaN }
function fillOK(q,v){ if(!String(v).trim()) return false; if(q.num!==undefined){var x=num(v); return !isNaN(x)&&Math.abs(x-q.num)<=q.tol+1e-9} var parts=[v].concat(String(v).split(/[()\/,;]| or | hoặc /)); return parts.some(function(x){var n=norm(x);return n&&q.acc.indexOf(n)>=0}) }
function blankText(p){ return [p[0].replace("___","<span class=\"blank\">______</span>"), p[1].replace("___","<span class=\"blank\">______</span>")] }
function fillPractice(items){
  var sel={topic:"all",lec:"all",n:20,only:false}, queue=[], i=0, score=0, done=0, seen=store.get("gis:fill",{});
  var topics=Array.from(new Set(items.map(function(q){return q.topic}))).sort(), lecs=Array.from(new Set(items.map(function(q){return q.lec}))).sort();
  function select(list,key){var s=h("select",{onchange:function(){sel[key]=this.value}},[h("option",{value:"all"},["all"])].concat(list.map(function(v){return h("option",{value:v},[v])})));s.value=sel[key];return s}
  function setup(){ root.innerHTML="";
    var nsel=h("select",{onchange:function(){sel.n=+this.value}},[10,20,30,50,100,200].map(function(n){var o=h("option",{value:n},[String(n)]);if(n===sel.n)o.selected=true;return o}));
    var chk=h("input",{type:"checkbox",onchange:function(){sel.only=this.checked}}); chk.checked=sel.only;
    var right=Object.keys(seen).filter(function(k){return seen[k]===1}).length, wrong=Object.keys(seen).filter(function(k){return seen[k]===0}).length;
    root.append(h("div",{"class":"panel"},[h("div",{"class":"controls"},[h("label",{},["Topic ",select(topics,"topic")]),h("label",{},["Lecture ",select(lecs,"lec")]),h("label",{},["Questions ",nsel]),h("label",{},[chk," only unseen or wrong"]),langBar(setup)]),
      h("button",{"class":"btn",onclick:start},["Start"]),h("p",{"class":"muted"},[items.length+" items. Type a word or a number (comma or point, unit optional). English or Vietnamese words are accepted. Your record: "+right+" right, "+wrong+" wrong."]),
      h("button",{"class":"btn alt",onclick:function(){seen={};store.set("gis:fill",seen);setup()}},["Reset my record"])])); }
  function start(){ queue=shuffle(items.filter(function(q){return (sel.topic==="all"||q.topic===sel.topic)&&(sel.lec==="all"||q.lec===sel.lec)&&(!sel.only||seen[q.id]!==1)})).slice(0,sel.n); i=0;score=0;done=0; if(!queue.length){root.prepend(h("p",{"class":"muted"},["No item matches this filter."]));return} show() }
  function show(){ var q=queue[i]; root.innerHTML="";
    var inp=h("input",{type:"text","class":"fillin",autocomplete:"off",placeholder:"answer"}), answered=false;
    var box=h("div",{"class":"panel"},[h("p",{"class":"muted"},["Item "+(i+1)+" / "+queue.length+" · score "+score+" / "+done]),h("p",{"class":"fillq"},[pair(blankText(q.q))])]);
    function check(give){ if(answered) return; answered=true; done++; var ok=!give&&fillOK(q,inp.value); if(ok)score++; seen[q.id]=ok?1:0; store.set("gis:fill",seen);
      inp.disabled=true; inp.classList.add(ok?"right":"wrong");
      box.append(h("div",{"class":"expl"},[h("b",{},[ok?"Correct. ":(give?"Answer: ":"Not correct. Answer: ")]),ok?null:pair(q.show),h("div",{},[pair(q.why)]),h("div",{"class":"muted"},[srcLine(q.src)])]));
      var nx=h("button",{"class":"btn",onclick:next},[i+1<queue.length?"Next":"See result"]); box.append(nx); nx.focus(); mark(box) }
    function next(){ i++; if(i<queue.length) show(); else end() }
    inp.addEventListener("keydown",function(e){if(e.key==="Enter"){e.preventDefault(); if(!answered) check(false)}});
    box.append(h("div",{"class":"controls"},[inp,h("button",{"class":"btn",onclick:function(){check(false)}},["Check"]),h("button",{"class":"btn alt",onclick:function(){check(true)}},["Show answer"])]));
    root.append(box); mark(box); inp.focus(); window.scrollTo({top:0}) }
  function end(){ root.innerHTML=""; root.append(h("div",{"class":"panel"},[h("h2",{},["Result: "+score+" / "+done+" ("+Math.round(100*score/Math.max(1,done))+"%)"]),h("button",{"class":"btn",onclick:setup},["New session"])])) }
  setup();
}

fetch("data/bank.json").then(function(r){if(!r.ok)throw new Error(r.status);return r.json()}).then(function(b){
  LECMAP=b.lecmap||[];
  if(MODE==="quiz") practice(b.mcq); else if(MODE==="blind") practice(b.blind); else if(MODE==="mock") mock(b); else if(MODE==="fill") fillPractice(b.fill);
}).catch(function(e){root.innerHTML='<div class="panel">The question bank could not be loaded ('+e.message+'). Reload the page, or open the site through a web server.</div>'});
})();
