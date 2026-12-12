// node isogeny_local_matrix.mjs [z u]
// Inputs are rational fractions. Default: c=16/241, q=11, u=cq²-7, z=7c.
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
function row(z,D,e,p) {
  const zd=ord(z,p), dd=ord(D,p);
  const a=local(z,p), d=local(D,p), md=local(neg(D),p);
  const line=c=>[...new Set([0,c])];
  const unit=[0,2], all=[0,1,2,3], trivial=[0];
  if(odd(dd)) {
    assert(dd>0 && a===0,"odd D depth requires locally square z");
    return [line(d),line(md)];
  }
  if(odd(zd)) {
    assert(ord(e,p)>0 && d===0,"odd z depth requires positive e depth");
    return mod(p,4n)===1n?[line(a),line(a)]:[trivial,all];
  }
  if(zd!==0) return a^d ? [line(a^d),unit] : [trivial,all];
  if(ord(add(z,one),p)>0) return d ? [line(d),unit] : [trivial,all];
  if(ord(add(z,neg(one)),p)>0) return md ? [unit,line(md)] : [all,trivial];
  return [unit,unit];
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
function conditions(gen, cond) {
  const out=[];
  for (const [p,allowed,size] of cond) {
    const cols=gen.map(x=>p===0n?(x<0n?1:0):local(rat(x),p));
    for(let h=1;h<size;h++)if(allowed.every(a=>dot(h,a)===0)){
      out.push(cols.reduce((sum,c,i)=>sum | (BigInt(dot(c,h))<<BigInt(i)),0n));
    }
  }
  return out;
}
function compute(z,u) {
  const e=div(z,mul(u,u)),D=add(one,neg(e));
  assert(e[0]>0n && D[0]>0n && add(z,neg(one))[0]!==0n);
  assert(ord(z,2n)>=4 && ord(e,2n)>=3 && local(e,2n)===2);
  const S=support([z,D,add(z,one),add(z,neg(one))]);
  const gen=[-1n,...S], A=[[0n,[0],2],[2n,[0],8]], B=[[0n,[0,1],2],[2n,[0,1,2,3,4,5,6,7],8]];
  for(const p of S.filter(x=>x!==2n)){
    const ep=ord(e,p); assert(!(ep<0 && odd(ep)),"negative odd e pole");
    const [a,b]=row(z,D,e,p); A.push([p,a,4]);B.push([p,b,4]);
  }
  function basis(C){
    const rows=conditions(gen,C);
    return kernel(rows,gen.length).map(x=>gen.reduce((r,g,i)=>r*((x>>BigInt(i))&1n?g:1n),1n));
  }
  const a=basis(A), b=basis(B);
  function passes(x,C){return C.every(([p,allowed])=>allowed.includes(p===0n?(x[0]<0n?1:0):local(x,p)));}
  assert(passes(D,A),"the desired class fails a local row");
  assert(passes(neg(D),B)&&passes(neg(mul(D,z)),B),"visible companion classes fail a local row");
  assert(a.every(x=>passes(rat(x),A)) && b.every(x=>passes(rat(x),B)));
  return {z:z.join("/"),u:u.join("/"),e:e.join("/"),D:D.join("/"),support:S.map(String),
    image_E_Selmer_basis:a.map(String),image_Eprime_Selmer_basis:b.map(String)};
}
function exactSample() {
  let profiles=0,points=0,classes=0;
  for(const p of [3n,5n,7n,11n,13n,17n]) {
    const zlist=[rat(p),rat(1n,p),rat(p*p),rat(1n,p*p),rat(1n+p),rat(-1n+p),
                 rat(2n),rat(3n),rat(4n),rat(1n+p*p),rat(-1n+p*p)];
    for(const z of zlist) for(const u of [one,rat(p),rat(1n,p),rat(2n),rat(2n,p),rat(p+1n)]) {
      if(abs(z[0])===z[1])continue;
      const e=div(z,mul(u,u)),D=add(one,neg(e));if(!D[0])continue;
      if(ord(e,p)<0&&odd(ord(e,p)))continue;
      const B=div(mul(rat(4n),z),add(one,neg(z))),beta=mul(B,B),gamma=add(mul(rat(4n),z),beta);
      const dz=mul(D,z), db=mul(D,beta),dg=mul(D,gamma);
      const coeff=mul(dz,dz), coeffPrime=mul(db,dg);
      const [a,b]=row(z,D,e,p);
      const seenA=new Set([0,local(coeff,p)]),seenB=new Set([0,local(coeffPrime,p)]);
      const xs=[];
      for(let v=-7;v<=7;v++) {
        const pv=v<0?rat(1n,p**BigInt(-v)):rat(p**BigInt(v));
        for(let w=1n;w<=2n*p;w++)if(w%p)xs.push(mul(pv,rat(w)));
        for(const center of [dz,neg(dz),neg(db),neg(dg)]) {
          xs.push(center);
          for(const j of [1n,2n,-1n,-2n])xs.push(add(center,mul(pv,rat(j))));
        }
      }
      for(const x of xs)if(x[0]){
        const diff=add(x,neg(dz));
        const l=mul(x,add(mul(diff,diff),neg(mul(db,x))));
        const r=mul(x,mul(add(x,db),add(x,dg)));
        if(!l[0]||!local(l,p)){const k=local(x,p);assert(a.includes(k));seenA.add(k);points++;}
        if(!r[0]||!local(r,p)){const k=local(x,p);assert(b.includes(k));seenB.add(k);points++;}
      }
      assert([...seenA].every(k=>a.includes(k))&&[...seenB].every(k=>b.includes(k)));
      profiles++;classes+=(seenA.size===a.length)+(seenB.size===b.length);
    }
  }
  return {odd_local_profiles:profiles,local_point_checks:points,images_all_classes_attained:classes,total_images:2*profiles};
}
if(process.argv[2]==="--check-rows"){
  console.log(JSON.stringify(exactSample(),null,2));
}else{
  const z=read(process.argv[2]??"112/241"),u=read(process.argv[3]??"249/241");
  console.log(JSON.stringify(compute(z,u),null,2));
}
