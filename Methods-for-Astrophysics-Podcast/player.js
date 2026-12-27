// Auto-advancing slideshow synced to podcast audio via per-part timing cues.
// No manual slide navigation needed: the <audio> element's timeupdate event
// drives which slide is shown, and 'ended' auto-loads the next part.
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

  const audio = new Audio();
  const slideImg = document.getElementById("slide-img");
  const caption = document.getElementById("caption");
  const overlayStart = document.getElementById("overlay-start");
  const btnStart = document.getElementById("btn-start");
  const btnPlayPause = document.getElementById("btn-playpause");
  const btnPrevPart = document.getElementById("btn-prev-part");
  const btnNextPart = document.getElementById("btn-next-part");
  const seek = document.getElementById("seek");
  const timeEl = document.getElementById("time");
  const partTitleEl = document.getElementById("part-title");
  const partSubEl = document.getElementById("part-sub");
  const partsNav = document.getElementById("parts-nav");

  let partIndex = 0;
  let cues = [];
  let currentCueIdx = -1;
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

    const res = await fetch(`timing/part-${p.n}.json`);
    const data = await res.json();
    cues = data.cues;
    currentCueIdx = -1;

    audio.src = `audio/part-${p.n}.mp3`;
    audio.currentTime = 0;
    if (cues.length) applyCue(0);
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

  function onTimeUpdate() {
    if (!cues.length) return;
    const t = audio.currentTime;
    // find last cue with cue.t <= t
    let idx = 0;
    for (let i = 0; i < cues.length; i++) {
      if (cues[i].t <= t) idx = i;
      else break;
    }
    applyCue(idx);

    if (!seeking) {
      seek.max = Math.floor(audio.duration || 0);
      seek.value = Math.floor(t);
    }
    timeEl.textContent = `${fmtTime(t)} / ${fmtTime(audio.duration)}`;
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
  seek.addEventListener("input", () => {
    seeking = true;
    timeEl.textContent = `${fmtTime(seek.value)} / ${fmtTime(audio.duration)}`;
  });
  seek.addEventListener("change", () => {
    audio.currentTime = Number(seek.value);
    seeking = false;
  });

  renderPartsNav();
  partTitleEl.textContent = PARTS[0].title;
  partSubEl.textContent = PARTS[0].sub;
})();
