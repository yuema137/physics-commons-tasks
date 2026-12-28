#include <Accelerate/Accelerate.h>
#include <cmath>
#include <vector>
#include <algorithm>
using namespace std;
constexpr int N=128,D=N*N;
struct Field { float a[D],b[D]; };
static FFTSetup fft=vDSP_create_fftsetup(7,kFFTRadix2);
void transform(Field& f,int dir){
    DSPSplitComplex z{f.a,f.b};
    vDSP_fft2d_zip(fft,&z,1,N,7,7,dir);
}
static Field k,u,t,w,l,tmp,g;
static float d[D],inv[D],mask[D];
static int idx(int x,int y){return (x+N)%N+N*((y+N)%N);}
extern "C" double run(double* a,double* grad,int steps,int order,int radius){
    static vector<Field> history;
    history.resize(100*steps*order);
    for(int y=-64;y<64;y++)for(int x=-64;x<64;x++){
        int i=idx(x,y),r=x*x+y*y;
        k.a[i]=x;k.b[i]=y;d[i]=-0.001f*r;inv[i]=r?1.f/r:0;
        mask[i]=r>0 && r<=radius*radius;
    }
    // Coordinates translated by (pi/2,pi/2); scalar and stream function are even.
    fill_n(t.a,D,0.f); t.a[1]=t.a[N-1]=.5f;
    double result=0;
    for(int s0=0;s0<200;s0++){
        bool back=s0>=100;
        int s=back?199-s0:s0;
        fill_n(u.a,D,0.f);fill_n(u.b,D,0.f);
        int m=s*40;
        for(int x=0;x<=4;x++)for(int y=x?-4:1;y<=4;y++,m++){
            float v=a[m]/(sqrt(2.)*(x*x+y*y));
            for(int sign:{1,-1}){
                int i=idx(sign*x,sign*y);
                u.a[i]=sign*x*v;u.b[i]=sign*y*v;
            }
        }
        transform(u,FFT_INVERSE);
        if(back){fill_n(g.a,D,0.f);fill_n(g.b,D,0.f);}
        for(int h=0;h<steps;h++){
            int id=(s*steps+(back?steps-1-h:h))*order;
            copy_n(t.a,D,w.a);
            for(int j0=0;j0<order;j0++){
                int j=back?j0+1:order-j0;
                Field& z=history[id+j-1];
                float c=.1f/(steps*j);
                if(!back){
                    for(int i=0;i<D;i++){
                        z.a[i]=-k.b[i]*w.a[i];z.b[i]=k.a[i]*w.a[i];
                    }
                    transform(z,FFT_INVERSE);
                    for(int i=0;i<D;i++){
                        tmp.a[i]=-u.a[i]*z.a[i]-u.b[i]*z.b[i];tmp.b[i]=0;
                    }
                    transform(tmp,FFT_FORWARD);
                    for(int i=0;i<D;i++)w.a[i]=t.a[i]+c*mask[i]*(tmp.a[i]/D+d[i]*w.a[i]);
                }else{
                    copy_n(w.a,D,tmp.a);fill_n(tmp.b,D,0.f);
                    transform(tmp,FFT_INVERSE);
                    for(int i=0;i<D;i++){
                        float r=tmp.a[i]*c;
                        g.a[i]-=r*z.a[i];g.b[i]-=r*z.b[i];
                        tmp.a[i]=r*u.a[i];tmp.b[i]=r*u.b[i];
                    }
                    transform(tmp,FFT_FORWARD);
                    for(int i=0;i<D;i++){
                        w.a[i]=mask[i]*((k.b[i]*tmp.a[i]-k.a[i]*tmp.b[i])/D+c*d[i]*w.a[i]);
                        t.a[i]+=w.a[i];
                    }
                }
            }
            if(!back)copy_n(w.a,D,t.a);
        }
        if(s0==99){
            for(int i=0;i<D;i++){
                result+=double(t.a[i])*t.a[i]*inv[i];
                t.a[i]*=2*inv[i];
            }
        }
        if(back){
            transform(g,FFT_FORWARD);
            m=s*40;
            for(int x=0;x<=4;x++)for(int y=x?-4:1;y<=4;y++,m++){
                int i=idx(x,y);
                grad[m]=sqrt(2.)*(x*g.a[i]+y*g.b[i])/(D*(x*x+y*y));
            }
        }
    }
    return result;
}
