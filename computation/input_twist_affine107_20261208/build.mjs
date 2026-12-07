import fs from 'node:fs';
import crypto from 'node:crypto';
import {fileURLToPath} from 'node:url';
const src=fs.readFileSync(fileURLToPath(new URL('./parent-system.json',import.meta.url)));
const hash=crypto.createHash('sha1').update('blob '+src.length+'\0').update(src).digest('hex');
if(hash!=='31b9e4f5ce231233801f4a1cd7fd608417ed854c')throw Error('wrong parent blob '+hash);
function build(src, amp=6){
 const assert=(v,m)=>{if(!v)throw Error(m)};
 assert(src.coordinates.length===107&&src.residuals.length===87,"parent shape");
 const drop=new Set(["cs2","cs4","csinv","Dpow1","Dpow2","Dpow3","tag_product","Z_ab2","Z_jh2","Psia","Psib","ordinaryNorm"]);
 const coords=src.coordinates.filter(n=>!drop.has(n)&&!n.startsWith("growth_"));
 const powers=Array.from({length:amp},(_,i)=>"Dpow"+(i+1));
 coords.push(...powers,"tag_product","Zsum","norm0","norm1","growth_H","growth_F","growth_T","growth_P","growth_Z","growth_p","growth_q","growth_X","growth_U","growth_V");
 const idx=new Map(coords.map((n,i)=>[n,i+1]));
 const width=96+amp; assert(amp>=6&&amp<=20&&Number.isInteger(amp)&&idx.size===width&&coords.length===width,"coordinate count");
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
 row("growth.H",[[1,["growth_H","etaj"]],[-4,["gj","gj2"]],[9,["gj"]]]);
 row("growth.F",[[1,["growth_H","growth_F"]],[-1,["growth_H","growth_H"]],[-1]]);
 row("growth.T",[[1,["growth_T","growth_F"]],[1,["growth_T",powers[amp-2]]],[-1,["gc"]]]);
 row("growth.poleP",[[1,["growth_F","growth_P"]],[-7,["growth_p","growth_p"]]]);
 row("growth.poleZ",[[1,["growth_F","growth_Z"]],[-7,["growth_q","growth_q"]]]);
 row("growth.poleX",[[1,["growth_X"]],[-1],[1,["growth_P","growth_Z"]]]);
 row("growth.poleUV",[[1,["growth_U","growth_V"]],[-1,["growth_T","growth_T"]],[7,["growth_F"]]]);
 row("growth.poleRatio",[[1,["growth_X","growth_U"]],[1,["growth_P","growth_U"]],[-1,["growth_Z","growth_U"]],[-1,["growth_X","growth_V"]],[1,["growth_P","growth_V"]],[-1,["growth_Z","growth_V"]]]);
 assert(residuals.length===80+amp,"row count");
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


const y0=2401n, y1=2268945n*2n**20n, L=420n;
function mul(a,b){let c=Array(a.length+b.length-1).fill(0n);for(let i=0;i<a.length;i++)for(let j=0;j<b.length;j++)c[i+j]+=a[i]*b[j];return c;}
const f=mul(mul([y0,y1],[y0-1n,y1]),[32n*y0+343n,32n*y1]).map(t=>2731722n*t);
function gcd(a,b){a=a<0n?-a:a;b=b<0n?-b:b;while(b)[a,b]=[b,a%b];return a;}
function form(den,terms){const d=terms.reduce((g,[c])=>gcd(g,c),den);return {den:den/d,terms:terms.filter(([c])=>c!==0n).map(([c,ns])=>[c/d,ns])};}
const J=form(y1*y1,[[y1*y1-y0*y0*L**4n,[]],[9n*L*L*y1*y1-2n*y0*y1*L**4n,["x37"]],[L**4n,["Y2"]]]);
function R(kap){const [f0,f1,f2,f3]=f,B=y1*y1;
return form(f3*B,[
[16n*kap*((f3-2n*f0)*B+2n*f2*y0*y0),[]],
[16n*kap*((6n*f3-2n*f1)*B+4n*f2*y0*y1),["x37"]],
[-32n*kap*f2,["Y2"]],
[32n*kap*B,["inputF6"]]
]);}
function makeRow(coords,name,terms){const idx=new Map(coords.map((n,i)=>[n,i+1]));let g=terms.reduce((d,[c])=>gcd(d,BigInt(c)),0n);
return {name,terms:terms.filter(([c])=>BigInt(c)!==0n).map(([c,ns=[]])=>({coefficient:String(BigInt(c)/g),parameterPower:0,monomial:ns.map(n=>{if(!idx.has(n))throw Error(n);return idx.get(n)}).sort((a,b)=>a-b)}))};}
function twist(parent,amp,withGrowth){
 const old=build(parent,amp),coordinates=old.coordinates.filter(n=>withGrowth||!n.startsWith("growth_")).concat(["inputF6"]);
 const idx=new Map(coordinates.map((n,i)=>[n,i+1]));
 const residuals=old.residuals.filter(q=>withGrowth||!q.name.startsWith("growth.")).map(q=>({name:q.name==="F"?"inputF6":q.name,terms:q.terms.map(t=>({...t,monomial:t.monomial.map(i=>{let n=old.coordinates[i-1];if(q.name==="F"&&n==="F")n="inputF6";if(!idx.has(n))throw Error(n);return idx.get(n)}).sort((a,b)=>a-b)}))}));
 residuals.push(makeRow(coordinates,"inputFproduct",[[J.den,["F"]],...J.terms.map(([c,ns])=>[-c,["inputF6",...ns]])]));
 const width=(withGrowth?97:87)+amp,rows=(withGrowth?81:73)+amp;
 if(coordinates.length!==width||idx.size!==width||residuals.length!==rows)throw Error("shape");
 return {variables:width,input:1,parameter:"C=193^N, sufficiently large positive even N; sparse exceptions, not a defining polynomial",coordinates,residuals};
}
function semilocal(parent,amp,kap){
 if(typeof kap!=="bigint"||kap<=0n||kap%8n!==7n)throw Error("kappa must be positive and 7 mod 8");
 const sys=twist(parent,amp,false),coordinates=sys.coordinates.concat(["semi_K","semi_T","semi_P","semi_Z","semi_p","semi_q","semi_X","semi_U","semi_V"]),residuals=sys.residuals.slice();
 const rf=R(kap),rr=(n,sgn)=>rf.terms.map(([c,ns])=>[BigInt(sgn)*c,n?[...ns,n]:ns]);
 const row=(name,ts)=>residuals.push(makeRow(coordinates,name,ts));
 // R=16*kappa*(1+6 X^2+2 X^6), affine in inputF6,Y2,x37.
 // Reuse existing Z_ab, independent of the later cover/weight choices.
 row("semi.K",[...rr("semi_K",1),[-rf.den,["Z_ab","Z_ab"]]]);
 row("semi.T",[[1,["semi_T"]],[-1,["semi_T","semi_K"]],[-1]]);
 row("semi.P",[...rr("semi_P",1),[-rf.den,["semi_p","semi_p"]]]);
 row("semi.Z",[...rr("semi_Z",1),[-rf.den,["semi_q","semi_q"]]]);
 row("semi.X",[[1,["semi_X"]],[-1],[1,["semi_P","semi_Z"]]]);
 row("semi.UV",[[rf.den,["semi_U","semi_V"]],[-rf.den,["semi_T","semi_T"]],...rr(null,1)]);
 row("semi.ratio",[[1,["semi_X","semi_U"]],[1,["semi_P","semi_U"]],[-1,["semi_Z","semi_U"]],[-1,["semi_X","semi_V"]],[1,["semi_P","semi_V"]],[-1,["semi_Z","semi_V"]]]);
 if(coordinates.length!==96+amp||residuals.length!==80+amp)throw Error("semilocal shape");
 return {...sys,variables:coordinates.length,parameter:sys.parameter+"; exact semilocal kappa="+kap,coordinates,residuals};
}
const cases=[[6,false],[20,false],[9,true],[10,true]];
function all(parent,kap){return [...cases.map(([amp,withGrowth])=>({key:(withGrowth?"joint-":"sparse-")+((withGrowth?97:87)+amp),amp,withGrowth,sys:twist(parent,amp,withGrowth)})),...[6,11].map(amp=>({key:"semilocal-"+(96+amp),amp,kappa:String(kap),sys:semilocal(parent,amp,kap)}))];}

const N=Number(process.argv[2]||20),kap=BigInt(process.argv[3]||1055);
if(!Number.isSafeInteger(N)||N<2||N%2)throw Error("positive even N required");
for(const {key,sys,...rest} of all(JSON.parse(src),kap)){
 console.log(JSON.stringify({key,...rest,...expand(sys,N)},null,2));
 if(process.argv.includes("--write"))fs.writeFileSync(fileURLToPath(new URL("./system-"+key+".json",import.meta.url)),JSON.stringify(sys,null,2)+"\n");
}
