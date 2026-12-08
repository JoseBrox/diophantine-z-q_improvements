import fs from 'node:fs';
import crypto from 'node:crypto';
function build(parent,amp,K,dyadic) {
 const assert=(v,m)=>{if(!v)throw Error(m)};
 assert(parent.variables===107&&parent.residuals.length===90,"parent shape");
 assert(Number.isInteger(amp)&&amp>=6&&amp<=10,"amp");
 assert(K>0n&&K%2n===1n,"odd positive K (the theorem uses squarefree K)");
 const r=[1n,3n,5n,7n].find(r=>K*r%8n===7n);
 const scale=4n*K, lead=scale*(dyadic?2n:1n), shift=scale*r;
 const powers=Array.from({length:amp},(_,i)=>"Dpow"+(i+1));
 const old=parent.coordinates;
 const coords=old.flatMap(n=>n==="Dpow1"?powers:/^Dpow\d+$/.test(n)||["inputF6","inputTwist","semi_R"].includes(n)?[]:[n]);
 const idx=new Map(coords.map((n,i)=>[n,i+1]));
 function term(c,names=[],param=0){return {coefficient:String(c),parameterPower:param,monomial:names.map(n=>{assert(idx.has(n),n);return idx.get(n)}).sort((a,b)=>a-b)};}
 function coalesce(ts){const m=new Map();for(const t of ts){const key=t.parameterPower+":"+t.monomial.join(",");m.set(key,{...t,coefficient:String(BigInt(t.coefficient)+BigInt(m.get(key)?.coefficient||0))});}return [...m.values()].filter(t=>t.coefficient!=="0");}
 const rows=parent.residuals.filter(q=>!/^sc\.Dpow\d+$/.test(q.name)&&!["inputTwist","inputFproduct","semi.C","semi.R"].includes(q.name)).map(q=>({
 name:q.name==="inputF6"?"F":q.name,
 terms:coalesce(q.terms.flatMap(t=>{
 let ns=t.monomial.map(i=>{
 let n=old[i-1]; if(n==="inputF6"){assert(q.name==="inputF6","F6 consumer");n="F";}
 if(n==="Dpow7"){assert(["sc.tag_product","sc.Z_ab"].includes(q.name),"power consumer");n=powers[amp-1];}return n;});
 if(ns.includes("semi_R")){assert(["semi.K","semi.P","semi.Z","semi.UV"].includes(q.name)&&ns.filter(n=>n==="semi_R").length===1,"R consumer");const rest=ns.filter(n=>n!=="semi_R");return [term(BigInt(t.coefficient)*lead,[...rest,"semi_C"],t.parameterPower),term(BigInt(t.coefficient)*shift,rest,t.parameterPower)];}
 return [term(t.coefficient,ns,t.parameterPower)];
 }))
 }));
 function row(name,terms){rows.push({name,terms:coalesce(terms.map(([c,ns=[]])=>term(c,ns)))});}
 row("sc.Dpow1",[[1,[powers[0]]],[-1,["F","F"]],[-2,["F","J"]],[-1,["J","J"]]]);
 for(let i=1;i<amp;i++)row("sc."+powers[i],[[1,[powers[i]]],[-1,[powers[i-1],powers[i-1]]]]);
 const A=2401n,B=2268945n*2n**20n,D=B*B,C=2731722n;
 const mul=(u,v)=>{let w=Array(u.length+v.length-1).fill(0n);for(let i=0;i<u.length;i++)for(let j=0;j<v.length;j++)w[i+j]+=u[i]*v[j];return w;};
 const f=mul(mul([A,B],[A-1n,B]),[32n*A+343n,32n*B]).map(z=>C*z);
 const y2=rows.find(q=>q.name==="Y2");
 const got=new Map(y2.terms.map(t=>[t.monomial.map(i=>coords[i-1]).join(","),BigInt(t.coefficient)]));
 assert(got.size===4&&got.get("")===-A*A&&got.get("x37")===-2n*A*B&&got.get("x37,x37")===-D&&got.get("Y2")===1n,"Y2 identity");
 const xs=rows.find(q=>q.name==="inputSquare");
 assert(xs.terms.length===2&&xs.terms.some(t=>t.coefficient==="-1"&&t.monomial.length===1&&t.monomial[0]===idx.get("x37"))&&xs.terms.some(t=>t.coefficient==="1"&&String(t.monomial)==="1,1"),"X squared row");
 // Independently verify the restored F row symbolically on the scalar chart.
 const scalar={x37:[0n,1n],Y2:[A*A,2n*A*B,D],F:f};
 const check=Array(8).fill(0n);
 for(const t of rows.find(q=>q.name==="F").terms){assert(t.parameterPower===0,"F parameter");let z=[BigInt(t.coefficient)];for(const i of t.monomial){const v=scalar[coords[i-1]];assert(v,"F unexpected coordinate");z=mul(z,v);}z.forEach((v,i)=>check[i]+=v);}
 assert(check.every(v=>v===0n),"F identity");
 // Integer pseudo-division: L H = F Q + rem, H=s(s-1)^2(s-4)^2.
 const H=mul(mul([0n,1n],mul([-1n,1n],[-1n,1n])),mul([-4n,1n],[-4n,1n]));
 let rem=H.slice(),Q=[0n,0n,0n],L=1n;
 for(let i=5;i>=3;i--){const a=rem[i];Q=Q.map(v=>v*f[3]);Q[i-3]+=a;rem=rem.map(v=>v*f[3]);for(let j=0;j<=3;j++)rem[i-3+j]-=a*f[j];L*=f[3];}
 assert(rem.slice(3).every(v=>v===0n),"pseudo remainder");let fq=mul(f,Q);assert(H.every((v,i)=>L*v===fq[i]+rem[i]),"division identity");
 const lin=p=>[D*p[0]-A*A*p[2],D*p[1]-2n*A*B*p[2],p[2]];
 const q=lin(Q),v=lin(rem);
 let ts=[[L*D,["semi_C","semi_C"]],[-q[0],["F"]],[-q[1],["F","x37"]],[-q[2],["F","Y2"]],[-v[0],[]],[-v[1],["x37"]],[-v[2],["Y2"]]];
 const gcd=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b)[a,b]=[b,a%b];return a;};const g=ts.reduce((g,[z])=>gcd(g,z),0n);
 ts=ts.map(([c,ns])=>[c/g,ns]);row("semi.signedQuintic",ts);
 assert(coords.length===97+amp&&idx.size===97+amp&&rows.length===80+amp,"new shape");
 assert(rows.every(q=>q.terms.every(t=>t.monomial.length<=2)),"quadratic");
 return {variables:coords.length,input:1,parameter:"C=193^N, sufficiently large positive even N; partial exactness; K="+K+"; dyadic parity shift="+dyadic,coordinates:coords,residuals:rows};
}
function expand(sys,N) {
 const C=193n**BigInt(N), a=new Map(),b=new Map();
 function add(m,k,v){m.set(k,(m.get(k)||0n)+v);}
 for(const r of sys.residuals){
   const q=r.terms.map(t=>[BigInt(t.coefficient)*C**BigInt(t.parameterPower),t.monomial]);
   for(let i=0;i<q.length;i++)for(let j=i;j<q.length;j++)add(a,[...q[i][1],...q[j][1]].sort((x,y)=>x-y).join(","),q[i][0]*q[j][0]*(i===j?1n:2n));
   for(const [u,um] of q)for(const [v,vm] of q){let key=Array(sys.variables).fill(0);for(const i of um)key[i-1]++;for(const i of vm)key[i-1]++;add(b,key.join(""),u*v);}
 }
 const nz=[...a].filter(([k,v])=>v!==0n);
 for(const [k,v] of nz){let e=Array(sys.variables).fill(0);if(k)for(const i of k.split(","))e[Number(i)-1]++;if(b.get(e.join(""))!==v)throw Error("expansion mismatch");}
 if(nz.length!==[...b.values()].filter(v=>v!==0n).length)throw Error("term mismatch");
 const degree=Math.max(...nz.map(([k])=>k?k.split(",").length:0)),support=new Set(nz.flatMap(([k])=>k?k.split(","):[])).size,bits=Math.max(...nz.map(([,v])=>(v<0n?-v:v).toString(2).length));
 if(a.get("1,1,1,1")!==1n||degree!==4||support!==sys.variables)throw Error("census");
 return {N,variables:sys.variables,residuals:sys.residuals.length,monomials:nz.length,degree,support,maximumCoefficientBits:bits,content:1};
}
const src=fs.readFileSync(process.argv[2]);
if(crypto.createHash('sha1').update('blob '+src.length+'\0').update(src).digest('hex')!=='db6f826392d6798c2df26e00bf00bb502c0d563a')throw Error('wrong parent');
const N=Number(process.argv[3]||20), K=BigInt(process.argv[4]||1), dyadic=process.argv[5]==='1';
if(!Number.isSafeInteger(N)||N<2||N%2)throw Error('positive even N');
for(let a=6;a<=10;a++){const sys=build(JSON.parse(src),a,K,dyadic);console.log(JSON.stringify({K:String(K),dyadic,a,...expand(sys,N)}));if(process.argv.includes('--write'))fs.writeFileSync(new URL('system-'+sys.variables+'.json',import.meta.url),JSON.stringify(sys,null,2)+'\n');}
