/* Lecture walkthrough pages: language (EN / EN+VI / VI), side by side or stacked, English or Vietnamese first, open or close every solution,
   solutions open when printing, and a slide viewer (click a slide picture -> full screen, previous / next with buttons, arrow keys or swipe). */
(function(){
'use strict';
var root = document.documentElement;
function store(k, v){ try{ localStorage.setItem(k, v); }catch(e){} }
function mark(lang){
  [].forEach.call(document.querySelectorAll('[data-lang-set]'), function(b){ b.classList.toggle('on', b.getAttribute('data-lang-set') === lang); });
  var s = document.getElementById('splitbtn'), o = document.getElementById('orderbtn');
  if(s) s.classList.toggle('on', root.getAttribute('data-split') === 'side');
  if(o) o.classList.toggle('on', root.getAttribute('data-order') === 'vi-en');
}
function setLang(lang){ root.setAttribute('data-lang', lang); store('oo:lang', JSON.stringify(lang)); mark(lang); }
function applyOrder(order){            /* move the real nodes: works for side-by-side and stacked alike, and can be repeated */
  [].forEach.call(document.querySelectorAll('.sc.en'), function(en){
    var next = en.nextElementSibling, prev = en.previousElementSibling;
    var vi = (next && next.classList.contains('vi')) ? next : ((prev && prev.classList.contains('vi')) ? prev : null);
    if(!vi) return;
    if(order === 'vi-en') en.parentNode.insertBefore(vi, en); else en.parentNode.insertBefore(en, vi);
  });
}
function sols(){ return [].slice.call(document.querySelectorAll('details.sol')); }
function openAll(open){ sols().forEach(function(d){ if(open) d.setAttribute('open', ''); else d.removeAttribute('open'); }); }

function initViewer(){
  var pics = [].slice.call(document.querySelectorAll('a.lpic')), N = pics.length;
  if(!N) return;
  var box = null, img, cap, cnt, prev, next, fs, open = null, cur = 0, start = 0, lastFocus = null, tx = null, ty = null;
  function el(tag, cls, label, text){ var e = document.createElement(tag); e.className = cls; if(label){ e.setAttribute('aria-label', label); e.title = label; } if(text) e.textContent = text; if(tag === 'button') e.type = 'button'; return e; }
  function build(){
    box = el('div', 'lbx'); box.setAttribute('role', 'dialog'); box.setAttribute('aria-modal', 'true'); box.setAttribute('aria-label', 'Slide viewer'); box.hidden = true; box.tabIndex = -1;
    var top = el('div', 'lbx-top'); cap = el('span', 'lbx-cap'); cnt = el('span', 'lbx-cnt'); cnt.setAttribute('aria-live', 'polite');
    fs = el('button', 'lbx-btn lbx-fs', 'Full screen (F)', '⛶');
    open = el('a', 'lbx-btn lbx-new', 'Open the picture in a new tab', '↗'); open.target = '_blank'; open.rel = 'noopener';
    var x = el('button', 'lbx-btn lbx-x', 'Close (Esc)', '✕');
    top.appendChild(cap); top.appendChild(cnt); if(box.requestFullscreen || box.webkitRequestFullscreen) top.appendChild(fs); top.appendChild(open); top.appendChild(x);
    var stage = el('div', 'lbx-stage'); img = el('img', 'lbx-img'); img.alt = '';
    prev = el('button', 'lbx-nav lbx-prev', 'Previous slide (←)', '‹'); next = el('button', 'lbx-nav lbx-next', 'Next slide (→)', '›');
    stage.appendChild(prev); stage.appendChild(img); stage.appendChild(next);
    box.appendChild(top); box.appendChild(stage); document.body.appendChild(box);
    prev.addEventListener('click', function(){ go(cur - 1); }); next.addEventListener('click', function(){ go(cur + 1); }); img.addEventListener('click', function(){ go(cur + 1); });
    x.addEventListener('click', close); fs.addEventListener('click', toggleFs);
    stage.addEventListener('click', function(e){ if(e.target === stage) close(); });
    stage.addEventListener('touchstart', function(e){ var t = e.changedTouches[0]; tx = t.clientX; ty = t.clientY; }, {passive: true});
    stage.addEventListener('touchend', function(e){ if(tx === null) return; var t = e.changedTouches[0], dx = t.clientX - tx, dy = t.clientY - ty; tx = null; if(Math.abs(dx) > 50 && Math.abs(dx) > 1.5 * Math.abs(dy)) go(cur + (dx < 0 ? 1 : -1)); }, {passive: true});
  }
  function load(i){ if(i >= 0 && i < N){ var im = new Image(); im.src = pics[i].getAttribute('href'); } }
  function go(i){
    if(i < 0 || i >= N) return;
    cur = i; var a = pics[i], pic = a.querySelector('img');
    img.src = a.getAttribute('href'); img.alt = pic ? pic.alt : ''; cap.textContent = pic ? pic.alt : ''; cnt.textContent = (i + 1) + ' / ' + N; open.href = a.getAttribute('href');
    prev.disabled = i === 0; next.disabled = i === N - 1; load(i + 1); load(i - 1);
  }
  function show(i){ if(!box) build(); lastFocus = document.activeElement; start = i; document.body.style.overflow = 'hidden'; box.hidden = false; go(i); box.focus(); }
  function close(){
    if(!box || box.hidden) return;
    if(document.fullscreenElement && document.exitFullscreen){ try{ document.exitFullscreen(); }catch(e){} }
    box.hidden = true; document.body.style.overflow = '';
    if(cur !== start) pics[cur].scrollIntoView({block: 'center'});
    if(lastFocus && lastFocus.focus){ try{ lastFocus.focus({preventScroll: true}); }catch(e){} }
  }
  function toggleFs(){
    try{
      if(document.fullscreenElement || document.webkitFullscreenElement){ (document.exitFullscreen || document.webkitExitFullscreen).call(document); }
      else (box.requestFullscreen || box.webkitRequestFullscreen).call(box);
    }catch(e){}
  }
  pics.forEach(function(a, i){
    a.title = 'Click to view the slides full screen (← → to move)';
    a.addEventListener('click', function(e){ if(e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return; e.preventDefault(); show(i); });
  });
  document.addEventListener('keydown', function(e){
    if(!box || box.hidden || e.metaKey || e.ctrlKey || e.altKey) return;
    var k = e.key, used = true;
    if(k === 'ArrowRight' || k === 'PageDown' || (k === ' ' && !/^(BUTTON|A)$/.test(document.activeElement.tagName))) go(cur + 1);
    else if(k === 'ArrowLeft' || k === 'PageUp') go(cur - 1);
    else if(k === 'Home') go(0);
    else if(k === 'End') go(N - 1);
    else if(k === 'Escape') close();
    else if((k === 'f' || k === 'F') && (box.requestFullscreen || box.webkitRequestFullscreen)) toggleFs();
    else if(k === 'Tab'){
      var f = [].filter.call(box.querySelectorAll('button,a[href]'), function(b){ return !b.disabled; }), first = f[0], last = f[f.length - 1];
      if(e.shiftKey && (document.activeElement === first || document.activeElement === box)){ last.focus(); } else if(!e.shiftKey && document.activeElement === last){ first.focus(); } else used = document.activeElement !== box ? false : (first.focus(), true);
    } else used = false;
    if(used) e.preventDefault();
  });
}

document.addEventListener('DOMContentLoaded', function(){
  initViewer();
  if(root.getAttribute('data-order') === 'vi-en') applyOrder('vi-en');
  mark(root.getAttribute('data-lang') || 'both');
  [].forEach.call(document.querySelectorAll('[data-lang-set]'), function(b){ b.addEventListener('click', function(){ setLang(b.getAttribute('data-lang-set')); }); });
  var sb = document.getElementById('splitbtn'), ob = document.getElementById('orderbtn');
  function ensureBoth(){ if(root.getAttribute('data-lang') !== 'both') setLang('both'); }
  if(sb) sb.addEventListener('click', function(){ ensureBoth(); var side = root.getAttribute('data-split') === 'side'; if(side) root.removeAttribute('data-split'); else root.setAttribute('data-split', 'side'); store('oo:split', side ? 'stack' : 'side'); mark('both'); });
  if(ob) ob.addEventListener('click', function(){ ensureBoth(); var vf = root.getAttribute('data-order') === 'vi-en'; if(vf){ root.removeAttribute('data-order'); applyOrder('en-vi'); } else { root.setAttribute('data-order', 'vi-en'); applyOrder('vi-en'); } store('oo:order', vf ? 'en-vi' : 'vi-en'); mark('both'); });
  var all = document.getElementById('solall');
  if(all) all.addEventListener('click', function(){ openAll(sols().some(function(d){ return !d.open; })); });
  if(location.hash){ var t = document.querySelector(location.hash.replace(/[^#\w-]/g, '')); if(t){ var d = t.closest && t.closest('details'); if(d) d.setAttribute('open', ''); } }
});
window.addEventListener('beforeprint', function(){ openAll(true); });
})();
