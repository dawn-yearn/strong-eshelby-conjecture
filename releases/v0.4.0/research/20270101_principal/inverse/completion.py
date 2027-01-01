"""Multiplying the mixed equations by holomorphic words, experimental tests."""
import transform as tr
from functools import cache
from fractions import Fraction as F
import sys
import numpy as np

def run(N,deg=1,h=3,rule='uniform'):
    S=tr.solve(tr.mixed(N))
    @cache
    def z(p,q):
        I=tr.canon(tr.sectoral(p,q));return [x*(-1)**(1+len(I)) for x in tr.rational(I,S[I])]
    def val(p,q,i):
        if not p or not q:return 0
        t=z(p,q)
        return t[i] if i<len(t) else 0
    weights={}
    @cache
    def terms(p):
        a=[]
        for pc in tr.down(p):
            if len(pc)>deg or len(pc)>=len(p): continue
            pp=list(p)
            for x in pc:pp.remove(abs(x))
            a.append((tuple(sorted(map(abs,pc))),tuple(pp)))
        return a
    def half(p,q):
        return sum(w*val(rest,q,d) for word,rest in terms(p)
                   for d,w in weights.get(word,{}).items())
    def mat(p,q):
        return val(p,q,h)+half(p,q)+half(q,p)
    for M in range(3,N+1):
        P=sorted(tr.parts(M),key=lambda x:(len(x),x))
        for p in P[1:]:
            if len(p)>deg+1:continue
            lam=mat(p,(M,))
            assert lam>=0 or rule!='pos'
            rem=[]
            for x in set(p):
                a=list(p);a.remove(x)
                w={'uniform':1,'parts':p.count(x),'big':int(x==max(p)),
                   'small':int(x==min(p)),'size':x*p.count(x),
                   'side':(M-x)*p.count(x)}.get(rule,1)
                rem.append((tuple(a),x,w))
            n=sum(x[-1] for x in rem)
            for a,x,w in rem:
                weights.setdefault(a,{})[x]=-F(lam*w,2*n)
            assert mat(p,(M,))==0
        if M<6:continue
        A=np.array([[float(mat(p,q)) for p in P] for q in P])
        f=np.sqrt(abs(A.diagonal()))
        f[f==0]=1
        B=A/f[:,None]/f[None,:]
        eig=np.linalg.eigvalsh(B)
        print(M,len(P),sum(A.diagonal()<=0),sum(eig<0),round(float(eig[0]),6),flush=True)
        if M<=8:print(A.tolist())
    return weights

if __name__=='__main__':
    run(int(sys.argv[1]),int(sys.argv[2]),rule=sys.argv[3])
