// Standalone exact reconstruction from a pinned, copied parent table.
import fs from 'node:fs';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
import {createHash} from 'node:crypto';
const here=path.dirname(fileURLToPath(import.meta.url));
function build(old,mode){
 const coordinates=old.coordinates.map(x=>mode==="full65"&&x==="Dpow256"?"growth_Vamp":x);
 const idx=n=>{const i=coordinates.indexOf(n);if(i<0)throw Error(n);return i+1};
 const row=(name,ts)=>({name,terms:ts.map(([co,vs,p=0])=>({coefficient:String(co),monomial:vs.map(idx).sort((a,b)=>a-b),parameterPower:p})).sort((a,b)=>{for(let i=0;i<Math.min(a.monomial.length,b.monomial.length);i++)if(a.monomial[i]!==b.monomial[i])return a.monomial[i]-b.monomial[i];return a.monomial.length-b.monomial.length})});
 const rows=new Map();
 const shift=old.residuals.find(x=>x.name==="growth_m2_trace");
 const q=idx("growth_m2_Q");
 if(shift.terms.filter(t=>t.monomial.includes(q)).length!==2)throw Error("wrong shifted row");
 rows.set(shift.name,{...shift,terms:shift.terms.map(t=>t.monomial.includes(q)?{...t,coefficient:String(-BigInt(t.coefficient))}:t)});
 const k=[ [1,["gc","growth_K"]],[-1,["gj2","gj2"]],[-2,[]] ];
 if(mode==="input129") k.push([-1,["Dpow256"]]);
 else if(mode==="full65"){
  k.push([-1,["growth_Vamp","gj"]]);
  rows.set("sc.Dpow256",row("growth.Vamp",[[1,["growth_Vamp"]],[-2,["Dpow128","gj2"]],[-3,["Dpow128","gj"]]]));
  rows.set("sc.Z_ab",row("sc.Z_ab",[[1,["gc2","Z_ab"],2],[-1,["gj2","Dpow128"]]]));
  rows.set("sc.tag_odd",row("sc.tag_odd",[[1,["tag_odd"]],[-1,["cs","Dpow128"]]]));
  const ix=old.coordinates.indexOf("Dpow256")+1;
  for(const s of old.residuals)if(s.terms.some(t=>t.monomial.includes(ix))&&!rows.has(s.name))throw Error("unhandled Dpow256: "+s.name);
 }else throw Error(mode);
 rows.set("growth.K",row("growth.K",k));
 if(coordinates.length!==107||new Set(coordinates).size!==107||old.residuals.length!==87)throw Error("width");
 return {...old,coordinates,parameter:"C=193^N; restricted soundness, sufficiently large even N; global coverage open ("+mode+")",residuals:old.residuals.map(s=>rows.get(s.name)||s)};
}
function receipt(t,mode,N=20){
 const C=193n**BigInt(N),p=new Map();
 for(const r of t.residuals){if(r.terms.some(x=>x.monomial.length>2))throw Error("nonquadratic");
  for(let i=0;i<r.terms.length;i++)for(let j=i;j<r.terms.length;j++){
   const a=r.terms[i],b=r.terms[j],key=[...a.monomial,...b.monomial].sort((a,b)=>a-b).join(",");
   p.set(key,(p.get(key)||0n)+BigInt(a.coefficient)*BigInt(b.coefficient)*C**BigInt(a.parameterPower+b.parameterPower)*(i===j?1n:2n));
  }
 }
 for(const [k,v] of p)if(v===0n)p.delete(k);
 const full=new Set([...p.keys()].flatMap(k=>k.split(",").filter(Boolean).map(Number)));
 if(full.size!==107||p.get("1,1,1,1")!==1n)throw Error("support or content");
 return {mode,N,variables:t.variables,residuals:t.residuals.length,monomials:p.size,max_degree:Math.max(...[...p.keys()].map(k=>k?k.split(",").length:0)),coefficient_bits:Math.max(...[...p.values()].map(x=>(x<0n?-x:x).toString(2).length)),source_radical_power:mode==="input129"?129:65,reduced_index_radical_power:mode==="input129"?129:65,input_pole_charge:384,scope:"restricted-domain fixture; global coverage not proved"};
}
const raw=fs.readFileSync(path.join(here,"parent-system.json"));
if(createHash("sha1").update("blob "+raw.length+"\0").update(raw).digest("hex")!=="e4db0dbd3e7553a46b0d990d23c3c26015329a28")throw Error("parent blob");
const old=JSON.parse(raw.toString("utf8"));
for(const mode of ["input129","full65"]){
 const t=build(old,mode),c=receipt(t,mode);
 for(const [name,value] of [[mode+"-system.json",t],[mode+"-census.json",c]]){
  const content=JSON.stringify(value,null,2)+"\n",p=path.join(here,name);
  if(process.argv.includes("--refresh"))fs.writeFileSync(p,content);else if(fs.readFileSync(p,"utf8")!==content)throw Error("mismatch "+name);
 }
 console.log(c);
}
