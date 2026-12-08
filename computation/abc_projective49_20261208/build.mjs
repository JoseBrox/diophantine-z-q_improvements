// Standalone exact reconstruction. Run from a checkout containing the pinned parent.
import fs from 'node:fs';
import crypto from 'node:crypto';
function build(parent) {
 const remap=i=>i<=31?i:i>=40?i-1:(()=>{throw Error("deleted pole coordinate")})();
 const rows=parent.residuals.filter(x=>!x.name.startsWith("detector0.pole.")&&x.name!=="single.reciprocalPoleInput").map(x=>({...x,terms:x.terms.map(t=>({...t,monomial:t.monomial.map(remap)}))}));
 if(rows.length!==34)throw Error("retained rows");
 const [P,Z,p,q,L,U,V]=[32,33,34,35,36,37,38],c=40,t=31;
 function row(name,terms){return {name,terms:terms.map(([coefficient,...monomial])=>({parameterPower:0,monomial:monomial.sort((a,b)=>a-b),coefficient:String(coefficient)}))}}
 rows.push(row("projective.P",[[1,p,p],[-7,c,P]]),row("projective.Z",[[1,q,q],[-7,c,Z]]),row("projective.L",[[1,L],[-1],[1,P,Z]]),row("projective.UV",[[1,U,V],[-1,t,t],[7,c]]),row("projective.ratio",[[1,L,U],[1,P,U],[-1,Z,U],[-1,L,V],[1,P,V],[-1,Z,V]]));
 return {...parent,variables:49,residuals:rows};
}
function expand(sys,fixture) {
 const A=new Map(),add=(k,v)=>A.set(k,(A.get(k)||0n)+v);
 for(const row of sys.residuals) {
 const T=row.terms;
 for(let i=0;i<T.length;i++)for(let j=i;j<T.length;j++){
 const m=[...T[i].monomial,...T[j].monomial].sort((a,b)=>a-b),d=T[i].parameterPower+T[j].parameterPower;
 add(JSON.stringify([fixture===null?d:0,m]),BigInt(T[i].coefficient)*BigInt(T[j].coefficient)*(i===j?1n:2n)*(fixture===null?1n:BigInt(fixture)**BigInt(d)));
 }}
 return new Map([...A].filter(([k,v])=>v!==0n));
}
function independent(sys,fixture) {
 const A=new Map();
 for(const row of sys.residuals)for(const a of row.terms)for(const b of row.terms){
 const ex=Array(sys.variables).fill(0);
 for(const i of a.monomial)ex[i-1]++;for(const i of b.monomial)ex[i-1]++;
 const d=a.parameterPower+b.parameterPower,k=JSON.stringify([fixture===null?d:0,ex]);
 A.set(k,(A.get(k)||0n)+BigInt(a.coefficient)*BigInt(b.coefficient)*(fixture===null?1n:BigInt(fixture)**BigInt(d)));
 }
 const out=new Map();for(const [k,v] of A)if(v!==0n){const [d,ex]=JSON.parse(k);const m=ex.flatMap((e,i)=>Array(e).fill(i+1));out.set(JSON.stringify([d,m]),v)}
 return out;
}
function verify(sys) {
 if(sys.residuals.length!==39||sys.variables!==49||sys.residuals.some(r=>r.terms.some(t=>t.monomial.length>2)))throw Error("ledger");
 const out={};
 for(const B of [null,1,9,65]){
 const A=expand(sys,B),I=independent(sys,B);
 if(A.size!==I.size||[...A].some(([k,v])=>I.get(k)!==v))throw Error("expansion mismatch");
 if(A.get(JSON.stringify([0,[1,1,1,1]]))!==1n)throw Error("primitive");
 const support=new Set(),degree=Math.max(...[...A.keys()].map(k=>{const m=JSON.parse(k)[1];for(const j of m)support.add(j);return m.length}));
 if(degree!==4||support.size!==49)throw Error("support or degree");
 const max=[...A.values()].reduce((a,v)=>{v=v<0n?-v:v;return a>v?a:v},0n);
 out[B===null?"parametric":String(B)]={terms:A.size,monomials:new Set([...A.keys()].map(k=>JSON.stringify(JSON.parse(k)[1]))).size,maxCoefficient:max.toString(),degree,support:support.size};
 }
 return out;
}
const file=process.argv[2]||'computation/linear_reciprocal50_20261127/quadrics.json';
const buf=fs.readFileSync(file);
if(crypto.createHash('sha1').update('blob '+buf.length+'\0').update(buf).digest('hex')!=='db36624fe070015ccda873f2602f08508a3ba351')throw Error('parent blob mismatch');
const sys=build(JSON.parse(buf.toString()));
const v=verify(sys);console.log(JSON.stringify(v,null,2));
if(process.argv.includes('--write'))fs.writeFileSync('quadrics49.json',JSON.stringify(sys,null,2)+'\n');
