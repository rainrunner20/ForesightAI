// Test the actual trace-to-concept mapping without a browser or model.
const fs=require("node:fs"),vm=require("node:vm"),assert=require("node:assert/strict");
const js=fs.readFileSync("demo_lab/journey.html","utf8").split("<script>")[1].split("</script>")[0];
const start=js.indexOf("function marks(e)"),end=js.indexOf("function showConcept",start);
assert(start>=0&&end>start);
const marks=vm.runInNewContext(js.slice(start,end)+"; marks");
function has(type,data,i,state){return marks({type,data}).some(m=>m.i===i&&m.state===state)}
assert(has("GROUP",{count:4},0,"observed"));
assert(has("GROUP",{count:4},1,"hint"));
assert(!has("GROUP",{count:1},0,"observed"));
assert(has("FLAG",{label:"Less-repeated detail hint"},2,"hint"));
assert(has("FLAG",{label:"Authority wording hint"},3,"hint"));
assert(has("CASE_LURE",{},4,"setup"));
assert(!has("HYPOTHESIS",{text:"Supplied candidate"},5,"observed"));
assert(has("HYPOTHESIS",{result:{valid:true}},5,"observed"));
assert(has("VERDICT",{result:{valid:true,decision:"HOLD"}},7,"observed"));
assert(!has("VERDICT",{result:{valid:false,decision:"HOLD"}},7,"observed"));
assert(has("CASE_DECISIVE",{},8,"setup"));
assert(has("NOTES",{text:"unverified"},8,"hint"));
assert(has("CHANGE",{},9,"hint"));
assert(has("CHANGE",{correction:true},9,"observed"));
console.log("Expedition concept event checks passed");

// Reference IDs belong to a round; resolve actual text and original posts.
const lookupStart=js.indexOf("function clueLookup("),lookupEnd=js.indexOf("function referenceCard(",lookupStart);
assert(lookupStart>=0&&lookupEnd>lookupStart);
const helpers=vm.runInNewContext(js.slice(lookupStart,lookupEnd)+"; ({clueLookup,plainClueText})");
const events=[{round:1,type:"POST",data:{id:"P1",text:"older clue"}},{round:1,type:"GROUP",data:{id:"C7",members:["P1"],text:"older clue"}},{round:2,type:"POST",data:{id:"P1",text:"new clue",url:"https://example.com"}},{round:2,type:"GROUP",data:{id:"C7",members:["P1"],text:"new clue"}}];
const lookup=helpers.clueLookup(events,2);
assert.equal(lookup.get("C7").text,"new clue");
assert.equal(lookup.get("C7").originals[0].url,"https://example.com");
assert.equal(helpers.plainClueText("Check C7's experience",lookup),"Check grouped clue 7's experience");
assert.match(helpers.plainClueText("Check C9",lookup),/unresolved/);

const queryStart=js.indexOf("function searchQueries("),queryEnd=js.indexOf("async function findLeads(",queryStart);
const queries=vm.runInNewContext(js.slice(queryStart,queryEnd)+"; searchQueries");
const q="Does remote work improve productivity or reduce collaboration?";
assert.equal(queries(q)[0],q);
assert(queries(q).includes("remote work improve"));
assert(queries(q).includes("remote work"));
assert(queries(q).length<=4);

assert(has('CHANGE',{crowdShift:true},1,'observed'));
assert(!marks({type:'CHANGE',data:{crowdShift:true}}).some(m=>m.i===9));
const order=JSON.parse(js.match(/const conceptDisplayOrder=(\[[^\]]+\])/)[1]);
assert.deepEqual(order,[5,6,7,0,1,3,4,2,8,9]);
