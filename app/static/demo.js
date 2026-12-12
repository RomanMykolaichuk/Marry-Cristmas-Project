"use strict";
const $=id=>document.getElementById(id);
const defaultQuestion="Which group had the larger mean paired learning gain? Give both gains, the difference in points, and evidence.";
let observations=[],busy=false;
const currentQuestion=()=>$("question").value.trim();
const actions=["dataset","discover","baseline","grounded","compare","invalid","recover","reset","default-question","check-groq"];
function lock(value){busy=value;for(const id of actions)$(id).disabled=value;$("provider").disabled=value;$("question").disabled=value;$("baseline").disabled=value||!currentQuestion();$("grounded").disabled=value||!currentQuestion();$("export").disabled=value||!observations.length;}
async function request(url,body){const response=await fetch(url,body===undefined?{}:{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify(body)});return {http_status:response.status,data:await response.json()};}
function record(kind,data){observations.push({kind,observed_at:new Date().toISOString(),...data});$("export-status").textContent=observations.length+" observed responses recorded.";renderEvidence();}
function json(id,value){$(id).textContent=JSON.stringify(value,null,2);}
async function perform(fn){if(busy)return;lock(true);try{await fn();}catch{ $("export-status").textContent="Local request failed; no response was recorded. Check the host and retry."; }finally{lock(false);}}
$("dataset").addEventListener("click",()=>perform(async()=>{$("rows").replaceChildren();$("source-status").textContent="Reading source…";const r=await request("/api/dataset");record("dataset_preview",r);if(!r.data.ok){$("source-status").textContent=r.data.error||"Dataset unavailable.";return;}for(const row of r.data.records){const tr=document.createElement("tr");for(const v of [row.id,row.group,row.pre_test,row.post_test]){const td=document.createElement("td");td.textContent=v;tr.append(td);}$("rows").append(tr);}$("source-status").textContent=r.data.count+" source records loaded. Not an MCP call.";}));
$("discover").addEventListener("click",()=>perform(async()=>{$("schemas").textContent="Discovering…";const r=await request("/api/tools");record("real_mcp_discovery",r);json("schemas",r.data);$("source-status").textContent=r.data.ok?r.data.tools.length+" real MCP tools discovered.":"Discovery failed.";}));
async function config(){try{const r=await request("/api/providers");const p=r.data.providers[$("provider").value];$("provider-status").textContent=p.configured?"Configured: "+p.model+" (not live-verified).":p.note;}catch{$("provider-status").textContent="Configuration unavailable. Direct mode remains usable.";}}
function clearComparison(){for(const id of ["baseline","grounded"]){$(id+"-status").textContent="NOT CHECKED";$(id+"-answer").textContent="No answer yet.";$(id+"-evidence").textContent="No evidence.";$(id+"-question").textContent="Question not sent yet.";} $("comparison-status").textContent="Both modes use the same question and selected provider. Previous observations remain in the export.";lock(false);}
$("question").addEventListener("input",clearComparison);
$("provider").addEventListener("change",()=>{clearComparison();config();});
$("default-question").addEventListener("click",()=>{$("question").value=defaultQuestion;clearComparison();});
$("check-groq").addEventListener("click",()=>perform(async()=>{$("groq-check-status").textContent="Checking Groq model catalogue…";try{const r=await request("/api/providers/groq/check",{});$("groq-check-status").textContent=r.data.note||"Catalogue check failed.";record("groq_catalogue_check",r);}catch{$("groq-check-status").textContent="Local connection failed; no catalogue response.";throw new Error("connection");}}));
config();
function ask(id,withTools){const question=currentQuestion();if(!question||question.length>1500)return;const provider=$("provider").value;return perform(async()=>{$(id+"-question").textContent="Question: "+question;$(id+"-status").textContent="Request in progress…";$(id+"-answer").textContent="No answer yet.";$(id+"-evidence").textContent="No evidence.";try{const r=await request("/api/chat",{provider,prompt:question,with_tools:withTools});record(withTools?"model_with_tools":"model_without_tools",{question,requested_provider:provider,...r});const d=r.data;$(id+"-status").textContent=d.evidence_status||"Request rejected";$(id+"-answer").textContent=d.answer||d.error||"No answer.";json(id+"-evidence",{question,provider:d.provider,model:d.model,calls:d.calls,trace:d.trace});}catch{$(id+"-status").textContent="Connection failure — no observed model response.";throw new Error("connection");}});}
$("baseline").addEventListener("click",()=>ask("baseline",false));$("grounded").addEventListener("click",()=>ask("grounded",true));
function direct(name,args){return perform(async()=>{$("direct-status").textContent="Executing real MCP call…";$("direct-result").textContent="No result yet."; $("direct-trace").textContent="No trace yet.";try{const r=await request("/api/tools/call",{name,arguments:args});record("real_direct_mcp",{requested_tool:name,requested_arguments:args,...r});$("direct-status").textContent=r.data.ok?"SUCCESS": "REJECTED OR FAILED";json("direct-result",r.data.ok?r.data.result:{error:r.data.error||"Request failed."});json("direct-trace",r.data.trace||null);}catch{$("direct-status").textContent="Connection failure — no observed response.";throw new Error("connection");}});}
$("compare").addEventListener("click",()=>direct("compare_groups",{group_a:"A",group_b:"B"}));$("invalid").addEventListener("click",()=>direct("get_group_data",{group:"C"}));$("recover").addEventListener("click",()=>direct("get_group_data",{group:"A"}));
$("export").addEventListener("click",()=>{if(!observations.length)return;const blob=new Blob([JSON.stringify({format:"mcp3-instructor-observations-v2",current_question:currentQuestion(),origin:"local_browser_observations",observations},null,2)],{type:"application/json"});const url=URL.createObjectURL(blob);const a=document.createElement("a");a.href=url;a.download="mcp-demo-observations.json";document.body.append(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(url),1000);});
$("reset").addEventListener("click",()=>{observations=[];$("question").value=defaultQuestion;clearComparison();$("groq-check-status").textContent="Groq catalogue not checked.";$("rows").replaceChildren();$("source-status").textContent="Not checked."; $("schemas").textContent="No discovery yet.";for(const id of ["baseline","grounded"]){$(id+"-status").textContent="NOT CHECKED";$(id+"-answer").textContent="No answer yet.";$(id+"-evidence").textContent="No evidence.";} $("direct-status").textContent="NOT CHECKED";$("direct-result").textContent="No execution yet."; $("direct-trace").textContent="No trace yet."; $("export-status").textContent="No observations yet.";renderEvidence();lock(false);});


// Render untrusted provider text only via textContent; never interpret it as markup.
function node(tag,value){const el=document.createElement(tag);if(value!==undefined)el.textContent=String(value);return el;}
function pretty(value){return value===undefined?"Not recorded":typeof value==="string"?value:JSON.stringify(value,null,2);}
function compact(value,limit=180){const s=typeof value==="string"?value:JSON.stringify(value??null);return s.length>limit?s.slice(0,limit)+"…":s;}
function evidenceStatus(o){
  const d=o.data||{}, trace=d.trace||{};
  const status=d.evidence_status||trace.status;
  const names={tool_backed:"Tool call succeeded",no_tool_call:"No tool call",tool_errors:"Tool errors",provider_error:"Provider error",timeout:"Timeout",connection_error:"Connection error",rejected:"Rejected",limit_reached:"Limit reached",success:"Success",tool_error:"Tool error"};
  if(status&&names[status])return names[status];
  if(d.ok===false||o.http_status>=400)return "Failed";
  if(o.kind==="groq_catalogue_check")return d.listed?"Model listed":"Model not listed";
  return d.ok===true?"Success":"Unknown";
}
function resultSummary(o){
  const d=o.data||{};
  if(d.error)return compact(d.error);
  if(o.kind==="dataset_preview"&&d.ok)return d.count+" source records (not an MCP call)";
  if(o.kind==="real_mcp_discovery"&&d.ok)return (d.tools||[]).length+" tools discovered";
  if(o.kind==="groq_catalogue_check")return compact(d.note||"No catalogue result");
  if(o.kind==="real_direct_mcp"&&d.ok){
    const r=d.result||{};
    if(typeof r.difference==="number")return "A/B comparison: "+r.mean_gain_a+" vs "+r.mean_gain_b+"; difference "+r.difference+" points";
    if(typeof r.count==="number")return r.count+" records returned"+(r.group?" for group "+r.group:"");
    if(typeof r.mean_gain==="number")return "Mean gain: "+r.mean_gain+" points";
    return compact(d.result);
  }
  return compact(d.answer||d.detail||"No answer recorded");
}
function renderEvidence(){
  const body=$("evidence-rows");body.replaceChildren();
  let successfulCalls=0,noCalls=0,failures=0;
  for(const [i,o] of observations.entries()){
    const d=o.data||{}, trace=d.trace||{}, status=evidenceStatus(o);
    const calls=Array.isArray(d.calls)?d.calls:[];
    successfulCalls+=calls.filter(c=>c.status==="success").length;
    if(o.kind==="real_direct_mcp"&&d.ok&&trace.status==="success")successfulCalls++;
    if(d.evidence_status==="no_tool_call")noCalls++;
    if(d.ok===false||o.http_status>=400||["Tool errors","Tool error","Rejected","Timeout","Provider error","Connection error","Limit reached","Failed"].includes(status))failures++;
    const row=node("tr");
    const time=node("td");time.append(node("strong",i+1),node("small",new Date(o.observed_at).toLocaleTimeString()));row.append(time);
    const modes={dataset_preview:"Dataset preview",real_mcp_discovery:"MCP discovery",model_without_tools:"AI without tools",model_with_tools:"AI with MCP enabled",real_direct_mcp:"Direct MCP call",groq_catalogue_check:"Groq access check"};
    const mode=node("td",modes[o.kind]||o.kind);if(d.provider||o.requested_provider)mode.append(node("small",[d.provider||o.requested_provider,d.model].filter(Boolean).join(" / ")));row.append(mode);
    const tool=d.tool||o.requested_tool;
    const args=d.arguments||o.requested_arguments;
    const inputs=node("td",o.question|| (tool?tool+" "+compact(args,120):o.kind==="groq_catalogue_check"?"Configured model catalogue":"—"));
    if(calls.length)inputs.append(node("small",calls.map(c=>c.name).join(", ")));
    row.append(inputs);
    const result=node("td",resultSummary(o));
    const details=node("details");details.append(node("summary","Full observation"));
    if(o.question)details.append(node("h4","Question sent"),node("p",o.question));
    if(d.answer)details.append(node("h4","Model answer"),node("p",d.answer));
    if(d.error)details.append(node("h4","Error"),node("p",d.error));
    if(tool)details.append(node("h4","Direct tool and inputs"),node("pre",pretty({name:tool,arguments:args})));
    for(const c of calls){details.append(node("h4","Tool: "+c.name+" — "+c.status),node("p","Arguments"),node("pre",pretty(c.arguments)),node("p",c.status==="success"?"Returned result":"Error or rejection"),node("pre",pretty(c.status==="success"?c.result:c.error)));}
    if(d.result!==undefined)details.append(node("h4","Returned result"),node("pre",pretty(d.result)));
    details.append(node("h4","Technical evidence"),node("pre",pretty(o)));
    result.append(details);row.append(result);
    const state=node("td",status);state.className=["Success","Tool call succeeded","Model listed"].includes(status)?"evidence-good": ["No tool call","Model not listed","Unknown"].includes(status)?"evidence-neutral":"evidence-bad";
    state.append(node("small","HTTP "+(o.http_status??"not recorded")));row.append(state);
    row.append(node("td",typeof trace.elapsed_ms==="number"?(trace.elapsed_ms/1000).toFixed(3)+" s":"—"));
    body.append(row);
  }
  if(!observations.length){const tr=node("tr"),td=node("td","Run an experiment to populate the table.");td.colSpan=6;tr.append(td);body.append(tr);}
  $("evidence-summary").textContent=observations.length+" observed responses · "+successfulCalls+" successful MCP tool calls · "+noCalls+" model answers without a tool call · "+failures+" responses with errors or rejection. Counts describe observations, not assessment.";
}
