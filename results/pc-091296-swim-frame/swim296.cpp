#include <algorithm>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <limits>
using namespace std;
static_assert(numeric_limits<double>::is_iec559);
struct I {
    double l,h;
    I(double x=0):l(x),h(x){}
    I(double a,double b):l(a),h(b){}
};
I pad(double x,double y){
    if(!(x<=y && x>=-1e6 && y<=1e6)) abort();
    return {x-0x1p-31,y+0x1p-31};
}
I operator+(I a,I b){return pad(a.l+b.l,a.h+b.h);}
I operator-(I a){return {-a.h,-a.l};}
I operator-(I a,I b){return a+(-b);}
I operator*(I a,I b){
    double u=a.l*b.l,v=a.l*b.h,w=a.h*b.l,x=a.h*b.h;
    return pad(min(min(u,v),min(w,x)),max(max(u,v),max(w,x)));
}
I operator/(I a,I b){
    if(b.l<=0) abort();
    return a*pad(1/b.h,1/b.l);
}
I sq(I x){I y=x*x; return {max(0.,y.l),y.h};}
I trig(I x,int odd){
    double m=(x.l+x.h)/2;
    I d=x-I(m), t=1, y=0;
    for(int k=0;k<=32;k++){
        if(k%2==odd) y=y+(k%4<2?t:-t);
        t=t*I(m)/I(k+1);
    }
    double r=max(-d.l,d.h);
    return y+I(-r,r)+I(-0x1p-26,0x1p-26);
}
using M=I[2][2];
bool test(I s,I d,int stage){
    if(!stage && (s+d).l>3.142)return true;
    if(!stage && (s+d).h< -3.142)return true;
    if(!stage && (s-d).l>3.142)return true;
    if(!stage && (s-d).h< -3.142)return true;
    I r2=sq(s)+sq(d);
    if(stage && r2.l>(stage==1?.81001:.22091)) return true;
    I B[3][3]={{3,0,0},{0,4,0},{0,0,I(2)/3}},E[3][2]={};
    I H[2][3],V[2][3];
    for(int k=0;k<2;k++){
        int j=2*k-1;
        I a=j*s-d, x=-trig(a,1),y=trig(a,0);
        I *h=H[k],*v=V[k];
        h[0]=x;h[1]=y;h[2]=j*y/2;
        v[0]=-y;v[1]=x;v[2]=j*x/2;
        for(int i=0;i<3;i++){
            for(int l=0;l<3;l++)
                B[i][l]=B[i][l]+h[i]*h[l]+(i==2?j*h[l]:I(0))+(l==2?j*h[i]:I(0));
            E[i][0]=E[i][0]+h[i]+(i==2?I(2*j)/3:I(0));
            E[i][1]=E[i][1]-j*h[i]-(i==2?I(2)/3:I(0));
        }
        B[2][2]=B[2][2]+I(2)/3;
    }
    I Q[3][3],A[3][2]={};
    for(int i=0;i<3;i++)for(int j=0;j<3;j++){
        int a=(i+1)%3,b=(i+2)%3,c=(j+1)%3,e=(j+2)%3;
        Q[i][j]=B[a][c]*B[b][e]-B[a][e]*B[b][c];
    }
    I det=0;
    for(int i=0;i<3;i++)det=det+B[0][i]*Q[0][i];
    if(det.l<=1) return false;
    for(int i=0;i<3;i++)for(int j=0;j<3;j++){
        Q[i][j]=Q[i][j]/det;
        for(int a=0;a<2;a++) A[i][a]=A[i][a]-Q[i][j]*E[j][a];
    }
    M D={},C={},K={{1,-I(3)/5},{I(3)/5,1}};
    for(int i=0;i<2;i++)for(int j=0;j<2;j++){
        D[i][j]=i==j?I(2)/3:I(0);
        for(int k=0;k<3;k++)D[i][j]=D[i][j]+E[k][i]*A[k][j]/2;
    }
    if(!stage){
        M J={},L={};
        for(int i=0;i<2;i++)for(int j=0;j<2;j++)
            J[i][j]=K[i][0]*D[0][j]+K[i][1]*D[1][j];
        for(int i=0;i<2;i++)for(int j=0;j<2;j++)
            L[i][j]=(J[i][j]+J[j][i])/2-I(i==j?306:0)/10000
                -I(35)/100*(D[i][0]*D[0][j]+D[i][1]*D[1][j]);
        return L[0][0].l>0 && (L[0][0]*L[1][1]-sq(L[0][1])).l>0;
    }
    I detD=D[0][0]*D[1][1]-D[0][1]*D[1][0];
    if(detD.l<.001) return false;
    for(int i=0;i<2;i++)for(int j=0;j<2;j++)
        C[i][j]=(D[1-i][1-i]*K[i][j]-D[i][1-i]*K[1-i][j])/detD;
    M W={};
    if(stage==1){
        W[0][0]=I(46)/100;W[1][1]=I(155)/1000;
        W[0][1]=W[1][0]=I(35)/1000;
    }
    if(stage==2){W[0][0]=I(64)/100;W[1][1]=I(13)/100;}
    M P={},U={},L={};
    for(int i=0;i<2;i++)for(int j=0;j<2;j++){
        P[i][j]=W[i][0]*C[0][j]+W[i][1]*C[1][j];
        U[i][j]=P[i][j]-I(stage==2 && i==j?2:0);
    }
    for(int i=0;i<2;i++)for(int j=0;j<2;j++)
        L[i][j]=(P[i][j]+P[j][i])/2-(U[i][0]*U[j][0]+U[i][1]*U[j][1])/4
                 -(stage==2?I(i==j):W[i][j]*I(5)/4);
    if(!(L[0][0].l>0 && (L[0][0]*L[1][1]-sq(L[0][1])).l>0)
        && (!stage || (sq(s)*L[0][0]+sq(d)*L[1][1]+2*s*d*L[0][1]).l<=0))return false;
    if(stage<2)return true;
    if((sq(A[2][0])+sq(A[2][1]-I(14)/27)).h>=.0048)return false;
    I F[3]={A[2][1]*A[1][0]-A[2][0]*A[1][1],
            A[2][0]*A[0][1]-A[2][1]*A[0][0],0};
    M Z={};
    for(int k=0;k<2;k++){
        int j=2*k-1;
        I h[2]={1,-j},v[2]={};
        for(int i=0;i<2;i++)for(int l=0;l<3;l++){
            h[i]=h[i]+(H[k][l]+I(l==2?j:0))*A[l][i];
            v[i]=v[i]+V[k][l]*A[l][i];
        }
        for(int i=0;i<2;i++)for(int l=0;l<2;l++)
            Z[i][l]=Z[i][l]+(j*s-d)*(v[i]*h[l]+h[i]*v[l])/2;
        for(int i=0;i<3;i++)for(int l=0;l<3;l++)
            F[i]=F[i]-Q[i][l]*(V[k][l]*(j*h[1]+h[0])
                        +(H[k][l]+I(l==2?j:0))*(j*v[1]+v[0]));
    }
    I e=0;
    for(int i=0;i<2;i++)for(int j=0;j<2;j++)
        e=e+sq(Z[i][0]*C[0][j]+Z[i][1]*C[1][j]);
    if(e.h>=.66)return false;
    I triple=0;
    for(int i=0;i<3;i++){
        int j=(i+1)%3,l=(i+2)%3;
        triple=triple+F[i]*(A[j][0]*A[l][1]-A[j][1]*A[l][0]);
    }
    return triple.h<0;
}
long leaves;
void cover(double x,double y,double h,int stage){
    if(test({x-h,x+h},{y-h,y+h},stage)){leaves++;return;}
    if(h<0x1p-18){printf("failed %d %.10f %.10f\n",stage,x,y);exit(1);}
    for(int i:{-1,1})for(int j:{-1,1})cover(x+i*h/2,y+j*h/2,h/2,stage);
}
int main(){
    for(int stage=2;stage>=0;stage--){
        leaves=0;
        if(!stage){
            for(int i=-13;i<13;i++)for(int j=-13;j<13;j++)
                cover((2*i+1)/8.,(2*j+1)/8.,.125,stage);
        }else cover(0,0,1,stage);
        printf("stage %d passed: %ld leaves\n",stage,leaves);
        fflush(stdout);
    }
}
