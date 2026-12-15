// Second OFFR validator. Uses an independent five-type geometry checker
// with explicit root rays, Burnside census and vertex-incidence adjacency.
// Runs a labelled-prefix downset test for the new offer-family condition.
// g++ -std=c++17 -O3 audit_offer.cpp -o audit_offer && ./audit_offer --all generated
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdio>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <string>
#include <vector>
using namespace std;
using I = array<int,5>;
using W = long long;
using Mask = uint64_t;
struct Vtx { I v; Mask faces; };
struct Row { int m; vector<Vtx> a; };
void check(bool b,const char* what) { if(!b) throw runtime_error(what); }
int val(const I& x, const I& y) {
    // x entries <= 240000, y entries in [-10,10].
    return x[0]*y[0]+x[1]*y[1]+x[2]*y[2]+x[3]*y[3]+x[4]*y[4];
}
Row base(const I& p) {
    // Inequalities used here are 0<=p3,p4 and
    // p0>=p1>=p2, p2>=p3,p4. These suffice for all nonnegativity.
    // The six vertices on the unit-sum slice are proportional to
    // indicators of nonempty order ideals, each connected via p0.
    Row r{6,{}};
    for(int t=0;t<6;t++) {
        I x={};
        x[p[0]]=1;
        x[p[1]]=(t>0); x[p[2]]=(t>1);
        x[p[3]]=(t==3 || t==5); x[p[4]]=(t==4 || t==5);
        Mask mask=0;
        if(!x[p[3]]) mask|=1;
        if(!x[p[4]]) mask|=2;
        if(x[p[0]]==x[p[1]]) mask|=4;
        if(x[p[1]]==x[p[2]]) mask|=8;
        if(x[p[2]]==x[p[3]]) mask|=16;
        if(x[p[2]]==x[p[4]]) mask|=32;
        r.a.push_back({x,mask});
    }
    return r;
}
array<Row,2> intersect(const Row& r, const I& d) {
    check(r.m<64,"too many facets tracked");
    Mask last=Mask(1)<<r.m;
    array<Row,2> rows;
    for(auto& u:rows) {u.m=r.m+1;u.a.reserve(r.a.size()+4);}
    bool pos=false,neg=false;
    for(Vtx x:r.a) {
        int s=val(x.v,d);
        if(s==0) x.faces|=last;
        if(s>=0) rows[0].a.push_back(x);
        if(s<=0) rows[1].a.push_back(x);
        pos|=(s>0); neg|=(s<0);
    }
    check(pos&&neg,"redundant cut");
    for(const Vtx& p:r.a) {
        W a=val(p.v,d);
        if(a<=0) continue;
        for(const Vtx& q:r.a) {
            W b=-val(q.v,d);
            if(b<=0) continue;
            Mask common=p.faces&q.faces;
            // The minimal face containing p and q consists exactly of the
            // points where all their common tight inequalities vanish.
            // It is an edge iff it contains no third vertex.
            bool third=false;
            for(const Vtx& t:r.a) if(&t!=&p && &t!=&q && (t.faces&common)==common) {
                third=true; break;
            }
            if(third) continue;
            // Each numerator <= 2 * 12000000 * 240000; safe in int64.
            W h=0,z[5];
            for(int j=0;j<5;j++) { z[j]=p.v[j]*b+q.v[j]*a; h=gcd(h,z[j]); }
            check(h>0,"zero ray");
            I v;
            for(int j=0;j<5;j++) {
                check(z[j]/h<=240000,"large normalized coordinate");
                v[j]=int(z[j]/h);
            }
            check(val(v,d)==0,"imprecise intersection");
            for(auto& u:rows) u.a.push_back({v,last|common});
        }
    }
    return rows;
}
struct Proof {
    FILE* in;
    I mult={};
    W roots=0,leaves=0,splits=0,assignments=0; int depth=0,largest=0;
    explicit Proof(const string& name): in(fopen(name.c_str(),"rb")) {check(in,"missing input");}
    ~Proof(){fclose(in);}
    unsigned char buf[65536]; int pos=0, n=0;
    int byte() {
        if(pos==n) {
            n=int(fread(buf,1,sizeof buf,in)); pos=0;
            check(n!=0,"truncated proof");
        }
        return buf[pos++];
    }
    void verify(array<const Row*,3> rows,int level=0) {
        depth=max(depth,level);
        int t=byte();
        if(t==255) {
            ++splits;
            int agent=byte();
            check(agent<3,"bad observer");
            I d;
            for(int& j:d) { j=byte()-16; check(abs(j)<=10,"illegal normal"); }
            auto children=intersect(*rows[agent],d);
            for(auto& child:children) {
                rows[agent]=&child;
                verify(rows,level+1);
            }
            return;
        }
        ++leaves;
        check(t==0,"expected offer family");
        int nf=byte(); nf+=256*byte();
        check(nf>=1 && nf<=1024,"offer count");
        assignments+=nf;largest=max(largest,nf);
        std::array<bool,1024> downward{};
        vector<int> need;
        need.reserve(nf*10);
        // Embed counts as prefixes of disjoint ranges of labelled positions.
        // Domination of counts then becomes bitwise inclusion.
        for(int q=0;q<nf;q++){
            I alloc[4],left=mult;
            for(int i=0;i<4;i++)for(int j=0;j<5;j++) {
                alloc[i][j]=byte();left[j]-=alloc[i][j];
            }
            check(left==I{},"incorrect type totals");
            for(int i=0;i<3;i++)for(const auto& p:rows[i]->a) {
                int threshold=0;
                for(int j=0;j<4;j++) if(i!=j) {
                    int least=240001,total=0;
                    for(int l=0;l<5;l++) if(alloc[j][l]){
                        least=min(least,p.v[l]); total+=alloc[j][l]*p.v[l];
                    }
                    threshold=max(threshold,total-least);
                }
                check(val(p.v,alloc[i])>=threshold,"invalid known observer");
            }
            for(int i=0;i<4;i++){
                int mask=0,offset=0;
                for(int j=0;j<5;j++){
                    mask|=((1<<alloc[i][j])-1)<<offset;
                    offset+=mult[j];
                }
                if(i==3){
                    for(int sub=mask;sub;sub=(sub-1)&mask)downward[sub]=true;
                    downward[0]=true;
                }else{
                    offset=0;
                    for(int j=0;j<5;j++){
                        if(alloc[i][j]){
                            int drop=offset+alloc[i][j]-1;
                            need.push_back(mask^(1<<drop));
                        }
                        offset+=mult[j];
                    }
                }
            }
        }
        for(int m:need)check(downward[m],"trim not covered");
    }
    using Act=array<int,60>;
    using Profile=array<int,3>;
    static W invariant(const Act& a) {
        // Number of three-multisets of ranks invariant by this action, by
        // coefficients of product_C 1/(1-z^{|C|}) over permutation cycles C.
        bool seen[60]={};
        W f[4]={1,0,0,0};
        for(int i=0;i<60;i++) if(!seen[i]) {
            int len=0,h=i;
            while(!seen[h]) { seen[h]=true; h=a[h]; ++len; }
            check(h==i,"rank action not a permutation");
            for(int j=len;j<=3;j++) f[j]+=f[j-len];
        }
        return f[3];
    }
    void examine(const string& expected="") {
        for(char c:string("OFFR")) check(byte()==c,"signature");
        check(byte()==5,"require five types");
        string code;
        for(int& x:mult) {x=byte();check(x>=1&&x<=6,"type count");code+=char('0'+x);}
        check(expected.empty()||code==expected,"wrong proof for type profile");
        check(accumulate(mult.begin(),mult.end(),0)==10,"not ten goods");
        check(byte()==3,"expected top-three rankings");
        vector<I> ranks;
        vector<Row> rows;
        int idx[5][5][5]={};
        for(int i=0;i<5;i++) for(int j=0;j<5;j++) for(int k=0;k<5;k++) {
            if(i==j||j==k||k==i) continue;
            I p={i,j,k,0,0};
            int w=3;
            for(int l=0;l<5;l++) if(l!=i&&l!=j&&l!=k) p[w++]=l;
            idx[i][j][k]=int(ranks.size());
            ranks.push_back(p);
            rows.push_back(base(p));
        }
        check(rows.size()==60,"rank census");
        vector<Act> group;
        W burnside=0;
        I perm={0,1,2,3,4};
        do {
            I moved;
            for(int i=0;i<5;i++) moved[i]=mult[perm[i]];
            if(moved!=mult) continue;
            Act tr;
            for(int i=0;i<60;i++) {
                I p=ranks[i];
                tr[i]=idx[perm[p[0]]][perm[p[1]]][perm[p[2]]];
            }
            group.push_back(tr);
            burnside+=invariant(tr);
        } while(next_permutation(perm.begin(),perm.end()));
        W visited=0;
        for(int i=0;i<60;i++)for(int j=i;j<60;j++)for(int k=j;k<60;k++) {
            ++visited;
            Profile p{i,j,k};
            bool first=true;
            for(const Act& g:group) {
                Profile q={g[i],g[j],g[k]};
                sort(q.begin(),q.end());
                if(q<p) {first=false;break;}
            }
            if(!first) continue;
            ++roots;
            verify({&rows[i],&rows[j],&rows[k]});
        }
        check(visited==37820,"bad three-multiset count");
        check(roots*W(group.size())==burnside,"incorrect orbit count");
        check(leaves==roots+splits,"missing branch");
        check(pos==n&&fgetc(in)==EOF&&feof(in)&&!ferror(in),"extra data");
        cout<<"PASS "<<code<<" group="<<group.size()<<" roots="<<roots<<" splits="<<splits
            <<" leaves="<<leaves<<" max_depth="<<depth<<" plans="<<assignments<<" maxplans="<<largest<<endl;
    }
};
int main(int argc,char** argv) {
    try {
        check(argc>=2,"pass file list or --all DIR");
        if(string(argv[1])=="--all") {
            check(argc==3,"--all DIR");
            for(string x:{"22222","32221","33211","42211","43111","52111","61111"})
                Proof(string(argv[2])+"/"+x+".bin").examine(x);
        } else for(int i=1;i<argc;i++) Proof(argv[i]).examine();
    } catch(const exception& e){cerr<<"FAIL "<<e.what()<<'\n';return 1;}
}

