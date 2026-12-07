// Finite exact checks; universal arguments are in late_multi_proximity.md.
function test(){
const abs=x=>x<0n?-x:x,gcd=(a,b)=>{a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a};
class Q{constructor(a,b=1){a=BigInt(a);b=BigInt(b);if(!b)throw Error("zero denominator");if(b<0n){a=-a;b=-b}let g=gcd(a,b);this.a=a/g;this.b=b/g}add(y){return new Q(this.a*y.b+y.a*this.b,this.b*y.b)}neg(){return new Q(-this.a,this.b)}sub(y){return this.add(y.neg())}mul(y){return new Q(this.a*y.a,this.b*y.b)}div(y){return new Q(this.a*y.b,this.b*y.a)}pow(n){return n<0?new Q(this.b,this.a).pow(-n):new Q(this.a**BigInt(n),this.b**BigInt(n))}eq(y){return this.a===y.a&&this.b===y.b}}
const q=(a,b=1)=>new Q(a,b),one=q(1),zero=q(0);
const mod=(a,p)=>(a%p+p)%p;
function vi(a,p){if(!a)return Infinity;let n=0;while(a%p===0n){n++;a/=p}return n}
const v=(x,p)=>x.a===0n?Infinity:vi(x.a,p)-vi(x.b,p);
function unit(x,p,M=p){let a=x.a,b=x.b;while(a&&a%p===0n)a/=p;while(b%p===0n)b/=p;for(let i=0n;i<M;i++)if(mod(i*b-a,M)===0n)return i;throw Error("unit")}
function leg(x,p){let a=unit(x,p),j=(p-1n)/2n,R=1n;while(j){if(j&1n)R=R*a%p;a=a*a%p;j>>=1n}return R===1n?1:-1}
function hs(a,b,p){let A=v(a,p),B=v(b,p);if(p===2n){let u=unit(a,p,8n),w=unit(b,p,8n),e=((u-1n)/2n)*((w-1n)/2n)+BigInt(A)*(w*w-1n)/8n+BigInt(B)*(u*u-1n)/8n;return mod(e,2n)===1n?-1:1}return (mod(BigInt(A*B)*((p-1n)/2n),2n)?-1:1)*(A%2?leg(b,p):1)*(B%2?leg(a,p):1)}
const sq=(a,p)=>a.a!==0n&&v(a,p)%2===0&&(p===2n?unit(a,p,8n)===1n:leg(a,p)===1);
const norm=a=>q(64).mul(a).div(one.sub(a).pow(2));
const ct={normalization:0,proximity:0,clipping:0,integerCompleteness:0,soundness:0};
function ck(ok,k){if(!ok)throw Error(k);ct[k]++}
for(let p of [2n,3n,5n,7n,11n,13n,17n]){
 const pars=[];for(let u of [-7,-3,-1,1,3,5,7])for(let n=-2;n<=2;n++){let a=q(u).mul(q(p).pow(n));if(!a.eq(one))pars.push(a)}
 for(let a of pars)for(let b of pars){if(hs(a,b,p)!==-1)continue;
 const aa=norm(a),bb=norm(b),A=v(aa,p),B=v(bb,p),m=Math.min(A,B),d0=aa.add(bb).sub(aa.mul(bb)),d=norm(d0),l=v(d,p),t0=q(2).mul(one.add(d0)).div(one.sub(d0));
 ck(v(d0,p)>=m&&v(d0,p)<=m+(p===2n?2:0)&&!sq(d,p)&&v(t0,p)>=0,"normalization");
 ck(p===2n?(l>=m+6&&l<=m+8):l===m&&A+B>=m+1,"normalization");
 const ph=z=>one.div(one.sub(d.mul(z.pow(2))));
 for(let s of [-3,-2,-1,0,1,2,3]){
  let f=q(3).mul(q(p).pow(s)),g=q(5).mul(q(p).pow(-s));
  let R=one,L=0,Cp=0;
  for(let z of [f,g]){let w=v(z,p);R=R.mul(z.sub(d.div(z))).mul(one.div(z).sub(d.mul(z)));L+=Math.max(0,2*Math.abs(w)-l);Cp+=2*Math.abs(w)}
  ck(p===2n?-v(R,p)>=L-4:-v(R,p)===L,"proximity");
  ck(-v(R,p)<=Cp,"proximity");
  let D=1, deep=2*Cp+(p===2n?12:2),gj=q(p).pow(-deep),h=q(p).pow(-deep-1);
  let N=ph(gj).pow(2).sub(d.mul(ph(h).pow(2))),T=t0.sub(q(4096).mul(aa).mul(bb).mul(R.pow(2*D)).mul(N));
  let disc=T.pow(2).sub(q(4)),central=d.div(q(4));
  ck(disc.a!==0n&&sq(disc.div(central),p)&&!sq(disc,p),"integerCompleteness");
  for(let [j,k] of [[-1,-1],[-3,-2],[-5,1],[0,0],[1,-3],[-7,-6]]){
   let gj=q(p).pow(j),h=q(p).pow(k),u=ph(gj),w=ph(h),N=u.pow(2).sub(d.mul(w.pow(2))),t=-v(R,p);
   let mn=Math.min(2*v(u,p),l+2*v(w,p));
   ck(p===2n?v(N,p)<=mn+2:v(N,p)===mn,"clipping");
   let T=t0.sub(q(4096).mul(aa).mul(bb).mul(R.pow(2*D)).mul(N));
   let penalty=(A+B+l+(p===2n?14:0))/2;
   if(v(T,p)>=0&&D*t>penalty){ck(j<0&&k<0&&D*t<=2*(-k)+penalty,"soundness")}
  }
 }
 }
}
return ct
}
console.log(test());
