"use strict";
const $ = (id) => document.getElementById(id);
let latest = null;
const fields = [$("profile"), $("job"), $("custom-skills")];
function refreshCounts() {
  for (const field of fields) {
    const counter = $(field.id + "-count");
    if (counter) counter.textContent = field.value.length.toLocaleString() + " / 25,000 characters";
  }
}
function invalidate() {
  latest = null;
  $("results").hidden = true;
  $("message").textContent = "";
  refreshCounts();
}
for (const field of fields) field.addEventListener("input", invalidate);
$("sample").addEventListener("click", () => {
  $("profile").value = "BCA graduate. Built Python projects and practiced SQL queries, Excel pivot tables, Git and GitHub. Interested in data analytics and problem solving.";
  $("job").value = "Junior Data Analyst: Python, SQL, Excel, Power BI, data cleaning, data visualization, statistics and communication skills. Experience with Git is helpful.";
  invalidate();
});
$("clear").addEventListener("click", () => {
  for (const field of fields) field.value = "";
  invalidate();
  $("profile").focus();
});
function chips(id, items, fallback) {
  const target = $(id);
  target.replaceChildren();
  if (!items.length) {
    const p = document.createElement("span");
    p.className = "empty"; p.textContent = fallback; target.appendChild(p);
  }
  for (const name of items) {
    const chip = document.createElement("span");
    chip.className = "chip"; chip.textContent = name; target.appendChild(chip);
  }
}
function list(id, items, key, empty) {
  const target = $(id);
  target.replaceChildren();
  if (!items.length) {
    const li = document.createElement("li");
    li.className = "empty"; li.textContent = empty; target.appendChild(li);
  }
  for (const item of items) {
    const li = document.createElement("li");
    const title = document.createElement("strong"); title.textContent = item.skill;
    const detail = document.createElement("span"); detail.textContent = item[key];
    li.append(title, detail); target.appendChild(li);
  }
}
function render(data) {
  $("coverage").textContent = data.coverage === null ? "N/A" : data.coverage + "%";
  $("coverage-bar").value = data.coverage ?? 0;
  $("coverage-bar").setAttribute("aria-label", "Skill coverage");
  $("coverage-bar").hidden = data.coverage === null;
  $("coverage-desc").textContent = data.coverage === null ? "No known job skills detected; try a clearer description." : data.matched.length + " of " + data.job_skills.length + " recognized job skills";
  $("similarity").textContent = data.text_similarity + "%";
  $("similarity-bar").value = data.text_similarity;
  $("similarity-bar").setAttribute("aria-label", "Text similarity");
  $("gap-count").textContent = data.missing.length;
  chips("matched", data.matched, "No recognized overlapping skills.");
  chips("missing", data.missing, "No recognized missing skills.");
  list("tasks", data.learning_tasks, "task", "No tasks suggested. Review the job description manually.");
  list("questions", data.interview_questions, "question", "No questions generated. Try a description with specific skills.");
  $("note").textContent = data.note;
  $("results").hidden = false;
}
$("analysis-form").addEventListener("submit", async (event) => {
  event.preventDefault();
  const profile = $("profile").value, job = $("job").value;
  const customSkills = $("custom-skills").value.split(/[\n,]/).map((skill) => skill.trim()).filter(Boolean);
  $("message").textContent = "";
  $("analyze").disabled = true;
  try {
    const response = await fetch("/api/analyze", {
      method: "POST", headers: {"Content-Type":"application/json"},
      body: JSON.stringify({profile, job, custom_skills: customSkills})
    });
    let data;
    try { data = await response.json(); }
    catch { throw new Error("The local server returned an unreadable response. Restart it with python app.py and try again."); }
    if (!response.ok) throw new Error(data.error || "Analysis failed.");
    // Editing while a request is running invalidates that response.
    if ($("profile").value !== profile || $("job").value !== job || $("custom-skills").value.split(/[\n,]/).map((skill) => skill.trim()).filter(Boolean).join("\0") !== customSkills.join("\0")) return;
    latest = data; render(data);
    $("message").textContent = "Analysis complete. Review your report below.";
  } catch (error) {
    $("message").textContent = error instanceof TypeError
      ? "Can't reach SkillMap Studio. Check that python app.py is still running in the terminal, then try again."
      : error.message || "Analysis failed. Check your inputs and try again.";
  } finally { $("analyze").disabled = false; }
});
$("export").addEventListener("click", () => {
  if (!latest) return;
  const blob = new Blob([JSON.stringify(latest, null, 2)], {type:"application/json"});
  const url = URL.createObjectURL(blob);
  const link = document.createElement("a");
  link.href = url; link.download = "skillmap-report.json"; link.click();
  setTimeout(() => URL.revokeObjectURL(url), 1000);
});
