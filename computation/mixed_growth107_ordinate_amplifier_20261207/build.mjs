// Exact standalone replay; the immutable parent is copied verbatim.
import fs from 'node:fs';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
import {createHash} from 'node:crypto';
const here=path.dirname(fileURLToPath(import.meta.url));
function build(old,mode){
 const rename={Z_ab2:"Zsum",Psia:"scaledNorm",Z_jh2:mode==="ordinate"?"Yj":"Dpow128",Psib:mode==="ordinate"?"Yj2":"Dpow256"};
 const coordinates=old.coordinates.map(x=>rename[x]||x);
 const idx=n=>{let i=coordinates.indexOf(n);if(i<0)throw Error(n);return i+1};
 const row=(name,ts)=>({name,terms:ts.filter(x=>x[0]!==0).map(([co,vs,p=0])=>({coefficient:String(co),monomial:vs.map(idx).sort((a,b)=>a-b),parameterPower:p})).sort((a,b)=>{for(let i=0;i<Math.min(a.monomial.length,b.monomial.length);i++)if(a.monomial[i]!==b.monomial[i])return a.monomial[i]-b.monomial[i];return a.monomial.length-b.monomial.length})});
 const rows=new Map([
 ["sc.Z_ab2",row("sc.Zsum",[[1,["Zsum"]],[-1,["Z_ab","Z_ab"]],[-1,["Z_jh","Z_jh"]]])],
 ["sc.S_scalar",row("sc.S_scalar",[[1,["S_scalar"]],[-1,[]],[-1,["T_j_new","T_j_new"]],[-1,["cs","Zsum"]]])],
 ["Psidef.a",row("ordinary.scaledNorm",[[1,["scaledNorm"]],[-1,["S_scalar","ordinaryNorm"]]])],
 ["ordinaryNorm",row("ordinaryNorm",[[1,["ordinaryNorm"]],[-1,["Worda","Worda"]],[2,["Wordb","Wordb"]]])],
 ["ordinaryPole.s",row("ordinaryPole.s",[[-2,["u_o2","Worda"]],[-1,["rawinv","scaledNorm"]],[1,["ordinaryS","scaledNorm"]]])]
 ]);
 if(mode==="ordinate"){
  rows.set("sc.Z_jh2",row("growth.ordinate",[[1,["Yj"]],[-1,["gj","etaj"]]]));
  rows.set("Psidef.b",row("growth.ordinate_square",[[1,["Yj2"]],[-1,["Yj","Yj"]]]));
  rows.set("growth.K",row("growth.K",[[1,["gc","growth_K"]],[-1,["Yj2","Yj2"]],[-1,[]]]));
  for(const [a,tNum,tDen] of [[-1,0,1],[-2,2,3],[5,-3,1]]){
   const p="growth_"+(a<0?"m"+(-a):"p"+a)+"_";
   rows.set(p+"trace",row(p+"trace",[[tDen*tDen,["growth_K","growth_K"]],[2*tNum*tDen,["growth_K","Yj2"]],[tNum*tNum-4*tDen*tDen,["Yj2","Yj2"]],[-a*tDen*tDen,[p+"U",p+"U"]],[-tDen*tDen,["Yj",p+"Q"]]]));
  }
 }else if(mode==="amplifier"||mode==="translated-amplifier"){
  rows.set("sc.Z_jh2",row("sc.Dpow128",[[1,["Dpow128"]],[-1,["cs4","cs4"]]]));
  rows.set("Psidef.b",row("sc.Dpow256",[[1,["Dpow256"]],[-1,["Dpow128","Dpow128"]]]));
  rows.set("sc.Z_ab",row("sc.Z_ab",[[1,["gc2","Z_ab"],2],[-1,["gj2","Dpow256"]]]));
  rows.set("sc.tag_odd",row("sc.tag_odd",[[1,["tag_odd"]],[-1,["cs","Dpow256"]]]));
  if(mode==="translated-amplifier"){
   rows.set("growth.K",row("growth.K",[[1,["gc","growth_K"]],[-1,["gj2","gj2"]],[-2,[]]]));
   rows.set("growth_m2_trace",row("growth_m2_trace",[[-1024,["gj2","gj2"]],[-6144,["gj","gj2"]],[-4608,["gj2"]],[96,["gj2","growth_K"]],[-9216,["gj","gj"]],[-13824,["gj"]],[288,["gj","growth_K"]],[-5184,[]],[216,["growth_K"]],[18,["growth_K","growth_K"]],[36,["growth_m2_U","growth_m2_U"]],[-18,["gj","growth_m2_Q"]],[-27,["growth_m2_Q"]]]));
  }
 }else throw Error(mode);
 for(const r of old.residuals)if(!rows.has(r.name)&&r.terms.some(t=>t.monomial.some(i=>old.coordinates[i-1] in rename)))throw Error("unhandled renamed register: "+r.name);
 const residuals=old.residuals.map(r=>rows.get(r.name)||r);
 if(coordinates.length!==107||residuals.length!==87||new Set(coordinates).size!==107)throw Error("width");
 return {...old,coordinates,parameter:"C=193^N; conditional "+mode+" family, sufficiently large even N",residuals};
}
function receipt(t,mode,N=20){
 const C=193n**BigInt(N),p=new Map();
 for(const r of t.residuals){
  if(r.terms.some(x=>x.monomial.length>2))throw Error("nonquadratic");
  for(let i=0;i<r.terms.length;i++)for(let j=i;j<r.terms.length;j++){
   const a=r.terms[i],b=r.terms[j],key=[...a.monomial,...b.monomial].sort((a,b)=>a-b).join(",");
   p.set(key,(p.get(key)||0n)+BigInt(a.coefficient)*BigInt(b.coefficient)*C**BigInt(a.parameterPower+b.parameterPower)*(i===j?1n:2n));
  }
 }
 for(const [k,v] of p)if(v===0n)p.delete(k);
 const full=new Set([...p.keys()].flatMap(k=>k.split(",").filter(Boolean).map(Number)));
 if(full.size!==107||p.get("1,1,1,1")!==1n)throw Error("support or content");
 return {mode,N,variables:t.variables,residuals:t.residuals.length,monomials:p.size,max_degree:Math.max(...[...p.keys()].map(k=>k?k.split(",").length:0)),coefficient_bits:Math.max(...[...p.values()].map(x=>(x<0n?-x:x).toString(2).length)),source_radical_power:mode==="ordinate"?33:129,reduced_index_radical_power:mode==="ordinate"?33:129,scope:"mass-conditioned fixture; no unconditional defining member"};
}
const raw=fs.readFileSync(path.join(here,'parent-system.json'));
const gitBlob=createHash('sha1').update('blob '+raw.length+'\0').update(raw).digest('hex');
if(gitBlob!=="f68a23e6fda06ebb76c59a035e81e2bb350e42b0")throw Error('wrong parent blob');
const old=JSON.parse(raw.toString('utf8'));
for(const mode of ['ordinate','amplifier','translated-amplifier']){
 const t=build(old,mode),c=receipt(t,mode);
 for(const [name,value] of [[mode+'-system.json',t],[mode+'-census.json',c]]){
  const content=JSON.stringify(value,null,2)+'\n',p=path.join(here,name);
  if(process.argv.includes('--refresh'))fs.writeFileSync(p,content);else if(fs.readFileSync(p,'utf8')!==content)throw Error('mismatch '+name);
 }
 console.log(c);
}
