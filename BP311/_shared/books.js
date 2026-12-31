/* Textbook questions (books.html): instant feedback on multiple choice, rubric ticks, and a filter by origin.
   Progress is kept in localStorage only (key bp311:books). */
(function(){
"use strict";
var KEY = "bp311:books", saved = {};
try{ saved = JSON.parse(localStorage.getItem(KEY)) || {}; }catch(e){}
if(!saved.mcq) saved.mcq = {}; if(!saved.rub) saved.rub = {};
function save(){ try{ localStorage.setItem(KEY, JSON.stringify(saved)); }catch(e){} }
function all(sel, el){ return [].slice.call((el || document).querySelectorAll(sel)); }
function score(){
  var out = document.getElementById("bookscore"); if(!out) return;
  var ids = all(".bq[data-c]").map(function(b){ return b.getAttribute("data-id"); });
  var done = ids.filter(function(i){ return i in saved.mcq; });
  var right = done.filter(function(i){ return saved.mcq[i] === 1; }).length;
  out.textContent = done.length ? "You have answered " + done.length + " of the " + ids.length + " multiple-choice questions, and " + right + " of your answers are correct." : "";
}
all(".bq[data-c]").forEach(function(box){
  var id = box.getAttribute("data-id"), correct = box.getAttribute("data-c").split(",").map(Number);
  var opts = all("button.opt", box), check = box.querySelector("button.check"), sol = box.querySelector("details.sol"), answered = false;
  function grade(chosen){
    if(answered) return; answered = true;
    var ok = chosen.length === correct.length && chosen.every(function(k){ return correct.indexOf(k) >= 0; });
    opts.forEach(function(b){
      var k = +b.getAttribute("data-k"); b.setAttribute("data-done", "1");
      if(correct.indexOf(k) >= 0) b.classList.add("right"); else if(chosen.indexOf(k) >= 0) b.classList.add("wrong");
    });
    var verdict = document.createElement("p"); verdict.className = "verdict " + (ok ? "ok" : "no"); verdict.setAttribute("role", "status");
    verdict.textContent = ok ? "Your answer is correct." : "Your answer is not correct.";
    sol.parentNode.insertBefore(verdict, sol); sol.open = true; if(check) check.disabled = true;
    saved.mcq[id] = ok ? 1 : 0; save(); score();
  }
  opts.forEach(function(b){
    b.addEventListener("click", function(){
      if(answered) return;
      if(check){ b.classList.toggle("picked"); b.setAttribute("aria-pressed", b.classList.contains("picked")); }
      else grade([+b.getAttribute("data-k")]);
    });
  });
  if(check) check.addEventListener("click", function(){
    var chosen = opts.filter(function(b){ return b.classList.contains("picked"); }).map(function(b){ return +b.getAttribute("data-k"); });
    if(chosen.length) grade(chosen);
  });
});
all(".bq").forEach(function(box){
  var id = box.getAttribute("data-id");
  all("input[data-r]", box).forEach(function(c){
    var k = id + ":" + c.getAttribute("data-r"); c.checked = !!saved.rub[k];
    c.addEventListener("change", function(){ saved.rub[k] = c.checked; save(); });
  });
});
var filter = document.getElementById("kindfilter");
if(filter) filter.addEventListener("change", function(){
  var v = filter.value;
  all(".bq").forEach(function(b){ b.hidden = v !== "all" && b.getAttribute("data-kind") !== v; });
});
score();
})();
