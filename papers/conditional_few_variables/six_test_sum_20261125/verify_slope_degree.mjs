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

 let checks=0,dyadic=0,ratioChecks=0;
 function diff(U,A){
   let F=inv(U.x),G=inv(A.x),s=div(U.y,U.x),t=div(A.y,A.x);
   const b=sub(G,F),k=add(s,t),k2=sq(k),dm=sub(sq(s),sq(t));
   if(eq(b,zero)||eq(k,zero)||eq(dm,zero))return;
   const V=padd(U,pneg(A));if(!V||eq(V.x,zero))throw Error("unguarded difference");
   const N=sub(add(K(2),mul(mul(s,t),add(F,G))),mul(K(2),mul(D,mul(F,G))));
   const f0=div(sq(b),mul(mul(F,G),k2));
   const s0=neg(div(N,mul(b,k)));
   ck(eq(f0,inv(V.x))&&eq(s0,div(V.y,V.x)),"original slope difference");
   const n1=add(sub(add(mul(K(2),mul(D,mul(F,G))),mul(F,sq(t))),K(2)),mul(G,sq(s)));
   const n2=add(mul(mul(s,t),k),mul(K(2),mul(D,add(mul(G,s),mul(F,t)))));
   ck(eq(div(n1,k2),f0)&&eq(neg(div(n2,dm)),s0),"reduced denominator difference");
   const B=add(sq(s),mul(K(2),mul(D,F)));
   ck(eq(sq(B),add(sq(sq(s)),mul(K(4),D))),"quadratic reciprocal slope");
   checks++;
 }
 const torsion={x:K(0),y:K(0)};
 const points=[];for(let i=-6;i<=6;i++)if(i){let A=pmul(i,R);points.push(A);points.push(padd(pneg(A),torsion));
   const s=div(A.y,A.x),T=qmul(Q(2),sq(s)[0]);
   ck(vq(T)==1+vk(s),"trace valuation");
   ck(i%2!==0?vk(s)===3:vk(s)<=-3,"canonical dyadic slope");dyadic++;
   ck(eq(sq(s),add(A.x,padd(A,torsion).x)),"trace identity");
 }
 for(const U of points)for(const A of points)diff(U,A);
 for(let i=1;i<=12;i++){
   let N=K(i,i+2),L=K(i+3,-1),W=div(N,L),barL=[L[0],qneg(L[1])];
   let J=qadd(norm(N),norm(L)),tr=qmul(Q(2),mul(N,barL)[0]);
   ck(qeq(qdiv(J,norm(L)),qadd(norm(W),Q(1)))&&qeq(qdiv(tr,norm(L)),qmul(Q(2),W[0])),"field norm/trace clearing");
   ratioChecks++;
 }
 const degree=(P,Qc,pre,n,d)=>{
   const m=[1,1,1,1,2,2];
   const L=6*Qc+m.reduce((s,k,i)=>s+k*d[i],0),N=m.reduce((s,k,i)=>s+Math.max(Qc+k*d[i],P+k*n[i]),0);
   const J=2*Math.max(L,N),K=Math.max(Qc+J,P+L+N),rad=Math.max(2*K,P+Qc+2*J)+2*Math.max(2*Qc+4,2*P);
   const q=Math.ceil(rad/2),env=2*Math.ceil(rad/4),guard=pre+P+Qc,sep=Math.max(q,env)+18;
   return {P,Qc,L,N,J,K,rad,q,guard,sep,degree:1+128*(1+guard+sep)};
 };
 const initial=degree(96,112,42,[2,2,4,4,8,2],[0,0,4,6,8,1]);
 const improved=degree(89,96,8,[2,2,2,4,2,6],[0,0,2,2,0,4]);
 ck(initial.degree===257153&&improved.degree===215041,"degree ledger");
 const eps=Q(1,1000),g=Q(1001,997),J=13;
 const deltaHeight=qdiv(qmul(Q(3,2),eps),qsub(Q(1),eps));
 const aH=qsub(Q(9,8),qmul(Q(4*J-3,4),deltaHeight));
 const aX=qadd(Q(17,8),qmul(Q(7,4),deltaHeight));
 const margin=qsub(aH,qmul(aX,qmul(g,Q(1,2))));
 ck(margin[0]>0n,"symmetric strict height margin");
 ck(5*5%23===2&&23%4===3,"split marker and nonsquare -1");
 const sums=new Set();for(const x of [-3,-2,-1,1,2,3])for(const y of [-3,-2,-1,1,2,3])sums.add(x+y);ck(sums.size===13,"contact pair sums");
 return {difference_checks:checks,dyadic_checks:dyadic,field_clearing_checks:ratioChecks,initial,improved,margin:margin.map(String).join("/"),contact_sums:sums.size,scope:"Exact finite fixtures and weighted ledgers; no arithmetic-premise verification"};
}
console.log(JSON.stringify(arithmeticFixtures(),null,2));
