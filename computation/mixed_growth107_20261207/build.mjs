// Standalone exact builder, standard-library Node.js.
import fs from 'node:fs';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
const here=path.dirname(fileURLToPath(import.meta.url));
function build(old){
 if(old.variables!==84||old.residuals.length!==71)throw Error("wrong parent");
 const coordinates=[...old.coordinates,"Dpow1","Dpow2","Dpow3","tag_product","gh","gh2","etah","Z_jh","Z_jh2","csinv","growth_K",...[-1,-2,5].flatMap(a=>["U","V","W","Q"].map(s=>"growth_"+(a<0?"m"+(-a):"p"+a)+"_"+s))];
 const idx=n=>{let i=coordinates.indexOf(n);if(i<0)throw Error(n);return i+1};
 const row=(name,ts)=>({name,terms:ts.map(([co,vs,p=0])=>({coefficient:String(co),monomial:vs.map(idx).sort((a,b)=>a-b),parameterPower:p})).sort((a,b)=>a.parameterPower-b.parameterPower||(()=>{for(let i=0;i<Math.min(a.monomial.length,b.monomial.length);i++)if(a.monomial[i]!==b.monomial[i])return a.monomial[i]-b.monomial[i];return a.monomial.length-b.monomial.length})())});
 const residuals=old.residuals.map(q=>{
 if(q.name==="sc.cs2")return row(q.name,[[1,["cs2"]],[-1,["tag_product","tag_product"]]]);
 if(q.name==="sc.T_j_new")return row("sc.T_h",[[1,["gh2","T_j_new"]],[-1,["cs"]]]);
 if(q.name==="sc.S_scalar")return row(q.name,[[1,["S_scalar"]],[-1,[]],[-1,["T_j_new","T_j_new"]],[-1,["cs","Z_ab2"]],[-1,["csinv","Z_jh2"]]]);
 if(q.name==="A"){let a={...q,terms:[...q.terms,{coefficient:"-2",parameterPower:0,monomial:[idx("gh2")]}]};return a}
 return q;
 });
 residuals.push(row("sc.Dpow1",[[1,["Dpow1"]],[-1,["F","F"]],[-2,["F","J"]],[-1,["J","J"]]]));
 for(let k=2;k<=3;k++)residuals.push(row("sc.Dpow"+k,[[1,["Dpow"+k]],[-1,["Dpow"+(k-1),"Dpow"+(k-1)]]]));
 residuals.push(row("sc.tag_product",[[1,["tag_product"]],[-1,["cs","Dpow3"]]]));
 residuals.push(row("Wh.x",[[1,["gh2"]],[-1,["gh","gh"]]]),row("Wh.y",[[1,["etah","etah"]],[-1,["gh2","gh2"]],[2,[]]]));
 residuals.push(row("sc.Z_jh",[[1,["gj2","Z_jh"],2],[-1,["cs4","gh2"]]]),row("sc.Z_jh2",[[1,["Z_jh2"]],[-1,["Z_jh","Z_jh"]]]),row("csinv",[[1,["cs","csinv"]],[-1,[]]]));
 residuals.push(row("growth.K",[[1,["gc","growth_K"]],[-1,["gj","gj"]]]));
 for(const [a,tNum,tDen] of [[-1,0,1],[-2,2,3],[5,-3,1]]){
  const prefix="growth_"+(a<0?"m"+(-a):"p"+a)+"_",U=prefix+"U",V=prefix+"V",W=prefix+"W",Q=prefix+"Q";
  residuals.push(row(prefix+"norm",[[1,[Q]],[-1,[V,V]],[a,[W,W]]]));
  residuals.push(row(prefix+"trace",[[tDen*tDen,["growth_K","growth_K"]],[2*tNum*tDen,["growth_K"]],[tNum*tNum-4*tDen*tDen,[]],[-a*tDen*tDen,[U,U]],[-tDen*tDen,["gj",Q]]].filter(x=>x[0]!==0)));
 }
 if(coordinates.length!==107||residuals.length!==87)throw Error("count "+coordinates.length+" "+residuals.length);
 return {...old,coordinates,variables:coordinates.length,parameter:"C=193^N, N sufficiently large even; restricted growth-mass premise in README",residuals};
}

function expand(t,N){const p=new Map(),C=193n**BigInt(N);for(const row of t.residuals)for(let i=0;i<row.terms.length;i++)for(let j=i;j<row.terms.length;j++){let a=row.terms[i],b=row.terms[j],key=[...a.monomial,...b.monomial].sort((a,b)=>a-b).join(","),v=BigInt(a.coefficient)*BigInt(b.coefficient)*C**BigInt(a.parameterPower+b.parameterPower)*(i===j?1n:2n);p.set(key,(p.get(key)||0n)+v)}return new Map([...p].filter(x=>x[1]!==0n))}

function receipt(t,N=20){let p=expand(t,N),v=[...p.values()];let full=new Set([...p.keys()].flatMap(k=>k.split(",").filter(Boolean).map(Number)));if(full.size!==t.variables||p.get("1,1,1,1")!==1n)throw Error("support or primitive");return {N,variables:t.variables,residuals:t.residuals.length,monomials:p.size,max_degree:Math.max(...[...p.keys()].map(k=>k?k.split(",").length:0)),coefficient_bits:Math.max(...v.map(x=>(x<0n?-x:x).toString(2).length)),source_radical_power:18,reduced_index_radical_power:19,scope:"mass-conditioned family; not an unconditional defining polynomial"}}
const parent=JSON.parse(fs.readFileSync(path.join(here,'../mixed_base84_20261207/system.json'),'utf8'));
const table=build(parent),stats=receipt(table);
const files={'system.json':JSON.stringify(table)+'\n','census.json':JSON.stringify(stats,null,2)+'\n'};
for(const [name,content] of Object.entries(files)){let f=path.join(here,name);if(process.argv.includes('--refresh'))fs.writeFileSync(f,content);else if(fs.readFileSync(f,'utf8')!==content)throw Error('mismatch: '+name)}
console.log(stats);
