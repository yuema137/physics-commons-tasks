#include <cstdio>
#include <cstdint>
#include <cstdlib>
using U = uint64_t;
int L, n, site[32], next_count[32];
U adj[64], basis[64], choices[32][32], nodes[33];
void visit(int j, U mask, int rank, int left, int ones) {
    ++nodes[j];
    if(j==n/2) {
        std::printf("counterexample %d %llx %d\n",L,(unsigned long long)mask,rank);
        std::exit(1);
    }
    int i=site[j];
    int remain=left-next_count[j];
    for(int k=0;k<(1<<next_count[j]);++k) {
        U m=mask|choices[j][k];
        int w=ones+__builtin_popcountll(choices[j][k]);
        if(w>n/2 || w+remain<n/2)continue;
        U v=adj[i]&((m>>i&1)?~m:m);
        while(v && basis[__builtin_ctzll(v)])v^=basis[__builtin_ctzll(v)];
        if(!v)visit(j+1,m,rank,remain,w);
        else if(rank+1<L) {
            int p=__builtin_ctzll(v);
            basis[p]=v;
            visit(j+1,m,rank+1,remain,w);
            basis[p]=0;
        }
    }
}
int main() {
    for(L=6;L<=8;L+=2) {
        n=L*L;
        U assigned=1;
        int j=0;
        for(int i=0;i<n;++i) {
            if((i/L+i%L)%2)continue;
            site[j]=i;
            adj[i]=0;
            for(int t=0;t<n;++t)
                if(abs(i/L-t/L)+abs(i%L-t%L)==1)adj[i]|=U(1)<<t;
            U fresh=((U(1)<<i)|adj[i])&~assigned;
            assigned|=fresh;
            next_count[j]=__builtin_popcountll(fresh);
            int k=0;
            for(U x=fresh;;x=(x-1)&fresh) {
                choices[j][k++]=x;
                if(!x)break;
            }
            ++j;
        }
        for(auto& a:nodes)a=0;
        visit(0,0,0,n-1,0);
        for(int i=0;i<=n/2;++i)std::printf("%llu ",(unsigned long long)nodes[i]);
        std::puts("");
    }
}
