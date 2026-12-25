// Reusable, dependency-free scored-exam engine.
// Markup contract:
//   <div class="exam" data-exam-key="...">
//     <div class="exam-mcq" data-correct="0..3" data-points="0.5">
//       <p class="exam-q">...</p>
//       <div class="exam-opts"><label><input type="radio" name="..."> text</label> x4</div>
//     </div> (repeat)
//     <div class="exam-essay" data-points="2">
//       <p class="exam-q">...</p>
//       <textarea class="exam-answer" placeholder="Viết câu trả lời của bạn..."></textarea>
//       <details><summary>Xem đáp án mẫu / Show model answer</summary>
//         <div class="exam-model">...</div>
//       </details>
//       <div class="exam-selfscore">
//         Tự chấm: <label><input type="radio" name="..." value="0">0đ</label>
//                  <label><input type="radio" name="..." value="1">1đ</label>
//                  <label><input type="radio" name="..." value="2">2đ (đủ ý)</label>
//       </div>
//     </div>
//     <button class="exam-submit">Nộp bài / Tính điểm</button>
//     <div class="exam-result" style="display:none"></div>
//   </div>
(function () {
  function initExam(root) {
    const key = root.dataset.examKey || "exam_default";
    const storageKey = "astro_pta_exam_" + key;
    const mcqs = Array.from(root.querySelectorAll(".exam-mcq"));
    const essays = Array.from(root.querySelectorAll(".exam-essay"));

    mcqs.forEach((q, qi) => {
      const correctIdx = parseInt(q.dataset.correct, 10);
      const labels = q.querySelectorAll(".exam-opts label");
      const name = "mcq" + qi + "_" + key;
      labels.forEach((label) => {
        const input = label.querySelector("input");
        input.name = name;
      });
      labels.forEach((label, idx) => {
        const input = label.querySelector("input");
        input.addEventListener("change", () => {
          labels.forEach((l) => l.classList.remove("correct", "wrong", "picked"));
          label.classList.add("picked");
          q.dataset.picked = String(idx);
        });
      });
    });

    essays.forEach((e, ei) => {
      const radios = e.querySelectorAll(".exam-selfscore input");
      radios.forEach((r) => {
        r.name = "essay" + ei + "_" + key;
        r.addEventListener("change", () => {
          e.dataset.selfscore = r.value;
        });
      });
      const ta = e.querySelector(".exam-answer");
      if (ta) {
        const savedAnswer = localStorage.getItem(storageKey + "_essay" + ei);
        if (savedAnswer) ta.value = savedAnswer;
        ta.addEventListener("input", () => {
          localStorage.setItem(storageKey + "_essay" + ei, ta.value);
        });
      }
    });

    const btn = root.querySelector(".exam-submit");
    const resultBox = root.querySelector(".exam-result");
    if (btn) {
      btn.addEventListener("click", () => {
        let mcqScore = 0;
        let mcqMax = 0;
        let mcqAnswered = 0;
        mcqs.forEach((q) => {
          const pts = parseFloat(q.dataset.points || "0.5");
          mcqMax += pts;
          const correctIdx = parseInt(q.dataset.correct, 10);
          const labels = q.querySelectorAll(".exam-opts label");
          const picked = q.dataset.picked;
          if (picked !== undefined) {
            mcqAnswered++;
            labels.forEach((l, idx) => {
              l.classList.remove("picked");
              if (idx === correctIdx) l.classList.add("correct");
              else if (idx === parseInt(picked, 10)) l.classList.add("wrong");
            });
            if (parseInt(picked, 10) === correctIdx) mcqScore += pts;
          } else {
            labels[correctIdx] && labels[correctIdx].classList.add("correct");
          }
        });

        let essayScore = 0;
        let essayMax = 0;
        let essayGraded = 0;
        essays.forEach((e) => {
          const pts = parseFloat(e.dataset.points || "2");
          essayMax += pts;
          if (e.dataset.selfscore !== undefined) {
            essayGraded++;
            essayScore += parseFloat(e.dataset.selfscore);
          }
          const details = e.querySelector("details");
          if (details) details.open = true;
        });

        const total = mcqScore + essayScore;
        const totalMax = mcqMax + essayMax;
        resultBox.style.display = "block";
        resultBox.innerHTML =
          `<b>Trắc nghiệm:</b> ${mcqScore.toFixed(1)}/${mcqMax.toFixed(1)}đ ` +
          `(${mcqAnswered}/${mcqs.length} câu đã trả lời)<br>` +
          `<b>Tự luận (tự chấm):</b> ${essayScore.toFixed(1)}/${essayMax.toFixed(1)}đ ` +
          `(${essayGraded}/${essays.length} câu đã tự chấm)<br>` +
          `<b style="font-size:1.3em">Tổng: ${total.toFixed(1)} / ${totalMax.toFixed(1)}đ</b>` +
          (essayGraded < essays.length
            ? `<br><span style="color:#a33">⚠️ Chưa tự chấm hết phần tự luận — điểm tự luận ở trên chỉ tính các câu đã chọn mức điểm.</span>`
            : "");
        localStorage.setItem(
          storageKey,
          JSON.stringify({ mcqScore, essayScore, total, date: new Date().toISOString() })
        );
        resultBox.scrollIntoView({ behavior: "smooth", block: "center" });
      });
    }
  }

  document.querySelectorAll(".exam").forEach(initExam);
})();
