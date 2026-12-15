#include <algorithm>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <fstream>
#include <stdexcept>
#include <unordered_map>
using namespace std;
using Clause = vector<int>;
struct RUP {
    int n;
    vector<int> A,why;
    vector<bool> mark;
    vector<Clause> clauses;
    vector<vector<int>> watch;
    vector<int> units;
    vector<int> trail;
    int offset;
    RUP(int n):n(n),A(2*n+1),why(n+1),mark(n+1),watch(2*n+1),offset(n){clauses.emplace_back();}
    int val(int lit) const{return A[offset+lit];}
    bool put(int lit,int reason){
        if (val(lit)) return val(lit)>0;
        A[offset+lit]=1;
        A[offset-lit]=-1;
        why[abs(lit)]=reason;
        trail.push_back(lit);
        return true;
    }
    int add(Clause c) {
        int cid=clauses.size();
        clauses.emplace_back();
        if(c.empty())return cid;
        if(c.size()==1)units.push_back(cid);
        else{
            watch[offset+c[0]].push_back(cid);
            watch[offset+c[1]].push_back(cid);
        }
        clauses.back()=move(c);
        return cid;
    }
    int conflict(const Clause &C) {
        for(int lit:C) if(!put(-lit,0)) return 0;
        for(int j:units)if(!put(clauses[j][0],j))return j;
        for(int pos=0;pos<(int)trail.size();pos++){
            int f=-trail[pos];
            vector<int>& w=watch[offset+f];
            for(size_t j=0;j<w.size();){
                int id=w[j]; auto &c=clauses[id];
                if (c[0]!=f)swap(c[0],c[1]);
                if(c[0]!=f)throw runtime_error("bad watch");
                if(val(c[1])>0){j++;continue;}
                int k=2;
                while(k<int(c.size())&&val(c[k])<0)k++;
                if(k<int(c.size())){
                    swap(c[k],c[0]);
                    watch[offset+c[0]].push_back(id);
                    w[j]=w.back();w.pop_back();
                    continue;
                }
                if(!put(c[1],id))return id;
                j++;
            }
        }
        return -1;
    }
    bool check(const Clause& C,Clause &hints) {
        int cid=conflict(C);
        if(cid<0)return false;
        auto collect=[&](int id){
            if(id==0)return;
            for(int lit:clauses[id])if(val(lit)<0)mark[abs(lit)]=1;
            hints.push_back(id);
        };
        collect(cid);
        for(auto it=trail.rbegin();it!=trail.rend();it++){
            int var=abs(*it);
            if(mark[var])collect(why[var]);
            mark[var]=0;
        }
        for(int lit:trail)A[offset+lit]=A[offset-lit]=0;
        trail.clear();
        reverse(hints.begin(),hints.end());
        return true;
    }
};
int main(){
    int n,m; if(scanf("%d%d",&n,&m)!=2)return 1;
    RUP db(n);
    vector<Clause> allh(1);
    int num=0,lit;
    while(scanf("%d",&lit)==1){
        Clause c;
        while(lit){
            if(abs(lit)>n)return 2;
            if(find(c.begin(),c.end(),lit)==c.end())c.push_back(lit);
            if(scanf("%d",&lit)!=1)return 3;
        }
        num++;
        allh.emplace_back();
        if(num>m){
            if(!db.check(c,allh.back())){
                fprintf(stderr,"non-RUP at line %d\n",num-m);
                return 4;
            }
            if((num-m)%50000==0)fprintf(stderr,"checked %d\n",num-m);
        }
        db.add(move(c));
        if(num>m&&db.clauses.back().empty())break;
    }
    if(num<=m||!db.clauses.back().empty())return 5;
    vector<int> live(num+1);live[num]=1;
    for(int i=num;i>m;i--)if(live[i])for(int k:allh[i])live[k]=1;
    int remap=m;
    for(int i=1;i<=m;i++)live[i]=i;
    for(int i=m+1;i<=num;i++)if(live[i]){
        live[i]=++remap;
        for(int lit:db.clauses[i])printf("%d ",lit);
        printf("0 ");
        for(int j:allh[i])printf("%d ",live[j]);
        printf("0\n");
    }
    fprintf(stderr,"checked %d, trimmed to %d additions, max id %d\n",num-m,remap-m,remap);
}

