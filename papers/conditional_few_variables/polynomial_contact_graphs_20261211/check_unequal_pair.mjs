import assert from "node:assert/strict";
function roots(coeff) {
  function divisors(n) {
    n=Math.abs(n);
    return Array.from({length:n},(_,i)=>i+1).filter(d=>n%d===0);
  }
  const found=new Set();
  for(const a of divisors(coeff.at(-1)))
    for(const b of divisors(coeff[0]))
      for(const s of [-1,1]) {
        let v=0n, scale=1n;
        for(const c of coeff) {
          v=v*BigInt(s*a)+BigInt(c)*scale;
          scale*=BigInt(b);
        }
        if(v===0n) {
          const g=divisors(a).filter(x=>b%x===0).at(-1);
          found.add(`${s*a/g}/${b/g}`);
        }
      }
  return [...found].sort();
}
for(const [p,q] of [[2,1],[3,1],[3,2]])
  assert.deepEqual(roots([q,2*q,0,-2*p,-p]).filter(s=>!s.startsWith("-")),[]);
for(const [p,q] of [[-1,1],[2,1],[-2,1],[3,1],[3,2]])
  assert.deepEqual(roots([q,-10*q,25*q,-25*p,10*p,-p]),p===-1?["-1/1"]:[]);
for(const x of [0,1,2]) assert.notEqual((x**3+2*x*x-7*x-16)%3,0);
console.log("Three quartic and five quintic rational-root tests passed; the cubic has no root modulo 3.");
