// Exact integer sparse-row compiler. Parameter index 0 is a coefficient, not a counted variable.
function compile(mode, nc=2, quotient=false, product=true, oldCode=false, torsion=false) {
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
  function pair(n){
    const s=f(n+"s"),t=f(n+"t"),F=f(n+"F"),G=f(n+"G"),d=f(n+"d"),eta=f(n+"eta"),pi=ka(eta,s,t);
    eq(d,km(pi,F));eq(d,km(eta,G));eq(km(D,ka(F,G)),ks(km(ks(s,t),eta),kq(t)));eq(1,ks(km(d,ks(s,t)),km(D,km(F,G))));
    return {s,t,F,G,d,eta,xe:km(eta,pi)};
  }
  function refs(h,u,W){
    for(const [j,z,den] of [[0,h.F,h.den],[1,kb(h.G),kb(h.den)]]){
      const J=f("Jref"+j);eq(km(J,ka(den,z)),z);W.push(J);
    }
  }
  function recs(p,i,u,W){
    for(const [j,z] of [[0,p.F],[1,kb(p.G)]]){
      const J=f("Jrec"+i+"_"+j);eq(km(J,ka(u,z)),z);W.push(J);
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
  function normChart(i, old=false, onlyDomain=false){
    const n="a"+i+"_", X=f(n+"x",!quotient&&!old), b=v(n+"b",quotient), bp=v(n+(torsion?"binv":"bp"),quotient&&!torsion);
    const Y1=v(n+"y1",true), Y0=onlyDomain||old?v(n+"y0",old&&!quotient):null;
    r(add(norm(X),sq(b)));if(torsion)r(sub(mul(b,bp),1));else r(add(norm(ks(X,a)),sq(bp)));
    return {X,b,bp,Y1,Y0,Y:[Y0||zero,Y1]};
  }
  function dom(i){
    const P=normChart(i,false,true);
    const X2=f("a"+i+"_x2");eq(X2,kq(P.X));eq(ks(km(P.X,X2),km(D,P.X)),kq(P.Y));
    return {...P,X2};
  }
  function isog(P,i,withSquare=false){
    const X=f("isoX"+i),Y=f("isoY"+i);
    eq(km(P.X,X),ks(P.X2,D));eq(km(P.X2,Y),km(ka(P.X2,D),P.Y));
    const X2=withSquare?f("isoX2_"+i):null;if(withSquare)eq(X2,kq(X));return {X,Y,X2};
  }
  if(mode==="domain"){
    dom(0);
  }else if(mode==="equality"){
    const P=dom(0);
    if(torsion){const Q=dom(1),A=isog(P,0),B=isog(Q,1);eq(A.X,B.X);eq(A.Y,B.Y)}
    else if(quotient){const b=v("b_other",true),bp=v("bp_other",true),y=v("y_other",true);r(sub(sq(b),sq(P.b)));r(sub(sq(bp),sq(P.bp)));r(sub(y,P.Y1))}
    else{const x=f("x_other",true),y=v("y_other",true);eq(x,P.X);r(sub(y,P.Y1))}
  }else if(mode==="add"){
    let A=dom(0),B=dom(1),C=dom(2);let Dc=D, xr=XR,yr=YR;
    if(torsion){A=isog(A,0,true);B=isog(B,1,true);C=isog(C,2,true);Dc=km(-4,D);xr=[sc(24),sc(-16)];yr=[sc(-160),sc(116)];}
    const flag=v("finite"), X=f("sum_x"),Y=f("sum_y");
    r(mul(flag,sub(flag,1)));
    const Q=f("chordPoly");
    eq(Q,ks(ka(A.X2,km(A.X,B.X),B.X2),Dc));
    function sum(P,Q,H,name){
      const l=f(name+"l");
      eq(km(l,ks(Q.X,P.X)),km(flag,ks(Q.Y,P.Y)));
      eq(km(l,ka(P.Y,Q.Y)),km(flag,H));
      eq(X,ks(kq(l),km(flag,ka(P.X,Q.X))));
      eq(Y,ks(km(l,ks(P.X,X)),km(flag,P.Y)));
      eq(km(sub(1,flag),ks(P.X,Q.X)),0);eq(km(sub(1,flag),ka(P.Y,Q.Y)),0);
      eq(km(sub(1,flag),l),0);
    }
    sum(A,B,Q,"left");
    const R={X:xr,Y:yr,X2:kq(xr)};
    sum(C,R,ks(ka(C.X2,km(C.X,xr),R.X2),Dc),"right");
  }else if(mode==="general"){
    const A=Array.from({length:3},(_,i)=>normChart(i,oldCode,false));
    const u=v("u"),h=reference(u),pts=[];
    for(let i=0;i<3;i++){
      const p=pair("p"+i),P=A[i];eq(P.X,p.xe);
      const Y=kn(ka(km(ka(p.eta,p.t),P.X),km(D,p.d)));
      if(oldCode)eq(P.Y,Y);else r(sub(P.Y1,Y[1]));
      pts.push(p);
    }
    const [U,V]=ka(...A.map(P=>ka(P.X,a)),20), lam=v("lambda"), eg=v("eg"),eg2=v("eg2");
    const ts=[lam,add(lam,U,param)];
    if(nc===3){const V2=v("V2");r(sub(V2,sq(V)));ts.push(add(lam,U,param,10,V2))}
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
      let alt=null;
      if(torsion){
        const J0=f("Jrec"+i+"_0"),J1=f("Jrec"+i+"_1");
        eq(km(J0,ka(u,p.F)),p.F);
        alt=f("alt"+i);eq(alt,kb(ka(kq(p.t),km(2,km(D,p.G)))));
        eq(km(J1,ka(c,alt)),c);W.push(J0,J1);
      }else recs(p,i,u,W);
      const l=f("L"+i),E=f("E"+i),B=f("B"+i),J=f("J"+i);
      eq(km(l,p.s),h.S);
      if(torsion)eq(E,ks(km(l,alt),km(kb(h.T),kb(p.t))));else eq(E,ks(km(l,kb(p.t)),kb(h.T)));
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
  }else if(mode==="abc"){
    const X=[v("X1",true),v("X2",true),v("X3",true)],Y=[v("Y1"),v("Y2")];
    r(sub(X[2],product?mul(X[0],X[1]):add(X[0],X[1])));for(let i=0;i<2;i++)r(sub(Y[i],add(sq(X[i]),1)));
    const u=v("u"),c=v("c"),h=reference(u),pts=[pair("p0"),pair("p1")];
    const T=v("T");r(sub(T,add(20,mul(2,ka(...pts.map(p=>ka(p.xe,a)))[0]))));
    const YY=Y.map((y,i)=>{const b=v("Ysq"+i);r(sub(b,sq(y)));return b});
    const L=v("L"),L2=v("L2"),T2=v("T2"),M=v("M");
    r(sub(L,add(...YY.map(sq))));r(sub(L2,sq(L)));r(sub(T2,sq(T)));r(sub(M,add(param,mul(2,add(sq(L2),sq(T2))))));
    const z=v("z"),rx=v("rx"),ry=v("ry"),sx=v("sx"),sy=v("sy"),F=v("contactF"),Hy=v("Hy");
    const xx=sub(add(M,16),z), yy=add(M,16,z);
    r(sub(mul(c,u),1));r(sub(rx,sq(xx)));r(sub(ry,sq(yy)));r(sub(sx,sq(rx)));r(sub(sy,sq(ry)));
    const Q=(rr,ss)=>add(sq(ss),mul(-130,mul(rr,ss)),mul(5073,ss),mul(-55120,rr),50176);
    r(sub(mul(u,F),Q(rx,sx)));r(sub(mul(Hy,sy),Q(ry,sy)));r(sub(sub(mul(F,Hy),sq(Hy)),mul(3,mul(u,F))));
    const W=[];refs(h,u,W);
    for(let i=0;i<2;i++){const p=pts[i];recs(p,i,u,W);
      for(const [j,expr] of [[0,ks(km(Y[i],p.s),h.S)],[1,ks(km(Y[i],kb(p.t)),kb(h.T))]]){
        const E=f("C"+i+"_"+j),A=f("A"+i+"_"+j),J=f("J"+i+"_"+j);
        eq(E,expr);eq(A,kq(E));eq(km(J,ka(u,A)),A);W.push(J);
      }
    }
    const N=v("N"),alpha=v("alpha"),theta=v("theta"),theta2=v("theta2");
    r(sub(N,norm(ka(...W))));r(sub(alpha,add(u,sq(N))));r(sub(mul(add(1,alpha),theta),mul(c,alpha)));
    native("pole_",c,theta,theta2);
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
  return {mode,nc,quotient,product,oldCode,torsion,width,free:free.length,rows:rows.length,degree:maxDegree,parameterDegree:maxPD,coordinateMonomialProfiles:groups.size,parameterSeparatedTerms:total.size,coefficientHeightFactor:String(heightFactor),fixtureParameter:String(fixture),fixtureHeight:String(fixtureHeight),fixtureSupport,variableNames:names,freeVariables:free,residuals:exportRows};
}
function run(){
 const out=[];
 for(const n of [2,3]){
  for(const q of [false,true])out.push(compile("general",n,q,true,false));
  out.push(compile("general",n,false,true,true));
  out.push(compile("general",n,false,true,false,true));
 }
 for(const mode of ["domain","equality","add"])out.push(compile(mode,2,false,true,false,true));
 return out;
}
const data=run();
const meta=data.map(({residuals,variableNames,freeVariables,...x})=>x);
console.log(JSON.stringify(meta,null,2));
if(process.argv.includes("--write")){
 const fs=await import("node:fs");fs.writeFileSync(new URL("quadrics.json",import.meta.url),JSON.stringify(data,null,2)+"\n");
}
