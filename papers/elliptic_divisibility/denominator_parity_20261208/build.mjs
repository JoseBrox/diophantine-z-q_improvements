import fs from 'node:fs';
import crypto from 'node:crypto';
function build(parent,amp,K,dyadic) {
 const assert=(v,m)=>{if(!v)throw Error(m)};
 assert(parent.variables===107&&parent.residuals.length===90,"parent shape");
 assert(Number.isInteger(amp)&&amp>=6&&amp<=9,"amp");
 assert(K>0n&&K%2n===1n,"odd positive K");
 const r=[1n,3n,5n,7n].find(r=>K*r%8n===7n);
 const scale=dyadic?8n*K:4n*K, R0=dyadic?2n*r:r;
 const powers=Array.from({length:amp},(_,i)=>"Dpow"+(i+1));
 const old=parent.coordinates;
 const coords=old.flatMap(n=>n==="Dpow1"?powers:/^Dpow\d+$/.test(n)||["inputF6","inputTwist"].includes(n)?[]:[n]);
 const idx=new Map(coords.map((n,i)=>[n,i+1]));
 const rows=parent.residuals.filter(q=>!/^sc\.Dpow\d+$/.test(q.name)&&!["inputTwist","inputFproduct","semi.C","semi.R"].includes(q.name)).map(q=>({
 name:q.name==="inputF6"?"F":q.name,
 terms:q.terms.map(t=>({...t,monomial:t.monomial.map(i=>{
 let n=old[i-1]; if(n==="inputF6"){assert(q.name==="inputF6","F6 consumer");n="F";}
 if(n==="Dpow7"){assert(["sc.tag_product","sc.Z_ab"].includes(q.name),"power consumer");n=powers[amp-1];}
 assert(idx.has(n),"removed coordinate in "+q.name+": "+n);return idx.get(n)
 }).sort((a,b)=>a-b)}))
 }));
 function row(name,terms){rows.push({name,terms:terms.filter(([c])=>c!==0n&&c!==0).map(([c,ns=[]])=>({coefficient:String(c),parameterPower:0,monomial:ns.map(n=>{assert(idx.has(n),n);return idx.get(n)}).sort((a,b)=>a-b)}))});}
 row("sc.Dpow1",[[1,[powers[0]]],[-1,["F","F"]],[-2,["F","J"]],[-1,["J","J"]]]);
 for(let i=1;i<amp;i++)row("sc."+powers[i],[[1,[powers[i]]],[-1,[powers[i-1],powers[i-1]]]]);
 const A=2401n,B=2268945n*2n**20n,D=B*B;
 const y2=rows.find(q=>q.name==="Y2");
 const got=new Map(y2.terms.map(t=>[t.monomial.map(i=>coords[i-1]).join(","),BigInt(t.coefficient)]));
 assert(got.size===4&&got.get("")===-A*A&&got.get("x37")===-2n*A*B&&got.get("x37,x37")===-D&&got.get("Y2")===1n,"Y2 identity");
 const xs=rows.find(q=>q.name==="inputSquare");
 assert(xs.terms.length===2&&xs.terms.some(t=>t.coefficient==="-1"&&t.monomial.length===1&&t.monomial[0]===idx.get("x37"))&&xs.terms.some(t=>t.coefficient==="1"&&String(t.monomial)==="1,1"),"X squared row");
 // C^2 = X^2 (X^2-9)^2. X^4 = (Y2-A^2-2AB*x37)/B^2.
 row("semi.C",[[D,["semi_C","semi_C"]],[-1,["x37","Y2"]],[A*A-81n*D,["x37"]],[2n*A*B+18n*D,["x37","x37"]]]);
 // R = scale*(C*(X^4-5X^2+4)+R0).
 row("semi.R",[[D,["semi_R"]],[-scale,["semi_C","Y2"]],[scale*(2n*A*B+5n*D),["semi_C","x37"]],[scale*(A*A-4n*D),["semi_C"]],[-scale*D*R0]]);
 assert(coords.length===98+amp&&idx.size===98+amp&&rows.length===81+amp,"new shape");
 assert(rows.every(q=>q.terms.every(t=>t.monomial.length<=2)),"quadratic");
 return {variables:coords.length,input:1,parameter:"C=193^N, sufficiently large positive even N; partial exactness; K="+K+"; dyadic even-depth exclusion="+dyadic,coordinates:coords,residuals:rows};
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
for(let a=6;a<=9;a++){const sys=build(JSON.parse(src),a,K,dyadic);console.log(JSON.stringify({K:String(K),dyadic,a,...expand(sys,N)}));if(process.argv.includes('--write'))fs.writeFileSync(new URL('system-'+sys.variables+'.json',import.meta.url),JSON.stringify(sys,null,2)+'\n');}
