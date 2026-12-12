#include <algorithm>
#include <array>
#include <cmath>
#include <iostream>
#include <vector>
#include <string>
using namespace std;
string alphabet="absjyckD";
void terms(vector<string>&out,const string&allowed,int maxd,string prefix="",int pos=0){
 out.push_back(prefix);
 if((int)prefix.size()==maxd)return;
 for(int k=pos;k<(int)allowed.size();k++)terms(out,allowed,maxd,prefix+allowed[k],k);
}
struct Row{
 int d,a,b,s,j,y,c,k,w;
 int val(const string&m)const{
  int v=0;
  for(char h:m){
   switch(h){case 'a':v+=a;break;case 'b':v+=b;break;case 's':v+=s;break;
    case 'j':v+=j;break;case 'y':v+=y;break;case 'k':v+=k;break;case 'c':v+=c;break;
    case 'D':v+=-2*d;break;default:abort();}
  }
  return v;
 }
};
int gauge,mode,depth,width,extend,test;
int hits,maxhits;
vector<Row> bad,good;
vector<string> ds,hs,ts;
Row raw(int d,int o,int j,int y,int c,int k,int w){
 int s=0;
 if(gauge==1)s=j-o;
 if(gauge==2)s=y-o;
 if(gauge==3)s=-o;
 if(gauge==4)s=c-o;
 if(gauge==5)s=k-o;
 return Row{d,s+o,s+1-o,s,j,y,c,k,w};
}
void setup(){
 terms(ds,"absjy",2);ds.push_back("D");
 terms(hs,extend?"absjyck":"absjy",4);
 terms(ts,extend?"absjyck":"absjy",3);
 for(int o:{0,1})for(int d:{1,2,6,45}){
  int j=0,y=-d,c=d,k=d,w=0;
  if(mode==0)w=-d;
  if(mode==1)w=0;
  if(mode==2)j=1,w=-d;
  if(mode==3)j=2,w=-d;
  if(mode==4)j=d,w=-d;
  if(mode==5)j=o,w=-d;
  if(mode==6)j=1-o,w=-d;
  if(mode==7)j=1+o,w=-d;
  if(mode==8)j=2-o,w=-d;
  good.push_back(raw(d,o,j,y,c,k,w));
 }
 for(int d=0;d<=depth;d++)for(int o:{0,1})for(int j=-depth;j<=width;j++)
 for(int y=-d;y<=width;y++)for(int c=-depth;c<=width;c++)for(int k=-depth;k<=width;k++){
  if(c<min(-d,k)&&j!=c)continue;
  if(k<min(-d,c)&&j!=k)continue;
  if(min(c,k)<j && min(c,k)<-d && c!=k)continue;
  if(test==1 && min({-d,c,k})>j)continue;
  if(test==3&&d>0&&min(c,k)<-d)continue;
  if(d==0 && test==2 && min(c,k)<0)continue;
  if(d==0)bad.push_back(raw(d,o,j,y,c,k,0));
  else{
   bad.push_back(raw(d,o,j,y,c,k,-2*d));
   if(j<=-d || min(c,k)<=-d)bad.push_back(raw(d,o,j,y,c,k,1-2*d));
  }
 }
 stable_sort(bad.begin(),bad.end(),[](auto p,auto q){
   auto score=[](auto r){return abs(r.y)+abs(r.j)+abs(r.c)+abs(r.k)+r.d;};
   return score(p)<score(q);
 });
}
string fmt(string s){return s.empty()?"1":s;}
long long total=0;
int main(int argc,char**argv){
 gauge=argc>1?atoi(argv[1]):0;mode=argc>2?atoi(argv[2]):0;
 depth=argc>3?atoi(argv[3]):2;width=argc>4?atoi(argv[4]):2;
 extend=argc>5?atoi(argv[5]):0;test=argc>6?atoi(argv[6]):0;
 maxhits=argc>7?atoi(argv[7]):20;setup();
 cerr<<ds.size()<<" "<<hs.size()<<" "<<ts.size()<<" terms "<<bad.size()<<" bad"<<endl;
 for(int i:{0})for(int l:{0,1})for(auto h:hs)for(int e:{0,1}){
   auto rq=[&](Row p){int z=p.val(h)-p.s-(l?p.a:p.b);return z/2+(z%2>0);};
   auto vq=[&](Row p){int z=p.val(h)-p.s-(l?p.b:p.a);return z/2+(z%2>0);};
   auto rl=[&](Row p){return (i?p.a:p.b)-1+2*p.j;};
   auto rt=[&](Row p){return (i?p.a:p.b)+p.w;};
   auto vv=[&](Row p){return min((e?p.a:p.b)+2*p.k,(e?p.b:p.a)+2*p.c);};
   for(auto d:ds){
     bool goodr=true;for(auto p:good)if(min(rl(p),rt(p))<rq(p)+p.val(d)){goodr=false;break;}if(!goodr)continue;
     vector<Row> pending;
     for(auto p:bad){
       int b=rq(p)+p.val(d),x=rl(p),y=rt(p);
       bool ok=min(x,y)>=b;
       if(p.d==0 || p.w>-2*p.d)ok=x>=min(y,b);
       if(ok)pending.push_back(p);
     }
     for(auto f:ds){
       bool goodv=true;for(auto p:good)if(vv(p)<vq(p)+p.val(f)){goodv=false;break;}if(!goodv)continue;
       for(auto t:ts){
        bool okt=true;for(auto p:good)if(p.val(t)<vq(p)+p.val(f)){okt=false;break;}if(!okt)continue;
        total++;
        bool ok=true;
        for(auto p:pending){
          int b=vq(p)+p.val(f),x=vv(p),y=p.val(t);
          if(x==y||min(x,y)>=b){ok=false;break;}
        }
        if(ok){
          cout<<"candidate "<<gauge<<" "<<mode<<" "<<i<<" "<<l<<" "<<e<<" "<<fmt(h)<<" "<<fmt(d)<<" "<<fmt(f)<<" "<<fmt(t)<<endl;
          if(++hits>=maxhits)return 0;
        }
       }
     }
   }
 }
 cerr<<total<<" systems "<<hits<<" hits"<<endl;
}
