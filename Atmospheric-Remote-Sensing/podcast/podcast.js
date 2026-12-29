// ARS slideshow podcast (player v2): the <audio> element drives the slide, the script and the quiz checkpoints (yellow marks on the progress bar).
(function () {
  "use strict";
  var $ = function (id) { return document.getElementById(id); };
  var root = $("pod");
  if (!root) return;
  document.body.classList.add("pod-page");
  var audio = new Audio();
  audio.preload = "metadata";
  var shown = {}, PARTS = [], BANK = null, part = null, pi = 0, cues = [], sess = [], lines = [], ci = -1, li = -1, lastT = 0, seeking = false, lastSes = -1;
  var STORE = "ars:podcast";
  var prog = {};
  try { prog = JSON.parse(localStorage.getItem(STORE) || "{}"); } catch (e) { prog = {}; }
  function save() { try { localStorage.setItem(STORE, JSON.stringify(prog)); } catch (e) {} }
  function pref(k, v) { try { if (v === undefined) return localStorage.getItem("ars:pod:" + k); localStorage.setItem("ars:pod:" + k, v); } catch (e) {} return null; }
  function fmt(s) { s = Math.max(0, Math.round(s || 0)); var h = Math.floor(s / 3600), m = Math.floor((s % 3600) / 60), r = s % 60; return (h ? h + ":" + String(m).padStart(2, "0") : m) + ":" + String(r).padStart(2, "0"); }
  function el(tag, cls, txt) { var e = document.createElement(tag); if (cls) e.className = cls; if (txt != null) e.textContent = txt; return e; }
  function json(u) { return fetch(u).then(function (r) { if (!r.ok) throw new Error(u + " " + r.status); return r.json(); }); }
  var cache = {};
  function loadPartData(n) { return cache[n] ? Promise.resolve(cache[n]) : json("data/part-" + n + ".json").then(function (d) { cache[n] = d; return d; }); }

  // ---- layout: the player fills the window; only the script and the outline scroll, inside their own boxes
  function fit() {
    if (window.innerWidth <= 980) { root.style.height = ""; return; }
    var h = window.innerHeight - root.getBoundingClientRect().top - 12;
    root.style.height = Math.max(520, h) + "px";
  }
  window.addEventListener("resize", fit);
  function focusMode(on) { document.body.classList.toggle("pod-focus", on); pref("focus", on ? "1" : "0"); $("btn-focus").textContent = on ? "⛶ Show site header" : "⛶ Focus"; setTimeout(fit, 30); }
  $("btn-focus").onclick = function () { focusMode(!document.body.classList.contains("pod-focus")); };
  // centre a line inside the script box without moving the page: the browser method that scrolls into view also scrolls every ancestor, the window included
  function centreLine(elm, smooth) {
    var box = $("lyrics"); if (!elm || !box || box.clientHeight === 0) return;
    var d = elm.getBoundingClientRect().top - box.getBoundingClientRect().top - box.clientHeight / 2 + elm.offsetHeight / 2;
    box.scrollBy({ top: d, behavior: smooth ? "smooth" : "auto" });
  }
  function tab(name) {
    [].forEach.call(document.querySelectorAll(".tabs [data-tab]"), function (x) { x.classList.toggle("on", x.dataset.tab === name); });
    [].forEach.call(document.querySelectorAll("#pod-right .panel"), function (p) { p.classList.toggle("on", p.id === name); });
    if (name === "lyrics" && lines[li]) centreLine(lines[li].el, false);
  }
  [].forEach.call(document.querySelectorAll(".tabs [data-tab]"), function (b) { b.onclick = function () { tab(b.dataset.tab); }; });
  var fs = parseFloat(pref("fs") || "1.05");
  function setFs(v) { fs = Math.max(0.8, Math.min(1.8, v)); $("lyrics").style.setProperty("--lfs", fs + "rem"); pref("fs", String(fs)); }
  $("fs-minus").onclick = function () { setFs(fs - 0.1); }; $("fs-plus").onclick = function () { setFs(fs + 0.1); };

  function score(sid) { var p = prog[sid]; if (!p) return null; var ok = 0, n = 0; Object.keys(p.a || {}).forEach(function (id) { n++; if (BANK.mcq[id] && p.a[id] === BANK.mcq[id].correct) ok++; }); return { ok: ok, n: n }; }

  function renderOutline() {
    var box = $("outline-list"); box.innerHTML = "";
    PARTS.forEach(function (p, i) {
      var d = el("details", "o-part" + (p.built ? "" : " soon")); if (i === pi) d.open = true;
      var sm = el("summary", "", "Part " + p.n + " · " + p.title + (p.built ? "" : " (script in preparation)"));
      if (p.exam && p.exam.length) sm.appendChild(el("span", "stamp mini", "★ REAL EXAM " + p.exam.map(function (x) { return "Q" + x; }).join(" ")));
      d.appendChild(sm);
      if (p.built && cache[p.n]) {
        cache[p.n].sessions.forEach(function (s, k) {
          var b = el("button", "o-ses" + (i === pi && k === curSession() ? " on" : "")); b.type = "button";
          b.appendChild(el("span", "", (s.exam ? "★ " : "") + s.id + "  " + s.title));
          if (s.exam) { b.classList.add("exam"); b.appendChild(el("span", "stamp mini", s.exam === 99 ? "REAL EXAM · ALL 8" : "REAL EXAM Q" + s.exam)); }
          var sc = score(p.n + ":" + s.id), c = el("span", "sc" + (sc && sc.n >= s.quiz.length && s.quiz.length ? " done" : ""), s.quiz.length ? (sc ? sc.ok + "/" + s.quiz.length : "quiz " + s.quiz.length) : ""); b.appendChild(c);
          b.onclick = function () { goTo(i, s.t, true); tab("lyrics"); };
          d.appendChild(b);
        });
        if (cache[p.n].practice && cache[p.n].practice.length) {
          var e = el("div", "o-ess"); var a = el("a", "", "📝 End-of-part essays (" + cache[p.n].practice.length + ")"); a.href = "#"; a.onclick = function (ev) { ev.preventDefault(); goTo(i, 0, false).then(function () { openEssays(cache[p.n]); }); }; e.appendChild(a); d.appendChild(e);
        }
      } else if (p.built) {
        d.addEventListener("toggle", function () { if (d.open && !cache[p.n]) loadPartData(p.n).then(renderOutline); });
        d.appendChild(el("div", "o-ess", "Loading…"));
      }
      box.appendChild(d);
    });
  }
  function curSession() { var k = 0; for (var i = 0; i < sess.length; i++) if (sess[i].t <= audio.currentTime + 0.05) k = i; return k; }

  function drawMarks() {
    var m = $("marks"); m.innerHTML = ""; if (!part) return;
    sess.forEach(function (s, k) {
      (s.cps || []).forEach(function (c, j) {
        if (c.t >= part.duration - 1) return;   // the quiz at the very end of the part opens by itself when the audio ends
        var d = el("span", "mark" + (s.exam && j === s.cps.length - 1 ? " exam" : "") + (j < s.cps.length - 1 ? " mid" : ""));
        d.style.left = (100 * c.t / part.duration) + "%"; d.dataset.t = c.t; d.dataset.k = k;
        d.title = "Quiz · session " + s.id + " · " + c.ids.length + " question" + (c.ids.length > 1 ? "s" : "") + " (click to jump just before it)";
        d.onclick = function (ev) { ev.stopPropagation(); audio.currentTime = Math.max(0, c.t - 25); lastT = audio.currentTime; };
        m.appendChild(d);
      });
    });
    var end = el("span", "mark end"); end.style.left = "100%"; end.title = "End of the part: last quiz, then the essay questions"; m.appendChild(end);
  }

  function loadPart(i, autoplay, at) {
    if (i < 0 || i >= PARTS.length || !PARTS[i].built) return Promise.resolve(false);
    pi = i; var p = PARTS[i];
    return loadPartData(p.n).then(function (d) {
      part = d; shown = {}; cues = d.cues; sess = d.sessions; ci = -1; li = -1; lastSes = -1;
      $("part-title").textContent = "Part " + p.n + " — " + p.title; $("part-sub").textContent = p.sub;
      buildLines(); drawMarks();
      audio.src = d.audio; audio.currentTime = at || 0; lastT = at || 0;
      applyCue(0); renderOutline();
      if (autoplay) audio.play().catch(function () {});
      return true;
    });
  }
  function goTo(i, t, autoplay) {
    $("overlay-start").style.display = "none";
    if (i === pi && part) { audio.currentTime = t; lastT = t; if (autoplay) audio.play().catch(function () {}); return Promise.resolve(true); }
    return loadPart(i, autoplay, t);
  }

  function buildLines() {
    var box = $("lyrics-inner"); box.innerHTML = ""; lines = [];
    var curS = -1, heads = [];
    part.lyrics.forEach(function (l) {
      if (l.s !== curS) {
        curS = l.s; var h = el("div", "lyr-head" + (sess[l.s].exam ? " examhead" : ""), (sess[l.s].exam ? "★ REAL EXAM · LAST YEAR · " + (sess[l.s].exam === 99 ? "ALL EIGHT QUESTIONS" : "QUESTION " + sess[l.s].exam) + " — " : "") + "Session " + sess[l.s].id + " · " + sess[l.s].title); box.appendChild(h); heads.push(h);
      }
      var d = el("div", "lyr-line", l.text); d.onclick = function () { audio.currentTime = l.t; }; box.appendChild(d); lines.push({ t: l.t, el: d });
    });
    sess.forEach(function (s, k) {
      if (!s.quiz.length) return;
      var q = el("div", "lyr-quiz", "🟨 Quiz of session " + s.id + " (" + s.quiz.length + " questions) — click to answer"); q.onclick = function () { openQuiz(k, false); };
      if (heads[k + 1]) box.insertBefore(q, heads[k + 1]); else box.appendChild(q);
    });
  }
  function applyCue(i) { if (i === ci || !cues[i]) return; ci = i; $("slide-img").src = cues[i].img; }
  function applyLine(i) {
    if (i === li || !lines[i]) return;
    if (lines[li]) lines[li].el.classList.remove("active");
    li = i; lines[i].el.classList.add("active"); centreLine(lines[i].el, true);
  }
  function idx(arr, t) { var lo = 0, hi = arr.length - 1, r = 0; while (lo <= hi) { var m = (lo + hi) >> 1; if (arr[m].t <= t) { r = m; lo = m + 1; } else hi = m - 1; } return r; }

  function onTime() {
    var t = audio.currentTime;
    if (cues.length) applyCue(idx(cues, t));
    if (lines.length) applyLine(idx(lines, t));
    if (!seeking) { seek.max = Math.floor(audio.duration || 0); seek.value = Math.floor(t); }
    $("time").textContent = fmt(t) + " / " + fmt(audio.duration);
    if (sess.length) {
      var cs = curSession(); $("caption").textContent = "Session " + sess[cs].id + " · " + sess[cs].title;
      if (cs !== lastSes) { lastSes = cs; renderOutline(); }
    }
    // a yellow mark reached while playing: stop and ask (the very end of the part is handled by the 'ended' event)
    if ($("autoquiz").checked && !audio.paused && sess.length && !$("quiz-overlay")) {
      outer: for (var k = 0; k < sess.length; k++) {
        var cps = sess[k].cps || [];
        for (var j = 0; j < cps.length; j++) {
          if (cps[j].t >= part.duration - 1) continue;
          if (lastT < cps[j].t && t >= cps[j].t && t - lastT < 2.5) { audio.pause(); shown[k + ":" + j] = true; openQuiz(k, true, j); break outer; }
        }
      }
    }
    lastT = t;
  }

  function overlay(title, build, onClose, foot) {
    var old = $("quiz-overlay"); if (old) old.remove();
    var o = el("div"); o.id = "quiz-overlay"; var box = el("div"); box.id = "quiz-box"; o.appendChild(box);
    var h = el("div", "quiz-header"); h.appendChild(el("span", "", title)); var x = el("button", "quiz-close", "✕"); x.type = "button"; x.setAttribute("aria-label", "Close"); h.appendChild(x); box.appendChild(h);
    var body = el("div", "quiz-body"); box.appendChild(body); build(body);
    var f = el("div", "quiz-foot"); var info = el("span", "", ""); info.id = "quiz-info"; f.appendChild(info); var go = el("button", "btn", foot || "Continue ▶"); go.type = "button"; f.appendChild(go); box.appendChild(f);
    function close() { o.remove(); if (onClose) onClose(); }
    x.onclick = close; go.onclick = close; document.body.appendChild(o);
    return o;
  }
  function openQuiz(k, resume, cpi) {
    var s = sess[k], key = part.n + ":" + s.id; prog[key] = prog[key] || { a: {} };
    var cps = s.cps || [], cp = (cpi == null) ? null : cps[cpi], ids = cp ? cp.ids : s.quiz;
    var finalPoint = cp == null || cpi === cps.length - 1;
    function upd() { var sc = score(key); $("quiz-info").textContent = "Session score: " + (sc ? sc.ok : 0) + " correct of " + (sc ? sc.n : 0) + " answered (" + s.quiz.length + " in this session)"; }
    overlay("🟨 Session " + s.id + " quiz" + (cp && cps.length > 1 ? " (" + (cpi + 1) + "/" + cps.length + ")" : "") + " — " + s.title, function (body) {
      if (s.exam && finalPoint) {
        (s.exam === 99 ? [1, 2, 3, 4, 5, 6, 7, 8] : [s.exam]).forEach(function (n) {
          var ex = BANK.essays["EX" + n], eb = el("div", "quiz-q exam-q"), ep = el("p", "quiz-qtext"); ep.appendChild(el("span", "stamp", "REAL EXAM · LAST YEAR · QUESTION " + n)); ep.appendChild(document.createElement("br")); ep.appendChild(document.createTextNode(ex.q)); eb.appendChild(ep);
          var rb = el("button", "quiz-reveal", "Show the model answer"); rb.type = "button"; var rs = el("div", "quiz-sol", ex.sol);
          rb.onclick = function () { var v = rs.style.display === "block"; rs.style.display = v ? "none" : "block"; rb.textContent = v ? "Show the model answer" : "Hide the model answer"; };
          eb.appendChild(rb); eb.appendChild(rs); body.appendChild(eb);
        });
      }
      ids.forEach(function (id, qi) {
        var q = BANK.mcq[id], qd = el("div", "quiz-q"), qp = el("p", "quiz-qtext"); if (q.tech) qp.appendChild(el("span", "tagtech", "TECHNOLOGY CHECK")); qp.appendChild(document.createTextNode("Q" + (qi + 1) + ". " + q.q)); qd.appendChild(qp);
        var od = el("div", "quiz-opts"), fb = el("div", "quiz-feedback"); fb.style.display = "none";
        function show(oi) {
          [].forEach.call(od.children, function (c, ci2) { c.classList.toggle("right", ci2 === q.correct); c.classList.toggle("wrong", ci2 === oi && oi !== q.correct); });
          fb.style.display = "block"; fb.className = "quiz-feedback " + (oi === q.correct ? "ok" : "no");
          fb.textContent = (oi === q.correct ? "✔ Correct. " : "✘ Not quite. The answer is: " + q.opts[q.correct] + ". ") + (q.explain || "");
        }
        q.opts.forEach(function (op, oi) {
          var lab = el("label", "quiz-opt"), r = el("input"); r.type = "radio"; r.name = "q" + qi; r.value = oi; lab.appendChild(r); lab.appendChild(el("span", "", op)); od.appendChild(lab);
          r.onchange = function () { prog[key].a[id] = oi; save(); show(oi); upd(); renderOutline(); };
          if (prog[key].a[id] === oi) r.checked = true;
        });
        qd.appendChild(od); qd.appendChild(fb); body.appendChild(qd);
        if (prog[key].a[id] != null) show(prog[key].a[id]);
      });
      setTimeout(upd, 0);
    }, function () { if (resume) audio.play().catch(function () {}); }, resume ? "Continue the podcast ▶" : "Close");
  }
  function openEssays(d, resume) {
    overlay("Part " + d.n + " — essay questions with model answers", function (body) {
      d.practice.forEach(function (id) {
        var e = BANK.essays[id], qd = el("div", "quiz-q"), p = el("p", "quiz-qtext"); if (e.exam) { p.appendChild(el("span", "stamp", "REAL EXAM · LAST YEAR · QUESTION " + e.exam)); p.appendChild(document.createElement("br")); } p.appendChild(document.createTextNode(e.q)); qd.appendChild(p);
        var b = el("button", "quiz-reveal", "Show model answer"); b.type = "button"; var sol = el("div", "quiz-sol", e.sol); b.onclick = function () { var v = sol.style.display === "block"; sol.style.display = v ? "none" : "block"; b.textContent = v ? "Show model answer" : "Hide model answer"; };
        qd.appendChild(b); qd.appendChild(sol); body.appendChild(qd);
      });
      setTimeout(function () { $("quiz-info").textContent = "Write the skeleton first, then compare."; }, 0);
    }, function () { if (resume) { var nx = pi + 1; if (nx < PARTS.length && PARTS[nx].built) loadPart(nx, true); } }, resume ? "Next part ▶" : "Close");
  }

  function skip(d) { audio.currentTime = Math.max(0, Math.min(audio.duration || 1e9, audio.currentTime + d)); lastT = audio.currentTime; }
  function session(dir) {
    if (!sess.length) return; var c = curSession();
    if (dir < 0) { var into = audio.currentTime - sess[c].t; audio.currentTime = (into > 3 || c === 0) ? sess[c].t : sess[c - 1].t; }
    else if (sess[c + 1]) audio.currentTime = sess[c + 1].t; else loadPart(pi + 1, true);
    lastT = audio.currentTime;
  }
  var seek = $("seek");
  audio.addEventListener("timeupdate", onTime);
  audio.addEventListener("play", function () { $("btn-playpause").textContent = "⏸"; });
  audio.addEventListener("pause", function () { $("btn-playpause").textContent = "▶"; });
  audio.addEventListener("ended", function () {
    var last = sess.length - 1, lastCp = last >= 0 && sess[last].cps ? sess[last].cps.length - 1 : -1;
    function essays() { if (part.practice && part.practice.length && $("autoquiz").checked) openEssays(part, true); else if (pi + 1 < PARTS.length && PARTS[pi + 1].built) loadPart(pi + 1, true); }
    if ($("autoquiz").checked && lastCp >= 0 && !shown[last + ":" + lastCp]) {
      audio.pause(); openQuiz(last, false, lastCp);
      var obs = new MutationObserver(function () { if (!$("quiz-overlay")) { obs.disconnect(); essays(); } }); obs.observe(document.body, { childList: true });
    } else essays();
  });
  $("btn-start").onclick = function () { $("overlay-start").style.display = "none"; audio.play().catch(function () {}); };
  $("btn-playpause").onclick = function () { if (audio.paused) audio.play().catch(function () {}); else audio.pause(); };
  $("btn-prev-part").onclick = function () { loadPart(pi - 1, true); }; $("btn-next-part").onclick = function () { loadPart(pi + 1, true); };
  $("btn-prev-session").onclick = function () { session(-1); }; $("btn-next-session").onclick = function () { session(1); };
  $("btn-back5").onclick = function () { skip(-5); }; $("btn-back10").onclick = function () { skip(-10); }; $("btn-fwd5").onclick = function () { skip(5); }; $("btn-fwd10").onclick = function () { skip(10); };
  seek.addEventListener("input", function () { seeking = true; $("time").textContent = fmt(seek.value) + " / " + fmt(audio.duration); });
  seek.addEventListener("change", function () { audio.currentTime = Number(seek.value); lastT = audio.currentTime; seeking = false; });
  $("speed").addEventListener("input", function () { var r = Number($("speed").value); audio.playbackRate = r; $("speed-val").textContent = r.toFixed(2) + "×"; });
  document.addEventListener("keydown", function (e) {
    if (e.target && /INPUT|TEXTAREA|SELECT/.test(e.target.tagName) && e.target.type !== "range") return;
    if ($("quiz-overlay")) return;
    if (e.code === "Space") { e.preventDefault(); $("btn-playpause").click(); }
    else if (e.code === "ArrowLeft") skip(-5); else if (e.code === "ArrowRight") skip(5);
  });

  [].forEach.call(document.querySelectorAll(".jump-exam"), function (b) {
    b.onclick = function () {
      var n = Number(b.dataset.q), pidx = PARTS.findIndex(function (p) { return p.n === b.dataset.part; });
      if (pidx < 0 || !PARTS[pidx].built) { b.textContent = "Part " + b.dataset.part + " is in preparation"; return; }
      loadPartData(PARTS[pidx].n).then(function (d) { var s = d.sessions.filter(function (x) { return x.exam === n; })[0]; window.scrollTo({ top: 0, behavior: "smooth" }); tab("lyrics"); goTo(pidx, s ? s.t : 0, true); });
    };
  });

  setFs(fs);
  if (pref("focus") === "1") focusMode(true); else setTimeout(fit, 30);
  Promise.all([json("data/parts.json"), json("data/bank.json")]).then(function (r) {
    PARTS = r[0]; BANK = r[1];
    var first = PARTS.findIndex(function (p) { return p.built; });
    return loadPart(first < 0 ? 0 : first, false);
  }).then(fit).catch(function (e) { $("part-title").textContent = "Could not load the podcast data: " + e.message; });
  window.__pod = { audio: audio, state: function () { return { pi: pi, sess: curSession(), cue: ci, line: li }; }, openQuiz: openQuiz, fit: fit };
})();
