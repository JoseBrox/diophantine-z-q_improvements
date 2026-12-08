import fs from 'node:fs';
import crypto from 'node:crypto';
function build(src,r){
 if(![47,49].includes(src.variables))throw Error("width");
 const a=src.variables===49?27:25,b=a+1, q=BigInt(r)**2n;
 if(q<=0n)throw Error("positive fixed r required");
 let n1=0,n2=0,n3=0;
 const rows=src.residuals.filter(row=>{if(row.name==="height.betaFourth"){n1++;return false}return true}).map(row=>({name:row.name,terms:row.terms.map(t=>{
 let m=t.monomial.slice(),c=BigInt(t.coefficient);
 if(m.includes(b)){
   if(row.name==="joint.scale.0"&&m.length===1&&c===1n){m=[a,a];n2++;}
   else if(row.name==="height.M"&&m.length===2&&m.every(i=>i===b)&&c===-8n){m=[a,a];c*=q;n3++;}
   else throw Error("unaccounted consumer "+row.name);
 }
 return {...t,coefficient:String(c),monomial:m.map(i=>i<b?i:i-1)};
 })}));
 if(n1!==1||n2!==1||n3!==1||rows.length!==src.residuals.length-1)throw Error("ledger");
 return {variables:src.variables-1,input:1,parameter:"B, fixed positive integer r (regular fiber condition in theorem)",r:String(r),residuals:rows};
}
function expand(sys,B){
 const a=new Map(),b=new Map(),add=(M,k,v)=>M.set(k,(M.get(k)||0n)+v);
 for(const r of sys.residuals){
  const q=r.terms.map(t=>[BigInt(t.coefficient)*BigInt(B)**BigInt(t.parameterPower),t.monomial]);
  for(let i=0;i<q.length;i++)for(let j=i;j<q.length;j++)add(a,[...q[i][1],...q[j][1]].sort((x,y)=>x-y).join(","),q[i][0]*q[j][0]*(i===j?1n:2n));
  for(const [u,um] of q)for(const [v,vm] of q){let key=Array(sys.variables).fill(0);for(const i of um)key[i-1]++;for(const i of vm)key[i-1]++;add(b,key.join(","),u*v);}
 }
 const nz=[...a].filter(([k,v])=>v!==0n);for(const [k,v] of nz){let e=Array(sys.variables).fill(0);if(k)for(const i of k.split(","))e[Number(i)-1]++;if(b.get(e.join(","))!==v)throw Error("mismatch");}if(nz.length!==[...b.values()].filter(v=>v!==0n).length)throw Error("size");
 const deg=Math.max(...nz.map(([k])=>k?k.split(",").length:0)),support=new Set(nz.flatMap(([k])=>k?k.split(","):[])).size,bits=Math.max(...nz.map(([,v])=>(v<0n?-v:v).toString(2).length));
 if(deg!==(sys.variables===48?4:6)||support!==sys.variables||a.get("1,1,1,1")!==1n)throw Error("census");
 return {r:sys.r,B,variables:sys.variables,rows:sys.residuals.length,cubic:sys.residuals.filter(r=>r.terms.some(t=>t.monomial.length===3)).length,monomials:nz.length,degree:deg,support,maximumCoefficientBits:bits,content:1};
}
const src=fs.readFileSync(process.argv[2]);
const sha=crypto.createHash('sha1').update('blob '+src.length+'\0').update(src).digest('hex');if(!['3db157041a76d54b5e80f1a245f7c00dfb467ff5','4b2fd8f1b667b438eee738d734a1b0b8ffe148f9'].includes(sha))throw Error('parent blob mismatch');
const p=JSON.parse(src);
const r=process.argv[3]||'1';const sys=build(p,r);console.log(JSON.stringify([1,9,65].map(x=>expand(sys,x)),null,2));
if(process.argv.includes('--write'))fs.writeFileSync('system-'+sys.variables+'.json',JSON.stringify(sys,null,2)+'\n');
