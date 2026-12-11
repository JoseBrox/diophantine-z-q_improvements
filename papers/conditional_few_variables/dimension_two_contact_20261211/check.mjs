// This compiler retains the carrier/receiver/pole rows of the 43-coordinate proof.
import fs from 'node:fs';
import crypto from 'node:crypto';
function checker(src,{B=9,lambda=121,bias=2,q=11,nonsquare=2,kappa=143,aux=41,guardL=34}={}){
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

// New indices: X4,U,U2,k,F1,F2,J,inv,C,guardY,guardZ,guardW.
const [x4,U,U2,k,F1,F2,J,inv,G,gY,gZ,gW]=Array.from({length:12},(_,i)=>v(i+39));
B=BigInt(B);lambda=BigInt(lambda);bias=BigInt(bias);q=BigInt(q);nonsquare=BigInt(nonsquare);kappa=BigInt(kappa);aux=BigInt(aux);guardL=BigInt(guardL);
const hp=fm(f(16,17),fa(f(16,17),fa(s,t)))[0];
emit("source.X4",sub(x4,sq(v(26))));
emit("source.centre",sub(U,add(c(bias+lambda*B),sc(add(sq(x4),sc(v(26),6),sc(hp,2)),8n*lambda))));
emit("contact.U2",sub(U2,sq(U)));
const ks=Array.from({length:5},(_,i)=>{const a=BigInt(i+1);return add(k,sc(U2,-a),c(-a*a));});
emit("contact.firstPair",sub(F1,mul(ks[0],ks[1])));
emit("contact.secondPair",sub(F2,mul(ks[2],ks[3])));
emit("contact.partial",sub(J,mul(F1,F2)));
emit("contact.value",sub(u,mul(J,ks[4])));
emit("guard.inverse",sub(mul(inv,k),c(1)));
emit("guard.compression",add(sc(G,q*q),sc(sq(sub(U,c(bias))),-1),sc(sq(inv),nonsquare)));
emit("guard.integrality",add(sc(sq(gY),kappa*kappa),sc(sq(gZ),kappa*aux),sc(sq(gW),-kappa*kappa*aux),sc(sq(G),-kappa*guardL),c(-1)));
const poly=row=>add(...row.terms.map(t=>mon([...t.monomial],t.coefficient)));
ok(rows.length===38,"row count");
ok(rows.every(r=>r.terms.every(t=>t.monomial.length<=2)),"quadratic");
const f1=add(...rows.map(r=>sq(poly(r))));
const f2=add(...rows.map(r=>{const a=r.terms;let out=[];for(let i=0;i<a.length;i++)for(let j=i;j<a.length;j++)out.push(mon([...a[i].monomial,...a[j].monomial],BigInt(a[i].coefficient)*BigInt(a[j].coefficient)*BigInt(i===j?1:2)));return add(...out)}));
ok(f1.size===f2.size&&[...f1].every(([k,z])=>f2.get(k)===z),"independent square expansion");
ok(f1.get("1,1,1,1")===1n,"primitive");
const vars=new Set([...f1.keys()].flatMap(k=>k.split(",").filter(Boolean).map(Number)));
ok(vars.size===50&&Math.max(...vars)===50,"support");
let pairs=0;for(let i=1;i<=5;i++)for(let j=i+1;j<=5;j++){
 const u2=-i-j, at=i*u2+i*i;ok(u2<0&&at===-i*j&&at===j*u2+j*j,"pair intersection");
 for(let w=1;w<=5;w++)if(w!==i&&w!==j)ok(at!==w*u2+w*w,"no triple branch intersection");
 pairs++;
}
return {system:{variables:50,input:1,parameter:null,regime:"dimension-two Vojta plus retained arithmetic; fixtures illustrative",residuals:rows},
stats:{variables:vars.size,quadrics:rows.length,degree:Math.max(...[...f1.keys()].map(k=>k?k.split(",").length:0)),monomials:f1.size,primitive:true,pairs}};
}

const raw=fs.readFileSync(new URL('../square_ratio_contacts_20261209/source-system-47.json',import.meta.url));
if(crypto.createHash('sha256').update(raw).digest('hex')!=='1e4f38193e2bdd1801b2c6413a3088ebf735d37caf499000b0d4920df7e70586')throw Error('parent hash');
const src=JSON.parse(raw);
const results=[{}, {B:'17',lambda:'1331',bias:'4'}, {B:'25',lambda:'121',bias:'5'}].map(t=>checker(src,t));
console.log(JSON.stringify(results.map(x=>x.stats),null,2));
const pos=process.argv.indexOf('--parameters');
if(pos>=0){const input=JSON.parse(fs.readFileSync(process.argv[pos+1],'utf8'));const out=checker(src,input);fs.writeFileSync(process.argv[pos+2],JSON.stringify(out.system,null,2)+'\n');}
