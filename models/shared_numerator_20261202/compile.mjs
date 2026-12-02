// Deterministic two-operand derivative-pencil compiler; parent rows are copied exactly.
function compile(parent,product=true){
 const names=["parameter"],free=[],rows=[],zero=new Map(),one=new Map([["",1n]]);
 const sc=x=>BigInt(x)===0n?zero:new Map([["",BigInt(x)]]);
 const as=x=>x instanceof Map?x:sc(x);
 function add(...xs){const r=new Map();for(const x of xs)for(const [k,v] of as(x)){const w=(r.get(k)||0n)+v;if(w)r.set(k,w);else r.delete(k)}return r}
 const neg=x=>new Map([...as(x)].map(([k,v])=>[k,-v])),sub=(x,y)=>add(x,neg(y));
 function mul(x,y){const r=new Map();for(const [k,v] of as(x))for(const [l,w] of as(y)){
 const m=[...k.split(",").filter(Boolean),...l.split(",").filter(Boolean)].map(Number).sort((a,b)=>a-b).join(",");
 const z=(r.get(m)||0n)+v*w;if(z)r.set(m,z);else r.delete(m)}return r}
 const sq=x=>mul(x,x),vars=new Map([["parameter",new Map([["0",1n]])]]);
 function v(n,isFree=false){if(vars.has(n))return vars.get(n);names.push(n);const p=new Map([[String(names.length-1),1n]]);vars.set(n,p);if(isFree)free.push(n);return p}
 const r=(x,name)=>{if(!x.size)throw Error("zero row "+name);rows.push({name,poly:x})};
 const eq=(x,y,name)=>r(sub(x,y),name);
 const [X1,X2,X3]=["X1","X2","X3"].map(n=>v(n,true)),Y1=v("Y1"),Y2=v("Y2");
 eq(X3,product?mul(X1,X2):add(X1,X2),"operation");eq(Y1,add(sq(X1),1),"positive_input1");eq(Y2,add(sq(X2),1),"positive_input2");
 const selected=parent.residuals.filter(a=>/^new\.(unit$|fH2\.|ref\.|U\.|C0\.|chord|curve|slot|primary|nested|dsq|trace_h|common_harmonic|point\.[01]\.|fail[01]\.|bs$|pole\.|alpha$|tau$|combined\.(W2|Z)$|c2$)/.test(a.name));
 
 if(selected.length!==62)throw Error("unexpected copied rows "+selected.length);
 for(const a of selected){
  let p=zero;
  for(const t of a.terms){
   if(t.parameterPower||t.parameter)throw Error("unexpected parent parameter");
   let m=sc(t.coefficient);for(const i of t.monomial){const n=parent.variable_names[i-1];if(!n.startsWith("n_"))throw Error("unexpected outer variable "+n);m=mul(m,v(n))}
   p=add(p,m)
  }r(p,a.name)
 }
 const c=v("n_c"),u=v("n_u"),mu=v("n_mean"),rr=v("r0"),r1=sub(mul(2,c),rr),F=v("n_comb_F"),W=v("n_comb_W"),T=v("n_trace_h_unit2");
 eq(mul(mul(2,c),mu),add(mul(rr,Y1),mul(r1,Y2)),"mean");
 eq(F,add(mul(rr,v("n_fail0_0")),mul(r1,v("n_fail1_0"))),"weighted_failure");
 eq(mul(c,W),add(mul(rr,sub(Y1,mu)),sq(F),sq(T)),"two_group_moment");
 const x0=v("n_xU_0"),d0=v("n_chord_d_0"),ds0=v("n_dsq_0"),ds1=v("n_dsq_1");
 const tr=v("trace"),traceExpr=add(32,mul(4,x0),mul(-4,mul(d0,mu)),
 ...[0,1].flatMap(i=>[mul(2,mul(ds0,v("n_err_"+i+"_0"))),mul(4,mul(ds1,v("n_err_"+i+"_1"))) ]));
 // trace = 20 + Tr(x(A1)+x(A2)+2a); Tr(2a)=12.
 eq(tr,traceExpr,"positive_trace");
 const y1=v("Y1sq"),y2=v("Y2sq"),L=v("heightL"),L2=v("heightL2"),T2=v("trace2"),M=v("heightM"),M2=v("heightM2"),M4=v("heightM4"),a=v("center"),z=v("slope");
 eq(y1,sq(Y1),"Y1_square");eq(y2,sq(Y2),"Y2_square");eq(L,add(sq(y1),sq(y2)),"height_L");
 eq(L2,sq(L),"height_L2");eq(T2,sq(tr),"height_T2");eq(M,add(vars.get("parameter"),mul(2,add(sq(L2),sq(T2)))),"height_M");
 eq(M2,sq(M),"height_M2");eq(M4,sq(M2),"height_M4");eq(a,add(sq(M4),784),"center");
 const P=(xs)=>{let p=[1n];for(const k of xs){const q=Array(p.length+1).fill(0n);for(let i=0;i<p.length;i++){q[i]-=p[i]*BigInt(k*k);q[i+1]+=p[i]}p=q}return p};
 const P0=P([2,16,21,25]),P1=P([5,14,23,24]);if(P0.slice(1).some((x,i)=>x!==P1[i+1]))throw Error("derivative mismatch");
 const shift=P1[0]-P0[0];if(!shift)throw Error("identical polynomials");
 function pencil(t,label){
  const r0=v(label+"_r"),s=v(label+"_s"),A=v(label+"_A"),K=v(label+"_K"),d=v(label+"_derivative");
  eq(r0,sq(t),label+".r");eq(s,sq(r0),label+".s");
  eq(A,add(sq(s),mul(P0[3],mul(r0,s)),mul(P0[2],s),mul(P0[1],r0),P0[0]),label+".A");
  eq(K,add(mul(4,mul(r0,s)),mul(3n*P0[3],s),mul(2n*P0[2],r0),P0[1]),label+".K");
  eq(d,mul(2,mul(t,K)),label+".derivative");return [A,d]
 }
 const [Ax,Dx]=pencil(sub(a,z),"left"),[Ay,Dy]=pencil(add(a,z),"right"),Axy=v("Axy");
 eq(Axy,mul(Ax,Ay),"pencil.product");
 for(const [i,s,weight] of [[0,0n,rr],[1,shift,r1]]){
  const poly=add(Axy,mul(s,add(Ax,Ay)),s*s);
  const deriv=add(mul(Dx,add(Ay,s)),mul(Dy,add(Ax,s)));
  r(add(mul(16,mul(weight,poly)),deriv),"pencil.derivative."+i)
 }
 const deg=k=>k.split(",").filter(x=>x&&x!=="0").length;
 const support=new Set(),total=add(...rows.map(x=>sq(x.poly))),profiles=new Map();
 for(const a of rows)for(const k of a.poly.keys()){if(deg(k)>2)throw Error("not quadratic "+a.name);for(const j of k.split(",").filter(x=>x&&x!=="0"))support.add(Number(j))}
 if(support.size!==names.length-1)throw Error("missing support");
 let degree=0,pdegree=0,height=0n,fixtureHeight=0n,fixtureSupport=0;
 for(const [k,c] of total){const ids=k.split(",").filter(Boolean),p=ids.filter(x=>x==="0").length,m=ids.filter(x=>x!=="0").join(",");
 degree=Math.max(degree,deg(k));pdegree=Math.max(pdegree,p);if(!profiles.has(m))profiles.set(m,new Map());profiles.get(m).set(p,c)}
 if(degree!==4)throw Error("not quartic");
 const abs=x=>x<0n?-x:x;
 for(const a of profiles.values()){let h=[...a.values()].reduce((s,x)=>s+abs(x),0n),t=[...a.values()].reduce((s,x)=>s+x,0n);if(h>height)height=h;if(abs(t)>fixtureHeight)fixtureHeight=abs(t);if(t)fixtureSupport++}
 return {product,width:names.length-1,rows:rows.length,copiedRows:selected.length,free:free.length,degree,parameterDegree:pdegree,coordinateMonomialProfiles:profiles.size,parameterSeparatedTerms:total.size,coefficientHeightFactor:String(height),fixtureParameter:"1",fixtureHeight:String(fixtureHeight),fixtureSupport,variableNames:names,freeVariables:free,residuals:rows.map(a=>({name:a.name,terms:[...a.poly].map(([k,c])=>({monomial:k.split(",").filter(Boolean).map(Number),coefficient:String(c)}))}))}
}

const fs=await import("node:fs");const crypto=await import("node:crypto");
const raw=fs.readFileSync(new URL("../../undecidability/affine_elimination_v155/abc_quadrics.json",import.meta.url));
const sha=crypto.createHash("sha1").update("blob "+raw.length+"\0").update(raw).digest("hex");
if(sha!=="a573be1b1fe0c5fd457ba4ea6acfbc359af7be08")throw Error("wrong parent blob "+sha);
const parent=JSON.parse(raw);const data=[compile(parent,false),compile(parent,true)];
console.log(JSON.stringify(data.map(({residuals,variableNames,freeVariables,...x})=>x),null,2));
if(process.argv.includes("--write"))fs.writeFileSync(new URL("quadrics.json",import.meta.url),JSON.stringify(data,null,2)+"\n");
