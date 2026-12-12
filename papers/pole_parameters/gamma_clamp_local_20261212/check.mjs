// Exact branch-dependence tests of the gamma clamp over finite fields.
// Does not check rational points or infer any local statement by extrapolation.
const mod=(x,p)=>(x%p+p)%p;
function field(p) {
 const pow=(a,n)=>{let r=1;for(;n;n>>=1,a=mod(a*a,p))if(n&1)r=mod(r*a,p);return r;};
 let d=2;while(pow(d,(p-1)/2)===1)d++;
 const i=x=>mod(x,p), re=x=>x%p, im=x=>Math.floor(x/p);
 const add=(a,b)=>mod(re(a)+re(b),p)+p*mod(im(a)+im(b),p);
 const neg=a=>mod(-re(a),p)+p*mod(-im(a),p);
 const mul=(a,b)=>mod(re(a)*re(b)+d*im(a)*im(b),p)+p*mod(re(a)*im(b)+im(a)*re(b),p);
 const conj=a=>re(a)+p*mod(-im(a),p);
 const inv=a=>{if(!a)throw Error("zero");return mul(conj(a),pow(re(mul(a,conj(a))),p-2));};
 return {i,add,neg,mul,conj,inv,sub:(a,b)=>add(a,neg(b)),sq:a=>mul(a,a),pow};
}
function algebra(p) {
 const f=field(p),{i,add,neg,mul,conj,inv,sub,sq}=f, half=inv(2);
 const times=(a,b)=>{let r=Array(a.length+b.length-1).fill(0);for(let j=0;j<a.length;j++)for(let k=0;k<b.length;k++)r[j+k]=add(r[j+k],mul(a[j],b[k]));return r;};
 const root=(a)=>{
   const n=(a.length-1)/2;if(n%1||a.at(-1)!==1)throw Error("monic even degree");
   const q=Array(n+1).fill(0);q[n]=1;
   for(let j=n-1;j>=0;j--){let x=0;for(let k=j+1;k<n;k++)x=add(x,mul(q[k],q[n+j-k]));q[j]=mul(sub(a[n+j],x),half);}
   return times(q,q).every((x,j)=>x===a[j])?q:null;
 };
 const poly=(a)=>a===-1?[1,0,0,1]:[1,mul(i(-2),inv(a)),sq(inv(a)),1];
 const reverse=(P,c)=>[mul(sq(c),c),mul(P[2],sq(c)),mul(P[1],c),1];
 const D=(P,Q,c)=>times(times(P,Q),[c,add(1,c),1]);
 const classify=(c,A,B)=>root(D(poly(A),reverse(poly(B),c),c));
 return {...f,classify,root,poly,reverse};
}
let split=0,inert=0,dep=0;
for(const p of [19,23,29,31,37,41,43,47]) {
 const F=algebra(p),{classify,sq,conj,pow}=F;
 const As=[...new Set(Array.from({length:p-1},(_,i)=>sq(i+1))),-1];
 const Ai=[...new Set(Array.from({length:p*p-1},(_,i)=>sq(i+1))),-1];
 for(let c=1;c<p;c++){
   const nonsquare=pow(c,(p-1)/2)!==1;
   if(nonsquare) for(const a of As)for(const b of As) {
     split++;if(classify(c,a,b))throw Error(JSON.stringify(["split-dependence",p,c,a,b]));
   }
   for(const a of Ai) {
     inert++;const q=classify(c,a,a===-1?-1:conj(a));
     if(!q)continue; dep++;
     if(nonsquare||q[0]!==sq(c))throw Error(JSON.stringify(["inert-descent",p,c,a,q]));
   }
 }
}
console.log("checked",split,"split cases and",inert,"inert cases;",dep,"compatible inert dependencies");
