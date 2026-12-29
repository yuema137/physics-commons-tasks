import importlib
import numpy as np


proxy = importlib.import_module("2737_proxy")
S = 10**9
B = [
    [12,13,17,20,21,21,21,20,20,19,19,19,18,18,18,18,
     18,17,17,17,17,18,18,20,23,30,42,25,34,55,100,106],
    [9,13,19,23,24,24,23,22,21,21,20,20,19,19,19,18,
     18,18,18,18,18,18,19,20,23,31,43,25,35,55,100,107],
]
W = [
    [83,83,91,96,94,85,73,63,54,48,42,38,34,31,29,27,
     25,23,22,21,20,19,18,17,16,16,15,14,14,13,13,12],
    [56,73,98,107,107,96,81,69,59,51,45,40,36,33,30,28,
     26,24,23,21,20,19,18,17,17,16,15,15,14,14,13,13],
]


def up(x, d):
    return (x+d-1)//d


def check(side, nodes):
    low, c, extra, scale = proxy.verify(nodes, proxy.dct())
    if low*1000 >= 1 or extra*1000 >= 2 or proxy.rownorm(c) >= 35*scale:
        raise ArithmeticError("proxy bounds")
    c = c.astype(object)
    b = np.repeat(B[side],4).astype(object)*(S//1000)
    w = np.repeat(W[side],4).astype(object)+10

    def project(x):
        near = np.maximum.reduce([x, np.r_[x[0],x[:-1]], np.r_[x[1:],x[-1]]])
        return up(w*near+4*max(x),1000)

    x = np.full(128,S,dtype=object)
    for i in range(8):
        r = b+project(x)
        f = project(r)
        y = r+4*f+up(c@(b+f),scale)+up(2*max(b+f)+16*max(x),1000)
        x = np.minimum(x,y)
        print(side,i+1,max(x),int(np.argmax(x)))
    if max(x) >= [470,820][side]*(S//1000):
        raise ArithmeticError("envelope")


if __name__ == "__main__":
    with np.load(proxy.root/"2737_proxy18.npz",allow_pickle=False) as f:
        data = f["nodes"]
    for side in range(2):
        check(side,data[:,side])
