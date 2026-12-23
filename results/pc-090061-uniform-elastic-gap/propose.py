"""propose.py outdir core side layers cut  A|M  low high shift : writes structure.json, certificate.json(+instances) for the official checker.
Generation follows Bo Chen's propose.py; ordering by the task's own tools/geometric_order.py."""
import os,sys
TASK=os.environ["TASK"]   # path of tasks/phononic-complete-gap in physics-commons-tasks
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));sys.path.insert(0,TASK+"/tools")
from screen import *
from itertools import product
from pathlib import Path
from types import SimpleNamespace
from geometric_order import nested_order
def full(core,side,layers,cut):
    kn,co,oc,lab=grid(core,side,layers,cut);h=len(kn)-1;n=2*h+1;fu=np.indices((n,)*3).reshape(3,-1).T-h
    ax=[str((1-v)/2) for v in kn[:0:-1]]+[str((1+v)/2) for v in kn];ver=np.array(ax)[fu+h].tolist();pts=np.array([float(F(v)) for v in ax])[fu+h]
    ce=np.concatenate([((co*np.array(s)+h)@np.array([n*n,n,1]))[oc] for s in product((-1,1),repeat=3)]);ed=pts[ce[:,1:]]-pts[ce[:,:1]];fl=np.linalg.det(ed)<0;ce[fl,:2]=ce[fl,:2][:,::-1]
    return h,fu,ver,pts,ce,np.tile(lab,8)
def fields(h,fu,pts,ce,lab,m):
    K,M,_,c2=forms(pts,ce,lab,m,False);keep=np.flatnonzero(np.repeat(abs(fu).max(1)<h,3));k,w=K[keep][:,keep],M[keep][:,keep]
    r,v=eigsh(k,k=8,M=w,sigma=0,v0=np.random.default_rng(17).normal(size=len(keep)));f=np.zeros((6,len(pts)*3));f[:,keep]=v[:,:6].T;return np.sqrt(r),f,c2
def write(out,core,side,layers,cut,m,low,high,shift,inst):
    h,fu,ver,pts,ce,lab=full(core,side,layers,cut);r,f,c2=fields(h,fu,pts,ce,lab,m);print(out,"zero-trace",r[:7],"c2",c2,"cells",len(ce),flush=True);assert r[5]<float(F(low))
    f=[[[format(v,'.8f') if v else 0 for v in row] for row in mo] for mo in f.reshape(6,-1,3)]
    od=nested_order(SimpleNamespace(vertices=fu.tolist(),tets=[(i,None,None,None) for i in ce.tolist()]))
    p=Path(out);p.mkdir(exist_ok=True)
    for n,d in(("structure",dict(lattice=np.eye(3,dtype=int).tolist(),vertices=ver,tetrahedra=np.column_stack([ce,lab]).tolist())),("certificate",dict(method='cell-bracket',band_count=6,omega_lower=low,omega_upper=high,dirichlet_fields=f,free_cr=dict(shear=1,backend='backward',order=od,shift=shift))),("instance",inst)):(p/(n+".json")).write_text(json.dumps(d,separators=(',',':'))+"\n")
def inst(r,e,x,y):return dict(materials=[dict(density_kg_m3=1,young_GPa=1,poisson=x),dict(density_kg_m3=r,young_GPa=e,poisson=y)])
if __name__=="__main__":
    out,core,side,la,cut,which,lo,hi,sh=sys.argv[1:];core,la,cut=int(core),int(la),int(cut)
    if which=="epoxy":
        I=json.load(open(TASK+"/instances/epoxy-wc.json"));q=I["materials"];g=lambda k:[F(str(z[k])) for z in q];d,e,n=g("density_kg_m3"),g("young_GPa"),g("poisson");m=mat(d[1]/d[0],e[1]/e[0],n[0],n[1])
    else:
        a=which.split(",");m=mat(*a);I=inst(*a)
    write(out,core,side,la,cut,m,lo,hi,sh,I)
