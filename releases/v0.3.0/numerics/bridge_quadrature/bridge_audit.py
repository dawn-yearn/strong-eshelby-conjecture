"""Check surface integrals of five-dimensional exterior rays, without Carlson functions."""
import hashlib
import sys
from pathlib import Path
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.integrate import quad
sys.path.insert(0, str(Path(__file__).resolve().parent))
import bridge_core as kernel

def gl(n):
    x,w = leggauss(n)
    return .5*(x+1), .5*w

def emitter(x,d):
    x = x*x
    a,b,c = np.asarray(d)
    mx = max(d)
    hi = x.sum(axis=0)
    if mx == 0:
        return hi**(-1.5)
    lo = np.maximum(0.,hi-mx)
    for _ in range(55):
        m = .5*(hi+lo)
        outer = x[0]/(m+a)+x[1]/(m+b)+x[2]/(m+c)>1.
        hi = np.where(outer,hi,m)
        lo = np.where(outer,m,lo)
    t = .5*(hi+lo)+mx
    v = 0.
    for q,w in zip(*gl(48)):
        z = q*q/t
        B = 1.-(mx-c)*z
        v += 3.*w*q*q/(B*np.sqrt(B*(1.-(mx-a)*z)*(1.-(mx-b)*z)))
    return v/t**1.5

def mixture(x,modes):
    u = 0.
    for weight,d,shift in modes:
        if not shift:
            u += weight*emitter(x,d)
        else:
            shift_vector = np.zeros((3,1))
            shift_vector[np.argmax(d)] = shift
            u += .5*weight*(emitter(x-shift_vector,d)+emitter(x+shift_vector,d))
    return u

def integrate(modes,n):
    z,w = gl(n)
    P,theta = np.meshgrid(z,z*np.pi/2)
    wt = (3.*P**2*np.outer(w,w)).ravel()
    rays = np.stack([np.sqrt(1.-P*P)*np.cos(theta),
                     np.sqrt(1.-P*P)*np.sin(theta),P]).reshape(3,-1)
    R = kernel._surface(rays**2,modes,lambda:None)[0]
    X = rays*R
    err = np.max(abs(mixture(X,modes)-1.))
    V = np.dot(wt,R**5)/5.
    d = sum(w*np.array(d)+5.*w*s*s*np.eye(3)[np.argmax(d)] for w,d,s in modes)
    d -= min(d)
    y,q = gl(23)
    points = (X[:,:,None]/y).reshape(3,-1)
    dw = (wt[:,None]*R[:,None]**5*(q/y**6)).ravel()
    u = mixture(points,modes)
    h = emitter(points,d)
    H = np.dot(dw,h-u)
    B = 2.*np.dot(dw,(1.-u)*(h-u))
    I = V+np.dot(dw,u*u)
    rec = kernel._one(modes,38,lambda:None,18,.72)
    alt = np.array([V,H,B,I])
    dev = np.abs(alt-np.array([rec[k] for k in ("V","H","B","I")]))
    print("order",n,"V,H,B,I",alt,"abs.error",dev,"level",err)
    assert err<5.e-10 and np.max(dev)<8.e-8

def pressure():
    rng = np.random.default_rng(301229)
    checks = []
    for vals in np.exp(rng.uniform(-1.5,1.5,(50,3))):
        s = np.repeat(vals,[1,1,3])
        def mm(fun):
            return quad(lambda v:fun(v)/np.sqrt(np.prod(s+v)),
                        0,np.inf,epsabs=2.e-11,epsrel=2.e-11)[0]
        m = 2./mm(lambda v:1.)
        V = np.sqrt(np.prod(s))/5.
        P = m*vals/5.
        I = m*m*mm(lambda v:v)/10.
        lam = V*5./m*mm(lambda v:1./(max(s)+v))/mm(lambda v:v/(max(s)+v))
        L,LT,fail,tag = kernel._bound(P,V,I)
        checks.append(abs(lam-LT))
    print("adjacent-pair pressure",len(checks),"analytic comparisons, max |error|",max(checks))
    assert max(checks)<1.e-8

if __name__=="__main__":
    np.set_printoptions(precision=11)
    print("core sha256",hashlib.sha256((root/"bridge_core.py").read_bytes()).hexdigest())
    for modes in [[(.7,(1.,0.,0.),0.),(.3,(0.,0.,0.),0.)],
                  [(.5,(.47,.33,0.),0.),(.5,(.02,.08,0.),0.)],
                  [(.5,(.12,0.,.2),0.),(.5,(.02,.15,0.),0.)],
                  [(.7,(.6,0.,0.),.21),(.3,(0.,.27,0.),.11)]]:
        print(modes)
        for n in (18,29):
            integrate(modes,n)
    pressure()
