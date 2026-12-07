// Read-only public search. No credentials, arbitrary URL fetches or model inference.
const decode=s=>String(s??"").replace(/<[^>]*>/g," ").replace(/&(#x[0-9a-f]+|#\d+|amp|lt|gt|quot|apos|nbsp);/gi,(_,k)=>{
 const named={amp:"&",lt:"<",gt:">",quot:'"',apos:"'",nbsp:" "}; if(named[k.toLowerCase()])return named[k.toLowerCase()];
 const n=k.startsWith("#x")?parseInt(k.slice(2),16):Number(k.slice(1));return Number.isInteger(n)&&n>=0&&n<=0x10ffff?String.fromCodePoint(n):" ";
}).replace(/\s+/g," ").trim();
const clip=s=>decode(s).slice(0,1600);
async function json(url,signal){const r=await fetch(url,{signal,headers:{Accept:"application/json","User-Agent":"ForesightAI-Classroom/1.0 (educational public search)"},redirect:"error"});if(!r.ok)throw Error("Upstream HTTP "+r.status);return r.json()}
export async function searchSource(source,q,fetchJSON=json){
 const signal=AbortSignal.timeout(7500);
 if(source==="discussion"||source==="news"){
  const p=new URLSearchParams({query:q,tags:source==="discussion"?"comment":"story",hitsPerPage:"12"});
  const j=await fetchJSON("https://hn.algolia.com/api/v1/search_by_date?"+p,signal);
  if(!Array.isArray(j.hits))throw Error("Unexpected HN response");
  return j.hits.filter(x=>/^\d+$/.test(String(x.objectID))).map(x=>({id:"hn-"+x.objectID,source:"Hacker News · Algolia",kind:source==="discussion"?"Public comment":"Story headline",title:clip(x.story_title||x.title||"Discussion"),text:clip(source==="discussion"?x.comment_text:(x.title||"")),url:"https://news.ycombinator.com/item?id="+x.objectID,date:x.created_at||null})).filter(x=>x.text);
 }
 if(source==="reference"){
  const p=new URLSearchParams({action:"query",list:"search",srsearch:q,srlimit:"5",format:"json",utf8:"1"});
  const j=await fetchJSON("https://en.wikipedia.org/w/api.php?"+p,signal);
  if(!Array.isArray(j.query?.search))throw Error("Unexpected Wikipedia response");
  return j.query.search.filter(x=>Number.isSafeInteger(x.pageid)).map(x=>({id:"wiki-"+x.pageid,source:"Wikipedia",kind:"Background search snippet",title:clip(x.title),text:clip(x.snippet),url:"https://en.wikipedia.org/?curid="+x.pageid,date:x.timestamp||null})).filter(x=>x.text);
 }
 throw Error("Unsupported source");
}
export default async function handler(req,res){
 res.setHeader("Cache-Control","no-store");
 res.setHeader("X-Content-Type-Options","nosniff");
 if(req.method!=="GET")return res.status(405).json({error:"GET only"});
 const query=typeof req.query.q==="string"?req.query.q.trim():"";
 const source=typeof req.query.source==="string"?req.query.source:"discussion";
 if(query.length<2||query.length>120||!["discussion","news","reference","all"].includes(source))return res.status(400).json({error:"Use a public query of 2–120 characters and a supported source."});
 const sources=source==="all"?["discussion","news","reference"]:[source];
 const results=await Promise.allSettled(sources.map(s=>searchSource(s,query)));
 const items=[],errors=[];results.forEach((r,i)=>{if(r.status==="fulfilled")items.push(...r.value);else errors.push({source:sources[i],error:r.reason?.message||"Source unavailable"})});
 return res.status(errors.length===sources.length?502:200).json({query,source,items,errors,retrievedAt:new Date().toISOString(),scope:"Bounded, on-demand public search results; not representative or verified evidence."});
}
