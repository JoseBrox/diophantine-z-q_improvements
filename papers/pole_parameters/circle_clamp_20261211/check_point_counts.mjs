function count(p,k) {
  const q=p**k,R=(a,b)=>a+p*b,A=a=>a%p,B=a=>Math.floor(a/p);
  const mod=x=>(x%p+p)%p;
  const sqp=new Set(Array.from({length:p},(_,j)=>j*j%p));
  let ns=2; while(k===2&&sqp.has(ns)) ++ns;
  const mul=(u,v)=>R(mod(A(u)*A(v)+ns*B(u)*B(v)),mod(A(u)*B(v)+B(u)*A(v)));
  const add=(u,v)=>R(mod(A(u)+A(v)),mod(B(u)+B(v)));
  const neg=u=>R(mod(-A(u)),mod(-B(u)));
  const sq=new Set(Array.from({length:q},(_,j)=>mul(j,j)));
  const alpha=mod(9*Array.from({length:p},(_,j)=>j).find(j=>j*40%p===1));
  let total=8*q,n4=0,n2=0;
  for(let u=0;u<q;u++) {
    const t=mul(alpha,add(1,neg(mul(u,u)))), t2=mul(t,t);
    let points=1;
    for(let x=0;x<q;x++) {
      const rhs=mul(mul(x,add(x,1)),add(x,neg(t2)));
      points+=rhs===0?1:sq.has(rhs)?2:0;
    }
    if(t===0){++n4;if(points!==q)throw Error('I4 node');points+=3*q;}
    else if(add(t2,1)===0){++n2;if(points!==q)throw Error('I2 node');points+=q;}
    total+=points;
  }
  if(n4!==2||n2!==4)throw Error('fibres');
  return total;
}
for(const [p,n1,n2,tr,S2] of [[13,408,32088,-9,146],[17,600,89624,-13,322]]) {
  if(count(p,1)!==n1||count(p,2)!==n2)throw Error('count');
  if(n1-1-p*p-19*p!==tr||n2-1-p**4-20*p*p!==S2)throw Error('trace');
  if((tr-p)**2-2*p*p!==S2||(tr+p)**2-2*p*p===S2)throw Error('sign');
  console.log(p, n1,n2,tr,S2,2*p*p-S2);
}
