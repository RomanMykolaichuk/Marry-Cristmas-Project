/* Pure deterministic teaching calculations. No model or protocol calls. */
(function(root) {
  "use strict";
  const records = Object.freeze([[1,"A",45,68],[2,"A",52,75],[3,"A",48,70],[4,"A",60,81],[5,"A",55,76],[6,"B",47,55],[7,"B",53,59],[8,"B",50,62],[9,"B",58,65],[10,"B",52,58]].map(r=>Object.freeze({id:r[0],group:r[1],pre_test:r[2],post_test:r[3]})));
  function score(v) { if (typeof v !== "number" || !Number.isInteger(v) || v < 0 || v > 100) throw new Error("Every score must be an integer from 0 to 100; missing scores are not zero."); return v; }
  function experiment(a0,a1,b0,b1) { const a=score(a1)-score(a0),b=score(b1)-score(b0);return {a,b,difference:a-b,winner:a===b?"tie":a>b?"A":"B"}; }
  function group(g) { if (!["A","B"].includes(g)) throw new Error("Unknown group. Choose A or B."); return records.filter(r=>r.group===g); }
  function gain(g) {const rows=group(g);return Math.round(rows.reduce((n,r)=>n+r.post_test-r.pre_test,0)/rows.length*100)/100;}
  function tool(name,args) { if(name==="get_group_data"){const rows=group(args.group);return {group:args.group,count:rows.length,records:rows};} if(name==="calculate_learning_gain") return {group:args.group,mean_gain:gain(args.group),unit:"score points"}; if(name==="compare_groups"){const a=gain(args.group_a),b=gain(args.group_b);if(args.group_a===args.group_b)throw new Error("Choose two different groups.");return {group_a:args.group_a,group_b:args.group_b,mean_gain_a:a,mean_gain_b:b,difference:Math.round((a-b)*100)/100,unit:"score points"};} throw new Error("Select a known tool."); }
  function matches(question,name,args) {return (question==="compare"&&name==="compare_groups"&&args.group_a==="A"&&args.group_b==="B")||(question==="gain"&&name==="calculate_learning_gain"&&args.group==="A")||(question==="records"&&name==="get_group_data"&&args.group==="A");}
  const api={records,experiment,tool,matches};if(typeof module==="object"&&module.exports)module.exports=api;else root.MCPPlayground=api;
})(typeof globalThis!=="undefined"?globalThis:this);
