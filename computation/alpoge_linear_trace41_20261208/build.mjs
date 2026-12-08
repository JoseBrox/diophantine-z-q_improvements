import fs from 'node:fs';
import crypto from 'node:crypto';
function build(src){
 if(src.variables!==42)throw Error("width");
 const map=i=>i===8?0:i-(i>8?1:0);
 const ref=src.residuals.find(r=>r.name==="pair.differenceReal");
 if(ref.terms.filter(t=>t.monomial.includes(8)).length!==1)throw Error("trace row");
 const tr=ref.terms.filter(t=>!t.monomial.includes(8)).map(t=>({...t,coefficient:String(16n*BigInt(t.coefficient))}));
 const rows=src.residuals.filter(r=>!["pair.differenceReal","height.M"].includes(r.name));
 rows.push({name:"height.linearTrace",terms:[{parameterPower:0,monomial:[38],coefficient:"1"},{parameterPower:1,monomial:[],coefficient:"-1"},{parameterPower:0,monomial:[25,25,25],coefficient:"-8"},{parameterPower:0,monomial:[25],coefficient:"-48"},...tr]});
 const residuals=rows.map(r=>({name:r.name,terms:r.terms.map(t=>({...t,monomial:t.monomial.map(i=>{if(!map(i))throw Error("unaccounted half trace "+r.name);return map(i)})}))}));
 if(residuals.length!==31||residuals.some(r=>r.terms.some(t=>t.monomial.length>3)))throw Error("ledger");
 return {variables:41,input:1,parameter:"B",regime:"Alpoge",residuals};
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
 if(deg!==6||support!==sys.variables||a.get("1,1,1,1")!==1n)throw Error("census");
 return {B,variables:sys.variables,rows:sys.residuals.length,cubic:sys.residuals.filter(r=>r.terms.some(t=>t.monomial.length===3)).length,monomials:nz.length,degree:deg,support,maximumCoefficientBits:bits,content:1};
}
const src=fs.readFileSync(process.argv[2]);
if(crypto.createHash('sha1').update('blob '+src.length+'\0').update(src).digest('hex')!=='6e084676cfc0bb140c2be8d79bcb8cfa2c8dc73c')throw Error('parent blob mismatch');
const sys=build(JSON.parse(src));console.log(JSON.stringify([1,9,65,257].map(x=>expand(sys,x)),null,2));
if(process.argv.includes('--write'))fs.writeFileSync('system-41.json',JSON.stringify(sys,null,2)+'\n');
