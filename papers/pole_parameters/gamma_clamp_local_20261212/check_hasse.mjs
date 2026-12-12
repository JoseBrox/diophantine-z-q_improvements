// Finite interval certificate for the central value on y^2=x(x+6272)(x+8194).
const nmax=12000, lpf=new Int32Array(nmax+1), a=new Int32Array(nmax+1);
const ap=new Map([[2,0],[7,1],[17,1],[31,-1],[241,1]]);
for(let p=2;p<=nmax;p++)if(lpf[p]===0){
 for(let j=p;j<=nmax;j+=p)if(!lpf[j])lpf[j]=p;
 if(!ap.has(p)){
  const squares=new Uint8Array(p);for(let x=1;x<p;x++)squares[x*x%p]=1;
  let t=0;for(let x=0;x<p;x++){const k=(x*(x+6272)*(x+8194))%p;if(k)t+=squares[k]?-1:1;}
  ap.set(p,t);
 }
}
a[1]=1;
for(let n=2;n<=nmax;n++){
 const p=lpf[n],m=n/p,t=ap.get(p);
 a[n]=(m%p||[2,7,17,31,241].includes(p))?t*a[m]:t*a[m]-p*a[m/p];
}
const B=1000000n, loQ=999167n, hiQ=999168n, scale=10n**25n;
const ceil=(x,y)=>(x+y-1n)/y;
let loPower=scale,hiPower=scale,l=0n,h=0n;
for(let n=1;n<=nmax;n++){
 loPower=loPower*loQ/B;
 hiPower=ceil(hiPower*hiQ,B);
 const k=2n*BigInt(Math.abs(a[n])), d=BigInt(n);
 if(a[n]>=0){l+=k*loPower/d;h+=ceil(k*hiPower,d);}
 else{l-=ceil(k*hiPower,d);h-=k*loPower/d;}
}
const qNext=ceil(hiPower*hiQ,B), tail=ceil(4n*qNext*B,B-hiQ);
if(l-tail<=9n*scale || h+tail>=10n*scale)throw Error("central interval outside (9,10)");
if(ap.get(3)!==0||ap.get(5)!==2)throw Error("torsion reduction counts");
console.log({lower:(l-tail).toString(),upper:(h+tail).toString(),scale:scale.toString(),coeffs:Array.from(a.slice(1,21)),points:[4-ap.get(3),6-ap.get(5)]});


function smallCase(){
 const a=[0,1,0,0,0,2,0,4,0,-3,0,0,0,2,0,0,0,1,0,4,0];
 const ap=p=>{
   if(p===2)return 0;if(p===17)return 1;
   let t=0;for(let x=0;x<p;x++){
     const z=((x*(x-2)*(x-34))%p+p)%p;
     if(z)t+=Array.from({length:p},(_,j)=>j).some(j=>j*j%p===z)?-1:1;
   }
   return t;
 };
 for(let n=2;n<=20;n++){
   let p=2;while(n%p)p++;
   const m=n/p,expected=ap(p)*a[m]-((p!==2&&p!==17&&m%p===0)?p*a[m/p]:0);
   if(a[n]!==expected)throw Error("small coefficient");
 }
 // Lower bound = 8/5 - (2/3)*(5/6)^9 - 24*(5/6)^21.
 const n=8n*3n*6n**21n - 2n*5n**10n*6n**12n - 24n*15n*5n**21n;
 if(n<=0n||4-ap(3)!==4||6-ap(5)!==4)throw Error("small L or reduction");
 console.log("verified 16/17 coefficients, positive central bound and reduction counts");
}
smallCase();


function certifySix(){
 const P=[144497n,1600721n,1876241n,4839761n,7793873n,11888369n],
  n=194608861506132882412816326313769820769n, a=84n,
  A=131261697194717030129n,B=92290368644110019544n;
 const gcd=(a,b)=>{if(a<0n)a=-a;while(b)[a,b]=[b,a%b];return a;};
 const modpow=(u,v,p)=>{let r=1n;for(u=(u%p+p)%p;v;v>>=1n,u=u*u%p)if(v&1n)r=r*u%p;return r;};
 function trial(p){if(p<2n)return false;for(let d=2n;d*d<=p;d++)if(p%d===0n)return false;return true;}
 if(!P.every(q=>trial(q)&&q%32n===17n&&q%7n===3n)||P.reduce((a,b)=>a*b,1n)!==n)throw Error("six support");
 if(A*A-2n*B*B!==n||n%8n!==1n||n%3n!==1n||modpow(n,3n,7n)!==1n)throw Error("norm or local classes");
 const p=n-a*a;
 const chain=[p,2829743139914205847355071n,338081617671948129911n,1904307634289n,15025783n];
 if(!trial(chain.at(-1)))throw Error("last Pratt prime");
 for(let i=chain.length-2;i>=0;i--){
  const N=chain[i],q=chain[i+1];
  if((N-1n)%q||q*q<=N||modpow(2n,N-1n,N)!==1n||gcd(modpow(2n,(N-1n)/q,N)-1n,N)!==1n)throw Error("Pocklington condition");
 }
 if(p%8n!==1n||gcd(p,2n*a*n)!==1n||modpow(A+a,(p-1n)/2n,p)!==p-1n)throw Error("Cassels sign");
 console.log("verified the six-prime Cassels fixture, Pocklington chain, and nontrivial local sign");
}
certifySix();
