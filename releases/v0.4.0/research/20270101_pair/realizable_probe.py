"""Sample physical directions for the high even harmonic limit."""
import numpy as np
import warnings
from scipy.optimize import linprog
from rotation_cone_probe import metric


def sample(H, N=24, nr=24, full=False, emit=False):
    v = H[:,2]
    p = v[2]
    m = v@v/p
    d = np.arange(N+1)/N
    x = np.linspace(-1,1,N+1)
    X = (np.sqrt(1-d*d)[:,None]*x).ravel()
    Y = (np.sqrt(1-d*d)[:,None]*np.sqrt(1-x*x)).ravel()
    d = np.repeat(d,len(x))
    n = np.array([X,Y,d])
    L = H@n
    q = np.sum(n*L,axis=0)
    def test(r):
        B = np.cross(np.eye(3),r)@H
        a = B@n
        aa = B@a
        s = np.sum(n*a,axis=0)
        return (3*(1-5*d*d)*s*s-(1-3*d*d)*(np.sum(a*a+n*aa,axis=0))
                -2*a[2]**2+12*d*s*a[2]-2*d*aa[2])/2
    ang = np.arange(nr)*np.pi/nr
    ax = np.array([np.cos(ang),np.zeros(nr),np.sin(ang)]).T
    Z = np.array([test([0,1,0])]+[test(a) for a in ax])
    T = (1-3*d*d)*q
    S = (1-3*d*d)*(d*L[0]-X*L[2])+2*d*L[0]
    if full:
        E = np.array([np.ones_like(d), -d*X/2, (1-d*d)/2,
                    ((1-d*d)*(1-X*X)+2*d*d*X*X)/8,-3*d*X*(1-d*d)/8,3*(1-d*d)**2/8])
        f = np.array([(np.trace(H)+8*p+4*m)/(5*p), v[0]/(5*p), 1., 1/5, 0., 3/5])
    else:
        E = np.array([np.ones_like(d), T, S])
        f = np.array([1.,0.,0.])
    M = np.array([d*L[2],m-p+d*L[2]-m*d*d])
    Z = np.vstack([Z,M])
    with warnings.catch_warnings():
        warnings.simplefilter('ignore')
        ans = linprog(np.r_[0*d,-1.], A_eq=np.column_stack([E,0*f]),b_eq=f,
                      A_ub=np.column_stack([-Z,np.ones(len(Z))]),b_ub=np.zeros(len(Z)),
                      bounds=[(0,None)]*len(d)+[(None,None)],options={'threads':1})
    if emit and ans.success:
        from scipy.linalg import qr
        use = np.nonzero(ans.x[:-1]>1.e-9)[0]
        _, _, order = qr(E[:, use], pivoting=True)
        print([(int(np.trunc(1.e6*X[i]/np.sqrt(6))), int(np.trunc(1.e6*d[i])),
                int(round(1.e6*ans.x[i]))) for i in use[order]])
        print("sums",T@ans.x[:-1],S@ans.x[:-1])
    return ans.success, -ans.fun if ans.success else None


if __name__ == '__main__':
    for g in [1, 6, 12, 33]:
        print(g, sample(metric(gamma=g),full=True,emit=True),sample(metric(gamma=g),emit=True))
