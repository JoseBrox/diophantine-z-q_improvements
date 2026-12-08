import fs from 'node:fs';
import crypto from 'node:crypto';
const src=fs.readFileSync(new URL('../input_twist_scalar107_20261207/system-semilocal-107.json',import.meta.url));
if(crypto.createHash('sha1').update('blob '+src.length+'\0').update(src).digest('hex')!=='db6f826392d6798c2df26e00bf00bb502c0d563a')throw Error('wrong parent');
function build(parent, amp, semi, kap=1055n){
 const assert=(v,m)=>{if(!v)throw Error(m)};
 assert(parent.variables===107&&parent.residuals.length===90,"parent shape");
 assert(Number.isInteger(amp)&&amp>=6&&amp<=(semi?10:21),"amplifier");
 assert(kap>0n&&kap%8n===7n,"kappa");
 const powers=Array.from({length:amp},(_,i)=>"Dpow"+(i+1));
 const old=parent.coordinates;
 const coords=old.flatMap(n=>n==="Dpow1"?powers:/^Dpow\d+$/.test(n)||["inputF6","inputTwist","semi_C"].includes(n)||(!semi&&n.startsWith("semi_"))?[]:[n]);
 const idx=new Map(coords.map((n,i)=>[n,i+1]));
 const rows=parent.residuals.filter(q=>!/^sc\.Dpow\d+$/.test(q.name)&&!["inputTwist","inputFproduct","semi.C","semi.R"].includes(q.name)&&(semi||!q.name.startsWith("semi."))).map(q=>({
  name:q.name==="inputF6"?"F":q.name,
  terms:q.terms.map(t=>({...t,monomial:t.monomial.map(i=>{
   let n=old[i-1]; if(n==="inputF6") {assert(q.name==="inputF6","input F6 consumer");n="F";}
   if(n==="Dpow7"){assert(["sc.tag_product","sc.Z_ab"].includes(q.name),"power consumer");n=powers[amp-1];}
   assert(idx.has(n),"removed coordinate in "+q.name+": "+n);return idx.get(n)
  }).sort((a,b)=>a-b)}))
 }));
 function row(name,terms){rows.push({name,terms:terms.map(([c,ns=[]])=>({coefficient:String(c),parameterPower:0,monomial:ns.map(n=>{assert(idx.has(n),n);return idx.get(n)}).sort((a,b)=>a-b)}))});}
 row("sc.Dpow1",[[1,[powers[0]]],[-1,["F","F"]],[-2,["F","J"]],[-1,["J","J"]]]);
 for(let i=1;i<amp;i++)row("sc."+powers[i],[[1,[powers[i]]],[-1,[powers[i-1],powers[i-1]]]]);
 if(semi){
   // Substitute the fixed kappa into the two pole and K relations.
   const oldkap=1055n;
   // The retained semi.K, P, Z, UV rows depend only on R, not directly on old kappa.
   assert(rows.filter(q=>q.name.startsWith("semi.")).length===7,"semi residuals");
   row("semi.R",[[1,["semi_R"]],[-4n*kap],[-8n*kap,["x37","x37"]],[-24n*kap,["x37"]]]);
 }
 const width=(semi?97:86)+amp;
 assert(coords.length===width&&idx.size===width&&rows.length===(semi?80:72)+amp,"new shape");
 assert(rows.every(q=>q.terms.every(t=>t.monomial.length<=2)),"quadratic");
 return {variables:width,input:1,parameter:"C=193^N, sufficiently large positive even N; partial exactness"+(semi?"; semilocal kappa="+kap:""),coordinates:coords,residuals:rows};
}
function expand(sys,N){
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
const N=Number(process.argv[2]||20), kap=BigInt(process.argv[3]||1055);
if(!Number.isSafeInteger(N)||N<2||N%2)throw Error('positive even N');
const parent=JSON.parse(src);
for(const [amp,semi] of [[6,true],[7,true],[8,true],[9,true],[10,true],[21,false]]){const sys=build(parent,amp,semi,kap);const key=(semi?'semi-':'sparse-')+sys.variables;console.log(JSON.stringify({key,amp,...expand(sys,N)}));if(process.argv.includes('--write'))fs.writeFileSync(new URL('system-'+key+'.json',import.meta.url),JSON.stringify(sys,null,2)+'\n');}
