/* Ultimate deck (ARS): one page with every slide of the lecture master, its walkthrough and its tests.
   - depth filter: keep only the slides / questions at or above 3, 2 or 1 stars (buttons .dbtn[data-lvl]);
   - two views of the same sequence: scroll (everything on one page) and one item at a time (arrow keys);
   - language switch (same storage key as the lecture pages), open all solutions, multiple-choice answered in the page and remembered in this browser;
   - the page itself never scrolls by itself except when you move to another item or jump from the map. */
(function(){
'use strict';
var root = document.documentElement, P = 'ars:ult:';
function $(s, c){ return (c || document).querySelector(s); }
function $$(s, c){ return [].slice.call((c || document).querySelectorAll(s)); }
function get(k, d){ try{ var v = localStorage.getItem(P + k); return v === null ? d : JSON.parse(v); }catch(e){ return d; } }
function set(k, v){ try{ localStorage.setItem(P + k, JSON.stringify(v)); }catch(e){} }

var stage = $('#stage'), tb = $('#tb'), items = $$('#stage > .item');
var lvl = get('lvl', 1), view = get('view', 'scroll'), vis = [], cur = 0, ans = get('ans', {}), route = 0, routeSup = false;
if([1, 2, 3].indexOf(lvl) < 0) lvl = 1;
if(view !== 'slide') view = 'scroll';

/* ---------- sticky offsets ---------- */
function offsets(){
  var h = $('header.top'), hh = 0;
  if(h && getComputedStyle(h).position === 'sticky') hh = h.offsetHeight;
  if(tb){                                  /* a full toolbar taller than 120 px (or 20% of a short window) would cover the slide: it starts as a one-line strip and, when opened, scrolls inside its own box (max 75% of the window) */
    tb.classList.remove('tall');
    if(!tb.classList.contains('min') && tb.offsetHeight > Math.min(120, window.innerHeight * 0.2)) tb.classList.add('tall');
  }
  var sticky = tb && getComputedStyle(tb).position === 'sticky';
  root.style.setProperty('--hh', hh + 'px');
  root.style.setProperty('--stk', (hh + (sticky ? tb.offsetHeight : 0) + 8) + 'px');
}

/* ---------- maths (KaTeX), only for the items you look at ---------- */
var MATH = {delimiters: [{left: '$$', right: '$$', display: true}, {left: '$', right: '$', display: false}], throwOnError: false, ignoredTags: ['script', 'noscript', 'style', 'textarea', 'pre', 'code']};
function typeset(el){
  if(!el || el.getAttribute('data-m') || !window.renderMathInElement) return;
  el.setAttribute('data-m', '1');
  try{ renderMathInElement(el, MATH); }catch(e){}
}
var io = null;
if('IntersectionObserver' in window){
  io = new IntersectionObserver(function(es){ es.forEach(function(e){ if(e.isIntersecting){ typeset(e.target); io.unobserve(e.target); } }); }, {rootMargin: '900px 0px'});
  items.forEach(function(it){ io.observe(it); });
}

/* ---------- depth filter and exam route ---------- */
function inRoute(it){
  var k = it.getAttribute('data-kind');
  if(k === 'map') return true;
  if(k === 'slide'){
    var qe = (it.getAttribute('data-qe') || '').split(' '), qs = (it.getAttribute('data-qs') || '').split(' '), q = String(route);
    return qe.indexOf(q) >= 0 || (routeSup && qs.indexOf(q) >= 0);
  }
  if(k === 'exam') return it.getAttribute('data-q') === String(route);
  return false;
}
function applyLevel(){
  $$('#stage [data-v]').forEach(function(el){
    el.classList.toggle('lvlhide', !route && +el.getAttribute('data-v') < lvl);
  });
  items.forEach(function(it){ it.classList.toggle('rhide', !!route && !inRoute(it)); });
  $$('#map .cell').forEach(function(c){
    var it = document.getElementById('s' + c.getAttribute('data-n'));
    c.classList.toggle('off', route ? it.classList.contains('rhide') : +c.getAttribute('data-v') < lvl);
  });
  $$('.dbtn').forEach(function(b){
    var on = !route && +b.getAttribute('data-lvl') === lvl;
    b.classList.toggle('on', on); b.classList.toggle('routed', !!route); b.setAttribute('aria-pressed', on ? 'true' : 'false');
  });
  $$('button.rq').forEach(function(b){ b.classList.toggle('on', +b.getAttribute('data-route') === route); });
  document.body.classList.toggle('on-route', !!route);
  vis = items.filter(function(it){ return !it.classList.contains('lvlhide') && !it.classList.contains('rhide'); });
  items.forEach(function(it){ it.classList.remove('routelast'); });
  if(route){                                                /* a route ends with the real question: study the slides, then answer it */
    var last = document.getElementById('exam' + route);
    if(last){ last.classList.add('routelast'); vis.splice(vis.indexOf(last), 1); vis.push(last); }
  }
  var ns = $$('#stage .lslide:not(.lvlhide):not(.rhide)').length, nq = $$('#stage .q:not(.lvlhide)').length, ne = $$('#stage details.essay:not(.lvlhide)').length;
  $('#shown').innerHTML = route
    ? '<b>Route Q' + route + '</b>: <b>' + ns + '</b> slides' + (routeSup ? ' (with supporting)' : ' (★★★ essential)') + ' · click “All” to leave'
    : '<b>' + ns + '</b> / ' + $$('#stage .lslide').length + ' slides · <b>' + (nq + ne) + '</b> questions';
  $('#useek').max = Math.max(0, vis.length - 1);
}
function setRoute(q, sup){
  var keep = vis[cur];
  route = q; if(sup !== undefined) routeSup = !!sup;
  $('#routesup').checked = routeSup;
  applyLevel();
  if(view === 'slide'){
    var i = vis.indexOf(keep);
    if(i < 0) i = route ? 0 : nearest(keep);
    go(i, true);
  } else if(route && vis[0]){ typeset(vis[0]); }
}
function setLevel(v){
  var keep = vis[cur];
  lvl = v; set('lvl', v); applyLevel();
  if(view === 'slide'){ var i = vis.indexOf(keep); if(i < 0){ i = nearest(keep); } go(i, true); }
}
function nearest(item){          /* the visible item at or after a hidden one */
  var k = items.indexOf(item);
  for(var j = k; j < items.length; j++){ var i = vis.indexOf(items[j]); if(i >= 0) return i; }
  return Math.max(0, vis.length - 1);
}

/* ---------- one at a time ---------- */
function go(i, stay){
  if(!vis.length) return;
  i = Math.max(0, Math.min(vis.length - 1, i)); cur = i;
  items.forEach(function(it){ it.classList.remove('cur'); });
  var it = vis[i];
  if(view === 'slide'){
    it.classList.add('cur'); typeset(it); if(vis[i + 1]) typeset(vis[i + 1]);
    var t = it.getAttribute('data-sec') || '';
    $('#upos').innerHTML = '<b>' + (i + 1) + ' / ' + vis.length + '</b> · ' + t;
    $('#useek').value = i; $('#uprev').disabled = i === 0; $('#unext').disabled = i === vis.length - 1;
    if(!stay){ var top = stage.getBoundingClientRect().top + window.pageYOffset - (parseFloat(getComputedStyle(root).getPropertyValue('--stk')) || 0) + 8; window.scrollTo({top: Math.max(0, top), behavior: 'instant'}); }
  }
}
function setView(v){
  var keep = vis[cur] || null;
  view = v; set('view', v);
  document.body.classList.toggle('ult-slide', v === 'slide');
  $$('[data-view]').forEach(function(b){ b.classList.toggle('on', b.getAttribute('data-view') === v); });
  if(v === 'slide'){ var i = keep ? vis.indexOf(keep) : 0; go(i < 0 ? 0 : i); }
  else { items.forEach(function(it){ it.classList.remove('cur'); }); if(keep){ typeset(keep); } }
}

/* ---------- jumping (map, section chips, links to #id) ---------- */
function jump(id){
  var el = document.getElementById(id); if(!el) return false;
  var it = el.closest('.item') || el;
  if(it.classList.contains('rhide')) setRoute(0);           /* the target is outside the exam route: leave the route */
  if(it.classList.contains('lvlhide')){                    /* a faded square or a hidden slide: lower the depth so that it shows */
    var need = +(it.getAttribute('data-v') || 1); if(need < lvl) setLevel(need);
  }
  if(view === 'slide'){ var i = vis.indexOf(it); if(i >= 0) go(i); }
  else { typeset(it); it.scrollIntoView({block: 'start', behavior: 'instant'}); if(el !== it && el.matches && el.matches('.q, details.essay')) { /* question or essay inside an item */ el.scrollIntoView({block: 'center', behavior: 'instant'}); } }
  return true;
}
document.addEventListener('click', function(e){
  var a = e.target.closest && e.target.closest('a[href^="#"]');
  if(!a || e.metaKey || e.ctrlKey || e.shiftKey || e.button) return;
  var id = decodeURIComponent(a.getAttribute('href').slice(1));
  if(id && jump(id)){ e.preventDefault(); try{ history.replaceState(null, '', '#' + id); }catch(x){} }
});

/* ---------- language, solutions ---------- */
function setLang(l){
  if(l === 'en') root.removeAttribute('data-lec'); else root.setAttribute('data-lec', l);
  try{ if(l === 'en') localStorage.removeItem('ars:lec'); else localStorage.setItem('ars:lec', JSON.stringify(l)); }catch(e){}
  $$('[data-lang-set]').forEach(function(b){ b.classList.toggle('on', b.getAttribute('data-lang-set') === l); });
}
function curLang(){ var l = root.getAttribute('data-lec'); return l === 'both' || l === 'vi' || l === 'side' ? l : 'en'; }

/* ---------- multiple choice ---------- */
function score(item){
  var s = $('.score', item); if(!s) return;
  var qs = $$('.q', item), done = qs.filter(function(q){ return q.getAttribute('data-done'); }), ok = done.filter(function(q){ return q.classList.contains('right'); });
  s.textContent = done.length ? done.length + ' / ' + qs.length + ' answered · ' + ok.length + ' correct' : '';
}
function mark(q, i, save){
  var c = +q.getAttribute('data-c'), right = i === c, btns = $$('.opts button', q);
  q.setAttribute('data-done', '1'); q.classList.add(right ? 'right' : 'wrong');
  btns.forEach(function(b, k){ b.disabled = true; if(k === c) b.classList.add('good'); else if(k === i) b.classList.add('bad'); });
  var fb = $('.fb', q); fb.hidden = false; var ct = btns[c].textContent.replace(/^[A-D]\.\s*/, ''); $('.fbv', fb).textContent = (right ? '✔ Correct. ' : '✘ Not quite. ') + 'Answer ' + 'ABCD'.charAt(c) + ': ' + ct;
  if(save){ ans[q.getAttribute('data-id')] = i; set('ans', ans); }
  score(q.closest('.item'));
}
stage.addEventListener('click', function(e){
  var b = e.target.closest('.opts button'); if(!b) return;
  var q = b.closest('.q'); if(q.getAttribute('data-done')) return;
  mark(q, +b.getAttribute('data-i'), true);
});
function restore(){ $$('#stage .q').forEach(function(q){ var v = ans[q.getAttribute('data-id')]; if(v !== undefined && v !== null) mark(q, +v, false); }); }
function resetAnswers(){
  ans = {}; set('ans', ans);
  $$('#stage .q').forEach(function(q){
    q.removeAttribute('data-done'); q.classList.remove('right', 'wrong'); $('.fb', q).hidden = true;
    $$('.opts button', q).forEach(function(b){ b.disabled = false; b.classList.remove('good', 'bad'); });
  });
  $$('#stage .item').forEach(score);
}

/* ---------- wiring ---------- */
$$('.dbtn').forEach(function(b){ b.addEventListener('click', function(){ if(route) setRoute(0); setLevel(+b.getAttribute('data-lvl')); }); });
document.addEventListener('click', function(e){ var b = e.target.closest && e.target.closest('[data-route]'); if(b) setRoute(+b.getAttribute('data-route')); });
$('#routesup').addEventListener('change', function(){ setRoute(route, this.checked); });
$$('[data-view]').forEach(function(b){ b.addEventListener('click', function(){ setView(b.getAttribute('data-view')); }); });
$$('[data-lang-set]').forEach(function(b){ b.addEventListener('click', function(){ setLang(b.getAttribute('data-lang-set')); }); });
var allOpen = false;
$('#solall').addEventListener('click', function(){ allOpen = !allOpen; $$('#stage details.sol').forEach(function(d){ d.open = allOpen; }); $('#solall').classList.toggle('on', allOpen); });
$('#resetq').addEventListener('click', resetAnswers);
$('#uprev').addEventListener('click', function(){ go(cur - 1); });
$('#unext').addEventListener('click', function(){ go(cur + 1); });
$('#useek').addEventListener('input', function(){ go(+this.value); });
document.addEventListener('keydown', function(e){
  if(view !== 'slide' || e.metaKey || e.ctrlKey || e.altKey) return;
  var t = e.target, tag = t && t.tagName;
  if(tag === 'INPUT' || tag === 'TEXTAREA' || tag === 'SELECT' || (t && t.isContentEditable)) return;
  if(e.key === 'ArrowRight'){ go(cur + 1); e.preventDefault(); }
  else if(e.key === 'ArrowLeft'){ go(cur - 1); e.preventDefault(); }
  else if(e.key === 'Home'){ go(0); e.preventDefault(); }
  else if(e.key === 'End'){ go(vis.length - 1); e.preventDefault(); }
});
/* hide / show the controls (they are sticky and can cover the slide) */
function setMin(m){
  tb.classList.toggle('min', m); var b = $('#tbtoggle'); if(b) b.setAttribute('aria-expanded', m ? 'false' : 'true');
  set('tbmin', m); offsets();
}
if($('#tbtoggle')) $('#tbtoggle').addEventListener('click', function(){ setMin(!tb.classList.contains('min')); });
window.addEventListener('resize', offsets);

if(get('tbmin', false)) tb.classList.add('min'); if($('#tbtoggle')) $('#tbtoggle').setAttribute('aria-expanded', tb.classList.contains('min') ? 'false' : 'true');
offsets();
if(get('tbmin', null) === null && tb.classList.contains('tall')){      /* first visit on a small or zoomed window: start with the one-line strip */
  tb.classList.add('min'); if($('#tbtoggle')) $('#tbtoggle').setAttribute('aria-expanded', 'false'); offsets();
}
setLang(curLang()); restore(); $$('#stage .item').forEach(score);
applyLevel(); setView(view);
if(window.ResizeObserver && tb) new ResizeObserver(offsets).observe(tb);
if(location.hash.length > 1){ setTimeout(function(){ jump(decodeURIComponent(location.hash.slice(1))); }, 60); }
window.__ult = {setRoute: setRoute, setLevel: setLevel, setView: setView, go: go, jump: jump, state: function(){ return {lvl: lvl, view: view, cur: cur, n: vis.length, route: route}; }};
})();
