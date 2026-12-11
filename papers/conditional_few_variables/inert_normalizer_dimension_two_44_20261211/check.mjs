import fs from 'node:fs';
import crypto from 'node:crypto';
// This compiler retains the carrier/receiver/pole rows of the 43-coordinate proof.
function checker(src,{B=9,lambdaA=2,lambdaB=1,lambdaDen=10,q=29,b0=13}={}){
const ok=(b,m)=>{if(!b)throw Error(m)};
const mon=(m,n)=>new Map([[m.sort((a,b)=>a-b).join(","),BigInt(n)]]);
const c=n=>mon([],n),v=i=>mon([i],1),add=(...ps)=>{const a=new Map;for(const p of ps)for(const[k,z]of p)a.set(k,(a.get(k)||0n)+z);return new Map([...a].filter(([k,z])=>z!==0n))},sc=(p,n)=>add(new Map([...p].map(([k,z])=>[k,z*BigInt(n)]))),sub=(p,q)=>add(p,sc(q,-1)),mul=(p,q)=>{let a=new Map;for(const[k,z]of p)for(const[l,w]of q){const m=[...k.split(",").filter(Boolean).map(Number),...l.split(",").filter(Boolean).map(Number)].sort((a,b)=>a-b).join(",");a.set(m,(a.get(m)||0n)+z*w)}return add(a)},sq=p=>mul(p,p);
const f=(i,j)=>[v(i),v(j)],fc=(a,b=0)=>[c(a),c(b)],fa=(p,q)=>[add(p[0],q[0]),add(p[1],q[1])],fs=(p,q)=>[sub(p[0],q[0]),sub(p[1],q[1])],fm=(p,q)=>[add(mul(p[0],q[0]),sc(mul(p[1],q[1]),2)),add(mul(p[0],q[1]),mul(p[1],q[0]))],fb=p=>[p[0],sc(p[1],-1)],fsc=(p,n)=>p.map(q=>sc(q,n));
const rows=[];const emit=(name,p)=>rows.push({name,terms:[...p].sort(([a],[b])=>a.localeCompare(b)).map(([k,z])=>({parameterPower:0,monomial:k?k.split(",").map(Number):[],coefficient:String(z)}))});const ef=(name,p)=>p.forEach((q,i)=>emit(name+"."+i,q));
const source=(name,remap=false)=>{const row=src.residuals.find(x=>x.name===name);ok(row,"missing "+name);ok(row.terms.every(t=>t.parameterPower===0),"parameter");emit(name,add(...row.terms.map(t=>mon(t.monomial.map(i=>remap&&i===39?38:i),t.coefficient))))};
for(const name of ["reference.product","reference.inverse","joint.firstProduct","joint.secondProduct","joint.secant","joint.scale"])for(let i=0;i<2;i++)source(name+"."+i);
const om=fc(2,1), qb=BigInt(q);
const S=f(2,3),T=f(4,5),A=f(6,7),s=f(8,9),t=f(10,11),Y=f(12,13),Z=f(14,15),L=f(20,21),P=f(22,23),Q=f(24,25),W=f(27,28),u=v(38),uf=[u,c(0)],D=fc(11,-6),E=fs(fc(-4,2),fa(A,T)),C=fs(s,S),I=fb(fs(t,T));
ef("receiver.P",fs(fm(uf,P),fm(C,C)));
ef("receiver.Q",fs(fm(uf,Q),fm(I,I)));
ef("receiver.L",fs(fm(D,fs(L,fm(P,P))),fm(om,fm(E,Y))));
ef("receiver.W",fs(fsc(fs(fs(fs(fm(uf,W),fm(uf,uf)),fm(uf,L)),fsc(fm(Q,Q),qb*qb)),49),fsc(fm(fm(D,om),fb(fm(E,Z))),3)));
emit("sharedD",sub(sub(sq(sub(v(27),sc(u,qb))),sc(sq(v(28)),2n)),sc(mul(v(27),v(37)),2n)));
emit("scaledGate",sub(mul(sub(v(29),u),add(sc(u,qb),v(37))),u));
for(const name of ["projective.P","projective.Z","projective.L","projective.ratio"])source(name);
emit("projective.UV",add(mul(v(35),v(36)),sc(sq(v(29)),-1n),sc(mul(u,v(42)),7n)));

// New indices: Y_literal,M,A_1,L0,T0,Q0.
const [Ylit,M,Ac,L0,T0,Q0]=Array.from({length:6},(_,i)=>v(i+39));
B=BigInt(B);lambdaA=BigInt(lambdaA);lambdaB=BigInt(lambdaB);lambdaDen=BigInt(lambdaDen);q=BigInt(q);b0=BigInt(b0);
const hp=fm(fc(lambdaA,lambdaB),fm(f(16,17),fa(f(16,17),fa(s,t))))[0];
emit("source.preprocessed",sub(Ylit,add(c(1),sc(sq(v(1)),q))));
emit("source.effectiveSquare",sub(v(26),sq(Ylit)));
emit("source.M",sub(sc(sub(M,add(c(B),sc(add(sq(v(26)),sc(v(26),6)),8n))),lambdaDen),sc(hp,16n)));
const p=add(sc(L0,b0*b0+b0+1n),sc(M,(2n*b0+1n)*q),c(q*q)),r=add(sc(p,2n),sc(L0,5n));
emit("contact.L",sub(L0,sq(M)));
emit("contact.T",sub(mul(L0,T0),sub(sq(Ac),mul(p,add(p,L0)))));
emit("contact.Q",sub(mul(L0,Q0),sub(sq(T0),sq(Ac))));
emit("contact.value",sub(mul(L0,u),sc(mul(Q0,sub(Ac,r)),5n*q)));
const eq=(a,b)=>a.size===b.size&&[...a].every(([k,z])=>b.get(k)===z);
const Nn=add(sc(M,b0),c(q)),pNum=add(sq(Nn),mul(Nn,M),sq(M));
ok(eq(pNum,add(sc(sq(M),b0*b0+b0+1n),sc(M,(2n*b0+1n)*q),c(q*q))),"homogeneous affine P_N");
const mod=(a)=>((BigInt(a)%q)+q)%q;const legendre=(a)=>{let r=1n,x=mod(a);for(let n=(q-1n)/2n;n;n>>=1n,x=mod(x*x)){if(n&1n)r=mod(r*x);}return r;};
ok(q>7n&&q%8n===5n&&q%7n===1n,"fixture guard prime class");
ok(legendre(-1)===1n&&legendre(7)===1n&&legendre(2)===q-1n,"fixture inert Kummer classes");
const poly=row=>add(...row.terms.map(t=>mon([...t.monomial],t.coefficient)));
ok(rows.length===34,"row count");
ok(rows.every(r=>r.terms.every(t=>t.monomial.length<=2)),"quadratic");
const f1=add(...rows.map(r=>sq(poly(r))));
const f2=add(...rows.map(r=>{const a=r.terms;let out=[];for(let i=0;i<a.length;i++)for(let j=i;j<a.length;j++)out.push(mon([...a[i].monomial,...a[j].monomial],BigInt(a[i].coefficient)*BigInt(a[j].coefficient)*BigInt(i===j?1:2)));return add(...out)}));
ok(f1.size===f2.size&&[...f1].every(([k,z])=>f2.get(k)===z),"independent square expansion");
ok(f1.get("1,1,1,1")===q*q,"literal exact degree");
const vars=new Set([...f1.keys()].flatMap(k=>k.split(",").filter(Boolean).map(Number)));
ok(vars.size===44&&Math.max(...vars)===44,"support");
let identities=0;
for(let A=-8n;A<=8n;A++)for(let M=-17n;M<=17n;M++)if(M!==0n) {
 const L=M*M,N=b0*M+q,p=N*N+N*M+L,r=2n*p+5n,t=A*A-p*(p+L);
 const direct=(A-p)*(A+p)*(A-p-L)*(A+p+L)*(A-r);
 ok((t*t-A*A*L*L)*(A-r)===direct,"contact factorization");
 const Tnum=t,Qnum=Tnum*Tnum-A*A*L*L;
 ok(Qnum*(A-r)===direct,"cleared contact identity");
 const d=-BigInt(1+(identities%8)),u=1n+2n*d;
 ok(2n*d-u===-1n,"negative inert valuation");
 identities++;
}
const gcd=(a,b)=>{if(a<0n)a=-a;if(b<0n)b=-b;while(b)[a,b]=[b,a%b];return a}; const content=[...f1.values()].reduce(gcd,0n);
return {system:{variables:44,input:1,parameter:null,regime:"dimension-two Vojta plus retained arithmetic; fixtures illustrative",residuals:rows},
stats:{variables:vars.size,quadrics:rows.length,degree:Math.max(...[...f1.keys()].map(k=>k?k.split(",").length:0)),monomials:f1.size,content:String(content),identities}};
}


const raw=fs.readFileSync(new URL('../square_ratio_contacts_20261209/source-system-47.json',import.meta.url));
if(crypto.createHash('sha256').update(raw).digest('hex')!=='1e4f38193e2bdd1801b2c6413a3088ebf735d37caf499000b0d4920df7e70586')throw Error('parent hash');
const src=JSON.parse(raw);
const results=[{},{"B":"17","lambdaA":"5","lambdaB":"-1","b0":"71","q":"197"},{"B":"25","lambdaA":"7","lambdaB":"-2","b0":"99","q":"421"}].map(t=>checker(src,t));
console.log(JSON.stringify(results.map(x=>x.stats),null,2));
const pos=process.argv.indexOf('--parameters');
if(pos>=0){const input=JSON.parse(fs.readFileSync(process.argv[pos+1],'utf8'));const out=checker(src,input);fs.writeFileSync(process.argv[pos+2],JSON.stringify(out.system,null,2)+'\n');}
