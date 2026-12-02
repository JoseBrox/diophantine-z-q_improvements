// Exact integer sparse-row compiler. Parameter index 0 is a coefficient, not a counted variable.
function compile(mode, nc=2, quotient=false, product=true) {
  // Monomial keys are sorted variable indices; index 0 is the coefficient parameter.
  const names=["parameter"], rows=[], free=[];
  const one=new Map([["",1n]]), zero=new Map();
  const sc=n=>n===0||n===0n?zero:new Map([["",BigInt(n)]]);
  const as=x=>x instanceof Map?x:sc(x);
  function add(...xs){const r=new Map();for(let x of xs)for(const [k,v] of as(x)){let w=(r.get(k)||0n)+v;if(w)r.set(k,w);else r.delete(k)}return r}
  const neg=x=>new Map([...as(x)].map(([k,v])=>[k,-v]));
  const sub=(x,y)=>add(x,neg(y));
  function mul(x,y){const r=new Map();for(const [k,v] of as(x))for(const [l,w] of as(y)){const m=[...k.split(",").filter(Boolean),...l.split(",").filter(Boolean)].map(Number).sort((a,b)=>a-b).join(",");const z=(r.get(m)||0n)+v*w;if(z)r.set(m,z);else r.delete(m)}return r}
  const sq=x=>mul(x,x);
  const v=(name,isFree=false)=>{if(names.includes(name))throw Error("duplicate "+name);names.push(name);const i=names.length-1;if(isFree)free.push(name);return new Map([[String(i),1n]])};
  const param=new Map([["0",1n]]);
  const f=(name,isFree=false)=>[v(name+"0",isFree),v(name+"1",isFree)];
  const K=x=>Array.isArray(x)?x:[as(x),zero];
  const ka=(...xs)=>[add(...xs.map(x=>K(x)[0])),add(...xs.map(x=>K(x)[1]))];
  const kn=x=>K(x).map(neg);
  const ks=(x,y)=>ka(x,kn(y));
  const km=(x,y)=>{const [a,b]=K(x),[c,d]=K(y);return [add(mul(a,c),mul(2,mul(b,d))),add(mul(a,d),mul(b,c))]};
  const kq=x=>km(x,x);
  const kb=x=>[K(x)[0],neg(K(x)[1])];
  const norm=x=>sub(sq(K(x)[0]),mul(2,sq(K(x)[1])));
  const r=(x)=>{if(!x.size)throw Error("zero row");rows.push(x)};
  const eq=(x,y=0)=>{for(const z of ks(x,y))if(z.size)r(z)};
  const a=[sc(3),sc(-1)], D=kq(a), XR=[sc(1),sc(1)], YR=[zero,sc(2)], c0=[sc(4),sc(-2)], delta=[sc(-23),sc(17)];
  function reference(u){
    const U=f("hU"), W=f("hW"), V=f("hV");
    eq(km(XR,km(U,W)),1);eq(km(V,ks(ks(V,km(XR,ka(U,W))),km(2,c0))),delta);
    const S=ks(ks(V,c0),km(XR,U)), T=ka(ks(km(XR,W),V),c0);
    const UV=f("hUV");eq(UV,km(u,V));
    return {S,T,den:UV,F:U,G:W};
  }
  function refs(h,u,W){
    for(const [j,z,den] of [[0,h.F,h.den],[1,kb(h.G),kb(h.den)]]){
      const J=f("Jref"+j);eq(km(J,ka(den,z)),z);W.push(J);
    }
  }
  function native(n,q,theta,theta2){
    r(sub(theta2,sq(theta)));
    const e=v(n+"e"),V=v(n+"V"),W=v(n+"W"),p=v(n+"p"),t=v(n+"t"),P=v(n+"P"),Q=v(n+"Q");
    r(sub(mul(q,P),sq(p)));r(sub(mul(q,Q),sq(t)));
    r(sub(add(sq(e),mul(7,P)),sq(q)));
    r(sub(mul(V,W),mul(e,sub(q,mul(7,theta2)))));
    r(sub(sub(sq(V),sq(W)),mul(7,Q)));
  }
  function labelChart(i){
    const n="a"+i+"_", alpha=f(n+"alpha",quotient), beta=f(n+"beta");
    const slope=[v(n+"s0",!quotient),v(n+"s1",true)];
    const X=km(XR,kq(alpha)), deltaX=km(delta,kq(beta));
    eq(km(alpha,beta),1);eq(kq(slope),ks(X,deltaX));
    return {alpha,beta,X,slope,delta:deltaX};
  }
  function dom(i){
    const A=labelChart(i),X=f("abs"+i),Y=f("ord"+i);
    eq(X,A.X);eq(Y,km(A.slope,X));return {X,Y};
  }
  if(mode==="domain"){
    labelChart(0);
  }else if(mode==="equality"){
    const A=labelChart(0);
    if(quotient){const other=f("otherAlpha",true),s1=v("otherS1",true);eq(kq(other),kq(A.alpha));r(sub(s1,A.slope[1]));}
    else{const other=f("otherSlope",true);eq(other,A.slope);}
  }else if(mode==="add"){
    const A=dom(0),B=dom(1),C=dom(2);
    const flag=v("finite"), X=f("sum_x"),Y=f("sum_y");r(mul(flag,sub(flag,1)));
    const Q=f("chordPoly");eq(Q,ks(ka(kq(A.X),km(A.X,B.X),kq(B.X)),D));
    function sum(P,Q,H,name,fixed=false){
      const l=f(name+"l");
      eq(km(l,ks(Q.X,P.X)),km(flag,ks(Q.Y,P.Y)));
      eq(km(l,ka(P.Y,Q.Y)),fixed?ks(H,km(sub(1,flag),ks(km(3,kq(XR)),D))):km(flag,H));
      eq(X,ks(kq(l),km(flag,ka(P.X,Q.X))));
      eq(Y,ks(km(l,ks(P.X,X)),km(flag,P.Y)));
      eq(km(sub(1,flag),ks(P.X,Q.X)),0);eq(km(sub(1,flag),ka(P.Y,Q.Y)),0);eq(km(sub(1,flag),l),0);
    }
    sum(A,B,Q,"left");
    const R={X:XR,Y:YR};sum(C,R,ks(ka(kq(C.X),km(C.X,XR),kq(XR)),D),"right",true);
  }else if(mode==="general"){
    const A=Array.from({length:3},(_,i)=>labelChart(i));
    const u=v("u"),h=reference(u),pts=[];
    for(let i=0;i<3;i++){
      const P=A[i],n="p"+i, U=f(n+"U"),W=f(n+"W"),V=f(n+"V"),C=f(n+"C");
      eq(km(U,W),P.X);eq(km(V,ks(ks(V,ka(U,W)),km(2,P.slope))),P.delta);
      pts.push({U,W,V,C,s:ks(ks(V,P.slope),U),t:ka(ks(W,V),P.slope)});
    }
    const [U,V]=ka(...A.map(P=>ka(P.X,a)),20), lam=v("lambda"), eg=v("eg"),eg2=v("eg2");
    const t1=v("contact1");r(sub(t1,add(lam,U,param)));
    const ts=[lam,t1];
    if(nc===3){const t2=v("contact2");r(sub(t2,add(mul(2,t1),neg(lam),10,V)));ts.push(t2)}
    const qs=[];
    for(let j=0;j<nc;j++){
      const rr=v("r"+j),ss=v("s"+j),q=v("q"+j),w=v("w"+j),e=v("e"+j);
      r(sub(rr,sq(mul(32,ts[j]))));r(sub(ss,sq(rr)));r(sub(mul(q,w),1));
      r(sub(sub(e,mul(sub(add(rr,-15125),w),ss)),mul(77366218,rr)));
      r(add(mul(ss,e),mul(-151547683050,ss),mul(98933750608581,rr),sc(-20236648618580625n)));
      qs.push(q);
    }
    const c=add(...qs);r(sub(mul(u,c),1));
    const W=[], L=[];refs(h,u,W);
    for(let i=0;i<3;i++){
      const p=pts[i];
      eq(km(p.C,p.V),c);
      const J0=f("Jrec"+i+"_0"),J1=f("Jrec"+i+"_1");
      eq(km(J0,ka(p.C,p.W)),p.C);eq(km(J1,kb(ka(p.C,p.U))),kb(p.C));W.push(J0,J1);
      const l=f("L"+i),E=f("E"+i),B=f("B"+i),J=f("J"+i);
      eq(km(l,p.s),h.S);eq(E,ks(km(l,kb(p.t)),kb(h.T)));
      eq(B,kq(E));eq(km(J,ka(u,B)),B);W.push(J);L.push(l);
    }
    const Z=f("Z"),BZ=f("BZ"),JZ=f("JZ");
    eq(km(u,Z),product?ks(km(ks(L[0],1),ks(L[1],1)),km(2,ks(L[2],1))):ks(ka(L[0],L[1]),ka(L[2],1)));
    eq(BZ,kq(Z));eq(km(JZ,ka(u,BZ)),BZ);W.push(JZ);
    r(sub(mul(u,eg),norm(ka(...W))));r(sub(eg2,sq(eg)));
    for(let j=0;j<nc;j++){
      const q=qs[j],theta=v("theta"+j),theta2=v("theta2_"+j);
      r(sub(sub(mul(add(1,q),theta),mul(q,add(1,eg2))),sq(sub(c,q))));
      native("pole"+j+"_",q,theta,theta2);
    }
  }else throw Error("mode");
  const width=names.length-1, support=new Set(), deg=k=>k.split(",").filter(x=>x&&x!=="0").length;
  for(const row of rows)for(const k of row.keys()){if(deg(k)>2)throw Error("not quadratic "+mode+" "+k);for(const j of k.split(",").filter(x=>x&&x!=="0"))support.add(Number(j))}
  if(support.size!==width)throw Error("support "+support.size+"/"+width);
  const total=add(...rows.map(sq));const groups=new Map();let maxDegree=0,maxPD=0;
  for(const [k,val] of total){let ids=k.split(",").filter(Boolean),pd=ids.filter(x=>x==="0").length,key=ids.filter(x=>x!=="0").join(",");maxPD=Math.max(maxPD,pd);maxDegree=Math.max(maxDegree,deg(k));if(!groups.has(key))groups.set(key,new Map());groups.get(key).set(pd,val)}
  if(maxDegree!==4)throw Error("degree "+maxDegree);
  const abs=x=>x<0n?-x:x;
  let heightFactor=0n,fixtureHeight=0n,fixtureSupport=0;
  const fixture=mode==="abc"?1n:2n;
  for(const co of groups.values()){
    const bound=[...co.values()].reduce((s,x)=>s+abs(x),0n),h=[...co].reduce((s,[e,x])=>s+x*fixture**BigInt(e),0n);
    if(bound>heightFactor)heightFactor=bound;if(abs(h)>fixtureHeight)fixtureHeight=abs(h);if(h)fixtureSupport++;
  }
  const exportRows=rows.map(p=>[...p].map(([k,c])=>({monomial:k.split(",").filter(Boolean).map(Number),coefficient:String(c)})));
  return {mode,nc,quotient,product,width,free:free.length,rows:rows.length,degree:maxDegree,parameterDegree:maxPD,coordinateMonomialProfiles:groups.size,parameterSeparatedTerms:total.size,coefficientHeightFactor:String(heightFactor),fixtureParameter:String(fixture),fixtureHeight:String(fixtureHeight),fixtureSupport,variableNames:names,freeVariables:free,residuals:exportRows};
}
function run(){
 const out=[];
 for(const q of [false,true]){
 for(const mode of ["domain","equality","add"])out.push(compile(mode,2,q));
 for(const n of [2,3])out.push(compile("general",n,q,true));
 }
 return out;
}
const data=run();
const meta=data.map(({residuals,variableNames,freeVariables,...x})=>x);
console.log(JSON.stringify(meta,null,2));
if(process.argv.includes("--write")){
 const fs=await import("node:fs");fs.writeFileSync(new URL("quadrics.json",import.meta.url),JSON.stringify(data,null,2)+"\n");
}
