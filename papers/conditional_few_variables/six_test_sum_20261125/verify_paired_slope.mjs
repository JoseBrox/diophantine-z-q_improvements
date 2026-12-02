// Exact valuation-profile and weighted-degree checks.
const P=89,Q=96;
const tests=[[8,2,1],[10,6,1],[2,0,2],[6,4,2]];
const weights=tests.map(([n,d,m])=>Math.max(Q+m*d,P+m*n));
const W=weights.reduce((x,y)=>x+y,0)+Math.max(P+12,Q);
const J=2*W,K=Q+J,rad=Math.max(2*K,P+Q+2*J)+2*Math.max(2*Q+4,2*P);
const q=Math.ceil(rad/2),env=2*Math.ceil(rad/4),guard=8+P+Q,sep=Math.max(q,env)+18;
const degree=1+128*(1+guard+sep);
const ck=(b,msg)=>{if(!b)throw Error(msg)};
ck(JSON.stringify(weights)==="[98,102,96,104]"&&W===501&&J===1002&&K===1098&&rad===2588&&q===1294&&degree===192769,"ledger");
let profiles=0,passing=0;
// v(f)=positive even: formal; negative even: T0; zero: unit.
// The slope valuation when f has nonzero valuation is -abs(v(f))/2.
const types=[];
for(let f=-12;f<=12;f+=2)if(f)types.push({f,s:-Math.abs(f)/2});
else for(let s=0;s<=6;s++)types.push({f,s});
for(let mu=1;mu<=13;mu+=2)for(let e=-8;e<=8;e++)for(let b=-16;b<=8;b++){
 if(e!==0&&b!==Math.min(0,2*e))continue;
 if(e===0&&b<0)continue;
 if(2*(mu-6*b)<=-mu)continue;
 const g=2*(b-e);
 for(const H of types)for(const U of types){
  // Necessary condition for positive error; zero slopes only weaken the
  // excluded mixed cases, and are handled analytically in the proof.
  const a=H.s,z=e+U.s;
  if((a<=0||z<=0)&&a!==z)continue;
  profiles++;
  if(2*(g+H.f+U.f)<=mu)continue;
  passing++;ck(H.f>0&&U.f>0,"mixed pair escaped");
 }
}
console.log(JSON.stringify({weights,W,J,K,rad,q,guard,sep,degree,profiles,passing},null,2));
