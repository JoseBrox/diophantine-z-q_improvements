// node check.mjs
import assert from "node:assert/strict";
const ab=n=>n<0n?-n:n;
function gcd(a,b){a=ab(a);b=ab(b);while(b)[a,b]=[b,a%b];return a;}
function rat(n,d=1n){assert(d!==0n);if(d<0n){n=-n;d=-d;}const g=gcd(n,d);return [n/g,d/g];}
const mul=(a,b)=>rat(a[0]*b[0],a[1]*b[1]);
const add=(a,b)=>rat(a[0]*b[1]+b[0]*a[1],a[1]*b[1]);
const neg=a=>[-a[0],a[1]],sub=(a,b)=>add(a,neg(b));
const div=(a,b)=>rat(a[0]*b[1],a[1]*b[0]);
const eq=(a,b)=>a[0]===b[0]&&a[1]===b[1];
const N=(t,s)=>(t+s)*(2n*t-s)*(t-2n*s),D=(t,s)=>2n*t*(t-s)*s;
const R=([t,s])=>rat(N(t,s),D(t,s));
const Rgood=([t,s])=>N(t,s)!==0n&&D(t,s)!==0n;
const g=([t,s])=>rat(s,s-t), j=([t,s])=>rat(s,t);
function ord([a,b],p){assert(a!==0n);let v=0;while(a%p===0n){a/=p;v++;}while(b%p===0n){b/=p;v--;}return v;}
let coefficients=0;
for(let t=-1n;t<=2n;t++){
  assert.equal(N(1n,1n-t),-N(t,1n));assert.equal(D(1n,1n-t),-D(t,1n));
  assert.equal(N(1n,t),N(t,1n));assert.equal(D(1n,t),-D(t,1n));
  for(let m=-1n;m<=2n;m++){
    const P=t*m;
    assert.equal(N(t,1n)*D(m,1n)-N(m,1n)*D(t,1n),4n*(t-m)*(P-t+1n)*(P-m+1n));
    assert.equal(N(t,1n)*D(m,1n)+N(m,1n)*D(t,1n),-4n*(P-1n)*(t-P+m)*(t+m-1n));
    coefficients++;
  }
}
let orbit=0,split_poles=0,valuations=0,negative=0;
for(let m=3n;m<=31n;m++){
  const mu=rat(m),v=R(mu);let t=mu;
  const roots=[];
  for(let i=0;i<3;i++){roots.push(t,j(t));t=g(t);}
  assert(eq(t,mu));
  assert.equal(new Set(roots.map(a=>a.join("/"))).size,6);
  for(const s of roots)assert(eq(R(s),v)||eq(R(s),neg(v)));
  orbit++;
  for(const p of [17n,19n,23n,29n,31n]){
    const residues=roots.map(r=>{
      if(ord(r,p)<0)return null;
      const [a,b]=r;const i=Array.from({length:Number(p)},(_,k)=>BigInt(k)).find(k=>b*k%p===1n);
      if(i===undefined)return null;return (a*i%p+p)%p;
    });
    if(residues.some(a=>a===0n||a===1n||a===null)||new Set(residues).size!==6)continue;
    for(const theta of roots){
      const t=add(theta,rat(p)),Rt=R(t),value=div(neg(mul(v,v)),sub(mul(v,v),mul(Rt,Rt)));
      assert.equal(ord(value,p),-1);split_poles++;
    }
  }
  for(let n=-24n;n<=24n;n++)for(const d of [1n,2n,3n,5n,7n]){
    const t=rat(n,d);if(!Rgood(t))continue;
    const Rt=R(t), I=sub(mul(v,v),mul(Rt,Rt));if(!I[0])continue;
    const c=div(neg(mul(v,v)),I);
    for(const p of [2n,3n,5n,7n,11n,13n,17n,19n,23n,29n,31n]){
      const raw=ord(c,p),q=ord(I,p);
      assert.equal(Math.abs(raw%2),Math.abs(q%2));
      if(raw%2){assert(raw<0);negative++;}
      if(ord(v,p)!==ord(Rt,p))assert(raw>=0 && raw%2===0);
      valuations++;
    }
  }
}

let gateProfiles=0;
for(let mu=1;mu<=31;mu+=2)for(let f=-24;f<=24;f+=2)
 for(let u=-24;u<=24;u+=2)for(let e=-12;e<=12;e++){
   const a=[0,-mu+2*f,-2*mu+2*u,-3*mu+4*e];
   assert.equal(new Set(a.map(x=>(x%4+4)%4)).size,4);
   if(2*Math.min(...a)>-mu)assert(4*f>mu && 4*u>3*mu && 8*e>5*mu);
   gateProfiles++;
 }

console.log({gateProfiles,coefficient_grid:coefficients,orbits:orbit,selected_poles:split_poles,
  valuation_fixtures:valuations,odd_negative:negative});
