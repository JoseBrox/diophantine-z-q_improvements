// node full_companion_selmer.mjs [z u]
// Inputs are rational fractions. Default: c=16/1193, q=1, u=cq²−7, z=7c.
import assert from "node:assert/strict";
const abs=n=>n<0n?-n:n;
function gcd(a,b){ a=abs(a); b=abs(b); while(b) [a,b]=[b,a%b]; return a; }
function rat(n,d=1n) {
  assert(d!==0n); if(d<0n){n=-n;d=-d;} const g=gcd(n,d); return [n/g,d/g];
}
function read(s){const a=s.split("/").map(BigInt);return rat(a[0],a[1]??1n);}
const neg=x=>[-x[0],x[1]], add=(x,y)=>rat(x[0]*y[1]+y[0]*x[1],x[1]*y[1]);
const mul=(x,y)=>rat(x[0]*y[0],x[1]*y[1]), div=(x,y)=>rat(x[0]*y[1],x[1]*y[0]);
const one=rat(1n), mod=(x,p)=>(x%p+p)%p;
function trim(x,p){
  let [n,d]=x,v=0;assert(n!==0n);
  while(n%p===0n){n/=p;v++;}
  while(d%p===0n){d/=p;v--;}
  return [v,n,d];
}
const ord=(x,p)=>trim(x,p)[0], odd=v=>((v%2)+2)%2;
function pow(a,n,p){let b=1n;a=mod(a,p);while(n){if(n&1n)b=b*a%p;a=a*a%p;n>>=1n;}return b;}
function local(x,p){
  const [v,n,d]=trim(x,p);
  if(p===2n){const t=mod(n*d,8n);return odd(v) ^ (t===1n?0:t===7n?2:t===5n?4:6);}
  return odd(v) ^ (pow(n*d,(p-1n)/2n,p)===1n?0:2);
}
function support(arr) {
  const s=new Set([2n]);
  for(const x of arr) for(let n of x.map(abs)){
    assert(n!==0n);
    for(let p=2n;p*p<=n;p+=(p===2n?1n:2n)){
      if(n%p!==0n) continue;
      s.add(p); while(n%p===0n)n/=p;
    }
    if(n>1n)s.add(n);
  }
  return [...s].sort((a,b)=>a<b?-1:a>b?1:0);
}
function dot(a,b){let t=a&b,c=0;while(t){t&=t-1;c^=1;}return c;}
function kernel(input,n) {
  const rows=[...input], pivots=[];let r=0;
  for(let col=0;col<n;col++){
    const bit=1n<<BigInt(col), k=rows.findIndex((a,i)=>i>=r&&(a&bit)!==0n);
    if(k<0)continue; [rows[r],rows[k]]=[rows[k],rows[r]];
    for(let j=0;j<rows.length;j++)if(j!==r&&(rows[j]&bit)!==0n)rows[j]^=rows[r];
    pivots.push(col);r++;
  }
  const out=[];
  for(let col=0;col<n;col++)if(!pivots.includes(col)){
    let a=1n<<BigInt(col);
    for(let i=0;i<r;i++)if(rows[i]&a)a^=1n<<BigInt(pivots[i]);
    assert(input.every(row=>dotBig(row,a)===0));
    out.push(a);
  }
  return out;
}
function dotBig(a,b){let t=a&b,c=0;while(t){t&=t-1n;c^=1;}return c;}
function ppower(p,k){return k>=0?rat(p**BigInt(k)):rat(1n,p**BigInt(-k));}
function allPairs(A,B,p){
  const gap=add(B,neg(A));
  const maskBits=p===2n?3:2, want=p===2n?8:4;
  const pack=(a,b)=>a|(b<<maskBits);
  const localPair=(a,b)=>pack(local(a,p),local(b,p));
  const group=new Set([0]);
  function insert(a){for(const b of [...group])group.add(a^b);}
  insert(localPair(mul(A,B),A));
  insert(localPair(neg(A),neg(mul(A,gap))));
  insert(localPair(neg(B),neg(gap)));
  if(group.size===want) return [...group].sort((a,b)=>a-b);
  const k=2*Math.ceil(Math.max(0,-ord(A,p),-ord(B,p))/2);
  const scale=ppower(p,k);
  A=mul(A,scale);B=mul(B,scale); // square scale, squareclasses unchanged
  const roots=[rat(0n),neg(A),neg(B)];
  const L=Math.max(ord(A,p),ord(B,p),ord(add(B,neg(A)),p))+(p===2n?2:0);
  const modulus=p===2n?8n:p;
  for(let limit=8n;;limit*=2n) {
  scan: for(let n=-2;n<=L+2;n++) {
    const pn=ppower(p,n);
    for(const root of roots){
      for(let t=(limit===8n?1n:limit/2n);t<modulus&&t<limit;t++){
        if(t%p===0n) continue;
        const x=add(root,mul(pn,rat(t))), xa=add(x,A),xb=add(x,B);
        if(!(x[0]&&xa[0]&&xb[0]))continue;
        if(local(mul(x,mul(xa,xb)),p)!==0)continue;
        insert(localPair(x,xa));
        if(group.size===want)break scan;
        assert(group.size<want);
      }
    }
  }
  if(group.size===want || limit>=modulus)break;
  }
  assert(group.size===want,"local search did not exhaust image at "+p);
  return [...group].sort((a,b)=>a-b);
}

function preparedTable(z,D,p) {
  function generated(k,...rows){
    const G=new Set([0]);
    for(const [a,b] of rows)for(const x of [...G])G.add(x^(a|(b<<k)));
    return [...G].sort((a,b)=>a-b);
  }
  if(p===2n)return generated(3,[2,0],[1,1],[4,4]);
  const a=local(z,p), d=local(D,p), md=local(neg(D),p), m=local(rat(-1n),p);
  const unit=generated(2,[2,0],[0,2]);
  if(odd(ord(D,p)))return generated(2,[0,d],[md,m]);
  if(odd(ord(z,p)))return generated(2,[a,0],[m,m^a]);
  if(ord(z,p)!==0)return (a^d)?unit:generated(2,[1,1],[2,2]);
  if(ord(add(z,one),p)>0)return d?unit:generated(2,[1,0],[2,0]);
  if(ord(add(z,neg(one)),p)>0)return md?unit:generated(2,[0,1],[0,2]);
  return unit;
}


function hilbert(a,b,p){
  if(p===0n)return a&b;
  if(p===2n){
    const units=[1,7,5,3], r=units[a>>1], t=units[b>>1];
    return (((r-1)/2)*((t-1)/2)+(a&1)*((t*t-1)/8)+(b&1)*((r*r-1)/8))&1;
  }
  return (((a&1)*(b&1)*Number((p-1n)/2n%2n)) + ((a>>1)*(b&1)) + ((a&1)*(b>>1)))&1;
}
function projectedPairing(gen,records,totalDimension){
  function coord(x,p){return p===0n?(x<0n?1:0):local(rat(x),p);}
  const rows=[];
  for(const [p,allowed,k] of records){
    const mask=(1<<k)-1, first=new Set(allowed.map(w=>w&mask));
    for(let i=1;i<=mask;i++)if([...first].every(a=>dot(i,a)===0)){
      rows.push(gen.reduce((r,g,j)=>r|(BigInt(dot(i,coord(g,p)))<<BigInt(j)),0n));
    }
  }
  const firstBasis=kernel(rows,gen.length).map(x=>gen.reduce((r,g,j)=>r*((x>>BigInt(j))&1n?g:1n),1n));
  const M=firstBasis.map(a=>firstBasis.map(b=>records.reduce((r,[p,allowed,k])=>{
    const loc=coord(a,p),mask=(1<<k)-1;
    const match=allowed.find(y=>(y&mask)===loc);
    assert(match!==undefined,"match");
    return r^hilbert(coord(b,p),match>>k,p);
  },0)));
  assert(M.every((row,i)=>row[i]===0&&row.every((a,j)=>a===M[j][i])),"alternating "+JSON.stringify(M));
  const r=kernel(M.map(a=>a.reduce((r,v,j)=>r|(BigInt(v)<<BigInt(j)),0n)),M.length);
  const reduced=a=>gen.reduce((r,g)=>r*(g===-1n?(a<0n?-1n:1n):odd(ord(rat(a),g))?g:1n),1n);
  const radical=r.map(x=>reduced(firstBasis.reduce((a,g,j)=>a*((x>>BigInt(j))&1n?g:1n),1n)));
  assert(totalDimension>=radical.length,"dimension");
  return {isogeny_dimension:firstBasis.length,liftable_dimension:radical.length,
    pairing_rank:firstBasis.length-radical.length,isogeny_basis:firstBasis.map(String),
    basis_pairing:M,liftable_basis:radical.map(String)};
}

function full(z,u){
  const e=div(z,mul(u,u)),D=add(one,neg(e));
  assert(e[0]>0n && D[0]>0n && add(z,neg(one))[0]!==0n);
  const b=div(mul(rat(4n),z),add(one,neg(z)));
  const A=mul(D,mul(b,b)), B=add(A,mul(rat(4n),mul(D,z)));
  const S=support([A,B,add(B,neg(A))]);
  const gen=[-1n,...S], n=gen.length;
  const records=[[0n,[0,3],1],...S.map(p=>[p,allPairs(A,B,p),p===2n?3:2])];
  const prepared=ord(z,2n)>=4&&ord(e,2n)>=3&&local(e,2n)===2 &&
    S.every(p=>p===2n||ord(e,p)>=0||!odd(ord(e,p)));
  if(prepared)for(const [p,allowed] of records)if(p!==0n){
    assert(JSON.stringify(allowed)===JSON.stringify(preparedTable(z,D,p)),
      "direct local table disagrees with certified sampling at "+p);
  }
  const rows=[];
  for(const [p,allowed,k] of records){
    const c=gen.map(g=>p===0n?(g<0n?1:0):local(rat(g),p));
    const cols=[...c,...c.map(x=>x<<k)];
    for(let i=1;i<1<<(2*k);i++) if(allowed.every(a=>dot(i,a)===0)){
      rows.push(cols.reduce((r,n,j)=>r|(BigInt(dot(i,n))<<BigInt(j)),0n));
    }
  }
  const v=kernel(rows,2*n), bit=(a,i)=>a&(1n<<BigInt(i));
  const spaces=v.map(a=>[0,n].map(s=>gen.reduce((r,g,j)=>r*(bit(a,s+j)?g:1n),1n)));
  for(const pair of spaces)for(const [p,allowed,k] of records){
    const c=pair.map(g=>p===0n?(g<0n?1:0):local(rat(g),p));
    assert(allowed.includes(c[0]|(c[1]<<k)));
  }
  const pairing=projectedPairing(gen,records,v.length);
  const projected=new Set([1n]);
  function squarefree(a){return gen.reduce((r,g)=>r*(g===-1n?(a<0n?-1n:1n):odd(ord(rat(a),g))?g:1n),1n);}
  for(const [a] of spaces)for(const d of [...projected])projected.add(squarefree(a*d));
  assert(projected.size===2**pairing.liftable_dimension &&
    pairing.liftable_basis.every(a=>projected.has(squarefree(BigInt(a)))),
    "projection "+JSON.stringify({pairing,projected:[...projected].map(String)}));
  return {pairing,z:z.join("/"),u:u.join("/"),A:A.join("/"),B:B.join("/"),
    local:records.map(([p,r])=>[String(p),r]),prepared_table_checked:prepared,columns:2*n,rank:2*n-v.length,
    full_Selmer_basis:spaces.map(a=>a.map(String))};
}
function checkGrid(){
  let tested=0,totalLocal=0,unprepared=0;
  for(let p=113n;p<=1800n;p+=8n){
    if(!support([rat(p)]).includes(p))continue;
    for(let q=3n;q<=15n;q+=2n){
      const z=rat(112n,p),u=rat(16n*q*q-7n*p,p);
      if(!u[0])continue;
      const e=div(z,mul(u,u));
      if(ord(e,p)<0||e[0]>=e[1])continue;
      const b=full(z,u);
      if(!b.prepared_table_checked){unprepared++;continue;}
      tested++;totalLocal+=b.local.length;
    }
  }
  return {tested,totalLocal,unprepared};
}
if(process.argv[2]==="--check-grid"){
  console.log(JSON.stringify(checkGrid(),null,2));
}else{
  const z=read(process.argv[2]??"112/1193"),u=read(process.argv[3]??"-8335/1193");
  console.log(JSON.stringify(full(z,u),null,2));
}
