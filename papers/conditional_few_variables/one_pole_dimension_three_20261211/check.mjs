import fs from 'node:fs';
import crypto from 'node:crypto';
function checker(src,anchor=[9,1],shift=[0,1],left=[-7,-3,1,6],right=[-6,-1,3,7]){
const ok=(b,m)=>{if(!b)throw Error(m)};
const mon=(m,n)=>new Map([[m.sort((a,b)=>a-b).join(","),BigInt(n)]]);
const c=n=>mon([],n),v=i=>mon([i],1),add=(...ps)=>{const a=new Map;for(const p of ps)for(const[k,z]of p)a.set(k,(a.get(k)||0n)+z);return new Map([...a].filter(([k,z])=>z!==0n))},sc=(p,n)=>add(new Map([...p].map(([k,z])=>[k,z*BigInt(n)]))),sub=(p,q)=>add(p,sc(q,-1)),mul=(p,q)=>{let a=new Map;for(const[k,z]of p)for(const[l,w]of q){const m=[...k.split(",").filter(Boolean).map(Number),...l.split(",").filter(Boolean).map(Number)].sort((a,b)=>a-b).join(",");a.set(m,(a.get(m)||0n)+z*w)}return add(a)},sq=p=>mul(p,p);
const f=(i,j)=>[v(i),v(j)],fc=(a,b=0)=>[c(a),c(b)],fa=(p,q)=>[add(p[0],q[0]),add(p[1],q[1])],fs=(p,q)=>[sub(p[0],q[0]),sub(p[1],q[1])],fm=(p,q)=>[add(mul(p[0],q[0]),sc(mul(p[1],q[1]),2)),add(mul(p[0],q[1]),mul(p[1],q[0]))],fb=p=>[p[0],sc(p[1],-1)],fsc=(p,n)=>p.map(q=>sc(q,n));
const rows=[];const emit=(name,p)=>rows.push({name,terms:[...p].sort(([a],[b])=>a.localeCompare(b)).map(([k,z])=>({parameterPower:0,monomial:k?k.split(",").map(Number):[],coefficient:String(z)}))});const ef=(name,p)=>p.forEach((q,i)=>emit(name+"."+i,q));
const source=(name,remap=false)=>{const row=src.residuals.find(x=>x.name===name);ok(row,"missing "+name);ok(row.terms.every(t=>t.parameterPower===0),"parameter");emit(name,add(...row.terms.map(t=>mon(t.monomial.map(i=>remap&&i===39?38:i),t.coefficient))))};
for(const name of ["reference.product","reference.inverse","joint.firstProduct","joint.secondProduct","joint.secant","joint.scale"])for(let i=0;i<2;i++)source(name+"."+i);
source("height.betaSquare");
const S=f(2,3),T=f(4,5),A=f(6,7),s=f(8,9),t=f(10,11),Y=f(12,13),Z=f(14,15),L=f(20,21),P=f(22,23),Q=f(24,25),W=f(27,28),u=v(38),uf=[u,c(0)],D=fc(11,-6),E=fs(fc(-4,2),fa(A,T)),C=fs(s,S),I=fb(fs(t,T));
ef("receiver.P",fs(fm(uf,P),fm(C,C)));
ef("receiver.Q",fs(fm(uf,Q),fm(I,I)));
ef("receiver.L",fs(fm(D,fs(L,fm(P,P))),fm(E,Y)));
ef("receiver.W",fs(fsc(fs(fs(fs(fm(uf,W),fm(uf,uf)),fm(uf,L)),fm(Q,Q)),49),fsc(fm(D,fb(fm(E,Z))),3)));
source("sharedD",true);
emit("scaledGate",sub(mul(sub(v(29),u),add(u,v(37))),u));
for(const name of ["projective.P","projective.Z","projective.L","projective.UV","projective.ratio"])source(name);
const x=v(39),y=v(40),xy=v(41),p1=v(42),p2=v(43);
left=left.map(BigInt);right=right.map(BigInt);ok(left.length===4&&right.length===4&&new Set(left).size===4&&new Set(right).size===4,"distinct roots");
const pairs=left.map((a,i)=>add(xy,sc(x,-right[i]),sc(y,-a),c(a*right[i])));
emit("contact.xy",sub(xy,mul(x,y)));
emit("contact.pair1",sub(p1,mul(pairs[0],pairs[1])));
emit("contact.pair2",sub(p2,mul(pairs[2],pairs[3])));
emit("contact.product",sub(u,mul(p1,p2)));
const [an,ad]=anchor.map(BigInt),[sn,sd]=shift.map(BigInt);ok(ad>0n&&sd>0n,"denominators");const den=ad*sd;
const hp=fm(f(16,17),fa(f(16,17),fa(s,t)))[0];
emit("height.fourthPower",sub(v(44),sq(v(26))));
emit("height.linearTrace",add(sc(add(x,y,c(-32)),den),c(-2n*an*sd),sc(sq(v(44)),-16n*den),sc(v(26),-16n*(6n*sd+sn)*ad),sc(hp,-32n*den)));
const poly=row=>add(...row.terms.map(t=>mon([...t.monomial],t.coefficient)));
ok(rows.length===34,"row count");
ok(rows.every(r=>r.terms.every(t=>t.monomial.length<=2)),"quadratic");
const f1=add(...rows.map(r=>sq(poly(r))));
const f2=add(...rows.map(r=>{const a=r.terms;let out=[];for(let i=0;i<a.length;i++)for(let j=i;j<a.length;j++)out.push(mon([...a[i].monomial,...a[j].monomial],BigInt(a[i].coefficient)*BigInt(a[j].coefficient)*BigInt(i===j?1:2)));return add(...out)}));
ok(f1.size===f2.size&&[...f1].every(([k,z])=>f2.get(k)===z),"independent square expansion");
ok(f1.get("1,1,1,1")===1n,"primitive");
const vars=new Set([...f1.keys()].flatMap(k=>k.split(",").filter(Boolean).map(Number)));ok(vars.size===44&&Math.max(...vars)===44,"support");
let cases=0,passes=0;for(let mu=1;mu<=31;mu+=2)for(let d=0;d<=8;d++)for(let e=0;e<=8;e++)for(const a of [-1,1])for(const b of [-1,1]){const r=2*(a*d+b*e);const es=d!==e?[-Math.max(d,e)]:Array.from({length:25+d},(_,i)=>i-d);for(const q of es)for(const [k,l]of [[3,1],[4,2]]){if(r%4!==0)ok(4*q<=-Math.abs(r)-2,"elliptic inequality");ok(4*q-k*mu!==r-l*mu,"no same-pair tie");if(4*q-k*mu>-mu/2&&r-l*mu>-mu/2){ok(d===e&&d>0&&a===1&&b===1,"formal pair");passes++}cases++}}
let scaleCases=0;for(let m=1;m<=31;m+=2)for(let j=-31;j<=31;j++){if(2*j<m){ok(m-j>m/2,"scaled gate bound");scaleCases++}}
ok((11n*11n-2n*6n*6n)%3n!==0n&&[0,1,2].every(j=>(j*j-2)%3!==0),"guard prime unramified inert and D unit");
let poleScalings=0;for(let u0=-4n;u0<=4n;u0++){if(u0===0n)continue;for(let t0=-3n;t0<=3n;t0++)for(let p0=-2n;p0<=2n;p0++)for(let q0=-2n;q0<=2n;q0++){const P0=2n,Q0=3n,U0=p0,V0=q0;const T=u0*t0;ok(u0*((u0*p0)**2n-7n*u0*P0)===u0**3n*p0**2n-7n*u0**2n*P0,"scaled first pole row");ok(u0*((u0*q0)**2n-7n*u0*Q0)===u0**3n*q0**2n-7n*u0**2n*Q0,"scaled second pole row");ok(u0*((u0*U0)*(u0*V0)-T*T+7n*u0)===u0**3n*(U0*V0-t0*t0)+7n*u0**2n,"scaled product");poleScalings++}}
return {system:{variables:44,input:1,parameter:null,regime:"Alpoge",status:"dimension-three eighth-power conditional theorem; numerical coefficients illustrative",residuals:rows},stats:{variables:vars.size,quadrics:rows.length,degree:Math.max(...[...f1.keys()].map(k=>k?k.split(",").length:0)),monomials:f1.size,primitive:true,pairProfiles:cases,passingPairProfiles:passes,scaledGateProfiles:scaleCases,poleScalings}};
}
const raw=fs.readFileSync(new URL('../square_ratio_contacts_20261209/source-system-47.json',import.meta.url));
if(crypto.createHash('sha256').update(raw).digest('hex')!=='1e4f38193e2bdd1801b2c6413a3088ebf735d37caf499000b0d4920df7e70586')throw Error('parent hash');
const src=JSON.parse(raw); const results=[[[9,1],[0,1]],[[257,1],[0,1]],[[65537,1],[0,1]]].map(([a,s])=>checker(src,a,s));
console.log(JSON.stringify(results.map(x=>x.stats),null,2));
if(process.argv.includes('--write-fixture'))fs.writeFileSync(new URL('example-system-44.json',import.meta.url),JSON.stringify(results[0].system,null,2)+'\n');

// A parameter file contains anchor and shift (numerator, denominator), and
// left and right root lists. Use decimal strings for arbitrary-size integers.
// This evaluates a chosen coefficient tuple; it does not certify the choice.
const pos=process.argv.indexOf('--parameters');
if(pos>=0){const input=JSON.parse(fs.readFileSync(process.argv[pos+1],'utf8'));const out=checker(src,input.anchor,input.shift,input.left,input.right);fs.writeFileSync(process.argv[pos+2],JSON.stringify(out.system,null,2)+'\n');}

function budgets(){
 const ok=(b,m)=>{if(!b)throw Error(m)};
 // Heights: H/1000 for discarded denominator primes, comparison
 // R0/2 <= 3U/4 + H/2000 + logarithmic label term.
 ok(3n*51n*1000n<4n*10000n*25n,"denominator discard");
 ok(6n*2000n-7n*13n*500n/100n>0n,"sanity");
 // Exact margin 6/25 - (7/4)(13/100) - 1/2000 = 3/250.
 ok(480n-455n-1n===24n,"strict margin");
 let toric=0,profiles=0,rational=0,positive=0,joint=0;
 for(let a=0;a<=12;a++)for(let b=0;b<=12;b++)for(let w=0;w<=12;w++)for(let n=1;n<=16;n++){
  if(a+b+w===0)continue;
  const discrepancy=w>0?a+b:Math.max(0,a+b-1);
  ok(discrepancy>=Math.min(a+b,n*w),"toroidal gcd");
  toric++;
 }
 // Genus-zero fixed-image profiles after preselection. The only
 // potentially failing profile has (qx,b)=(1,2) and a<=3.
 for(let a=2;a<=40;a++)for(let b=2;b<=40;b++)for(let qx=1;qx<=a;qx++){
  if(a-qx>2*b-2||a+b<=5&&qx!==a)continue;
  ok(a+b<=4*(qx+b-2),"rational curve ratio");rational++;
 }
 // Positive-genus moving profiles: e-q bounded by the sum of
 // individual pole surpluses. Use the worst possible q=max(qx,qy).
 for(let g=1;g<=12;g++)for(let a=1;a<=30;a++)for(let b=1;b<=30;b++)for(let qx=1;qx<=a;qx++)for(let qy=1;qy<=b;qy++){
  const k=2*g-2;if(a-qx>k||b-qy>k+2*a)continue;
  const q=Math.max(qx,qy),e=q+(a-qx)+(b-qy);
  ok(e<=4*(q+k),"positive genus curve ratio");positive++;
 }
 // Normalized charge in half-log-p units. For M pole + trace pole,
 // N >= pole order e_i implies N*v(w)>=v_p(M)>=1 even on a
 // ramified quadratic lift. Both count and discriminant are paid.
 for(let n=1;n<=32;n++)for(let e=1;e<=n;e++)for(let d=1;d<=12;d++)for(let ram=1;ram<=2;ram++){
  ok(n*d>=e,"higher order local height");const count=2/ram,disc=ram===2?1:0;ok(count+disc<=2,"joint normalized cost");profiles++;
 }
 for(const pole of [false,true])for(const ram of [false,true])for(const xden of [false,true]){
  const count=pole?(ram?1:2):0,disc=ram?1:0,retained=!pole&&ram?1:0;
  const charge=pole&&!xden?2:0,inputCharge=pole&&xden?2:0;
  ok(disc+count-charge<=retained+inputCharge,"global prime accounting");joint++;
 }
 return{toric,rational,positive,localChargeProfiles:profiles,jointProfiles:joint,margin:"3/250"};
}
console.log(JSON.stringify(budgets()));
