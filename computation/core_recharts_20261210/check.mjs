// Exact finite regression checks. Not proofs of prime supply, Vojta, or a smaller compiler.
function runChecks(){
 const ok=(p,msg)=>{if(!p)throw Error(msg)};
 // Binary descent matrices with actual residue labels, but synthetic
 // internal symbols. They check the leaf calculation, not prime supply.
 let seed=1234567; const bit=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed>>>30)&1};
 let matrices=0;
 for(const jr of [[7],[3,5],[7,1,1],[3,3,7],[5,7,5]])
 for(const kr of [[],[1],[3,3],[5,5],[7,7]])
 for(let rep=0;rep<12;rep++){
  const m=jr.length,n=kr.length,orig=m+1+n,p0=m,nn=orig+m-1+n;
  const rs=[...jr,3,...kr,...Array(m-1+n).fill(1)];
  const y=rs.map(x=>(x-1)/2%2|0), z=rs.map(x=>x===3||x===5?1:0);
  const a=Array.from({length:nn},()=>Array(nn).fill(0));
  const set=(i,j,c)=>{a[i][j]=c;a[j][i]=c^(y[i]&y[j])};
  for(let i=0;i<orig;i++)for(let j=i+1;j<orig;j++)set(i,j,bit());
  for(let i=0;i<m;i++)set(i,p0,((m===1?0:i===0?m-1:1)&1)^y[i]);
  if(n){
   let C=Array.from({length:m},()=>Array(n).fill(0));
   for(let i=0;i<m-1;i++){let s=0;for(let j=0;j<n-1;j++){C[i][j]=bit();s^=C[i][j]}C[i][n-1]=s}
   for(let j=0;j<n;j++){let s=y[m+1+j];for(let i=0;i<m-1;i++)s^=C[i][j];C[m-1][j]=s}
   for(let i=0;i<m;i++)for(let j=0;j<n;j++)set(i,m+1+j,C[i][j]);
  }
  for(let i=1;i<m;i++){let l=orig+i-1;set(l,0,1);set(l,i,1)}
  for(let j=0;j<n;j++){let l=orig+m-1+j;set(l,p0,1);set(l,m+1+j,1)}
  for(const both of [false,true]){
   let ids=Array.from({length:nn},(_,i)=>i).filter(i=>both||i<=m||i>=orig),N=ids.length;
   let A=ids.map(i=>ids.map(j=>i===j?0:a[i][j]));
   for(let i=0;i<N;i++)A[i][i]=A[i].reduce((x,w)=>x^w,0);
   let aa=ids.map(i=>+(i<m)),bb=ids.map(i=>i<m?1:i>=orig&&i<orig+m-1?z[i-orig+1]:0);
   let rows=[];
   for(let i=0;i<N;i++){
    let first=0n,second=0n;
    for(let j=0;j<N;j++)if(A[i][j]){first^=1n<<BigInt(j);second^=1n<<BigInt(N+j)}
    if(y[ids[i]]){first^=1n<<BigInt(N+i);second^=1n<<BigInt(N+i)}
    if(z[ids[i]])second^=1n<<BigInt(i);
    rows.push(first,second);
   }
   let v=0n;for(let i=0;i<N;i++){if(aa[i])v|=1n<<BigInt(i);if(bb[i])v|=1n<<BigInt(N+i)}
   for(let row of rows){let d=row&v,par=0;while(d){par^=1;d&=d-1n}ok(par===0,"aligned vector")}
   let rank=0;
   for(let j=0;j<2*N;j++){let pos=rows.findIndex((v,i)=>i>=rank&&((v>>BigInt(j))&1n));if(pos<0)continue;[rows[rank],rows[pos]]=[rows[pos],rows[rank]];for(let i=rank+1;i<rows.length;i++)if((rows[i]>>BigInt(j))&1n)rows[i]^=rows[rank];rank++}
   ok(rank===2*N-1,"rank one normalized descent");
   matrices++;
  }
 }
 // Exact rational arithmetic.
 const abs=x=>x<0n?-x:x;
 const gcd=(a,b)=>{a=abs(a);b=abs(b);while(b){[a,b]=[b,a%b]}return a};
 const Q=(a,b=1n)=>{a=BigInt(a);b=BigInt(b);ok(b!==0n,"denominator");if(b<0n){a=-a;b=-b}let g=gcd(a,b);return[a/g,b/g]};
 const add=(a,b)=>Q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]);
 const neg=a=>[-a[0],a[1]],sub=(a,b)=>add(a,neg(b)),mul=(a,b)=>Q(a[0]*b[0],a[1]*b[1]),div=(a,b)=>Q(a[0]*b[1],a[1]*b[0]);
 const sq=a=>mul(a,a),eq=(a,b)=>a[0]===b[0]&&a[1]===b[1];
 function isqrt(x){ok(x>=0n,"sqrt negative");if(x<2n)return x;let a=1n<<BigInt(Math.ceil(x.toString(2).length/2));while(true){let b=(a+x/a)/2n;if(b>=a)return a;a=b}}
 function sqrt(a){let x=isqrt(a[0]),y=isqrt(a[1]);ok(x*x===a[0]&&y*y===a[1],"rational square");return Q(x,y)}
 const b=Q(112,225),R=Q(112),T=Q(15),D=sub(sq(T),R);
 function param(x,y,d){x=Q(x);y=Q(y);d=Q(d);ok(eq(sq(y),mul(x,sub(sq(x),sq(d)))),"BB point");let s=div(y,mul(sqrt(div(x,b)),sub(x,d)));sqrt(div(add(sq(s),b),Q(14)));return s}
 const s=param(28,98,21),t=param(23548,3595130,2373);
 const P=div(sq(s),b),Z=div(sq(t),b),p=mul(T,s),q=mul(T,t),A=sqrt(mul(add(P,Q(1)),add(Z,Q(1))));
 const U=sqrt(div(mul(D,sub(Z,Q(1))),sub(P,Q(1)))),V=div(D,U);
 ok(eq(sq(p),mul(R,P))&&eq(sq(q),mul(R,Z))&&eq(sq(A),mul(add(P,Q(1)),add(Z,Q(1)))),"quadratic lift");
 ok(eq(mul(U,V),D)&&eq(mul(sub(P,Q(1)),U),mul(sub(Z,Q(1)),V)),"pole lift");
 // Check the all-depth strict minimum implication on bounded valuation
 // profiles; impose precisely the paired-depth bound from the proof.
 let profiles=0,ties=0,passes=0;
 for(let mu=1;mu<=17;mu+=2)
 for(let J=-32;J<=32;J+=2)for(let K=-32;K<=32;K+=2)
 for(let C=-9;C<=9;C++)for(let I=-9;I<=9;I++){
  if(J%4!==0&&4*C> -Math.abs(J)-2)continue;
  if(K%4!==0&&4*I> -Math.abs(K)-2)continue;
  let vals=[-3*mu+4*C,-5*mu+4*I,-2*mu+J,-4*mu+K],v=Math.min(...vals);
  if(vals[2]===vals[3]){ok(v<vals[2],"even tie dominated");ties++}
  if(v<0)ok(vals.filter(x=>x===v).length===1,"negative minimum unique");
  if(2*Math.min(v,0)>-mu){ok(8*C>5*mu&&8*I>9*mu&&2*J>3*mu&&2*K>7*mu,"success bounds");passes++}
  profiles++;
 }
 // Recover the old secant scale from the new ratio scale on an
 // exact rational identity (s,t,h,F,r need not be a point fixture).
 let identities=0;
 for(let ss=-4;ss<=4;ss++)for(let tt=-4;tt<=4;tt++)for(let hh=1;hh<=5;hh++){
  const S=Q(ss),t0=Q(tt),H=Q(hh),p0=add(add(H,S),t0),rr=div(p0,H);
  if(eq(add(Q(1),rr),Q(0)))continue;
  const D0=Q(7),F=div(sub(mul(sub(S,t0),H),sq(t0)),mul(D0,add(Q(1),rr)));
  const d=mul(p0,F),G=mul(rr,F);
  ok(eq(d,mul(H,G)),"secant product");
  ok(eq(sub(mul(d,sub(S,t0)),mul(D0,mul(F,G))),add(mul(D0,sq(F)),mul(sq(S),F))),"scale identity");
  identities++;
 }
 return {synthetic_descent_matrices:matrices,exact_BB_lifts:1,valuation_profiles:profiles,even_ties:ties,passing_profiles:passes,secant_identities:identities}
}
console.log(JSON.stringify(runChecks(),null,2));
