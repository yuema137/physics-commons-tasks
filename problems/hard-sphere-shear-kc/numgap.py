# NON-RIGOROUS: numerical gap of -L on S (+) psi0-complement and viscosity mu, from the Nystrom pilot.
import numpy as np, sys, scipy.linalg as sla
from shear import build
for Nr,Nz in [(20,40),(28,56),(36,72),(44,88)]:
    r,z,W,Kw,diag=build(Nr,Nz,7.0,7.0)
    sW=np.sqrt(W); A=sW[:,None]*Kw/sW[None,:]+np.diag(diag)
    A=(A+A.T)/2
    ev=np.sort(np.linalg.eigvalsh(A))[::-1]
    # viscosity: phi = xi_z * psi0 (m=1 radial part rho*z*exp(-|xi|^2/4)), normalized; mu=<phi,(-L)^{-1}phi> on complement
    psi=sW*r*np.exp(-(r**2+z**2)/4); psi/=np.linalg.norm(psi)
    phi=sW*r*z*np.exp(-(r**2+z**2)/4); phi/=np.linalg.norm(phi)
    Q=np.eye(len(r))-np.outer(psi,psi)
    x=np.linalg.lstsq(-(Q@A@Q)+np.outer(psi,psi),phi,rcond=None)[0]
    print(Nr,Nz,'top eigs',np.round(ev[:4],4),' mu=%.5f'%(phi@x))
