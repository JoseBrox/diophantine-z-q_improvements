// independent radix-7 exact exponent audit; pass a system JSON and expected n, rows, terms, degree
import fs from 'node:fs';
function audit(s,B,expected){
 let ans=new Map();const n=s.variables,weights=Array.from({length:n},(_,i)=>7n**BigInt(i)); // exact injective encoding, exponents <=6
 for(const r of s.residuals){
  const rr=new Map();for(const t of r.terms){const k=t.monomial.reduce((acc,i)=>acc+weights[i-1],0n),v=BigInt(t.coefficient)*BigInt(B)**BigInt(t.parameterPower);rr.set(k,(rr.get(k)||0n)+v)}
  for(const [a,ca] of rr)for(const [d,cd] of rr)ans.set(a+d,(ans.get(a+d)||0n)+ca*cd);
 }
 let nn=0,deg=0,sup=new Set(),max=0n;for(let [k,v] of ans){if(!v)continue;nn++;let d=0,i=0;while(k){let j=Number(k%7n);if(j)sup.add(i+1);d+=j;k/=7n;i++}deg=Math.max(deg,d);let av=v<0n?-v:v;max=max>av?max:av}
 if(n!==expected[0]||s.residuals.length!==expected[1]||nn!==expected[2]||deg!==expected[3]||sup.size!==n||ans.get(4n)!==1n)throw Error("census mismatch");
 // independently evaluate via original residual list at deterministic integer points; then decoded polynomial.
 for(let trial=0;trial<3;trial++){const x=Array.from({length:n},(_,i)=>BigInt(((i*11+trial*3)%7)-3));let a=0n;for(const r of s.residuals){let q=0n;for(const t of r.terms)q+=t.monomial.reduce((v,i)=>v*x[i-1],BigInt(t.coefficient)*BigInt(B)**BigInt(t.parameterPower));a+=q*q}let d=0n;for(let [k,v]of ans){if(!v)continue;let i=0;while(k){v*=x[i++]**(k%7n);k/=7n;}d+=v}if(a!==d)throw Error("evaluation mismatch")}
 return {B,n,rows:s.residuals.length,terms:nn,deg,support:sup.size,bits:max.toString(2).length,evals:3};
}
const s=JSON.parse(fs.readFileSync(process.argv[2]));
console.log(JSON.stringify([1,9,65,257].map(B=>audit(s,B,process.argv.slice(3).map(Number))),null,2));
