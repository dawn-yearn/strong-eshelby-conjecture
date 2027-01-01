"""Rational proof of finite-amplitude relaxation failure. No numerical solver."""
from finite import S,R,build,delta,rhs,linear,make_basis

def matrices(desc,X):
    for m in range(8):
        n=1+max(j for k,i,j in desc if k==m)
        W=S.zeros(n)
        for (k,i,j),v in zip(desc,X):
            if k==m:W[i,j]=W[j,i]=v
        yield W

def verify():
    c=R(1,8)
    M,desc=build(c)
    N=S.Matrix.hstack(*M.nullspace())
    assert M.shape==(64,27) and N.shape==(27,8)
    D=delta(c,0)
    b,e=rhs(D)
    z=S.Symbol('z')
    d=sum(v*z**j for j,v in D.items())
    assert S.expand(d-15*(1-z**2)*(7*z**2+5)/64)==0
    assert S.integrate(d,(z,0,1))==1 and S.integrate((3*z*z-1+2*c)*d,(z,0,1))==0
    assert all(isinstance(v,S.Rational) for Y in [M,N,b,e] for v in Y)
    for m,A in make_basis(c,7).items():
        for a in A:
            f=sum(t*z**i for i,t in a.items())
            if m==0:
                assert f.subs(z,1)==0
                for i in (1,3):assert S.integrate(z**i*f,(z,-1,1))==0
            if m==1:assert S.integrate((1-z*z)*(3*z*z-1+2*c)*f,(z,-1,1))==0
    print('diagonal profile',S.factor(d),'matrix',M.shape,'nullity',N.cols)
    print('free entries', [desc[j] for j in range(M.cols) if j not in M.rref()[1]])
    for t,a in [(0,[970,-1860,7400,30,220,2990,1090,130]),(R(1,10),[780,-1549,5500,4,-40,3360,1494,235])]:
        X=linear(M,b+t*e)+N*S.Matrix(a)/1000
        assert M*X==b+t*e
        print('t',t)
        for m,B in enumerate(matrices(desc,X)):
            assert all(B[:i,:i].det()>0 for i in range(1,B.rows+1))
            print(m,'size',B.rows,'all leading minors positive, determinant =',B.det())
        print('all circle and diagonal rows agree')
if __name__=='__main__':verify()
