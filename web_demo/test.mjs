import assert from "node:assert/strict";
import {scan} from "./scanner.js";
import {searchSource} from "./api/leads.js";
const sample=[{id:"a",text:"Expert says report 17."},{id:"b",text:" expert says REPORT 17. "},{id:"c",text:"Expert says report 18."},{id:"d",text:"Another explanation"}];
const result=scan(sample);
assert.equal(result.count,4);assert.equal(result.duplicates,1);assert.equal(result.groups.length,3);assert.equal(result.groups[0].authority,true);assert.equal(result.groups[0].detail,true);assert.equal(result.pairs.length,3);
assert.throws(()=>scan([]));assert.throws(()=>scan([{text:"x".repeat(1601)}]));
let called="";
const r=await searchSource("discussion","AI & testing",async url=>{called=url;return {hits:[{objectID:"123",story_title:"Example",comment_text:"<p>Hello &amp; world</p>",created_at:"2026-12-01T00:00:00Z"}]}});
assert.equal(new URL(called).searchParams.get("query"),"AI & testing");assert.equal(r[0].text,"Hello & world");assert.equal(r[0].url,"https://news.ycombinator.com/item?id=123");
const w=await searchSource("reference","AI",async()=>({query:{search:[{pageid:12,title:"AI",snippet:"<span>Background</span>"}]}}));assert.equal(w[0].url,"https://en.wikipedia.org/?curid=12");
console.log("Live search mapping and browser scan checks passed");

import {rankSources,diversify,highlights} from "./cinema.js";
import {prompts,parseAnswer} from "./api/reason.js";
assert.deepEqual(highlights("Experts say report 17 is definitely ready.","report").map(x=>x.kind),["detail","detail","certainty"]);
assert.equal(highlights("Expert says report 17.","report")[0].kind,"authority");
const ranked=rankSources([{id:"a",text:"other",title:"unrelated",kind:"comment"},{id:"b",text:"report 17",title:"report",kind:"reference"}],"report");assert.equal(ranked[0].id,"b");assert.equal(diversify(ranked,2).length,2);
const p=prompts({query:"Why?",items:[{text:"Test report 1",source:"Fixture"}],notes:""});assert.equal(p.standard.length,2);assert.equal(p.guided.length,2);const invalidRef=parseAnswer(JSON.stringify({decision:"HOLD",answer:"Unknown",next:"Check",hypotheses:[{name:"A",support:"x",missing:"y",ids:["P8","C1","Source 1"]}]}),1);assert.deepEqual(invalidRef.hypotheses[0].ids,["P1"]);assert.equal(invalidRef.hypotheses[0].unresolved_references,2);assert.deepEqual(JSON.parse(p.guided[1].content).groups[0].source_ids,["P1"]);assert(!JSON.parse(p.guided[1].content).groups[0].id);

import reasonHandler from "./api/reason.js";
const oldFlag=process.env.FORESIGHT_HOSTED_QWEN;process.env.FORESIGHT_HOSTED_QWEN="true";
let statusBody;await reasonHandler({method:"GET",headers:{"x-vercel-oidc-token":"fixture-only"}},{setHeader(){},status(){return this},json(x){statusBody=x}});assert.equal(statusBody.enabled,true);assert(!JSON.stringify(statusBody).includes("fixture-only"));
if(oldFlag===undefined)delete process.env.FORESIGHT_HOSTED_QWEN;else process.env.FORESIGHT_HOSTED_QWEN=oldFlag;

import {gatewayError} from "./api/reason.js";
assert.match(gatewayError(403,"customer_verification_required"),/verification/);
assert.match(gatewayError(402,"quota_for_entity_exceeded"),/budget/);
assert.equal(parseAnswer(' ```json\n'+JSON.stringify({decision:"HOLD",answer:"Unknown",next:"Check",hypotheses:[{name:"A",support:"x",missing:"y",ids:["P1"]}]})+'\n``` ',1).decision,"HOLD");

const fifty=Array.from({length:50},(_,i)=>({id:"item-"+i,text:"Distinct example "+i,source:"Fixture"}));assert.equal(scan(fifty).count,50);assert.equal(scan(fifty).pairs.length,1225);assert.throws(()=>scan([...fifty,fifty[0]]));const pp=prompts({query:"What happened?",items:fifty,notes:""});assert.equal(JSON.parse(pp.standard[1].content).excerpts.length,50);assert.equal(JSON.parse(pp.guided[1].content).groups.length,50);const ref50=parseAnswer(JSON.stringify({decision:"HOLD",answer:"Unknown",next:"Check",hypotheses:[{name:"A",support:"Example",missing:"Report",ids:["P50","Source 20","P51"]}]}),50);assert.deepEqual(ref50.hypotheses[0].ids,["P50","P20"]);assert.equal(ref50.hypotheses[0].unresolved_references,1);
