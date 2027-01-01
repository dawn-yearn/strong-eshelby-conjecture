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

def faces(n,p,seed,c):
    rng=np.random.default_rng(seed)
    T=rng.integers(p,size=n)
    bad=(1+T*T)%p==0
    while bad.any():
        T[bad]=rng.integers(p,size=bad.sum())
        bad=(1+T*T)%p==0
    inv=np.array([pow(int(v),-1,p) for v in (1+T*T)%p],dtype=np.int64)
    t=(1-T*T)*inv%p
    z=(2*T)*inv%p
    a,b,f,w=rng.integers(p,size=(4,n),dtype=np.int64)
    if c is not None:w[:]=c%p
    K=rng.integers(p,size=(4,n),dtype=np.int64)
    return samples(chart(t,z,a,b,f,np.zeros(n,dtype=np.int64),w,p)),response(t,z,*K,w,p)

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

def evaluate_normal(J,F,p,c,seed,n,heartbeat):
    D=np.empty((n,F.shape[1]),np.float64)
    for ib in range(0,n,320):
        j=slice(ib,min(n,ib+320))
        V,W=faces(j.stop-ib,p,seed+ib,c)
        H=differential(V,W,J,p,heartbeat)
        for a in range(0,F.shape[1],160):
            k=slice(a,a+160)
            D[j,k]=mod(H@F[:,k],p)
            heartbeat()
    return D

def restrict_normal(J,F,p,c,seed,heartbeat):
    n=F.shape[1]
    if not n:return F,0
    D=evaluate_normal(J,F,p,c,seed,n+n//6+53,heartbeat)
    piv=echelon(D,p,heartbeat=heartbeat)
    if len(piv)==n:return F[:,:0],n
    H=null(D,p,piv,heartbeat=heartbeat)
    B=np.empty((len(F),H.shape[1]),np.float64)
    for ib in range(0,len(F),160):
        B[ib:ib+160]=mod(F[ib:ib+160]@H,p)
        heartbeat()
    for j in range(2):
        T=evaluate_normal(J,B,p,c,seed+100000+j*100000,83,heartbeat)
        require(not np.any(T),'held-out normal variation')
    return B,len(piv)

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
