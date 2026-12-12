const test=require("node:test"),assert=require("node:assert/strict"),fs=require("node:fs"),vm=require("node:vm");
test("same editable question, no stale comparison, actual request evidence",async()=>{
 const elements=new Map(), requests=[];
 function element(id){if(!elements.has(id))elements.set(id,{value:id==="provider"?"groq":id==="question"?"Test question?":"",textContent:"",disabled:false,handlers:{},addEventListener(event,fn){this.handlers[event]=fn;},children:[],replaceChildren(){this.children=[];},append(...nodes){this.children.push(...nodes);}});return elements.get(id);}
 const ctx={document:{getElementById:element,createElement:tag=>({tag,textContent:"",children:[],append(...nodes){this.children.push(...nodes);}})},fetch:async(url,opts)=>{if(url==="/api/providers")return {status:200,json:async()=>({providers:{groq:{configured:true,model:"demo"}}})};requests.push({url,body:JSON.parse(opts.body)});return {status:200,json:async()=>({provider:"groq",model:"demo",answer:"answer",evidence_status:"no_tool_call",calls:[]})};}};
 vm.runInNewContext(fs.readFileSync("app/static/demo.js","utf8"),ctx);
 await element("baseline").handlers.click();await element("grounded").handlers.click();
 assert.equal(requests[0].body.prompt,"Test question?");assert.equal(requests[1].body.prompt,requests[0].body.prompt);
 assert.equal(requests[0].body.with_tools,false);assert.equal(requests[1].body.with_tools,true);
 assert.equal(JSON.parse(element("baseline-evidence").textContent).question,"Test question?");
 element("question").value="New question?";element("question").handlers.input();
 assert.equal(element("baseline-status").textContent,"NOT CHECKED");assert.equal(element("grounded-status").textContent,"NOT CHECKED");
 await element("baseline").handlers.click();assert.equal(requests[2].body.prompt,"New question?");
 element("question").value=" ";element("question").handlers.input();assert.equal(element("baseline").disabled,true);await element("baseline").handlers.click();assert.equal(requests.length,3);
 assert.equal(element("evidence-rows").children.length,3);
 assert.match(element("evidence-summary").textContent,/3 model answers without a tool call/);
 element("reset").handlers.click();assert.match(element("evidence-summary").textContent,/^0 observed responses/);assert.equal(element("evidence-rows").children.length,1);
});

test("evidence table distinguishes actual direct and model calls, failures and catalogue results",async()=>{
 const elements=new Map();
 function make(tag){return {tag,textContent:"",children:[],value:"",disabled:false,handlers:{},addEventListener(e,f){this.handlers[e]=f;},replaceChildren(){this.children=[];},append(...nodes){this.children.push(...nodes);}};}
 function element(id){if(!elements.has(id)){const e=make(id);e.value=id==="provider"?"groq":id==="question"?"Compare A and B":"";elements.set(id,e);}return elements.get(id);}
 const ctx={document:{getElementById:element,createElement:make},fetch:async()=>({status:200,json:async()=>({providers:{groq:{configured:true,model:"demo"}}})})};
 vm.runInNewContext(fs.readFileSync("app/static/demo.js","utf8"),ctx);
 vm.runInNewContext(`record("real_direct_mcp",{http_status:200,requested_tool:"compare_groups",requested_arguments:{group_a:"A",group_b:"B"},data:{ok:true,result:{mean_gain_a:22,mean_gain_b:7.8,difference:14.2},trace:{status:"success",elapsed_ms:123}}});
 record("model_with_tools",{http_status:200,question:"<script>not markup</script>",data:{ok:true,evidence_status:"tool_backed",answer:"Answer",calls:[{name:"compare_groups",arguments:{group_a:"A",group_b:"B"},status:"success",result:{difference:14.2}}]}});
 record("model_without_tools",{http_status:503,question:"Example",data:{ok:false,evidence_status:"provider_error",error:"Groq HTTP 403",calls:[]}});
 record("groq_catalogue_check",{http_status:200,data:{ok:true,listed:true,note:"Catalogue reachable"}})`,ctx);
 const rows=element("evidence-rows").children;
 assert.equal(rows.length,4);
 assert.match(rows[0].children[3].textContent,/14.2 points/);
 assert.equal(rows[0].children[5].textContent,"0.123 s");
 assert.equal(rows[1].children[2].textContent,"<script>not markup</script>");
 assert.equal(rows[1].children[4].textContent,"Tool call succeeded");
 assert.equal(rows[2].children[4].textContent,"Provider error");
 assert.equal(rows[3].children[4].textContent,"Model listed");
 assert.match(element("evidence-summary").textContent,/2 successful MCP tool calls/);
 assert.match(element("evidence-summary").textContent,/1 responses with errors or rejection/);
});
