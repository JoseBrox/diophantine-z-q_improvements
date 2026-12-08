import fs from 'node:fs';
import crypto from 'node:crypto';
function build(src){
 const removed=new Set([21,22]), map=i=>i<=20?i:i>=23?i-2:0;
 const drop=new Set(["joint.primaryReciprocal.0","joint.primaryReciprocal.1","joint.primaryComparison.0","joint.primaryComparison.1","joint.alternateComparison.0","joint.alternateComparison.1","joint.linearReciprocalDetector.0","joint.linearReciprocalDetector.1","single.reciprocalGate"]);
 const rows=src.residuals.filter(r=>!drop.has(r.name)).map(r=>({name:r.name,terms:r.terms.map(t=>({...t,monomial:t.monomial.map(i=>{if(removed.has(i))throw Error("unaccounted consumer "+r.name);return map(i);})}))}));
 // Exact polynomial arithmetic in the OLD index space; only map after construction.
 const k=(m)=>m.slice().sort((a,b)=>a-b).join(",");
 const poly=ts=>{let M=new Map();for(const [v,...m] of ts){let a=k(m);M.set(a,(M.get(a)||0n)+BigInt(v));}return new Map([...M].filter(([a,b])=>b));};
 const add=(...ps)=>poly(ps.flatMap(P=>[...P].map(([m,v])=>[v,...(m?m.split(",").map(Number):[])])));
 const mul=(A,B)=>poly([...A].flatMap(([m,v])=>[...B].map(([n,w])=>[v*w,...(m?m.split(",").map(Number):[]),...(n?n.split(",").map(Number):[])])));
 const sc=(a,P)=>mul(poly([[a]]),P),v=i=>poly([[1,i]]),one=poly([[1]]),zero=poly([]);
 const fld=(a,b)=>[a,b],cf=(a,b=0)=>fld(poly([[a]]),poly([[b]])),fv=i=>fld(v(i),v(i+1));
 const fa=(...F)=>fld(add(...F.map(x=>x[0])),add(...F.map(x=>x[1]))),fs=(P,F)=>F.map(x=>mul(P,x)),fm=(A,B)=>fld(add(mul(A[0],B[0]),sc(2,mul(A[1],B[1]))),add(mul(A[0],B[1]),mul(A[1],B[0]))),bar=A=>fld(A[0],sc(-1,A[1])),neg=A=>fs(poly([[-1]]),A);
 const S=fv(2),T=fv(4),A=fv(6),s=fv(9),t=fv(11),Y=fv(13),Z=fv(15),P=fv(23),Q=fv(25),W=fv(29);
 const c=v(40),u=v(41),Ds=v(39),t0=v(31),C=fa(s,neg(S)),I=bar(fa(t,neg(T))),Er=fa(neg(A),neg(T),cf(-4,2)),D=cf(11,-6);
 const jq=fm(bar(D),fm(Er,Y)),kq=fm(D,bar(fm(Er,Z))); // 49 J and 49 bar K
 function row(n,P){rows.push({name:n,terms:[...P].map(([m,a])=>({coefficient:String(a),parameterPower:0,monomial:(m?m.split(",").map(Number):[]).map(i=>{if(!map(i))throw Error("bad map");return map(i);})}))});}
 function fr(n,F){row(n+".0",F[0]);row(n+".1",F[1]);}
 fr("comparison.sum",fa(P,Q,neg(fs(poly([[2]]),fm(C,C)))));
 fr("comparison.difference",fa(fs(u,fa(P,neg(Q))),neg(fs(poly([[2]]),fm(I,I)))));
 fr("detector.twoLinear",fa(fs(poly([[49]]),fa(fs(u,W),neg(fld(mul(u,u),zero)),neg(fm(P,Q)))),neg(fs(u,jq)),neg(fs(c,kq))));
 row("gate.squareReciprocal",add(mul(add(t0,sc(-1,one)),add(mul(Ds,Ds),u)),sc(-1,one)));
 if(rows.length!==37||rows.some(r=>r.terms.some(t=>t.monomial.length>3)))throw Error("ledger");
 return {variables:47,input:1,parameter:"B",residuals:rows};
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
 if(deg!==6||support!==47||a.get("1,1,1,1")!==1n)throw Error("census");
 return {B,variables:47,rows:sys.residuals.length,cubic:sys.residuals.filter(r=>r.terms.some(t=>t.monomial.length===3)).length,monomials:nz.length,degree:deg,support,maximumCoefficientBits:bits,content:1};
}
const src=fs.readFileSync(process.argv[2]);
if(crypto.createHash('sha1').update('blob '+src.length+'\0').update(src).digest('hex')!=='3db157041a76d54b5e80f1a245f7c00dfb467ff5')throw Error('parent blob mismatch');
const sys=build(JSON.parse(src));console.log(JSON.stringify([1,9,65,257].map(x=>expand(sys,x)),null,2));
if(process.argv.includes('--write'))fs.writeFileSync('system-47.json',JSON.stringify(sys,null,2)+'\n');
