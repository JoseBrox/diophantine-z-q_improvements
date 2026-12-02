// Reproduce finite exact checks over Q(sqrt(2)); no floating-point arithmetic.
function arithmeticFixtures(){
 const abs=x=>x<0n?-x:x;
 const gcd=(a,b)=>{a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a||1n};
 const Q=(a,b=1n)=>{a=BigInt(a);b=BigInt(b);if(!b)throw Error("zero denominator");if(b<0n){a=-a;b=-b}const g=gcd(a,b);return[a/g,b/g]};
 const qadd=(a,b)=>Q(a[0]*b[1]+a[1]*b[0],a[1]*b[1]);
 const qneg=a=>[-a[0],a[1]], qsub=(a,b)=>qadd(a,qneg(b)), qmul=(a,b)=>Q(a[0]*b[0],a[1]*b[1]), qinv=a=>Q(a[1],a[0]), qdiv=(a,b)=>qmul(a,qinv(b));
 const qeq=(a,b)=>a[0]===b[0]&&a[1]===b[1];
 const K=(a,b=0)=>[Q(a),Q(b)], zero=K(0),one=K(1);
 const add=(a,b)=>[qadd(a[0],b[0]),qadd(a[1],b[1])];
 const neg=a=>[qneg(a[0]),qneg(a[1])],sub=(a,b)=>add(a,neg(b));
 const mul=(a,b)=>[qadd(qmul(a[0],b[0]),qmul(Q(2),qmul(a[1],b[1]))),qadd(qmul(a[0],b[1]),qmul(a[1],b[0]))];
 const sq=a=>mul(a,a),norm=a=>qsub(qmul(a[0],a[0]),qmul(Q(2),qmul(a[1],a[1])));
 const inv=a=>[qdiv(a[0],norm(a)),qdiv(qneg(a[1]),norm(a))],div=(a,b)=>mul(a,inv(b));
 const eq=(a,b)=>qeq(a[0],b[0])&&qeq(a[1],b[1]);
 const ck=(ok,msg)=>{if(!ok)throw Error(msg)};
 const a=K(3,-1),D=sq(a),R={x:K(1,1),y:K(0,2)}, c0=K(4,-2),delta=K(-23,17);
 const pneg=A=>A===null?null:{x:A.x,y:neg(A.y)};
 const pcmp=(A,B)=>A===null?B===null:B!==null&&eq(A.x,B.x)&&eq(A.y,B.y);
 function padd(A,B){
  if(A===null)return B;if(B===null)return A;
  if(eq(A.x,B.x)&&eq(add(A.y,B.y),zero))return null;
  let l=eq(A.x,B.x)?div(sub(mul(K(3),sq(A.x)),D),mul(K(2),A.y)):div(sub(B.y,A.y),sub(B.x,A.x));
  let x=sub(sub(sq(l),A.x),B.x),y=sub(mul(l,sub(A.x,x)),A.y);
  ck(eq(sq(y),mul(x,sub(sq(x),D))),"off curve");return{x,y};
 }
 function pmul(m,A){if(m<0)return pmul(-m,pneg(A));let O=null;while(m){if(m%2)O=padd(O,A);m=Math.floor(m/2);if(m)A=padd(A,A)}return O}
 function v2(n){n=abs(n);if(!n)return 1000000000;let v=0;while(!(n&1n)){n>>=1n;v++}return v}
 const vq=a=>a[0]?v2(a[0])-v2(a[1]):1000000000;
 const vk=a=>Math.min(2*vq(a[0]),2*vq(a[1])+1);
 function isqrt(x){if(x<0n)return -1n;if(x<2n)return x;let r=1n<<BigInt(Math.ceil(x.toString(2).length/2));while(true){let t=(r+x/r)>>1n;if(t>=r)return r;r=t}}
 const square=a=>a[0]>=0n&&isqrt(a[0])**2n===a[0]&&isqrt(a[1])**2n===a[1];


 function sqrtQ(z){if(!square(z))return null;return Q(isqrt(z[0]),isqrt(z[1]))}
 function sqrtK(z){
    const nr=sqrtQ(norm(z));if(nr===null)return null;
    for(const n of [nr,qneg(nr)]){
       const u=sqrtQ(qdiv(qadd(z[0],n),Q(2)));
       if(u===null)continue;
       if(u[0]!==0n){
           const v=qdiv(z[1],qmul(Q(2),u)),w=[u,v];
           if(eq(sq(w),z))return w;
       }else if(z[1][0]===0n){
           const v=sqrtQ(qdiv(z[0],Q(2)));
           if(v!==null&&eq(sq([Q(0),v]),z))return [Q(0),v];
       }
    }
    return null;
 }
 const coeff=div(D,R.x);
 const points=new Map();let labelChecks=0,pairChecks=0,additionChecks=0,tangentChecks=0;
 for(const m of [-5,-3,-1,1,3,5]){
   const A=pmul(m,R),alpha=sqrtK(div(A.x,R.x));
   ck(alpha!==null&&!eq(alpha,zero),"odd coset square root");
   const k=div(A.y,A.x),dd=div(D,A.x);
   ck(vk(A.x)===0&&vk(k)===3&&k[1][0]!==0n,"dyadic signed slope");
   for(const aa of [alpha,neg(alpha)]){
     const beta=inv(aa);
     ck(eq(mul(aa,beta),one)&&eq(mul(R.x,sq(aa)),A.x)&&eq(mul(coeff,sq(beta)),dd),"reciprocal square labels");
     ck(eq(sq(k),sub(mul(R.x,sq(aa)),mul(coeff,sq(beta)))),"slope square equation");
     ck(!qeq(k[1],qneg(k[1])),"signed code");
     labelChecks++;
   }
   const otherX=neg(dd);
   ck(sqrtK(div(otherX,R.x))===null,"other fixed-slope point excluded");
   ck(eq(sub(otherX,div(D,otherX)),sq(k)),"other fixed-slope point");
   points.set(m,{A,alpha,k,dd});
 }
 ck(qeq(norm(R.x),Q(-1))&&qeq(norm(a),Q(7))&&qeq(norm(K(-1)),Q(1)),"independent square classes");
 for(const [m,{A,alpha,k,dd}] of points)for(let j of [-2,2]){
    const U=pmul(j*m,R),V=padd(U,pneg(A)),F=inv(U.x),G=inv(V.x),s=div(U.y,U.x),t=div(V.y,V.x);
    const eta=!eq(G,F)?div(mul(add(s,t),F),sub(G,F)):div(add(mul(D,add(F,G)),sq(t)),sub(s,t));
    const pi=add(eta,add(s,t)),dp=mul(eta,G),v0=inv(dp),l=sub(sub(sub(v0,eta),pi),mul(K(2),k));
    ck(eq(mul(eta,pi),mul(R.x,sq(alpha)))&&eq(mul(v0,l),mul(coeff,sq(inv(alpha)))),"compressed difference quadrics");
    ck(eq(sub(sub(v0,k),eta),s)&&eq(add(sub(pi,v0),k),t),"slopes");
    ck(eq(mul(pi,v0),U.x)&&eq(mul(eta,v0),V.x),"abscissas");
    pairChecks++;
 }
 function chord(A,B,C){
   const sum=padd(A,B),eps=sum===null?K(0):K(1);
   const cx=sum===null?zero:sum.x,cy=sum===null?zero:sum.y;
   let ell=zero;
   if(sum!==null){
     if(eq(A.x,B.x)){ell=div(sub(mul(K(3),sq(A.x)),D),mul(K(2),A.y));tangentChecks++;}
     else ell=div(sub(B.y,A.y),sub(B.x,A.x));
   }
   const Q12=sub(add(add(sq(A.x),mul(A.x,B.x)),sq(B.x)),D);
   ck(pcmp(sum,C),"addition fixture");
   ck(eq(mul(ell,sub(B.x,A.x)),mul(eps,sub(B.y,A.y))),"chord");
   ck(eq(mul(ell,add(A.y,B.y)),mul(eps,Q12)),"tangent");
   ck(eq(cx,sub(sq(ell),mul(eps,add(A.x,B.x))))&&eq(cy,sub(mul(ell,sub(A.x,cx)),mul(eps,A.y))),"sum");
   ck(eq(mul(sub(one,eps),sub(A.x,B.x)),zero)&&eq(mul(sub(one,eps),add(A.y,B.y)),zero)&&eq(mul(sub(one,eps),ell),zero),"vertical guards");
   if(pcmp(B,R)){
       const right=sub(Q12,mul(sub(one,eps),sub(mul(K(3),sq(R.x)),D)));
       ck(eq(right,mul(ell,add(A.y,B.y))),"right chord without square register");
   }
 }
 for(const i of [-1,0,1])for(const j of [-1,0,1]){
    const A=points.get(2*i+1).A,B=points.get(2*j+1).A,C=points.get(2*(i+j)+1).A;
    const sum=padd(A,B);
    chord(A,B,sum);chord(C,R,sum);additionChecks++;
 }
 return {label_sign_fixtures:labelChecks,pair_fixtures:pairChecks,addition_fixtures:additionChecks,tangent_branches:tangentChecks,scope:"Exact finite field-arithmetic checks, not a proof of inherited arithmetic premises."};
}
console.log(JSON.stringify(arithmeticFixtures(),null,2));
