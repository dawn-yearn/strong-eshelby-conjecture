"""Independent boundary-of-integration check of the coupled model.

Evaluate the cubic tensors at a receiver in the frame with n=(0,0,1).
Use the moving confocal lower endpoint, with density rescaled so h=1.
A direct polynomial arithmetic check of the mixed relation is separate.
"""
import sympy as s
from sympy import Matrix as M, Rational as Q, I
from mixed import mixed
from model import chart
import numpy as np

def form_check(z,t,a,b,g,l,c,B0):
    # R X=n, |R X|=1. The nonzero off-block tests its disappearance.
    n=M([0,0,1])
    e=M([-z,0,t])
    A=M([[a,g],[g,b]])
    w=M(B0)
    R=A.row_join(w).col_join(w.T.row_join(M([[1+(w.T*A.inv()*w)[0]]])))
    assert (R.inv()-l*s.eye(3)).is_positive_definite
    X=R.inv()*n
    R2=R*R
    h1=-R.trace()/2
    h2=R.trace()**2/8+R2.trace()/4
    Y=s.symbols('u v w')
    y=M(Y)
    # x=X+eps*y. L is the shift of the lower endpoint in confocal time.
    # 1-x.R x=D, indices are powers of eps and endpoint shift.
    D10=-2*y[2]; D20=-y.dot(R*y); D01=s.Integer(1)
    D11=2*y.dot(R*n);D02=-R[2,2]
    D21=y.dot(R2*y);D12=-2*y.dot(R2*n);D03=R2[2,2]
    L1=-D10
    L2=-(D20+D11*L1+D02*L1**2)
    L3=-(D11*L2+2*D02*L1*L2+D21*L1+D12*L1**2+D03*L1**3)
    # Integral from 0 to L of h D. Terms through order 3.
    intD=D10*L2+D20*L1+L1*L2+(D11+h1*D10)*L1**2/2+(D02+h1)*L1**3/3
    N3=s.expand(6*intD/4)
    # Additional integral for H_ee. Lower endpoint contribution has
    # sign minus. z0+z1*eps+z2*s+z3*s eps+z4*s^2 is e.R_s x.
    z0=e.dot(n);z1=e.dot(R*y);z2=-e.dot(R*n);z3=-e.dot(R2*y);z4=e.dot(R2*n)
    d0=e.dot(R*e);d1=-e.dot(R2*e)
    G00=z0**2
    G10=2*z0*z1-d0*D10/2
    G01=2*z0*z2-d0/2
    G20=z1**2-d0*D20/2
    G11=2*z1*z2+2*z0*z3-(d0*D11+d1*D10)/2
    G02=z2**2+2*z0*z4-(d0*D02+d1)/2
    # Multiply integrand by (l+s)h_s.
    j0=l;j1=1+l*h1;j2=h1+l*h2
    intG=(j0*(G00*L3+G10*L2+G20*L1)+(j0*G01+j1*G00)*L1*L2
          +(j0*G11+j1*G10)*L1**2/2+(j0*G02+j1*G01+j2*G00)*L1**3/3)
    K3=s.expand(-6*intG/4-c*N3)
    Bs=s.expand(2*K3-e.dot(y)*sum(e[i]*s.diff(N3,Y[i]) for i in range(3)))
    assert sum(s.diff(N3,w,2) for w in Y)==0
    lap=s.expand(sum(s.diff(Bs,w,2) for w in Y))
    assert lap==0,lap
    def fields(P):
        m=s.Symbol('m')
        out=[]
        for j in range(-3,4):
            h=M([t,-I if j<0 else I,z])
            F=P.subs(dict(zip(Y,e+m*h))).expand()
            out.append(s.simplify(F.coeff(m,abs(j))/s.binomial(3,abs(j))))
        return out
    A0=fields(N3);B1=fields(Bs)
    assert s.expand(mixed(A0[1:6],B1))==0
    # Independent modular comparison, with the smaller square root of -1.
    p=1009
    i=next(j for j in range(1,p) if (j*j+1)%p==0)
    def red(v):
        u,q=s.cancel(s.sympify(v).subs(I,i)).as_numer_denom()
        return int(u)*pow(int(q),-1,p)%p
    data=[np.array([red(v)],np.int64) for v in [t,z,a,b,-I*g,l,c]]
    Z=chart(*data,p)[0].tolist()
    exact=list(map(red,A0+B1))
    assert Z==exact,(Z,exact)
    print('pinned',p,i,exact)
    print('direct endpoint derivatives agree',z,t,l,c,B0,flush=True)
    return A0,B1
if __name__=='__main__':
    t1=form_check(Q(3,5),Q(4,5),2,3,1,Q(1,12),Q(2,9),[1,-2])
    t2=form_check(Q(3,5),Q(4,5),2,3,1,Q(1,12),Q(2,9),[-2,1])
    assert t1==t2
    t3=form_check(Q(5,13),Q(-12,13),3,4,-2,Q(1,20),Q(2,9),[2,3])
    # A sum of two ellipsoid fields is a legitimate local solution of
    # the exterior equations. No interior law is asserted for its sources.
    r=s.expand(mixed([a+b for a,b in zip(t1[0][1:6],t3[0][1:6])],
                     [a+b for a,b in zip(t1[1],t3[1])]))
    print("sum of two exterior germs",r)
    assert r!=0
