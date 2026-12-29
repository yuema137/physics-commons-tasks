#include <algorithm>
#include <cstdint>
#include <iostream>
#include <vector>
using namespace std;
using W = uint64_t;

int main(int argc, char **argv) {
    if (argc != 5) return 2;
    const int m = stoi(argv[1]), d = stoi(argv[2]), z = stoi(argv[3]), steps = stoi(argv[4]);
    if (m<2 || m>4 || d<4 || d>22 || d%m || z <= 0 || z > 4000 || steps < 1) return 2;
    const int n = 1 << d;
    constexpr W scale = 1000000000000ULL, limit = 100000000000000ULL;
    // Low d bits: axial wires. Next m bits: row wires. Last: column wire.
    int last = n << m;
    vector<W> a(2*last);
    vector<int> high;
    for (int i=0;i<n;i++) {
        int k=__builtin_popcount(i);
        if (k>=4 && k%2==0) high.push_back(i);
    }
    for (int i: high) a[i]=scale;
    auto ceilz=[&](W x) { return (x*z+9999)/10000; };
    for (int step=1;step<=steps;step++) {
        for (int i=0;i<d;i++) {
            int p=1<<i, q=n<<(i%m);
            bool row=i+m<d, col=i%m!=m-1;
            for (int j=0;j<last;j+=2*q)
                for (int k=j;k<j+q;k+=2*p)
                    for (int b=k;b<k+p;b++) {
                        W *x=&a[b];
                        W v=ceilz(x[0]);
                        W single=ceilz(x[p]+x[q]+x[last]);
                        W zero=x[0]+ceilz(x[p+q]+x[q+last]+x[p+last]);
                        if (max({zero,single,v})>limit) return 3;
                        x[0]=zero;
                        x[p]=single;
                        x[q]=row?single:0;
                        x[last]=col?single:0;
                        x[p+q]=row?v:0;
                        x[p+last]=col?v:0;
                        x[q+last]=row&&col?v:0;
                        x[p+q+last]=0;
                    }
        }
        for (int i=0;i<n;i++) {
            int k=__builtin_popcount(i);
            if (k<4 || k%2) a[i]=0;
        }
        W upper=*max_element(a.begin(),a.end());
        cout<<step<<" "<<upper<<endl;
        if (upper<scale) return 0;
    }
    return 1;
}
