/* Ocean Optics podcast: one mp3 per lecture and language, slide picture and script synchronised by the timing files, a checkpoint (questions of the banks) after each session. No backend. */
(function(){
'use strict';
var root = document.getElementById('pod'); if(!root) return;
var KEY = 'oo:pod', D = {parts: [], bank: {}, pics: {}}, st = load(), P, T = null, audio = new Audio(), lang = st.lang || 'en', pi = 0, last = 0, shown = {}, cueN = 0, lineI = -1, quizOpen = false;
audio.preload = 'metadata';
function load(){ try{ return JSON.parse(localStorage.getItem(KEY) || '{}'); }catch(e){ return {}; } }
function save(){ try{ st.lang = lang; localStorage.setItem(KEY, JSON.stringify(st)); }catch(e){} }
function el(tag, cls, txt){ var e = document.createElement(tag); if(cls) e.className = cls; if(txt !== undefined) e.textContent = txt; return e; }
function fmt(s){ s = Math.max(0, Math.floor(s)); var m = Math.floor(s / 60); return m + ':' + ('0' + (s % 60)).slice(-2); }
function get(u){ return fetch(u).then(function(r){ if(!r.ok) throw new Error(u); return r.json(); }); }
var U = {};   /* interface nodes */

function build(){
  root.innerHTML = '';
  var top = el('div', 'pd-top');
  U.sel = el('select', 'pd-sel'); D.parts.forEach(function(p, i){ var o = el('option', null, p.label + ' · ' + p.title[0]); o.value = i; U.sel.appendChild(o); });
  U.sel.onchange = function(){ goPart(+U.sel.value, 0, false); };
  var lb = el('span', 'pd-lang'); ['en', 'vi'].forEach(function(l){ var b = el('button', null, l.toUpperCase()); b.type = 'button'; b.dataset.l = l; b.onclick = function(){ setLang(l); }; lb.appendChild(b); U.lb = lb; });
  top.appendChild(U.sel); top.appendChild(lb); root.appendChild(top);
  var main = el('div', 'pd-main'), left = el('div', 'pd-left'), right = el('div', 'pd-right');
  U.img = el('img', 'pd-img'); U.img.alt = 'Slide'; U.cap = el('div', 'pd-cap'); left.appendChild(U.img); left.appendChild(U.cap);
  var bar = el('div', 'pd-bar'); U.seek = el('input'); U.seek.type = 'range'; U.seek.min = 0; U.seek.max = 1000; U.seek.value = 0; U.seek.className = 'pd-seek'; U.ticks = el('div', 'pd-ticks');
  var wrap = el('div', 'pd-seekwrap'); wrap.appendChild(U.ticks); wrap.appendChild(U.seek); bar.appendChild(wrap); U.time = el('div', 'pd-time', '0:00 / 0:00'); bar.appendChild(U.time); left.appendChild(bar);
  var c = el('div', 'pd-ctl');
  function btn(t, title, f, id){ var b = el('button', null, t); b.type = 'button'; b.title = title; b.onclick = f; if(id) b.id = id; c.appendChild(b); return b; }
  btn('⏮', 'Previous session', function(){ gotoSession(curSession() - 1); }, 'pd-prev'); btn('−10', 'Back 10 s', function(){ audio.currentTime = Math.max(0, audio.currentTime - 10); }, 'pd-b10');
  U.play = btn('▶', 'Play / pause (space)', toggle, 'pd-play'); btn('+10', 'Forward 10 s', function(){ audio.currentTime = Math.min(audio.duration || 1e9, audio.currentTime + 10); }, 'pd-f10'); btn('⏭', 'Next session', function(){ gotoSession(curSession() + 1); }, 'pd-next');
  var sp = el('label', 'pd-speed', 'Speed '); U.sp = el('input'); U.sp.type = 'range'; U.sp.min = 0.5; U.sp.max = 2.5; U.sp.step = 0.05; U.sp.value = st.speed || 1; U.spv = el('b', null, ''); U.sp.oninput = function(){ audio.playbackRate = +U.sp.value; U.spv.textContent = (+U.sp.value).toFixed(2) + '×'; st.speed = +U.sp.value; save(); };
  sp.appendChild(U.sp); sp.appendChild(U.spv); c.appendChild(sp); left.appendChild(c);
  var tabs = el('div', 'pd-tabs'); U.t1 = el('button', 'on', 'Script'); U.t2 = el('button', null, 'Parts and sessions'); [U.t1, U.t2].forEach(function(b){ b.type = 'button'; tabs.appendChild(b); });
  U.lines = el('div', 'pd-lines'); U.list = el('div', 'pd-list'); U.list.hidden = true;
  U.t1.onclick = function(){ U.t1.className = 'on'; U.t2.className = ''; U.lines.hidden = false; U.list.hidden = true; }; U.t2.onclick = function(){ U.t2.className = 'on'; U.t1.className = ''; U.lines.hidden = true; U.list.hidden = false; renderList(); };
  right.appendChild(tabs); right.appendChild(U.lines); right.appendChild(U.list); main.appendChild(left); main.appendChild(right); root.appendChild(main);
  U.modal = el('div', 'pd-modal'); U.modal.hidden = true; document.body.appendChild(U.modal);
  U.seek.oninput = function(){ if(audio.duration) audio.currentTime = U.seek.value / 1000 * audio.duration; };
  U.sp.oninput();
  audio.addEventListener('timeupdate', tick); audio.addEventListener('play', function(){ U.play.textContent = '⏸'; }); audio.addEventListener('pause', function(){ U.play.textContent = '▶'; });
  audio.addEventListener('ended', onEnded); audio.addEventListener('loadedmetadata', drawTicks);
  document.addEventListener('keydown', function(e){ var t = e.target.tagName; if(t === 'INPUT' || t === 'SELECT' || t === 'TEXTAREA' || quizOpen) return; if(e.code === 'Space'){ e.preventDefault(); toggle(); } else if(e.key === 'ArrowRight') audio.currentTime += 10; else if(e.key === 'ArrowLeft') audio.currentTime = Math.max(0, audio.currentTime - 10); });
}
function toggle(){ if(audio.paused) audio.play().catch(function(){}); else audio.pause(); }
function setLang(l){
  var n = cueN, was = !audio.paused; lang = l; save(); var same = P.sessions;
  goPart(pi, 0, was, n);
}
function markLang(){ [].forEach.call(U.lb.querySelectorAll('button'), function(b){ b.className = b.dataset.l === lang ? 'on' : ''; }); }
function goPart(i, t0, autoplay, slideN){
  pi = i; P = D.parts[i]; U.sel.value = i; markLang(); shown = {}; last = 0;
  get('data/' + P.lid + '-' + lang + '.json').then(function(d){
    T = d; audio.src = 'audio/' + P.lid + '-' + lang + '.mp3'; audio.playbackRate = +U.sp.value;
    var start = t0 || 0; if(slideN){ var c = d.cues.filter(function(c){ return c.n === slideN; })[0]; if(c) start = c.t; }
    audio.addEventListener('loadedmetadata', function once(){ audio.removeEventListener('loadedmetadata', once); audio.currentTime = start; last = start; if(autoplay) audio.play().catch(function(){}); });
    renderLines(); drawTicks(); setSlide(d.cues.length ? (slideN && d.cues.filter(function(c){ return c.n === slideN; })[0] ? slideN : d.cues[0].n) : 0, true); renderList();
    st.part = i; save();
  });
}
function renderLines(){
  U.lines.innerHTML = ''; lineI = -1;
  T.lines.forEach(function(l, i){ var d = el('div', 'pd-line', l.s); d.dataset.i = i; d.onclick = function(){ audio.currentTime = l.t; }; U.lines.appendChild(d); });
}
function setSlide(n, force){
  if(n === cueN && !force) return; cueN = n; var u = (D.pics[P.lid] || {})[n];
  if(u){ U.img.src = u; U.img.hidden = false; } else { U.img.hidden = true; }
  U.cap.textContent = P.label + ' · slide ' + n + ' · ' + (P.title[lang === 'vi' ? 1 : 0]);
}
function curSession(){ var t = audio.currentTime; var s = P.sessions; for(var i = s.length - 1; i >= 0; i--) if(t >= s[i].t[lang][0] - 0.01) return i; return 0; }
function gotoSession(i){ i = Math.max(0, Math.min(P.sessions.length - 1, i)); audio.currentTime = P.sessions[i].t[lang][0]; last = audio.currentTime; if(audio.paused) audio.play().catch(function(){}); }
function drawTicks(){
  U.ticks.innerHTML = ''; var d = audio.duration || (P && P.dur[lang]); if(!d || !P) return;
  P.sessions.forEach(function(s){ if(!s.quiz.length) return; var t = el('i'); t.style.left = (s.t[lang][1] / d * 100) + '%'; t.title = 'Checkpoint after session ' + (s.i + 1); U.ticks.appendChild(t); });
}
function tick(){
  var t = audio.currentTime, d = audio.duration || 1; if(!T) return;
  U.seek.value = Math.round(t / d * 1000); U.time.textContent = fmt(t) + ' / ' + fmt(d);
  var cs = T.cues, c = null; for(var i = 0; i < cs.length; i++){ if(t >= cs[i].t - 0.01) c = cs[i]; else break; } if(c) setSlide(c.n);
  var L = T.lines, k = -1; for(var j = 0; j < L.length; j++){ if(L[j].t <= t + 0.01) k = j; else break; }
  if(k !== lineI){ var ls = U.lines.children; if(lineI >= 0 && ls[lineI]) ls[lineI].classList.remove('on'); if(ls[k]){ ls[k].classList.add('on'); var box = U.lines, r = ls[k].getBoundingClientRect(), b = box.getBoundingClientRect(); box.scrollBy({top: r.top - b.top - b.height / 2 + r.height / 2, behavior: 'smooth'}); } lineI = k; }
  /* checkpoint: a natural crossing of the end of a session (not a seek) */
  if(!audio.paused && t - last > 0 && t - last < 1.6){
    P.sessions.forEach(function(s){ var e = s.t[lang][1]; if(s.quiz.length && last < e && t >= e && !shown[s.i]){ shown[s.i] = 1; audio.pause(); openQuiz(s, false); } });
  }
  last = t;
}
function onEnded(){
  var s = P.sessions[P.sessions.length - 1];
  if(s.quiz.length && !shown[s.i]){ shown[s.i] = 1; openQuiz(s, true); } else afterPart();
}
function afterPart(){
  if(P.essays.length){ openEssays(); } else next();
}
function next(){ if(pi + 1 < D.parts.length) goPart(pi + 1, 0, true); }
function closeModal(){ U.modal.hidden = true; U.modal.innerHTML = ''; quizOpen = false; }
function openQuiz(s, endOfPart){
  quizOpen = true; U.modal.hidden = false; U.modal.innerHTML = '';
  var box = el('div', 'pd-box'); box.appendChild(el('h3', null, 'Checkpoint · ' + P.label + ' · session ' + (s.i + 1) + ' (slides ' + s.slides[0] + '–' + s.slides[s.slides.length - 1] + ')'));
  box.appendChild(el('p', 'muted', 'The questions are in English. Priority tags: P1 lecturers’ material, P2 textbook, P3 generated.'));
  var right = 0, done = 0, tot = s.quiz.length, sc = el('div', 'pd-score', '0 / ' + tot);
  s.quiz.forEach(function(id, qi){
    var q = D.bank[id], card = el('div', 'pd-q'); card.appendChild(el('div', 'pd-qt', (qi + 1) + '. ' + q.q));
    var tag = el('span', 'tag tier' + q.tier, 'P' + q.tier); card.firstChild.appendChild(tag);
    var fb = el('div', 'pd-fb'); fb.hidden = true; var opts = [];
    q.o.forEach(function(o, oi){ var b = el('button', 'pd-opt', 'ABCD'[oi] + '. ' + o); b.type = 'button'; opts.push(b);
      b.onclick = function(){ if(card.dataset.done) return; card.dataset.done = 1; done++; var ok = oi === q.c; if(ok) right++; b.classList.add(ok ? 'ok' : 'bad'); opts[q.c].classList.add('ok'); fb.hidden = false; fb.textContent = (ok ? '✔ Correct. ' : '✘ The answer is ' + 'ABCD'[q.c] + '. ') + q.e; sc.textContent = right + ' / ' + tot; if(done === tot){ st.scores = st.scores || {}; st.scores[P.lid + ':' + s.i] = right + '/' + tot; save(); } };
      card.appendChild(b); });
    card.appendChild(fb); box.appendChild(card);
  });
  box.appendChild(sc);
  var go = el('button', 'pd-go', 'Continue'); go.type = 'button'; go.onclick = function(){ closeModal(); if(endOfPart) afterPart(); else audio.play().catch(function(){}); }; box.appendChild(go);
  U.modal.appendChild(box);
}
function openEssays(){
  quizOpen = true; U.modal.hidden = false; U.modal.innerHTML = ''; var box = el('div', 'pd-box');
  box.appendChild(el('h3', null, 'Written practice · ' + P.label)); box.appendChild(el('p', 'muted', 'Write your answer on paper, then open the model answer.'));
  P.essays.forEach(function(id, i){ var q = D.bank[id], d = el('div', 'pd-q'); d.appendChild(el('div', 'pd-qt', (i + 1) + '. ' + q.q)); var det = el('details'); det.appendChild(el('summary', null, 'Model answer')); det.appendChild(el('p', null, q.sol)); d.appendChild(det); box.appendChild(d); });
  var go = el('button', 'pd-go', pi + 1 < D.parts.length ? 'Next lecture' : 'Close'); go.type = 'button'; go.onclick = function(){ closeModal(); next(); }; box.appendChild(go); U.modal.appendChild(box);
}
function renderList(){
  U.list.innerHTML = '';
  D.parts.forEach(function(p, i){
    var h = el('div', 'pd-part' + (i === pi ? ' on' : '')); h.appendChild(el('b', null, p.label + ' · ' + p.title[lang === 'vi' ? 1 : 0])); h.appendChild(el('span', 'muted', ' · ' + fmt(p.dur[lang]) + ' · ' + p.sessions.length + ' sessions'));
    h.onclick = function(){ goPart(i, 0, true); }; U.list.appendChild(h);
    if(i === pi) p.sessions.forEach(function(s){ var r = el('div', 'pd-sess'); var sc = (st.scores || {})[p.lid + ':' + s.i];
      r.textContent = (s.i + 1) + '. Slides ' + s.slides[0] + '–' + s.slides[s.slides.length - 1] + ' · ' + s.title[lang === 'vi' ? 1 : 0] + ' · ' + fmt(s.t[lang][0]) + (s.quiz.length ? ' · ' + s.quiz.length + ' questions' + (sc ? ' · score ' + sc : '') : '');
      r.onclick = function(){ gotoSession(s.i); }; U.list.appendChild(r); });
  });
}
Promise.all([get('data/parts.json'), get('data/bank.json'), get('data/pics.json')]).then(function(r){
  D.parts = r[0].parts; D.bank = r[1]; D.pics = r[2]; build(); P = D.parts[0]; root.dataset.ready = '1';
  goPart(Math.min(st.part || 0, D.parts.length - 1), 0, false);
  window.__pod = {audio: audio, state: function(){ return {pi: pi, lang: lang, slide: cueN, paused: audio.paused, t: audio.currentTime}; }, goPart: goPart, setLang: setLang, gotoSession: gotoSession};
}).catch(function(e){ root.textContent = 'The podcast data could not be loaded: ' + e.message; });
})();
