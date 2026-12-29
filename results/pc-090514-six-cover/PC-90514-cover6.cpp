// C++17. Six labelled cover vertices; all four marks in the cover.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdlib>
#include <iostream>
#include <map>
#include <vector>
using namespace std;
using Part = array<int,6>;
using Counts = vector<pair<int,int>>;
constexpr int B = 203;
vector<Part> partitions;
vector<int> edges, stars;
vector<array<int,64>> perms;
int merge_id[B][64], scratch[B*B];
vector<pair<int,int>> scores[B*B];
long long reps[8], labelled[8], checks[8], positive[8], total[8];

int bits(int x) { return __builtin_popcount(unsigned(x)); }

// Blocks are labelled by their least element.
void generate(Part p, int n) {
    if(n==6) { partitions.push_back(p); return; }
    for(int i=0;i<=n;++i) if(i==n || p[i]==i) {
        p[n]=i;
        generate(p,n+1);
    }
}

void init() {
    generate({},0);
    assert(partitions.size()==B);
    map<Part,int> index;
    for(int i=0;i<B;++i) index[partitions[i]]=i;
    for(int mask=0;mask<64;++mask) {
        if(bits(mask)==2) edges.push_back(mask);
        if(bits(mask)>=3) stars.push_back(mask);
        for(int i=0;i<B;++i) {
            Part p=partitions[i];
            int seen=0;
            for(int v=0;v<6;++v) if(mask>>v&1) seen |= 1<<p[v];
            if(bits(seen)!=bits(mask)) { merge_id[i][mask]=-1; continue; }
            if(seen) for(int &v:p) if(seen>>v&1) v=__builtin_ctz(unsigned(seen));
            merge_id[i][mask]=index.at(p);
        }
    }
    Part perm={0,1,2,3,4,5};
    do {
        array<int,64> change{};
        for(int m=0;m<64;++m) for(int i=0;i<6;++i)
            if(m>>i&1) change[m] |= 1<<perm[i];
        perms.push_back(change);
    } while(next_permutation(perm.begin(),perm.end()));
    for(int i=0;i<B;++i) for(int j=0;j<B;++j) {
        int k=0;
        auto diff=[&](int m) {
            int a=__builtin_ctz(unsigned(m)), b=__builtin_ctz(unsigned(m&(m-1)));
            return int(partitions[i][a]==partitions[i][b])-int(partitions[j][a]==partitions[j][b]);
        };
        for(int x:edges) for(int y:edges) if(x<y && !(x&y)) {
            int d=diff(x)*diff(y);
            if(d) scores[i*B+j].push_back({k,d});
            ++k;
        }
        assert(k==45);
    }
}

Counts extend(const Counts &in,int mask,bool direct) {
    Counts out;
    for(const auto &entry:in) {
        int ij=entry.first, count=entry.second;
        auto add=[&](int r,int b) {
            int i=merge_id[ij/B][r], j=merge_id[ij%B][b];
            if(i<0 || j<0) return;
            int k=i*B+j;
            if(!scratch[k]) out.push_back({k,0});
            scratch[k]+=count;
        };
        if(direct) { add(mask,0); add(0,mask); }
        else for(int r=mask;;r=(r-1)&mask) {
            add(r,mask^r);
            if(!r) break;
        }
    }
    for(auto &entry:out) {
        entry.second=scratch[entry.first];
        scratch[entry.first]=0;
    }
    return out;
}

void core(int n,const Counts &p,int left,int start,int orbit) {
    array<int,45> sum{};
    for(auto [ij,count]:p) for(auto [k,d]:scores[ij]) sum[k]+=d*count;
    ++reps[n];
    labelled[n]+=orbit;
    for(int v:sum) {
        if(v<0 || v%2) { cerr<<"invalid score "<<v<<'\n'; exit(1); }
        ++checks[n];
        positive[n]+=(v>0);
        total[n]+=v/2;
    }
    if(left) for(int i=start;i<int(edges.size());++i)
        core(n,extend(p,edges[i],true),left-1,i,orbit);
}

// Sorted star multisets: reject an image smaller in lexicographic order.
int orbit_size(const vector<int> &a) {
    int stabilizer=0;
    for(auto &perm:perms) {
        array<int,7> b{};
        for(size_t i=0;i<a.size();++i) b[i]=perm[a[i]];
        sort(b.begin(),b.begin()+a.size());
        int cmp=0;
        for(size_t i=0;i<a.size() && !cmp;++i) cmp=b[i]-a[i];
        if(cmp<0) return 0;
        if(!cmp) ++stabilizer;
    }
    assert(stabilizer && 720%stabilizer==0);
    return 720/stabilizer;
}

void visit(vector<int> &a,int available,int start,const Counts &p,bool has_three) {
    if(!available) return;
    for(int i=start;i<int(stars.size());++i) {
        int m=stars[i], left=available-(bits(m)-2);
        bool triple=has_three || bits(m)==3;
        if(left<int(triple)) continue;
        a.push_back(m);
        int orbit=orbit_size(a);
        if(orbit) {
            Counts next=extend(p,m,false);
            core(int(a.size()),next,left-int(triple),0,orbit);
            visit(a,left,i,next,triple);
        }
        a.pop_back();
    }
}

long long choose(int n,int k) {
    long long r=1;
    for(int i=1;i<=k;++i) r=r*(n-i+1)/i;
    return r;
}
int main() {
    init();
    vector<int> a;
    Counts empty={{B*B-1,1}};
    assert((partitions.back()==Part{0,1,2,3,4,5}));
    core(0,empty,8,0,1);
    visit(a,8,0,empty,false);
    cout<<"n reps labelled checks positive coefficient_sum\n";
    for(int n=0;n<=7;++n) {
        long long expected=0;
        for(int i=0;i<=n;++i) for(int j=0;j<=n-i;++j)
            for(int h=0;h<=n-i-j;++h) {
                int t=n-i-j-h;
                for(int k=0;k+t+2*i+3*j+4*h<=8-int(t>0);++k)
                    expected+=choose(19+t,t)*choose(14+i,i)*choose(5+j,j)*choose(14+k,k);
            }
        assert(labelled[n]==expected && checks[n]==45*reps[n]);
        cout<<n<<' '<<reps[n]<<' '<<labelled[n]<<' '<<checks[n]<<' '<<positive[n]<<' '<<total[n]<<endl;
    }
}
