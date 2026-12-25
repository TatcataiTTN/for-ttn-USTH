// Simple, dependency-free quiz engine.
// Markup contract: <div class="quiz" data-quiz="...">, each question is
// <div class="quiz-q" data-correct="INDEX"> with .opts > label (one per option).
(function () {
  function initQuiz(root) {
    const questions = root.querySelectorAll(".quiz-q");
    questions.forEach((q) => {
      const correctIdx = parseInt(q.dataset.correct, 10);
      const labels = q.querySelectorAll(".opts label");
      labels.forEach((label, idx) => {
        const input = label.querySelector("input");
        input.addEventListener("change", () => {
          labels.forEach((l) => l.classList.remove("correct", "wrong"));
          if (idx === correctIdx) {
            label.classList.add("correct");
          } else {
            label.classList.add("wrong");
            labels[correctIdx].classList.add("correct");
          }
          q.dataset.answered = idx === correctIdx ? "1" : "0";
        });
      });
    });

    const btn = root.querySelector(".btn-check");
    const scoreBox = root.querySelector(".quiz-score");
    if (btn) {
      btn.addEventListener("click", () => {
        let correct = 0;
        questions.forEach((q) => {
          if (q.dataset.answered === "1") correct++;
        });
        scoreBox.style.display = "block";
        scoreBox.textContent = `Điểm: ${correct}/${questions.length} câu đúng.`;
      });
    }
  }

  document.querySelectorAll(".quiz").forEach(initQuiz);
})();
