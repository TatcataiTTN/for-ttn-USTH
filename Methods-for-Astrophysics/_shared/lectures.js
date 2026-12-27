// Language toggle (EN / EN+VI / VI, remembered via localStorage) + lightbox for slide images.
(function () {
  const LANG_KEY = "astro_pta_lang";

  function applyLang(lang) {
    document.body.classList.remove("lang-en", "lang-vi", "lang-both");
    document.body.classList.add("lang-" + lang);
    document.querySelectorAll(".lang-switch button[data-lang]").forEach((b) => {
      b.classList.toggle("active", b.dataset.lang === lang);
    });
  }

  function initLangSwitch() {
    const saved = localStorage.getItem(LANG_KEY) || "both";
    applyLang(saved);
    document.querySelectorAll(".lang-switch button[data-lang]").forEach((btn) => {
      btn.addEventListener("click", () => {
        localStorage.setItem(LANG_KEY, btn.dataset.lang);
        applyLang(btn.dataset.lang);
      });
    });
  }

  // Side-by-side split (EN|VI instead of EN-above-VI) + order swap (VI-first vs
  // EN-first), per build-complete-self-study-system 22-lecture-walkthrough-
  // standard.md §6. Stored on <html>, mirrored in localStorage, applied early
  // (see the inline <head> script in the page) to avoid a layout flash on load.
  const SPLIT_KEY = "astro_pta_split";
  const ORDER_KEY = "astro_pta_order";

  function applyOrder(order) {
    document.querySelectorAll(".l-en").forEach((en) => {
      const next = en.nextElementSibling;
      const prev = en.previousElementSibling;
      const vi = next && next.classList.contains("l-vi") ? next
        : (prev && prev.classList.contains("l-vi") ? prev : null);
      if (!vi) return;
      if (order === "vi-en") en.parentNode.insertBefore(vi, en);
      else en.parentNode.insertBefore(en, vi);
    });
  }

  function setSplitButtonState() {
    const html = document.documentElement;
    document.querySelectorAll(".split-btn").forEach((b) => {
      b.classList.toggle("active", b.dataset.split === html.getAttribute("data-split"));
    });
    document.querySelectorAll(".order-btn").forEach((b) => {
      b.classList.toggle("active", b.dataset.order === html.getAttribute("data-order"));
    });
  }

  function initSplitOrder() {
    const html = document.documentElement;
    // Buttons stay visible even outside "both" mode (see pitfalls.md): clicking
    // one switches language to "both" in the same handler, so the effect is
    // visible immediately without a separate "EN+VI" click first.
    document.querySelectorAll(".split-btn").forEach((btn) => {
      btn.addEventListener("click", () => {
        localStorage.setItem(SPLIT_KEY, btn.dataset.split);
        html.setAttribute("data-split", btn.dataset.split);
        if (localStorage.getItem(LANG_KEY) !== "both") {
          localStorage.setItem(LANG_KEY, "both");
          applyLang("both");
        }
        setSplitButtonState();
      });
    });
    document.querySelectorAll(".order-btn").forEach((btn) => {
      btn.addEventListener("click", () => {
        localStorage.setItem(ORDER_KEY, btn.dataset.order);
        html.setAttribute("data-order", btn.dataset.order);
        applyOrder(btn.dataset.order);
        if (localStorage.getItem(LANG_KEY) !== "both") {
          localStorage.setItem(LANG_KEY, "both");
          applyLang("both");
        }
        setSplitButtonState();
      });
    });
    // Apply the saved order to the DOM once on load (split is pure CSS, no DOM change needed).
    applyOrder(localStorage.getItem(ORDER_KEY) || "en-vi");
    setSplitButtonState();
  }

  const LEVEL_KEY = "astro_pta_level_filter";

  function countVisible() {
    const cards = document.querySelectorAll(".slide-card");
    let visible = 0;
    cards.forEach((c) => {
      if (getComputedStyle(c).display !== "none") visible++;
    });
    return { visible, total: cards.length };
  }

  function updateLevelCount() {
    const el = document.querySelector(".level-filter .lf-count");
    if (!el) return;
    const { visible, total } = countVisible();
    el.textContent = `Đang hiện ${visible}/${total} slide`;
  }

  function applyLevelFilter(level) {
    document.body.classList.remove("lf-core-plus", "lf-core-only");
    if (level === "core-plus") document.body.classList.add("lf-core-plus");
    else if (level === "core-only") document.body.classList.add("lf-core-only");
    document.querySelectorAll(".level-filter button[data-level]").forEach((b) => {
      b.classList.toggle("active", b.dataset.level === level);
    });
    updateLevelCount();
  }

  function initLevelFilter() {
    const bar = document.querySelector(".level-filter");
    if (!bar) return;
    const saved = localStorage.getItem(LEVEL_KEY) || "all";
    applyLevelFilter(saved);
    bar.querySelectorAll("button[data-level]").forEach((btn) => {
      btn.addEventListener("click", () => {
        localStorage.setItem(LEVEL_KEY, btn.dataset.level);
        applyLevelFilter(btn.dataset.level);
      });
    });
  }

  function initToggleAllSolutions() {
    const btn = document.getElementById("toggle-all-sol");
    if (!btn) return;
    btn.addEventListener("click", () => {
      const details = document.querySelectorAll(".ex-card details");
      const anyClosed = Array.from(details).some((d) => !d.open);
      details.forEach((d) => (d.open = anyClosed));
    });
  }

  function initLightbox() {
    const buttons = Array.from(document.querySelectorAll(".slide-img-btn"));
    if (buttons.length === 0) return;
    const lb = document.getElementById("lightbox");
    const lbImg = document.getElementById("lb-img");
    const lbCounter = document.getElementById("lb-counter");
    let idx = 0;
    let scrollY = 0;

    function show(i) {
      idx = (i + buttons.length) % buttons.length;
      const img = buttons[idx].querySelector("img");
      lbImg.src = img.src;
      lbImg.alt = img.alt;
      lbCounter.textContent = `${idx + 1} / ${buttons.length}`;
    }

    function open(i) {
      scrollY = window.scrollY;
      show(i);
      lb.classList.add("open");
      document.body.style.overflow = "hidden";
    }

    function close() {
      lb.classList.remove("open");
      document.body.style.overflow = "";
      window.scrollTo(0, scrollY);
      buttons[idx].scrollIntoView({ block: "center" });
    }

    buttons.forEach((b, i) => {
      b.addEventListener("click", (e) => {
        e.preventDefault();
        open(i);
      });
    });

    document.getElementById("lb-close").addEventListener("click", close);
    document.getElementById("lb-prev").addEventListener("click", () => show(idx - 1));
    document.getElementById("lb-next").addEventListener("click", () => show(idx + 1));
    lb.addEventListener("click", (e) => {
      if (e.target === lb) close();
    });

    document.addEventListener("keydown", (e) => {
      if (!lb.classList.contains("open")) return;
      if (e.key === "Escape") close();
      else if (e.key === "ArrowLeft" || e.key === "PageUp") show(idx - 1);
      else if (e.key === "ArrowRight" || e.key === "PageDown" || e.key === " ") show(idx + 1);
      else if (e.key === "Home") show(0);
      else if (e.key === "End") show(buttons.length - 1);
    });

    // basic touch swipe
    let touchStartX = null;
    lb.addEventListener("touchstart", (e) => (touchStartX = e.touches[0].clientX));
    lb.addEventListener("touchend", (e) => {
      if (touchStartX === null) return;
      const dx = e.changedTouches[0].clientX - touchStartX;
      if (dx > 40) show(idx - 1);
      else if (dx < -40) show(idx + 1);
      touchStartX = null;
    });
  }

  document.addEventListener("DOMContentLoaded", () => {
    initLangSwitch();
    initSplitOrder();
    initLevelFilter();
    initToggleAllSolutions();
    initLightbox();
  });
})();
