// node check_reference_index.mjs
import assert from "node:assert/strict";
const p=17, f=a=>((a%p)+p)%p;
for(const [r,order] of [[6,10],[11,4]]) {
  assert.equal(f(r*r),2);
  const D=f((3-r)**2), R=[f(1+r),f(2*r)];
  assert.notEqual(D,0);
  assert.equal(f(R[1]**2-R[0]**3+D*R[0]),0);
  const add=([x,y],[X,Y])=>{
    if(x===X&&f(y+Y)===0) return null;
    const den=f(x===X?2*y:X-x);
    const inv=Array.from({length:p},(_,i)=>i).find(i=>f(den*i)===1);
    assert.notEqual(inv,undefined);
    const slope=f(inv*(x===X?3*x*x-D:Y-y)), xx=f(slope*slope-x-X);
    return [xx,f(slope*(x-xx)-y)];
  };
  let Q=R;
  for(let n=2;n<=order;n++) {
    Q=add(Q,R);
    if(n===order) assert.equal(Q,null);
    else assert.notEqual(Q,null);
  }
}
let fixtures=0;
for(let d=1n;d<=8n;d++) for(let z=-73n;z<=73n;z++) {
  if(!z || z===-1n || z===1n || z===d*d) continue;
  const j=(a,b,c)=>[16n*(b*b+12n*a*c)**3n,a*c*(b*b-4n*a*c)**2n];
  let [n,m]=j(z*z,-2n*z*d*d,d*d*(d*d-z)); // d² times the splitting quartic
  assert.equal(n*z*z*(d*d-z),m*64n*(4n*d*d-3n*z)**3n);
  [n,m]=j((1n-z)**2n,-2n*z*(1n+6n*z+z*z),z*z*(1n-z)**2n);
  assert.equal(n*z*z*(1n-z*z)**4n,m*16n*(z**4n+14n*z*z+1n)**3n);
  fixtures++;
}
console.log({ordersAt17:[10,4],invariantFixtures:fixtures});
