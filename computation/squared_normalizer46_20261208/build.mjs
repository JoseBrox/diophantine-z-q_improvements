import fs from 'node:fs';
import crypto from 'node:crypto';
function build(src){
 const remove=new Set([30,31,32,33,34,35,36,37,38]);
 const idx=i=>i<=29?i:i>=39?i-2:0;
 const row=(name,terms)=>({name,terms:terms.map(([coefficient,...monomial])=>({coefficient:String(coefficient),parameterPower:0,monomial:monomial.sort((a,b)=>a-b)}))});
 const rows=src.residuals.filter(a=>!a.name.startsWith("detector0.pole.")&&!["homogeneous.norm","homogeneous.poleInput","homogeneous.normalizer"].includes(a.name)).map(a=>({...a,terms:a.terms.map(t=>{if(t.monomial.some(i=>remove.has(i)))throw Error("unexpected consumer");return {...t,monomial:t.monomial.map(idx)}})}));
 const [P,Z,p,q,L,U,V]=[30,31,32,33,34,35,36],u=38,s=29,x=27,y=28;
 rows.push(row("projective.P",[[1,p,p],[-7,u,P]]),row("projective.Z",[[1,q,q],[-7,u,Z]]),row("projective.L",[[1,L],[-1],[1,P,Z]]),row("projective.UV",[[1,U,V],[-1,u,u],[-2,u,s,s],[-1,s,s,s,s],[7,u]]),row("projective.ratio",[[1,L,U],[1,P,U],[-1,Z,U],[-1,L,V],[1,P,V],[-1,Z,V]]));
 const N=[[1,x,x],[-2,x,s],[1,s,s],[-2,y,y]],m=new Map();const add=(a,k)=>{k=k.sort((a,b)=>a-b).join(",");m.set(k,(m.get(k)||0)+a)};
 for(const [a,...aa] of N)for(const [v,...vv] of N)add(a*v,[...aa,...vv]);add(-4,[s,x,x]);add(4,[s,s,x,x]);rows.push(row("squaredNormalizer.norm",Array.from(m).filter(([k,v])=>v).map(([k,v])=>[v,...k.split(",").filter(Boolean).map(Number)])));
 if(rows.length!==36||rows.some(a=>a.terms.some(t=>t.monomial.some(i=>i<1||i>46)||t.monomial.length>4)))throw Error("ledger "+rows.length);
 return {...src,variables:46,residuals:rows};
}
function expand(sys,B){
 const a=new Map(),d=new Map(),add=(m,k,v)=>m.set(k,(m.get(k)||0n)+v);
 for(const row of sys.residuals){let q=row.terms.map(t=>[BigInt(t.coefficient)*BigInt(B)**BigInt(t.parameterPower),t.monomial]);
 for(let i=0;i<q.length;i++)for(let j=i;j<q.length;j++)add(a,[...q[i][1],...q[j][1]].sort((a,b)=>a-b).join(","),q[i][0]*q[j][0]*(i===j?1n:2n));
 for(const [u,x] of q)for(const [v,y] of q){let ex=Array(sys.variables).fill(0);for(const j of [...x,...y])ex[j-1]++;add(d,ex.join(","),u*v)}
 }
 let count=0,max=0n,deg=0,supp=new Set();for(const [k,v] of a){if(!v)continue;let x=k?k.split(",").map(Number):[],ex=Array(sys.variables).fill(0);for(const j of x){supp.add(j);ex[j-1]++}if(d.get(ex.join(","))!==v)throw Error("mismatch");count++;deg=Math.max(deg,x.length);max=max>(v<0n?-v:v)?max:(v<0n?-v:v)}
 if(count!==[...d.values()].filter(x=>x).length||supp.size!==46||deg!==8||a.get("1,1,1,1")!==1n)throw Error("census");
 return {B,variables:46,residuals:sys.residuals.length,degree:deg,monomials:count,maximumCoefficient:String(max),content:1}
}
const src=fs.readFileSync(process.argv[2]);
if(crypto.createHash('sha1').update('blob '+src.length+'\0').update(src).digest('hex')!=='6d8a962b7163f84229b39c805e8bcb67afc50a57')throw Error('wrong parent');
const sys=build(JSON.parse(src));
console.log(JSON.stringify([1,9,65].map(x=>expand(sys,x)),null,2));
if(process.argv.includes('--write'))fs.writeFileSync('system46.json',JSON.stringify(sys,null,2)+'\n');
