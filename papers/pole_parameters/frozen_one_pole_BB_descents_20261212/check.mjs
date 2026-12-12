// Run with: node check.mjs
function assert(ok, description) { if (!ok) throw Error(description); }
function prime(p) {
  if (p < 2n) return false;
  for (let t = 2n; t*t <= p; t++) if (p%t === 0n) return false;
  return true;
}
function legendre(a,p) {
  a = (a%p+p)%p;
  if (a===0n) throw Error("nonunit in residue-symbol test");
  let s=1n, n=(p-1n)/2n;
  while(n) { if(n%2n) s=s*a%p; a=a*a%p; n/=2n; }
  if(s===1n) return 1;
  if(s===p-1n) return -1;
  throw Error("nonprime modulus");
}
function pass(N,d,b,p) {
  const n=N/p, A=d%p===0n, B=b%p===0n;
  // Legendre symbols of inverse units equal their own symbols.
  const tests=A
    ? (B ? [[-n,d/p],[-2n*n,b/p]] : [[n,d/p],[2n*n,(d/p)*b]])
    : (B ? [[-n,b/p],[n,d*(b/p)]] : [[d,1n],[b,1n]]);
  return tests.every(([u,v])=>legendre(u,p)*legendre(v,p)===1);
}
function certificate() {
  const eNum=624n, eDen=14641n, d=39n;
  assert(eNum===16n*d && eDen===121n**2n, "prepared scalar");
  assert(0n<eNum && eNum<eDen && d%8n===7n && eDen%2n===1n, "preparation");
  const rows=[
    {sign:-1n, primes:[3n,13n,107n,131n], filter:[3n,13n], last:107n,
     expected:[2n,26n,28034n,364442n]},
    {sign:1n, primes:[3n,5n,13n,43n,71n], filter:[3n,5n,13n], last:43n,
     expected:[26n,65n,86n,215n,71n,710n,39689n,396890n]}
  ];
  return rows.map(({sign,primes,filter,last,expected})=>{
    const N=primes.reduce((z,p)=>z*p,1n);
    assert(new Set(primes).size===primes.length && primes.every(prime), "squarefree factorization");
    assert(N===d*(eDen+sign*eNum), "twist identity");
    let bs=[1n,2n];
    for(const p of primes) bs.push(...bs.map(b=>b*p));
    const survivors=bs.filter(b=>filter.every(p=>pass(N,d,b,p)));
    assert(survivors.length===expected.length && expected.every(b=>survivors.includes(b)), "partial certificate");
    assert(survivors.every(b=>!pass(N,d,b,last)), "last prime eliminates every candidate");
    return {N:String(N), candidates:bs.length, survivors:survivors.map(String), last:String(last)};
  });
}
console.log(JSON.stringify(certificate(),null,2));

function casselsCertificate() {
  const num=448n, den=1681n;
  assert(num===7n*8n**2n && den===41n**2n && num<den && num%128n===64n, "prepared class seven");
  assert(den-num===9n*137n && den+num===2129n, "complementary classes");
  const rows=[
    {p:137n, u:12n, v:1n, T:1n, z:-12n, w:39n, residue:108n},
    {p:2129n,u:48n, v:5n, T:5n, z:842n, w:273n,residue:1508n}
  ];
  return rows.map(({p,u,v,T,z,w,residue})=>{
    assert(prime(p) && p%8n===1n && legendre(p,7n)===1, "Monsky symbols");
    assert(u*u-7n*v*v===p && u*u-p===7n*T*T, "tangent rational points");
    assert(z*z%p===7n && w*w%p===14n, "local covering point");
    let B=(w-z)*(-7n*T+u*z);
    assert((B%p+p)%p===residue, "second tangent residue");
    assert(legendre(u,p)===-1 && legendre(residue,p)===-1, "both negative pairing symbols");
    return {p:String(p), firstU:String(u), secondResidue:String(residue)};
  });
}
console.log(JSON.stringify(casselsCertificate(),null,2));
