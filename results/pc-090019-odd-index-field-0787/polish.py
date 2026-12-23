"""polish.py in.npz g0 seconds out.npz : continue the SLP from a stored field with another gap floor"""
import sys,time
from slp import *
z=np.load(sys.argv[1]);U,R=z["U"],z["R"];g0=float(sys.argv[2]);t0=time.time();T=float(sys.argv[3]);last=9
while time.time()-t0<T:
    U,R,c,vi,k,it,w=run(np.random.default_rng(0),g0,t0+T,0,U,R);d=defect(np.array([c]));print("neg",k,"it",it,"defect %.7f viol %.1e t %.0f"%(d,vi,time.time()-t0),flush=True)
    if vi<1e-8:np.savez(sys.argv[4],U=U,R=R,k=k)
    if last-d<1e-6:break
    last=d
