// Run with Node.js. Euler coefficients below are exact integer operations;
// all integration enclosures and rounding from here use BigInt.
const D=791,N=5000,J=12000,S=10n**22n,B=1000000n;
const as=new Int32Array(N+1),f=new Int32Array(N+1);as[1]=1;
for(let p=2;p<=N;p++)if(!f[p])for(let n=p;n<=N;n+=p)if(!f[n])f[n]=p;
for(let n=2;n<=N;n++){
 const p=f[n]; if(p===2||D%p===0)continue;
 if(n===p){
   if(p%4===3)continue;
   const sq=new Int8Array(p).fill(-1);sq[0]=0;
   for(let x=1;x<p;x++)sq[x*x%p]=1;
   let a=0;
   for(let x=0;x<p;x++)a-=sq[((x*x%p)*x-x+p)%p];
   as[p]=a*sq[((-D)%p+p)%p];
 } else {
   const j=n/p;
   as[n]=as[p]*as[j]-(j%p===0?p*as[j/p]:0);
 }
}
const M0=1404n,M1=1405n;
const sl=1414213n,su=1414214n,pl=3141592n,pu=3141593n;
if(!(sl*sl<2n*B*B&&su*su>2n*B*B&&2n*791n*M0*su<pl*B&&2n*791n*M1*sl>pu*B))throw Error('c bracket');
const down=(a,b)=>a/b, up=(a,b)=>(a+b-1n)/b;
function bounds(m){
 const d=24n*B**4n;
 const n=24n*B**4n-24n*m*B**3n+12n*m*m*B**2n-4n*m**3n*B;
 return [down(n*S,d),up((n+m**4n)*S,d)];
}
const l=bounds(M1)[0],u=bounds(M0)[1], L=[S], U=[S];
for(let j=1;j<=J;j++){L[j]=down(L[j-1]*l,S);U[j]=up(U[j-1]*u,S)}
const eL=Array(J+1).fill(0n),eU=Array(J+1).fill(0n);
eU[J]=up(U[J]*B,M0*BigInt(J));
for(let n=J-1;n>=1;n--){
 eL[n]=eL[n+1]+down(L[n+1],BigInt(n+1));
 eU[n]=eU[n+1]+up(U[n],BigInt(n));
}
let lo=0n,hi=0n;
for(let n=1;n<=N;n++){
 const q=BigInt(n),p=BigInt(2*as[n]);
 if(p>=0n){lo+=down(p*eL[n],q);hi+=up(p*eU[n],q)}
 else {lo-=up(-p*eU[n],q);hi-=down(-p*eL[n],q)}
}
const tail=up(4n*U[N+1]*B*S,M0*BigInt(N+1)*(S-u));
lo-=tail;hi+=tail;
if(!(lo>5n*S&&hi<10n*S))throw Error('bad interval');
console.log({lower:String(lo),upper:String(hi),scale:String(S),tail:String(tail)});
