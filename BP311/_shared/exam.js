/* Mock exam: 15 multiple-choice + 3 written questions drawn from the bank, 30-minute clock, marked on submit. */
(function(){
'use strict';
var D = JSON.parse(document.getElementById('exdata').textContent), root = document.getElementById('exam');
var paper = [], chosen = {}, end = 0, timer = null;
function $(id){ return document.getElementById(id); }
function shuffle(a){ for(var i = a.length - 1; i > 0; i--){ var j = Math.floor(Math.random() * (i + 1)), t = a[i]; a[i] = a[j]; a[j] = t; } return a; }
/* take one question per topic in turn, so that a paper covers as many topics as possible */
function draw(list, n, lec){
  var g = {};
  list.forEach(function(q){ if(!lec || q.lec === lec){ (g[q.lec + q.topic] = g[q.lec + q.topic] || []).push(q); } });
  var piles = shuffle(Object.keys(g).map(function(k){ return shuffle(g[k]); })), out = [];
  while(out.length < n && piles.some(function(p){ return p.length; })) piles.forEach(function(p){ if(out.length < n && p.length) out.push(p.pop()); });
  return out;
}
function two(p, tag){ tag = tag || 'p'; return '<div class="sc en" lang="en"><span class="lab">EN</span><' + tag + '>' + p[0] + '</' + tag + '></div><div class="sc vi" lang="vi"><span class="lab">VI</span><' + tag + '>' + p[1] + '</' + tag + '></div>'; }
function start(){
  var lec = $('exlec').value; paper = draw(D.mcq, 15, lec); chosen = {};
  var essays = draw(D.essay, 3, lec);
  root.innerHTML = '<h2>Multiple choice</h2>' + paper.map(function(q, n){
    return '<div class="ex xq" data-n="' + n + '"><div class="exh">Question ' + (n + 1) + ' <span class="tag">' + q.src + '</span></div>' + two(q.q)
      + '<div class="opts">' + q.o.map(function(o, i){ return '<button type="button" class="opt" data-k="' + i + '"><b>' + 'ABCD'[i] + '.</b> ' + two(o) + '</button>'; }).join('') + '</div><div class="fb" hidden>' + two(q.why) + '</div></div>';
  }).join('') + '<h2>Written questions</h2>' + essays.map(function(q, n){
    return '<div class="ex"><div class="exh">Written ' + (n + 1) + ' <span class="tag">' + q.src + '</span></div>' + two(q.q)
      + '<textarea rows="6" aria-label="Your answer"></textarea><details class="sol"><summary>Model answer and rubric</summary>' + two(q.model)
      + '<ul>' + q.rubric.map(function(r){ return '<li>' + two(r, 'span') + '</li>'; }).join('') + '</ul></details></div>';
  }).join('');
  $('exres').textContent = ''; $('exsub').hidden = false;
  end = Date.now() + 30 * 60 * 1000; clearInterval(timer); timer = setInterval(tick, 1000); tick();
}
function tick(){
  var s = Math.max(0, Math.round((end - Date.now()) / 1000));
  $('extime').textContent = 'Time left: ' + Math.floor(s / 60) + ':' + ('0' + s % 60).slice(-2);
  if(!s) submit();
}
function submit(){
  clearInterval(timer); $('exsub').hidden = true; var ok = 0;
  [].slice.call(root.querySelectorAll('.xq')).forEach(function(box){
    var n = +box.getAttribute('data-n'), c = paper[n].c, k = chosen[n]; if(k === c) ok++;
    [].slice.call(box.querySelectorAll('.opt')).forEach(function(b, i){ b.setAttribute('data-done', '1'); b.classList.remove('picked'); if(i === c) b.classList.add('right'); else if(i === k) b.classList.add('wrong'); });
    box.querySelector('.fb').hidden = false;
  });
  $('exres').textContent = 'You answered ' + ok + ' of ' + paper.length + ' multiple-choice questions correctly.';
  $('exres').scrollIntoView({block: 'center', behavior: 'instant'});
}
root.addEventListener('click', function(e){
  var b = e.target.closest('.opt'); if(!b || b.getAttribute('data-done')) return;
  var box = b.closest('.xq'); chosen[+box.getAttribute('data-n')] = +b.getAttribute('data-k');
  [].slice.call(box.querySelectorAll('.opt')).forEach(function(x){ x.classList.toggle('picked', x === b); });
});
$('exnew').addEventListener('click', start);
$('exsub').addEventListener('click', submit);
})();
