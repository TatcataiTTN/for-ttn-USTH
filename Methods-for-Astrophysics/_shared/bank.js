// Reusable question-bank engine: MCQ + essay, filter by category/level/source,
// "wrong-only" review, localStorage progress. Pattern adapted from the PTIT
// interactive template (references/10-ptit-interactive-template.md) and scoped
// down for a single static page (no server, no pagination server-side).
//
// Expected globals before this script runs: BANK_KEY (string), BANK_DATA = { mcq: [...], essay: [...] }
// MCQ item: {id,q,opts,correct,explain,level,topic,src,origin,mon}
// Essay item: {id,q,sol,level,topic,src,origin,mon}
(function () {
  const PAGE_SIZE = 15;
  let state = {
    tab: "mcq",
    category: "all",
    level: "all",
    origin: "all",
    wrongOnly: false,
    page: 1,
    order: "original", // or "shuffled"
    shuffledMcq: null,
  };

  function progressKey() {
    return `bank:${BANK_KEY}`;
  }

  function loadProgress() {
    try {
      return JSON.parse(localStorage.getItem(progressKey()) || "{}");
    } catch (e) {
      return {};
    }
  }

  function saveProgress(p) {
    localStorage.setItem(progressKey(), JSON.stringify(p));
  }

  function markAnswer(id, correct) {
    const p = loadProgress();
    p[id] = { correct, ts: Date.now() };
    saveProgress(p);
  }

  function markDone(id, done) {
    const p = loadProgress();
    p[id] = Object.assign({}, p[id], { done });
    saveProgress(p);
  }

  function categories(items) {
    const set = new Set(items.map((i) => i.topic));
    return Array.from(set);
  }

  function filterItems(items) {
    const progress = loadProgress();
    return items.filter((it) => {
      if (state.category !== "all" && it.topic !== state.category) return false;
      if (state.level !== "all" && String(it.level) !== state.level) return false;
      if (state.origin !== "all" && it.origin !== state.origin) return false;
      if (state.wrongOnly) {
        const rec = progress[it.id];
        if (!rec || rec.correct !== false) return false;
      }
      return true;
    });
  }

  function escText(s) {
    const d = document.createElement("div");
    d.textContent = s;
    return d.innerHTML;
  }

  function renderFilters(root, items) {
    const cats = categories(items);
    const bar = root.querySelector(".bank-filters");
    bar.innerHTML = `
      <select class="f-category">
        <option value="all">Tất cả chủ đề</option>
        ${cats.map((c) => `<option value="${escText(c)}">${escText(c)}</option>`).join("")}
      </select>
      <select class="f-level">
        <option value="all">Mọi mức</option>
        <option value="1">Mức 1</option>
        <option value="2">Mức 2</option>
        <option value="3">Mức 3</option>
      </select>
      <select class="f-origin">
        <option value="all">Nguồn gốc gốc/bổ sung</option>
        <option value="goc">Câu gốc</option>
        <option value="bo_sung">Bổ sung</option>
      </select>
      <label class="f-wrong-label"><input type="checkbox" class="f-wrong"> Chỉ câu đã sai</label>
      <button class="f-shuffle" type="button">🔀 Xáo trộn</button>
      <button class="f-reset" type="button">↺ Về thứ tự gốc</button>
    `;
    bar.querySelector(".f-category").addEventListener("change", (e) => {
      state.category = e.target.value;
      state.page = 1;
      render(root);
    });
    bar.querySelector(".f-level").addEventListener("change", (e) => {
      state.level = e.target.value;
      state.page = 1;
      render(root);
    });
    bar.querySelector(".f-origin").addEventListener("change", (e) => {
      state.origin = e.target.value;
      state.page = 1;
      render(root);
    });
    bar.querySelector(".f-wrong").addEventListener("change", (e) => {
      state.wrongOnly = e.target.checked;
      state.page = 1;
      render(root);
    });
    bar.querySelector(".f-shuffle").addEventListener("click", () => {
      state.order = "shuffled";
      state.shuffledMcq = shuffle(BANK_DATA.mcq.map((x) => x.id));
      state.page = 1;
      render(root);
    });
    bar.querySelector(".f-reset").addEventListener("click", () => {
      state.order = "original";
      state.page = 1;
      render(root);
    });
  }

  function shuffle(arr) {
    const a = arr.slice();
    for (let i = a.length - 1; i > 0; i--) {
      const j = Math.floor(Math.random() * (i + 1));
      [a[i], a[j]] = [a[j], a[i]];
    }
    return a;
  }

  function renderTabs(root) {
    const tabs = root.querySelector(".bank-tabs");
    tabs.innerHTML = `
      <button class="tab-btn ${state.tab === "mcq" ? "active" : ""}" data-tab="mcq">Trắc nghiệm</button>
      <button class="tab-btn ${state.tab === "essay" ? "active" : ""}" data-tab="essay">Tự luận</button>
    `;
    tabs.querySelectorAll(".tab-btn").forEach((b) =>
      b.addEventListener("click", () => {
        state.tab = b.dataset.tab;
        state.page = 1;
        render(root);
      })
    );
  }

  function mcqCard(item, progress) {
    const rec = progress[item.id];
    const answered = rec !== undefined && rec.correct !== undefined;
    const originTag =
      item.origin === "bo_sung"
        ? '<span class="tag pending" style="margin-left:6px">➕ Bổ sung</span>'
        : '<span class="tag" style="margin-left:6px">Gốc</span>';
    const optsHtml = item.opts
      .map((opt, idx) => {
        let cls = "";
        if (answered) {
          if (idx === item.correct) cls = "correct";
          else if (rec.chosen === idx) cls = "wrong";
        }
        return `<label class="${cls}"><input type="radio" name="${item.id}" value="${idx}" ${answered ? "disabled" : ""}> ${escText(opt)}</label>`;
      })
      .join("");
    return `
      <div class="bank-q" data-id="${item.id}">
        <p><b>${escText(item.id)}</b> <span class="source-tag">${escText(item.topic)} · mức ${item.level}</span>${originTag}</p>
        <p>${escText(item.q)}</p>
        <div class="opts">${optsHtml}</div>
        <div class="bank-explain" style="${answered ? "" : "display:none"}">
          <p class="l-exp">${escText(item.explain)}</p>
          <p class="source-note">Nguồn: ${escText(item.src)}</p>
        </div>
        <div class="bank-actions">
          <button class="btn-redo" type="button" style="${answered ? "" : "display:none"}">↺ Làm lại câu này</button>
        </div>
      </div>`;
  }

  function essayCard(item, progress) {
    const rec = progress[item.id];
    const done = rec && rec.done;
    const originTag =
      item.origin === "bo_sung"
        ? '<span class="tag pending" style="margin-left:6px">➕ Bổ sung</span>'
        : '<span class="tag" style="margin-left:6px">Gốc</span>';
    return `
      <div class="bank-q essay" data-id="${item.id}">
        <p><b>${escText(item.id)}</b> <span class="source-tag">${escText(item.topic)} · mức ${item.level}</span>${originTag}</p>
        <p>${escText(item.q)}</p>
        <details ${done ? "open" : ""}>
          <summary>Xem lời giải</summary>
          <p class="l-sol" style="white-space:pre-line">${escText(item.sol)}</p>
          <p class="source-note">Nguồn: ${escText(item.src)}</p>
        </details>
        <label class="done-label"><input type="checkbox" class="chk-done" ${done ? "checked" : ""}> Đánh dấu đã làm được</label>
      </div>`;
  }

  function render(root) {
    const progress = loadProgress();
    renderTabs(root);
    const allItems = state.tab === "mcq" ? BANK_DATA.mcq : BANK_DATA.essay;
    renderFilters(root, state.tab === "mcq" ? BANK_DATA.mcq : BANK_DATA.essay);

    let items = filterItems(allItems);
    if (state.tab === "mcq" && state.order === "shuffled" && state.shuffledMcq) {
      const byId = Object.fromEntries(items.map((i) => [i.id, i]));
      items = state.shuffledMcq.map((id) => byId[id]).filter(Boolean);
    }

    const total = items.length;
    const totalPages = Math.max(1, Math.ceil(total / PAGE_SIZE));
    state.page = Math.min(state.page, totalPages);
    const pageItems = items.slice((state.page - 1) * PAGE_SIZE, state.page * PAGE_SIZE);

    const listEl = root.querySelector(".bank-list");
    const countEl = root.querySelector(".bank-count");
    countEl.textContent = `${total} câu (đang xem ${pageItems.length}, trang ${state.page}/${totalPages})`;

    listEl.innerHTML = pageItems
      .map((it) => (state.tab === "mcq" ? mcqCard(it, progress) : essayCard(it, progress)))
      .join("");

    if (state.tab === "mcq") {
      listEl.querySelectorAll(".bank-q").forEach((card) => {
        const id = card.dataset.id;
        const item = BANK_DATA.mcq.find((x) => x.id === id);
        card.querySelectorAll('input[type="radio"]').forEach((inp) => {
          inp.addEventListener("change", () => {
            const chosen = parseInt(inp.value, 10);
            const correct = chosen === item.correct;
            markAnswer(id, correct);
            // store chosen too
            const p = loadProgress();
            p[id].chosen = chosen;
            saveProgress(p);
            render(root);
            const el = root.querySelector(`.bank-q[data-id="${CSS.escape(id)}"]`);
            if (el) el.scrollIntoView({ block: "nearest" });
          });
        });
        const redoBtn = card.querySelector(".btn-redo");
        if (redoBtn) {
          redoBtn.addEventListener("click", () => {
            const p = loadProgress();
            delete p[id];
            saveProgress(p);
            render(root);
          });
        }
      });
    } else {
      listEl.querySelectorAll(".chk-done").forEach((chk) => {
        const card = chk.closest(".bank-q");
        const id = card.dataset.id;
        chk.addEventListener("change", () => markDone(id, chk.checked));
      });
    }

    renderPager(root, totalPages);
    renderScoreboard(root, progress);
  }

  function renderPager(root, totalPages) {
    const pager = root.querySelector(".bank-pager");
    if (totalPages <= 1) {
      pager.innerHTML = "";
      return;
    }
    let html = "";
    for (let p = 1; p <= totalPages; p++) {
      html += `<button class="page-btn ${p === state.page ? "active" : ""}" data-p="${p}">${p}</button>`;
    }
    pager.innerHTML = html;
    pager.querySelectorAll(".page-btn").forEach((b) =>
      b.addEventListener("click", () => {
        state.page = parseInt(b.dataset.p, 10);
        render(root);
      })
    );
  }

  function renderScoreboard(root, progress) {
    const board = root.querySelector(".bank-scoreboard");
    if (!board) return;
    const mcqIds = BANK_DATA.mcq.map((x) => x.id);
    let correct = 0,
      answered = 0;
    mcqIds.forEach((id) => {
      const r = progress[id];
      if (r && r.correct !== undefined) {
        answered++;
        if (r.correct) correct++;
      }
    });
    const essayIds = BANK_DATA.essay.map((x) => x.id);
    const doneCount = essayIds.filter((id) => progress[id] && progress[id].done).length;
    board.textContent = `Trắc nghiệm: ${correct}/${answered} đúng (đã làm ${answered}/${mcqIds.length}) · Tự luận: ${doneCount}/${essayIds.length} đã đánh dấu xong`;
  }

  window.initBank = function (rootSelector) {
    const root = document.querySelector(rootSelector);
    if (!root) return;
    render(root);
  };
})();
