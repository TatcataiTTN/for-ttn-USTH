// Auto-advancing slideshow synced to podcast audio via per-part timing cues.
// No manual slide navigation needed: the <audio> element's timeupdate event
// drives which slide and lyrics line are shown, and 'ended' auto-loads the
// next part.
(function () {
  const PARTS = [
    { n: "01", title: "Part 01 — Introduction to Observation & Celestial Coordinates", sub: "Parallax, proper motion · Foundation" },
    { n: "02", title: "Part 02 — Telescopes & Atmosphere", sub: "Optics, refraction, seeing, extinction · Foundation" },
    { n: "03", title: "Part 03 — CCD Detectors", sub: "Physics, operation & characteristics · Foundation" },
    { n: "04", title: "Part 04 — CCD Data Reduction (1/2)", sub: "Three signal sources, overscan, dark · Advanced" },
    { n: "05", title: "Part 05 — CCD Data Reduction (2/2)", sub: "Flat fielding, cosmic rays, drift scanning · Advanced" },
    { n: "06", title: "Part 06 — Cameras & Imaging (1/2)", sub: "Camera design, plate scale/FOV, Nyquist · Advanced" },
    { n: "07", title: "Part 07 — Cameras & Imaging (2/2)", sub: "PSF, convolution/deconvolution, Lucky Imaging · Advanced" },
    { n: "08", title: "Part 08 — Telescope Sensitivity & Magnitude System", sub: "S/N, Pogson, AB magnitude · Advanced" },
    { n: "09", title: "Part 09 — GNz11 (1/2)", sub: "Dropout, DS9, aperture photometry · Advanced" },
    { n: "10", title: "Part 10 — GNz11 (2/2)", sub: "UV luminosity, M_UV, SFR, series wrap-up · Advanced" },
  ];
  const SKIP_BACK_THRESHOLD = 3; // seconds into a session before "prev session" restarts it instead of jumping back

  const audio = new Audio();
  const slideImg = document.getElementById("slide-img");
  const caption = document.getElementById("caption");
  const overlayStart = document.getElementById("overlay-start");
  const btnStart = document.getElementById("btn-start");
  const btnPlayPause = document.getElementById("btn-playpause");
  const btnPrevPart = document.getElementById("btn-prev-part");
  const btnNextPart = document.getElementById("btn-next-part");
  const btnPrevSession = document.getElementById("btn-prev-session");
  const btnNextSession = document.getElementById("btn-next-session");
  const btnBack5 = document.getElementById("btn-back5");
  const btnBack10 = document.getElementById("btn-back10");
  const btnFwd5 = document.getElementById("btn-fwd5");
  const btnFwd10 = document.getElementById("btn-fwd10");
  const seek = document.getElementById("seek");
  const timeEl = document.getElementById("time");
  const speed = document.getElementById("speed");
  const speedVal = document.getElementById("speed-val");
  const partTitleEl = document.getElementById("part-title");
  const partSubEl = document.getElementById("part-sub");
  const partsNav = document.getElementById("parts-nav");
  const lyrPrev = document.getElementById("lyr-prev");
  const lyrCurrent = document.getElementById("lyr-current");
  const lyrNext = document.getElementById("lyr-next");

  let partIndex = 0;
  let cues = [];
  let sessions = [];
  let lyricsLines = [];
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
      chip.className = "part-chip" + (i === partIndex ? " active" : "");
      chip.textContent = "Part " + p.n;
      chip.onclick = () => loadPart(i, true);
      partsNav.appendChild(chip);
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
    lyricsLines = (await lyricsRes.json()).lines;
    currentCueIdx = -1;
    currentLyricIdx = -1;

    audio.src = `audio/part-${p.n}.mp3`;
    audio.currentTime = 0;
    if (cues.length) applyCue(0);
    if (lyricsLines.length) applyLyric(0);
    if (autoplay) {
      audio.play().catch(() => {});
    }
  }

  function applyCue(i) {
    if (i === currentCueIdx || !cues[i]) return;
    currentCueIdx = i;
    const cue = cues[i];
    slideImg.src = `slides/${cue.slide}`;
    caption.textContent = cue.label || "";
  }

  function applyLyric(i) {
    if (i === currentLyricIdx || !lyricsLines[i]) return;
    currentLyricIdx = i;
    lyrPrev.textContent = lyricsLines[i - 1] ? lyricsLines[i - 1].text : "";
    lyrCurrent.textContent = lyricsLines[i].text;
    lyrNext.textContent = lyricsLines[i + 1] ? lyricsLines[i + 1].text : "";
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

  audio.addEventListener("timeupdate", onTimeUpdate);
  audio.addEventListener("play", () => (btnPlayPause.textContent = "⏸"));
  audio.addEventListener("pause", () => (btnPlayPause.textContent = "▶"));
  audio.addEventListener("ended", () => {
    if (partIndex < PARTS.length - 1) {
      loadPart(partIndex + 1, true);
    }
  });

  btnStart.addEventListener("click", () => {
    overlayStart.style.display = "none";
    loadPart(0, true);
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
