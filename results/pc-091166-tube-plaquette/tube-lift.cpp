#include <algorithm>
#include <array>
#include <iostream>
#include <vector>
using namespace std;
using W = __uint128_t;
constexpr unsigned long long S=1000000000000ULL;
using Row=array<W,231>;
Row L[231], D[231], avoidEdge[40], liftEdge[40], longPrefix[40];
vector<pair<int,int>> pairs, edges;
vector<pair<int,int>> adj[22];
int id[22][22], middle, secondStart;
W weight[25];

void visit(int v,int firstEnd,unsigned used,unsigned long long lifted,unsigned long long deep,int size,int depth) {
    if (!weight[size]) return;
    if (firstEnd<0) {
        visit(secondStart,v,used,lifted,deep,size,0);
    } else {
        int out=id[firstEnd][v];
        L[middle][out]+=weight[size];
        for (int e=0;e<(int)edges.size();e++) {
            auto [i,j]=edges[e];
            if (!(used & ((1u<<i)|(1u<<j)))) avoidEdge[e][out]+=weight[size];
            if ((lifted>>e)&1) liftEdge[e][out]+=weight[size+2];
            if ((deep>>e)&1) longPrefix[e][out]+=weight[size+2];
        }
    }
    for (auto [w,e]:adj[v]) if (!(used>>w&1))
        visit(w,firstEnd,used|(1u<<w),lifted|(depth?1ULL<<e:0),
              deep|(depth>=2?1ULL<<e:0),size+1,depth+1);
}

int main(int argc,char**argv) {
    if (argc!=4) return 2;
    int m=stoi(argv[1]), d=stoi(argv[2]), z=stoi(argv[3]);
    if (m<2 || m>4 || d<4 || d>22 || d%m || z<=0 || z>3400) return 2;
    int count=d*(d-1)/2;
    weight[0]=S;
    for (int i=1;i<=d+2;i++) weight[i]=weight[i-1]*z/10000;
    for (int i=0;i<d;i++) for (int j=i+1;j<d;j++) {
        id[i][j]=id[j][i]=pairs.size();
        pairs.emplace_back(i,j);
        if (j==i+m || (j==i+1 && j%m)) {
            adj[i].emplace_back(j,edges.size());
            adj[j].emplace_back(i,edges.size());
            edges.emplace_back(i,j);
        }
    }
    for (middle=0;middle<count;middle++) {
        for (int e=0;e<(int)edges.size();e++) {
            avoidEdge[e].fill(0);
            liftEdge[e].fill(0);
            longPrefix[e].fill(0);
        }
        auto [i,j]=pairs[middle];
        secondStart=j;
        visit(i,-1,(1u<<i)|(1u<<j),0,0,2,0);
        for (int e=0;e<(int)edges.size();e++)
            for (int a=0;a<count;a++) if (avoidEdge[e][a])
                for (int b=0;b<count;b++) {
                    D[a][b]+=avoidEdge[e][a]*liftEdge[e][b]/S;
                    D[b][a]+=avoidEdge[e][a]*longPrefix[e][b]/S;
                }
    }
    for (int mode=0;mode<=1;mode++) {
        Row x,y;
        x.fill(S);
        for (int k=1;k<=40;k++) {
            W lo=100*S,hi=0;
            for (int a=0;a<count;a++) {
                if (!x[a]) return 3;
                W sum=0;
                for (int b=0;b<count;b++) sum+=(L[a][b]+mode*D[a][b])*x[b];
                y[a]=sum/S;
                lo=min(lo,sum/x[a]);
                hi=max(hi,sum/x[a]);
            }
            cout<<mode<<" "<<k<<" "<<(uint64_t)lo<<" "<<(uint64_t)hi<<endl;
            if (lo>S) break;
            if (k==40 && mode) return 1;
            x=y;
        }
    }
}
