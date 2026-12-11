const P=(...x)=>x.map(BigInt), trim=x=>{while(x.length&&!x.at(-1))x.pop();return x}, S=(x,y)=>trim(Array.from({length:Math.max(x.length,y.length)},(_,i)=>(x[i]||0n)+(y[i]||0n))), C=(x,c)=>trim(x.map(z=>z*BigInt(c))), M=(x,y)=>{let r=[];x.forEach((v,i)=>y.forEach((w,j)=>r[i+j]=(r[i+j]||0n)+v*w));return trim(Array.from(r,z=>z||0n))}, prod=(...x)=>x.reduce(M,[1n]), sum=(...x)=>x.reduce(S,[]), ev=(f,n,d)=>f.reduceRight(([r,m],x)=>[r*n+m*x,m*d],[0n,1n])[0], abs=x=>x<0n?-x:x, gcd=(x,y)=>y?gcd(y,x%y):abs(x);
function ds(n){n=abs(n);let p=2n,out=[1n];while(p*p<=n){if(n%p===0n){const z=[...out];let u=1n;while(n%p===0n){n/=p;u*=p;out.push(...z.map(x=>u*x))}}p=p===2n?3n:p+2n;}if(n>1n)out.push(...out.map(x=>n*x));return out}
function clean(f){if(!f.length)return f;let g=f.reduce(gcd,0n);return f.map(x=>x/g)}
function rr(f){f=clean(f);if(!f.length)throw Error('zero');const ans=[];if(f[0]===0n){ans.push([0n,1n]);while(f[0]===0n)f=f.slice(1)}if(f.length===1)return ans;
for(const n0 of ds(f[0]))for(const d of ds(f.at(-1)))if(gcd(n0,d)===1n)for(const n of [n0,-n0])if(ev(f,n,d)===0n)ans.push([n,d]);return ans}
function det(mat){const n=mat.length, all=(1<<n)-1, m=new Map;function D(s){if(!s)return [1n];if(m.has(s))return m.get(s);let i=n-s.toString(2).replaceAll('0','').length,r=[],eps=1;for(let j=0;j<n;j++)if(s&(1<<j)){r=S(r,C(M(mat[i][j],D(s^(1<<j))),eps));eps=-eps;}m.set(s,r);return r}return D(all)}
function resultant(f,g){const n=f.length-1,m=g.length-1;return det(Array.from({length:n+m},(_,i)=>Array.from({length:n+m},(_,j)=>i<m?(f[n-(j-i)]||[]):(g[m-(j-i+m)]||[]))))}
function bM(x,y){let r=Array.from({length:x.length+y.length-1},()=>[]);x.forEach((v,i)=>y.forEach((w,j)=>r[i+j]=S(r[i+j],M(v,w))));return r}
function transform(fn,zn,zd){let out=Array.from({length:4},()=>[]);for(let i=0;i<4;i++){let tmp=[fn[i]];for(let j=0;j<3;j++)tmp=bM(tmp,j<i?zn:zd);out=out.map((x,j)=>S(x,tmp[j]));}return out}
const AS=[[-1,1],[2,1],[1,2]], BS=[[3,1],[1,3],[-2,1],[-1,2],[3,2],[2,3]], companions=[[P(0,1),P(1)],[P(-2,1),P(1)],[P(2,-1),P(3,-2)]];
const cp=([r,s])=>[P(2*r,-r),P(-3*r,2*r),P(0,-s),P(s)];
const roots=f=>rr(f).map(([n,d])=>n+'/'+d);

const expect = (ok) => { if (!ok) throw Error("check failed"); };
const degenerate = new Set(["0/1","1/1","2/1","3/2"]);
const rootsAt=(f,n,d)=>roots(f.map(p=>ev(p,n,d)*d**BigInt(1-Math.max(0,p.length-1))));
expect(roots(P(-1,0,-6,0,3)).length===0);
expect(roots(P(-9,0,18,-16,3)).length===0);
for(const [r,s] of [...AS,...BS]) {
  const z = roots(P(-r,0,3*s,-2*s));
  expect(z.join() === (r===1 && s===2 ? "1/2" : ""));
}
for(const [targets,sources] of [[BS,AS],[AS,BS]]) for(const [r,s] of targets){
 const f=cp([r,s]); const [[pn,pd],[qn,qd],[un,ud]]=companions;
 const up=S(M(un,pd),C(M(ud,pn),-1)),uq=S(M(un,qd),C(M(ud,qn),-1));
 for(const [k,l] of sources){
   const h=C(M(up,qd),k),j=C(M(uq,pd),l);
   const n=S(prod(h,qn,pd),C(prod(j,pn,qd),-1)),d=prod(S(h,C(j,-1)),pd,qd);
   const H=sum(prod(f[0],d,d,d),prod(f[1],n,d,d),prod(f[2],n,n,d),prod(f[3],n,n,n));
   expect(roots(H).every(z=>degenerate.has(z)));
 }
 for(let i=0;i<3;i++){
   const [pn,pd]=companions[i];const [e,d,c,b,a]=bM(f,[C(pn,-1),pd]);
   const I=sum(C(M(a,e),12),C(M(b,d),-3),M(c,c));
   const J=sum(C(prod(a,c,e),72),C(prod(b,c,d),9),C(prod(a,d,d),-27),C(prod(b,b,e),-27),C(prod(c,c,c),-2));
   const H=sources===AS?J:S(C(prod(J,J),343),C(prod(I,I,I),-400));
   expect(roots(H).every(z=>degenerate.has(z)));
   for(let j=i+1;j<3;j++){
     const [qn,qd]=companions[j], pn1=M(pn,qd),qn1=M(qn,pd),D=M(pd,qd);
     const F=transform(f,[C(pn1,-1),qn1],[C(D,-1),D]);
     for(const [k,l] of sources){
       const g=F.map((x,i)=>C(x,BigInt(k)**BigInt(i)*BigInt(l)**BigInt(3-i)));
       for(const [n,d] of rr(resultant(F,g))) {
         if (!degenerate.has(n+'/'+d)) expect(rootsAt(f,n,d).length<2);
       }
     }
   }
 }
}
console.log("Degree-three branch, resultant, and invariant checks passed.");
