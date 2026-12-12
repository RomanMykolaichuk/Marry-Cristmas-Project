"use strict";
const $ = id => document.getElementById(id);
let tools = [], selected = null, busy = false, lastResult = null;
function status(message, error = false) {
  $("status").textContent = message;
  $("status").classList.toggle("error", error);
}
function setBusy(value) {
  busy = value;
  $("discover").disabled = value;
  $("execute").disabled = value || !selected;
  document.querySelectorAll(".tool").forEach(button => button.disabled = value);
}
function addTrace(trace) {
  if (!trace) return;
  const item = document.createElement("li");
  const heading = document.createElement("strong");
  heading.textContent = trace.status + " · " + trace.elapsed_ms + " ms · " + trace.transport;
  item.append(heading);
  const id = document.createElement("div");
  id.className = "muted"; id.textContent = trace.id; item.append(id);
  const events = document.createElement("ul");
  for (const event of trace.events || []) {
    const li = document.createElement("li"); li.textContent = event; events.append(li);
  }
  item.append(events); $("trace").prepend(item);
  while ($("trace").children.length > 20) $("trace").lastElementChild.remove();
}
async function request(url, options) {
  const response = await fetch(url, options);
  const data = await response.json();
  addTrace(data.trace);
  if (!response.ok || data.ok === false) throw new Error(typeof data.detail === "string" ? data.detail : data.error || "Request rejected.");
  return data;
}
function select(tool) {
  selected = tool;
  document.querySelectorAll(".tool").forEach(button => button.setAttribute("aria-pressed", String(button.dataset.name === tool.name)));
  $("description").textContent = tool.description;
  $("schema").textContent = JSON.stringify(tool.input_schema, null, 2);
  $("fields").replaceChildren();
  const schema = tool.input_schema;
  const required = schema.required || [];
  for (const [name, property] of Object.entries(schema.properties || {})) {
    const label = document.createElement("label"); label.htmlFor = "arg-" + name;
    label.textContent = name + (required.includes(name) ? " (required)" : "");
    const input = document.createElement("input"); input.id = label.htmlFor; input.name = name;
    input.required = required.includes(name); input.autocomplete = "off"; input.maxLength = 512;
    input.dataset.type = property.type || "string";
    if (property.type === "number" || property.type === "integer") {
      input.type = "number"; input.step = property.type === "integer" ? "1" : "any";
    } else {
      input.type = "text";
      if (property.type === "boolean") input.placeholder = "true or false";
      if (property.type === "object" || property.type === "array") input.placeholder = "Enter JSON";
    }
    if (property.default !== undefined) input.value = typeof property.default === "string" ? property.default : JSON.stringify(property.default);
    $("fields").append(label, input);
  }
  $("execute").disabled = busy;
}
function renderTools() {
  $("tools").replaceChildren();
  for (const tool of tools) {
    const button = document.createElement("button"); button.className = "tool";
    button.type = "button"; button.dataset.name = tool.name;
    button.textContent = tool.name; button.setAttribute("aria-pressed", "false");
    const description = document.createElement("span"); description.textContent = tool.description;
    button.append(description); button.addEventListener("click", () => select(tool));
    $("tools").append(button);
  }
  if (tools.length) select(tools[0]);
}
function resetResult() {
  lastResult = null; $("copy").disabled = true;
  $("summary").replaceChildren(); $("result").textContent = "No execution yet.";
}
$("discover").addEventListener("click", async () => {
  if (busy) return;
  setBusy(true); status("Connecting to the local MCP server…"); resetResult();
  selected = null; tools = []; $("tools").replaceChildren(); $("fields").replaceChildren();
  $("schema").textContent = "No tool selected."; $("description").textContent = "Select a tool after discovery.";
  try {
    const data = await request("/api/tools"); tools = data.tools; renderTools();
    status("Discovered " + tools.length + " real MCP tools.");
  } catch (error) { status("Discovery failed: " + error.message + " Check the local server and retry.", true); }
  finally { setBusy(false); }
});
$("tool-form").addEventListener("submit", async event => {
  event.preventDefault(); if (!selected || busy) return;
  setBusy(true); resetResult(); status("Executing " + selected.name + "…");
  try {
    const args = {};
    for (const input of $("fields").querySelectorAll("input")) {
      if (!input.required && input.value === "") continue;
      const type = input.dataset.type;
      args[input.name] = type === "string" ? input.value : JSON.parse(input.value);
    }
    const data = await request("/api/tools/call", {method:"POST", headers:{"Content-Type":"application/json"}, body:JSON.stringify({name:selected.name,arguments:args})});
    lastResult = JSON.stringify(data.result, null, 2); $("result").textContent = lastResult; $("copy").disabled = false;
    for (const [key, label] of [["mean_gain","Mean gain"],["difference","Difference"],["count","Records"]]) {
      if (typeof data.result[key] !== "number") continue;
      const card = document.createElement("div"); card.className = "metric";
      const value = document.createElement("strong"); value.textContent = key === "count" ? data.result[key] : data.result[key].toFixed(1);
      card.append(value, document.createTextNode(label + (key === "count" ? "" : " (points)"))); $("summary").append(card);
    }
    status("Tool executed successfully. Verify the structured result and trace.");
  } catch (error) { $("result").textContent = "No valid result. " + error.message; status("Execution failed: " + error.message, true); }
  finally { setBusy(false); }
});
$("clear").addEventListener("click", () => $("trace").replaceChildren());
$("copy").addEventListener("click", async () => {
  if (!lastResult) return;
  try { await navigator.clipboard.writeText(lastResult); status("Result copied."); }
  catch { status("Select and copy the result manually.", true); }
});

let datasetLoading = false;
async function loadDataset() {
  if (datasetLoading) return;
  datasetLoading = true;
  $("refresh-dataset").disabled = true;
  $("dataset-rows").replaceChildren();
  $("dataset-status").textContent = "Loading the source dataset…";
  $("dataset-status").classList.remove("dataset-error");
  try {
    const data = await request("/api/dataset");
    for (const row of data.records) {
      const tr = document.createElement("tr");
      for (const value of [row.id, row.group, row.pre_test, row.post_test, row.post_test - row.pre_test]) {
        const td = document.createElement("td"); td.textContent = value; tr.append(td);
      }
      $("dataset-rows").append(tr);
    }
    const groups = [...new Set(data.records.map(row => row.group))].sort();
    $("dataset-status").textContent = data.count + " records · " + groups.length + " groups (" + groups.join(", ") + ")";
  } catch (error) {
    $("dataset-status").textContent = "Dataset unavailable: " + error.message;
    $("dataset-status").classList.add("dataset-error");
  } finally {
    datasetLoading = false;
    $("refresh-dataset").disabled = false;
  }
}
$("view-dataset").addEventListener("click", () => {
  const show = $("dataset-panel").hidden;
  $("dataset-panel").hidden = !show;
  $("view-dataset").setAttribute("aria-expanded", String(show));
  $("view-dataset").textContent = show ? "Hide synthetic dataset" : "View synthetic dataset";
  if (show) loadDataset();
});
$("refresh-dataset").addEventListener("click", loadDataset);

let chatBusy = false, configuration = {}, lastEvidence = null;
async function checkProviders() {
  try {
    const data = await request("/api/providers"); configuration = data.providers; showProvider();
  } catch { $("provider-status").textContent = "Configuration check unavailable. Direct tools remain usable."; }
}
function showProvider() {
  const info = configuration[$("provider").value];
  $("provider-status").textContent = !info ? "Configuration not checked." :
    info.configured ? "Configured model: " + info.model + " (live connection not yet verified)." : info.note;
}
$("provider").addEventListener("change", showProvider);
function clearChat() {
  lastEvidence = null; $("chat-copy").disabled = true;
  $("chat-answer").textContent = "No answer yet."; $("chat-evidence").textContent = "No tool calls yet.";
  $("chat-status").textContent = "No model request yet.";
}
$("chat-reset").addEventListener("click", clearChat);
$("chat-form").addEventListener("submit", async event => {
  event.preventDefault(); if (chatBusy) return;
  const prompt = $("chat-prompt").value.trim(); if (!prompt) return;
  clearChat(); chatBusy = true; $("chat-send").disabled = true; $("chat-reset").disabled = true;
  $("chat-status").textContent = "Waiting for model and optional MCP calls…";
  try {
    const response = await fetch("/api/chat", {method:"POST", headers:{"Content-Type":"application/json"},
      body:JSON.stringify({provider:$("provider").value, prompt, with_tools:$("chat-mode").value==="with-tools"})});
    const data = await response.json(); addTrace(data.trace);
    if (!data.evidence_status) throw new Error("Request was rejected.");
    $("chat-status").textContent = data.evidence_status === "tool_backed" ?
      "MCP call succeeded. Verify the model wording against the actual result." :
      "Evidence status: " + data.evidence_status + ". No verified final answer is implied.";
    $("chat-answer").textContent = data.answer || data.error || "No answer.";
    lastEvidence = JSON.stringify({provider:data.provider,model:data.model,status:data.evidence_status,calls:data.calls,trace:data.trace},null,2);
    $("chat-evidence").textContent = lastEvidence; $("chat-copy").disabled = false;
  } catch (error) { $("chat-status").textContent = "Model request failed: " + error.message + ". Try direct tools."; }
  finally { chatBusy = false; $("chat-send").disabled = false; $("chat-reset").disabled = false; }
});
$("chat-copy").addEventListener("click", async () => {
  if (!lastEvidence) return;
  try { await navigator.clipboard.writeText(lastEvidence); $("chat-status").textContent = "Evidence copied."; }
  catch { $("chat-status").textContent = "Select and copy the evidence manually."; }
});
checkProviders();

let diagnosticReport = null;
$("run-diagnostics").addEventListener("click", async () => {
  $("run-diagnostics").disabled = true; $("copy-diagnostics").disabled = true;
  diagnosticReport = null; $("diagnostics-report").textContent = "No report yet.";
  $("diagnostics-status").textContent = "Checking local reference…";
  try {
    const data = await request("/api/diagnostics");
    diagnosticReport = JSON.stringify(data, null, 2);
    $("diagnostics-report").textContent = diagnosticReport;
    $("diagnostics-status").textContent = "Core diagnostics: " + data.core_status + ". Optional providers not live-tested.";
    $("copy-diagnostics").disabled = false;
  } catch {
    $("diagnostics-status").textContent = "Cannot run diagnostics. Check the local web host.";
  } finally { $("run-diagnostics").disabled = false; }
});
$("copy-diagnostics").addEventListener("click", async () => {
  if (!diagnosticReport) return;
  try { await navigator.clipboard.writeText(diagnosticReport); $("diagnostics-status").textContent = "Diagnostic report copied."; }
  catch { $("diagnostics-status").textContent = "Select and copy the report manually."; }
});
