// Three known agents on a common set of types, one monotone observer. Untrusted decision-tree builder.
// g++ -O3 -std=c++20 build_offer.cpp -o build_offer && ./build_offer 33211 3 offers.bin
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
#ifndef KINDS
#define KINDS 5
#endif
constexpr int K=KINDS, N=4;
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
bool canonical(array<int,3> q){
  for(size_t i=1;i<maps.size();i++){
    const auto& m=maps[i];
    array<int,3> x{m[q[0]],m[q[1]],m[q[2]]};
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
// Offer closure for three observers. The unknown fourth need not respect
// the first three observers' type classes or be additive.
struct Offer {
  int part;
  int perm;
  int offered;
  int req[10];
  int count;
  int sure;
};
using Profile=array<const Cone*,3>;
vector<vector<int>> smaller;
vector<vector<int>> deletes;
void prep(){
  map<V,int> index;
  for(int b=0;b<int(goods.size());b++)index[goods[b]]=b;
  for(const auto&x:goods){
    vector<int> below,req;
    for(int b=0;b<int(goods.size());b++){
      bool le=true;
      for(int g=0;g<K;g++)if(goods[b][g]>x[g])le=false;
      if(le)below.push_back(b);
    }
    if(cardinal(x)>1)for(int g=0;g<K;g++)if(x[g]){
      V y=x;--y[g];req.push_back(index.at(y));
    }
    smaller.push_back(move(below));
    deletes.push_back(move(req));
  }
}
vector<Offer> offers(Profile h,bool center){
  vector<Offer> useful;
  const auto& a=h[0]->ok;const auto& b=h[1]->ok;const auto& c=h[2]->ok;
  const auto& aa=center?h[0]->cen:a;const auto& bb=center?h[1]->cen:b;const auto& cc=center?h[2]->cen:c;
  for(int j=0;j<int(parts.size());j++){
    U prod=match_table[aa[j]+16*bb[j]+256*cc[j]+4096*15];
    const auto& part=parts[j];
    while(prod){
        int l=countr_zero(prod),z=perms[l][3];
        U candidates=prod&options[3][1<<z];
        prod^=candidates;
        int score=3;
        if(center){
          U x=options[0][a[j]],y=options[1][b[j]],w=options[2][c[j]];
          U three=x&y&w,two=(x&y)|(x&w)|(y&w),one=x|y|w;
          if(candidates&three)candidates&=three;
          else if(candidates&two){score=2;candidates&=two;}
          else if(candidates&one){score=1;candidates&=one;}
          else score=0;
          l=countr_zero(candidates);
        }
        Offer off{j,l,part[z],{},0,score};
        for(int u=0;u<4;u++)if(u!=z)for(int x:deletes[part[u]])off.req[off.count++]=x;
        useful.push_back(off);
    }
  }
  if(center)stable_sort(useful.begin(),useful.end(),[](auto&a,auto&b){return a.sure>b.sure;});
  // Largest fixed point under trimmed-rival support.
  vector<int> support(goods.size()),already(goods.size());
  while(!useful.empty()){
    fill(support.begin(),support.end(),-1);
    fill(already.begin(),already.end(),0);
    for(int t=0;t<int(useful.size());t++){
       int b=useful[t].offered;if(already[b]++)continue;
       for(int x:smaller[b])if(support[x]<0)support[x]=t;
    }
    auto bad=[&](const Offer& o){
       for(int u=0;u<o.count;u++)if(support[o.req[u]]<0)return true;
       return false;
    };
    auto stop=remove_if(useful.begin(),useful.end(),bad);
    if(stop==useful.end())break;
    useful.erase(stop,useful.end());
  }
  if(useful.empty())return {};
  vector<Offer> result{useful.front()};
  fill(already.begin(),already.end(),0);
  already[useful.front().offered]=1;
  for(size_t i=0;i<result.size();i++){
      auto o=result[i];
      for(int j=0;j<o.count;j++){
          auto which=useful[support[o.req[j]]];
          if(!already[which.offered]++)result.push_back(which);
      }
  }
  return result;
}
long plans=0;int maxplans=0;
void emit(const vector<Offer>& family){
  if(family.empty()||family.size()>65535)throw runtime_error("bad family size");
  fputc(0,f);fputc(family.size()&255,f);fputc(family.size()>>8,f);
  for(const auto&o:family){
    const auto& part=parts[o.part];
    for(int z:perms[o.perm])for(int t=0;t<K;t++)fputc(goods[part[z]][t],f);
  }
  plans+=family.size();maxplans=max(maxplans,int(family.size()));
  ++leaves;
  if(leaves%10000==0)report();
}
void visit(Profile h,int depth=0){
  nodes++;depthMax=max(depthMax,(long)depth);
  auto full=offers(h,false);
  if(!full.empty()){emit(full);return;}
  auto approx=offers(h,true);
  if(approx.empty()){
      cerr<<"empty center coverage, examine rows:\n";
      for(const auto&c:h){
         V sum{};
         for(auto&v:c->ray)for(int g=0;g<K;g++)sum[g]+=v[g];
         for(auto x:prim(sum))cerr<<x<<" ";
         cerr<<"\n";
      }
      throw runtime_error("no closed central family");
  }
  using Opt=tuple<int,int,int,int,V>;
  pair<int,Opt> best{999,{}};
  for(const auto& o:approx){
    if(o.sure==3)continue;
    int j=o.part;const auto&p=parts[j];const auto&q=perms[o.perm];
    int bad=0;Opt choice{999,0,0,0,{}};
    for(int i=0;i<3;i++)if(!(h[i]->ok[j]&(1<<q[i]))){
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
  if(best.first<1||best.first==999)throw runtime_error("no violated cut");
  auto [neg,eq,cost,i,diff]=best.second;
  fputc(255,f);fputc(i,f);for(auto x:diff)fputc(x+16,f);
  auto halves=clip(*h[i],diff);
  h[i]=&halves.first;visit(h,depth+1);
  h[i]=&halves.second;visit(h,depth+1);
}
int main(int argc,char**argv){
 if(argc<4||string(argv[1]).size()!=K){cerr<<"usage: build_offer 33211 3 FILE [max roots]\n";return 2;}
 int lim=argc>4?atoi(argv[4]):0;
 for(int i=0;i<K;i++)ms[i]=argv[1][i]-'0';
 k=atoi(argv[2]);
 if(*max_element(ms.begin(),ms.end())>11-K||cardinal(ms)!=10||*min_element(ms.begin(),ms.end())<1||k<1||k>=K)return 2;
 f=fopen(argv[3],"wb");if(!f)return 2;
 fwrite("OFFR",1,4,f);fputc(K,f);for(I x:ms)fputc(x,f);fputc(k,f);
 build_parts();prep();init_roots();
 cerr<<"parts "<<parts.size()<<" profiles "<<cones.size()<<" automorphisms "<<maps.size()<<"\n";
 int n=cones.size();
 for(int a=0;a<n;a++)for(int b=a;b<n;b++)for(int c=b;c<n;c++){
   if(!canonical({a,b,c}))continue;
   if(lim&&roots>=lim){report();return 3;}
   ++roots;
   if(roots%1000==0)report();
   visit({&cones[a],&cones[b],&cones[c]});
 }
 report();cerr<<"plans "<<plans<<" maxplans "<<maxplans<<"\n";if(fclose(f))return 2;
 return 0;
}
