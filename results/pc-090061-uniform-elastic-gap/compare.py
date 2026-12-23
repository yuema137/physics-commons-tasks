"""Exact check of the comparison over the whole box M. compare.py lower_dir upper_dir ; also reads the two receipts of the unmodified pair checker."""
import json,sys
from fractions import Fraction as F
from itertools import product
R=lambda s:F(s)
mu=lambda e,x,y:e*(1+x)/(1+y); KA=lambda x:2*(1+x)/(3*(1-2*x)); KB=lambda e,x,y:2*e*(1+x)/(3*(1-2*y))   # units mu_A=1
lo=(F(10),F(72),F(34,100),F(32,100));up=(F(14),F(109),F(39,100),F(37,100))
box=list(product((F(10),F(14)),(F(75),F(105)),(F(34,100),F(39,100)),(F(32,100),F(37,100))))
# each of mu_B, K_A, K_B is monotone in every variable separately on M (positive factors), so extremes are at vertices
for r,e,x,y in box:
    assert mu(*lo[1:])<=mu(e,x,y)<=mu(*up[1:]) and KA(lo[2])<=KA(x)<=KA(up[2]) and KB(*lo[1:])<=KB(e,x,y)<=KB(*up[1:]) and lo[0]<=r<=up[0]
print("stiffness and mass ordering holds on M")
def rec(d,ref):
    z=json.load(open(d+"/receipt.json"));assert z["valid"] is True;m=z["material_instance"]["materials"];A,B=[{k:F(v) for k,v in q.items()} for q in m]
    assert (B["density_kg_m3"]/A["density_kg_m3"],B["young_GPa"]/A["young_GPa"],A["poisson"],B["poisson"])==ref,"materials"
    return z,list(map(F,z["omega_interval"])),z["input_sha256"]["structure"]
L,il,sl=rec(sys.argv[1],lo);U,iu,su=rec(sys.argv[2],up);assert sl==su and L["band_count"]==U["band_count"]
b,a=il[1],iu[0];Q2=(b*b*lo[0])/(a*a*up[0])           # squared edge ratio, the same for every p in M
def ok(G):q=(2+G)/(2-G);return q*q<=Q2
G=F(int(1e6*2*(float(Q2)**.5-1)/(float(Q2)**.5+1)),10**6);assert ok(G) and G>0
print("same geometry",sl[:16],"band",L["band_count"],"a",a,"b",b,"certified uniform G >=",G,float(G))
