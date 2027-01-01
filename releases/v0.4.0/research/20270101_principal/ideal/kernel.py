"""Rational spin chart of the exterior Newtonian and material cubic jets.

The off-diagonal tangent entry is i*f. This parametrizes the complexified
chart with real integer formulas, valid over odd prime fields as well.
"""
import numpy as np
from itertools import combinations_with_replacement as cr

SPIN=tuple(range(-2,3))+tuple(range(-3,4))
def indices(d,m,axial=False,maxB=None,heartbeat=lambda:None):
    allowed=tuple(i for i in range(12) if not axial or i not in (5,11))
    result=[]
    for j,u in enumerate(cr(allowed,d)):
        if j%8000==0:heartbeat()
        if sum(SPIN[i] for i in u)!=m:continue
        if maxB is None or sum(i>=5 for i in u)<=maxB:result.append(u)
    return result
def chart(t,z,a,b,f,s,c,p,stack=True):
    """n=(z,0,t), t^2+z^2=1, S=[[a,i f],[i f,b]], ell=s. Full A and B."""
    tt,zz=t*t%p,z*z%p
    q=(zz*a-tt*(a+b))%p
    dn=t*z%p*((1-2*s*a)%p)%p
    dj=-2*(t*z%p)*(s*f%p)%p
    da=((tt-2*zz)*a+s*((q*a+2*zz*a*a-2*tt*(a*a-f*f))%p))%p
    db=(tt*b+s*((q*b-2*zz*f*f-2*tt*(b*b-f*f))%p))%p
    df=((tt-zz)*f+s*((q*f+2*zz*a*f-2*tt*(a+b)*f)%p))%p
    def slot(j):
        N,X,Y=(t,-z,0) if not j else (z,t,j)
        dN=(dn*X-dj*Y)%p
        SX=((a*dn-f*dj)%p*X-(f*dn+b*dj)%p*Y)%p
        return N,X,Y,dN,SX
    slots={i:slot(i) for i in (0,1,-1)}
    def polar(u,v):
        n,x,y,_,w=slots[u]
        m,r,h,_,o=slots[v]
        val=(a*x*r-f*(x*h+y*r)-b*y*h)%p
        der=(da*x*r-df*(x*h+y*r)-db*y*h-n*o-m*w)%p
        return val,der
    pairs={(i,j):polar(i,j) for i in slots for j in slots}
    def evaluate(i):
        v=[1 if i>0 else -1]*abs(i)+[0]*(3-abs(i))
        prod=slots[v[0]][0]*slots[v[1]][0]%p*slots[v[2]][0]%p
        C=(a+b)*prod%p
        D=(da+db)*prod%p
        for _ in range(3):
            u,j,k=v
            n,_,_,m,_=slots[u]
            J,dJ=pairs[j,k]
            C=(C-n*J)%p
            D=(D+(a+b)*m%p*slots[j][0]%p*slots[k][0]-m*J-n*dJ)%p
            v=v[1:]+v[:1]
        return C,(D-2*c*C)%p
    X,Y=zip(*(evaluate(i) for i in range(-3,4)))
    return np.column_stack((*X,*Y)) if stack else (X,Y)

def draw(n,p,seed,c=None,face=False):
    rng=np.random.default_rng(seed)
    # Sample the rational circle, excluding the two complex poles.
    vec=np.arange(p,dtype=np.int64)
    keys=vec[(1+vec*vec)%p!=0]
    inv=np.array([pow(int(1+h*h),-1,p) for h in keys])
    j=rng.integers(len(keys),size=n)
    x=keys[j]
    t=(1-x*x)*inv[j]%p
    z=2*x*inv[j]%p
    a,b,f,s,w=rng.integers(p,size=(5,n),dtype=np.int64)
    if face:s[:]=0
    if c is not None:w[:]=c%p
    return chart(t,z,a,b,f,s,w,p)

def samples(raw,axial=False,load=0):
    a=raw[:,1:6]
    b=raw[:,7:].copy()
    # In axial-only mode add back the known multiple of A on observed modes.
    if axial:b[:,1:6]+=2*load*a
    return np.column_stack((a,b))

def vandermonde(V,cols,p,heartbeat=lambda:None):
    a=np.empty((len(V),len(cols)),np.float64)
    for j,idx in enumerate(cols):
        r=V[:,idx[0]]
        for i in idx[1:]:r=(r*V[:,i])%p
        a[:,j]=r
        if j%200==0:heartbeat()
    return a

"""Finite field nullspace by exact blocked elimination in binary64."""
import numpy as np

def mod(a,p):
    a-=np.rint(a/p)*p
    return a

def echelon(A,p,b=64,heartbeat=lambda:None):
    """Destructive. Return pivot indices. Rows are centered field elements."""
    n,m=A.shape
    if A.dtype!=np.float64 or 2*b*p*p>=2**52:
        raise ValueError("Elimination range")
    piv=[]
    for t in range(0,n,b):
        r=len(piv)
        w=min(t+b,n)
        if r==m:break
        z=mod(A[t:w],p)
        a=len(z)
        # Eliminate this panel and retain row-echelon pivots.
        k=0
        while k<a:
            nz=np.flatnonzero(z[k])
            if not len(nz):
                a-=1
                if k<a:z[k]=z[a]
                if a%12==0:heartbeat()
                continue
            j=int(nz[0])
            h=z[k]
            inv=pow(int(h[j]),-1,p)
            h*=inv
            mod(h,p)
            if k+1<a:
                rest=z[k+1:a]
                rest-=rest[:,j,None]*h
                mod(rest,p)
            piv.append(j)
            k+=1
            if k%12==0:heartbeat()
        if k:
            # Triangle in the chronological pivot ordering.
            # Reduce the panel completely to use a matrix product below.
            for j in range(k-1,0,-1):
                z[:j]-=z[:j,piv[r+j],None]*z[j]
                mod(z[:j],p)
                if j%12==0:heartbeat()
            if r<t:A[r:r+k]=z[:k].copy()
            rows=A[r:r+k]
            stride=min(384,max(24,1000000//m))
            for t0 in range(w,n,stride):
                y=A[t0:t0+stride]
                y-=y[:,piv[r:]]@rows
                mod(y,p)
                heartbeat()
        heartbeat()
    return piv

def null(A,p,piv,b=64,heartbeat=lambda:None):
    m=A.shape[1]
    ind=set(piv)
    u=[j for j in range(m) if j not in ind]
    k=len(piv)
    if m*p*p>=2**52:raise ValueError("Solve range")
    f=np.zeros((m,len(u)),np.float64)
    f[u,np.arange(len(u),dtype=int)]=1
    while k:
        j=max(0,k-b)
        q=A[j:k]
        stride=min(1024,max(48,3200000//m))
        for off in range(0,len(u),stride):
            sub=slice(off,off+stride)
            f[piv[j:k],sub]=mod(-q@f[:,sub],p)
            heartbeat()
        for l in range(k-1,j,-1):
            i=piv[l]
            f[piv[j:l]]-=q[:l-j,i,None]*f[i]
            f[piv[j:l]]=mod(f[piv[j:l]],p)
            if l%16==0:heartbeat()
        k=j
        heartbeat()
    return f

def check(v,g,p,heartbeat=lambda:None):
    if v.shape[1]*p*p>=2**52:raise ValueError("Validation range")
    for j in range(0,len(v),64):
        for k in range(0,g.shape[1],640):
            y=v[j:j+64]@g[:,k:k+640]
            if np.any(mod(y,p)):return False
            heartbeat()
    return True

"""Pseudoscalar identity suggested by the modular nullspace. Variable order -m to m."""
def mixed(x,y):
    def half(u,v):
        a,b,c,d,e=u # X_-2,...,X_2
        z,j,k,l,m,n,o=v # B_-3,...,B_3
        return (a*b*o+4*a*c*n-3*a*d*m+2*b*c*m
                +a*k*o+4*a*l*n-3*a*m*m-b*j*o-3*b*k*n-2*b*l*m)
    return half(x,y)-half(x[::-1],y[::-1])

# Science driver. Appended to model.py, modsolve.py and mixed.py.
from math import comb
from hashlib import sha256

def require(z,reason):
    if not z:raise ValueError(reason)

FLIP=np.array([4,3,2,1,0,11,10,9,8,7,6,5])

def chosenpoint(p,t0,a,b,f,s,c):
    den=pow(1+t0*t0,-1,p)
    return [(1-t0*t0)*den%p,2*t0*den%p,a,b,f,s,c]

def evaluate_points(data,p):
    return samples(chart(*np.array(data,dtype=np.int64).T,p))%p

def tangent(point,p,free,axial):
    # Exact centered differentiation of polynomials of degree <=10.
    data=[point];groups=[]
    for k in ([0,2,3,4,5,6] if free else [0,2,3,4,5]):
        d=[]
        for j in range(1,6 if k==0 else 2+1):
            # For k=0 use 5 pairs. The others have degree at most 2.
            m=5 if k==0 else 2
            wt=(-1)**(j+1)*comb(2*m,m-j)*pow(comb(2*m,m)*j,-1,p)%p
            for sign in (1,-1):
                u=j*sign
                t,z,*_=point
                vec=list(point)
                if k==0:
                    y=pow(1+u*u,-1,p)
                    vec[0]=((1-u*u)*t-2*u*z)*y%p
                    vec[1]=((1-u*u)*z+2*u*t)*y%p
                    w=wt*pow(1+u*u,5,p)*sign%p
                else:
                    vec[k]=(vec[k]+u)%p
                    w=wt*sign%p
                d.append((len(data),w));data.append(vec)
        groups.append(d)
    A=evaluate_points(data,p)
    Y=[(A[0]*np.array(SPIN))%p]
    for g in groups:Y.append(sum(A[i]*w for i,w in g)%p)
    if axial:
        for row in Y:row[5]=row[11]=0
    return A[0],np.array(Y,dtype=np.float64)

def deval(pt,idx,p,heartbeat):
    mat=np.zeros((12,len(idx)),np.float64)
    for i,mon in enumerate(idx):
        if i%500==0:heartbeat()
        for r,j in enumerate(mon):
            v=1
            for a in mon[:r]+mon[r+1:]:v=v*int(pt[a])%p
            mat[j,i]+=v
    return mod(mat,p)

def rowspace(W,p,heartbeat):
    a=W.copy()
    piv=echelon(a,p,heartbeat=heartbeat)
    return a[:len(piv)].astype(np.int64).tolist()

def conorm(F,J,points,p,free,axial,heartbeat):
    n=len(J)
    report=[]
    for label,pt in points:
        v,Y=tangent(pt,p,free,axial)
        row={'probe':label,'p':pt,'dimension':len(rowspace(Y,p,heartbeat))}
        grads=[]
        for reflect in (False,True):
            x=v[FLIP] if reflect else v
            g=deval(x,J,p,heartbeat)
            K=np.empty((F.shape[1],12),np.float64)
            for i in range(0,len(K),480):
                K[i:i+480]=mod((g@F[:,i:i+480]).T,p)
                heartbeat()
            if reflect:K=K[:,FLIP]
            require(check(Y,K.T,p,heartbeat),'nonzero tangent action')
            grads.append(K)
        row['positive_spin']=rowspace(grads[0],p,heartbeat)
        row['both_spins']=rowspace(np.vstack(grads),p,heartbeat)
        report.append(row)
    return report



"""Infinitesimal change of the exterior normal derivative due to the
symmetric tangential derivative of the shape operator. Modular integers.
The four cubic entries in the moving frame are (a, i*b, f, i*l)."""
def response(t,z,a,b,f,l,c,p):
    def m(u,v):
        return u*v%p
    tt=m(t,t);zz=m(z,z)
    def parts(j):
        return (t,-z,0) if not j else (z,t,j)
    def tr(A):
        _,x,y=A
        return ((a+f)*x-(b+l)*y)%p
    def kee(A):
        _,x,y=A
        return m(zz,(a*x-b*y)%p)
    def ke(A,B):
        _,x,y=A
        _,u,v=B
        return m(-z,(a*m(x,u)-b*(m(x,v)+m(y,u))-f*m(y,v))%p)
    def tri(A,B,C):
        _,x,y=A
        _,u,v=B
        _,r,s=C
        return (a*m(m(x,u),r)-b*(m(m(y,u),r)+m(m(x,v),r)+m(m(x,u),s))
                -f*(m(m(y,v),r)+m(m(y,u),s)+m(m(x,v),s))+l*m(m(y,v),s))%p
    g=parts(0)
    def h(A,B):
        return (m(m(A[0],B[0]),tr(g))+m(t,(m(A[0],tr(B))+m(B[0],tr(A)))%p)-ke(A,B))%p
    def q(i):
        js=[1 if i>0 else -1]*abs(i)+[0]*(3-abs(i))
        A,B,C=[parts(j) for j in js]
        v=m(m(m(A[0],B[0]),C[0]),m(8*t,tr(g)))-m(2*(tt-c),tri(A,B,C))
        for j in range(3):
            v-=m(m(4*t,A[0]),ke(B,C))
            v+=m(m(A[0],B[0]),(m(2*(2*tt-c),tr(C))-2*kee(C))%p)
            if js[j]==0:
                v-=h(B,C)
            A,B,C=B,C,A
        return v%p
    def x(i):
        js=[1 if i>0 else -1]*abs(i)+[0]*(2-abs(i))
        return h(*map(parts,js))
    return np.column_stack(tuple(x(i) for i in range(-2,3))+tuple(q(i) for i in range(-3,4)))

def differential(V,W,J,p,heartbeat):
    # D(z[I]) in the direction W on each row of V. No divisions.
    D=np.empty((len(V),len(J)),np.float64)
    for j,I in enumerate(J):
        val=V[:,I[0]]
        der=W[:,I[0]]
        for i in I[1:]:
            der=(der*V[:,i]+val*W[:,i])%p
            val=val*V[:,i]%p
        D[:,j]=der
        if j%200==0:heartbeat()
    return D

def symbol(t,z,u,v,c,p,order):
    # Principal variation at a plane displaced by exp((u,i*v).x_tan).
    s=(v*v-u*u)%p
    d=(-z*u)%p
    a=[(-t)%p,(-d)%p]
    b=[0*t,(c-t*t)%p]
    for j in range(order+2):
        a.append(s*a[j]%p)
        b.append((s*b[j]+t*a[j+1]+d*a[j])%p)
    def lift(coeff,idx):
        for j in idx:
            n,r=(t,d) if j==0 else (z,(t*u-j*v)%p)
            coeff=[(n*y+r*x)%p for x,y in zip(coeff,coeff[1:])]
        return coeff[order]
    def axes(n,i):
        return [1 if i>0 else -1]*abs(i)+[0]*(n-abs(i))
    X=[-lift(a,axes(2,i))%p for i in range(-2,3)]
    B=[(-2*lift(b,axes(3,i))-(3-abs(i))*(X[i+2] if abs(i)<3 else 0))%p for i in range(-3,4)]
    return np.column_stack((*X,*B))

def edge(n,p,seed,c,order):
    rng=np.random.default_rng(seed)
    T=rng.integers(p,size=n)
    bad=(1+T*T)%p==0
    while bad.any():
        T[bad]=rng.integers(p,size=bad.sum())
        bad=(1+T*T)%p==0
    inv=np.array([pow(int(v),-1,p) for v in (1+T*T)%p],dtype=np.int64)
    t=(1-T*T)*inv%p
    z=(2*T)*inv%p
    a,b,f,w,u,v=rng.integers(p,size=(6,n),dtype=np.int64)
    if c is not None:w[:]=c%p
    V=samples(chart(t,z,a,b,f,np.zeros(n,dtype=np.int64),w,p))
    if order==4:return V,rng.integers(p,size=V.shape,dtype=np.int64)
    return V,symbol(t,z,u,v,w,p,order)


from math import isqrt

def prime(p):
    return type(p) is int and 1009<=p<=100200 and all(p%j for j in range(2,isqrt(p)+1))

def columns(d,m,mode,limit,quotient,heartbeat):
    allowed=tuple(i for i in range(5,12) if mode!='axial' or i not in (5,11))
    by=[]
    for i in range((limit if limit is not None else d)+1):
        y={}
        for j,u in enumerate(cr(allowed,i)):
            if j%3000==0:heartbeat()
            y.setdefault(sum(SPIN[k] for k in u),[]).append(u)
        by.append(y)
    result=[]
    for i,y in enumerate(by):
        for j,u in enumerate(cr(range(5),d-i)):
            if j%1500==0:heartbeat()
            r=m-sum(SPIN[k] for k in u)
            for w in y.get(r,[]):
                # Lead of the known cubic, using B-degree and then lex order.
                if quotient and 0 in u and 7 in w and 11 in w:continue
                result.append(u+w)
    result.sort()
    return result

def canonical(F,p):
    # Rectangular nullspace, canonical coefficients from the earliest free rows.
    k=F.shape[1]
    require(0<k<=8,'only small certificates')
    G=F.copy()
    a=0
    pivots=[]
    for i in range(G.shape[0]):
        js=np.flatnonzero(G[i,a:])
        if not len(js):continue
        j=a+int(js[0])
        G[:,[a,j]]=G[:,[j,a]]
        G[:,a]=mod(G[:,a]*pow(int(G[i,a]),-1,p),p)
        x=G[i].copy()
        x[a]=0
        G=mod(G-G[:,a,None]*x[None,:],p)
        a+=1
        pivots.append(i)
        if a==k:break
    require(a==k and np.all(G[pivots]==np.eye(k)),'canonical basis')
    return pivots,G

def fingerprint(F,p,heartbeat):
    h=sha256()
    for i in range(0,len(F),48):
        b=F[i:i+48]
        require(np.all(b==np.rint(b)) and np.all(np.abs(b)<p),'field range')
        h.update(np.asarray(b%p,dtype='<u4').tobytes())
        heartbeat()
    return h.hexdigest()

def validate(J,F,c,p,seed,heartbeat):
    if F.shape[1]==0:return
    for i in range(3):
        V=samples(draw(71,p,seed+10000*(i+1),c,face=(i==1)))
        A=vandermonde(V,J,p,heartbeat)
        require(check(A,F,p,heartbeat),'held-out values')
        heartbeat()

def probes(p,c):
    result=[]
    for z in [0,pow(4,-1,p),-pow(4,-1,p)%p] if c is None else [c]:
        for m in [2,3]:
            result.append(('monopole_'+str(m),chosenpoint(p,m,1,1,0,1,z)))
        result.append(('face',chosenpoint(p,2,3,5,7,0,z)))
        result.append(('tilted',chosenpoint(p,2,3,5,7,11,z)))
        if c is not None or not z:
            result.append(('aligned_ray',chosenpoint(p,0,1,1,0,1,z)))
            result.append(('transverse_ray',chosenpoint(p,1,1,1,0,1,z)))
    return result

def gradients(F,J,p,c,ax,heartbeat):
    if not F.shape[1]:return []
    result=conorm(F,J,probes(p,c),p,c is None,ax,heartbeat)
    for row in result:row.pop('positive_spin')
    return result

def normal_restriction(F,J,p,c,seed,order,heartbeat):
    k=F.shape[1]
    if not k:return F,0
    def evaluate(C,n,sd):
        D=np.empty((n,C.shape[1]),np.float64)
        for ib in range(0,n,256):
            j=slice(ib,min(n,ib+256))
            V,W=edge(j.stop-ib,p,sd+ib,c,order)
            H=differential(V,W,J,p,heartbeat)
            for i in range(0,C.shape[1],128):
                a=slice(i,i+128)
                D[j,a]=mod(H@C[:,a],p)
                heartbeat()
        return D
    D=evaluate(F,k+k//6+59,seed)
    piv=echelon(D,p,heartbeat=heartbeat)
    if len(piv)==k:return F[:,:0],k
    L=null(D,p,piv,heartbeat=heartbeat)
    W=np.empty((len(F),L.shape[1]),np.float64)
    for i in range(0,len(F),100):
        for j in range(0,L.shape[1],128):
            W[i:i+100,j:j+128]=mod(F[i:i+100]@L[:,j:j+128],p)
            heartbeat()
    for j in range(2):require(not np.any(evaluate(W,67,seed+100000+100000*j)),'held-out derivative')
    return W,len(piv)

def kernel_block(cfg,heartbeat):
    p=cfg['prime'];d=cfg['degree'];m=cfg['spin'];mode=cfg['mode']
    seed=cfg['seed'];c=cfg['c'];lim=cfg['limit'];task=cfg['task']
    require(prime(p) and mode in ('joint','axial','free') and task in ('lift','normal','scan'),'config')
    require((c is None)==(mode=='free') and (mode!='axial' or c==[0,1]),'loading')
    if c is not None:c=c[0]*pow(c[1],-1,p)%p
    ax=mode=='axial'
    quotient=(task=='lift' and not ax)
    require((lim==2 and 3<=d<=19 or lim is None and 3<=d<=11) and 0<=m<=3*d,'degree')
    J=columns(d,m,mode,lim,quotient,heartbeat)
    n=len(J)
    require(1<=n<=11000 and n*p*p<2**50,'size')
    V=samples(draw(n+n//8+71,p,seed,c))
    M=vandermonde(V,J,p,heartbeat)
    piv=echelon(M,p,heartbeat=heartbeat)
    F=null(M,p,piv,heartbeat=heartbeat)
    del M
    k=F.shape[1]
    require(k==n-len(piv),'nullity')
    out={'columns':n,'kernel':k,'quotient':quotient,'index_sha256':sha256(np.asarray(J,np.uint8).tobytes()).hexdigest()}
    if task=='lift':
        pivots,F=canonical(F,p)
        out['pivot']=pivots
        out['coeff']=F.astype(np.int64).T.tolist()
    out['basis_sha256']=fingerprint(F,p,heartbeat)
    validate(J,F,c,p,seed,heartbeat)
    out['gradients']=gradients(F,J,p,c,ax,heartbeat)
    if task=='normal':
        # j=1 is the full first derivative test since osculating quadrics
        # supply the lower-order baseline. Subsequent j are principal parts.
        levels=[]
        for order in ([1,2,3,4] if c==0 and not ax else [1,2,4]):
            F,rank=normal_restriction(F,J,p,c,seed+order*1000000,order,heartbeat)
            D=gradients(F,J,p,c,ax,heartbeat)
            levels.append({'order':order,'rank':rank,'survived':F.shape[1],
                           'hash':fingerprint(F,p,heartbeat),'gradients':D})
            if not F.shape[1]:break
        out['levels']=levels
    if 'expected' in cfg:
        e=cfg['expected']
        ok=k==e[0] and [h['survived'] for h in out.get('levels',[])]==e[1:]
        out['passed']=ok
    return out

def checks(p,seed,heartbeat):
    require(prime(p),'field')
    rng=np.random.default_rng(seed)
    T=rng.integers(p,size=83)
    T[(1+T*T)%p==0]=0
    r=np.array([pow(int(j),-1,p) for j in (1+T*T)%p])
    t=(1-T*T)*r%p;z=2*T*r%p
    u,v,c=rng.integers(p,size=(3,len(T)),dtype=np.int64)
    K=[(-u*u%p)*u%p,(-u*u%p)*v%p,(u*v%p)*v%p,(v*v%p)*v%p]
    H=samples(chart(t,z,-u*u%p,v*v%p,-u*v%p,0*t,c,p))
    require(not np.any((H-symbol(t,z,u,v,c,p,0))%p),'face datum')
    W=symbol(t,z,u,v,c,p,1)
    require(not np.any((W-response(t,z,*K,c,p))%p),'cubic variation')
    for j in (0,1):
        H=symbol(t,z,u,v,c,p,j)
        A=symbol(t,z,u,v,c,p,j+2)
        D=symbol(t,z,u,v,c,p,j+4)
        s=((v*v-u*u)%p)[:,None]
        require(not np.any((D-2*s*A+s*s%p*H)%p),'biharmonic recurrence')
    V=samples(draw(79,p,seed+4141))
    require(all(mixed([int(x) for x in row[:5]],[int(x) for x in row[5:]])%p==0 for row in V),'cubic')
    require(mixed(list(range(5)),list(range(7)))%p!=0,'negative control')
    for d in (3,4,5):
        for m in (0,2):
            for ax,lim in [(False,None),(False,2),(True,None)]:
                require(columns(d,m,'axial' if ax else 'joint',lim,False,heartbeat)==indices(d,m,ax,lim,heartbeat),'columns')
    A=rng.integers(p,size=(124,83),dtype=np.int64)
    B=rng.integers(p,size=(83,86),dtype=np.int64)
    A[:83]=np.eye(83,dtype=np.int64);B[:,:83]=np.eye(83,dtype=np.int64)
    X=(A@B)%p;M=X.astype(np.float64)
    piv=echelon(M,p,heartbeat=heartbeat)
    F=null(M,p,piv,heartbeat=heartbeat)
    r,F=canonical(F,p)
    require(len(piv)==83 and len(r)==3 and not np.any(X@F.astype(np.int64)%p),'planted')
    return dict(passed=True,planted=len(piv),variations=83,cubic=79)

def run_block(config,heartbeat):
    heartbeat()
    if config['task']=='test':
        out=checks(config['prime'],config['seed'],heartbeat)
    else:out=kernel_block(config,heartbeat)
    heartbeat()
    return out
