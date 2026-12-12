"use strict";
const key = "mcp3-learning-progress-v1";
const boxes = Array.from(document.querySelectorAll("input[data-day]"));
let stored = [];
let storageAvailable = true;
try { const raw = JSON.parse(localStorage.getItem(key) || "[]"); if (Array.isArray(raw)) stored = raw.filter(x => typeof x === "string" && /^[0-5]$/.test(x)); }
catch { storageAvailable = false; }
for (const box of boxes) box.checked = stored.includes(box.dataset.day);
function update() {
  const done = boxes.filter(b => b.checked).map(b => b.dataset.day);
  document.getElementById("progress").value = done.length;
  document.getElementById("progress-label").textContent = done.length + " of " + boxes.length + " missions marked complete";
  if (storageAvailable) { try { localStorage.setItem(key, JSON.stringify(done)); } catch { storageAvailable = false; } }
  document.getElementById("storage-status").textContent = storageAvailable ? "Progress stays in your browser. Self-reported, not assessment." : "Progress is available in this tab only.";
}
for (const box of boxes) box.addEventListener("change", update);
document.getElementById("reset-progress").addEventListener("click", () => { for (const box of boxes) box.checked = false; update(); });
update();
