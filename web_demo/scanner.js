// Independent public browser ledger: Unicode NFKC + lowercase (not full Python casefold).
export const MAX_EXCERPTS=50;
export function scan(items){
 if(!Array.isArray(items)||items.length<1||items.length>MAX_EXCERPTS)throw Error("Select 1–50 excerpts.");
 const normalize=s=>s.normalize("NFKC").toLowerCase().trim().replace(/\s+/gu," ");
 const groups=[],map=new Map();
 items.forEach((item,i)=>{if(typeof item.text!=="string"||!item.text.trim()||item.text.length>1600)throw Error("Invalid excerpt");const key=normalize(item.text);
  if(!map.has(key)){const g={id:"C"+(groups.length+1),text:item.text,members:[],count:0,authority:/\b(expert|scientist|doctor|professor|insider|authority|manager|ceo|according to)\b/i.test(item.text),detail:/https?:\/\/|\b\d+(?:\.\d+)?\b|\b(log|report|record|receipt|test|measurement|document)\b/i.test(item.text)};groups.push(g);map.set(key,g)}
  const g=map.get(key);g.members.push({id:item.id||"P"+(i+1),source:item.source||"User input",url:item.url||""});g.count++;
 });
 const docs=groups.map(g=>{const terms=new Map();for(const t of normalize(g.text).match(/[\p{L}\p{N}_]+/gu)||[])terms.set(t,(terms.get(t)||0)+1);return terms});
 const df=new Map();for(const d of docs)for(const t of d.keys())df.set(t,(df.get(t)||0)+1);
 const vectors=docs.map(d=>new Map([...d].map(([t,v])=>[t,(1+Math.log(v))*(1+Math.log((1+docs.length)/(1+df.get(t))))])));
 const norm=v=>Math.sqrt([...v.values()].reduce((s,n)=>s+n*n,0));
 const pairs=[],links=[];for(let i=0;i<groups.length;i++)for(let j=i+1;j<groups.length;j++){const a=vectors[i],b=vectors[j],den=norm(a)*norm(b),score=den?[...a].reduce((s,[k,v])=>s+v*(b.get(k)||0),0)/den:0;const pair={a:groups[i].id,b:groups[j].id,score};pairs.push(pair);if(score>=.65)links.push(pair)}
 return {count:items.length,groups,duplicates:items.length-groups.length,pairs,links,authority:groups.filter(g=>g.authority).length,details:groups.filter(g=>g.detail).length};
}
