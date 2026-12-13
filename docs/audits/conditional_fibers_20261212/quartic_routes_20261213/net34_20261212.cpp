#include <bits/stdc++.h>
using namespace std;
struct Vec {
 int x,y,z;
 bool operator<(Vec const &b)const {return tie(x,y,z)<tie(b.x,b.y,b.z);}
 bool any()const{return x||y||z;}
 int dot(Vec b)const{return x*b.x+y*b.y+z*b.z;}
 Vec cross(Vec b)const{return {y*b.z-z*b.y,z*b.x-x*b.z,x*b.y-y*b.x};}
};
ostream&operator<<(ostream&o,Vec a){return o<<"["<<a.x<<","<<a.y<<","<<a.z<<"]";}
struct Basis{
 int n=0;
 Vec a{},b{},c{};
 bool add(Vec v){
  if(!v.any()||n==3)return false;
  if(n==0){a=v;++n;return true;}
  if(n==1){Vec t=a.cross(v);if(t.any()){c=t;b=v;++n;return true;}return false;}
  if(c.dot(v)){++n;return true;}return false;
 }
 vector<Vec> orth()const {
  if(n==3)return {};
  if(n==2)return {c};
  if(n==0)return {{1,0,0},{0,1,0},{0,0,1}};
  if(a.x)return {{-a.y,a.x,0},{-a.z,0,a.x}};
  if(a.y)return {{1,0,0},{0,-a.z,a.y}};
  return {{1,0,0},{0,1,0}};
 }
};
struct Term {int i,j,k; Vec v;};
Vec term(int alg,Vec a,Vec b){
 int t=a.x*b.x,u=a.y*b.y,z=a.z*b.z,c=a.x*b.y+a.y*b.x,e=a.y*b.z+a.z*b.y;
 if(alg==0)return {2*z-2*t,2*z-2*u,-c};
 if(alg==1)return {5*t+2*c-2*z,-t+u,-z+t+u+c};
 return {3*t-e,-2*t+u,-z+t};
}
Vec termodd(int alg,Vec a,Vec b){
 int x=a.x*b.x,y=a.y*b.y;
 if(alg==0)return {-2*x,-2*y,0};
 if(alg==1)return {2*x-3*y,-x+y,0};
 return {x-y,y-2*x,0};
}
bool solve(int alg,array<Vec,5> const&M,int ndup=2){
 vector<Term> T;
 for(int i=0;i<5;i++)for(int j=0;j<=i;j++)if((i<2)==(j<2)){
  Vec v=i<2?termodd(alg,M[i],M[j]):term(alg,M[i],M[j]);
  if(v.any())T.push_back({i,j,(i<2)?2:1,v});
 }
 T.push_back({5,5,0,{0,0,1}});
 int N=T.size(),NN=(1<<N)-1;
 vector<vector<Vec>> P(NN+1);
 for(int m=0;m<=NN;m++){
  Basis b;for(int i=0;i<N;i++)if(!(m&(1<<i)))b.add(T[i].v);
  P[m]=b.orth();
 }
 for(int d0=0;d0<5;d0++)for(int d1=(ndup==1?5:d0);d1<(ndup==1?6:5);d1++){
  int dup[6]={};
  dup[d0]++;if(d1<5)dup[d1]++;
  int len[20];
  for(int i=0;i<N;i++)len[i]=dup[T[i].i]+dup[T[i].j];
  for(int mask=0;mask<1024;mask++){
   int w[6]={};
   for(int i=0;i<5;i++)w[i]=((mask>>(2*i))&3)-2;
   int J[20]={};
   for(int i=0;i<N;i++){
    auto a=T[i];int j=8-a.k-w[a.i]-w[a.j];
    J[j]|=1<<i;
    if(len[i]>0) J[j+1]|=1<<i;
    if(len[i]>1) J[j+2]|=1<<i;
    if(len[i]>2) J[j+3]|=1<<i;
    if(len[i]>3) J[j+4]|=1<<i;
   }
   if(P[J[8]].empty())continue;
   Basis B;for(int j=3;j<=16;j++)for(auto v:P[J[j]])B.add(v);
   if(B.n<3)continue;
   cout<<"SOL "<<alg<<" ";
   for(auto m:M)cout<<m<<" "; cout<<" dup "<<d0<<" "<<d1<<" w ";
   for(int i=0;i<5;i++)cout<<w[i]<<" ";cout<<"rows ";
   for(int j=3;j<=16;j++)for(auto v:P[J[j]])cout<<"("<<j-8<<","<<v<<") ";
   cout<<endl;return true;
  }
 }
 return false;
}
int main(int argc,char**argv){
 int bound=argc>1?atoi(argv[1]):1;
 vector<Vec> V,W; Vec zero{};
 for(int x=0;x<=bound;x++)for(int y=-bound;y<=bound;y++)for(int z=-bound;z<=bound;z++){
  Vec a{x,y,z}; if(zero<a&&gcd(x,gcd(y,z))==1){V.push_back(a);if(!z)W.push_back(a);}
 }
 for(int alg=0;alg<3;alg++){
  int n=0;
  for(auto a:V)for(auto b:V)if(a<b)for(auto c:V)if(b<c&&a.cross(b).dot(c))
  for(auto d:W)for(auto e:W)if(d<e&&d.cross(e).any()){
   ++n;if(solve(alg,{d,e,a,b,c}))return 0;
  }
  cout<<"DONE "<<alg<<" "<<n<<endl;
 }
}
