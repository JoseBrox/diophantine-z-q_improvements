// Genus-two counts for the specialization F=10.
function count(p,k) {
  const size=p**k,mod=v=>(v%p+p)%p;
  const sq0=new Set(Array.from({length:p},(_,x)=>x*x%p));
  const n=Array.from({length:p},(_,x)=>x).find(x=>!sq0.has(x));
  const enc=(a,b)=>mod(a)+p*mod(b),a=x=>x%p,b=x=>Math.floor(x/p);
  const mul=(x,y)=>enc(a(x)*a(y)+n*b(x)*b(y),a(x)*b(y)+b(x)*a(y));
  const sq=new Set(Array.from({length:size},(_,x)=>mul(x,x)));
  const roots=[-1,0,1,7,9,10];
  if(new Set(roots.map(mod)).size!==6)throw Error('inseparable specialization');
  let points=sq.has(mod(-1))?2:0;
  for(let x=0;x<size;x++){
    let f=mod(-1);
    for(const r of roots)f=mul(f,enc(a(x)-r,b(x)));
    points+=f===0?1:sq.has(f)?2:0;
  }
  return points;
}
for(const [p,expected] of [[13,[14,182,176,176]],[17,[14,286,224,368]]]) {
  const n1=count(p,1),n2=count(p,2),m1=2*(p+1)-n1;
  const got=[n1,n2,(n1*n1+n2)/2-p,(m1*m1+n2)/2-p];
  if(got.some((v,i)=>v!==expected[i])) throw Error('count');
  console.log(p,...got);
}
