// Exact marker, contact and polarization checks; not a proof of the inherited prime supplier.
const H=101n**4n,M=17n**2n*41n**2n;
let count=0;
for(const [p,q,sgn,r] of [[17n,41n,-1n,13448n],[41n,17n,1n,2890n]])for(let i=0n;i<21n;i++){
 const m=r+i*M,N=10201n*H**2n+sgn*528n*m*m;
 if(!(m>0n&&m<H&&N%p===0n&&N%(p*p)!==0n&&N%q!==0n))throw Error("marker");count++;
}
let checks=0;
for(let x=-20;x<=20;x++)for(let y=-20;y<=20;y++)for(let z=-20;z<=20;z++){
 const k=(x+y)**2;
 if(((x-y)**2===k-4*z)!==(x*y===z))throw Error("polarization");checks++;
}
console.log(JSON.stringify({markers:count,polarization_fixtures:checks,lastM:String(13448n+20n*M),lastN:String(2890n+20n*M)},null,2));
