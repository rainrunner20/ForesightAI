// Generate only the public classroom HTML, never the repository or private assets.
const fs=require("node:fs"),path=require("node:path");
const root=path.resolve(__dirname,"..");
const input=fs.readFileSync(path.join(root,"demo_lab/journey.html"),"utf8");
if(!input.includes("const publicPreview="))throw Error("Preview support missing");
const html=input.replace("<head>",'<head><meta name="foresight-classroom-preview" content="true">');
const dest=path.resolve(process.argv[2]||path.join(root,"_site"));
fs.mkdirSync(dest,{recursive:true});fs.writeFileSync(path.join(dest,"index.html"),html);
console.log("Built isolated classroom preview:",path.join(dest,"index.html"));
