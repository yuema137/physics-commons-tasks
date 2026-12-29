#include <bit>
#include <cstdint>
#include <cmath>
#include <algorithm>

constexpr int N=40,D=128;
struct Node {
    double u,f,g,x,y,xlo,ylo,ar,ai,br,bi,c,q,diag;
};
static_assert(sizeof(Node)==14*sizeof(double));
using Block=double[N][N];

inline double logarithm(double x,const double *tab){
    auto bits=std::bit_cast<uint64_t>(x);
    int e=int(bits>>52)-1023;
    int k=(bits>>45)&127;
    double a=std::bit_cast<double>((bits&((1ULL<<52)-1))|(1023ULL<<52));
    double t=(a-(1+k/128.0))*tab[k];
    double p=0;
    for(int j=9;j>0;j--)p=t*(tab[256+j]-p);
    return (e*tab[256]+tab[k+128])+p;
}

inline double kernel(const Node &a,const Node &b,int shift,bool mirror,bool same,
                     double xi,double eta,const double *tab){
    double r=a.u/b.u;
    if(r<1./64){
        double m=b.br*b.br+b.bi*b.bi;
        double vr=(a.ar*a.ar-a.ai*a.ai)*m,vi=2*a.ar*a.ai*m;
        double x=-2*a.ar*b.br+r*vr,y=-2*a.ai*b.br+r*vi;
        double h=x*r,k=y*r;
        double p=0,q=0;
        for(int l=r<1./1024?9:22;l>=2;l--){
            double tmp=tab[256+l]-(h*p-k*q);
            q=-(h*q+k*p);
            p=tmp;
        }
        return a.f*b.g*(2*((x*x-y*y)*p-2*x*y*q-vr)-4*b.u*a.c*b.br);
    }
    double dx=(a.x-b.x)+(a.xlo-b.xlo);
    double dy=(a.y-b.y)+(a.ylo-b.ylo);
    double sy=(a.y+b.y)+(a.ylo+b.ylo);
    double d=dx*dx+dy*dy,plus=dx*dx+sy*sy;
    double norm=b.x*b.x+b.y*b.y;
    if(same)d=a.diag;
    else if(shift>=-1&&shift<=1){
        double t=(xi-eta)-2*shift;
        d/=t*t;
    }
    if(mirror){
        double t=(2+xi)+eta;
        plus/=t*t;
    }
    double ratio=(d/norm)*(plus/norm);
    double v=-logarithm(ratio,tab)+4*a.q*b.br/b.u;
    return a.f*b.g*v/(r*r);
}

template<int K>
void left(const double *p,const Block &a,double (&b)[K][N]){
    for(int i=0;i<K;i++){
        std::fill(b[i],b[i]+N,0.);
        for(int j=0;j<N;j++)
            for(int k=0;k<N;k++)b[i][k]+=p[N*i+j]*a[j][k];
    }
}

extern "C" int compute(const Node *src,const double *tab,const double *xi,const double *dct,
                       const double *low,const double *logs,double *matrix,double *high,double *maxima){
    for(int i=0;i<D;i++)for(int j=0;j<D;j++){
        Block a,t,u,v;
        double proj[4][N];
        int shift=j-i;
        bool mirror=i==0&&j==0;
        double mx=0;
        for(int k=0;k<N;k++)for(int l=0;l<N;l++){
            double x=kernel(src[i*N+k],src[j*N+l],shift,mirror,i==j&&k==l,xi[k],xi[l],tab);
            if(!(std::abs(x)<100))return 1;
            a[k][l]=x;
            mx=std::max(mx,std::abs(x));
        }
        maxima[i*D+j]=mx;
        left(dct,a,t);
        for(int k=0;k<N;k++)for(int l=0;l<N;l++)u[k][l]=t[l][k];
        left(dct,u,v);
        double hx=0,hy=0;
        for(int k=0;k<N;k++)for(int l=0;l<N;l++){
            if(l>=4)hx+=std::abs(v[k][l]);
            if(k>=4)hy+=std::abs(v[k][l]);
        }
        high[i*D+j]=5*hx;
        high[D*D+i*D+j]=hy;
        left(low,a,proj);
        for(int p=0;p<4;p++)for(int q=0;q<4;q++){
            double r=0;
            for(int k=0;k<N;k++)r+=proj[p][k]*low[q*N+k];
            if(std::abs(shift)<=1){
                for(int edge=shift!=0;edge<=(shift!=0||mirror);edge++){
                    auto w=logs+((edge*4+p)*4+q)*N*N;
                    double h=0;
                    for(int k=0;k<N;k++){
                        double g=0;
                        auto &x=src[i*N+(shift==1?N-1-k:k)];
                        for(int l=0;l<N;l++){
                            auto &y=src[j*N+(shift==-1?N-1-l:l)];
                            g+=w[k*N+l]*(y.g*y.u*y.u);
                        }
                        h+=g*(x.f/(x.u*x.u));
                    }
                    r+=((shift==1?p:shift==-1?q:0)%2?2:-2)*h;
                }
            }
            matrix[(4*i+p)*4*D+4*j+q]=r;
        }
    }
    return 0;
}
