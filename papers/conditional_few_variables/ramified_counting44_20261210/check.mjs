/** Exact 44-coordinate generator and regression replay. Numerical fixtures are not certified defining anchors. */
import fs from "node:fs";
import path from "node:path";
import {fileURLToPath} from "node:url";
import crypto from "node:crypto";
function checker(src, opts={}) {
 const assert=(x,m)=>{if(!x)throw Error(m||"check failed")};
 const abs=x=>x<0n?-x:x;
 const gcd=(a,b)=>{a=abs(a);b=abs(b);while(b){[a,b]=[b,a%b]}return a};
 const rat=(a,b=1n)=>{a=BigInt(a);b=BigInt(b);assert(b!==0n);if(b<0n){a=-a;b=-b}let g=gcd(a,b);return[a/g,b/g]};
 const add=(a,b)=>rat(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),neg=a=>[-a[0],a[1]],sub=(a,b)=>add(a,neg(b)),mul=(a,b)=>rat(a[0]*b[0],a[1]*b[1]),inv=a=>rat(a[1],a[0]),div=(a,b)=>mul(a,inv(b)),pow=(a,n)=>{let b=rat(1);while(n--)b=mul(b,a);return b},eq=(a,b)=>a[0]===b[0]&&a[1]===b[1];
 function polynomial(ts){let d=new Map();for(let [m,c] of ts){let k=m.slice().sort((a,b)=>a-b).join(",");d.set(k,(d.get(k)||0n)+BigInt(c))}return new Map([...d].filter(([k,c])=>c!==0n))}
 function terms(d){return [...d].map(([k,c])=>[k? k.split(",").map(Number):[],c])}
 function pmul(a,b){return polynomial(terms(a).flatMap(([m,c])=>terms(b).map(([n,d])=>[m.concat(n),c*d])))}
 function row(name,d){return{name,terms:terms(d).sort(([a],[b])=>a.join(",").localeCompare(b.join(","))).map(([monomial,c])=>({parameterPower:0,monomial,coefficient:String(c)}))}}
 const parse=r=>polynomial(r.terms.map(t=>[t.monomial,BigInt(t.coefficient)]));
 const P=(m,c=1n)=>polynomial([[m,c]]);
 const X=40,Y=41,T=42,V1=43,V2=44,u=39;
 const left=(opts.left||[1,4,7,8]).map(BigInt),right=(opts.right||[2,3,5,9]).map(BigInt);
 assert(src.variables===47&&src.residuals.length===37);
 assert(new Set(left.map(String)).size===4&&new Set(right.map(String)).size===4&&left.length===4&&right.length===4);
 let coeffFixtures=0,monomials=[];
 function build(B,shift){
   let rows=[],removed=0;
   for(let r of src.residuals){
     if(r.name.startsWith("contact.")){removed++;continue}
     if(r.name==="height.linearTrace"){
       let den=B[1]*shift[1]/gcd(B[1],shift[1]),ts=[[[X],den],[[Y],den],[[],-32n*den],[[26],-16n*shift[0]*(den/shift[1])]];
       for(let t of r.terms){if(t.monomial.length===1&&t.monomial[0]===40){assert(t.parameterPower===0&&t.coefficient==="1");continue}
         assert(t.parameterPower===0||t.parameterPower===1);
         ts.push([t.monomial,2n*BigInt(t.coefficient)*(t.parameterPower===1?B[0]*(den/B[1]):den)])
       }
       rows.push(row(r.name,polynomial(ts)));
     }else{
       assert(r.terms.every(t=>t.parameterPower===0&&t.monomial.every(i=>i<=39)));
       rows.push(r)
     }
   }
   assert(removed===7);
   let L=left.map((a,i)=>polynomial([[[T],1n],[[X],-right[i]],[[Y],-a],[[],a*right[i]]]));
   rows.push(row("contact.sharedProduct",polynomial([[[T],1n],[[X,Y],-1n]])));
   for(let i=0;i<2;i++)rows.push(row("contact.pairProduct"+(i+1),polynomial([[[i?V2:V1],1n],...terms(pmul(L[2*i],L[2*i+1])).map(([m,c])=>[m,-c])])));
   rows.push(row("contact.directProduct",polynomial([[[u],1n],[[V1,V2],-1n]])));
   assert(rows.length===34&&rows.every(r=>r.terms.every(t=>t.monomial.length<=2)));
   assert(rows.find(r=>r.name==="shared.unit")===src.residuals.find(r=>r.name==="shared.unit"));
   return{status:"Fixture unless coefficients selected by defining proof",variables:44,input:1,parameter:null,left_roots:left.map(String),right_roots:right.map(String),anchor:B.map(String),shift:shift.map(String),residuals:rows};
 }
 const expand=(obj,ordered)=>{let all=[];for(let r of obj.residuals){let ts=terms(parse(r));for(let i=0;i<ts.length;i++)for(let j=ordered?0:i;j<ts.length;j++){let [m,c]=ts[i],[n,d]=ts[j];all.push([m.concat(n),c*d*(!ordered&&i!==j?2n:1n)])}}return polynomial(all)};
 const same=(a,b)=>a.size===b.size&&[...a].every(([k,c])=>b.get(k)===c);
 const B0=rat(...(opts.anchor||[41n,9n])),C0=rat(...(opts.shift||[241n,25n]));
 let out=build(B0,C0);
 for(let [B,C] of [[B0,C0],[rat(9),rat(8)],[rat(123457,121),rat(169,36)]]){
   let o=build(B,C),a=expand(o,false),b=expand(o,true);assert(same(a,b));
   let support=new Set(terms(a).flatMap(([m,c])=>m));
   assert(support.size===44&&Math.max(...support)===44&&a.get("1,1,1,1")===1n&&Math.max(...terms(a).map(([m,c])=>m.length))===4);
   monomials.push(a.size);coeffFixtures++;
 }
 let contactRows=out.residuals.filter(r=>r.name.startsWith("contact."));
 const evaluate=(r,v)=>r.terms.reduce((s,t)=>add(s,t.monomial.reduce((a,j)=>mul(a,v[j]),rat(t.coefficient))),rat(0));
 const product=(a)=>a.reduce(mul,rat(1));
 const evalroots=(roots,x)=>product(roots.map(a=>sub(x,rat(a))));
 function contact(x,y){let A=evalroots(left,x),B=evalroots(right,y);if(!A[0]||!B[0])return null;let l=left.map((a,i)=>mul(sub(x,rat(a)),sub(y,rat(right[i])))),up=mul(A,B);
 let v={38:inv(up),39:up,40:x,41:y,42:mul(x,y),43:mul(l[0],l[1]),44:mul(l[2],l[3])};
 assert(contactRows.every(r=>evaluate(r,v)[0]===0n));return{A,B,u:up,c:inv(up)}}
 function vp(q,p){let [a,b]=q;assert(a!==0n);let v=0;while(a%p===0n){a/=p;v++}while(b%p===0n){b/=p;v--}return v}
 let lifts=0,valuations=0,negativeOdd=0,deep=0;
 const primes=[3n,5n,7n,11n,13n,17n,19n,23n,29n,31n,37n,41n,43n,47n];
 for(let an=-9;an<=9;an++)for(let ad=1;ad<=6;ad++)for(let zn=-12;zn<=12;zn++){
   let a=rat(an,ad),z=rat(zn,5),x=sub(a,z),y=add(a,z),v=contact(x,y);if(!v)continue;lifts++;
   let M=sub(a,rat(16));
   for(let p of primes){
     let w=vp(v.u,p),e=vp(v.c,p),mp=M[0]===0n?999:vp(M,p);
     assert(w===-e&&((w>0&&w%2!==0)===(e<0&&e%2!==0)));
     if(w<0&&w%2!==0){assert(mp<0);negativeOdd++}
     let ram=w%2!==0,disc=ram?1:0,count=mp<0?(ram?1:2):0;
     assert(disc+count<=(mp<0?2:0)+(w>0&&ram?1:0));
     valuations++;
   }
 }
 for(let a of [rat(25,3),rat(41,5)])for(let p of [2n,7n,11n])for(let n=6;n<=10;n++){
   let z=rat(1,p**BigInt(n)),v=contact(sub(a,z),add(a,z));assert(v&&vp(v.c,p)===8*n);
   let unit=mul(v.c,pow(z,8)),mod=p===2n?8n:p;
   assert(unit[1]%p!==0n&&(unit[0]-unit[1])%mod===0n);deep++
 }
 // Degree-one pole valuation and local gcd-charge ledger on abstract
 // integer valuation profiles (half-log weights).
 let profiles=0;
 for(let d=1;d<=12;d++)for(let q=-8;q<=8;q++)for(let inp=0;inp<2;inp++)for(let anc=0;anc<2;anc++){
   let w=-d*q,ram=w%2!==0,lost=w<0&&ram,disc=ram?1:0,count=ram?1:2,
     retained=w>0&&ram?1:0,gcdCharge=inp||anc?0:count,oddTrace=!inp&&!anc&&d%2===1?1:0;
   if(lost)assert(d%2===1);
   assert(disc+count-gcdCharge<=retained+(inp||anc?2:0)+oddTrace);profiles++
 }
 let eta=rat(1,1000),ik=rat(1,10000),loss=rat(51,200),err=rat(1,100);
 let hm=sub(sub(sub(rat(8,25),loss),err),mul(rat(2),mul(add(rat(1),eta),ik)));
 let um=sub(sub(sub(rat(2),loss),err),mul(rat(2),mul(eta,ik)));
 assert(sub(hm,rat(1,20))[0]>0n&&sub(um,rat(17,10))[0]>0n);
 assert(eq(sub(mul(rat(96,100),rat(239,100)),add(rat(102,100),rat(5,4))),rat(61,2500)));
 return {out,summary:{coefficientFixtures:coeffFixtures,variables:44,quadrics:34,monomials,lifts,valuations,negativeOdd,deep,degreeOneProfiles:profiles,highRatioMargin:"61/2500"}}
}
const here=path.dirname(fileURLToPath(import.meta.url));
const raw=fs.readFileSync(path.join(here,"../square_ratio_contacts_20261209/source-system-47.json"));
if(crypto.createHash("sha256").update(raw).digest("hex")!=="1e4f38193e2bdd1801b2c6413a3088ebf735d37caf499000b0d4920df7e70586")throw Error("parent hash");
const args=process.argv.slice(2),opts={};
for(let i=0;i<args.length;i++){
 if(args[i]==="--left"||args[i]==="--right"){opts[args[i].slice(2)]=args.slice(i+1,i+5);i+=4}
 else if(args[i]==="--anchor"||args[i]==="--shift"){const a=args[++i].split("/");opts[args[i-1].slice(2)]=a.length===1?[a[0],"1"]:a}
 else if(args[i]==="--write")opts.write=args[++i];
 else throw Error("unknown argument "+args[i]);
}
const r=checker(JSON.parse(raw.toString("utf8")),opts);
console.log(JSON.stringify(r.summary,null,2));
if(opts.write)fs.writeFileSync(opts.write,JSON.stringify(r.out,null,2)+"\n");
console.log("PASS: exact algebra and finite valuation regressions; no defining coefficient evaluation or conjecture verification.");
