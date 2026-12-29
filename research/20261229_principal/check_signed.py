"""Numerical algebra checks for signed_levels. No PDE conclusion from quadrature."""
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq

def integ(f, a=0., b=np.inf):
    return quad(f, a, b, epsabs=2e-11, epsrel=2e-11, limit=250)[0]

def test(raw, beta):
    s = np.asarray(raw, dtype=float)
    s = s/s.max()
    m = s.min()
    A = lambda v: np.prod(s/(s+v))**.5
    k = integ(A)/2
    lam = k*beta
    Q = np.array([integ(lambda v: .5*(1-beta*v)*A(v)/(a+v)) for a in s])
    C = .5*k*(beta*integ(lambda v: v*A(v))/(2*k)-1)
    assert abs(Q.sum()-(1-2*lam)) < 1.e-8
    W = lambda v: A(v)*(m+v)/(1+v)
    wf = lambda v: W(v)*(1-beta*v)
    kern = lambda y: wf(y)+integ(lambda v:wf(v)/(1+v),b=y)
    inf = integ(lambda v:wf(v)/(1+v))
    # Stationary points of the kernel after the sign change
    logd = lambda v: -beta+(1-beta*v)*(1/(m+v)-.5*np.sum(1/(s+v)))
    nodes = np.geomspace(1/beta,1e4,601)
    roots = [brentq(logd,a,b) for a,b in zip(nodes,nodes[1:]) if logd(a)*logd(b)<0]
    minJ = min([inf]+[kern(y) for y in roots])
    if beta<=.95 or (beta<=1.4 and (s==m).sum()>=2):
        assert minJ>0
    # Artificial monotone h=1/(1+y), test reordering plus an atom
    error = 0.
    for atom in [0., .45]:
        direct = integ(lambda v:wf(v)*(atom+2/(1+v))/(1+v))
        alternate = atom*inf+integ(lambda v:kern(v)/(1+v)**2)
        error = max(error,abs(direct-alternate))
    assert error<2.e-8
    print('%.5f  % .8f  % .8f  % .8f  %.2g'%(lam,Q.min(),C,minJ,error))

if __name__=="__main__":
    print('lambda  min(Q)       C_E          minJ_tail    abs_diff')
    for body in ((1,1,1,1,1),(.91,1,.82,.82,.82),(.16,1,.75,.75,.75),(.02,1,.18,.18,.18)):
        print('axes squared',body)
        for b in [.95,1.4,1.49]:
            test(body,b)
