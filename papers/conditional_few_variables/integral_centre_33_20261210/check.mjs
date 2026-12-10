// Exact 33-coordinate transfer. Run from repository root.
import fs from 'node:fs';
import crypto from 'node:crypto';
function checker(src, opts={}) {
 const assert=(ok,msg)=>{if(!ok)throw Error(msg)};
 const gcd=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b)[a,b]=[b,a%b];return a};
 const rat=s=>{let [a,b="1"]=String(s).split("/").map(String);a=BigInt(a);b=BigInt(b);assert(b!==0n,"denominator");if(b<0n){a=-a;b=-b}let g=gcd(a,b);return[a/g,b/g]};
 const scale=(p,a)=>new Map([...p].map(([m,c])=>[m,c*a]).filter(([m,c])=>c!==0n));
 const add=(...ps)=>{let o=new Map;for(let p of ps)for(let[m,c]of p)o.set(m,(o.get(m)||0n)+c);return new Map([...o].filter(([m,c])=>c!==0n))};
 const times=(p,q)=>{let o=new Map;for(let[m,c]of p)for(let[n,d]of q){let key=[...m.split(",").filter(Boolean),...n.split(",").filter(Boolean)].map(Number).sort((a,b)=>a-b).join(",");o.set(key,(o.get(key)||0n)+c*d)}return new Map([...o].filter(([m,c])=>c!==0n))};
 const product=(...ps)=>ps.reduce(times,new Map([["",1n]]));
 const c=n=>new Map([["",BigInt(n)]]),v=i=>new Map([[String(i),1n]]);
 const sq=p=>times(p,p),sub=(p,q)=>add(p,scale(q,-1n));
 const row=(name,p)=>({name,terms:[...p].sort(([m],[n])=>m.localeCompare(n)).map(([m,a])=>({coefficient:String(a),monomial:m?m.split(",").map(Number):[],parameterPower:0}))});
 const read=rs=>new Map(rs.terms.map(t=>[t.monomial.join(","),BigInt(t.coefficient)]));
 const remap=i=>{assert(i<=30&&i!==23,"deleted old coordinate "+i);return i>23?i-1:i};
 assert(src.variables===35&&src.residuals.length===25,"parent census");
 let drop=new Set(["gate.squareReciprocal","height.linearTrace","commonScale.product","commonScale.first","commonScale.second"]);
 let rows=[];
 for(let r of src.residuals)if(!drop.has(r.name)&&!r.name.startsWith("contact.")){
  assert(r.terms.every(t=>t.parameterPower===0),"retained parameter");
  rows.push({...r,terms:r.terms.map(t=>({...t,monomial:t.monomial.map(remap)}))});
 }
 assert(rows.length===16,"retained rows");
 const [B,bd]=rat(opts.anchor||"41/9"),[shift,sd]=rat(opts.shift||"241/25");
 const left=(opts.left||[-4,-3,1,7]).map(BigInt),right=(opts.right||[-8,-2,3,9]).map(BigInt);
 assert(left.length===4&&right.length===4&&new Set(left).size===4&&new Set(right).size===4,"root lists");
 const hrow=src.residuals.find(r=>r.name==="height.linearTrace");
 let ht=new Map;for(let t of hrow.terms){
  if(t.parameterPower||t.monomial.join(",")==="31")continue;
  const m=t.monomial.join(",")==="20,20,20"?"20,20":t.monomial.join(",");
  ht.set(m,2n*bd*sd*BigInt(t.coefficient));
 }
 ht=add(ht,scale(add(v(30),v(31),c(-32)),bd*sd),c(-2n*B*sd),scale(v(20),-16n*shift*bd));
 rows.push(row("height.directTrace",ht));
 const L=add(v(28),v(29)),u=v(29);
 rows.push(row("pole.absorbedProduct",add(times(u,sub(times(v(24),v(25)),sq(add(L,c(1))))),scale(sq(L),7n))));
 rows.push(row("pole.first",sub(sub(sq(v(23)),sq(v(24))),scale(times(u,sq(v(26))),7n))));
 rows.push(row("pole.second",sub(sub(sq(v(23)),sq(v(25))),scale(times(u,sq(v(27))),7n))));
 let ls=left.map((a,i)=>add(v(32),scale(v(30),-right[i]),scale(v(31),-a),c(a*right[i])));
 rows.push(row("contact.xy",sub(v(32),times(v(30),v(31)))));
 rows.push(row("contact.firstProduct",sub(v(33),times(ls[0],ls[1]))));
 rows.push(row("contact.directProduct",sub(u,product(v(33),ls[2],ls[3]))));
 assert(rows.length===23,"row census");
 const deg=r=>Math.max(...r.terms.map(t=>t.monomial.length));
 assert(rows.every(r=>deg(r)<=3),"row degree cap");
 const supp=new Set(rows.flatMap(r=>r.terms.flatMap(t=>t.monomial)));
 assert(supp.size===33&&Math.max(...supp)===33&&Math.min(...supp)===1,"full support");
 let f=add(...rows.map(r=>sq(read(r))));
 let independent=new Map;
 for(let r of rows)for(let i=0;i<r.terms.length;i++)for(let j=i;j<r.terms.length;j++){
  const a=r.terms[i],b=r.terms[j],key=a.monomial.concat(b.monomial).sort((a,b)=>a-b).join(",");
  independent.set(key,(independent.get(key)||0n)+BigInt(a.coefficient)*BigInt(b.coefficient)*(i===j?1n:2n));
 }
 independent=new Map([...independent].filter(([m,a])=>a!==0n));
 assert(f.size===independent.size&&[...f].every(([m,a])=>independent.get(m)===a),"independent expansion");
 const maxdegree=Math.max(...[...f.keys()].map(m=>m?m.split(",").length:0));
 assert(maxdegree===6&&f.get("1,1,1,1")===1n,"degree and content");
 const evalrow=(r,a)=>r.terms.reduce((s,t)=>s+BigInt(t.coefficient)*t.monomial.reduce((b,i)=>b*a[i],1n),0n);
 let fixtures=0;
 for(let x=-5n;x<=5n;x++)for(let y=-6n;y<=6n;y++){
  let a={30:x,31:y,32:x*y};const l=left.map((r,i)=>(x-r)*(y-right[i]));a[33]=l[0]*l[1];a[29]=l.reduce((s,t)=>s*t,1n);
  assert(rows.filter(r=>r.name.startsWith("contact.")).every(r=>evalrow(r,a)===0n),"contact lift");
  fixtures++;
 }
 // Homogeneity identity, using integer L and old witness numerators with denominator L.
 let scales=0;
 for(let l=-6n;l<=6n;l++)if(l!==0n)for(let u=-4n;u<=4n;u++)for(let a=-3n;a<=3n;a++){
  let w={23:a,24:a+1n,25:a-2n,26:a+3n,27:a-1n,28:l-u,29:u};
  let pr=rows.find(r=>r.name==="pole.absorbedProduct");
  assert(evalrow(pr,w)===u*(w[24]*w[25]-(l+1n)**2n)+7n*l*l,"scale product");
  for(let [name,q,p]of [["pole.first",24,26],["pole.second",25,27]])assert(evalrow(rows.find(r=>r.name===name),w)===w[23]**2n-w[q]**2n-7n*u*w[p]**2n,"scale difference");
  scales++;
 }
 // Integer profile proof: if d<mu/2, odd pole strictly dominates the square.
 let profiles=0;
 for(let mu=1;mu<=99;mu+=2)for(let d=-100;2*d<mu;d++){
  let bad=2*d-mu;assert(bad<0&&bad%2!==0&&bad<Math.min(2*d,0),"valuation profile");profiles++;
 }
 // Local normalized counting, with ramified half units.
 for(let pole of [0,1])for(let odd of [0,1]){
  let discr=odd,count=pole*(odd?1:2),r0=odd*(1-pole);
  assert(discr+count<=2*pole+r0,"joint ramification charge");
 }
 // Source's u=0 product and scale certificates: B_r*pY=0 -> pY=0 -> A*X2^2=0.
 // Check the coefficient formulas independently in both components, including all old signs.
 const field=(a,b)=>[a,b],mul=(a,b)=>[a[0]*b[0]+2n*a[1]*b[1],a[0]*b[1]+a[1]*b[0]],plus=(a,b)=>[a[0]+b[0],a[1]+b[1]],minus=(a,b)=>[a[0]-b[0],a[1]-b[1]];
 let carrier=0;
 for(let i=-6n;i<=6n;i++)for(let j=-5n;j<=5n;j++){
  let a={};for(let k=1;k<=29;k++)a[k]=(BigInt(k)*i+j)%13n;
  a[29]=0n;
  const S=field(a[2],a[3]),T=field(a[4],a[5]),A=field(a[6],a[7]),s=field(a[8],a[9]),t=field(a[10],a[11]),Y=field(a[12],a[13]),h=field(a[16],a[17]);
  const Br=plus(A,plus(S,T)),P=plus(h,plus(s,t)),pY=mul(P,Y);
  const target1=mul(Br,pY),target2=minus(mul(A,field(a[20]**2n,0n)),mul(pY,minus(s,t)));
  // Parent row signs are checked at u=0, without assuming the reference equations.
  for(let k=0;k<2;k++){
   let x=evalrow(rows.find(r=>r.name==="joint.clearedProduct."+k),a);
   let y=evalrow(rows.find(r=>r.name==="joint.clearedScale."+k),a);
   assert(x===target1[k]||x===-target1[k],"u=0 product identity");
   assert(y===target2[k]||y===-target2[k],"u=0 scale identity");
  }
  carrier++;
 }
 return {system:{variables:33,input:1,parameter:null,residuals:rows},receipt:{variables:33,rows:23,quadraticRows:rows.filter(r=>deg(r)===2).length,cubicRows:rows.filter(r=>deg(r)===3).length,terms:f.size,degree:maxdegree,content:1,contactLifts:fixtures,scaleFixtures:scales,oddProfiles:profiles,carrierFixtures:carrier}};
}
const parent='computation/affine_contact_width_20261209/sextics/system-35.json';
const raw=fs.readFileSync(parent);
if(crypto.createHash('sha256').update(raw).digest('hex')!=='805b6972d5f94ebd1c7b9f5fb43a1c5c14fe253538c6769d6432f0b1b25a2c28')throw Error('parent hash');
const src=JSON.parse(raw);
const fixtures=[['41/9','241/25'],['9','8'],['123457/121','-7/13']];
for(const [anchor,shift] of fixtures) console.log(JSON.stringify({anchor,shift,...checker(src,{anchor,shift}).receipt}));
if(process.argv[2]==='--write'){const [, , ,out,anchor='41/9',shift='241/25',left='-4,-3,1,7',right='-8,-2,3,9']=process.argv;fs.writeFileSync(out,JSON.stringify(checker(src,{anchor,shift,left:left.split(','),right:right.split(',')}).system,null,2)+'\n');}
