from decic_verify import forms
from crossing import gradients
from symbol_rank import exact
import sympy as S
from math import lcm
keep=[0,1,2,3,4,6,7,8,9,10]
def clear(A):
    return A*lcm(*(int(x.q) for x in A))
def edge(U,a,b,f):
    t=S.Rational(1-U*U,1+U*U)
    z=S.Rational(2*U,1+U*U)
    M,_,V=exact(t,z,a,b,f,0)
    N=M.extract(keep,list(range(10)))
    assert N.rank()==8
    I=N.rref()[1]
    assert I[:6]==tuple(range(6))
    W=clear(M[:,list(I[5:])])
    X=list(map(int,clear(V)))
    out=[]
    for P in forms():
        Z=[]
        for v in W.T.tolist():
            g,h=gradients(P,X,list(map(int,v)))
            assert not any(g)
            Z.append(h)
        H=S.Matrix(Z)*W
        assert H==H.T and H[0,0]==0
        out.append([H[0,1],H[0,2],H[1,1],H[1,2],H[2,2]])
    A=S.Matrix(out)
    rank=A.rank()
    print('sample',U,a,b,f,'columns',list(I[5:]),'rank',rank,'last three',A[:,2:].rank())
    if rank==4:
        v=A.nullspace()[0]
        print('line misses conic',bool(4*v[2]*v[4]!=v[3]**2),'vanishing indices',[i for i,x in enumerate(v) if not x],flush=True)
        assert 4*v[2]*v[4]!=v[3]**2
    return A
if __name__=='__main__':
    assert edge(2,7,13,11).rank()==4
    assert edge(3,3,5,7).rank()==4
    assert edge(4,2,3,0).rank()==2
