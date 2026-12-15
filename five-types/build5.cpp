// Five types, ten goods, four agents. Untrusted decision-tree builder.
// g++ -O3 -std=c++20 build5.cpp -o build5 && ./build5 33211 3 33211.bin
#include <algorithm>
#include <array>
#include <bit>
#include <chrono>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <iostream>
#include <map>
#include <numeric>
#include <set>
#include <stdexcept>
#include <string>
#include <tuple>
#include <vector>
using namespace std;
using I=long long;
constexpr int K=5, N=4;
using V=array<I,K>;
using A=array<V,N>;
using R=array<int,N>;
using B=unsigned char;
using Mask=vector<B>;
using Part=array<int,N>;
using U=uint32_t;
struct Cone {vector<V> ray,face; Mask ok,cen;};
V ms; int k; FILE* f;
vector<V> goods;
vector<Part> parts;
vector<R> perms;
U match_table[65536], options[N][16];
vector<Cone> cones;
vector<vector<int>> maps;
vector<V> rankings;
map<V,Mask> memo;
long nodes=0, leaves=0, visits=0, roots=0, misses=0, depthMax=0; 
auto t0=chrono::steady_clock::now();
double elapsed(){return chrono::duration<double>(chrono::steady_clock::now()-t0).count();}
void report(){cerr<<"roots "<<roots<<" leaves "<<leaves<<" depth "<<depthMax<<" hits "<<visits<<" miss "<<misses<<" elapsed "<<elapsed()<<"\n";}
I dot(const V&x,const V&y){I n=0;for(int i=0;i<K;i++)n+=x[i]*y[i];return n;}
V prim(V x){I g=0; for(auto v:x)g=gcd(g,v);if(g>1)for(I&v:x)v/=g;return x;}
int cardinal(const V&x){return accumulate(x.begin(),x.end(),0);}
void build_parts(){
  map<V,int> id;
  auto column=[&](const V& x){
    auto it=id.find(x);if(it!=id.end())return it->second;
    int j=goods.size();goods.push_back(x);id[x]=j;return j;};
  A a{};
  auto rec=[&](auto&& self,int j)->void{
    if(j==K){
      if(!cardinal(a[0])||!is_sorted(a.begin(),a.end()))return;
      Part p;for(int i=0;i<N;i++)p[i]=column(a[i]);parts.push_back(p);
    }else {
      for(int u=0;u<=ms[j];u++)for(int v=0;v<=ms[j]-u;v++)
        for(int w=0;w<=ms[j]-u-v;w++){
          a[0][j]=u;a[1][j]=v;a[2][j]=w;a[3][j]=ms[j]-u-v-w;
          self(self,j+1);
        }
    }
  };
  rec(rec,0);
  auto rank=[](const Part&p){
    int sc=0;
    for(int b:p){int sz=cardinal(goods[b]);sc+=sz*sz*100+dot(goods[b],goods[b]);}
    return sc;};
  stable_sort(parts.begin(),parts.end(),[&](const Part&x,const Part&y){return rank(x)<rank(y);});
  R p{0,1,2,3};
  do{
    int j=perms.size();perms.push_back(p);
    for(int role=0;role<4;role++)for(int val=0;val<16;val++)
      if(val&(1<<p[role]))options[role][val]|=1u<<j;
  }while(next_permutation(p.begin(),p.end()));
  for(int i=0;i<65536;i++)match_table[i]=options[0][i&15]&options[1][(i>>4)&15]&options[2][(i>>8)&15]&options[3][i>>12];
}
const Mask& choices(const V&v){
  ++visits;auto it=memo.find(v);if(it!=memo.end())return it->second;
  ++misses;
  if(memo.size()>500000000/(parts.size()+128))memo.clear();
  vector<I> val(goods.size()),trim(goods.size());
  for(size_t i=0;i<goods.size();i++){
    I y=1LL<<50;
    for(int g=0;g<K;g++)if(goods[i][g])y=min(y,v[g]);
    val[i]=dot(goods[i],v); trim[i]=val[i]-y;
  }
  Mask out;out.resize(parts.size());
  for(size_t j=0;j<parts.size();j++){
    auto [a,b,c,d]=parts[j];
    I threshold=max(max(trim[a],trim[b]),max(trim[c],trim[d]));
    out[j]=B((val[a]>=threshold)+2*(val[b]>=threshold)+4*(val[c]>=threshold)+8*(val[d]>=threshold));
  }
  return memo.emplace(v,move(out)).first->second;
}
void refresh(Cone& c){
  V sum{};
  c.ok.assign(parts.size(),15);
  for(const auto& r:c.ray){
    for(int j=0;j<K;j++)sum[j]+=r[j];
    auto& mask=choices(r);
    for(size_t j=0;j<parts.size();j++)c.ok[j]&=mask[j];
  }
  c.cen=choices(prim(sum));
}
void init_roots(){
  V v{};iota(v.begin(),v.end(),0);
  map<V,int> ids;
  do{
    V h=v;
    for(int i=k;i<K;i++)h[i]=-1;
    if(ids.count(h))continue;
    ids[h]=rankings.size();rankings.push_back(h);
    Cone c;
    for(int i=0;i<k-1;i++){
      V row{};row[v[i]]=1;row[v[i+1]]=-1;c.face.push_back(row);
    }
    for(int i=k;i<K;i++){
      V row{};row[v[i]]=1;c.face.push_back(row);
      if(k){row[v[i]]=-1;row[v[k-1]]=1;c.face.push_back(row);}
    }
    if(k==K){
      V row{};row[v[k-1]]=1;c.face.push_back(row);
    }
    V t{};
    if(k==0){c.ray=c.face;}
    else{
      for(int i=0;i<k-1;i++){t[v[i]]=1;c.ray.push_back(t);}
      t[v[k-1]]=1;
      for(int s=0;s<(1<<(K-k));s++){
        for(int j=0;j<K-k;j++)t[v[j+k]]=(s>>j)&1;
        c.ray.push_back(t);
      }
    }
    refresh(c);cones.push_back(move(c));
  }while(next_permutation(v.begin(),v.end()));
  do{
    bool auto_ok=true;
    for(int i=0;i<K;i++)if(ms[v[i]]!=ms[i])auto_ok=false;
    if(auto_ok){
      vector<int> m;
      for(auto r:rankings){
        for(auto&j:r)if(j>=0)j=v[j];
        m.push_back(ids.at(r));
      }
      maps.push_back(m);
    }
  }while(next_permutation(v.begin(),v.end()));
}
bool canonical(R q){
  for(size_t i=1;i<maps.size();i++){
    const auto& m=maps[i];
    R x{m[q[0]],m[q[1]],m[q[2]],m[q[3]]};
    if(*min_element(x.begin(),x.end())>q[0])continue;
    sort(x.begin(),x.end());
    if(x<q)return false;
  }
  return true;
}
pair<Cone,Cone> clip(const Cone&c,V d){
  Cone hi,lo;hi.face=lo.face=c.face;
  hi.face.push_back(d);
  V opp=d;for(I&z:opp)z=-z;
  lo.face.push_back(opp);
  vector<I> s;
  vector<unsigned long long> zero;
  int M=c.ray.size(), F=c.face.size();if(F>63)throw runtime_error("too many local faces");
  for(auto&v:c.ray){
    I x=dot(v,d);s.push_back(x);
    if(x>=0)hi.ray.push_back(v);
    if(x<=0)lo.ray.push_back(v);
    unsigned long long bit=0;
    for(int j=0;j<F;j++)if(dot(c.face[j],v)==0)bit|=1ULL<<j;
    zero.push_back(bit);
  }
  if(*min_element(s.begin(),s.end())>=0||*max_element(s.begin(),s.end())<=0)throw runtime_error("degenerate cut");
  for(int i=0;i<M;i++)if(s[i]>0)for(int j=0;j<M;j++)if(s[j]<0){
    auto both=zero[i]&zero[j];
    bool skip=false;
    for(int z=0;z<M;z++)if(i!=z&&j!=z&&(zero[z]&both)==both){skip=true;break;}
    if(skip)continue;
    V v{};
    for(int z=0;z<K;z++)v[z]=s[i]*c.ray[j][z]-s[j]*c.ray[i][z];
    v=prim(v);
    hi.ray.push_back(v);lo.ray.push_back(v);
  }
  refresh(hi);refresh(lo);
  return {move(hi),move(lo)};
}
using Profile=array<const Cone*,N>;
void leaf(const Part&p,const R&q){
  for(int z:q)for(int j=0;j<K;j++)fputc(goods[p[z]][j],f);
  ++leaves;
  if(leaves%250000==0)report();
}
void visit(Profile h,int depth=0){
  nodes++;depthMax=max(depthMax,(long)depth);
  int maxscore=-1,nfound=0;
  array<pair<int,int>,12> cand{};
  const auto& a=h[0]->ok;const auto& b=h[1]->ok;const auto& c=h[2]->ok;const auto& d=h[3]->ok;
  for(size_t j=0;j<parts.size();j++){
    U prod=match_table[a[j]+16*b[j]+256*c[j]+4096*d[j]];
    if(prod){leaf(parts[j],perms[countr_zero(prod)]);return;}
  }
  for(size_t j=0;j<parts.size();j++){
    U prod=match_table[h[0]->cen[j]+16*h[1]->cen[j]+256*h[2]->cen[j]+4096*h[3]->cen[j]];
    if(!prod)continue;
    U m0=options[0][a[j]],m1=options[1][b[j]],m2=options[2][c[j]],m3=options[3][d[j]];
    U three=((m0&m1)&(m2|m3))|((m0|m1)&(m2&m3));
    U two=(m0&m1)|(m2&m3)|((m0|m1)&(m2|m3));
    U one=m0|m1|m2|m3;
    int score=0;
    if(three&prod){prod&=three;score=3;}
    else if(two&prod){prod&=two;score=2;}
    else if(one&prod){prod&=one;score=1;}
    if(score>maxscore){maxscore=score;nfound=0;}
    if(score==maxscore&&nfound<12)cand[nfound++]={int(j),countr_zero(prod)};
    if(score==3&&nfound==12)break;
  }
  if(nfound==0)throw runtime_error("No EFX centre witness found");
  using Opt=tuple<int,int,int,int,V>;
  pair<int,Opt> best{999,{}};
  for(int tryidx=0;tryidx<nfound;tryidx++){
    auto [j,pi]=cand[tryidx];const auto&p=parts[j];const auto&q=perms[pi];
    int bad=0;Opt choice{999,0,0,0,{}};
    for(int i=0;i<4;i++)if(!(h[i]->ok[j]&(1<<q[i]))){
      const auto&own=goods[p[q[i]]];
      for(int z=0;z<4;z++)if(z!=q[i]){
        const auto& other=goods[p[z]];
        for(int t=0;t<K;t++)if(other[t]){
          V diff{};
          for(int g=0;g<K;g++)diff[g]=own[g]-other[g]+(g==t);
          diff=prim(diff);
          int neg=0,eq=0;
          for(const auto&v:h[i]->ray){I r=dot(diff,v);neg+=(r<0);eq+=(r==0);}
          if(neg){
            int cost=0;for(I r:diff)cost+=abs(r);
            ++bad;choice=min(choice,Opt{neg,-eq,cost,i,diff});
          }
        }
      }
    }
    best=min(best,pair{bad,choice});if(bad==1)break;
  }
  if(best.first<1)throw runtime_error("no violated cut");
  auto [neg,eq,cost,i,diff]=best.second;
  fputc(255,f);fputc(i,f);for(auto x:diff)fputc(x+16,f);
  auto halves=clip(*h[i],diff);
  h[i]=&halves.first;visit(h,depth+1);
  h[i]=&halves.second;visit(h,depth+1);
}
int main(int argc,char**argv){
 if(argc<4||string(argv[1]).size()!=5){cerr<<"usage: build5 33211 3 FILE [max roots]\n";return 2;}
 int lim=argc>4?atoi(argv[4]):0;
 for(int i=0;i<K;i++)ms[i]=argv[1][i]-'0';
 k=atoi(argv[2]);
 if(*max_element(ms.begin(),ms.end())>6||cardinal(ms)!=10||*min_element(ms.begin(),ms.end())<1||k<1||k>=5)return 2;
 f=fopen(argv[3],"wb");if(!f)return 2;
 fwrite("EFX5",1,4,f);for(I x:ms)fputc(x,f);fputc(k,f);
 build_parts();init_roots();
 cerr<<"parts "<<parts.size()<<" profiles "<<cones.size()<<" automorphisms "<<maps.size()<<"\n";
 int n=cones.size();
 for(int a=0;a<n;a++)for(int b=a;b<n;b++)for(int c=b;c<n;c++)for(int d=c;d<n;d++){
   if(!canonical({a,b,c,d}))continue;
   if(lim&&roots>=lim){report();return 3;}
   ++roots;
   if(roots%50000==0)report();
   visit({&cones[a],&cones[b],&cones[c],&cones[d]});
 }
 report();if(fclose(f))return 2;
 return 0;
}

