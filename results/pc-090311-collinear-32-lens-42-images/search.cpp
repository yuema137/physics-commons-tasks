// collinear multiplane lens image count: evolutionary search. g++ -O3 -march=native -ffast-math -o lens lens.cpp ; ./lens "3 2" seed seconds out [nstart]
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <complex>
#include <vector>
#include <random>
#include <algorithm>
#include <chrono>
#include <sstream>
#include <cstring>
using namespace std;typedef complex<double> C;
int K;vector<int> g;struct L{vector<vector<double>> a,m;vector<double> e;};mt19937_64 R;
double U(){return uniform_real_distribution<>()(R);}double G(){static normal_distribution<> n;return n(R);}
// F(z), Fz, Fzb
inline C F(const L&l,C z,C&Fz,C&Fw){C p=0,pz=0,pw=0,c=z,cz=1,cw=0;for(int i=0;i<K;i++){C s=0,ds=0;C b=conj(c);for(int j=0;j<g[i];j++){C q=1./(b-l.a[i][j]);s+=l.m[i][j]*q;ds-=l.m[i][j]*q*q;}
    // conj(c) derivatives: d/dz conj(c)=conj(cw), d/dzb conj(c)=conj(cz)
    double e=l.e[i];C n=(1+e)*c-e*p-s,nz=(1+e)*cz-e*pz-ds*conj(cw),nw=(1+e)*cw-e*pw-ds*conj(cz);p=c;pz=cz;pw=cw;c=n;cz=nz;cw=nw;}Fz=cz;Fw=cw;return c;}
struct Res{int n;vector<C> r;};
bool newton(const L&l,C z,bool real,C&out){C a,b;C f=F(l,z,a,b);double nf=abs(f);if(!(nf<1e12))return false;for(int k=0;k<60;k++){double J=norm(a)-norm(b);C d;
    if(real){double t=(a+b).real();if(t==0)return false;d=-f.real()/t;}else{if(J==0)return false;d=-(conj(a)*f-b*conj(f))/J;}
    double t=1;C z2,a2,b2,f2;double n2;int q=0;for(;q<8;q++){z2=z+t*d;f2=F(l,z2,a2,b2);n2=abs(f2);if(n2<nf*(1-.1*t))break;t*=.4;}
    if(q==8){return false;}
    double st=abs(t*d);z=z2;f=f2;a=a2;b=b2;nf=n2;if(nf<1e-11*(1+abs(z))&&st<1e-9*(1+abs(z))+1e-13){out=z;return fabs(norm(a)-norm(b))>1e-9;}}
  return false;}
int count(const L&l,int ns,vector<C>*seed,vector<C>&rt){rt.clear();auto add=[&](C z){if(z.imag()<0)z=conj(z);for(C r:rt)if(abs(r-z)<1e-7*(1+abs(z)))return;rt.push_back(z);};
  C o;auto tryp=[&](C z){if(newton(l,z,false,o)){if(fabs(o.imag())<1e-9){if(newton(l,o.real(),true,o))add(o.real());}else add(o);}};
  if(seed)for(C z:*seed){if(z.imag()==0){if(newton(l,z,true,o))add(o);}else tryp(z);}
  for(int s=0;s<ns;s++){double u=U();double c;int i=(int)(U()*K);
    if(u<.35){c=l.a[0][(int)(U()*g[0])];double r=exp(log(1e-3)+U()*log(5e3));if(U()<.45){if(newton(l,c+(U()<.5?r:-r),true,o))add(o);}else{double t=M_PI*U();tryp(C(c+r*cos(t),r*sin(t)));}}
    else if(u<.7&&rt.size()){C z=rt[(int)(U()*rt.size())];double r=exp(log(1e-3)+U()*log(1e3));if(z.imag()==0&&U()<.6){if(newton(l,z.real()+r*G(),true,o))add(o);}else tryp(z+r*C(G(),G()));}
    else{double x=3*G();if(U()<.5){if(newton(l,x,true,o))add(o);}else tryp(C(x,fabs(1.5*G())));}}
  int n=0;for(C r:rt)n+=r.imag()==0?1:2;return n;}
void rnd(L&l){l.a.assign(K,{});l.m=l.a;l.e.assign(K,0);double sc=1;for(int i=0;i<K;i++){if(i)l.e[i]=exp(1.5*G());for(int j=0;j<g[i];j++){l.a[i].push_back(1.2*G());l.m[i].push_back(exp(-1+1.5*G()));}if(U()<.3)for(int j=0;j<g[i];j++){l.a[i][j]=j%2?-l.a[i][0]:l.a[i][j];l.m[i][j]=j%2?l.m[i][0]:l.m[i][j];}}}
int main(int c,char**v){stringstream ss(v[1]);int q;while(ss>>q)g.push_back(q);K=g.size();R.seed(atoi(v[2]));double T=atof(v[3]);int ns=c>5?atoi(v[5]):1500;auto t0=chrono::steady_clock::now();auto el=[&]{return chrono::duration<double>(chrono::steady_clock::now()-t0).count();};
  int best=0;long it=0;L cur;vector<C> cr,rt;int cn=-1,stall=0;int hist[400]={};
  while(el()<T){it++;L n;if(cn<0||stall>2500){L b;int bn=-1;vector<C> br;for(int k=0;k<40;k++){rnd(n);int z=count(n,ns/2,0,rt);if(z>bn){bn=z;b=n;br=rt;}}cur=b;cn=bn;cr=br;stall=0;}
    n=cur;double s=pow(10,-3.5*U());bool one=U()<.5;int pick=(int)(U()*20);int id=0;for(int i=0;i<K;i++){if(i){if(!one||id++%7==pick%7)n.e[i]*=exp(s*2*G());}for(int j=0;j<g[i];j++){if(!one||U()<.2)n.a[i][j]+=s*G();if(!one||U()<.2)n.m[i][j]*=exp(2*s*G());}}
    int z=count(n,ns/4,&cr,rt);if(z>=cn-0&&z>cn-1){if(z>=cn){if(z>cn){z=max(z,count(n,ns*2,&rt,cr));cr=cr;rt=cr;stall=0;}cur=n;cn=z;cr=rt;}}stall++;
    if(cn>best){best=cn;printf("%ld %.0f count %d\n",it,el(),best);fflush(stdout);FILE*f=fopen(v[4],"w");fprintf(f,"%d\n",best);for(int i=0;i<K;i++){fprintf(f,"e %.17g\n",cur.e[i]);for(int j=0;j<g[i];j++)fprintf(f,"a %.17g m %.17g\n",cur.a[i][j],cur.m[i][j]);}for(C r:cr)fprintf(f,"r %.17g %.17g\n",r.real(),r.imag());fclose(f);}
    if(stall==2500)hist[cn]++;}
  printf("done %ld best %d hist:",it,best);for(int i=0;i<400;i++)if(hist[i])printf(" %d:%d",i,hist[i]);puts("");}
