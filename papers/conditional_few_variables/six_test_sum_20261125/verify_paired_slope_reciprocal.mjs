// Guard-outside-norm weighted degree and valuation inequalities.
const P=89,Q=96,b6=12,pre=8;
const w=[[8,2,1],[10,6,1],[2,0,2],[6,4,2]].map(([n,d,m])=>Math.max(Q+m*d,P+m*n));
const W=w.reduce((x,y)=>x+y,0),J=2*W,G=Math.max(P+b6,Q),Jp=J+G,K=Math.max(Q+Jp,2*P+b6+J);
const rad=Math.max(2*K,P+Q+2*Jp)+2*Math.max(2*Q+4,2*P);
const q=Math.ceil(rad/2),env=2*Math.ceil(rad/4),guard=pre+P+Q,sep=Math.max(q,env)+18;
const degree=1+128*(1+guard+sep),ck=(x,m)=>{if(!x)throw Error(m)};
ck(W===400&&J===800&&Jp===901&&K===997&&rad===2386&&q===1193&&env===1194&&degree===179969,"degree");
let profiles=0,passes=0;
for(let mu=1;mu<=25;mu+=2)for(let w1=-30;w1<=0;w1++)for(let w2=-30;w2<=0;w2++)for(let b=-3;b<=8;b++){
 const Gv=Math.min(0,mu-6*b),max=Math.max(w1,w2);
 // If both slots are poles, trace cancellation only decreases v(D0).
 // If one is integral, or both are integral, v(D0)=0.
 for(let dv of (max===0?[0]:[max,max-1,max-4,max-16])){
   profiles++;
   if(2*(Gv+dv)<=-mu)continue;
   passes++;ck(4*b<mu&&2*max>-mu,"gate implication");
 }
}
console.log(JSON.stringify({w,W,J,G,Jp,K,rad,q,env,guard,sep,degree,profiles,passes},null,2));
