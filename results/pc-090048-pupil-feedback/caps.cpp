// PC-90048: boundary integral certificate, integer intervals in units 1e-9.
#include <algorithm>
#include <array>
#include <cmath>
#include <iostream>
#include <stdexcept>
using namespace std;
using I = long long;
constexpr I u=1000000000, h=20000, Lh=24000, piLo=3141592653, piHi=3141592654;
constexpr int n=1024;
I cs[n+1],sn[n+1];
I down(I p) {return p/u-(p%u<0);}
I up(I p) {return -down(-p);}
I root(I p) {
    I q=sqrt(double(p));
    while(q*q>p) --q;
    while((q+1)*(q+1)<=p) ++q;
    return q;
}
I dist(I a,I b) {return max({a,-b,0LL});}
struct Span {I lo,hi;};
using Box=array<Span,3>;
long long countBoxes;
int deepest;

bool pass(Box x, I a, int m) {
    auto [r,d,t]=x;
    I credit=down(h*(a*96/10+3200*down(r.lo*r.lo)));
    I M=0, sum=0;
    for(int j=0;j<n;j+=n/m) {
        int k=j+n/m;
        I cl=cs[k],ch=cs[j]+1;
        I xl=d.lo+down(cl*(cl<0?r.hi:r.lo));
        I xh=d.hi+up(ch*(ch<0?r.lo:r.hi));
        I sl=min(sn[j],sn[k]), sh=max(sn[j],sn[k])+1;
        I yl=down(r.lo*sl), yh=up(r.hi*sh);
        I lo=root(xl*xl+yl*yl),hi=root(xh*xh+yh*yh)+1;
        I near=dist(lo-934000000,hi-934000000);
        I peak=a-16*down(near*near);
        if(peak<=0) continue;
        I dl=yl*u/hi, dh=(yh*1001000000+lo-1)/lo;
        I angle=max(0LL,t.lo-dh);
        M=max(M,peak-down(angle*angle)/100);
        I far=max(hi-934000000,934000000-lo);
        I base=a-16*up(far*far);
        if(base<=0) continue;
        I plus=t.hi+dh, minus=max(t.hi-dl,dh-t.lo);
        I weight=max(0LL,base-(up(plus*plus)+99)/100)
                +max(0LL,base-(up(minus*minus)+99)/100);
        I v=min(u,(d.hi*sh+lo-1)/lo);
        I mult=u-up(up(r.hi*24024000000LL)*up(v*sh));
        if(mult<0) throw runtime_error("negative coefficient");
        sum+=down(weight*mult);
    }
    I lhs=credit+down(down(piLo*r.lo)*(sum/m));
    I rhs=16*up((root(h*(r.hi+h))+1)*(M+Lh))+up(up(piHi*Lh)*(r.hi+13334));
    return lhs>rhs;
}

void cover(Box x,I a,int depth) {
    for(int m=32;m<=n;m*=2)
        if(pass(x,a,m)) {
            ++countBoxes;
            deepest=max(deepest,depth);
            return;
        }
    if(depth>=40) {
        for(auto s:x) cerr<<s.lo<<":"<<s.hi<<" ";
        throw runtime_error("inconclusive box");
    }
    int j=0;
    for(int k=1;k<3;k++)
        if((x[k].hi-x[k].lo)>(k==2?30:1)*(x[j].hi-x[j].lo)) j=k;
    I mid=(x[j].lo+x[j].hi)/2;
    Box y=x;
    x[j].hi=mid;
    y[j].lo=mid;
    cover(x,a,depth+1);
    cover(y,a,depth+1);
}

int main() {
    for(int j=0;j<=n;j++)
        if(!(cin>>cs[j]>>sn[j]) || abs(cs[j])>u || sn[j]<0 || sn[j]>u)
            throw runtime_error("node input");
    for(I a:{17600000LL,18700000LL,19300000LL}) {
        countBoxes=deepest=0;
        cover({{{27000000,40500000},{850000000,1000000000},{0,1500000000}}},a,0);
        cout<<a<<" "<<countBoxes<<" "<<deepest<<endl;
    }
}
