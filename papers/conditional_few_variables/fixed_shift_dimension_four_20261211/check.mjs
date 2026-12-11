// Exact checks of the numerical and geometric-polynomial ledgers in README.md.
// These do not verify Vojta, the function-field height theorem, or the proofs.
import assert from "node:assert/strict";
const add=(a,b)=>Array.from({length:Math.max(a.length,b.length)},(_,i)=>(a[i]??0n)+(b[i]??0n));
const scale=(a,s)=>a.map(x=>s*x);
const mul=(a,b)=>{const c=Array(a.length+b.length-1).fill(0n);for(let i=0;i<a.length;i++)for(let j=0;j<b.length;j++)c[i+j]+=a[i]*b[j];return c};
const pow=(a,n)=>{let b=[1n];while(n--)b=mul(b,a);return b};
let invariants=0;
for(let A=-3n;A<=3n;A++)for(let E=-3n;E<=3n;E++){
 if(A===0n||E===0n)continue;
 for(let B=-3n;B<=3n;B++)for(let D=-3n;D<=3n;D++){
  const I=[12n*A*E-3n*B*D,0n,1n],J=[-27n*A*D*D-27n*B*B*E,72n*A*E+9n*B*D,0n,-2n];
  const delta=add(scale(pow(I,3),4n),scale(pow(J,2),-1n));
  assert.equal(delta[6],0n);assert.equal(delta[5],0n);assert.equal(delta[4],432n*A*E);
  invariants++;
 }
}
function* partitions(n,m=n){if(n===0){yield [];return;}for(let a=Math.min(n,m);a>=1;a--)for(const p of partitions(n-a,a))yield [a,...p]}
const gcd=(a,b)=>b?gcd(b,a%b):a;
const sig=[];let genus=0;
for(let e=3;e<=25;e++)for(const p of partitions(e)){
 const odd=p.filter(m=>m%2).length;
 if(e+odd===4)sig.push(p.join(","));
 const G2=-8+3*e+p.reduce((s,m)=>s+4-gcd(4,m),0);
 assert.equal(G2%2,0);assert(G2>=2);genus++;
}
assert.deepEqual(sig.sort(),["2,1","2,2","3","4"].sort());
// Sample CRT avoidance of fixed-index critical values: a=1,
// mu_crit in Q, denominators prime to the chosen odd primes.
let crt=0;
for(const [n,d,p] of [[3,2,5],[-7,3,7],[13,4,11],[0,1,13]]){
 let b=1;while((d*b-n-d*p)%(p*p)!==0)b++;
 for(let j=0;j<20;j++){const v=d*(b+j*p*p)-n;assert.equal(v%p,0);assert.notEqual(v%(p*p),0);crt++}
}
assert.equal(96*239-227*100,244); // 61/2500.
assert(3200000n-2550000n-100000n-2002n>500000n);
assert(20000000n-2550000n-100000n-2n>17000000n);
console.log(JSON.stringify({invariantFixtures:invariants,genusProfiles:genus,genusOneSignatures:sig,criticalValueProfiles:crt,highRatioMargin:"61/2500"}));
