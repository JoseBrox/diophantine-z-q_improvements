// Exact certificates for the two Legendre-isogenous rank-zero curves.
import assert from 'node:assert/strict';

function gcd(a,b) { a = a < 0n ? -a : a; while(b) [a,b]=[b,a%b]; return a; }
function rat(a,b=1n) { if(b<0n) [a,b]=[-a,-b]; const g=gcd(a,b); return [a/g,b/g]; }
const add=([a,b],[c,d])=>rat(a*d+b*c,b*d);
const mul=([a,b],[c,d])=>rat(a*c,b*d);
const div=([a,b],[c,d])=>rat(a*d,b*c);
const neg=([a,b])=>[-a,b];
const le=([a,b],[c,d])=>a*d<=b*c;
function atan(x,k) {
  let s=rat(0n);
  for(let n=0;n<k;n++) s=add(s,rat(n%2?-1n:1n,BigInt(2*n+1)*x**BigInt(2*n+1)));
  return s;
}
const pl=add(mul(rat(16n),atan(5n,30)),neg(mul(rat(4n),atan(239n,31))));
const ph=add(mul(rat(16n),atan(5n,31)),neg(mul(rat(4n),atan(239n,30))));
function expminus(x,k) {
  let s=rat(1n), t=s;
  for(let n=1;n<=k;n++){ t=div(mul(t,neg(x)),rat(BigInt(n))); s=add(s,t); }
  return s;
}
const mod=(a,p)=>(a%p+p)%p;
function count(p,fun) {
  let residues=new Int32Array(p);
  for(let y=0;y<p;y++) residues[y*y%p]++;
  let n=1;
  for(let x=0;x<p;x++) n+=residues[mod(fun(x),p)];
  return n;
}
function legendreCount(p,A,B) {
  const a=A%p,b=B%p;
  return count(p,x=>x*(x-a)*(x-b));
}
function comparisonCount(p,j,k) {
  let i=1;while(k*i%p!==1)i++;
  const e=j*i%p;
  return count(p,x=>(1+e+4*e*x)*(1-4*e*x*x));
}
const fdiv=(a,b)=>a>=0n?a/b:-((-a+b-1n)/b);
const cdiv=(a,b)=>-fdiv(-a,b);
const cases=[
  {j:112,k:361,A:784,B:2527,N:231819,M:3500,
   sl:48147585609249n,sh:48147585609250n,Q:10n**8n,l:98703493n,h:98703494n,
   bad:{3:1,7:0,19:-1,83:1},tors:[[5,4],[11,12]]},
  {j:1904,k:2209,A:226576,B:262871,N:202997935,M:30000,
   sl:1424773438129725n,sh:1424773438129727n,Q:10n**11n,l:99955910182n,h:99955910183n,
   bad:{5:1,7:0,17:0,47:-1,61:1},tors:[[3,4],[11,8]]}
];
const S=10n**20n;
for(const c of cases){
  const {j,k,A,B,N,M,sl,sh,Q,l,h,bad,tors}=c;
  assert.equal(16*A,j*j);
  assert.equal(16*B,j*k);
  const p2coeff = -(A+B+1)/4, p2lin= A*B/16;
  assert(Number.isInteger(p2coeff)&&Number.isInteger(p2lin));
  let n2=1;
  for(let x=0;x<2;x++) for(let y=0;y<2;y++)
    if(mod(y*y+x*y-x*x*x-p2coeff*x*x-p2lin*x,2)===0) n2++;
  assert.equal(n2,4);
  for(const [p,n] of tors)assert.equal(comparisonCount(p,j,k),n);
  const sd=10n**11n, sr=BigInt(N)*sd*sd;
  assert(sl*sl<=sr&&sr<=sh*sh);
  const xl=div(mul(rat(2n),pl),rat(sh,sd)),xh=div(mul(rat(2n),ph),rat(sl,sd));
  assert(le(rat(0n),xl)&&le(xh,rat(1n)));
  assert(le(rat(l,Q),expminus(xh,11))&&le(expminus(xl,10),rat(h,Q)));
  const spf=new Int32Array(M+1);
  for(let p=2;p<=M;p++) if(!spf[p]) for(let m=p;m<=M;m+=p) if(!spf[m]) spf[m]=p;
  const a=new Array(M+1).fill(0n);a[1]=1n;a[2]=BigInt(3-n2);
  for(let n=3;n<=M;n++) {
    const p=spf[n],m=n/p;
    if(m===1) a[n]=BigInt(bad[p]??(p+1-legendreCount(p,A,B)));
    else {
      let q=n;while(q%p===0)q/=p;
      if(q>1) a[n]=a[n/q]*a[q];
      else if(Object.hasOwn(bad,p)) a[n]=a[p]*a[m];
      else a[n]=a[p]*a[m]-BigInt(p)*a[m/p];
    }
  }
  let ql=S,qh=S,lo=0n,hi=0n;
  for(let n=1;n<=M;n++){
    ql=fdiv(ql*l,Q);qh=cdiv(qh*h,Q);
    const v=2n*a[n],n0=BigInt(n);
    lo+=fdiv(v*(v<0n?qh:ql),n0);hi+=cdiv(v*(v<0n?ql:qh),n0);
  }
  const tail=cdiv(4n*qh*Q,Q-h);
  assert(lo-tail>0n);
  console.log({N, a2:a[2].toString(), partialLower:lo.toString(),partialUpper:hi.toString(),tail:tail.toString(),lower:(lo-tail).toString(),upper:(hi+tail).toString(),scale:S.toString()});
}
