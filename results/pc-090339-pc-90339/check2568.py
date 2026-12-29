from sympy import Matrix, I, eye, diag, Rational as Q, symbols, expand

data = """
23180872214912 -13470036094051 100000000000000 -95487761467108 94459530082592 -98998383942716 0 -15981801445449
-96336685976257 83934161844199 100000000000000 -86184988332930 24976935374289 -24780168222321 0 -234043790383
14067227895139 31184576609814 95985229531737 100000000000000 98964868799574 91238812557027 12249934732206 0
100000000000000 84004442546369 -97822897534149 -82951356854330 0 -397951567052 -19380457513223 -19750413518115
-1796802512939 100000000000000 -1524208832266 30481509826014 1831456820029 0 1185360311403 95226855190636
4125552592957 100000000000000 -1689810753221 -95545790620987 -2264939385734 0 1054927736182 29406460743834
100000000000000 612610018754 25021828334713 672252801505 0 -1295355021617 96816742422225 -1914024206793
-98178091988804 -2849866943403 100000000000000 5675160600192 -18660975143064 -874813497369 0 2243631253817
-1279072697758 100000000000000 -67533853920744 67850222891510 90696239826465 0 61808672430839 71929606661807
-71313972128226 67131057177050 8054725486236 100000000000000 67699554659079 71808440925277 96267048539431 0
-66827172558698 69981250431527 -918012821131 100000000000000 -64350763168711 -69882133031257 -91917163928119 0
5717802702011 100000000000000 -64798453296806 74666747631744 -96320158173955 0 -73392857536031 -64509656500983
"""
s = symbols('s', real=True)
w = (-1+I*s)/2
X, Z = Matrix([[0,1],[1,0]]), diag(1,-1)
U = [eye(4), diag(X,w*X), diag(Z,w.conjugate()*Z)]
C = Matrix([[73-3*I,3-2*I],[3*I,71+3*I]])/100
E = eye(4)
E[:2,2:] = C
E[2:,:2] = C.H
assert (eye(2)-C.H*C).is_positive_definite
H = []
for i,j in [(0,1),(0,2),(1,2)]:
    M = U[i]*E*U[j].H
    for B in [(M+M.H)/2,(M-M.H)/(2*I)]:
        B = B.applyfunc(lambda t: expand(t).subs(s**2,3))
        R, J = B.as_real_imag()
        H.append(R.row_join(-J).col_join(J.row_join(R)))

def norm(A):
    return max(sum(abs(t) for t in A.row(i)) for i in range(A.rows))

a = Q(1732050807568877293527446,10**24)
assert a*a < 3 < (a+Q(1,10**24))**2
assert all(B == B.T and B.diff(s,2).is_zero_matrix and
           norm(B.diff(s))<10 and norm(B.subs(s,a))<9 for B in H)
H = [B.subs(s,a) for B in H]
indices = [0,2,18,17,6,12,5,4,7,15]
def entries(P):
    R,J = P.as_real_imag()
    v = list(R)+list(J)
    return Matrix([v[k] for k in indices])

columns = []
for line in data.strip().splitlines():
    v = Matrix(list(map(int,line.split())))/10**14
    k = list(v).index(1)
    assert k<4 and v[k+4]==0 and norm(v)<=1
    free = [j for j in range(8) if j not in (k,k+4)]
    F = Matrix([(v.T*B*v)[0] for B in H])
    D = Matrix.vstack(*(2*v.T*B for B in H))[:,free]
    assert norm(F)<Q(1,10**12) and norm(D.inv())<100
    u = v[:4,:]+I*v[4:,:]
    columns.append(entries((u*u.H).applyfunc(expand)))

A = Matrix.hstack(*columns)
cols = [9,1,11,3,8,10,5,0,6,4]
inv = A[:,cols].inv()
assert norm(inv)<30000
x = inv*(entries(eye(4))-A[:,2]*Q(11551245,10**8)-A[:,7]*Q(19953607,10**8))
assert min(x)>Q(3,100) and max(x)<Q(3,10)
print("PASS: twelve regular rays and a positive spanning decomposition")
