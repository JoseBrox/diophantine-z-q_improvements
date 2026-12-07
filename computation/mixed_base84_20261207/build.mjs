// Carbon's original 86-coordinate snapshot is retained with attribution.
import fs from 'node:fs';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
const here=path.dirname(fileURLToPath(import.meta.url));
function transform(old){
const del=new Set(["zc","zj","csinv","T_j","inv_xc","inv_xc2","Z_sc","Sshort"]),removeRows=new Set(["Wc.z","Wj.z","csinv","sc.T_j","sc.inv_xc","sc.inv_xc2","sc.Z_sc","sc.Sshort","Psidef.a","Psidef.b"]);
const add=["cs2","cs4","T_j_new","Z_ab","Z_ab2","S_scalar"];
const coordinates=old.coordinates.filter(x=>!del.has(x));coordinates.splice(coordinates.indexOf("Psia"),0,...add);
const idx=new Map(coordinates.map((x,i)=>[x,i+1]));function compare(a,b){if(a.parameterPower!==b.parameterPower)return a.parameterPower-b.parameterPower;for(let i=0;i<Math.min(a.monomial.length,b.monomial.length);i++){if(a.monomial[i]!==b.monomial[i])return a.monomial[i]-b.monomial[i]}return a.monomial.length-b.monomial.length}
const residuals=old.residuals.filter(row=>!removeRows.has(row.name)).map(row=>({name:row.name,terms:row.terms.map(t=>({...t,monomial:t.monomial.map(i=>{let v=old.coordinates[i-1];if(!idx.has(v))throw Error("unreplaced dependency: "+v);return idx.get(v)}).sort((a,b)=>a-b)})).sort(compare)}));
const insert=[
["sc.cs2",[[1,["cs2"]],[-1,["cs","cs"]]]],
["sc.cs4",[[1,["cs4"]],[-1,["cs2","cs2"]]]],
["sc.T_j_new",[[1,["gj2","T_j_new"]],[-1,["cs"]]]],
["sc.Z_ab",[[1,["gc2","Z_ab"],2],[-1,["cs4","gj2"]]]],
["sc.Z_ab2",[[1,["Z_ab2"]],[-1,["Z_ab","Z_ab"]]]],
["sc.S_scalar",[[1,["S_scalar"]],[-1,[]],[-1,["T_j_new","T_j_new"]],[-1,["cs","Z_ab2"]]]],
["Psidef.a",[[1,["Psia"]],[-1,["Worda","S_scalar"]]]],
["Psidef.b",[[1,["Psib"]],[-1,["Wordb","S_scalar"]]]]
].map(([name,ts])=>({name,terms:ts.map(([co,vs,p=0])=>({parameterPower:p,monomial:vs.map(v=>idx.get(v)).sort((a,b)=>a-b),coefficient:String(co)})).sort(compare)}));
residuals.splice(residuals.findIndex(row=>row.name==="ordinaryNorm"),0,...insert);
if(coordinates.length!==84||residuals.length!==71)throw Error("count");
return{variables:84,input:old.input,parameter:old.parameter,coordinates,residuals}
}
function expand(t,N){const p=new Map(),C=193n**BigInt(N);for(const row of t.residuals){for(const a of row.terms)for(const b of row.terms){const k=[...a.monomial,...b.monomial].sort((a,b)=>a-b).join(","),v=BigInt(a.coefficient)*BigInt(b.coefficient)*C**BigInt(a.parameterPower+b.parameterPower);p.set(k,(p.get(k)||0n)+v)}}return new Map([...p].filter(x=>x[1]!==0n))}
function census(t,N){const p=expand(t,N),support=new Set();let degree=0,bits=0;for(const [k,v] of p){const m=k.split(",").filter(Boolean).map(Number);m.forEach(i=>support.add(i));degree=Math.max(degree,m.length);bits=Math.max(bits,(v<0n?-v:v).toString(2).length)}if(degree!==4||support.size!==t.variables||p.get("1,1,1,1")!==1n)throw Error("degree or content");return{variables:t.variables,residuals:t.residuals.length,exponent:N,degree,monomials:p.size,max_coefficient_bits:bits,full_support:true}}
const old=JSON.parse(fs.readFileSync(path.join(here,'carbon86-snapshot.json'),'utf8'));
const table=transform(old),receipt={parent:census(old,20),repaired:census(table,20),scope:"quadratic circuit base only; no reduced-index growth certificate"};
for(const [name,content] of Object.entries({'system.json':JSON.stringify(table)+'\n','census.json':JSON.stringify(receipt,null,2)+'\n'})){let p=path.join(here,name);if(process.argv.includes('--refresh'))fs.writeFileSync(p,content);else if(fs.readFileSync(p,'utf8')!==content)throw Error('mismatch: '+name)}
console.log(JSON.stringify(receipt));
