const p=9649n;
const mod=x=>(x%p+p)%p;
function pow(x,n){let r=1n;for(x=mod(x);n;n>>=1n,x=x*x%p)if(n&1n)r=r*x%p;return r}
function add(A,B,D){
  if(!A)return B;if(!B)return A;
  const [x,y]=A,[e,f]=B;
  if(x===e&&mod(y+f)===0n)return null;
  const m=x===e?(3n*x*x-D)*pow(2n*y,p-2n):(f-y)*pow(e-x,p-2n);
  const u=mod(m*m-x-e);
  return [u,mod(m*(x-u)-y)];
}
function mul(A,n,D){let t=null;while(n){if(n&1n)t=add(t,A,D);n>>=1n;A=add(A,A,D)}return t}
function assert(x){if(!x)throw Error("failed")}
for(let j=2n;j*j<=p;j++)assert(p%j!==0n);
assert(57n**2n+80n**2n===p&&57n%16n===9n&&80n%16n===0n&&57n%7n===1n&&80n%7n===3n);
for(const [v,N,m] of [[7394n,9536n,149n],[2255n,9764n,2441n]]){
  assert(mod(v*v)===2n);const D=mod((3n-v)**2n),R=[mod(1n+v),mod(2n*v)];
  let n=p+1n;for(let x=0n;x<p;x++){const c=pow(x*x*x-D*x,(p-1n)/2n);n+=c===p-1n?-1n:c}
  assert(n===N&&m%2n===1n&&mul(R,m,D)===null);
  for(let j=2n;j*j<=m;j++)assert(m%j!==0n);
}
console.log("Both reductions at p=9649 have the certified odd orders.");
