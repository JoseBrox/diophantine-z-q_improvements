import fs from 'node:fs';
import crypto from 'node:crypto';
// Exact compact six-contact compiler; inherits the pinned point rows.
function checker(src,{B=9,lambdaA=2,lambdaB=1,lambdaDen=10,q=29,aNum=3,bNum=4,rotDen=5}={}){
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
for(const name of ["projective.P","projective.Z"])source(name);
// New coordinates after the old core: F, D, A, T, Q.
const [F,den,Ac,T0,Q0]=Array.from({length:5},(_,i)=>v(i+39));
const Pp=v(30),Qp=v(31),K=v(34),Pu=v(35),Pv=v(36);
emit("projective.plus",sub(mul(add(den,Pp),Pu),mul(add(den,Qp),K)));
emit("projective.minus",sub(mul(sub(den,Pp),Pv),mul(sub(den,Qp),K)));
emit("projective.UV",add(mul(Pu,Pv),sc(sq(v(29)),-1n),sc(mul(u,den),7n)));
B=BigInt(B);lambdaA=BigInt(lambdaA);lambdaB=BigInt(lambdaB);lambdaDen=BigInt(lambdaDen);q=BigInt(q);
const an=BigInt(aNum),bn=BigInt(bNum),rd=BigInt(rotDen),cs=[2n,3n,4n];
ok(an*an+bn*bn===rd*rd&&bn!==0n&&rd!==0n,"rotation");
const hp=fm(fc(lambdaA,lambdaB),fm(f(16,17),fa(f(16,17),fa(s,t))))[0];
emit("source.effectiveSquare",sub(v(26),sq(v(1))));
emit("source.F",sub(sc(sub(sc(F,q),add(c(B),sc(add(sq(v(26)),sc(v(26),6)),8n))),lambdaDen),sc(hp,16n)));
emit("source.den",sub(den,add(sq(F),c(1))));
const Nn=add(sc(sub(den,c(2)),an),sc(F,2n*bn));
const fac=k=>sub(sub(sc(T0,rd),sc(Nn,k)),sc(den,rd*k*k));
emit("contact.T",sub(sc(mul(den,T0),rd),mul(Ac,sub(sc(Ac,rd),Nn))));
emit("contact.Q",sub(sc(mul(den,Q0),rd*rd),mul(fac(cs[0]),fac(cs[1]))));
emit("contact.value",sub(sc(mul(den,u),rd),sc(mul(Q0,fac(cs[2])),5n*q)));
const eq=(a,b)=>a.size===b.size&&[...a].every(([k,z])=>b.get(k)===z);
const R1=sub(mul(add(den,Pp),Pu),mul(add(den,Qp),K));
const R2=sub(mul(sub(den,Pp),Pv),mul(sub(den,Qp),K));
ok(eq(sub(mul(sub(den,Qp),R1),mul(add(den,Qp),R2)),
      sub(mul(mul(add(den,Pp),sub(den,Qp)),Pu),mul(mul(sub(den,Pp),add(den,Qp)),Pv))),"pole bridge");
const mod=(a)=>((BigInt(a)%q)+q)%q;const legendre=(a)=>{let r=1n,x=mod(a);for(let n=(q-1n)/2n;n;n>>=1n,x=mod(x*x)){if(n&1n)r=mod(r*x);}return r;};
ok(q>7n&&q%8n===5n&&q%7n===1n,"fixture guard prime class");
ok(legendre(-1)===1n&&legendre(7)===1n&&legendre(2)===q-1n,"fixture inert Kummer classes");
const poly=row=>add(...row.terms.map(t=>mon([...t.monomial],t.coefficient)));
ok(rows.length===33,"row count");
ok(rows.every(r=>r.terms.every(t=>t.monomial.length<=2)),"quadratic");
const f1=add(...rows.map(r=>sq(poly(r))));
const f2=add(...rows.map(r=>{const a=r.terms;let out=[];for(let i=0;i<a.length;i++)for(let j=i;j<a.length;j++)out.push(mon([...a[i].monomial,...a[j].monomial],BigInt(a[i].coefficient)*BigInt(a[j].coefficient)*BigInt(i===j?1:2)));return add(...out)}));
ok(f1.size===f2.size&&[...f1].every(([k,z])=>f2.get(k)===z),"independent square expansion");
ok(f1.get("1,1,1,1")===1n,"literal exact degree");
const vars=new Set([...f1.keys()].flatMap(k=>k.split(",").filter(Boolean).map(Number)));
ok(vars.size===43&&Math.max(...vars)===43,"support");
let identities=0;
for(let A=-8n;A<=8n;A++)for(let F=-17n;F<=17n;F++) {
 const D=F*F+1n,Nn=an*(D-2n)+2n*bn*F;
 ok((rd*D)**2n-Nn*Nn===(bn*(D-2n)-2n*an*F)**2n,"square twist");
 const t=A*(rd*A-Nn);
 for (const k of cs)
   ok(t-k*Nn*D-rd*k*k*D*D===(A+k*D)*(rd*A-Nn-rd*k*D),"each contact pair");
 const m=-BigInt(1+(identities%8)),vD=2n*m,mu=1n+vD;
 ok(vD-mu===-1n,"negative inert valuation");
 identities++;
}
// Exact zero-input witness in Q(sqrt(2)); no prime packet is needed.
const gr=(a,b)=>{if(a<0n)a=-a;while(b)[a,b]=[b,a%b];return a;};
const rr=(a,b=1n)=>{if(!b)throw Error("zero denominator");if(b<0n)[a,b]=[-a,-b];const g=gr(a,b);return [a/g,b/g];};
const rp=([a,b],[c,d])=>rr(a*d+b*c,b*d),rm=([a,b],[c,d])=>rr(a*c,b*d);
const rn=([a,b])=>[-a,b], ri=([a,b])=>rr(b,a), rs=(a,b)=>rp(a,rn(b));
const ff=(a,b=0n)=>[rr(a),rr(b)], fp=(a,b)=>[rp(a[0],b[0]),rp(a[1],b[1])];
const fn=a=>a.map(rn), ffm=(a,b)=>[rp(rm(a[0],b[0]),rm(rr(2n),rm(a[1],b[1]))),rp(rm(a[0],b[1]),rm(a[1],b[0]))];
const fi=a=>{const m=ri(rs(rm(a[0],a[0]),rm(rr(2n),rm(a[1],a[1]))));return [rm(a[0],m),rm(rn(a[1]),m)];};
const aa=ff(1n,1n),bb=ff(4n,-2n),dd=ff(3n,-1n);
const az=ffm(fp(fn(aa),dd),fi(bb)), bz=ffm(fp(fn(aa),fn(dd)),fi(bb)), tz=fp(bz,fn(az));
const zvals=Array.from({length:44},()=>rr(0n));
for(const [j,z] of [[4,tz],[6,az],[10,tz],[16,fn(tz)]]){zvals[j]=z[0];zvals[j+1]=z[1];}
const fz=rr(B,q),dz=rp(rm(fz,fz),rr(1n));
const nz=rm(ri(rr(rd)),rp(rm(rr(an),rs(dz,rr(2n))),rm(rr(2n*bn),fz)));
[zvals[39],zvals[40],zvals[41],zvals[42]]=[fz,dz,rm(rr(-cs[0]),dz),rp(rm(rr(cs[0]*cs[0]),dz),rm(rr(cs[0]),nz))];
for(const row of rows){
 let value=rr(0n);
 for(const term of row.terms){
   let piece=rr(BigInt(term.coefficient));
   for(const j of term.monomial)piece=rm(piece,zvals[j]);
   value=rp(value,piece);
 }
 ok(value[0]===0n,"zero witness: "+row.name);
}
const gcd=(a,b)=>{if(a<0n)a=-a;if(b<0n)b=-b;while(b)[a,b]=[b,a%b];return a}; const content=[...f1.values()].reduce(gcd,0n);
return {system:{variables:43,input:1,parameter:null,regime:"dimension-three Vojta plus retained arithmetic; fixtures illustrative",residuals:rows},
stats:{variables:vars.size,quadrics:rows.length,degree:Math.max(...[...f1.keys()].map(k=>k?k.split(",").length:0)),monomials:f1.size,content:String(content),identities,zeroRows:rows.length}};
}


const raw=fs.readFileSync(new URL('../square_ratio_contacts_20261209/source-system-47.json',import.meta.url));
if(crypto.createHash('sha256').update(raw).digest('hex')!=='1e4f38193e2bdd1801b2c6413a3088ebf735d37caf499000b0d4920df7e70586')throw Error('parent hash');
const src=JSON.parse(raw);
const results=[{},{"B":"17","lambdaA":"5","lambdaB":"-1","aNum":"5","bNum":"12","rotDen":"13","q":"197"},{"B":"25","lambdaA":"7","lambdaB":"-2","aNum":"-8","bNum":"15","rotDen":"17","q":"421"}].map(t=>checker(src,t));
console.log(JSON.stringify(results.map(x=>x.stats),null,2));
const pos=process.argv.indexOf('--parameters');
if(pos>=0){const input=JSON.parse(fs.readFileSync(process.argv[pos+1],'utf8'));const out=checker(src,input);fs.writeFileSync(process.argv[pos+2],JSON.stringify(out.system,null,2)+'\n');}
