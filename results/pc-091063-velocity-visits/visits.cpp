#include <algorithm>
#include <array>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <limits>
#include <cfenv>
using namespace std;
static_assert(numeric_limits<double>::is_iec559 && numeric_limits<double>::digits==53);
constexpr int H=256,M=9;
struct Ball {
    double v,e;
    constexpr Ball(double x=0,double r=0):v(x),e(r){}
};
double up(double x){return x+1e-14*(1+abs(x));}
double mag(Ball a){return up(abs(a.v)+a.e);}
Ball enclose(double x,double r){return {x,up(r+1e-15*abs(x))};}
Ball operator+(Ball x,Ball y){return enclose(x.v+y.v,x.e+y.e);}
Ball operator-(Ball x,Ball y){return x+Ball(-y.v,y.e);}
Ball operator*(Ball x,Ball y){
    return enclose(x.v*y.v,abs(x.v)*y.e+x.e*(abs(y.v)+y.e));
}
Ball operator/(Ball x,double d){return enclose(x.v/d,x.e/abs(d));}
const Ball pi(3.141592653589793,1e-15),tau=2*pi;
struct Cell {double p,h,y,k; int chart; bool special;};
struct Arc {double l,r; int mask;};
struct Jet {Ball a[M];};
struct Basis {Ball c[M][14],s[M][14],co[M],si[M];};
Basis grid[H];
double fac[14];
Ball powers[14];
long long cells,roots,lifts,deep;
Ball cosine(Ball x){
    x=x-floor(x.v/tau.v+.5)*tau;
    if(!(mag(x)<3.15))abort();
    Ball z=1;
    for(int j=18;j>=1;j--)z=1-x*x*z/((2*j)*(2*j-1));
    return z+Ball(0,1e-23);
}
void setup(double p){
    powers[0]=1;for(int j=1;j<=12;j++)powers[j]=powers[j-1]*p;
    for(int i=0;i<H;i++){
        auto &b=grid[i]; b={};
        Ball t=pi*(i+.5)/H;
        for(int j=0;j<=11;j++){
            int n=23-2*j;
            Ball c=cosine(t*n),s=cosine(t*n-pi/2);
            for(int m=0;m<M;m++){
                if(j==11)b.co[m]=c,b.si[m]=s;
                else for(int d=0;d<=j;d++){
                    b.c[m][d]=b.c[m][d]+c*powers[j-d]/fac[j-d]/fac[d];
                    b.s[m][d]=b.s[m][d]+s*powers[j-d]/fac[j-d]/fac[d];
                }
                Ball cc=s*(-n)/24;s=c*n/24;c=cc;
            }
        }
        if(p>=3)for(int m=0;m<M;m++)for(int sign:{-1,1}){
            auto f=sign<0?b.c[m]:b.s[m];
            Ball q=sign<0?b.co[m]:b.si[m];
            f[13]=q/43545600/(p*p-1);
            for(int d=12;d>=0;d--){
                Ball K=11*powers[12-d]/fac[12-d]/fac[d];
                f[d]=((p*p-1)*f[d]+(d?2*p*f[d-1]:0)+(d>=2?f[d-2]:0)
                    +q*K*(p-sign+Ball(p)*d/(13-d)))/(p*p-1);
            }
        }
    }
}
double center;
struct Table {Ball c[H][M],s[H][M];};
Ball mid(Ball p,int sign){
    Ball x=1;for(int j=0;j<12;j++)x=x*p;
    Ball den=p+sign;
    if(abs(den.v)<=den.e)abort();
    Ball inv=enclose(1/den.v,den.e/(abs(den.v)*(abs(den.v)-den.e)));
    return x*inv/43545600;
}
void prepare(Table &a,Cell z){
    Ball p(z.p,z.h),t=p-center;
    for(int sign:{-1,1}){
        Ball v=0;
        if(center<3&&(!z.special||sign==1))v=mid(p,sign);
        for(int i=0;i<H;i++)for(int m=0;m<M;m++){
            auto &b=grid[i];
            auto &out=sign<0?a.c[i][m]:a.s[i][m];
            auto f=sign<0?b.c[m]:b.s[m];
            Ball q=sign<0?b.co[m]:b.si[m];
            Ball sum=0;
            for(int j=13;j>=0;j--)sum=sum*t+f[j];
            out=sum+v*q;
        }
    }
}
struct Cover {
    Arc a[100];int n=0;
    bool add(double l,double r,int mask){
        if(n && a[n-1].r==l){
            a[n-1].r=r;a[n-1].mask&=mask;
        }else a[n++]={l,r,mask};
        return n<95;
    }
};
bool gather(const Jet &j,int i,double t,double h,double tail,Cover &c,int depth){
    Ball x=(t-(i+.5)/H)*24*pi;
    double w=mag(h*24*pi);
    Ball jet[5];
    for(int d=0;d<=4;d++){
        Ball v(0,tail);
        for(int m=M-1;m>=d;m--){
            v=v*x/(m-d+1)+j.a[m].v;
            v=v+Ball(0,j.a[m].e);
        }
        jet[d]=v;
    }
    int mask=0;
    double b=tail;
    for(int d=4;d>=0;d--){
        Ball f=jet[d]+Ball(0,up(w*b));
        if(f.v>f.e)mask|=1<<(2*d);
        if(f.v< -f.e)mask|=2<<(2*d);
        b=mag(f);
    }
    if(mask&3)return true;
    if(depth>=13 || (((depth>=2 && (mask&12))||(depth>=8 && (mask&48))) && jet[0].e>w*mag(jet[1])*3))
        return c.add(t-h,t+h,mask);
    return gather(j,i,t-h/2,h/2,tail,c,depth+1)&&gather(j,i,t+h/2,h/2,tail,c,depth+1);
}
int brackets(Cell z,const Table &a,Arc *out){
    Cover c;
    double tail=z.special?24:(center<3?60:3000);
    for(int i=0;i<H;i++){
        Jet j;
        for(int m=0;m<M;m++){
            Ball x=a.c[i][m],y=a.s[i][m];
            if(z.chart)swap(x,y);
            j.a[m]=x+Ball(z.y,z.k)*y;
            if(z.special)j.a[m]=j.a[m]+grid[i].co[m]*Ball(z.p,z.h);
        }
        Ball lag=j.a[1]*j.a[1]-j.a[0]*j.a[2];
        if(lag.v< -lag.e)return 0;
        double w=mag(12*pi/H),err=tail;
        for(int m=M-1;m>=1;m--)err=up(mag(j.a[m])+w*err/(m+1));
        if(abs(j.a[0].v)>up(j.a[0].e+w*err))continue;
        if(!gather(j,i,(i+.5)/H,.5/H,tail,c,0))return -1;
    }
    if(c.n>1&&c.a[0].l==0&&c.a[c.n-1].r==1){
        auto last=c.a[--c.n];
        c.a[0].l=last.l-1;
        c.a[0].mask&=((last.mask&0x5555)<<1)|((last.mask&0xaaaa)>>1);
    }
    int count=0;
    for(int i=0;i<c.n;i++){
        Arc b=c.a[i];int m=1;
        while(m<=4 && !(b.mask&(3<<(2*m))))m++;
        if(m>4||count+m>23||b.r-b.l>.05)return -1;
        while(m--)out[count++]=b;
    }
    return count;
}
using Vec=array<double,8>;
int freq[]={8,7,5,4};
void sums(Vec *s,Vec *v,int n){
    for(int i=0;i<n;i++)for(int j=0;j<(1<<i);j++)
        for(int d=0;d<8;d++)s[j+(1<<i)][d]=s[j][d]+v[i][d];
}
bool possible(Arc *a){
    double radii=0,t[23];Vec v[23],err;
    for(int i=0;i<23;i++){
        radii+=(a[i].r-a[i].l)/2;t[i]=(a[i].l+a[i].r)/2;
        for(int d=0;d<8;d++){
            Ball b=cosine(tau*freq[d/2]*t[i]-(d%2)*pi/2);
            if(!(b.e<1e-10))abort();
            v[i][d]=b.v;
        }
    }
    if(radii>.019)return true;
    lifts++;
    for(int d=0;d<8;d++)err[d]=1e-8+(1+5.16*freq[d/2])*radii;
    Vec l[1024],r[1024],u[23];
    for(int i=0;i<23;i++){
        Vec base={};int m=0;
        for(int j=0;j<23;j++){
            double weight=t[j]+(j<i)-t[i]-.8;
            for(int d=0;d<8;d++)base[d]+=weight*v[j][d];
            if(i!=j && a[j].l+(j<i)-a[i].r<=.600000001)u[m++]=v[j];
        }
        if(m>20)return true;
        int n=m/2,L=1<<n,R=1<<(m-n);
        l[0]=base;r[0]={};
        sums(l,u,n);sums(r,u+n,m-n);
        int head[128],next[1024];
        fill(head,head+128,-1);
        for(int j=0;j<R;j++){
            int b=int(64+5*r[j][0]);next[j]=head[b];head[b]=j;
        }
        for(int j=0;j<L;j++){
            int low=max(0,int(64-5*(l[j][0]+err[0])));
            int high=min(127,int(64-5*(l[j][0]-err[0])));
            for(int h=low;h<=high;h++)for(int k=head[h];k>=0;k=next[k]){
                int d=1;
                while(d<8&&abs(l[j][d]+r[k][d])<=err[d])d++;
                if(d==8&&abs(l[j][0]+r[k][0])<=err[0])return true;
            }
        }
    }
    return false;
}
void solve(Cell z,const Table &a,int depth){
    cells++;deep=max(deep,(long long)depth);
    Arc arcs[23];
    int n=brackets(z,a,arcs);
    if(n>=0&&n<23)return;
    if(n==23){roots++;if(!possible(arcs))return;}
    if(depth>26){
        printf("FAIL p %.14g h %.14g y %.14g k %.14g chart %d special %d n %d\n",z.p,z.h,z.y,z.k,z.chart,z.special,n);
        exit(1);
    }
    double factor=1;
    if(!z.special)factor+=3e-8/((z.p-1)*(z.p-1));
    if(z.h*factor>z.k){
        z.h*=.5;
        for(int sign:{-1,1}){
            Cell b=z;b.p+=sign*z.h;
            if(z.special)solve(b,a,depth+1);
            else {Table tab;prepare(tab,b);solve(b,tab,depth+1);}
        }
    }else{
        z.k*=.5;
        for(int sign:{-1,1}){
            Cell b=z;b.y+=sign*z.k;solve(b,a,depth+1);
        }
    }
}
int main(){
    if(fegetround()!=FE_TONEAREST)abort();
    fac[0]=1;for(int j=1;j<=13;j++)fac[j]=fac[j-1]*j;
    for(int b=0;b<=112;b++){
        center=(b+.5)/16;
        if(b==112)center=1;
        setup(center);
        double lo=b/16.,hi=(b+1)/16.;
        if(b==15)hi=1-1./65536;
        if(b==16)lo=1+1./65536;
        Cell z={(lo+hi)/2,(hi-lo)/2,.5,.5,0,b==112};
        if(z.special)z.p=1,z.h=1./65536;
        Table a;prepare(a,z);
        if(z.special)z.p=0,z.h=4;
        for(int i=0;i<2;i++){z.chart=i;solve(z,a,0);}
        if(b%16==15||b==112)printf("%d %lld %lld %lld %lld\n",b,cells,roots,lifts,deep);
    }
    puts("23 excluded");
}
