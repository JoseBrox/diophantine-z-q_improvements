#include <algorithm>
#include <array>
#include <cstdlib>
#include <iostream>
#include <vector>
using namespace std;
#ifndef P
#define P 5
#endif
constexpr int p=P,q=P*P;
int add0[q][q],mul0[q][q],neg0[q],inv0[q],bar0[q];
using V=array<int,3>;
using R=array<int,8>;
int add(int a,int b){return add0[a][b];}
int mul(int a,int b){return mul0[a][b];}
int neg(int a){return neg0[a];}
int sub(int a,int b){return add(a,neg(b));}
int bar(int a){return bar0[a];}
V operator +(V a,V b){return {add(a[0],b[0]),add(a[1],b[1]),add(a[2],b[2])};}
V operator -(V a){return {neg(a[0]),neg(a[1]),neg(a[2])};}
V operator *(int r,V v){return {mul(r,v[0]),mul(r,v[1]),mul(r,v[2])};}
V bar(V v){return {bar(v[0]),bar(v[1]),bar(v[2])};}
int det(V a,V b,V c){
 return add(add(mul(a[0],sub(mul(b[1],c[2]),mul(b[2],c[1]))),
                mul(a[1],sub(mul(b[2],c[0]),mul(b[0],c[2])))),
            mul(a[2],sub(mul(b[0],c[1]),mul(b[1],c[0]))));
}
void init(){
 for(int i=0;i<q;i++){
  int x=i%p,y=i/p;
  neg0[i]=(-x+p)%p+p*((-y+p)%p);
  bar0[i]=x+p*((-y+p)%p);
  for(int j=0;j<q;j++){
   int u=j%p,v=j/p;
   add0[i][j]=(x+u)%p+p*((y+v)%p);
   mul0[i][j]=(x*u+2*y*v)%p+p*((x*v+y*u)%p);
   if(mul0[i][j]==1)inv0[i]=j;
  }
  if(i&&!inv0[i])abort();
 }
}
struct Rule{
 V ref[3],mov[3];
 R kernel(int i,int k,int j,int l,bool &ok,bool &sing)const{
   V A=ref[i],B=bar(ref[k]),U=mov[j],W=bar(mov[l]);
   int x=det(B,U,W), y=neg(det(A,U,W)), z=det(A,B,W), t=neg(det(A,B,U));
   sing=x==0&&y==0&&z==0&&t==0;
   bool same=mul(z,y)==mul(t,x);
   int f=(l?1:0)-(j?1:0);
   int g=k-i;
   ok=x&&y&&z&&t;
   if(g==0&&f==0)ok&=!same;
   else if(g==0||f==0)ok&=same;
   else ok&=same&&mul((g+p)%p,z)==mul((f+p)%p,x);
   int c[3][2]={{1,0},{0,1},{p-1,p-1}};
   R out={};
   for(int a:{0,1}){
    out[a]=mul(c[i][a],x);out[a+2]=mul(c[k][a],y);
    out[a+4]=mul(c[j][a],z);out[a+6]=mul(c[l][a],t);
   }
   return out;
 }
 bool possible()const{
   bool ok,sg;
   kernel(0,1,0,1,ok,sg);
   if(!ok)return false;
   int count1=1,count2=1;
   for(int l:{0,2}){kernel(0,1,0,l,ok,sg);count1+=int(ok||sg);}
   if(count1<2)return false;
   for(int j:{1,2}){kernel(0,1,j,1,ok,sg);count2+=int(ok||sg);}
   return count2>=2;
 }
 bool test(){
   R rows[8]={};
   bool ok,sg;
   R tar=kernel(0,1,0,1,ok,sg);
   auto insert=[&](R current,bool write){
      for(int i=0;i<8;i++)if(current[i]){
        if(!rows[i][i]){
          if(write){int v=inv0[current[i]];for(int j=i;j<8;j++)rows[i][j]=mul(v,current[j]);}
          return true;
        }
        int v=current[i];
        for(int j=i;j<8;j++)current[j]=sub(current[j],mul(v,rows[i][j]));
      }
      return false;
   };
   for(int i:{0,1,2})for(int j:{0,1,2})for(int l:{0,1,2}){
     R r=kernel(i,1,j,l,ok,sg);
     if(!ok&&!sg)insert(r,true);
     r=kernel(1,i,j,l,ok,sg);
     if(!ok&&!sg)insert(r,true);
     if(!insert(tar,false))return false;
   }
   return true;
 }
};
vector<pair<V,V>> systems;
void make(){
 for(int i=0;i<4;i++)for(int j=i+1;j<4;j++){
   int c=0;for(int k=0;k<4;k++)if(k!=i&&k!=j)c+=int(k>i)+int(k>j);
   int count=1;for(int k=0;k<c;k++)count*=p;
   for(int m=0;m<count;m++){
    V cols[4]={};int n=m;
    cols[i][0]=1;cols[j][1]=1;
    for(int k=0;k<4;k++)if(k!=i&&k!=j){
      if(k>i)cols[k][0]=n%p,n/=p;
      if(k>j)cols[k][1]=n%p,n/=p;
    }
    V U=cols[0]+p*cols[1],V0=cols[2]+p*cols[3];
    systems.push_back({U,V0});
   }
 }
}
int main(int argc,char**argv){
 init();make();
 long long scanned=0,cand=0,passed=0;
 int start=argc>1?atoi(argv[1]):0, end=argc>2?atoi(argv[2]):systems.size();
 int maxpassed=argc>3?atoi(argv[3]):20;
 for(int k=start;k<end;k++){
   auto [U,W]=systems[k];
   int passed0=0;
   for(int m=0;m<(p+1)*q;m++){
     int Bz=m/q==p?p:1+p*(m/q);
     V B={mul(p,m%p),mul(p,m/p%p),Bz};
     for(int lam=1;lam<q;lam++){
       if(mul(lam,bar(lam))==1)continue;
       V A=-(U+lam*bar(B+W));
       Rule r; r.ref[0]=A;r.ref[1]=B;r.ref[2]=-(A+B);r.mov[0]=U;r.mov[1]=W;r.mov[2]=-(U+W);
       scanned++;
       if(!r.possible())continue;
       cand++;
       if(!r.test())continue;
       passed++;
       if(passed0++<maxpassed){
         cout<<k<<" "<<lam<<" ";
         for(auto t:{U,W,A,B})cout<<t[0]<<","<<t[1]<<","<<t[2]<<" ";
         cout<<endl;
       }
     }
   }
   if(k%10==0)cerr<<"step "<<k<<" "<<scanned<<" "<<cand<<" "<<passed<<endl;
 }
 cerr<<"scanned "<<scanned<<" possible "<<cand<<" weak "<<passed<<endl;
}
