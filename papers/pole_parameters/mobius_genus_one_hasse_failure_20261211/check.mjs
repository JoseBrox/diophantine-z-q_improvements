const den=10n**11n,L=99359488669n,U=L+1n,sc=10n**20n,N0=1800,N=956130n;
const mul=(a,b)=>[a[0]*b[0],a[1]*b[1]],add=(a,b)=>[a[0]*b[1]+b[0]*a[1],a[1]*b[1]],neg=a=>[-a[0],a[1]],lt=(a,b)=>a[0]*b[1]<b[0]*a[1];
const ss=10n**9n,sl=977819001656n,su=sl+1n,ps=10n**15n,pl=3141592653589793n,pu=pl+1n;
if(!(sl*sl<N*ss*ss && su*su>N*ss*ss))throw "sqrt";
function atanDen(m, n) {
 let s=[0n,1n];
 for(let k=0;k<=n;k++){const a=[1n,BigInt(2*k+1)*m**BigInt(2*k+1)];s=add(s,k%2?neg(a):a);}
 return s;
}
const pl0=add(mul([16n,1n],atanDen(5n,13)),neg(mul([4n,1n],atanDen(239n,12))));
const pu0=add(mul([16n,1n],atanDen(5n,12)),neg(mul([4n,1n],atanDen(239n,13))));
if(!lt([pl,ps],pl0)||!lt(pu0,[pu,ps]))throw Error("pi");
const zl=[2n*pl*ss,ps*su],zu=[2n*pu*ss,ps*sl];
function poly(z,j){let t=[1n,1n],s=t;for(let i=1;i<=j;i++){t=mul(t,[z[0],z[1]*BigInt(i)]);s=add(s,i%2?neg(t):t);}return s}
if(!(lt([L,den],poly(zu,7))&&lt(poly(zl,6),[U,den])))throw "q";
const split=new Set([2,5,7,29,157]),bad=new Set([...split,3]),A=56*56+785*785,B=56*56*785*785,ap=new Int32Array(N0+1),sp=new Int32Array(N0+1),co=new Int32Array(N0+1);
for(let p=2;p<=N0;p++)if(sp[p]===0){
 for(let j=p;j<=N0;j+=p)if(!sp[j])sp[j]=p;
 if(bad.has(p)){ap[p]=split.has(p)?1:-1;continue}
 let leg=new Int8Array(p);leg.fill(-1);leg[0]=0;
 for(let i=1;i<=(p-1)/2;i++)leg[i*i%p]=1;
 let a=A%p,b=B%p,t=0;
 for(let x=0;x<p;x++)t+=leg[x*(x*x+a*x+b)%p];
 ap[p]=-t;
}
if(12-ap[11]!==16||48-ap[47]!==40)throw Error("torsion reductions");
const fl=(a,b)=>a>=0n?a/b:-((-a+b-1n)/b),cl=(a,b)=>-fl(-a,b);
let ql=sc,qu=sc,bl=0n,bu=0n;co[1]=1;
for(let n=1;n<=N0;n++){
 if(n>1){let p=sp[n],q=n/p;co[n]=ap[p]*co[q]-(q%p===0&&!bad.has(p)?p*co[q/p]:0)}
 ql=fl(ql*L,den);qu=cl(qu*U,den);
 let a=2n*BigInt(co[n]);
 bl+=fl(a*(a<0n?qu:ql),BigInt(n));bu+=cl(a*(a<0n?ql:qu),BigInt(n));
}
const tail=cl(4n*qu*U,den-U);
if(bl-tail<=0n)throw "not positive";
console.log([bl,bu,tail,sc].map(String));
