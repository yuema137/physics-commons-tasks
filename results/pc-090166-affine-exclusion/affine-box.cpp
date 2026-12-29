#include <algorithm>
#include <array>
#include <cstdio>
#include <cstdlib>
using namespace std;
using I=long long;
using V=array<I,6>;
constexpr I Q=1<<24, S=1<<28;
void require(bool ok){if(!ok) abort();}
I sq(I x){return x*x;}
struct Graph {
    int n,m,x[700],y[700];
    V h[700];
    long long nodes=0;
    bool read(){
        if(scanf("%d%d",&n,&m)!=2)return false;
        require(n>0 && n<230 && m>0 && m<700);
        for(int j=0;j<m;j++){
            require(scanf("%d%d",&x[j],&y[j])==2);
            require(min(x[j],y[j])>=0 && max(x[j],y[j])<n);
            for(auto &v:h[j])require(scanf("%lld",&v)==1 && -2*S<=v && v<=2*S);
        }
        return true;
    }
    bool possible(V a,V b,I bound){
        int head[230]={},next[700],seen[230]={},stack[230],last=0;
        for(int j=0;j<m;++j){
            I s=bound;
            for(int k=0;k<6;++k)s+=h[j][k]*(h[j][k]>0?b[k]:a[k]);
            if(s>0){next[j+1]=head[y[j]];head[y[j]]=j+1;}
        }
        // A common destination is a mother vertex in the reversed graph.
        for(int t=1;t<=2;++t){
            int cnt=0;
            for(int i=0;i<(t==1?n:1);++i){
                int z=t==1?i:last;
                if(seen[z]==t)continue;
                int size=0;stack[size++]=last=z;seen[z]=t;
                while(size){
                    int v=stack[--size];++cnt;
                    for(int j=head[v];j;j=next[j]){
                        int u=x[j-1];
                        if(seen[u]!=t){seen[u]=t;stack[size++]=u;}
                    }
                }
            }
            if(cnt<n)return false;
        }
        return true;
    }
    bool dfs(V a,V b,int i){
        ++nodes;
        int j=(i+1)%3,k=(i+2)%3;
        auto low=[&](int l){return max({0LL,a[l+3],-b[l+3]});};
        auto high=[&](int l){return max(b[l+3],-a[l+3]);};
        I u=Q*b[j]-sq(low(i)),v=Q*b[k]-sq(low(k));
        if(u<=0 || v<=0)return true;
        I l=a[i+3],r=b[i+3],s=a[k+3],t=b[k+3];
        auto p=minmax({l*s,l*t,r*s,r*t});
        I w=max({0LL,Q*a[j+3]-p.second,p.first-Q*b[j+3]});
        if((__int128)w*w>=(__int128)u*v)return true;
        I norm=0;
        for(int z=0;z<3;z++)norm=max(norm,b[z]+high(z)+high((z+2)%3));
        if(!possible(a,b,64*Q+(norm*S+999)/1000))return true;
        int d=0;
        for(int z=1;z<6;++z)if(b[z]-a[z]>b[d]-a[d])d=z;
        if(b[d]-a[d]<=1 || nodes>300000)return false;
        V c=a,e=b;c[d]=e[d]=a[d]+(b[d]-a[d])/2;
        return dfs(a,e,i)&&dfs(c,b,i);
    }
    bool prove(){
        for(int i=0;i<3;++i){
            V a={0,0,0,-Q,-Q,-Q},b={Q,Q,Q,Q,Q,Q};a[i]=Q;
            if(!dfs(a,b,i))return false;
        }
        return true;
    }
};
int main(){
    int bad=0;
    for(int j=0;j<224;j++){
        Graph g[2];
        require(g[0].read() && g[1].read());
        int result=g[0].prove()?0:g[1].prove()?1:2;
        if(result==2)++bad;
        printf("%d %c %lld %lld\n",j,"VF?"[result],g[0].nodes,g[1].nodes);
        fflush(stdout);
    }
    printf("unresolved %d\n",bad);
    return bad!=0;
}
