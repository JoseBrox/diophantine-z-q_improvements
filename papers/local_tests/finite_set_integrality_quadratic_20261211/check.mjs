"use strict";
const assert=require("node:assert/strict");
function take(x,p){
  let d=0;
  while(x%p===0n){x/=p;d++;}
  return [d,x];
}
const mod=(a,m)=>(a%m+m)%m;
function isSquareAt(a,b,p) {
  const [v,u]=take(a,p),[w,z]=take(b,p);
  if((v-w)%2!==0)return false;
  const m=p===2n?8n:p;
  return Array.from({length:Number(m)-1},(_,i)=>BigInt(i+1))
    .some(t=>t%p!==0n&&mod(z*t*t-u,m)===0n);
}
let tests=0;
for(const {S,R,L,m,c} of [
  {S:[2n,3n],R:[2n,3n],L:1n,m:3n,c:2n},
  {S:[5n],R:[3n,5n],L:11n,m:15n,c:1n}
])for(let n=-60n;n<=60n;n++)for(let d=1n;d<=60n;d++) {
  for(const p of R){
    const v=n===0n?Infinity:take(n,p)[0]-take(d,p)[0];
    const sq=isSquareAt(L*m*n*n+c*d*d,m*d*d,p);
    assert.equal(sq,S.includes(p)&&v<0);
    tests++;
  }
}
console.log({tests});
