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

let aggregated=0;
const grid=[[-3n,8n],[1n,5n],[1n,3n],[0n,1n],[7n,1n],[1n,49n],[4n,15n],[1n,4n]];
const squareClass = (n,d,p) => {
  const [a,u]=take(n,p),[b,v]=take(d,p);if((a-b)%2!==0)return false;
  const m=p===2n?8n:p;
  return Array.from({length:Number(m)-1},(_,i)=>BigInt(i+1))
   .some(t=> t%p!==0n&&mod(v*t*t-u,m)===0n);
};
for(const example of [
  {S:[2n,3n],R:[2n,3n],k:6n,j:4n,L:[1n,1296n,1679616n]},
  {S:[5n],R:[3n,5n],k:15n,j:2n,L:[11n,2475n,556875n]}
]){
 const {S,R,k,j,L}=example, D=j*BigInt(L.length);
 for(const a of grid)for(const b of grid)for(const c of grid){
   let num=1n,den=k;
   [a,b,c].forEach(([x,y],i)=>{num=num*y**D+den*L[i]*x**D;den*=y**D;});
   for(const p of R){
     const need=S.includes(p)&&[a,b,c].some(([x,y])=>x!==0n&&take(x,p)[0]<take(y,p)[0]);
     assert.equal(squareClass(num,den,p),need);
     aggregated++;
   }
 }
}
console.log({aggregated});

let quarticCases=0;
for(const p of [2n,3n,5n,13n]){
 const nu=p===3n?2n:p===5n?2n:p===13n?2n:1n;
 const A=(a,b)=>p===2n?a*a+a*b+b*b:a*a-nu*b*b;
 for(let a=0n;a<7n;a++)for(let b=0n;b<7n;b++)for(let c=0n;c<7n;c++)for(let d=0n;d<7n;d++){
   if([a,b,c,d].every(t=>t%p===0n))continue;
   const z=A(a,b)+p*A(c,d);
   assert(z!==0n&&z%(p*p)!==0n);
   quarticCases++;
 }
}
console.log({quarticCases});
