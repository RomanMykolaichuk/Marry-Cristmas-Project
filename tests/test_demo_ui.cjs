const test=require("node:test"),assert=require("node:assert/strict"),fs=require("node:fs"),vm=require("node:vm");
test("same editable question, no stale comparison, actual request evidence",async()=>{
 const elements=new Map(), requests=[];
 function element(id){if(!elements.has(id))elements.set(id,{value:id==="provider"?"groq":id==="question"?"Test question?":"",textContent:"",disabled:false,handlers:{},addEventListener(event,fn){this.handlers[event]=fn;},replaceChildren(){},append(){}});return elements.get(id);}
 const ctx={document:{getElementById:element},fetch:async(url,opts)=>{if(url==="/api/providers")return {status:200,json:async()=>({providers:{groq:{configured:true,model:"demo"}}})};requests.push({url,body:JSON.parse(opts.body)});return {status:200,json:async()=>({provider:"groq",model:"demo",answer:"answer",evidence_status:"no_tool_call",calls:[]})};}};
 vm.runInNewContext(fs.readFileSync("app/static/demo.js","utf8"),ctx);
 await element("baseline").handlers.click();await element("grounded").handlers.click();
 assert.equal(requests[0].body.prompt,"Test question?");assert.equal(requests[1].body.prompt,requests[0].body.prompt);
 assert.equal(requests[0].body.with_tools,false);assert.equal(requests[1].body.with_tools,true);
 assert.equal(JSON.parse(element("baseline-evidence").textContent).question,"Test question?");
 element("question").value="New question?";element("question").handlers.input();
 assert.equal(element("baseline-status").textContent,"NOT CHECKED");assert.equal(element("grounded-status").textContent,"NOT CHECKED");
 await element("baseline").handlers.click();assert.equal(requests[2].body.prompt,"New question?");
 element("question").value=" ";element("question").handlers.input();assert.equal(element("baseline").disabled,true);await element("baseline").handlers.click();assert.equal(requests.length,3);
});
