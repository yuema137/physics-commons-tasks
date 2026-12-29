#include "2737_dct.cpp"
#include <vector>

extern "C" void evaluate(const L *basis,int rows,const L *coeff,int m,int n,L *out){
    for(int i=0;i<rows;i++)
        for(int j=0;j<m;j++){
            I sum=0;
            for(int k=0;k<n;k++)sum+=I(basis[i*n+k])*coeff[j*n+k];
            out[i*m+j]=sum/(I(1)<<60);
        }
}

extern "C" int product(const L *a,int m,int n,const L *b,int p,int q,L *bound){
    int width=n+q-1;
    std::vector<I> c((m+p-1)*width);
    for(int i=0;i<m;i++)for(int j=0;j<n;j++){
        L v=a[i*n+j];
        if(!v)continue;
        for(int k=0;k<p;k++){
            I *top=c.data()+(i+k)*width;
            I *low=c.data()+(i>=k?i-k:k-i)*width;
            for(int l=0;l<q;l++){
                I t=I(v)*b[k*q+l];
                int r=j>=l?j-l:l-j;
                top[j+l]+=t;top[r]+=t;
                low[j+l]+=t;low[r]+=t;
            }
        }
    }
    constexpr I S=10000000000000000LL;
    c[0]-=4*S*S;
    I sum=0;
    for(I t:c)sum+=t<0?-t:t;
    if(sum>4*S*S)return 1;
    *bound=(sum+4*S-1)/(4*S);
    return 0;
}
