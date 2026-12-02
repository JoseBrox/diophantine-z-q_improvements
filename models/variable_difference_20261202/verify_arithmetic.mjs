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

 const torsion={x:K(0),y:K(0)};
 const points=new Map();let quotientChecks=0,pairChecks=0,tangentChecks=0;
 const code=(A)=>{const a=A.x,k=div(A.y,a),d=div(D,a);return {xp:sub(a,d),ell:qadd(add(a,d)[0],qmul(Q(2),k[1])),Yp:mul(k,add(a,d))}};
 for(let m of [-3,-1,1,3]){
    let A=pmul(m,R),B=padd(A,torsion),c=code(A),e=code(B),cn=code(pneg(A));
    const s=div(A.y,A.x),d=div(D,A.x),p=add(A.x,d)[0];
    ck(vk(A.x)===0&&vk(s)===3&&vq(p)===1&&vq(s[1])===1,"odd dyadic code");
    ck(eq(c.xp,e.xp)&&eq(c.Yp,e.Yp)&&qeq(c.ell,qneg(e.ell)),"torsion invariance");
    ck(c.ell[0]!==0n&&cn.ell[0]!==0n&&!qeq(qmul(c.ell,c.ell),qmul(cn.ell,cn.ell)),"opposite index separation");
    ck(eq(sq(c.Yp),mul(c.xp,add(sq(c.xp),mul(K(4),D)))),"isogeny equation");
    points.set(m,A);quotientChecks++;
 }
 const CR=code(R);ck(eq(CR.xp,K(24,-16))&&eq(CR.Yp,K(-160,116)),"fixed isogeny point");
 for(const [m,A0] of points)for(let eps of [0,1])for(let j of [-2,2]){
    let A=eps?padd(A0,torsion):A0,U=pmul(j*m,R),V=padd(U,pneg(A));
    const a=A.x,k=div(A.y,a),d=div(D,a),F=inv(U.x),G=inv(V.x),s=div(U.y,U.x),t=div(V.y,V.x);
    const eta=!eq(G,F)?div(mul(add(s,t),F),sub(G,F)):div(add(mul(D,add(F,G)),sq(t)),sub(s,t));
    const pi=add(eta,add(s,t)),dp=mul(eta,G),v0=inv(dp),l=sub(sub(sub(v0,eta),pi),mul(K(2),k));
    ck(eq(mul(eta,pi),a)&&eq(mul(v0,l),d),"chart quadrics");
    ck(eq(sub(sub(v0,k),eta),s)&&eq(add(sub(pi,v0),k),t),"affine slopes");
    ck(eq(mul(pi,v0),U.x)&&eq(mul(eta,v0),V.x),"recovered abscissas");
    for(let c0 of [K(2),K(-3)]){
      const C=div(c0,v0);ck(eq(div(C,add(C,pi)),div(c0,add(c0,U.x))),"shared first fraction");
      ck(eq(div(C,add(C,eta)),div(c0,add(c0,V.x))),"shared second fraction");
    }
    pairChecks++;
 }
 for(let m of [-1,1]){
   const U=pmul(m,R),V=pneg(U),A=pmul(2*m,R),s=div(U.y,U.x),t=neg(s),F=inv(U.x),G=F;
   const eta=div(add(mul(D,add(F,G)),sq(t)),sub(s,t)),pi=eta,v0=inv(mul(eta,G));
   const a=A.x,k=div(A.y,a),d=div(D,a),l=sub(sub(sub(v0,eta),pi),mul(K(2),k));
   ck(eq(mul(eta,pi),a)&&eq(mul(v0,l),d)&&eq(sub(sub(v0,k),eta),s)&&eq(add(sub(pi,v0),k),t),"tangent chart");
   tangentChecks++;
 }
 return {quotient_checks:quotientChecks,pair_checks:pairChecks,tangent_checks:tangentChecks,scope:"Exact finite field-arithmetic fixtures; the complete chart and saturation proofs are separate."};
}
console.log(JSON.stringify(arithmeticFixtures(),null,2));
