/* Ultimate deck (RSA: Meteorological Aspects): all 6 lectures as one page, built by
   build/ultimate.py. Ported from the sibling ARS project's templates/ultimate-deck/ultimate.js
   (build-complete-self-study-system skill, reference 24), with the exam-question "route" filter
   removed -- RSA keeps no archived real exam (24.8), so the depth filter and the two views are
   the only sequence-wide controls; the question map groups the lecturer's own in-slide
   questions by topic instead of 8 numbered exam questions, so there is nothing to "route" by.
   - depth filter: keep only the slides at or above 3 / 2 / 1 stars (class 'lvlhide', not removed
     from the DOM, so a hidden slide's own id still resolves for jump());
   - two views of the SAME sequence: scroll (everything on one page) and one item at a time
     (arrow keys, bottom progress bar);
   - language switch uses the SAME localStorage key as the rest of the site (rsa:lec, see
     _shared/lectures.js) so a choice made here also applies on the per-lecture walkthrough
     pages, and vice versa;
   - the page itself never scrolls on its own except when you move to another item or jump --
     every intentional jump uses behavior:'instant', never 'smooth' (see reference 24.6: smooth
     scroll fights a programmatic scrollIntoView/scrollTo and can take tens of seconds). */
(function(){
'use strict';
var root = document.documentElement, P = 'rsa:ult:';
function $(s, c){ return (c || document).querySelector(s); }
function $$(s, c){ return [].slice.call((c || document).querySelectorAll(s)); }
function get(k, d){ try{ var v = localStorage.getItem(P + k); return v === null ? d : JSON.parse(v); }catch(e){ return d; } }
function set(k, v){ try{ localStorage.setItem(P + k, JSON.stringify(v)); }catch(e){} }

var stage = $('#stage'), tb = $('#tb'), items = $$('#stage > .item');
var lvl = get('lvl', 1), view = get('view', 'scroll'), vis = [], cur = 0;
if([1, 2, 3].indexOf(lvl) < 0) lvl = 1;
if(view !== 'slide') view = 'scroll';

/* ---------- sticky offsets: --hh = header height, --stk = header + toolbar height ---------- */
function offsets(){
  var h = $('header.top'), hh = 0;
  if(h && getComputedStyle(h).position === 'sticky') hh = h.offsetHeight;
  if(tb){                                  /* a full toolbar taller than 120px (or 20% of a short
                                               window) would cover the slide: it starts collapsed
                                               to one line, and when opened scrolls inside its own
                                               box (max 75% of the window) so its hide button never
                                               scrolls off screen */
    tb.classList.remove('tall');
    if(!tb.classList.contains('min') && tb.offsetHeight > Math.min(120, window.innerHeight * 0.2)) tb.classList.add('tall');
  }
  var sticky = tb && getComputedStyle(tb).position === 'sticky';
  root.style.setProperty('--hh', hh + 'px');
  root.style.setProperty('--stk', (hh + (sticky ? tb.offsetHeight : 0) + 8) + 'px');
}

/* ---------- maths (KaTeX), only for the items near view: this site currently has no formula
   in any lecture's narration, but katex is already loaded on every lecture page (auto-render),
   so this stays wired for whenever a formula is added, gated the same cheap way as ARS's deck */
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

/* ---------- depth filter ---------- */
function applyLevel(){
  $$('#stage [data-v]').forEach(function(el){ el.classList.toggle('lvlhide', +el.getAttribute('data-v') < lvl); });
  $$('#map .cell').forEach(function(c){ c.classList.toggle('off', +c.getAttribute('data-v') < lvl); });
  $$('.dbtn').forEach(function(b){
    var on = +b.getAttribute('data-lvl') === lvl;
    b.classList.toggle('on', on); b.setAttribute('aria-pressed', on ? 'true' : 'false');
  });
  vis = items.filter(function(it){ return !it.classList.contains('lvlhide'); });
  var ns = $$('#stage .lslide:not(.lvlhide)').length;
  $('#shown').innerHTML = '<b>' + ns + '</b> / ' + $$('#stage .lslide').length + ' slides';
  $('#useek').max = Math.max(0, vis.length - 1);
}
function setLevel(v){
  var keep = vis[cur];
  lvl = v; set('lvl', v); applyLevel();
  if(view === 'slide'){ var i = vis.indexOf(keep); if(i < 0) i = nearest(keep); go(i, true); }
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
    $('#upos').innerHTML = '<b>' + (i + 1) + ' / ' + vis.length + '</b> &middot; ' + t;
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

/* ---------- jumping (minimap squares, section/lecture chips, map-section links, any #id) ---------- */
function jump(id){
  var el = document.getElementById(id); if(!el) return false;
  var it = el.closest('.item') || el;
  if(it.classList.contains('lvlhide')){                    /* a faded square or a hidden slide: lower the depth so that it shows */
    var need = +(it.getAttribute('data-v') || 1); if(need < lvl) setLevel(need);
  }
  if(view === 'slide'){ var i = vis.indexOf(it); if(i >= 0) go(i); }
  else {
    typeset(it); it.scrollIntoView({block: 'start', behavior: 'instant'});
    if(el !== it){ el.scrollIntoView({block: 'center', behavior: 'instant'}); }   /* a question inside a map topic */
  }
  return true;
}
document.addEventListener('click', function(e){
  var a = e.target.closest && e.target.closest('a[href^="#"]');
  if(!a || e.metaKey || e.ctrlKey || e.shiftKey || e.button) return;
  var id = decodeURIComponent(a.getAttribute('href').slice(1));
  if(id && jump(id)){ e.preventDefault(); try{ history.replaceState(null, '', '#' + id); }catch(x){} }
});

/* ---------- language (shared key with _shared/lectures.js: rsa:lec) ---------- */
function setLang(l){
  if(l === 'en') root.removeAttribute('data-lec'); else root.setAttribute('data-lec', l);
  try{ if(l === 'en') localStorage.removeItem('rsa:lec'); else localStorage.setItem('rsa:lec', JSON.stringify(l)); }catch(e){}
  $$('[data-lang-set]').forEach(function(b){ b.classList.toggle('on', b.getAttribute('data-lang-set') === l); });
}
function curLang(){ var l = root.getAttribute('data-lec'); return l === 'both' || l === 'vi' || l === 'side' ? l : 'en'; }

/* ---------- wiring ---------- */
$$('.dbtn').forEach(function(b){ b.addEventListener('click', function(){ setLevel(+b.getAttribute('data-lvl')); }); });
$$('[data-view]').forEach(function(b){ b.addEventListener('click', function(){ setView(b.getAttribute('data-view')); }); });
$$('[data-lang-set]').forEach(function(b){ b.addEventListener('click', function(){ setLang(b.getAttribute('data-lang-set')); }); });
/* id is 'usolall', not 'solall', so this does not also collide with _shared/lectures.js's own
   #solall click listener (same page also loads lectures.js, for its slide-picture lightbox) --
   two listeners toggling the SAME details.sol elements on the SAME click would cancel out. */
var allOpen = false;
$('#usolall').addEventListener('click', function(){ allOpen = !allOpen; $$('#stage details.sol').forEach(function(d){ d.open = allOpen; }); $('#usolall').classList.toggle('on', allOpen); });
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

if(get('tbmin', false)) tb.classList.add('min');
if($('#tbtoggle')) $('#tbtoggle').setAttribute('aria-expanded', tb.classList.contains('min') ? 'false' : 'true');
offsets();
if(get('tbmin', null) === null && tb.classList.contains('tall')){      /* first visit on a small or zoomed window: start with the one-line strip */
  tb.classList.add('min'); if($('#tbtoggle')) $('#tbtoggle').setAttribute('aria-expanded', 'false'); offsets();
}
setLang(curLang());
applyLevel(); setView(view);
if(window.ResizeObserver && tb) new ResizeObserver(offsets).observe(tb);
if(location.hash.length > 1){ setTimeout(function(){ jump(decodeURIComponent(location.hash.slice(1))); }, 60); }
window.__ult = {setLevel: setLevel, setView: setView, go: go, jump: jump, state: function(){ return {lvl: lvl, view: view, cur: cur, n: vis.length}; }};
})();
