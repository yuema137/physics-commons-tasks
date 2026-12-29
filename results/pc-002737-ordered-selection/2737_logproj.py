from flint import arb, ctx
import numpy as np


def certificate(n=4096, scale=2**16):
    if (n, scale) != (4096, 2**16):
        raise ValueError("fixed grid only")
    ctx.prec = 80
    values = [0]
    for j in range(1, 2*n):
        v = (arb(2*j)/n).log()*scale
        k = int(float(v))
        if not abs(v-k) < 1:
            raise ArithmeticError(j)
        values.append(k)
    values[0] = values[1]
    values = np.array(values, dtype=np.int64)
    i = np.arange(n, dtype=np.int64)
    z = 2*i+1-n
    p = np.stack([np.full(n, scale, dtype=np.int64), z*scale//n,
                  (3*z*z-n*n)*scale//(2*n*n),
                  (5*z**3-3*z*n*n)*scale//(2*n**3)], axis=1)
    weights = np.array([1, 3, 5, 7], dtype=np.int64)
    for shift in (0, n):
        moments = np.zeros((4, 4, n), dtype=np.int64)
        for start in range(0, n, 64):
            sl = slice(start, start+64)
            q = values[abs(i[sl, None]-i+shift)]
            for k in range(4):
                moments[k] += p[sl].T@q
                q = q*z[sl, None]//n
        moments //= n*scale
        bounds = np.zeros((4, 2), dtype=np.int64)
        for start in range(0, n, 64):
            sl = slice(start, start+64)
            q = values[abs(i[sl, None]-i+shift)]
            qt = values[abs(i[sl, None]-i-shift)]
            for k in range(4):
                px = (p[sl]*weights)@moments[k]//scale
                py = (moments[k, :, sl].T*weights)@p.T//scale
                for j, a in enumerate((q-px, qt-py)):
                    bounds[k, j] = max(bounds[k, j], abs(a).sum(1).max())
                q = q*z[sl, None]//n
                qt = qt*z//n
        print(shift, bounds.tolist(), bounds/(n*scale), flush=True)
        if np.max(bounds)*10 >= 9*n*scale:
            raise ArithmeticError("coarse limit")


if __name__ == "__main__":
    certificate()
