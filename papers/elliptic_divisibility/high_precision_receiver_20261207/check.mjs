// Exact finite checks, not a proof of inherited arithmetic hypotheses.
function exactAudit(){
 const abs=x=>x<0n?-x:x;
 const gcd=(a,b)=>{a=abs(a);b=abs(b);while(b){[a,b]=[b,a%b]}return a};
 class Q{
 constructor(a,b=1n){a=BigInt(a);b=BigInt(b);if(!b)throw Error("zero denominator");if(b<0n){a=-a;b=-b}let g=gcd(a,b);this.a=a/g;this.b=b/g}
 add(y){return new Q(this.a*y.b+y.a*this.b,this.b*y.b)}
 neg(){return new Q(-this.a,this.b)}
 sub(y){return this.add(y.neg())}
 mul(y){return new Q(this.a*y.a,this.b*y.b)}
 div(y){return new Q(this.a*y.b,this.b*y.a)}
 pow(n){if(n<0)return new Q(this.b,this.a).pow(-n);return new Q(this.a**BigInt(n),this.b**BigInt(n))}
 eq(y){return this.a===y.a&&this.b===y.b}
 le(y){return this.a*y.b<=y.a*this.b}
 abs(){return new Q(abs(this.a),this.b)}
 }
 let checks={tail:0,logSeries:0,oddClipping:0,dyadicClipping:0,realClipping:0,scalar:0,chart:0};
 const ck=(cond,tag)=>{if(!cond)throw Error(tag);checks[tag]++};
 const q=(a,b=1)=>new Q(a,b),zero=q(0),one=q(1);
 const vInt=(a,p)=>{if(!a)return Infinity;let k=0;while(a%p===0n){k++;a/=p}return k};
 const val=(x,p)=>x.a===0n?Infinity:vInt(x.a,p)-vInt(x.b,p);
 const mod=(a,p)=>(a%p+p)%p;
 const inv=(a,p)=>{let r=1n,b=mod(a,p),k=p-2n;while(k){if(k&1n)r=r*b%p;b=b*b%p;k>>=1n}return r};
 const unit=(x,p,m=p)=>{let a=x.a,b=x.b;while(a%p===0n&&a!==0n)a/=p;while(b%p===0n)b/=p;let r=0n;for(let i=0n;i<m;i++)if(mod(i*b-a,m)===0n){r=i;break}return r};
 const leg=(x,p)=>{let a=unit(x,p),r=1n,k=(p-1n)/2n;while(k){if(k&1n)r=r*a%p;a=a*a%p;k>>=1n}return r===1n?1:-1};
 const hilbert=(a,b,p)=>{let A=val(a,p),B=val(b,p);if(p===2n){let u=unit(a,p,8n),v=unit(b,p,8n);let e=((u-1n)/2n)*((v-1n)/2n)+BigInt(A)*(v*v-1n)/8n+BigInt(B)*(u*u-1n)/8n;return mod(e,2n)===1n?-1:1}return (mod(BigInt(A*B)*((p-1n)/2n),2n)===1n?-1:1)*(A%2?leg(b,p):1)*(B%2?leg(a,p):1)};
 const localSquare=(a,p)=>a.a!==0n&&val(a,p)%2===0&&(p===2n?unit(a,p,8n)===1n:leg(a,p)===1);
 const primes=[];for(let p=2;p<=211;p++)if(Array.from({length:Math.floor(Math.sqrt(p))-1},(_,i)=>i+2).every(d=>p%d))primes.push(BigInt(p));
 for(let s=1;s<=60;s++)for(let p of primes)if(p>BigInt(4*s+1))for(let i=Math.ceil(s/4);i<=100;i++)ck(4*i-vInt(BigInt(4*i+1),p)>=s,"tail");
 // The binomial coefficients of (1+4u)^(-1/2) satisfy (i+1)c_(i+1)=-(4i+2)c_i.
 let c=1n;for(let i=0;i<100;i++){let c1=-c*BigInt(4*i+2)/BigInt(i+1);ck(BigInt(i+1)*c1===-BigInt(4*i+2)*c,"logSeries");c=c1}
 const clip=(d,z)=>one.div(one.sub(d.mul(z.pow(2))));
 const normconst=a=>q(64).mul(a).div(one.sub(a).pow(2));
 const pts=[q(1,8),q(1,3),q(1),q(2),q(3),q(5),q(9),q(1,25)];
 for(let p of [2n,3n,5n,7n,11n,13n]){
  let ab=[];for(let u of [-7,-5,-3,-1,1,3,5,7])for(let n=-2;n<=2;n++){let a=q(u).mul(q(p).pow(n));if(!a.eq(one))ab.push(a)}
  for(let a of ab)for(let b of ab){if(hilbert(a,b,p)!==-1)continue;
   let d=normconst(a),e=normconst(b),A=val(d,p),B=val(e,p),t0=q(2).mul(one.add(a)).div(one.sub(a));
   if(p!==2n){ck(A===Math.abs(val(a,p))&&B===Math.abs(val(b,p))&&A+B>=1,"oddClipping")}
   else ck(A>=2&&B>=2,"dyadicClipping");
   for(let z of pts)for(let h of [q(1),q(p).pow(-3)]){
    let f=clip(d,z),g=clip(d,h),N=f.pow(2).sub(d.mul(g.pow(2)));
    if(p===2n){ck(val(f,p)>=-2&&val(g,p)>=-2&&val(N,p)>=-4,"dyadicClipping")}
    else ck(val(f,p)===Math.max(0,-A-2*val(z,p))&&val(N,p)===Math.min(2*val(f,p),A+2*val(g,p)),"oddClipping");
    for(let t of [0,2,4]){
     let tau=q(p).pow(-t),D=2,T=t0.add(q(256).mul(d.pow(2)).mul(e).mul(tau.pow(2*D)).mul(N));
     if(!t){let disc=T.pow(2).sub(q(4)),central=d.div(q(4));ck(!disc.eq(zero)&&localSquare(disc.div(central),p)&&!localSquare(disc,p),p===2n?"dyadicClipping":"oddClipping")}
     if(p!==2n&&t&&val(T,p)>=0&&2*D*t>3*A+B){ck(4*(-val(z,p))>=2*D*t-B&&4*(-val(h,p))>=2*D*t-A-B,"oddClipping")}
    }
   }
  }
 }
 for(let a of [q(-1),q(-1,13),q(-11),q(-33,7)])for(let b of [q(-1),q(-1,19),q(-17)])for(let z of pts)for(let h of pts){
  let d=normconst(a),e=normconst(b),tau=q(17,5),N=clip(d,z).pow(2).sub(d.mul(clip(d,h).pow(2))),pert=q(256).mul(d.pow(2)).mul(e).mul(tau.pow(4)).mul(N);
  let bound=q(4096).mul(tau.pow(4)).mul(z.pow(-4).add(q(16).mul(h.pow(-4))));
  ck(pert.le(zero)&&pert.abs().le(bound),"realClipping")
 }
 const K=(2n*3n*7n*17n*67n*113n*233n)**8n;
 for(let a=-12;a<=12;a++)for(let b=1;b<=9;b++)for(let sig of [-1,1]){
  let X=q(a,b),tau=one.add(X.pow(2)),L=[1,2,3].map(i=>one.add(q(K).mul(q(i).add(q(sig).mul(X))))),u=q(sig).mul(X).add(q(2)).add(q(1,K));
  ck(L.reduce((a,b)=>a.mul(b),one).eq(q(K**3n).mul(u.pow(3).sub(u))),"scalar");
  for(let p of [5n,11n,19n,31n])if(val(X,p)<0){let e=-val(X,p);ck(val(tau.mul(L.reduce((a,b)=>a.mul(b),one)),p)===-5*e,"scalar")}
 }
 // Check the polynomial change of chart symbolically by numerical specialization of its polynomial identities.
 for(let a of [q(1,2),q(2),q(3)])for(let b of [q(1,3),q(1),q(5)])for(let z of [q(1),q(2,7),q(4)])for(let ell of [q(-2),q(0),q(1,5)]){
  let D=z.pow(2).sub(ell.pow(2)).div(a.pow(2).add(b.pow(2))),S=z.mul(b).add(ell.mul(a)),T=z.mul(a).add(ell.mul(b)).neg(),s=S.div(a),t=T.div(b),h=z.mul(a).div(b),d=h.mul(b.pow(2));
  ck(h.mul(h.add(s).add(t)).eq(z.pow(2))&&d.eq(h.add(s).add(t).mul(a.pow(2))),"chart");
  ck(D.mul(a.pow(2).add(b.pow(2))).eq(s.sub(t).mul(h).sub(t.pow(2))),"chart");
  ck(S.pow(2).add(D.mul(a.pow(4))).eq(T.pow(2).add(D.mul(b.pow(4)))),"chart");
  ck(S.pow(2).add(D.mul(a.pow(4))).eq(d.mul(s.sub(t)).sub(D.mul(a.pow(2)).mul(b.pow(2)))),"chart")
 }
 return checks
}
console.log(JSON.stringify(exactAudit()));
