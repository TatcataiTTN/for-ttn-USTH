// BP311 slideshow podcast: the <audio> element drives the slide, the script and the quiz points (yellow marks).
(function () {
  "use strict";
  var $ = function (id) { return document.getElementById(id); };
  var root = $("pod");
  if (!root) return;
  document.body.classList.add("pod-page");
  var audio = new Audio();
  audio.preload = "metadata";
  function load(k, d) { try { var v = JSON.parse(localStorage.getItem(k)); return v === null ? d : v; } catch (e) { return d; } }
  function store(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} }
  var prog = load("bp311:podcast", {}), ALANG = load("bp311:pod:audio", "en") === "vi" ? "vi" : "en", QLANG = load("bp311:qlang", "both");
  var PARTS = [], QUIZ = null, MCQ = {}, ESS = {};
  var meta = null, part = null, pi = 0, cues = [], sess = [], lines = [], marks = [], ci = -1, li = -1, lastT = 0, lastSes = -1, seeking = false, shown = {}, token = 0;
  function save() { store("bp311:podcast", prog); }
  function fmt(s) { s = Math.max(0, Math.round(s || 0)); var h = Math.floor(s / 3600), m = Math.floor((s % 3600) / 60), r = s % 60; return (h ? h + ":" + String(m).padStart(2, "0") : m) + ":" + String(r).padStart(2, "0"); }
  function el(tag, cls, txt) { var e = document.createElement(tag); if (cls) e.className = cls; if (txt != null) e.textContent = txt; return e; }
  function btn(cls, txt, fn) { var b = el("button", cls, txt); b.type = "button"; if (fn) b.onclick = fn; return b; }
  function json(u) { return fetch(u, { cache: "no-cache" }).then(function (r) { if (!r.ok) throw new Error(u + " " + r.status); return r.json(); }); }
  var cache = {};
  function loadData(n, lang) { var k = n + "." + lang; return cache[k] ? Promise.resolve(cache[k]) : json("data/" + k + ".json").then(function (d) { cache[k] = d; return d; }); }
  function has(i) { return !!(PARTS[i] && PARTS[i].langs.length); }
  function langFor(p) { return p.langs.indexOf(ALANG) >= 0 ? ALANG : p.langs[0]; }

  /* bank strings are authored as plain text or light inline HTML */
  function pair(p, cls) {
    var d = el("span", "pair" + (cls ? " " + cls : ""));
    if (QLANG !== "vi") { var a = el("span"); a.lang = "en"; a.innerHTML = p[0]; d.appendChild(a); }
    if (QLANG !== "en") { var b = el("span", "vi"); b.lang = "vi"; b.innerHTML = p[1]; d.appendChild(b); }
    return d;
  }
  function math(node) { if (window.renderMathInElement) try { renderMathInElement(node, { delimiters: [{ left: "$$", right: "$$", display: true }, { left: "\\(", right: "\\)", display: false }, { left: "$", right: "$", display: false }], throwOnError: false }); } catch (e) {} }

  // ---- layout: the player fills the window; only the script and the outline scroll, inside their own boxes
  function fit() {
    if (window.innerWidth <= 980) { root.style.height = ""; return; }
    root.style.height = Math.max(520, window.innerHeight - root.getBoundingClientRect().top - window.scrollY - 12) + "px";
  }
  window.addEventListener("resize", fit);
  function focusMode(on) { document.body.classList.toggle("pod-focus", on); store("bp311:pod:focus", on); $("btn-focus").textContent = on ? "⛶ Show site header" : "⛶ Focus"; setTimeout(fit, 30); }
  $("btn-focus").onclick = function () { focusMode(!document.body.classList.contains("pod-focus")); };
  function centreLine(elm, smooth) {   // scroll the script box only, never the page
    var box = $("lyrics"); if (!elm || box.clientHeight === 0) return;
    var d = elm.getBoundingClientRect().top - box.getBoundingClientRect().top - box.clientHeight / 2 + elm.offsetHeight / 2;
    box.scrollBy({ top: d, behavior: smooth ? "smooth" : "auto" });
  }
  function tab(name) {
    [].forEach.call(document.querySelectorAll(".tabs [data-tab]"), function (x) { x.classList.toggle("on", x.dataset.tab === name); });
    [].forEach.call(document.querySelectorAll("#pod-right .panel"), function (p) { p.classList.toggle("on", p.id === name); });
    if (name === "lyrics" && lines[li]) centreLine(lines[li].el, false);
  }
  [].forEach.call(document.querySelectorAll(".tabs [data-tab]"), function (b) { b.onclick = function () { tab(b.dataset.tab); }; });
  var fs = load("bp311:pod:fs", 1.05);
  function setFs(v) { fs = Math.max(0.8, Math.min(1.8, v)); $("lyrics").style.setProperty("--lfs", fs + "rem"); store("bp311:pod:fs", fs); }
  $("fs-minus").onclick = function () { setFs(fs - 0.1); }; $("fs-plus").onclick = function () { setFs(fs + 0.1); };

  // ---- quiz bookkeeping
  function ids(k) { return [].concat.apply([], QUIZ[meta.id].sessions[k].cps); }
  function item(id) { if (MCQ[id]) return MCQ[id]; var f = null; Object.keys(QUIZ).forEach(function (p) { QUIZ[p].sessions.forEach(function (s) { s.tech.forEach(function (t) { if (t.id === id) f = t; }); }); }); return f; }
  function score(key) { var p = prog[key]; if (!p) return null; var ok = 0, n = 0; Object.keys(p).forEach(function (id) { var q = item(id); if (!q) return; n++; if (p[id] === q.c) ok++; }); return { ok: ok, n: n }; }

  function renderOutline() {
    var box = $("outline-list"), open = {}; [].forEach.call(box.children, function (d) { open[d.dataset.i] = d.open; }); box.innerHTML = "";
    PARTS.forEach(function (p, i) {
      var d = el("details", "o-part" + (p.langs.length ? "" : " soon")); d.dataset.i = i; d.open = i === pi || !!open[i];
      d.appendChild(el("summary", "", p.id + " · " + p.title[ALANG] + (p.langs.length ? "" : " (audio in preparation)")));
      p.sessions.forEach(function (s, k) {
        var b = btn("o-ses" + (i === pi && k === curSession() ? " on" : ""), null, function () { if (has(i)) { goTo(i, k).then(function () { tab("lyrics"); }); } });
        b.appendChild(el("span", "", s.id + "  " + s.title[ALANG]));
        var n = [].concat.apply([], QUIZ[p.id].sessions[k].cps).length, sc = score(p.id + ":" + s.id);
        b.appendChild(el("span", "sc" + (sc && n && sc.n >= n ? " done" : ""), n ? (sc ? sc.ok + "/" + n : "quiz " + n) : ""));
        d.appendChild(b);
      });
      var ne = QUIZ[p.id].essays.length;
      if (ne) { var e = btn("o-ses o-ess", "📝 End-of-part written practice (" + ne + ")", function () { openEssays(p.id, false); }); d.appendChild(e); }
      box.appendChild(d);
    });
  }
  function curSession() { var k = 0; for (var i = 0; i < sess.length; i++) if (sess[i].t <= audio.currentTime + 0.05) k = i; return k; }

  // quiz points of a language track: n groups in a session sit at 1/n, 2/n ... of it, snapped to a sentence start
  function makeMarks() {
    marks = [];
    sess.forEach(function (s, k) {
      var cps = QUIZ[meta.id].sessions[k].cps, n = cps.length;
      cps.forEach(function (g, j) {
        var t = s.end;
        if (j < n - 1) { var want = s.t + (s.end - s.t) * (j + 1) / n, l = part.lyrics.filter(function (x) { return x.s === k && x.t >= want; })[0]; t = l ? l.t : want; }
        marks.push({ t: t, k: k, j: j, ids: g });
      });
    });
  }
  function drawMarks() {
    var m = $("marks"); m.innerHTML = "";
    var total = part.duration;
    marks.forEach(function (c) {
      if (c.t >= total - 1) return;   // the last quiz opens when the audio ends
      var d = el("span", "mark"); d.style.left = (100 * c.t / total) + "%";
      d.title = "Quiz · session " + sess[c.k].id + " · " + c.ids.length + " question" + (c.ids.length > 1 ? "s" : "") + " (click to jump just before it)";
      d.onclick = function (ev) { ev.stopPropagation(); seekTo(Math.max(0, c.t - 20)); };
      m.appendChild(d);
    });
  }

  var pending = null;   // position to apply once the new audio file has its metadata
  function seekTo(t) {
    lastT = t;
    if (audio.readyState >= 1) { pending = null; audio.currentTime = t; } else pending = t;
  }
  audio.addEventListener("loadedmetadata", function () { if (pending != null) { lastT = audio.currentTime = pending; pending = null; } });
  // at: {session index, fraction inside it}
  function loadPart(i, autoplay, at) {
    if (!has(i)) return Promise.resolve(false);
    var mine = ++token, p = PARTS[i], lang = langFor(p);
    audio.pause();
    return loadData(p.id, lang).then(function (d) {
      if (mine !== token) return false;
      pi = i; meta = p; part = d; cues = d.cues; sess = d.sessions; ci = -1; li = -1; lastSes = -1; shown = {};
      $("part-title").textContent = p.id + " · " + p.title[lang]; $("part-sub").textContent = p.sub[lang];
      [].forEach.call(document.querySelectorAll("[data-audio]"), function (b) { b.classList.toggle("on", b.dataset.audio === lang); b.disabled = p.langs.indexOf(b.dataset.audio) < 0; });
      buildLines(); makeMarks(); drawMarks();
      audio.src = d.audio; audio.playbackRate = Number($("speed").value);
      var t = 0; if (at && sess[at.k]) t = sess[at.k].t + (at.f || 0) * (sess[at.k].end - sess[at.k].t);
      seekTo(t); applyCue(idx(cues, t)); renderOutline();
      $("time").textContent = fmt(t) + " / " + fmt(d.duration); $("seek").max = Math.floor(d.duration); $("seek").value = Math.floor(t);
      if (autoplay) { $("overlay-start").style.display = "none"; audio.play().catch(function () {}); }
      return true;
    });
  }
  function goTo(i, k) {
    $("overlay-start").style.display = "none";
    if (i === pi && part) { seekTo(sess[k].t); audio.play().catch(function () {}); return Promise.resolve(true); }
    return loadPart(i, true, { k: k, f: 0 });
  }
  function nextPart(dir) { for (var i = pi + dir; i >= 0 && i < PARTS.length; i += dir) if (has(i)) return loadPart(i, true); return Promise.resolve(false); }

  function buildLines() {
    var box = $("lyrics-inner"); box.innerHTML = ""; box.lang = part.lang; lines = [];
    var cur = -1, heads = [];
    part.lyrics.forEach(function (l) {
      if (l.s !== cur) { cur = l.s; var h = el("div", "lyr-head", "Session " + sess[cur].id + " · " + sess[cur].title); box.appendChild(h); heads[cur] = h; }
      var d = el("div", "lyr-line", l.text); d.onclick = function () { seekTo(l.t); }; box.appendChild(d); lines.push({ t: l.t, el: d });
    });
    sess.forEach(function (s, k) {
      var n = ids(k).length; if (!n) return;
      var q = btn("lyr-quiz", "🟨 Quiz of session " + s.id + " (" + n + " question" + (n > 1 ? "s" : "") + ")", function () { audio.pause(); openQuiz(k, null, false); });
      box.insertBefore(q, heads[k + 1] || null);
    });
  }
  function applyCue(i) { if (i === ci || !cues[i]) return; ci = i; var img = $("slide-img"); img.src = "../assets/slides/" + meta.lec + "/s" + cues[i].slide + ".jpg"; img.alt = meta.lec + " slide " + cues[i].slide; }
  function applyLine(i) {
    if (i === li || !lines[i]) return;
    if (lines[li]) lines[li].el.classList.remove("active");
    li = i; lines[i].el.classList.add("active"); centreLine(lines[i].el, true);
  }
  function idx(a, t) { var lo = 0, hi = a.length - 1, r = 0; while (lo <= hi) { var m = (lo + hi) >> 1; if (a[m].t <= t + 0.01) { r = m; lo = m + 1; } else hi = m - 1; } return r; }

  function onTime() {
    if (!part || pending != null || audio.readyState < 1) return;
    var t = audio.currentTime;
    applyCue(idx(cues, t)); applyLine(idx(part.lyrics, t));
    if (!seeking) $("seek").value = Math.floor(t);
    $("time").textContent = fmt(t) + " / " + fmt(part.duration);
    var cs = curSession(); $("caption").textContent = "Session " + sess[cs].id + " · " + sess[cs].title + " · slide " + (cues[ci] || {}).slide;
    if (cs !== lastSes) { lastSes = cs; renderOutline(); }
    if ($("autoquiz").checked && !audio.paused && !$("quiz-overlay")) {
      for (var i = 0; i < marks.length; i++) {
        var c = marks[i];
        if (c.t < part.duration - 1 && lastT < c.t && t >= c.t && t - lastT < 2.5) { audio.pause(); shown[c.k + ":" + c.j] = true; openQuiz(c.k, c.j, true); break; }
      }
    }
    lastT = t;
  }

  // ---- modals
  function overlay(title, build, onClose, foot) {
    var old = $("quiz-overlay"); if (old) old.remove();
    var o = el("div"); o.id = "quiz-overlay"; o.setAttribute("role", "dialog"); o.setAttribute("aria-modal", "true");
    var box = el("div"); box.id = "quiz-box"; o.appendChild(box);
    var h = el("div", "quiz-header"); h.appendChild(el("span", "", title));
    var tools = el("span", "quiz-tools"), sel = el("select"); sel.setAttribute("aria-label", "Question language");
    [["both", "EN + VI"], ["en", "EN"], ["vi", "VI"]].forEach(function (x) { var op = el("option", "", x[1]); op.value = x[0]; op.selected = x[0] === QLANG; sel.appendChild(op); });
    var x = btn("quiz-close", "✕"); x.setAttribute("aria-label", "Close"); tools.appendChild(sel); tools.appendChild(x); h.appendChild(tools); box.appendChild(h);
    var body = el("div", "quiz-body"); box.appendChild(body);
    var f = el("div", "quiz-foot"), info = el("span"); info.id = "quiz-info"; f.appendChild(info); var go = btn("btn", foot); f.appendChild(go); box.appendChild(f);
    function close() { o.remove(); if (onClose) onClose(); }
    x.onclick = close; go.onclick = close;
    o.addEventListener("keydown", function (e) { if (e.key === "Escape") close(); });
    document.body.appendChild(o);
    function draw() { body.innerHTML = ""; build(body, info); math(body); }
    sel.onchange = function () { QLANG = sel.value; store("bp311:qlang", QLANG); draw(); };
    draw(); go.focus();
  }
  var order = {};
  function openQuiz(k, j, resume, then) {
    var pid = meta.id, s = sess[k], key = pid + ":" + s.id, cps = QUIZ[pid].sessions[k].cps, list = j == null ? ids(k) : cps[j], total = ids(k).length;
    prog[key] = prog[key] || {};
    overlay("Session " + s.id + " quiz" + (j != null && cps.length > 1 ? " (" + (j + 1) + "/" + cps.length + ")" : ""), function (body, info) {
      function upd() { var sc = score(key); info.textContent = "Session score: " + sc.ok + " correct of " + sc.n + " answered (" + total + " in this session)"; }
      list.forEach(function (id, qi) {
        var q = item(id), qd = el("div", "quiz-q"); qd.dataset.id = id;
        if (!q) { qd.textContent = "Question " + id + " is missing from the bank; rebuild the podcast."; body.appendChild(qd); return; }
        var qp = el("div", "quiz-qtext"); if (q.tech) qp.appendChild(el("span", "tagtech", "TECHNOLOGY CHECK")); qp.appendChild(el("b", "", "Q" + (qi + 1) + ". ")); qp.appendChild(pair(q.q)); qd.appendChild(qp);
        var od = el("div", "quiz-opts"), fb = el("div", "quiz-feedback"); fb.hidden = true;
        if (!order[id]) order[id] = [0, 1, 2, 3].map(function (v) { return [Math.random(), v]; }).sort().map(function (v) { return v[1]; });
        function show(oi) {
          [].forEach.call(od.children, function (c) { var v = Number(c.dataset.o); c.classList.toggle("right", v === q.c); c.classList.toggle("wrong", v === oi && oi !== q.c); });
          fb.hidden = false; fb.className = "quiz-feedback " + (oi === q.c ? "ok" : "no"); fb.innerHTML = "";
          fb.appendChild(el("b", "", oi === q.c ? "✔ Correct. " : "✘ Not correct. ")); fb.appendChild(pair(q.why));
          if (q.src) fb.appendChild(el("div", "quiz-src", "Source: " + q.src));
          math(fb);
        }
        order[id].forEach(function (oi) {
          var lab = el("label", "quiz-opt"), r = el("input"); r.type = "radio"; r.name = "q-" + id; lab.dataset.o = oi; lab.appendChild(r); lab.appendChild(pair(q.o[oi])); od.appendChild(lab);
          r.onchange = function () { prog[key][id] = oi; save(); show(oi); upd(); renderOutline(); };
          if (prog[key][id] === oi) r.checked = true;
        });
        qd.appendChild(od); qd.appendChild(fb); body.appendChild(qd);
        if (prog[key][id] != null) show(prog[key][id]);
      });
      upd();
    }, function () { if (then) then(); else if (resume) audio.play().catch(function () {}); }, resume ? "Continue the podcast ▶" : "Close");
  }
  function openEssays(pid, resume) {
    var saved = load("bp311:pod:essays", {});
    overlay(pid + " written practice", function (body, info) {
      QUIZ[pid].essays.forEach(function (id, n) {
        var e = ESS[id], qd = el("div", "quiz-q"), p = el("div", "quiz-qtext"); qd.dataset.id = id;
        if (!e) { qd.textContent = "Question " + id + " is missing from the bank; rebuild the podcast."; body.appendChild(qd); return; }
        p.appendChild(el("b", "", "E" + (n + 1) + ". ")); p.appendChild(pair(e.q)); qd.appendChild(p);
        var me = saved[id] || { text: "", tick: [] };
        var ta = el("textarea", "quiz-answer"); ta.rows = 5; ta.placeholder = "Write your answer here, then compare"; ta.value = me.text;
        ta.oninput = function () { me.text = ta.value; saved[id] = me; store("bp311:pod:essays", saved); };
        var sol = el("div", "quiz-sol"); sol.hidden = true; sol.appendChild(pair(e.model));
        sol.appendChild(el("h4", "", "Self-mark against the rubric"));
        (e.rubric || []).forEach(function (r, ri) {
          var lab = el("label", "quiz-opt"), c = el("input"); c.type = "checkbox"; c.checked = !!me.tick[ri];
          c.onchange = function () { me.tick[ri] = c.checked; saved[id] = me; store("bp311:pod:essays", saved); };
          lab.appendChild(c); lab.appendChild(pair(r)); sol.appendChild(lab);
        });
        var b = btn("quiz-reveal", "Show model answer", function () { sol.hidden = !sol.hidden; b.textContent = sol.hidden ? "Show model answer" : "Hide model answer"; });
        qd.appendChild(ta); qd.appendChild(b); qd.appendChild(sol); body.appendChild(qd);
      });
      info.textContent = "Write first, then compare.";
    }, function () { if (resume) nextPart(1); }, resume ? "Next part ▶" : "Close");
  }

  function skip(d) { seekTo(Math.max(0, Math.min(part ? part.duration : 0, audio.currentTime + d))); }
  function session(dir) {
    if (!sess.length) return; var c = curSession();
    if (dir < 0) seekTo((audio.currentTime - sess[c].t > 3 || c === 0) ? sess[c].t : sess[c - 1].t);
    else if (sess[c + 1]) seekTo(sess[c + 1].t); else nextPart(1);
  }
  audio.addEventListener("timeupdate", onTime);
  audio.addEventListener("play", function () { $("btn-playpause").textContent = "⏸"; $("overlay-start").style.display = "none"; });
  audio.addEventListener("pause", function () { $("btn-playpause").textContent = "▶"; });
  audio.addEventListener("ended", function () {
    var pid = meta.id, last = marks[marks.length - 1];
    function essays() { if (QUIZ[pid].essays.length && $("autoquiz").checked) openEssays(pid, true); else nextPart(1); }
    if ($("autoquiz").checked && last && !shown[last.k + ":" + last.j]) { shown[last.k + ":" + last.j] = true; openQuiz(last.k, last.j, false, essays); } else essays();
  });
  $("btn-start").onclick = $("btn-playpause").onclick = function () { if (audio.paused) audio.play().catch(function () {}); else audio.pause(); };
  $("btn-prev-part").onclick = function () { nextPart(-1); }; $("btn-next-part").onclick = function () { nextPart(1); };
  $("btn-prev-session").onclick = function () { session(-1); }; $("btn-next-session").onclick = function () { session(1); };
  $("btn-back5").onclick = function () { skip(-5); }; $("btn-back10").onclick = function () { skip(-10); }; $("btn-fwd5").onclick = function () { skip(5); }; $("btn-fwd10").onclick = function () { skip(10); };
  $("seek").addEventListener("input", function () { seeking = true; $("time").textContent = fmt($("seek").value) + " / " + fmt(part.duration); });
  $("seek").addEventListener("change", function () { seekTo(Number($("seek").value)); seeking = false; });
  $("speed").addEventListener("input", function () { var r = Number($("speed").value); audio.playbackRate = r; $("speed-val").textContent = r.toFixed(2) + "×"; });
  [].forEach.call(document.querySelectorAll("[data-audio]"), function (b) {
    b.onclick = function () {   // switch narration language, keeping the place (session and fraction of it)
      if (!part || b.dataset.audio === part.lang) return;
      var k = curSession(), f = Math.max(0, Math.min(1, (audio.currentTime - sess[k].t) / (sess[k].end - sess[k].t || 1))), was = !audio.paused;
      ALANG = b.dataset.audio; store("bp311:pod:audio", ALANG); loadPart(pi, was, { k: k, f: f });
    };
  });
  document.addEventListener("keydown", function (e) {
    if ($("quiz-overlay") || (e.target && /INPUT|TEXTAREA|SELECT|BUTTON|SUMMARY/.test(e.target.tagName) && e.target.type !== "range")) return;
    if (e.code === "Space") { e.preventDefault(); $("btn-playpause").click(); }
    else if (e.code === "ArrowLeft" && e.target.type !== "range") skip(-5); else if (e.code === "ArrowRight" && e.target.type !== "range") skip(5);
  });

  setFs(fs);
  if (load("bp311:pod:focus", false)) focusMode(true); else setTimeout(fit, 30);
  Promise.all([json("data/parts.json"), json("data/quiz.json"), json("../data/bank.json")]).then(function (r) {
    PARTS = r[0]; QUIZ = r[1];
    r[2].mcq.forEach(function (q) { MCQ[q.id] = q; }); r[2].essay.forEach(function (q) { ESS[q.id] = q; });
    var first = PARTS.findIndex(function (p) { return p.langs.length; });
    if (first < 0) { $("part-title").textContent = "Audio is in preparation"; return; }
    return loadPart(first, false);
  }).then(fit).catch(function (e) { $("part-title").textContent = "Could not load the podcast data: " + e.message; });
  window.__pod = { audio: audio, state: function () { return { pi: pi, part: meta && meta.id, lang: part && part.lang, sess: curSession(), cue: ci, line: li, marks: marks.map(function (m) { return { t: m.t, k: m.k, n: m.ids.length }; }) }; } };
})();
