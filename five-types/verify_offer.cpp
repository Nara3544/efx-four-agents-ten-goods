// Independent integer checker, three known additive agents on five types,
// plus an unrestricted monotone fourth agent, total ten goods.
// g++ -O3 -std=c++20 verify_offer.cpp -o verify_offer && ./verify_offer 33211.bin
// Pass a directory instead to check all seven five-type multiplicities.
#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <filesystem>
#include <fstream>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <string>
#include <vector>

namespace {
using Int = long long;
using Vec = std::array<Int, 5>;
using Order = std::array<int,5>;
using Profile = std::array<int,3>;
using Counts = std::array<Vec,4>;
constexpr Int MAXR = 240000;  // 4! * 10^4, by determinants of four active normals
constexpr int MAXFACE = 63;

void ensure(bool good, const char* text) {
    if (!good) throw std::runtime_error(text);
}
Int inner(const Vec& a, const Vec& b) {
    Int s = 0;
    for (int i=0;i<5;i++) s += a[i]*b[i];
    return s;
}
struct Vertex { Vec v; std::uint64_t active; };
struct Region {
    std::vector<Vec> faces;
    std::vector<Vertex> vertices;
};

Region initial(const Order& p, int k) {
    Region r;
    // All five coordinates nonnegative. First k positions sorted and
    // no unranked coordinate exceeds the k-th.
    for (int i=0;i<5;i++) {
        Vec e{};
        e[i]=1;
        r.faces.push_back(e);
    }
    for (int i=1;i<5;i++) {
        Vec f{};
        f[p[std::min(i,k)-1]]=1;
        f[p[i]]=-1;
        r.faces.push_back(f);
    }
    // A nonnegative vector is a conic sum of indicators of superlevel sets.
    // Retaining non-extreme indicators is harmless.
    for (int bits=1;bits<32;bits++) {
        Vec v{};
        for(int j=0;j<5;j++) v[j]=(bits>>j)&1;
        bool good=true;
        std::uint64_t active=0;
        for (size_t i=0;i<r.faces.size();i++) {
            auto x=inner(v,r.faces[i]);
            if (x<0) good=false;
            if (x==0) active |= std::uint64_t(1)<<i;
        }
        if (good) r.vertices.push_back({v,active});
    }
    ensure(!r.vertices.empty(),"empty root region");
    return r;
}

bool rank3(const std::vector<Vec>& normals,std::uint64_t mask) {
    // Fraction-free elimination, stop as soon as three pivots are found.
    if (std::popcount(mask)<3) return false;
    Int w[MAXFACE][5];
    int n=0;
    while(mask) {
        int i=std::countr_zero(mask);
        mask &= mask-1;
        for (int j=0;j<5;j++) w[n][j]=normals[i][j];
        ++n;
    }
    int row=0;
    for(int col=0;col<5;col++) {
        int i=row;
        while(i<n && w[i][col]==0) ++i;
        if (i==n) continue;
        if (row==2) return true;
        std::swap(w[i],w[row]);
        for(int t=row+1;t<n;t++) {
            if (!w[t][col]) continue;
            for(int j=col+1;j<5;j++)
                w[t][j]=w[t][j]*w[row][col]-w[row][j]*w[t][col];
        }
        ++row;
    }
    return false;
}

// Intersect a pointed full-dimensional 5-cone with both sides of a proper cut.
// Any new vertex on the sum=1 slice intersects a previous edge: the endpoints
// share three independent active normals, which is precisely what rank3 tests.
std::array<Region,2> cut(const Region& r,const Vec& d) {
    const auto flagidx=r.faces.size();
    ensure(flagidx<MAXFACE,"face count out of range");
    const std::uint64_t flag=std::uint64_t(1)<<flagidx;
    std::array<Region,2> child;
    child[0].faces=child[1].faces=r.faces;
    child[0].faces.push_back(d);
    Vec opp{};
    for(int j=0;j<5;j++) opp[j]=-d[j];
    child[1].faces.push_back(opp);
    std::vector<size_t> pos,neg;
    for(size_t i=0;i<r.vertices.size();i++) {
        auto v=r.vertices[i];
        Int t=inner(v.v,d);
        if (t>0) pos.push_back(i);
        if (t<0) neg.push_back(i);
        if (!t) v.active|=flag;
        if(t>=0) child[0].vertices.push_back(v);
        if(t<=0) child[1].vertices.push_back(v);
    }
    ensure(!pos.empty()&&!neg.empty(),"non-proper split");
    for(size_t i:pos) for(size_t j:neg) {
        const auto &a=r.vertices[i],&b=r.vertices[j];
        auto shared=a.active&b.active;
        if(!rank3(r.faces,shared)) continue;
        Int x=inner(a.v,d), y=-inner(b.v,d);
        Vec v{};
        Int g=0;
        for(int u=0;u<5;u++) {
            v[u]=a.v[u]*y+b.v[u]*x;
            g=std::gcd(g,v[u]);
        }
        ensure(g>0,"zero intersection");
        for(Int& z:v) {z/=g; ensure(z>=0&&z<=MAXR,"primitive ray bound");}
        for(auto& c:child) c.vertices.push_back({v,shared|flag});
    }
    return child;
}

struct Checker {
    std::ifstream input;
    Vec m{};
    int depthmax=0,maxplans=0;
    Int plans=0;
    Int leaves=0,roots=0,splits=0;
    explicit Checker(const std::filesystem::path& file): input(file,std::ios::binary){
        ensure(input.good(),"cannot open file");
    }
    int get() {
        int q=input.get();ensure(q>=0,"truncated certificate");return q;
    }
    void tree(std::array<const Region*,3> rows,int depth) {
        ensure(depth<=3*MAXFACE,"depth out of range");
        depthmax=std::max(depthmax,depth);
        int tag=get();
        if(tag==255) {
            ++splits;
            int i=get();ensure(i<3,"invalid row");
            Vec d{};
            for(auto& x:d){x=get()-16;ensure(x>=-10&&x<=10,"invalid normal");}
            auto children=cut(*rows[i],d);
            for(const auto& c:children){
                rows[i]=&c;
                tree(rows,depth+1);
            }
            return;
        }
        ++leaves;
        ensure(tag==0,"bad offer tag");
        int size=get();
        size+=256*get();
        ensure(size>=1 && size<=1024,"bad number of offers");
        plans+=size;maxplans=std::max(maxplans,size);
        std::vector<Counts> assignments(size);
        for(auto& A:assignments){
            Vec sums{};
            for(int i=0;i<4;i++) for(int t=0;t<5;t++) {
                A[i][t]=get();sums[t]+=A[i][t];
            }
            ensure(sums==m,"incomplete allocation");
            for(int i=0;i<3;i++) for(const auto& vertex:rows[i]->vertices) {
                const Vec& v=vertex.v;
                Int own=inner(v,A[i]);
                for(int j=0;j<4;j++) if(i!=j) {
                    Int foreign=inner(v,A[j]);
                    for(int t=0;t<5;t++) if(A[j][t]) ensure(own>=foreign-v[t],"false known-agent inequality");
                }
            }
        }
        // Choose the unknown agent's favorite actual copy selection among
        // all possible realizations of all offered count vectors. For each
        // trimmed rival block, some other realization contains those items.
        for(const auto& A:assignments) for(int i=0;i<3;i++){
            for(int t=0;t<5;t++)if(A[i][t]){
                Vec target=A[i];--target[t];
                bool covered=false;
                for(const auto& B:assignments){
                    bool good=true;
                    for(int u=0;u<5;u++)if(B[3][u]<target[u]){good=false;break;}
                    if(good){covered=true;break;}
                }
                ensure(covered,"uncovered trimmed block");
            }
        }
    }

    void run(const std::string& expected="") {
        for(char c:std::string("OFFR")) ensure(get()==c,"bad magic");
        ensure(get()==5,"expected five types");
        std::string label;
        for(auto& x:m) { x=get();ensure(1<=x&&x<=6,"bad counts"); label+=char('0'+x); }
        ensure(expected.empty()||label==expected,"mismatched multiplicities");
        ensure(std::accumulate(m.begin(),m.end(),0LL)==10,"expected ten items");
        int k=get();ensure(k>=1&&k<=4,"invalid ranking prefix");
        Order p{0,1,2,3,4};
        std::vector<Order> ranks,autos;
        std::vector<Region> base;
        do{
            bool compatible=true;
            for(int t=0;t<5;t++) compatible&=(m[t]==m[p[t]]);
            if (compatible) autos.push_back(p);
            if(std::is_sorted(p.begin()+k,p.end())){
                ranks.push_back(p);base.push_back(initial(p,k));
            }
        }while(std::next_permutation(p.begin(),p.end()));
        std::vector<std::vector<int>> relabel;
        for(const auto& q:autos){
            std::vector<int> image;
            for(auto r:ranks){
                for(auto& t:r) t=q[t];
                for(int a=k;a<5;a++)for(int b=a+1;b<5;b++) if(r[b]<r[a])std::swap(r[a],r[b]);
                auto it=std::find(ranks.begin(),ranks.end(),r);
                ensure(it!=ranks.end(),"missing ranking");
                image.push_back(int(it-ranks.begin()));
            }
            relabel.push_back(std::move(image));
        }
        // One representative per orbit of sorted profiles. Mark the entire
        // orbit of its least element; no dependence on builder root numbering.
        int n=int(ranks.size());
        auto index=[](const Profile& x) {
            // Colexicographic rank of x[i]+i, an increasing three-subset.
            unsigned long long z=0;
            for(int i=0;i<3;i++){
                unsigned long long t=1;
                for(int j=1;j<=i+1;j++) t=t*(x[i]+i-j+1)/j;
                z+=t;
            }
            return z;
        };
        auto size=index(Profile{n-1,n-1,n-1})+1;
        std::vector<bool> marked(size);
        std::size_t census=0;
        for(int a=0;a<n;a++)for(int b=a;b<n;b++)for(int c=b;c<n;c++) {
            ++census;
            Profile at{a,b,c};
            if(marked.at(index(at)))continue;
            for(const auto& g:relabel){
                Profile q{g[a],g[b],g[c]};
                std::sort(q.begin(),q.end());
                ensure(q>=at,"inconsistent orbit");
                marked.at(index(q))=true;
            }
            ++roots;
            tree({&base[a],&base[b],&base[c]},0);
        }
        ensure(census==size && std::all_of(marked.begin(),marked.end(),[](bool b){return b;}),"bad census");
        ensure(input.peek()==std::char_traits<char>::eof()&&input.eof()&&!input.bad(),"trailing or unreadable data");
        ensure(roots+splits==leaves,"incomplete tree");
        std::cout<<"PASS "<<label<<" prefix="<<k<<" roots="<<roots<<" splits="<<splits
                 <<" leaves="<<leaves<<" max_depth="<<depthmax
                 <<" plans="<<plans<<" maxplans="<<maxplans<<std::endl;
    }
};
} // namespace

int main(int argc,char** argv) {
    try {
        ensure(argc==2,"pass a certificate file or directory");
        std::filesystem::path p(argv[1]);
        if(std::filesystem::is_directory(p)){
            int cases=0;
            for(int a=1;a<=6;a++)for(int b=1;b<=a;b++)for(int c=1;c<=b;c++)
            for(int d=1;d<=c;d++)for(int e=1;e<=d;e++) if(a+b+c+d+e==10){
                std::string m=std::to_string(a*10000+b*1000+c*100+d*10+e);
                Checker(p/(m+".bin")).run(m);
                ++cases;
            }
            ensure(cases==7,"incomplete multiplicity census");
            std::cout<<"PASS all seven multiplicities\n";
        } else Checker(p).run();
    } catch (const std::exception& e) {
        std::cerr<<"FAIL: "<<e.what()<<"\n";return 1;
    }
}
