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
