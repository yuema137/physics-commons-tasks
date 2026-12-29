#include <cstdint>
using I = __int128;
using L = int64_t;

extern "C" void transform(const L *input, int m, int n, const L *cosines, L *output){
    for(int j=0;j<=n;j++){
        for(int row=0;row<m;row++){
            I sum=0;
            for(int k=0;k<=n;k++){
                const L w=cosines[(j*k)%(2*n)];
                sum+=I(input[row*(n+1)+k])*w*(k==0||k==n?1:2);
            }
            output[row*(n+1)+j]=sum/(I(1)<<60)/n/(j==0||j==n?2:1);
        }
    }
}
