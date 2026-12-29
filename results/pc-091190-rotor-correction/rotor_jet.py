"""Second-order rotor coefficient. Requires python-flint 0.9.0."""
from flint import arb, arb_mat, ctx

ctx.prec = 144
index = [(e, j) for e in range(3) for j in range(3-e)]
N = len(index)
I = arb_mat([[int(i == j) for j in index] for i in index])
O = arb_mat(N, N)
E = arb_mat([[int(e == f+1 and j == k) for f,k in index] for e,j in index])
L = arb_mat([[k*int(e == f+1 and j+1 == k) for f,k in index] for e,j in index])
X = arb_mat([[int(e == f and j == k+1) for f,k in index] for e,j in index])


def block(rows):
    return arb_mat([[v for m in row for v in m.tolist()[i]] for row in rows for i in range(N)])


def part(M, i, j):
    return arb_mat([[M[i*N+k,j*N+l] for l in range(N)] for k in range(N)])


def coefficient(x,a,b,c):
    Z = X + x*I
    R = I-Z*Z
    simple = block([[O,-I-L],[R+R*L-2*Z*E,E]])
    tensor = block([[E,R*E,Z*E],[O,-E,-I-L],[I+L,R+R*L-3*Z*E,E]])
    first = (a*simple).exp()
    other = (a*tensor).exp()
    U = part(first,0,0)+part(first,0,1)*Z
    V = part(first,1,0)+part(first,1,1)*Z
    A = part(other,0,1)+part(other,0,2)*Z
    B = part(other,1,1)+part(other,1,2)*Z
    second = ((b-a)*simple+c*block([[O,-U],[2*A+R*B,O]])).exp()
    out = part(second,1,0)*U+part(second,1,1)*V
    return -out[index.index((2,0)),0]


def integrate(n):
    a,b,c = [arb(v,'0.000000002') for v in
             ['2.80653525369248','2.88624664382383','1.39772668449221']]
    total = arb(0)
    for k in range(n):
        x,w = arb.legendre_p_root(n,k,weight=True)
        total += w*coefficient(x,a,b,c)/2
    return total


if __name__ == '__main__':
    value = integrate(384)
    print(value)
    error = 4*arb(100).exp()*(arb(4)/5)**768*5
    if not (value-error > arb('-1.29554') and value+error < arb('-1.29551')):
        raise ArithmeticError('coefficient enclosure failed')
