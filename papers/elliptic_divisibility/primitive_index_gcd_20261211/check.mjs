"use strict";
const assert = require("node:assert/strict");
const nmod=(v,p)=>((v%p)+p)%p;
let trueCases=0,falseCases=0,finiteCases=0,otherCases=0,divisibilityCases=0;
function vals(a,b,c,mu) {
  const terms=[0,-2*mu-9*a+12*b,-mu-12*c+6*a];
  return {terms, beta:-3*a-2*Math.min(...terms)};
}
for(let a=1;a<=45;a++)for(let b=1;b<=45;b++) {
  for(const c of [Math.min(a,b),Math.min(a,b)+1,Math.min(a,b)+30]) {
    const z=vals(a,b,c,0), w=vals(a,b,c,1);
    assert(z.beta>=0 && w.beta>=0);
    if(a%2===1)assert.equal(new Set(z.terms.map(v=>nmod(v,4))).size,3);
    assert.deepEqual(w.terms.map(v=>nmod(v,3)),[0,1,2]);
    trueCases++;finiteCases++;
  }
}
for(let b=1;b<=60;b++)for(let vc=0;vc<=60;vc++) {
  const z = vals(1,b,-vc/3,0);
  assert(z.terms[1]>z.terms[0]&&z.terms[2]>z.terms[0]);
  assert.equal(z.beta,-3);falseCases++;
}
for(let va=-35;va<=35;va+=2)for(let vb=-60;vb<=60;vb++)
for(let vc=-6;vc<=6;vc++){
  const d=[0,3*va-4*vb,4*vc-2*va];
  assert.equal(new Set(d.map(v=>nmod(v,4))).size,3);
  const bet=va-2*Math.min(...d);
  if(va>=0 || vb>=0)assert(bet>=0);
  otherCases++;
}
for(let a=1;a<=60;a++)for(let b=a;b<=60;b++)for(let s of [0,1]){
  const d=s-12*b+3*a;
  assert(-3*a-2*d>=0);
  if(s)assert.equal(nmod(d,3),1);
  divisibilityCases++;
}
console.log({trueCases,finiteCases,falseCases,otherCases,divisibilityCases});

let packedFalse=0,packedTrue=0;
for(let b=1;b<=40;b++)for(let r=-30;r<=30;r++)for(let D of [0,2,11]){
  for(const [x,y] of b===1?[[-3,-3]]:[[-3,15*b-24],[15*b-24,-3]]){
    const u=x+2*r,w=y+2*r;
    // At valuation zero, cancellation can give any nonnegative depth.
    const vx=u===0?D:Math.min(0,u),vy=w===0?D:Math.min(0,w);
    const f=x+2*(vx-vy),g=3*y;
    assert(f!==g&&Math.min(f,g)<0&&nmod(Math.min(f,g),2)===1);
    packedFalse++;
  }
}
for(let y=-2;y>=-100;y-=2){
  const x=3*y;
  const r=-100;
  const f=x+2*(Math.min(0,x+2*r)-Math.min(0,y+2*r));
  assert(f<3*y&&f===7*y&&nmod(f,2)===0);
  packedTrue++;
}
console.log({packedFalse,packedTrue});
