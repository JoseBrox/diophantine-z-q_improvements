// This compiler retains the carrier/receiver/pole rows of the 43-coordinate proof.
import fs from 'node:fs';
import crypto from 'node:crypto';
function checker(src,{B=9,lambdaA=2,lambdaB=1,lambdaDen=10,q=11,v0=3,kappa=143,aux=41,guardL=34}={}){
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

// New indices: X4,M,L,K,Q0,P0,guardY,guardZ,guardW.
const [x4,M,L0,K,Q0,P0,gY,gZ,gW]=Array.from({length:9},(_,i)=>v(i+39));
B=BigInt(B);lambdaA=BigInt(lambdaA);lambdaB=BigInt(lambdaB);lambdaDen=BigInt(lambdaDen);q=BigInt(q);v0=BigInt(v0);kappa=BigInt(kappa);aux=BigInt(aux);guardL=BigInt(guardL);
const hp=fm(fc(lambdaA,lambdaB),fm(f(16,17),fa(f(16,17),fa(s,t))))[0], q2=q*q;
emit("source.X4",sub(x4,sq(v(26))));
emit("source.M",sub(sc(sub(M,add(c(B),sc(add(sq(x4),sc(v(26),6)),8n))),lambdaDen),sc(hp,16n)));
emit("source.L",sub(L0,sq(M)));
const S1=add(L0,sc(M,q),c(q2)),S2=add(S1,c(q2)),K2=sub(K,c(4n*q2));
emit("contact.Q",sub(Q0,sub(mul(K,K2),mul(S1,S2))));
emit("contact.P",sub(P0,sub(sq(Q0),sq(sc(add(K,sc(S1,4)),q2)))));
emit("contact.value",sub(u,mul(P0,add(K,sc(L0,-10),c(-8n*q2)))));
emit("guard.integrality",add(sc(sq(gY),kappa*kappa),sc(sq(gZ),kappa*aux),sc(sq(gW),-kappa*kappa*aux),sc(sq(sub(K,sc(L0,v0))),-kappa*guardL),sc(sq(L0),-q2)));
const poly=row=>add(...row.terms.map(t=>mon([...t.monomial],t.coefficient)));
ok(rows.length===35,"row count");
ok(rows.every(r=>r.terms.every(t=>t.monomial.length<=2)),"quadratic");
const f1=add(...rows.map(r=>sq(poly(r))));
const f2=add(...rows.map(r=>{const a=r.terms;let out=[];for(let i=0;i<a.length;i++)for(let j=i;j<a.length;j++)out.push(mon([...a[i].monomial,...a[j].monomial],BigInt(a[i].coefficient)*BigInt(a[j].coefficient)*BigInt(i===j?1:2)));return add(...out)}));
ok(f1.size===f2.size&&[...f1].every(([k,z])=>f2.get(k)===z),"independent square expansion");
ok(f1.get("1,1,1,1")===1n,"primitive");
const vars=new Set([...f1.keys()].flatMap(k=>k.split(",").filter(Boolean).map(Number)));
ok(vars.size===47&&Math.max(...vars)===47,"support");
let identities=0;
for(let z=-8n;z<=8n;z++)for(let n=1n;n<=17n;n++) {
 const ell=n*n, g=ell+q*n+q2, h=g+q2, k2=z-4n*q2;
 const a=z*k2-g*h, b=q2*(z+4n*g), fifth=z-10n*ell-8n*q2;
 ok((a*a-b*b)*fifth===(z-g)*(z+g)*(k2-h)*(k2+h)*fifth,"homogeneous contact identity");
 identities++;
}
return {system:{variables:47,input:1,parameter:null,regime:"dimension-two Vojta plus retained arithmetic; fixtures illustrative",residuals:rows},
stats:{variables:vars.size,quadrics:rows.length,degree:Math.max(...[...f1.keys()].map(k=>k?k.split(",").length:0)),monomials:f1.size,primitive:true,identities}};
}

const raw=fs.readFileSync(new URL('../square_ratio_contacts_20261209/source-system-47.json',import.meta.url));
if(crypto.createHash('sha256').update(raw).digest('hex')!=='1e4f38193e2bdd1801b2c6413a3088ebf735d37caf499000b0d4920df7e70586')throw Error('parent hash');
const src=JSON.parse(raw);
const results=[{}, {B:'17',lambdaA:'5',lambdaB:'-1',v0:'4'}, {B:'25',lambdaA:'7',lambdaB:'2',v0:'5'}].map(t=>checker(src,t));
console.log(JSON.stringify(results.map(x=>x.stats),null,2));
const pos=process.argv.indexOf('--parameters');
if(pos>=0){const input=JSON.parse(fs.readFileSync(process.argv[pos+1],'utf8'));const out=checker(src,input);fs.writeFileSync(process.argv[pos+2],JSON.stringify(out.system,null,2)+'\n');}
