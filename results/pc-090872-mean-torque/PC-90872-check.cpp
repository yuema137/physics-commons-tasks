#include <array>
#include <cmath>
#include <cstdio>
#include <limits>

constexpr int n = 224;
constexpr double pi = 3.141592653589793;
static_assert(std::numeric_limits<double>::is_iec559);

double sine(int j) {
    j = (j % n + n) % n;
    if (j > n/2) return -sine(n-j);
    if (j > n/4) return sine(n/2-j);
    double x = (2*pi*j)/n, t = x, sum = x;
    for (int i=1; i<=14; ++i) {
        t *= -x*x/((2*i)*(2*i+1));
        sum += t;
    }
    return sum;
}

double filter(double u, int m) {
    double x = 1-2*u, prev = 1, cur = x, sum = m;
    for (int j=1; j<m; ++j) {
        sum += (2*(m-j))*cur;
        double next = 2*x*cur-prev;
        prev = cur;
        cur = next;
    }
    double f = sum/(m*m);
    return 1-f*f;
}

struct Triad {
    std::array<int,3> idx;
    double s[3], total;
};

int main() {
    static Triad a[n*n];
    static double lam[n][n], weight[n][n];
    for (int i=0; i<n; ++i) for (int j=0; j<n; ++j) {
        auto &r = a[i*n+j];
        r.idx = {i,j,(2*n-i-j)%n};
        for (int k=0; k<3; ++k) r.total += (r.s[k]=sine(r.idx[k]));
        double l = lam[i][j] = 4-2*sine(i+n/4)-2*sine(j+n/4);
        if (i || j) weight[i][j] = filter(l/8,28)/l;
    }
    double sum = 0;
    for (const auto &x : a) {
        auto [i,j,k] = x.idx;
        if (i>j || j>k) continue;
        int mult = i==k ? 1 : (i==j || j==k ? 3 : 6);
        double row = 0;
        for (const auto &y : a) {
            auto [u,v,w] = y.idx;
            double h = weight[i][u]*weight[j][v]*weight[k][w];
            if (!h) continue;
            double l = lam[i][u], m = lam[j][v], r = lam[k][w], d = l+m+r;
            double b = l*(x.s[0]-x.total)+m*(x.s[1]-x.total)+r*(x.s[2]-x.total);
            double f = filter(d/18,18)/d;
            row += x.total*(x.total*x.total-3*y.total*y.total)*b*h*f*f*f;
        }
        sum += mult*(row/(n*n));
    }
    double result = sum/(n*n);
    std::printf("filtered integral %.12g\n",result);
    return result < -0.00027 ? 0 : 1;
}
