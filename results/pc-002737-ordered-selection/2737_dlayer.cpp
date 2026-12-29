#include "2737_bins.cpp"

extern "C" int diagonal(const char *source,int ns,const char *target,int nt,
                        const char *grid,const char *coeff,char *result){
    std::vector<Source> src(ns);
    std::vector<Target> tar(nt);
    Entry table[17*33];
    I constant[22];
    std::memcpy(src.data(),source,ns*sizeof(Source));
    std::memcpy(tar.data(),target,nt*sizeof(Target));
    std::memcpy(table,grid,sizeof(table));
    std::memcpy(constant,coeff,sizeof(constant));
    const I pi=constant[0],ln2=constant[1];
    std::array<Moment,128> M{};
    std::array<std::vector<int>,128> ids;
    for(int j=0;j<ns;j++){
        auto &s=src[j];
        if(s.k< -1||s.k>126)return 1;
        auto &m=M[s.k+1];
        ids[s.k+1].push_back(j);
        m.w=m.w+s.w;
        m.logz=m.logz+s.w*(s.logz-C{0,s.v>pi?2*pi:0});
        C a=s.w,b=s.w;
        for(int n=1;n<=N;n++){
            a=a*scale(s.z,-1);
            b=b*s.inv;
            m.pos[n]=m.pos[n]+a;
            m.neg[n]=m.neg[n]+b;
        }
    }
    for(int i=0;i<nt;i++){
        const auto &t=tar[i];
        if(t.l< -1||t.l>42)return 2;
        I total=0;
        for(int k=-1;k<=126;k++){
            if(ids[k+1].empty())continue;
            const auto &m=M[k+1];
            int d=int(t.l)-k;
            if(d>=5){
                C p={S,0};
                for(int n=1;n<=N;n++){
                    int e=1-(d-1)*(n-1);
                    if(e< -114)break;
                    p=p*scale(t.a,-1);
                    total-=scale(p*m.neg[n],e).x/n;
                }
            }else if(d<=-5){
                total+=scale(m.w*(t.loga-C{d*ln2,0})-m.logz,d).x;
                C p={S,0};
                for(int n=1;n<=N;n++){
                    int e=d+(d+1)*n;
                    if(e< -114)break;
                    p=p*t.inv;
                    total-=scale(p*m.pos[n],e).x/n;
                }
            }else{
                C a=scale(t.a,-d);
                for(int j:ids[k+1]){
                    auto &s=src[j];
                    C z=s.z-a;
                    I x=mag(z.x),y=mag(z.y);
                    bool swap=x<y;
                    if(swap)std::swap(x,y);
                    I side=s.v>pi ? S : s.angle-scale({t.angle,0},-d).x;
                    if(x<S/256||x>35*S)return 3;
                    int e=0;
                    while(x<S){x*=2;y*=2;e--;}
                    while(x>=2*S){x>>=1;y>>=1;e++;}
                    int r=int((x+S/32)>>92),q=int((y+S/32)>>92);
                    auto &b=table[(r-16)*33+q];
                    C h=C{x-r*(S/16),y-q*(S/16)}*b.inv;
                    C p{};
                    for(int n=20;n>0;n--)p=h*(C{constant[n+1],0}-p);
                    C l=b.lg+p;
                    l.x+=e*ln2;
                    if(swap)l.y=pi/2-l.y;
                    if(z.x<0)l.y=pi-l.y;
                    if(z.y<0)l.y=-l.y;
                    I center=(s.v+t.u)/2+(mag(side)<64?0:(side>0?pi/2:-pi/2));
                    while(l.y-center>pi)l.y-=2*pi;
                    while(l.y-center< -pi)l.y+=2*pi;
                    if(mag(l.y-center)>2*S)return 4;
                    total+=scale(s.w*(l-s.logz),d).x;
                }
            }
        }
        std::memcpy(result+i*sizeof(I),&total,sizeof(I));
    }
    return 0;
}
