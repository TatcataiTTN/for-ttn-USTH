// Client-side calculators for Module 02 (Telescopes & Optics).
// Formulas verified against the lecture slide examples and textbook citations;
// see data/verify/verify_optics_formulas.py for the cross-check.
const ARCSEC_PER_RAD = 206265.0;

function rayleighArcsec(wavelengthNm, diameterM) {
  const lambdaM = wavelengthNm * 1e-9;
  const thetaRad = (1.22 * lambdaM) / diameterM;
  return thetaRad * ARCSEC_PER_RAD;
}

function initRayleighCalc() {
  const form = document.getElementById("calc-rayleigh");
  if (!form) return;
  form.querySelector("button").addEventListener("click", () => {
    const lambdaNm = parseFloat(document.getElementById("rl-lambda").value);
    const dM = parseFloat(document.getElementById("rl-diameter").value);
    const out = document.getElementById("rl-result");
    if (!lambdaNm || !dM || dM <= 0) {
      out.textContent = "Nhập bước sóng (nm) và đường kính (m) hợp lệ.";
      out.className = "result show";
      out.style.background = "#fdeeee";
      out.style.color = "#d14343";
      return;
    }
    const theta = rayleighArcsec(lambdaNm, dM);
    out.innerHTML = `θ = 1.22 × λ/D = <b>${theta.toFixed(4)}"</b> (arcsec) &nbsp; — so với seeing khí quyển mặt đất (~0.4–0.5"), ${theta < 0.4 ? "kính này bị giới hạn bởi khí quyển (seeing-limited), trừ khi có quang học thích nghi." : "giá trị cùng bậc với seeing thông thường."}`;
    out.className = "result show";
    out.style.background = "#eefaf1";
    out.style.color = "#1f9d55";
  });
}

function initPlateScaleCalc() {
  const form = document.getElementById("calc-platescale");
  if (!form) return;
  form.querySelector("button").addEventListener("click", () => {
    const fMm = parseFloat(document.getElementById("ps-focal").value);
    const out = document.getElementById("ps-result");
    if (!fMm || fMm <= 0) {
      out.textContent = "Nhập tiêu cự F (mm) hợp lệ.";
      out.className = "result show";
      out.style.background = "#fdeeee";
      out.style.color = "#d14343";
      return;
    }
    const scale = ARCSEC_PER_RAD / fMm;
    out.innerHTML = `S = 206265 / F = <b>${scale.toFixed(3)} arcsec/mm</b>`;
    out.className = "result show";
    out.style.background = "#eefaf1";
    out.style.color = "#1f9d55";
  });
}

function initLightGatheringCalc() {
  const form = document.getElementById("calc-lgp");
  if (!form) return;
  form.querySelector("button").addEventListener("click", () => {
    const d1 = parseFloat(document.getElementById("lgp-d1").value);
    const d2 = parseFloat(document.getElementById("lgp-d2").value);
    const out = document.getElementById("lgp-result");
    if (!d1 || !d2 || d1 <= 0 || d2 <= 0) {
      out.textContent = "Nhập hai đường kính hợp lệ (cùng đơn vị).";
      out.className = "result show";
      out.style.background = "#fdeeee";
      out.style.color = "#d14343";
      return;
    }
    const ratio = Math.pow(d1 / d2, 2);
    out.innerHTML = `Công suất gom ánh sáng ∝ D² → kính 1 thu được gấp <b>${ratio.toFixed(2)}×</b> ánh sáng so với kính 2.`;
    out.className = "result show";
    out.style.background = "#eefaf1";
    out.style.color = "#1f9d55";
  });
}

// --- Photometry (Module 05) ---
// Pogson's equation: m2 - m1 = -2.5 log10(F2/F1)  (verified in data/verify/verify_photometry_formulas.py)
function initPogsonCalc() {
  const form = document.getElementById("calc-pogson");
  if (!form) return;
  form.querySelector("button").addEventListener("click", () => {
    const f1 = parseFloat(document.getElementById("pg-f1").value);
    const f2 = parseFloat(document.getElementById("pg-f2").value);
    const out = document.getElementById("pg-result");
    if (!f1 || !f2 || f1 <= 0 || f2 <= 0) {
      out.textContent = "Nhập hai giá trị flux dương hợp lệ.";
      out.className = "result show";
      out.style.background = "#fdeeee";
      out.style.color = "#d14343";
      return;
    }
    const deltaM = -2.5 * Math.log10(f2 / f1);
    out.innerHTML = `m₂ − m₁ = −2.5 log₁₀(F₂/F₁) = <b>${deltaM.toFixed(3)}</b> mag ${deltaM < 0 ? "(sao 2 sáng hơn sao 1)" : deltaM > 0 ? "(sao 2 mờ hơn sao 1)" : "(hai sao sáng bằng nhau)"}`;
    out.className = "result show";
    out.style.background = "#eefaf1";
    out.style.color = "#1f9d55";
  });
}

// Distance modulus: m - M = 5 log10(r/10pc)  =>  r = 10^((m-M)/5 + 1) pc
function initDistanceModulusCalc() {
  const form = document.getElementById("calc-distmod");
  if (!form) return;
  form.querySelector("button").addEventListener("click", () => {
    const m = parseFloat(document.getElementById("dm-m").value);
    const M = parseFloat(document.getElementById("dm-M").value);
    const out = document.getElementById("dm-result");
    if (isNaN(m) || isNaN(M)) {
      out.textContent = "Nhập cả cấp sao biểu kiến m và cấp sao tuyệt đối M.";
      out.className = "result show";
      out.style.background = "#fdeeee";
      out.style.color = "#d14343";
      return;
    }
    const mu = m - M;
    const r_pc = Math.pow(10, mu / 5 + 1);
    out.innerHTML = `Mô đun khoảng cách μ = m − M = <b>${mu.toFixed(2)}</b> mag &nbsp;→&nbsp; r = 10^((m−M)/5+1) = <b>${r_pc.toLocaleString(undefined, { maximumFractionDigits: 1 })} pc</b>`;
    out.className = "result show";
    out.style.background = "#eefaf1";
    out.style.color = "#1f9d55";
  });
}

// --- Detectors / CCD (Module 03) ---
// lambda_max (um) = 1.24 / Eg(eV)  (verified: Si Eg=1.11eV -> 1.117um, slide rounds to 1.12um)
function initBandGapCalc() {
  const form = document.getElementById("calc-bandgap");
  if (!form) return;
  form.querySelector("button").addEventListener("click", () => {
    const Eg = parseFloat(document.getElementById("bg-eg").value);
    const out = document.getElementById("bg-result");
    if (!Eg || Eg <= 0) {
      out.textContent = "Nhập độ rộng vùng cấm Eg (eV) dương.";
      out.className = "result show";
      out.style.background = "#fdeeee";
      out.style.color = "#d14343";
      return;
    }
    const lambdaMax = 1.24 / Eg;
    out.innerHTML = `λ_max = 1.24 / Eg = <b>${lambdaMax.toFixed(3)} μm</b> — photon có bước sóng dài hơn giá trị này không đủ năng lượng để bứt electron hoá trị lên vùng dẫn.`;
    out.className = "result show";
    out.style.background = "#eefaf1";
    out.style.color = "#1f9d55";
  });
}

// Noise after co-adding N bias/dark frames: sigma_N = sigma_1 / sqrt(N)
function initCoaddNoiseCalc() {
  const form = document.getElementById("calc-coadd");
  if (!form) return;
  form.querySelector("button").addEventListener("click", () => {
    const sigma1 = parseFloat(document.getElementById("ca-sigma").value);
    const n = parseFloat(document.getElementById("ca-n").value);
    const out = document.getElementById("ca-result");
    if (!sigma1 || sigma1 <= 0 || !n || n <= 0) {
      out.textContent = "Nhập nhiễu 1 ảnh và số ảnh N hợp lệ.";
      out.className = "result show";
      out.style.background = "#fdeeee";
      out.style.color = "#d14343";
      return;
    }
    const sigmaN = sigma1 / Math.sqrt(n);
    out.innerHTML = `Co-add ${n} ảnh zero/dark → nhiễu còn lại σ_N = σ₁/√N = <b>${sigmaN.toFixed(3)}</b> (cùng đơn vị với σ₁), giảm ${Math.sqrt(n).toFixed(2)}× so với 1 ảnh đơn.`;
    out.className = "result show";
    out.style.background = "#eefaf1";
    out.style.color = "#1f9d55";
  });
}

// --- Atmosphere: coordinates & extinction (Module 01, Part 2) ---
// Alt-az from HA-Dec (slide 37 of Part 2): sin(a)=sin(d)sin(phi)+cos(d)cos(phi)cos(H)
// verified against the culmination identity 90-|phi-delta| in
// data/verify/verify_part2_and_classic_formulas.py
function initAltitudeCalc() {
  const form = document.getElementById("calc-altitude");
  if (!form) return;
  form.querySelector("button").addEventListener("click", () => {
    const phi = parseFloat(document.getElementById("alt-phi").value);
    const delta = parseFloat(document.getElementById("alt-delta").value);
    const H = parseFloat(document.getElementById("alt-H").value);
    const out = document.getElementById("alt-result");
    if ([phi, delta, H].some((v) => isNaN(v))) {
      out.textContent = "Nhập đủ vĩ độ φ, xích vĩ δ, góc giờ H (độ).";
      out.className = "result show";
      out.style.background = "#fdeeee";
      out.style.color = "#d14343";
      return;
    }
    const toRad = (d) => (d * Math.PI) / 180;
    const toDeg = (r) => (r * 180) / Math.PI;
    const phiR = toRad(phi), deltaR = toRad(delta), HR = toRad(H);
    const sinA = Math.sin(deltaR) * Math.sin(phiR) + Math.cos(deltaR) * Math.cos(phiR) * Math.cos(HR);
    const altitude = toDeg(Math.asin(sinA));
    const airmass = altitude > 0 ? 1 / Math.sin(toRad(altitude)) : NaN;
    const maxAlt = 90 - Math.abs(phi - delta);
    out.innerHTML = `Độ cao a = <b>${altitude.toFixed(2)}°</b> (z = ${(90 - altitude).toFixed(2)}°)` +
      (altitude > 0 ? ` &nbsp;→&nbsp; airmass X ≈ <b>${airmass.toFixed(3)}</b> (xấp xỉ phẳng song song)` : ` &nbsp;(sao đang ở dưới chân trời)`) +
      `<br>Độ cao cực đại khi qua kinh tuyến (H=0): <b>${maxAlt.toFixed(2)}°</b> (= 90° − |φ−δ|)`;
    out.className = "result show";
    out.style.background = "#eefaf1";
    out.style.color = "#1f9d55";
  });
}

// Airmass (plane-parallel, sec z) + extinction correction: m0 = m_obs - k*X
function initExtinctionCalc() {
  const form = document.getElementById("calc-extinction");
  if (!form) return;
  form.querySelector("button").addEventListener("click", () => {
    const z = parseFloat(document.getElementById("ex-z").value);
    const mObs = parseFloat(document.getElementById("ex-mobs").value);
    const k = parseFloat(document.getElementById("ex-k").value);
    const out = document.getElementById("ex-result");
    if ([z, mObs, k].some((v) => isNaN(v)) || z < 0 || z >= 90) {
      out.textContent = "Nhập z (0-89.9°), cấp sao quan sát, và hệ số tiêu tán k hợp lệ.";
      out.className = "result show";
      out.style.background = "#fdeeee";
      out.style.color = "#d14343";
      return;
    }
    const X = 1 / Math.cos((z * Math.PI) / 180);
    const m0 = mObs - k * X;
    out.innerHTML = `Airmass X = sec(z) = <b>${X.toFixed(3)}</b> &nbsp;→&nbsp; cấp sao đã hiệu chỉnh tiêu tán m₀ = m_obs − kX = <b>${m0.toFixed(3)}</b> mag ${z > 60 ? "<br><span style='color:#d14343'>⚠️ z&gt;60°: xấp xỉ phẳng song song sec(z) kém chính xác, nên dùng mô hình vỏ cầu.</span>" : ""}`;
    out.className = "result show";
    out.style.background = "#eefaf1";
    out.style.color = "#1f9d55";
  });
}

document.addEventListener("DOMContentLoaded", () => {
  initRayleighCalc();
  initPlateScaleCalc();
  initLightGatheringCalc();
  initPogsonCalc();
  initDistanceModulusCalc();
  initBandGapCalc();
  initCoaddNoiseCalc();
  initAltitudeCalc();
  initExtinctionCalc();
});
