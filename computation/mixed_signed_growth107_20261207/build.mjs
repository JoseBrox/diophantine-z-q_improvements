// Standalone exact checker and builder for the signed-mass 107-coordinate variant.
import fs from 'node:fs';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
const here=path.dirname(fileURLToPath(import.meta.url));
function build(old){
 if(old.variables!==107||old.residuals.length!==87)throw Error('wrong parent');
 const idx=n=>{let i=old.coordinates.indexOf(n);if(i<0)throw Error(n);return i+1};
 const row=(name,ts)=>({name,terms:ts.map(([co,vs])=>({coefficient:String(co),monomial:vs.map(idx).sort((a,b)=>a-b),parameterPower:0})).sort((a,b)=>{for(let i=0;i<Math.min(a.monomial.length,b.monomial.length);i++)if(a.monomial[i]!==b.monomial[i])return a.monomial[i]-b.monomial[i];return a.monomial.length-b.monomial.length})});
 const K="growth_K",J="gj2";
 const rows=new Map([["growth.K",row("growth.K",[[1,["gc",K]],[-1,["etaj","etaj"]]])]]);
 for(const [a,tNum,tDen] of [[-1,0,1],[-2,2,3],[5,-3,1]]){
  const prefix="growth_"+(a<0?"m"+(-a):"p"+a)+"_";
  rows.set(prefix+"trace",row(prefix+"trace",[[tDen*tDen,[K,K]],[2*tNum*tDen,[K,J]],[tNum*tNum-4*tDen*tDen,[J,J]],[-a*tDen*tDen,[prefix+"U",prefix+"U"]],[-tDen*tDen,["gj",prefix+"Q"]]].filter(x=>x[0]!==0)));
 }
 return {...old,parameter:"C=193^N, N sufficiently large even; signed growth-mass premise in README",residuals:old.residuals.map(r=>rows.get(r.name)||r)};
}
function receipt(t,N=20){
 const C=193n**BigInt(N),p=new Map();
 for(const row of t.residuals)for(let i=0;i<row.terms.length;i++)for(let j=i;j<row.terms.length;j++){
  const a=row.terms[i],b=row.terms[j],key=[...a.monomial,...b.monomial].sort((a,b)=>a-b).join(",");
  const v=BigInt(a.coefficient)*BigInt(b.coefficient)*C**BigInt(a.parameterPower+b.parameterPower)*(i===j?1n:2n);
  p.set(key,(p.get(key)||0n)+v);
 }
 for(const [k,v] of p)if(v===0n)p.delete(k);
 const full=new Set([...p.keys()].flatMap(k=>k.split(",").filter(Boolean).map(Number)));
 if(full.size!==t.variables||p.get("1,1,1,1")!==1n)throw Error("support or primitive");
 return {N,variables:t.variables,residuals:t.residuals.length,monomials:p.size,max_degree:Math.max(...[...p.keys()].map(k=>k?k.split(",").length:0)),coefficient_bits:Math.max(...[...p.values()].map(x=>(x<0n?-x:x).toString(2).length)),source_radical_power:18,reduced_index_radical_power:19,scope:"signed-mass-conditioned family; not an unconditional defining polynomial"};
}
const parent=JSON.parse(fs.readFileSync(path.join(here,"../mixed_growth107_20261207/system.json"),"utf8"));
const table=build(parent),stats=receipt(table);
for(const [name,value] of Object.entries({"system.json":table,"census.json":stats})){
 const content=JSON.stringify(value,null,2)+"\n",f=path.join(here,name);
 if(process.argv.includes("--refresh"))fs.writeFileSync(f,content);
 else if(fs.readFileSync(f,"utf8")!==content)throw Error("mismatch "+name);
}
console.log(stats);
