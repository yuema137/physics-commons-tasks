from fractions import Fraction as F
for d,cap in [(3,F(9,8)),(4,F(5,4))]:
 for i in range(500,1001):
  s=F(i,1000); z=2*s-1; A=2*s*(1-s); C=s+(1-s)/s
  assert s+A+max(0,(d-1)*z*C-2*A-2*z)/d<=cap
 for r in [F(1,100000),F(1,2),F(99999,100000)]:
  h=1-r;g=h*h/d;k=1-2*h/d
  dot=lambda x,y:sum(a*b for a,b in zip(x,y))
  V=[[1-h*(i==j) for i in range(d)] for j in range(d)]; basis=[]
  for j,v in enumerate(V):
   w=v[:]
   for u in basis:w=[x-dot(v,u)/dot(u,u)*y for x,y in zip(w,u)]
   assert dot(w,w)/d==g*(1+k/(g+j*k))>cap*g
   assert sum(w)>0 and all(dot(w,V[a])==0 for a in range(j))
   if j:assert min(w)<0
   basis.append(w)
 print(d,cap,'501 envelope and 3 exact QR tests passed')
