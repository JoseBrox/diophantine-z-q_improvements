// Exact quadratic base compiler. The arithmetic proof is in README.md.
import fs from 'node:fs';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
const here=path.dirname(fileURLToPath(import.meta.url));
function build(old,l){
 if(old.variables!==84||old.residuals.length!==71||!Number.isInteger(l)||l<0)throw Error("wrong input");
 const coordinates=[...old.coordinates,...Array.from({length:l},(_,i)=>"Dpow"+(i+1)),"tag_product"];
 const idx=n=>{let i=coordinates.indexOf(n);if(i<0)throw Error(n);return i+1};
 const row=(name,ts)=>({name,terms:ts.map(([co,vs])=>({coefficient:String(co),monomial:vs.map(idx).sort((a,b)=>a-b),parameterPower:0}))});
 const residuals=old.residuals.map(r=>r.name==="sc.cs2"?row(r.name,[[1,["cs2"]],[-1,["tag_product","tag_product"]]]):r);
 if(l>0){
 residuals.push(row("sc.Dpow1",[[1,["Dpow1"]],[-1,["F","F"]],[-2,["F","J"]],[-1,["J","J"]]]));
 for(let k=2;k<=l;k++)residuals.push(row("sc.Dpow"+k,[[1,["Dpow"+k]],[-1,["Dpow"+(k-1),"Dpow"+(k-1)]]]));
 residuals.push(row("sc.tag_product",[[1,["tag_product"]],[-1,["cs","Dpow"+l]]]));
 }else residuals.push(row("sc.tag_product",[[1,["tag_product"]],[-1,["cs","F"]],[-1,["cs","J"]]]));
 return {...old,coordinates,variables:coordinates.length,residuals};
}

function expand(t,N){const p=new Map,C=193n**BigInt(N);for(let r of t.residuals)for(let a of r.terms)for(let b of r.terms){let key=[...a.monomial,...b.monomial].sort((a,b)=>a-b).join(","),v=BigInt(a.coefficient)*BigInt(b.coefficient)*C**BigInt(a.parameterPower+b.parameterPower);p.set(key,(p.get(key)||0n)+v)}return new Map([...p].filter(x=>x[1]!==0n))}

function receipt(t,l,N=20){let p=expand(t,N),v=[...p.values()];let full=new Set([...p.keys()].flatMap(k=>k.split(",").filter(Boolean).map(Number)));if(full.size!==t.variables||p.get("1,1,1,1")!==1n)throw Error("support or primitive");return {l,N,variables:t.variables,residuals:t.residuals.length,monomials:p.size,max_degree:Math.max(...[...p.keys()].map(k=>k?k.split(",").length:0)),coefficient_bits:Math.max(...v.map(x=>(x<0n?-x:x).toString(2).length)),radical_power:3+2**(l+1),remaining_budget:107-t.variables}}
const parent=JSON.parse(fs.readFileSync(path.join(here,'../mixed_base84_20261207/system.json'),'utf8'));
const records=[0,1,2,3,4,8,12,16,20,22].map(l=>receipt(build(parent,l),l));
const files={'system89.json':JSON.stringify(build(parent,4))+'\n','census.json':JSON.stringify(records,null,2)+'\n'};
for(const [name,content] of Object.entries(files)){let f=path.join(here,name);if(process.argv.includes('--refresh'))fs.writeFileSync(f,content);else if(fs.readFileSync(f,'utf8')!==content)throw Error('mismatch '+name)}
console.log(records);
