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
 const P=pmul(2,R);ck(vk(div(neg(P.x),P.y))===3,"dyadic doubled depth");
 let dyadic=0, normChecks=0, reference=0, pair=0, addition=0, vertical=0, tangent=0;
 const points=new Map();for(let n=-10;n<=10;n++){
  let A=pmul(2*n+1,R);points.set(n,A);ck(vk(A.y)===3&&A.y[1][0]!==0n,"signed component");dyadic++;
  ck(square(qneg(norm(A.x)))&&square(qneg(norm(sub(A.x,a)))),"norm square");normChecks++;
 }
 for(let h of [-5,-4,-3,-2,2,3,4,5]){
  let H=pmul(h,R),H1=pmul(h-1,R),S=div(H.y,H.x),T=div(H1.y,H1.x);
  let VH=div(add(S,c0),sub(one,div(R.x,H.x))),UH=div(VH,H.x),WH=div(VH,H1.x);
  ck(eq(mul(R.x,mul(UH,WH)),one),"reference unit");ck(eq(mul(VH,sub(sub(VH,mul(R.x,add(UH,WH))),mul(K(2),c0))),delta),"reference quadratic");
  ck(eq(add(sub(mul(R.x,WH),VH),c0),T),"reference opposite slope");reference++;
 }
 for(let n=-4;n<=4;n++){
  let m=2*n+1,A=points.get(n);for(let h of [-2,2,3]){
    let U=pmul(h*m,R),V=pmul((h-1)*m,R),F=inv(U.x),G=inv(V.x),s=div(U.y,U.x),t=div(V.y,V.x);
    let eta=!eq(G,F)?div(mul(add(s,t),F),sub(G,F)):div(add(mul(D,add(F,G)),sq(t)),sub(s,t));
    let pi=add(eta,add(s,t)),d=mul(eta,G);
    ck(eq(d,mul(pi,F)),"pair 1");ck(eq(mul(D,add(F,G)),sub(mul(sub(s,t),eta),sq(t))),"pair 2");ck(eq(sub(mul(d,sub(s,t)),mul(D,mul(F,G))),one),"pair 3");
    let X=mul(eta,pi),Y=neg(add(mul(add(eta,t),X),mul(D,d)));ck(eq(X,A.x)&&eq(Y,A.y),"difference");pair++;
  }
 }
 for(let i=-5;i<=5;i++)for(let j=-5;j<=5;j++){
   let A=points.get(i),B=points.get(j),C=points.get(i+j),O1=padd(A,B),O2=padd(C,R);ck(pcmp(O1,O2),"addition identity");
   const e=O1===null?0:1, XC=e?O1.x:zero,YC=e?O1.y:zero;if(!e)vertical++;if(eq(A.x,B.x)&&!eq(add(A.y,B.y),zero))tangent++;
   for(let [M,N] of [[A,B],[C,R]]){
     let l=e?(eq(M.x,N.x)?div(sub(mul(K(3),sq(M.x)),D),mul(K(2),M.y)):div(sub(N.y,M.y),sub(N.x,M.x))):zero;
     ck(eq(mul(l,sub(N.x,M.x)),mul(K(e),sub(N.y,M.y))),"chord 1");
     ck(eq(mul(l,add(M.y,N.y)),mul(K(e),sub(add(add(sq(M.x),mul(M.x,N.x)),sq(N.x)),D))),"chord 2");
     ck(eq(XC,sub(sq(l),mul(K(e),add(M.x,N.x)))),"sum x");ck(eq(YC,sub(mul(l,sub(M.x,XC)),mul(K(e),M.y))),"sum y");
     ck(eq(mul(K(1-e),sub(M.x,N.x)),zero)&&eq(mul(K(1-e),add(M.y,N.y)),zero)&&eq(mul(K(1-e),l),zero),"vertical guards");
   }
   addition++;
 }
 return {dyadic, normChecks,reference,pair,addition,vertical,tangent,scope:"Exact finite fixtures only; the symbolic and arithmetic proofs are separate."};
}
console.log(JSON.stringify(arithmeticFixtures(),null,2));
