import assert from 'node:assert/strict';
function check(q){let p=2969,m=x=>(x%q+q)%q,e=(x,n)=>{let r=1;while(n){if(n%2)r=m(r*x);x=m(x*x);n>>=1}return r},sq=x=>e(x,(q-1)/2)===1;if(q===p||!sq(2)||sq(p))return null;let cnt=0,bad=[];for(let al=0;al<q;al++)for(let b=0;b<q;b++){if(m(al*al+3*b*b-2*p-3))continue;cnt++;let a=m((al+b)*e(2,q-2)),roots=[0,a,b,1,a+1,b+1].map(m),good=[];for(let z=0;z<q;z++){let rs=roots.map(r=>m(z-r));if(rs.includes(0))continue;let n=m(rs.slice(0,3).reduce((a,b)=>a*b,1)),v=m(rs.slice(3).reduce((a,b)=>a*b,1)),u=m(n*e(v,q-2));if(!m(u*u-3*u+1))continue;if(sq(u))good.push(z);}if(!good.length)bad.push([al,b,roots]);}return[q,cnt,bad.length,bad.slice(0,6)]}

for(let ell=3;ell<=99;ell+=2){
  if(Array.from({length:Math.floor(Math.sqrt(ell))-1},(_,x)=>x+2).some(q=>ell%q===0))continue;
  const r=check(ell); if(r){assert.equal(r[2],0);console.log(r);}
}
// 17:18 pairs, 0 failures; 31:30,0; 41:42,0; 97:96,0.
const p=2969,z=1692,A=[0,1440,2947,1,1441,2948],m=x=>(x%p+p)%p,e=(x,n)=>{let r=1;while(n){if(n%2)r=m(r*x);x=m(x*x);n>>=1}return r};
const F=A.map(r=>m(z-r)),n1=m(F.slice(0,3).reduce((a,b)=>a*b,1)),n2=m(F.slice(3).reduce((a,b)=>a*b,1)),u=m(n1*e(n2,p-2)),uprime=m(u*F.reduce((s,x,i)=>s+(i<3?1:-1)*e(x,p-2),0));
assert.equal(67**2+3*22**2,5941);
for(let d=2;d*d<=p;d++) assert.notEqual(p%d,0);
assert.deepEqual(F,[1692,252,1714,1691,251,1713]);
assert.equal(F.every(x=>e(x,(p-1)/2)===1),true);
assert.equal(e(3,(p-1)/2),p-1);
assert.deepEqual([n1,n2,u,uprime,m((2*u-3)*uprime),m(n1-n2),e(m(n1-n2),(p-1)/2)],[2826,899,2916,1222,407,1927,2968]);
assert.equal(m(u*u-3*u+1),0);
console.log('p=2969 fixture verified');
