
const n=194608861506132882412816326313769820769n,
 r=8621715060440375053n,A=131261697194717030129n,B=92290368644110019544n;
const a=n-r*r,N=n*r*r,P=N-a*a;
const selected=[144497n,1600721n,1876241n,4839761n,7793873n,11888369n];
const claims=new Map([
 [r,[718476255036697921n]],[718476255036697921n,[3099646577n]],[3099646577n,[383n,73n,41n]],
 [P,[5025170147515206995219923n,165642563323n]], [5025170147515206995219923n,[17497644147377n]],
 [17497644147377n,[23268143813n]],[23268143813n,[16113673n]],[16113673n,[11779n]],
 [165642563323n,[110871863n]],[110871863n,[76253n]]
]);
function gcd(x,y){if(x<0n)x=-x;while(y)[x,y]=[y,x%y];return x;}
function pow(x,k,p){let y=1n;for(x=(x%p+p)%p;k;k>>=1n,x=x*x%p) if(k&1n)y=y*x%p;return y;}
function prime(p){
  const Q=claims.get(p);
  if(!Q){if(p<2n)return false;for(let i=2n;i*i<=p;i++)if(p%i===0n)return false;return true;}
  const F=Q.reduce((a,b)=>a*b,1n);
  return (p-1n)%F===0n&&F*F>p&&pow(2n,p-1n,p)===1n
     &&Q.every(q=>gcd(pow(2n,(p-1n)/q,p)-1n,p)===1n&&prime(q));
}
function v(a,p){let k=0;while(a%p===0n){a/=p;k++;}return k;}
if(P!==1162776232247038148837498975684629811059967420145739974360728521n||!prime(P)||!prime(r))throw Error("prime certificate");
if(selected.reduce((a,b)=>a*b,1n)!==n||!selected.every(q=>prime(q)&&q%32n===17n&&q%7n===3n)||A*A-2n*B*B!==n)throw Error("norm data");
if(r%8n!==5n||P%8n!==1n||gcd(a,N)!==1n||pow(n,(r-1n)/2n,r)!==1n||pow(r*A+a,(P-1n)/2n,P)!==P-1n)throw Error("local residue or Cassels symbol");
if(n%8n!==1n || pow(n,3n,7n)!==1n || v(a,2n)!==3 || v(a,7n)!==1)throw Error("fixed-prime preparation");
console.log("verified raw-tilt certificate: six primes, exterior r, complement, local data and Cassels sign");
