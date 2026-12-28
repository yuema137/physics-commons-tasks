#include <cmath>
#include <algorithm>
#include <cstdio>
#include <cstdlib>
#include <limits>
#include <cfenv>
using namespace std;
constexpr double P=0x1.921fb54442d18p+1;
void guard(bool ok,int line){if(!ok){fprintf(stderr,"guard %d\n",line);exit(2);}}
#define require(ok) guard((ok),__LINE__)
struct Pair{double s,c;};
Pair sc(double x){
 int n=int(x/(P/2)+(x<0?-.5:.5));
 x-=n*(P/2);
 require(abs(x)<.8 && abs(n)<=12);
 double w=1,s=0,c=1;
 for(int j=1;j<=18;j++){
  w=w*x/j;
  (j%2?s:c)+=(j&2?-w:w);
 }
 switch((n+16)%4){
 case 0:return {s,c};
 case 1:return {c,-s};
 case 2:return {-s,-c};
 default:return {-c,s};
 }
}
struct State{double x,y,p,q;};
long long count0,steps;
int depth,last;
double low(double a,double b,double c){
 return a+b+c-sqrt(.5*((a-b)*(a-b)+(a-c)*(a-c)+(b-c)*(b-c)));
}
struct J{
 double t,u,v;
 J(double z=0,double a=0,double b=0):t(z),u(a),v(b){}
 J operator+(J x)const{return {t+x.t,u+x.u,v+x.v};}
 J operator-(J x)const{return {t-x.t,u-x.u,v-x.v};}
 J operator*(J x)const{return {t*x.t,t*x.u+u*x.t,t*x.v+v*x.t};}
 J operator/(double a)const{return {t/a,u/a,v/a};}
};
J operator*(double a,J b){return {a*b.t,a*b.u,a*b.v};}
void step(State &s,State &d,State &e){
 J x[19]={{s.x,d.x,e.x},{s.p/8,d.p/8,e.p/8}},y[19]={{s.y,d.y,e.y},{s.q/8,d.q/8,e.q/8}},S[3][17],C[3][17],w[3][17];
 for(int k=0;k<=16;k++){
  J z[3]={2*x[k],y[k]-x[k],y[k]+x[k]};
  for(int j=0;j<3;j++){
   if(k==0){auto [a,b]=sc(z[j].t);S[j][k]={a,b*z[j].u,b*z[j].v};C[j][k]={b,-a*z[j].u,-a*z[j].v};continue;}
   w[j][k]=k*z[j];
   J u,v;
   for(int n=1;n<=k;n++){u=u+w[j][n]*C[j][k-n];v=v-w[j][n]*S[j][k-n];}
   S[j][k]=u/k;C[j][k]=v/k;
  }
  x[k+2]=(S[1][k]-S[2][k]-2*S[0][k])/(128*(k+1)*(k+2));
  y[k+2]=-3*(S[1][k]+S[2][k])/(128*(k+1)*(k+2));
 }
 J X,Y,V,W;
 for(int k=18;k>=0;k--){X=X+x[k];Y=Y+y[k];V=V+(8*k)*x[k];W=W+(8*k)*y[k];}
 s={X.t,Y.t,V.t,W.t};d={X.u,Y.u,V.u,W.u};e={X.v,Y.v,V.v,W.v};
}
double norm(State d){return sqrt(3*d.x*d.x+d.y*d.y+d.p*d.p+d.q*d.q/3);}
double eig(State s){
 double a=sc(2*s.x).c,b=sc(s.y-s.x).c,c=sc(s.y+s.x).c;
 require(abs(s.x)<9 && abs(s.y)<12 && abs(s.p)<3 && abs(s.q)<5);
 require(s.p*s.p+s.q*s.q/3+3-a-b-c<5.509);
 return low(a,b,c);
}
bool arc(double y,double a,double dy,double da,bool back,int num){
 auto Y=sc(y),A=sc(a);
 double v=sqrt(3.5+2*Y.c);
 State s={0,y,v*A.c,(back?-1:1)*sqrt(3.)*v*A.s};
 double k=-Y.s/(v*v)*dy;
 State d={0,dy,s.p*k,s.q*k},f={0,0,-v*A.s*da,(back?-1:1)*sqrt(3.)*v*A.c*da};
 double err=.7*dy*dy+.83*dy*da+1.18*da*da+1e-10,L=eig(s);
 double r=norm(d)+norm(f)+err+1e-10;
 if(!(r<=.65))return false;
 int mask=1;
 for(int i=1;i<=88;i++){
  ++steps;
  State b=s;step(s,d,f);double N=eig(s);
  double u=(3-max(-3.,.5*(L+N)-3*(.0511+.75*r)))/27.71;
  double before=r;
  err=err*(1+u+.6*u*u)+.245*r*(r-err)+2e-9; L=N;
  r=norm(d)+norm(f)+err+1e-10;
  if(!(r<=.65))return false;
  double e=1.167*r+1e-9,h=1.167*max(r,before)+1e-9+1./128;
  double X=2*s.x,B=s.y-s.x,C=s.y+s.x,xx=2*b.x,bb=b.y-b.x,cc=b.y+b.x;
  double m[]={B,X-2*P,C-2*P,B,X-2*P,C-2*P};
  double n[]={bb,xx-2*P,cc-2*P,bb,xx-2*P,cc-2*P};
  double speeds[]={s.p-s.q,2*s.p,s.p+s.q,s.q-s.p,-2*s.p,-s.p-s.q};
  for(int j=0;j<num;++j)if((mask>>j&1)&&speeds[j]>=-.501-2*r&&min(m[j],n[j])<=h&&max(m[j],n[j])>=-h)mask|=2<<j;
  if(mask>>num)return false;
  int allowed=0;
  int cx[]={0,0,1,1,1,0},cb[]={0,-1,-1,-1,0,0},ccell[]={0,0,0,1,1,1};
  for(int j=0;j<num;j++)if(X>=2*P*cx[j]-e&&X<=2*P*(cx[j]+1)+e&&B>=2*P*cb[j]-e&&B<=2*P*(cb[j]+1)+e&&C>=2*P*ccell[j]-e&&C<=2*P*(ccell[j]+1)+e)allowed|=1<<j;
  mask&=allowed;
  if(!mask){last=max(i,last);return true;}
 }
 return false;
}
void check(double l,double r,double a,double b,int k,bool negativeLong){
 double y=(l+r)/2,t=(a+b)/2;
 bool back=y<2.76;
 double dy=(r-l)/2+1e-13,da=(b-a)/2+1e-13;
 if(arc(y,t,dy,da,back,back==negativeLong?6:3)||(k>8&&arc(y,t,dy,da,!back,back==negativeLong?3:6))){
   count0++;depth=max(depth,k);return;
 }
 if(k>=38){printf("FAIL %.12f %.12f %lld %lld\n",y,t,count0,steps);exit(1);}
 if(r-l>2*(b-a)){check(l,y,a,b,k+1,negativeLong);check(y,r,a,b,k+1,negativeLong);}
 else{check(l,r,a,t,k+1,negativeLong);check(l,r,t,b,k+1,negativeLong);}
}
int main(){
 static_assert(numeric_limits<double>::is_iec559 && numeric_limits<double>::digits==53);
 require(fegetround()==FE_TONEAREST);
 long long total=0,work=0;
 int deepest=0,latest=0;
 for(int sign=0;sign<=1;++sign)for(int i=0;i<63;i++){
  count0=steps=depth=last=0;
  check(i*.1,(i+1)*.1,0,1.571,0,sign==1);
  total+=count0;work+=steps;deepest=max(deepest,depth);latest=max(latest,last);
  printf("%d %d %lld %lld %d %d\n",sign,i,count0,steps,depth,last);fflush(stdout);
 }
 printf("PASS %lld cells %lld steps max depth %d last step %d\n",total,work,deepest,latest);
}
