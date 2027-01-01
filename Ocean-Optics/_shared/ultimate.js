/* Ocean Optics Ultimate deck: depth filter, scroll / one-slide views, jumps, collapsible toolbar.
   Language buttons and the slide viewer come from walk.js (shared keys oo:lang, oo:split, oo:order).
   The page never scrolls by itself; every intentional jump uses behavior:'instant'. */
(function(){
'use strict';
var root = document.documentElement, P = 'oo:ult:';
function $(s){ return document.querySelector(s); }
function $$(s){ return [].slice.call(document.querySelectorAll(s)); }
function get(k, d){ try{ var v = localStorage.getItem(P + k); return v === null ? d : JSON.parse(v); }catch(e){ return d; } }
function set(k, v){ try{ localStorage.setItem(P + k, JSON.stringify(v)); }catch(e){} }

var stage = $('#stage'), tb = $('#tb'), items = $$('#stage > .item'), total = $$('#stage .lslide').length;
var lvl = get('lvl', 1), view = get('view', 'scroll'), vis = [], cur = 0, back = null;
if([1, 2, 3].indexOf(lvl) < 0) lvl = 1;
if(view !== 'slide') view = 'scroll';

/* --stk = room a jump target must leave for the sticky toolbar. A full toolbar taller than 120px
   (or a fifth of the window) is not sticky at all, so it can never sit on top of a slide. */
function offsets(){
  tb.classList.remove('tall');
  if(!tb.classList.contains('min') && tb.offsetHeight > Math.min(120, window.innerHeight * 0.2)) tb.classList.add('tall');
  var sticky = getComputedStyle(tb).position === 'sticky';
  root.style.setProperty('--stk', ((sticky ? tb.offsetHeight : 0) + 8) + 'px');
}
function stk(){ return parseFloat(getComputedStyle(root).getPropertyValue('--stk')) || 0; }
function scrollToY(y){ window.scrollTo({top: Math.max(0, y), behavior: 'instant'}); }
function docTop(el){ return el.getBoundingClientRect().top + window.pageYOffset; }

/* ---- depth filter ---- */
function applyLevel(){
  items.forEach(function(el){ el.classList.toggle('lvlhide', +el.getAttribute('data-v') < lvl); });
  $$('#map .cell').forEach(function(c){ c.classList.toggle('off', +c.getAttribute('data-v') < lvl); });
  $$('.dbtn').forEach(function(b){
    var on = +b.getAttribute('data-lvl') === lvl;
    b.classList.toggle('on', on); b.setAttribute('aria-pressed', on ? 'true' : 'false');
  });
  vis = items.filter(function(it){ return !it.classList.contains('lvlhide'); });
  $('#shown').innerHTML = '<b>' + $$('#stage .lslide:not(.lvlhide)').length + '</b> / ' + total + ' slides';
  $('#useek').max = Math.max(0, vis.length - 1);
}
function nearest(item){                       /* the visible item at or after a hidden one */
  for(var j = items.indexOf(item); j >= 0 && j < items.length; j++){ var i = vis.indexOf(items[j]); if(i >= 0) return i; }
  return Math.max(0, vis.length - 1);
}
/* the item under the toolbar, so a filter change in scroll view keeps the reader's place */
function reading(){
  var y = stk() + 4;
  for(var i = 0; i < vis.length; i++){ var r = vis[i].getBoundingClientRect(); if(r.bottom > y) return vis[i]; }
  return null;
}
function setLevel(v){
  var keep = view === 'slide' ? vis[cur] : reading();
  var scrolled = view === 'scroll' && keep && keep !== items[0] && keep.getBoundingClientRect().top < stk() + 4;
  lvl = v; set('lvl', v); applyLevel();
  if(view === 'slide'){ var i = vis.indexOf(keep); go(i < 0 ? nearest(keep) : i, true); }
  else if(scrolled){ scrollToY(docTop(vis[nearest(keep)]) - stk()); }
}

/* ---- one at a time ---- */
function go(i, stay){
  if(!vis.length) return;
  cur = i = Math.max(0, Math.min(vis.length - 1, i));
  items.forEach(function(it){ it.classList.remove('cur'); });
  var it = vis[i];
  it.classList.add('cur');
  $('#upos').innerHTML = '<b>' + (i + 1) + ' / ' + vis.length + '</b> &middot; ' + it.getAttribute('data-sec');
  $('#useek').value = i; $('#uprev').disabled = i === 0; $('#unext').disabled = i === vis.length - 1;
  if(!stay) scrollToY(docTop(stage) - stk() + 4);
}
function setView(v, initial){
  var keep = initial ? null : (view === 'slide' ? vis[cur] : reading());
  view = v; set('view', v);
  document.body.classList.toggle('ult-slide', v === 'slide');
  $$('[data-view]').forEach(function(b){ b.classList.toggle('on', b.getAttribute('data-view') === v); });
  if(v === 'slide'){ var i = keep ? vis.indexOf(keep) : 0; go(i < 0 ? 0 : i, initial); }
  else {
    items.forEach(function(it){ it.classList.remove('cur'); });
    if(keep && keep !== items[0]) scrollToY(docTop(keep) - stk());
  }
}

/* ---- jumping (minimap, question map chips, lecture links, any #id) ---- */
function jump(id){
  var el = document.getElementById(id); if(!el) return false;
  var it = el.closest('#stage > .item');
  if(!it) return false;
  if(it.classList.contains('lvlhide')) setLevel(+it.getAttribute('data-v'));   /* lower the depth so it shows */
  if(view === 'slide'){ var i = vis.indexOf(it); if(i >= 0) go(i); }
  for(var p = el; p && p !== it; p = p.parentElement){ if(p.tagName === 'DETAILS') p.open = true; }
  if(el !== it || view === 'scroll') scrollToY(docTop(el) - stk());
  return true;
}
document.addEventListener('click', function(e){
  var a = e.target.closest && e.target.closest('a[href^="#"]');
  if(!a || e.metaKey || e.ctrlKey || e.shiftKey || e.button) return;
  var id = decodeURIComponent(a.getAttribute('href').slice(1));
  if(id && jump(id)){ e.preventDefault(); try{ history.replaceState(null, '', '#' + id); }catch(x){} }
});

/* ---- controls ---- */
$$('.dbtn').forEach(function(b){ b.addEventListener('click', function(){ setLevel(+b.getAttribute('data-lvl')); }); });
$$('[data-view]').forEach(function(b){ b.addEventListener('click', function(){ setView(b.getAttribute('data-view')); }); });
var allOpen = $$('#stage details.sol').every(function(d){ return d.open; });   /* answers are open by default */
$('#usolall').classList.toggle('on', allOpen);
$('#usolall').addEventListener('click', function(){       /* not #solall: walk.js owns that id */
  allOpen = !allOpen; $$('#stage details.sol, #stage details.qlist').forEach(function(d){ d.open = allOpen; });
  this.classList.toggle('on', allOpen);
});
$('#uprev').addEventListener('click', function(){ go(cur - 1); });
$('#unext').addEventListener('click', function(){ go(cur + 1); });
$('#useek').addEventListener('input', function(){ go(+this.value); });
document.addEventListener('keydown', function(e){
  if(view !== 'slide' || e.defaultPrevented || e.metaKey || e.ctrlKey || e.altKey || e.shiftKey) return;
  if($('.lbx:not([hidden])')) return;                     /* the slide viewer has its own arrows */
  var t = e.target, tag = t && t.tagName;
  if(tag === 'INPUT' || tag === 'TEXTAREA' || tag === 'SELECT' || (t && t.isContentEditable)) return;
  if(e.key === 'ArrowRight') go(cur + 1);
  else if(e.key === 'ArrowLeft') go(cur - 1);
  else if(e.key === 'Home') go(0);
  else if(e.key === 'End') go(vis.length - 1);
  else return;
  e.preventDefault();
});

/* hide / show the controls. Opening a tall (non-sticky) toolbar from further down goes to it,
   and hiding it again returns to where the reader was. */
function setMin(m, save){
  var y = window.pageYOffset, oldStk = stk();
  /* an item that starts just under the toolbar must still do so after the toolbar changes height */
  var keep = save && view === 'scroll' ? reading() : null, oldTop = keep ? keep.getBoundingClientRect().top : 0;
  tb.classList.toggle('min', m); tb.scrollLeft = 0;
  $('#tbtoggle').setAttribute('aria-expanded', m ? 'false' : 'true');
  if(save) set('tbmin', m);
  offsets();
  if(!save) return;
  if(!m && tb.classList.contains('tall') && tb.getBoundingClientRect().bottom < 0){ back = y; scrollToY(docTop(tb) - 8); }
  else if(m && back !== null){ scrollToY(back); back = null; }
  else if(keep && oldTop >= oldStk - 4 && oldTop < oldStk + 120 && keep !== items[0]){ scrollToY(docTop(keep) - (oldTop + stk() - oldStk)); }
}
$('#tbtoggle').addEventListener('click', function(){ setMin(!tb.classList.contains('min'), true); });
window.addEventListener('resize', offsets);

var saved = get('tbmin', null);
setMin(!!saved, false);
if(saved === null && tb.classList.contains('tall')) setMin(true, false);   /* small or zoomed window */
applyLevel(); setView(view, true);
if(window.ResizeObserver) new ResizeObserver(offsets).observe(tb);
if(location.hash.length > 1) setTimeout(function(){ jump(decodeURIComponent(location.hash.slice(1))); }, 60);
window.__ult = {setLevel: setLevel, setView: setView, go: go, jump: jump, state: function(){ return {lvl: lvl, view: view, cur: cur, n: vis.length}; }};
})();
