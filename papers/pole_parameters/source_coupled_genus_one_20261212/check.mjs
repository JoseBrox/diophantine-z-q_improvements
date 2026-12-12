// node check.mjs
import assert from "node:assert/strict";
const primes=[3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97];
let good=0,bad=0,parity=0;
for(const p of primes) {
  const m=x=>((x%p)+p)%p;
  const sq=new Set(Array.from({length:p},(_,x)=>m(x*x)));
  const inv=x=>Array.from({length:p},(_,i)=>i).find(i=>m(i*x)===1);
  for(let e=1;e<p;e++) if(!sq.has(e)) {
    for(let z=1;z<p;z++) if(sq.has(m(z*inv(e)))) {
      for(const D of [m(1-e),m(-e)]) {
        if(z===p-1) {
          assert(sq.has(m(-e)));
          if(D===m(1-e)) {
            const vals=Array.from({length:p},(_,w)=>m(D*(w*w-e)));
            assert(!vals.includes(0));
            assert(vals.some(x=>sq.has(x)) && vals.some(x=>!sq.has(x)));
          } else assert(sq.has(D));
          bad++;
        } else {
          assert.notEqual(z,1);
          const k=m(16*z*inv(m((1-z)**2)));
          assert(k && m(k+4));
          assert(sq.has(D) || Array.from({length:p},(_,t)=>m(D*((t*t-e)**2-e*k*t*t))).some(x=>sq.has(x)));
          good++;
        }
      }
    }
  }
}
for(const v4 of [0,2]) for(let mu=1;mu<=31;mu+=2)
 for(let k=-40;k<=40;k++) for(let t=-40;t<=40;t++) {
  const vb=v4-mu+k-Math.min(0,-mu+2*k);
  assert(2*vb>-mu);
  assert.notEqual(Math.min(2*t,-mu),vb+t);
  parity++;
}
console.log({goodReductionFixtures:good,minusOneResidueFixtures:bad,oddPoleDepthFixtures:parity});
