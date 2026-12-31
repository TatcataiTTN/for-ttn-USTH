/* BP311 question bank: MCQ practice (quiz.html) and written practice with a self-marked rubric (written.html).
   Data: data/bank.json. Progress is kept in localStorage only (prefix bp311:). */
(function(){
"use strict";
var root = document.getElementById("app"); if(!root) return;
var MODE = root.dataset.mode;
var store = {get:function(k,d){try{var v=JSON.parse(localStorage.getItem(k));return v===null?d:v}catch(e){return d}}, set:function(k,v){try{localStorage.setItem(k,JSON.stringify(v))}catch(e){}}};
var LANG = store.get("bp311:qlang","both");
var TOPICS = {};
function h(tag, attrs, kids){var e=document.createElement(tag);for(var k in (attrs||{})){if(k==="html")e.innerHTML=attrs[k];else if(k.slice(0,2)==="on")e.addEventListener(k.slice(2),attrs[k]);else e.setAttribute(k,attrs[k])}(kids||[]).forEach(function(c){if(c!=null)e.append(c)});return e}
/* bank strings are authored as plain text or light inline HTML */
function pair(p){var d=h("span",{"class":"pair"});if(LANG!=="vi")d.append(h("span",{lang:"en",html:p[0]}));if(LANG!=="en")d.append(h("span",{"class":"vi",lang:"vi",html:p[1]}));return d}
function shuffle(a){for(var i=a.length-1;i>0;i--){var j=Math.floor(Math.random()*(i+1)),t=a[i];a[i]=a[j];a[j]=t}return a}
function math(node){ if(window.renderMathInElement) try{ renderMathInElement(node,{delimiters:[{left:"$$",right:"$$",display:true},{left:"\\[",right:"\\]",display:true},{left:"\\(",right:"\\)",display:false},{left:"$",right:"$",display:false}],throwOnError:false}) }catch(e){} }
function langBar(redraw){var s=h("select",{onchange:function(){LANG=this.value;store.set("bp311:qlang",LANG);redraw()}},[["en","English"],["both","English + Vietnamese"],["vi","Tiếng Việt"]].map(function(o){var op=h("option",{value:o[0]},[o[1]]);if(o[0]===LANG)op.selected=true;return op}));return h("label",{},["Language ",s])}
function topicName(t){var p=TOPICS[t]; if(!p) return t; return LANG==="vi"?p[1]:p[0]}
function choose(label, opts, value, onchange){var s=h("select",{onchange:function(){onchange(this.value)}},opts.map(function(o){var op=h("option",{value:o[0]},[o[1]]);if(String(o[0])===String(value))op.selected=true;return op}));return h("label",{},[label+" ",s])}
function lecOptions(){return [["all","All lectures"],["L1","L1"],["L2","L2"]]}
function topicOptions(items, lec){var t=[];items.forEach(function(q){if((lec==="all"||q.lec===lec)&&t.indexOf(q.topic)<0)t.push(q.topic)});return [["all","All topics"]].concat(t.map(function(x){return [x,topicName(x)]}))}
function matches(q, sel){return (sel.lec==="all"||q.lec===sel.lec)&&(sel.topic==="all"||q.topic===sel.topic)}
function srcLine(src){
  var span=h("span",{},["Source: "+src]), m=/^(L[12]) p\.(\d+)(?:-(\d+))?$/.exec(src);
  if(m){ span.append(" · Study this: "); var a=+m[2], b=m[3]?+m[3]:a;
    for(var n=a;n<=b&&n<a+8;n++){ if(n>a) span.append(", "); span.append(h("a",{href:"lectures/"+m[1]+".html#s"+n,"class":"studylink"},["slide "+n])) } }
  return span;
}
/* ?lec=L1&topic=slug preselects a filter */
var params = new URLSearchParams(location.search);
var sel = {lec:params.get("lec")||"all", topic:params.get("topic")||"all", n:20, only:false};

/* ---------- MCQ practice ---------- */
function practice(items){
  var queue=[], i=0, score=0, done=0, seen=store.get("bp311:quiz",{});
  function setup(){
    root.innerHTML="";
    var chk=h("input",{type:"checkbox",onchange:function(){sel.only=this.checked}}); chk.checked=sel.only;
    var right=0, wrong=0; items.forEach(function(q){if(seen[q.id]===1)right++; else if(seen[q.id]===0)wrong++});
    var count=items.filter(function(q){return matches(q,sel)}).length;
    root.append(h("div",{"class":"panel"},[h("div",{"class":"controls"},[
        choose("Lecture",lecOptions(),sel.lec,function(v){sel.lec=v;sel.topic="all";setup()}),
        choose("Topic",topicOptions(items,sel.lec),sel.topic,function(v){sel.topic=v;setup()}),
        choose("Questions",[[10,"10"],[20,"20"],[30,"30"],[50,"50"],[100000,"All"]],sel.n,function(v){sel.n=+v}),
        h("label",{},[chk," only unseen or wrong"]), langBar(setup)]),
      h("button",{"class":"btn",onclick:start},["Start"]),
      h("p",{"class":"muted"},["Your current filter matches "+count+" of the "+items.length+" questions. So far, you have answered "+right+" of them correctly and "+wrong+" incorrectly."]),
      h("button",{"class":"btn alt",onclick:function(){seen={};store.set("bp311:quiz",seen);setup()}},["Reset my record"])]));
  }
  function start(){ queue=shuffle(items.filter(function(q){return matches(q,sel)&&(!sel.only||seen[q.id]!==1)})).slice(0,sel.n); i=0;score=0;done=0; if(!queue.length){alert("There is no question that matches this filter. Please choose another one.");return} show(); }
  function show(){
    var q=queue[i]; root.innerHTML="";
    var box=h("div",{"class":"panel","data-id":q.id},[h("p",{"class":"muted"},["Question "+(i+1)+" / "+queue.length+" · score "+score+" / "+done+" · "+topicName(q.topic)]), h("p",{},[pair(q.q)])]);
    var answered=false;
    shuffle(q.o.map(function(_,k){return k})).forEach(function(k){
      var b=h("button",{type:"button","class":"opt",onclick:function(){
        if(answered) return; answered=true; done++; var ok=k===q.c; if(ok) score++; seen[q.id]=ok?1:0; store.set("bp311:quiz",seen);
        box.querySelectorAll("button.opt").forEach(function(x){x.setAttribute("data-done","1"); if(+x.dataset.k===q.c)x.classList.add("right")}); if(!ok) b.classList.add("wrong");
        var expl=h("div",{"class":"expl"},[h("b",{},[ok?"Correct. ":"Not correct. "]),pair(q.why),h("div",{"class":"muted"},[srcLine(q.src)])]);
        box.append(expl, h("button",{type:"button","class":"btn",onclick:function(){i++; if(i<queue.length) show(); else end()}},[i+1<queue.length?"Next":"See result"])); math(expl);
      }},[pair(q.o[k])]); b.dataset.k=k; box.append(b);
    });
    root.append(box); math(box); window.scrollTo({top:0});
  }
  function end(){ root.innerHTML=""; root.append(h("div",{"class":"panel"},[h("h2",{},["Result: "+score+" / "+done+" ("+Math.round(100*score/Math.max(1,done))+"%)"]),h("button",{type:"button","class":"btn",onclick:setup},["New session"])])); }
  setup();
}

/* ---------- written practice: model answer + self-marked rubric ---------- */
function essayPractice(items){
  var marks=store.get("bp311:essaymarks",{}), drafts=store.get("bp311:essaydrafts",{});
  function render(){
    root.innerHTML="";
    var list=items.filter(function(e){return matches(e,sel)});
    root.append(h("div",{"class":"panel"},[h("div",{"class":"controls"},[
        choose("Lecture",lecOptions(),sel.lec,function(v){sel.lec=v;sel.topic="all";render()}),
        choose("Topic",topicOptions(items,sel.lec),sel.topic,function(v){sel.topic=v;render()}), langBar(render)]),
      h("p",{"class":"muted"},["Your current filter shows "+list.length+" written questions. You mark these answers yourself, so the score is only a guide and it is not an official grade."])]));
    list.forEach(function(e){
      var got=marks[e.id]||{}, score=h("span",{"class":"escore"},[]);
      function upd(){ var s=0; e.rubric.forEach(function(_,j){ if(got[j]) s++ }); score.textContent=s+" / "+e.rubric.length+" points covered"; }
      var draft=h("textarea",{rows:"5","class":"draft","aria-label":"Your answer",placeholder:"You can write your answer here. It is saved only in this browser.",oninput:function(){drafts[e.id]=this.value;store.set("bp311:essaydrafts",drafts)}}); draft.value=drafts[e.id]||"";
      var det=h("details",{"class":"sol"},[h("summary",{},["Model answer and self-mark rubric"])]);
      if(LANG!=="vi") det.append(h("div",{"class":"sc en",lang:"en"},[h("span",{"class":"lab"},["EN"]),h("div",{html:e.model[0]})]));
      if(LANG!=="en") det.append(h("div",{"class":"sc vi",lang:"vi"},[h("span",{"class":"lab"},["VI"]),h("div",{html:e.model[1]})]));
      e.rubric.forEach(function(r,j){
        var c=h("input",{type:"checkbox",onchange:function(){got[j]=this.checked;marks[e.id]=got;store.set("bp311:essaymarks",marks);upd()}}); c.checked=!!got[j];
        det.append(h("label",{"class":"rubricline"},[c," ",pair(r)]));
      });
      upd();
      var box=h("div",{"class":"ex","data-id":e.id},[h("div",{"class":"exh"},["Question · "+topicName(e.topic),score]),h("p",{},[pair(e.q)]),draft,det,h("div",{"class":"muted"},[srcLine(e.src)])]);
      root.append(box); math(box);
    });
  }
  render();
}

fetch("data/bank.json").then(function(r){if(!r.ok)throw new Error(r.status);return r.json()}).then(function(b){
  TOPICS=b.topics||{};
  var items=MODE==="essay"?(b.essay||[]):(b.mcq||[]);
  if(!items.length){root.innerHTML='<div class="panel">The questions are still being prepared, so please come back later.</div>';return}
  (MODE==="essay"?essayPractice:practice)(items);
}).catch(function(e){root.innerHTML='<div class="panel">The page could not load the questions ('+e.message+'). Please reload it, and make sure that you open the site through a web server.</div>'});
})();
