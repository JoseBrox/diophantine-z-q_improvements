import fs from 'node:fs';
import crypto from 'node:crypto';
import {fileURLToPath} from 'node:url';
const src=fs.readFileSync(fileURLToPath(new URL('./parent-system.json',import.meta.url)));
const hash=crypto.createHash('sha1').update('blob '+src.length+'\0').update(src).digest('hex');
if(hash!=='31b9e4f5ce231233801f4a1cd7fd608417ed854c')throw Error('wrong parent blob '+hash);
function build(src, amp=9){
 const assert=(v,m)=>{if(!v)throw Error(m)};
 assert(src.coordinates.length===107&&src.residuals.length===87,"parent shape");
 const drop=new Set(["cs2","cs4","csinv","Dpow1","Dpow2","Dpow3","tag_product","Z_ab2","Z_jh2","Psia","Psib","ordinaryNorm"]);
 const coords=src.coordinates.filter(n=>!drop.has(n)&&!n.startsWith("growth_"));
 const powers=Array.from({length:amp},(_,i)=>"Dpow"+(i+1));
 coords.push(...powers,"tag_product","Zsum","norm0","norm1","growth_Y","growth_H","growth_F","growth_F2","growth_R","growth_P","growth_Z","growth_p","growth_q","growth_X","growth_U","growth_V");
 const idx=new Map(coords.map((n,i)=>[n,i+1]));
 const width=98+amp; assert(amp>=6&&amp<=9&&Number.isInteger(amp)&&idx.size===width&&coords.length===width,"coordinate count");
 const remove=new Set(["sc.cs2","sc.cs4","sc.T_h","sc.Z_ab","sc.Z_ab2","sc.S_scalar","Psidef.a","Psidef.b","ordinaryNorm","ordinaryPole.s","sc.Dpow1","sc.Dpow2","sc.Dpow3","sc.tag_product","sc.Z_jh","sc.Z_jh2","csinv"]);
 const residuals=src.residuals.filter(r=>!remove.has(r.name)&&!r.name.startsWith("growth")).map(r=>({name:r.name,terms:r.terms.map(t=>({...t,monomial:t.monomial.map(i=>{let k=idx.get(src.coordinates[i-1]);assert(k,"removed coordinate in "+r.name);return k}).sort((a,b)=>a-b)}))}));
 function row(name,terms){residuals.push({name,terms:terms.map(([co,ns=[],pp=0])=>({coefficient:String(co),monomial:ns.map(n=>{assert(idx.has(n),n);return idx.get(n)}).sort((a,b)=>a-b),parameterPower:pp}))});}
 row("sc.Dpow1",[[1,[powers[0]]],[-1,["F","F"]],[-2,["F","J"]],[-1,["J","J"]]]);
 for(let i=1;i<amp;i++)row("sc."+powers[i],[[1,[powers[i]]],[-1,[powers[i-1],powers[i-1]]]]);
 row("sc.tag_product",[[1,["tag_product"]],[-1,["cs",powers[amp-1]]]]);
 row("sc.T_h",[[1,["gh2","T_j_new"]],[-1,["cs"]]]);
 row("sc.Z_ab",[[1,["gc2","Z_ab"],2],[-1,[powers[amp-1],"gj2"]]]);
 row("sc.Z_jh",[[1,["gj2","Z_jh"],2],[-1,["tag_product","gh2"]]]);
 row("sc.Zsum",[[1,["Zsum"]],[-1,["Z_ab","Z_ab"]],[-1,["Z_jh","Z_jh"]]]);
 row("sc.S_scalar",[[1,["S_scalar"]],[-1],[-1,["T_j_new","T_j_new"]],[-1,["cs","Zsum"]]]);
 row("ordinaryNorm0",[[1,["norm0"]],[-1,["Worda","Worda"]],[2,["Wordb","Wordb"]]]);
 row("ordinaryNorm1",[[1,["norm1"]],[-1,["S_scalar","norm0"]]]);
 row("ordinaryPole.s",[[1,["ordinaryS","norm1"]],[-1,["rawinv","norm1"]],[-2,["u_o2","Worda"]]]);
 row("growth.Y",[[1,["growth_Y"]],[-1,["gj","etaj"]]]);
 row("growth.H",[[1,["growth_H"]],[-4,["growth_Y","gj2"]],[9,["growth_Y"]]]);
 row("growth.F",[[1,["growth_H","growth_F"]],[-1,["growth_H","growth_H"]],[-1]]);
 row("growth.F2",[[1,["growth_F2"]],[-1,["growth_F","growth_F"]],[-1,[powers[amp-1]]]]);
 row("growth.R",[[1,["growth_R"]],[-1,["growth_F2","growth_F"]]]);
 row("growth.poleP",[[1,["growth_R","growth_P"]],[-7,["growth_p","growth_p"]]]);
 row("growth.poleZ",[[1,["growth_R","growth_Z"]],[-7,["growth_q","growth_q"]]]);
 row("growth.poleX",[[1,["growth_X"]],[-1],[1,["growth_P","growth_Z"]]]);
 row("growth.poleUV",[[1,["growth_U","growth_V"]],[-1,["gc","gc"]],[7,["growth_R"]]]);
 row("growth.poleRatio",[[1,["growth_X","growth_U"]],[1,["growth_P","growth_U"]],[-1,["growth_Z","growth_U"]],[-1,["growth_X","growth_V"]],[1,["growth_P","growth_V"]],[-1,["growth_Z","growth_V"]]]);
 assert(residuals.length===82+amp,"row count");
 assert(residuals.every(r=>r.terms.every(t=>t.monomial.length<=2)),"degree");
 return {variables:width,input:1,parameter:"C=193^N, N sufficiently large even under full odd-contact mass exponent >1/"+(2**(amp-1)+1),coordinates:coords,residuals};
}
function expand(sys,N){
 const C=193n**BigInt(N), a=new Map(),b=new Map();
 function add(m,k,v){m.set(k,(m.get(k)||0n)+v);}
 for(const r of sys.residuals){let q=r.terms.map(t=>[BigInt(t.coefficient)*C**BigInt(t.parameterPower),t.monomial]);
 for(let i=0;i<q.length;i++)for(let j=i;j<q.length;j++)add(a,[...q[i][1],...q[j][1]].sort((x,y)=>x-y).join(","),q[i][0]*q[j][0]*(i===j?1n:2n));
 for(const [u,um] of q)for(const [v,vm] of q){let key=Array(sys.variables).fill(0);for(const i of um)key[i-1]++;for(const i of vm)key[i-1]++;add(b,key.join(""),u*v);}
 }
 const nz=[...a].filter(([k,v])=>v!==0n);for(const [k,v] of nz){let e=Array(sys.variables).fill(0);if(k)for(const i of k.split(","))e[Number(i)-1]++;if(b.get(e.join(""))!==v)throw Error("expansion mismatch");}
 if(nz.length!==[...b.values()].filter(v=>v!==0n).length)throw Error("term mismatch");
 const degree=Math.max(...nz.map(([k])=>k?k.split(",").length:0)),support=new Set(nz.flatMap(([k])=>k?k.split(","):[])).size,bits=Math.max(...nz.map(([,v])=>(v<0n?-v:v).toString(2).length));
 if(a.get("1,1,1,1")!==1n||degree!==4||support!==sys.variables)throw Error("census");
 return {N,variables:sys.variables,residuals:sys.residuals.length,monomials:nz.length,degree,support,maximumCoefficientBits:bits,content:1};
}
const N=Number(process.argv[2]||20);
const amp=Number(process.argv[3]||9);
const sys=build(JSON.parse(src),amp);if(!Number.isSafeInteger(N)||N<2||N%2)throw Error('positive even N required');
console.log(JSON.stringify(expand(sys,N),null,2));
if(process.argv.includes('--write'))fs.writeFileSync(fileURLToPath(new URL('./system-'+sys.variables+'.json',import.meta.url)),JSON.stringify(sys,null,2)+'\n');
