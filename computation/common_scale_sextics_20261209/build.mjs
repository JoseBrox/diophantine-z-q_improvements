#!/usr/bin/env node
import fs from 'node:fs';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
import assert from 'node:assert/strict';
const here=path.dirname(fileURLToPath(import.meta.url));
function build(s){
 const o=s.variables===41?28:30,t=o-1,c=o+7;
 assert([41,43].includes(s.variables));
 let rr=s.residuals.filter(x=>!x.name.startsWith('projective.'));
 assert.equal(s.residuals.length-rr.length,4);
 const ren=i=>{if(i<o)return i;if(i>=o+6)return i-1;throw Error('unexpected deleted pole consumer '+i)};
 rr=rr.map(row=>({name:row.name,terms:row.terms.map(t=>({...t,monomial:t.monomial.map(ren)}))}));
 const [U,V,W,p,q]=[o,o+1,o+2,o+3,o+4],cc=ren(c);
 const mk=(name,arr)=>({name,terms:arr.map(([k,m])=>({coefficient:String(k),parameterPower:0,monomial:m.sort((a,b)=>a-b)}))});
 rr.push(mk('commonScale.product',[[1,[V,W]],[-1,[t,t]],[7,[cc]]]),
 mk('commonScale.first',[[1,[U,U]],[-1,[V,V]],[-7,[cc,p,p]]]),
 mk('commonScale.second',[[1,[U,U]],[-1,[W,W]],[-7,[cc,q,q]]]));
 return {...s,variables:s.variables-1,regime:s.variables===41?"conditional on Alpöge's":"ordinary abc",residuals:rr};
}
function census(s,B){
 let a=new Map(),b=new Map();
 for(const row of s.residuals){
  const tt=row.terms.map(t=>[t.monomial,BigInt(t.coefficient)*BigInt(B)**BigInt(t.parameterPower)]);
  assert(tt.every(([m])=>m.length<=3));
  for(let i=0;i<tt.length;i++)for(let j=i;j<tt.length;j++){const [m,v]=tt[i],[n,w]=tt[j],k=m.concat(n).sort((a,b)=>a-b).join(',');a.set(k,(a.get(k)||0n)+(i===j?1n:2n)*v*w)}
  for(const [m,v] of tt)for(const [n,w] of tt){const k=m.concat(n).sort((a,b)=>a-b).join(',');b.set(k,(b.get(k)||0n)+v*w)}
 }
 for(const k of new Set([...a.keys(),...b.keys()]))assert.equal(a.get(k)||0n,b.get(k)||0n);
 const nz=[...a].filter(([k,v])=>v!==0n),support=new Set(nz.flatMap(([k])=>k?k.split(',').map(Number):[]));
 const out={B,degree:Math.max(...nz.map(([k])=>k?k.split(',').length:0)),monomials:nz.length,support:support.size,max_bits:Math.max(...nz.map(([k,v])=>(v<0n?-v:v).toString(2).length)),X4:Number(a.get('1,1,1,1'))};
 assert.equal(out.degree,6);assert.equal(out.support,s.variables);assert.equal(out.X4,1);assert.equal(out.max_bits,25);assert.equal(out.monomials,s.variables===40?1125:1127);
 return out;
}
const args=process.argv.slice(2),write=args.includes('--write');
const systems=args.filter(x=>x!=='--write').map(p=>build(JSON.parse(fs.readFileSync(p,'utf8'))));
assert.deepEqual(systems.map(s=>s.variables),[42,40]);
const receipt=systems.map(n=>({variables:n.variables,rows:n.residuals.length,quadratic:n.residuals.filter(r=>Math.max(...r.terms.map(t=>t.monomial.length))<=2).length,cubic:n.residuals.filter(r=>Math.max(...r.terms.map(t=>t.monomial.length))===3).length,fixtures:[1,9,65,257].map(B=>census(n,B))}));
for(const s of systems){const p=path.join(here,'system-'+s.variables+'.json');if(write)fs.writeFileSync(p,JSON.stringify(s,null,2)+'\n');else assert.deepEqual(s,JSON.parse(fs.readFileSync(p,'utf8')));}
const p=path.join(here,'census.json');if(write)fs.writeFileSync(p,JSON.stringify(receipt,null,2)+'\n');else assert.deepEqual(receipt,JSON.parse(fs.readFileSync(p,'utf8')));
console.log(JSON.stringify(receipt,null,2));
