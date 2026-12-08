// Exact independent checks; run node check.mjs. No packages.
(function check() {
  const assert = (x, msg="assertion") => { if (!x) throw Error(msg); };
  const abs = n=>n<0n?-n:n;
  function gcd(a,b){a=abs(a);b=abs(b);while(b){[a,b]=[b,a%b]}return a}
  function sf(n){assert(n!==0n);let s=n<0n?-1n:1n;n=abs(n);for(let p=2n;p*p<=n;p+=(p===2n?1n:2n)){let odd=false;while(n%p===0n){n/=p;odd=!odd}if(odd)s*=p}return s*n}
  function combine(a,b){let g=gcd(a,b);return a*b/(g*g)}
  function product(xs){return xs.reduce((a,b)=>a*b,1n)}
  const inputs=[];
  for(let b=1n;b<=13n;b++)for(let a=-21n;a<=21n;a++)if(gcd(a,b)===1n)inputs.push([a,b]);
  let pairs=0, windows=0, cubics=0, incidence=0, gap=0, twists=0;
  const B=2268945n*2n**20n;
  const factors=[[2401n,B],[2400n,B],[32n*2401n+343n,32n*B]];
  for(let i=0;i<3;i++)for(let j=i+1;j<3;j++){
    const [A,Bi]=factors[i], [C,Bj]=factors[j],L=Bi*Bj;
    assert(A*Bj!==C*Bi);
    for(const [a,b] of inputs){
      if(a===0n)continue;
      const U=L*a*a, den=b*b;
      const r1=A*den+Bi*a*a,r2=C*den+Bj*a*a;
      // cubic numerator over den^3; ratio to r1*r2/den^2 is (L*a/b)^2
      assert(U*(U+A*Bj*den)*(U+C*Bi*den)===L*L*a*a*r1*r2);
      pairs++;
    }
  }
  for(const m of [466,468,500,700]){
    for(const size of [3,4,6]){
      const weights=Array.from({length:m},(_,i)=>BigInt((i*i+17*i+11)%101));
      const visits=Array(m).fill(0);
      let min=null,total=0n;
      for(let i=0;i<m;i++){
        let s=0n;
        for(let j=0;j<size;j++){const h=(i+j)%m;visits[h]++;s+=weights[h]}
        min=min===null||s<min?s:min;total+=s;
      }
      assert(visits.every(v=>v===size));
      assert(total===BigInt(size)*weights.reduce((x,y)=>x+y,0n));
      assert(BigInt(m)*min<=total);incidence+=m;
    }
    for(const start of [0,1,7,m-3,m-2,m-1]){
      const roots=Array.from({length:4},(_,i)=>BigInt((start+i)%m));
      const r=roots[0],cs=roots.slice(1).map(h=>r-h),L=product(cs);
      assert(L!==0n && new Set(cs).size===3);
      for(const [a,b] of inputs){
        const ns=roots.map(h=>a-h*b);
        if(ns.some(n=>n===0n))continue;
        const delta=ns[0], U=L*b;
        const fnum=product(cs.map(c=>U+L/c*delta));
        assert(fnum===L*L*product(ns.slice(1)));
        // f(U/delta) / product(x-roots) = L^2*b^4/delta^4.
        assert(fnum*b**4n*delta**4n===delta**3n*product(ns)*L*L*b**4n);
        const d4=ns.map(sf).reduce(combine,1n);
        const d3=[...ns.slice(0,3),b].map(sf).reduce(combine,1n);
        const d3n=ns.slice(0,3).map(sf).reduce(combine,1n);
        assert(d3===combine(d3n,sf(b)));
        if(sf(b)===1n)assert(d3===d3n);
        assert(abs(d4)<=product(ns.map(n=>abs(sf(n)))));
        assert(abs(d3)<=abs(sf(b))*product(ns.slice(0,3).map(n=>abs(sf(n)))));
        windows++;cubics++;
      }
    }
  }
  // Independent cubic homogeneous squareclass/height bound on small fixed integral cubics.
  for(const roots of [[-2n,0n,3n],[-4n,1n,5n],[1n,2n,7n]]){
    const C=product(roots.map(r=>1n+abs(r)));
    for(const [a,b] of inputs){
      const ns=roots.map(r=>a-r*b);if(ns.some(n=>n===0n))continue;
      const n=b*product(ns),H=abs(a)>b?abs(a):b;
      const d=sf(n);
      assert(n%d===0n && n/d>0n);
      // Verify reconstructed square with integer Newton iteration.
      let q=n/d,t=q;while(t>0n){const u=(t+q/t)/2n;if(u>=t)break;t=u}
      assert(t*t===q && abs(d)<=C*H**4n);
      assert(d===[b,...ns].map(sf).reduce(combine,1n));
      for(const D of [-7n,-1n,1n,5n,13n]){
        assert(product(roots.map(r=>D*a-D*r*b))===D**3n*product(ns));
        twists++;
      }
      gap++;
    }
  }
  // Exact fractions, no floating-point comparison.
  function equal(a,b,c,d){assert(a*d===b*c)}
  for(const k of [32n,1024n,1048576n]){
    const den=15n*(k+1n);
    equal(112n,den,56n*2n,5n*(k+1n)*3n);
    assert(112n*5n*(k+1n)<56n*den);
  }
  equal(112n,15n*33n,112n,495n);
  equal(112n,15n*1025n,112n,15375n);
  equal(112n,15n*1048577n,112n,15728655n);
  equal(21n*932n*4n,8n*2n,4893n,1n);
  equal(21n*932n*3n,8n*2n,14679n,4n);
  const out={pairs,windows,cubics,incidence,gap,twists,total:pairs+windows+cubics+incidence+gap+twists};
  console.log(JSON.stringify(out));return out;
})();
