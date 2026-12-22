/* MCQ practice and essay (self-marked) practice. Data: data/bank.json. Progress kept in
   localStorage only. Adapted from the sibling GIS site's _shared/app.js practice() engine. */
(function(){
"use strict";
var root = document.getElementById("app"); if(!root) return;
var MODE = root.dataset.mode;
var LANG = localStorage.getItem("rsa:qlang") || "both";
var store = {get:function(k,d){try{var v=JSON.parse(localStorage.getItem(k));return v===null?d:v}catch(e){return d}}, set:function(k,v){try{localStorage.setItem(k,JSON.stringify(v))}catch(e){}}};
function h(tag, attrs, kids){var e=document.createElement(tag);for(var k in (attrs||{})){if(k==="html")e.innerHTML=attrs[k];else if(k.slice(0,2)==="on")e.addEventListener(k.slice(2),attrs[k]);else e.setAttribute(k,attrs[k])}(kids||[]).forEach(function(c){if(c!=null)e.append(c)});return e}
function pair(p, cls){var d=h("span",{"class":cls||""});if(LANG!=="vi")d.append(h("span",{html:p[0]}));if(LANG==="both")d.append(document.createElement("br"));if(LANG!=="en")d.append(h("span",{"class":"vi",html:p[1]}));return d}
function shuffle(a){for(var i=a.length-1;i>0;i--){var j=Math.floor(Math.random()*(i+1)),t=a[i];a[i]=a[j];a[j]=t}return a}
function langBar(redraw){var s=h("select",{onchange:function(){LANG=this.value;localStorage.setItem("rsa:qlang",LANG);redraw()}},[["en","English"],["both","English + Vietnamese"],["vi","Tieng Viet"]].map(function(o){var op=h("option",{value:o[0]},[o[1]]);if(o[0]===LANG)op.selected=true;return op}));return h("label",{},["Language ",s])}
function mark(node){ if(window.renderMathInElement) try{ renderMathInElement(node,{delimiters:[{left:"$$",right:"$$",display:true},{left:"$",right:"$",display:false}],throwOnError:false}) }catch(e){} }

var LECMAP=[];
function srcLine(src){ var span=h("span",{},["Source: "+src]); var seen={}, links=[], re=/\bL(\d+)\s*p\.(\d+)/g, m;
  while((m=re.exec(src))){ var lid="L"+m[1], n=+m[2], ok=false; LECMAP.forEach(function(r){if(r[3]===lid)ok=true}); var k=lid+n; if(ok&&!seen[k]){seen[k]=1; links.push(h("a",{href:"lectures/"+lid+".html#s"+n,"class":"studylink"},["slide "+n])) } }
  if(links.length){ span.append("  -  Study this: "); links.forEach(function(l,i){if(i)span.append(", "); span.append(l)}) }
  return span }

/* ---------- MCQ practice ---------- */
function practice(items){
  var sel={topic:"all",n:20,only:false}, queue=[], i=0, score=0, done=0, seen=store.get("rsa:quiz",{});
  var topics=Array.from(new Set(items.map(function(q){return q.topic}).filter(Boolean))).sort();
  function select(list,key){var s=h("select",{onchange:function(){sel[key]=this.value}},[h("option",{value:"all"},["all"])].concat(list.map(function(v){return h("option",{value:v},[v])})));s.value=sel[key];return s}
  function setup(){
    root.innerHTML="";
    var nsel=h("select",{onchange:function(){sel.n=+this.value}},[10,15,20,30,47].map(function(n){var o=h("option",{value:n},[String(n)]);if(n===sel.n)o.selected=true;return o}));
    var chk=h("input",{type:"checkbox",onchange:function(){sel.only=this.checked}}); chk.checked=sel.only;
    var right=Object.keys(seen).filter(function(k){return seen[k]===1}).length, wrong=Object.keys(seen).filter(function(k){return seen[k]===0}).length;
    root.append(h("div",{"class":"panel"},[h("div",{"class":"controls"},[h("label",{},["Topic ",select(topics,"topic")]),h("label",{},["Questions ",nsel]),h("label",{},[chk," only unseen or wrong"]),langBar(setup)]),
      h("button",{"class":"btn",onclick:start},["Start"]),h("p",{"class":"muted"},[items.length+" questions in total. Your record: "+right+" right, "+wrong+" wrong."]),
      h("button",{"class":"btn alt",onclick:function(){seen={};store.set("rsa:quiz",seen);setup()}},["Reset my record"])]));
  }
  function start(){ queue=shuffle(items.filter(function(q){return (sel.topic==="all"||q.topic===sel.topic)&&(!sel.only||seen[q.id]!==1)})).slice(0,sel.n); i=0;score=0;done=0; if(!queue.length){alert("No question matches this filter.");return} show(); }
  function show(){
    var q=queue[i]; root.innerHTML="";
    var box=h("div",{"class":"panel"},[h("p",{"class":"muted"},["Question "+(i+1)+" / "+queue.length+" - score "+score+" / "+done]), h("p",{},[pair(q.q)])]);
    var order=shuffle(q.o.map(function(_,k){return k}));
    var answered=false;
    order.forEach(function(k){
      var b=h("button",{"class":"opt",onclick:function(){
        if(answered) return; answered=true; done++; var ok=k===q.c; if(ok){score++} seen[q.id]=ok?1:0; store.set("rsa:quiz",seen);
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

/* ---------- essay practice: model answer + self-marked rubric ---------- */
function essayPractice(items){
  var sel={topic:"all"}, marks=store.get("rsa:essaymarks",{});
  var topics=Array.from(new Set(items.map(function(q){return q.topic}).filter(Boolean))).sort();
  function select(list,key){var s=h("select",{onchange:function(){sel[key]=this.value;render()}},[h("option",{value:"all"},["all"])].concat(list.map(function(v){return h("option",{value:v},[v])})));s.value=sel[key];return s}
  function render(){
    root.innerHTML="";
    var list=items.filter(function(e){return sel.topic==="all"||e.topic===sel.topic});
    root.append(h("div",{"class":"panel"},[h("div",{"class":"controls"},[h("label",{},["Topic ",select(topics,"topic")]),langBar(render)]),
      h("p",{"class":"muted"},[list.length+" written questions. Write your own answer first (on paper or in a text file), THEN open the model answer and tick what you covered -- this is self-assessment, not an official grade."])]));
    list.forEach(function(e){
      var total=e.rubric.length, per=e.pts/total, got=marks[e.id]||{};
      var score=h("span",{"class":"escore"},[]);
      function updScore(){ var s=0; e.rubric.forEach(function(_,j){ if(got[j]) s+=per }); score.textContent=" "+s.toFixed(1)+" / "+e.pts; marks[e.id]=got; store.set("rsa:essaymarks",marks); }
      var det=h("details",{"class":"sol"},[h("summary",{},["Model answer and self-check rubric"])]);
      det.append(h("div",{"class":"sc en",lang:"en"},[h("span",{"class":"lab"},["EN"]),h("div",{html:e.model[0]})]));
      det.append(h("div",{"class":"sc vi",lang:"vi"},[h("span",{"class":"lab"},["VI"]),h("div",{html:e.model[1]})]));
      e.rubric.forEach(function(r,j){
        var c=h("input",{type:"checkbox",onchange:function(){got[j]=this.checked;updScore()}}); c.checked=!!got[j];
        det.append(h("label",{"class":"rubricline"},[c," ",pair(r)]));
      });
      updScore();
      var box=h("div",{"class":"ex"},[h("div",{"class":"exh"},[pair(["Question","Câu hỏi"]),"  ("+e.pts+" pt)",score]),h("p",{},[pair(e.q)]),det,h("div",{"class":"muted"},[srcLine(e.src)])]);
      root.append(box); mark(box);
    });
  }
  render();
}

fetch("data/bank.json").then(function(r){if(!r.ok)throw new Error(r.status);return r.json()}).then(function(b){
  LECMAP=b.lecmap||[];
  if(MODE==="quiz") practice(b.mcq); else if(MODE==="essay") essayPractice(b.essay);
}).catch(function(e){root.innerHTML='<div class="panel">The question bank could not be loaded ('+e.message+'). Reload the page, or open the site through a web server.</div>'});
})();
