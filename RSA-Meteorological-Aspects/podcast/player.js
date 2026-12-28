// Auto-advancing slideshow synced to podcast audio via per-part timing cues.
// No manual slide navigation needed: the <audio> element's timeupdate event
// drives which slide and lyrics line are shown, and 'ended' auto-loads the
// next part. Adapted from the build-podcast-self-study-system player template
// for the RSA: Meteorological Aspects site (6 parts, one per lecture L1-L6).
(function () {
  const PARTS = [
    { n: "01", title: "Part 01 — L1 — Satellite meteorology; Conventional Atmospheric soundings", sub: "Satellite history, orbit types, humidity, Skew-T, CAPE/CIN · slides 1-57" },
    { n: "02", title: "Part 02 — L2 — Cloud classification; Basic interpretation of satellite images", sub: "Cloud genera, ISCCP diagram, VIS/IR/WV/NIR channels, Planck function · slides 1-66" },
    { n: "03", title: "Part 03 — L3 — Image Enhancement", sub: "Radiometric resolution, linear stretch, gamma correction, histogram equalization · slides 1-44" },
    { n: "04", title: "Part 04 — L4 — Precipitation & Tropical Cyclones", sub: "Rain formation, radar Z-R, VIS/IR & microwave rainfall algorithms, TRMM/GPM · slides 1-59" },
    { n: "05", title: "Part 05 — L5 — Tropical Cyclones", sub: "TC structure & dynamics, the Dvorak technique, real Typhoon Haiyan data · slides 1-51" },
    { n: "06", title: "Part 06 — L6 — Satellite Soundings (Atmospheric Profile Retrievals)", sub: "Planck function, Beer-Bouguer-Lambert law, optical depth, weighting functions · slides 1-18" },
  ];
  const SKIP_BACK_THRESHOLD = 3; // seconds into a session before "prev session" restarts it instead of jumping back

  const audio = new Audio();
  const slideImg = document.getElementById("pod-slide-img");
  const caption = document.getElementById("pod-caption");
  const overlayStart = document.getElementById("pod-overlay-start");
  const btnStart = document.getElementById("pod-btn-start");
  const btnPlayPause = document.getElementById("pod-btn-playpause");
  const btnPrevPart = document.getElementById("pod-btn-prev-part");
  const btnNextPart = document.getElementById("pod-btn-next-part");
  const btnPrevSession = document.getElementById("pod-btn-prev-session");
  const btnNextSession = document.getElementById("pod-btn-next-session");
  const btnBack5 = document.getElementById("pod-btn-back5");
  const btnBack10 = document.getElementById("pod-btn-back10");
  const btnFwd5 = document.getElementById("pod-btn-fwd5");
  const btnFwd10 = document.getElementById("pod-btn-fwd10");
  const seek = document.getElementById("pod-seek");
  const timeEl = document.getElementById("pod-time");
  const speed = document.getElementById("pod-speed");
  const speedVal = document.getElementById("pod-speed-val");
  const partTitleEl = document.getElementById("pod-part-title");
  const partSubEl = document.getElementById("pod-part-sub");
  const partsNav = document.getElementById("pod-parts-nav");
  const lyricsInner = document.getElementById("pod-lyrics-inner");
  const partCards = document.querySelectorAll(".part-card");
  const playerSection = document.getElementById("pod-player");

  let partIndex = 0;
  let cues = [];
  let sessions = [];
  let lyricsLines = []; // merged: lyric lines + checkpoint markers, sorted by t
  let checkpoints = [];
  let currentCueIdx = -1;
  let currentLyricIdx = -1;
  let seeking = false;

  function fmtTime(s) {
    if (!isFinite(s)) return "0:00";
    s = Math.max(0, Math.round(s));
    const m = Math.floor(s / 60), r = s % 60;
    return `${m}:${String(r).padStart(2, "0")}`;
  }

  function renderPartsNav() {
    partsNav.innerHTML = "";
    PARTS.forEach((p, i) => {
      const chip = document.createElement("div");
      chip.className = "pod-part-chip" + (i === partIndex ? " active" : "");
      chip.textContent = "Part " + p.n;
      chip.onclick = () => loadPart(i, true);
      partsNav.appendChild(chip);
    });
    partCards.forEach((card) => {
      card.classList.toggle("active", Number(card.dataset.part) === partIndex);
    });
  }

  async function loadPart(idx, autoplay) {
    if (idx < 0 || idx >= PARTS.length) return;
    partIndex = idx;
    const p = PARTS[idx];
    partTitleEl.textContent = p.title;
    partSubEl.textContent = p.sub;
    renderPartsNav();

    const [cuesRes, sessionsRes, lyricsRes] = await Promise.all([
      fetch(`timing/part-${p.n}.json`),
      fetch(`timing/sessions-part-${p.n}.json`),
      fetch(`timing/lyrics-part-${p.n}.json`),
    ]);
    cues = (await cuesRes.json()).cues;
    sessions = (await sessionsRes.json()).sessions;
    const rawLines = (await lyricsRes.json()).lines.map((l) => ({ ...l, kind: "lyric" }));

    // Checkpoints are optional: not every part has them yet, and this must not break playback if missing.
    try {
      const cpRes = await fetch(`timing/checkpoints-part-${p.n}.json`);
      checkpoints = cpRes.ok ? (await cpRes.json()).checkpoints || [] : [];
    } catch (e) {
      checkpoints = [];
    }
    const cpLines = checkpoints.map((c) => ({ ...c, kind: "checkpoint" }));

    lyricsLines = [...rawLines, ...cpLines].sort((a, b) => a.t - b.t);
    currentCueIdx = -1;
    currentLyricIdx = -1;
    renderLyricsList();

    audio.src = `audio/part-${p.n}.mp3`;
    audio.currentTime = 0;
    if (cues.length) applyCue(0);
    if (lyricsLines.length) applyLyric(0);
    if (autoplay) {
      audio.play().catch(() => {});
    }
  }

  function renderLyricsList() {
    lyricsInner.innerHTML = "";
    lyricsLines.forEach((line, i) => {
      const div = document.createElement("div");
      if (line.kind === "checkpoint") {
        div.className = "pod-lyr-line checkpoint-marker";
        const n = (line.questions || line.essay_questions || []).length;
        div.textContent = `📝 ${line.label || "Related exercise"} (${n}) — click to answer`;
        div.onclick = () => openCheckpointModal(line);
      } else {
        div.className = "pod-lyr-line";
        div.textContent = line.text;
      }
      div.dataset.idx = i;
      lyricsInner.appendChild(div);
    });
  }

  function openCheckpointModal(cp) {
    const wasPlaying = !audio.paused;
    audio.pause();
    const overlay = document.createElement("div");
    overlay.id = "pod-quiz-overlay";
    const box = document.createElement("div");
    box.id = "pod-quiz-box";
    overlay.appendChild(box);

    const header = document.createElement("div");
    header.className = "pod-quiz-header";
    header.innerHTML = `<span>${cp.label}</span>`;
    const closeBtn = document.createElement("button");
    closeBtn.textContent = "✕";
    closeBtn.className = "pod-quiz-close";
    closeBtn.onclick = () => { document.body.removeChild(overlay); if (wasPlaying) audio.play().catch(() => {}); };
    header.appendChild(closeBtn);
    box.appendChild(header);

    const body = document.createElement("div");
    body.className = "pod-quiz-body";
    box.appendChild(body);

    if (cp.questions) {
      cp.questions.forEach((q, qi) => {
        const qDiv = document.createElement("div");
        qDiv.className = "pod-quiz-q";
        qDiv.innerHTML = `<p class="pod-quiz-qtext"><b>Q${qi + 1}.</b> ${q.q}</p>`;
        const optsDiv = document.createElement("div");
        optsDiv.className = "pod-quiz-opts";
        q.opts.forEach((opt, oi) => {
          const label = document.createElement("label");
          label.className = "pod-quiz-opt";
          label.innerHTML = `<input type="radio" name="q${qi}-${q.id}" value="${oi}"> ${opt}`;
          optsDiv.appendChild(label);
        });
        qDiv.appendChild(optsDiv);
        const feedback = document.createElement("div");
        feedback.className = "pod-quiz-feedback";
        qDiv.appendChild(feedback);
        optsDiv.addEventListener("change", (e) => {
          const chosen = Number(e.target.value);
          const correct = chosen === q.correct;
          feedback.className = "pod-quiz-feedback " + (correct ? "ok" : "no");
          feedback.textContent = correct
            ? `✔ Correct. ${q.explain || ""}`
            : `✘ Not quite — correct answer: "${q.opts[q.correct]}". ${q.explain || ""}`;
        });
        body.appendChild(qDiv);
      });
    } else if (cp.essay_questions) {
      cp.essay_questions.forEach((q, qi) => {
        const qDiv = document.createElement("div");
        qDiv.className = "pod-quiz-q";
        qDiv.innerHTML = `<p class="pod-quiz-qtext"><b>Q${qi + 1}.</b> ${q.q}</p>`;
        const toggle = document.createElement("button");
        toggle.className = "pod-quiz-reveal";
        toggle.textContent = "Show answer outline";
        const ans = document.createElement("p");
        ans.className = "pod-quiz-feedback";
        ans.style.display = "none";
        ans.textContent = q.answer_outline || "";
        toggle.onclick = () => { ans.style.display = ans.style.display === "none" ? "block" : "none"; };
        qDiv.appendChild(toggle);
        qDiv.appendChild(ans);
        body.appendChild(qDiv);
      });
    }

    if (cp.url) {
      const link = document.createElement("a");
      link.className = "pod-quiz-studylink";
      link.href = cp.url;
      link.target = "_blank";
      link.rel = "noopener";
      link.textContent = "Study this lecture →";
      body.appendChild(link);
    }

    document.body.appendChild(overlay);
  }

  function applyCue(i) {
    if (i === currentCueIdx || !cues[i]) return;
    currentCueIdx = i;
    const cue = cues[i];
    slideImg.src = `../lectures/img/${cue.slide}`;
    caption.textContent = cue.label || "";
  }

  function applyLyric(i) {
    if (i === currentLyricIdx || !lyricsLines[i]) return;
    const prevEl = lyricsInner.querySelector(".pod-lyr-line.active");
    if (prevEl) prevEl.classList.remove("active");
    currentLyricIdx = i;
    const el = lyricsInner.children[i];
    if (el) {
      el.classList.add("active");
      el.scrollIntoView({ block: "center", behavior: "smooth" });
    }
  }

  function findIdxForTime(arr, t, key) {
    let idx = 0;
    for (let i = 0; i < arr.length; i++) {
      if (arr[i][key] <= t) idx = i;
      else break;
    }
    return idx;
  }

  function onTimeUpdate() {
    const t = audio.currentTime;
    if (cues.length) applyCue(findIdxForTime(cues, t, "t"));
    if (lyricsLines.length) applyLyric(findIdxForTime(lyricsLines, t, "t"));

    if (!seeking) {
      seek.max = Math.floor(audio.duration || 0);
      seek.value = Math.floor(t);
    }
    timeEl.textContent = `${fmtTime(t)} / ${fmtTime(audio.duration)}`;
  }

  function skip(deltaSec) {
    audio.currentTime = Math.max(0, Math.min(audio.duration || 1e9, audio.currentTime + deltaSec));
  }

  function goToSession(deltaIdx) {
    if (!sessions.length) return;
    const curIdx = findIdxForTime(sessions, audio.currentTime, "t");
    if (deltaIdx < 0) {
      // "previous": if we're more than a few seconds into the current session, restart it;
      // otherwise jump back to the session before it (standard player behavior).
      const intoSession = audio.currentTime - sessions[curIdx].t;
      if (intoSession > SKIP_BACK_THRESHOLD || curIdx === 0) {
        audio.currentTime = sessions[curIdx].t;
      } else {
        audio.currentTime = sessions[curIdx - 1].t;
      }
    } else {
      const next = sessions[curIdx + 1];
      if (next) {
        audio.currentTime = next.t;
      } else if (partIndex < PARTS.length - 1) {
        loadPart(partIndex + 1, true);
      }
    }
  }

  function startPart(idx) {
    overlayStart.style.display = "none";
    loadPart(idx, true);
    if (playerSection) playerSection.scrollIntoView({ block: "start", behavior: "smooth" });
  }

  audio.addEventListener("timeupdate", onTimeUpdate);
  audio.addEventListener("play", () => (btnPlayPause.textContent = "⏸"));
  audio.addEventListener("pause", () => (btnPlayPause.textContent = "▶"));
  audio.addEventListener("ended", () => {
    if (partIndex < PARTS.length - 1) {
      loadPart(partIndex + 1, true);
    }
  });

  btnStart.addEventListener("click", () => startPart(0));
  partCards.forEach((card) => {
    card.addEventListener("click", (e) => {
      e.preventDefault();
      startPart(Number(card.dataset.part));
    });
  });
  btnPlayPause.addEventListener("click", () => {
    if (audio.paused) audio.play().catch(() => {});
    else audio.pause();
  });
  btnPrevPart.addEventListener("click", () => loadPart(partIndex - 1, true));
  btnNextPart.addEventListener("click", () => loadPart(partIndex + 1, true));
  btnPrevSession.addEventListener("click", () => goToSession(-1));
  btnNextSession.addEventListener("click", () => goToSession(1));
  btnBack5.addEventListener("click", () => skip(-5));
  btnBack10.addEventListener("click", () => skip(-10));
  btnFwd5.addEventListener("click", () => skip(5));
  btnFwd10.addEventListener("click", () => skip(10));
  seek.addEventListener("input", () => {
    seeking = true;
    timeEl.textContent = `${fmtTime(seek.value)} / ${fmtTime(audio.duration)}`;
  });
  seek.addEventListener("change", () => {
    audio.currentTime = Number(seek.value);
    seeking = false;
  });
  speed.addEventListener("input", () => {
    const rate = Number(speed.value);
    audio.playbackRate = rate;
    speedVal.textContent = rate.toFixed(2) + "×";
  });

  renderPartsNav();
  partTitleEl.textContent = PARTS[0].title;
  partSubEl.textContent = PARTS[0].sub;
})();
