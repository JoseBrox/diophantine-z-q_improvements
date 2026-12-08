import fs from 'node:fs';
import crypto from 'node:crypto';
function build(src){
 const vo=src.variables===46;if(!vo&&src.variables!==47)throw Error("width");
 const M=vo?39:40,z=M+1,px=M+2,py=M+3,F=M+4,u=M-1, L=vo?33:34, P=L-4,Z=L-3,U=L+1,V=L+2;
 const removed=new Set([L,M+5,M+6,M+7]);
 const map=i=>removed.has(i)?0:i-(i>L?1:0);
 const drop=new Set(["projective.L","projective.ratio","height.M"]);
 const rows=src.residuals.filter(r=>!drop.has(r.name)&&!r.name.startsWith("contact.")).map(r=>({name:r.name,terms:r.terms.map(t=>({...t,monomial:t.monomial.map(i=>{if(removed.has(i)||i>=M+2)throw Error("unaccounted consumer "+r.name);return map(i);})}))}));
 const k=m=>m.slice().sort((a,b)=>a-b).join(",");
 const poly=ts=>{let r=new Map();for(const [c,...m] of ts){let q=k(m);r.set(q,(r.get(q)||0n)+BigInt(c))}return new Map([...r].filter(([m,c])=>c!==0n));};
 const add=(...P)=>poly(P.flatMap(p=>[...p].map(([m,c])=>[c,...(m?m.split(",").map(Number):[])])));
 const mul=(a,b)=>poly([...a].flatMap(([m,c])=>[...b].map(([n,d])=>[c*d,...(m?m.split(",").map(Number):[]),...(n?n.split(",").map(Number):[])])));
 const s=(a,p)=>mul(poly([[a]]),p),v=i=>poly([[1,i]]),pow=(p,n)=>{let r=poly([[1]]);for(let i=0;i<n;i++)r=mul(r,p);return r;},one=poly([[1]]);
 const xx=add(v(M),poly([[16]]),s(-1,v(z))),yy=add(v(M),poly([[16]]),v(z));
 const a=add(pow(v(px),2),poly([[-36]])),h=add(pow(v(py),2),poly([[-36]]));
 function row(name,p,bTerm=false){let terms=[...p].map(([m,c])=>({parameterPower:0,monomial:(m?m.split(",").map(Number):[]).map(i=>{if(!map(i))throw Error("bad map");return map(i);}),coefficient:String(c)}));if(bTerm)terms.push({parameterPower:1,monomial:[],coefficient:"-1"});rows.push({name,terms});}
 const norm=add(one,s(-1,mul(v(P),v(Z))));
 row("projective.ratioEliminated",add(mul(norm,add(v(U),s(-1,v(V)))),mul(add(v(P),s(-1,v(Z))),add(v(U),v(V)))));
 const height=vo?add(v(M),s(-8,pow(v(25),2)),s(-32,pow(v(8),2))):add(v(M),s(-8,pow(v(26),3)),s(-8,pow(add(s(2,v(8)),s(6,v(25))),3)));
 row("height.M",height,true);
 row("contact.cubicLeft",add(v(px),s(-1,pow(xx,3)),s(7,xx)));
 row("contact.cubicRight",add(v(py),s(-1,pow(yy,3)),s(7,yy)));
 row("contact.ratio",add(mul(v(F),h),s(-1,a)));
 row("contact.harmonicSix",add(a,s(-3,mul(v(u),add(h,s(-1,a),s(3,v(F)))))));
 let n=src.variables-4;
 if(rows.length!==src.residuals.length-4||rows.some(r=>r.terms.some(t=>t.monomial.length>3)))throw Error("ledger");
 return {variables:n,input:1,parameter:"B",regime:vo?"Alpoge":"ordinary abc",residuals:rows};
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
const sha=crypto.createHash('sha1').update('blob '+src.length+'\0').update(src).digest('hex');if(!['4b2fd8f1b667b438eee738d734a1b0b8ffe148f9','6e26d98b2cccfb1c37d5bb71b2d210070d44619d'].includes(sha))throw Error('parent blob mismatch');
const sys=build(JSON.parse(src));console.log(JSON.stringify([1,9,65,257].map(x=>expand(sys,x)),null,2));
if(process.argv.includes('--write'))fs.writeFileSync('system-'+sys.variables+'.json',JSON.stringify(sys,null,2)+'\n');
