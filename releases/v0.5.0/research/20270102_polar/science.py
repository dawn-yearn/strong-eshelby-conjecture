"""Common-body polynomial response. Exact integers and outward matrix bounds only."""
from math import comb, factorial as fact, prod, lcm
from fractions import Fraction as F
from functools import lru_cache
from collections import defaultdict
from hashlib import sha256

memo = lru_cache(None)
def need(b,s):
    if not b: raise ArithmeticError(s)

def modes(l):
    return [(l,j) for j in range(-l,l+1)]

Z = (0,0)
SYMS = [Z]+modes(2)+modes(4)

def polyadd(p,q,c=1):
    for d,v in q.items():
        p[d]=p.get(d,0)+c*v
    return {d:v for d,v in p.items() if v}

def mul(p,q):
    a=defaultdict(int)
    for i,x in p.items():
        for j,y in q.items():
            a[i+j]+=x*y
    return {i:v for i,v in a.items() if v}

@memo
def pol(n):
    return {2*i:(-1)**i*comb(n,i) for i in range(n+1)}

@memo
def leg(l):
    return {l-2*j:F((-1)**j*comb(l,j)*comb(2*l-2*j,l),2**l) for j in range(l//2+1)}

@memo
def deriv(l,m):
    # No Condon-Shortley sign. The radius input separately normalizes sectorals.
    return {i-m:a*fact(i)/fact(i-m)
            for i,a in leg(l).items() if i>=m}

@memo
def norm(h):
    l,m=h
    m=abs(m)
    return F(fact(l+m),fact(l-m)*(2*l+1)*(1 if m==0 else 2))

def harmonic_coeffs(t,m):
    p=dict(t)
    ans={}
    while p:
        l=max(p)+abs(m)
        d=deriv(l,abs(m))
        coeff=F(p[max(p)])/d[max(p)]
        ans[l,m]=coeff
        p=polyadd(p,d,-coeff)
    return ans

@memo
def coupling(a,b):
    l,m=a
    h,n=b
    u,v=abs(m),abs(n)
    num=mul(deriv(l,u),deriv(h,v))
    if m==0 or n==0: return harmonic_coeffs(num,m+n)
    # Positive labels are cosines, negative labels sines.
    if m>0 and n>0: terms=[(u+v,1),(abs(u-v),1)]
    elif m<0 and n<0: terms=[(u+v,-1),(abs(u-v),1)]
    else:
        j,k=(u,v) if m<0 else (v,u)
        terms=[(-j-k,1),(-abs(j-k), (j>k)-(j<k))]
    z={}
    for r,s in terms:
        if s:
            for key,c in harmonic_coeffs(mul(num,pol((u+v-abs(r))//2)),r).items():
                z[key]=z.get(key,0)+s*c/2
    return z

@memo
def pair(d,l):
    if d<l or (d-l)%2: return F(0)
    return F(fact(d),prod(range(2,d-l+1,2))*prod(range(1,d+l+2,2)))

@memo
def radial(n,l):
    # Integral of Y_l(v) P'_{n+1}(v.x) over directions, radial factor.
    q={d-1:d*a*pair(d-1,l) for d,a in leg(n+1).items() if d>l}
    need(sum(q.values())==1,("addition",n,l))
    return q

@memo
def expand(k,l):
    p={l+i:F(a) for i,a in pol(k).items()}
    al={}
    while p:
        n=max(p)
        s=radial(n,l)
        al[n]=p[n]/s[n]
        p=polyadd(p,s,-al[n])
    return al

def make_shape(task):
    # A single radial polynomial on S^2, scaled strictly by a certified enclosing radius.
    # A is stored as real normalized harmonic coefficients, cosine modes only.
    m=task["m"]
    amp=F(task["a"])
    need(amp>0 and m>=3,"positive amplitude and high mode")
    tilt=F(task.get("tilt","0"))
    mix=F(task.get("mix","0"))
    extra=task.get("extra",m+1)
    A={(m,m):1/deriv(m,m)[0]}
    if tilt: A[2,1]=tilt*F(2,3)
    if mix: A[extra,extra]=A.get((extra,extra),0)+mix/deriv(extra,extra)[0]
    H={Z:F(1)}
    H=polyadd(H,A,amp)
    bound=amp*(1+abs(tilt)+abs(mix))
    if task.get("order",1)==2:
        # Kill every degree >=3 Newtonian coefficient with a nonsectoral azimuth at order two.
        B={}
        for i,u in A.items():
            for j,v in A.items():
                B=polyadd(B,coupling(i,j),u*v)
        B={k:v*F(k[0]-1,2) for k,v in B.items() if k[0]>=3 and k[0]!=k[1]}
        H=polyadd(H,B,amp**2)
        # Angular addition theorem, or |P_l|<=1 for zonal terms.
        from math import isqrt
        for key,v in B.items():
            l,r=key
            c=norm(key)*(2*l+1)
            n=isqrt(c.numerator//c.denominator)
            if n*n<c:n+=1
            bound+=amp**2*abs(v)*n
    need(0<=bound<1,("radius",str(bound),task))
    pad=F(task.get("pad","0"))
    need(pad>=0,"padding")
    R=defaultdict(dict)
    for (l,j),v in H.items():
        R[j]=polyadd(R[j],deriv(l,j),v/((1+bound+pad)*(2 if j else 1)))
    den=lcm(*(a.denominator for p in R.values() for a in p.values()))
    return den,{k:{i:int(v*den) for i,v in p.items()} for k,p in R.items() if p},bound

@memo
def integ(j,m):
    if j%2:return F(0)
    return prod((F(2*i,j+2*i+1) for i in range(1,m+1)),start=F(1))/(j+1)

@memo
def kernel(l,m,maxdeg):
    a=deriv(l,m)
    v=[sum(x*integ(d+j,m) for j,x in a.items()) for d in range(maxdeg+1)]
    den=lcm(*(x.denominator for x in v))
    return den,[int(x*den) for x in v]

def moments(task,req):
    # req maps exponent d to the harmonics needed in <1_Omega r^d Y>.
    if task.get("shape")=="sphere":
        t=F(task["ratio"])
        need(0<t<1,"sphere")
        return {(d,h):F(3,d+3)*t**(d+3) if h==Z else F(0)
                for d,ys in req.items() for h in ys},"sphere"
    if task.get("shape")=="ellipsoid":
        t=F(task["ratio"])
        need(0<t<1,"ellipsoid")
        out={}
        for d,ys in req.items():
            for l,r in ys:
                out[d,(l,r)]=F(0) if r else 3*t*sum(a*t**j*comb((d-j)//2,i)*t**(2*i)*integ(j+2*i,(d-j)//2-i)
                    for j,a in leg(l).items() for i in range((d-j)//2+1))/(d+3)
        return out, "ellipsoid"
    den,H,bound=make_shape(task)
    weights={j:h for s,h in H.items() for j in {s,-s}}
    maxj=max(map(abs,weights))
    nmax=max(req)+3
    maxaz=max(abs(j) for ys in req.values() for l,j in ys)
    tab={0:{0:1}}
    out={}
    # The symmetric Laurent coefficients at +/-j coincide. Multiplying two
    # opposite signs creates (1-z^2)^min before reducing to the positive basis.
    factors={}
    for n in range(1,nmax+1):
        new={}
        possible=sorted({a+j for k in tab for a in {k,-k} for j in weights
                         if 0<=a+j<=maxaz+(nmax-n)*maxj})
        for r in possible:
            col=defaultdict(int)
            for j,h in weights.items():
                u=r-j
                if abs(u) not in tab: continue
                z=(abs(u)+abs(j)-r)//2
                if (j,z) not in factors: factors[j,z]=list(mul(h,pol(z)).items())
                for i,a in tab[abs(u)].items():
                    for d,b in factors[j,z]: col[d+i]+=a*b
            tmp={i:x for i,x in col.items() if x}
            if tmp: new[r]=tmp
        tab=new
        d=n-3
        if d not in req:continue
        denom=(d+3)*den**n
        for l,r in req[d]:
            need(l<=d and (d-l)%2==0,"moment parity")
            q=tab.get(r)
            if q is None:
                v=F(0)
            else:
                h,kern=kernel(l,r,((max(q)//32)+1)*32-1)
                v=F(3*sum(a*kern[i] for i,a in q.items()),h*denom)
            out[d,(l,r)]=v
    return out,str(bound)

def spec(task):
    d=task["cut"]
    axes=[y for l in range(d+1) for y in modes(l)]
    if task.get("probe",0):
        m=task["m"]
        for l in range(max(d+1,m-2),m+3):
            for j in range(max(0,m-4),min(l,m+4)+1):
                for s in sorted({j,-j}):
                    if l==m or abs(s)==m or abs(s)==l: axes.append((l,s))
    return axes

def request(axes,depth):
    req=defaultdict(set)
    req[0].add(Z)
    for i,y in enumerate(axes):
        l=y[0]
        for b in axes[:i+1]:
            for w in coupling(y,b):
                for d in range(l+b[0],l+b[0]+4*depth+1,2):req[d].add(w)
        for b in SYMS:
            for w in coupling(y,b):
                for d in range(w[0],l+2*depth+1,2):req[d].add(w)
    return req

def assemble(axes,M,k):
    V=M[0,Z]
    @memo
    def Y(n,w):
        return sum(a*M[d,w] for d,a in radial(n,w[0]).items())
    @memo
    def Fint(t,d,w):
        return sum(a*M[d+i,w] for i,a in pol(t).items())
    L=[]
    G=[]
    for i,y in enumerate(axes):
        l=y[0]
        row=[]
        for b in SYMS:
            v=sum(c*sum(a*Y(n,w) for n,a in expand(k,l).items() if n>=w[0])
                  for w,c in coupling(y,b).items())
            row.append(F(v))
        need(row[0]==Fint(k,l,y),"identity symbol")
        L.append(row)
        g=[]
        for j,b in enumerate(axes[:i+1]):
            d=l+b[0]
            a=sum(c*Fint(2*k,d,w) for w,c in coupling(y,b).items())
            if y==b:
                s=norm(y)*sum(F(3*c,d+3+j0) for j0,c in pol(2*k).items())
            else: s=F(0)
            g.append(s-a+row[0]*L[j][0]/V)
        G.append(g)
    return V,G,L

def bounds(G,L,V,bits,sgn):
    # sgn=+1 gives upper augmented matrix, hence a lower bound on L^T G^-1 L.
    n=len(G);s=len(SYMS);size=n+s
    def rnd(v):
        u=v/V
        return -sgn*((-sgn*(u.numerator<<bits))//u.denominator)
    C=[[0]*size for _ in range(size)]
    for i in range(n):
        for j,x in enumerate(G[i]):
            C[i][j]=C[j][i]=rnd(x)
        for j,x in enumerate(L[i]):
            C[i][j+n]=C[j+n][i]=rnd(x)
    for i in range(size): C[i][i]+=sgn*size
    for i in range(n):
        d=C[i][i]
        if d<=0:return None
        for j in range(i+1,size):
            a=C[i][j]
            if a:
                for k in range(j,size):
                    b=C[i][k]
                    if b:
                        C[j][k]-=sgn*((sgn*a*b)//d)
            C[j][j]+=sgn*(size-i)
    return [[-C[n+min(j,k)][n+max(j,k)] for k in range(s)] for j in range(s)]

def neg(A):
    # Inertia via symmetric pivoting and primitive integer Schur complements.
    from math import gcd
    count=0
    while A:
        n=len(A)
        i=next((j for j in range(n) if A[j][j]),None)
        if i is None:
            row=next(((j,k) for j in range(n) for k in range(j+1,n) if A[j][k]),None)
            if row is None:break
            i,j=row
            A[i]=[v+w for v,w in zip(A[i],A[j])]
            for b in A:b[i]+=b[j]
        d=A[i][i]
        count+=int(d<0)
        B=[j for j in range(n) if j!=i]
        sign=1 if d>0 else -1
        A=[[sign*(d*A[k][j]-A[k][i]*A[i][j]) for j in B] for k in B]
        divisor=gcd(*(u for r in A for u in r))
        if divisor>1:A=[[x//divisor for x in r] for r in A]
    return count

def counts(H,bits):
    def test(I,t):
        return neg([[int((int(i==j)*t*norm(SYMS[i])*(1<<bits)-H[i][j])*630)
                     for j in I] for i in I])
    # norm denominators divide 630 for the selected 14 nonconstant harmonics
    return [test(range(1,6),5),test(range(1,15),14),test(range(1,15),2)]

def small_sum(H,bits,n,r):
    # Lower Riemann sum for the r smallest positive-spectrum eigenvalues of
    # the exact PSD compression. Monotone even if rounded H has negative modes.
    cap=n*8
    last=0
    total=0
    for threshold8 in [1,2,4,6,8,10,12,14,16,20,24,32,40,48,64,80,96,112]:
        if threshold8>cap: break
        I=range(1,n+1)
        C=[[int(i==j)*threshold8*int(norm(SYMS[i])*630)*(1<<bits)-5040*H[i][j]
            for j in I] for i in I]
        left=neg(C)-(n-r)
        if left<=0: break
        total+=(threshold8-last)*left
        last=threshold8
    return total

@memo
def frame():
    vec=[(1,1),(1,-1),(1,0)]
    U=[]
    for a in vec:
        row=[]
        for b in vec:
            v={k:2*x for k,x in coupling(a,b).items()}
            if a==b:v[Z]-=1
            row.append(v)
        U.append(row)
    W=[]
    for i in range(3):
        v={}
        for a,x in U[2][2].items():
            for b,y in U[2][i].items():
                v=polyadd(v,coupling(a,b),2*x*y)
        if i==2:v[Z]-=1
        W.append(v)
    return U,W

def diagnostic(H,bits):
    def mult(p,q):
        return sum(x*y*H[SYMS.index(i)][SYMS.index(j)] for i,x in p.items() for j,y in q.items())/(1<<bits)
    U,W=frame()
    D=[[sum(mult(U[i][a],U[j][a]) for a in range(3)) for j in range(3)] for i in range(3)]
    A=[[v-int(i==j) for j,v in enumerate(row)] for i,row in enumerate(D)]
    # Exact Sylvester test for exclusion of every axis by just the first law.
    d2=A[0][0]*A[1][1]-A[0][1]**2
    det=(d2*A[2][2]+2*A[0][1]*A[0][2]*A[1][2]-
         A[0][0]*A[1][2]**2-A[1][1]*A[0][2]**2)
    first=D[2][2]
    both=sum(mult(x,x) for x in W)
    return dict(first_all=bool(A[0][0]>0 and d2>0 and det>0),
                z_first=bool(first>1),z_joint=bool(both>1),
                z_scalar=[float(mult(U[2][2],U[2][2])),float(mult(W[2],W[2]))],
                z_scores=[float(first),float(both)])

def compute(task):
    depths=task["k"]
    axes=spec(task)
    req=request(axes,max(depths))
    M,bd=moments(task,req)
    V=M[0,Z]
    need(0<V<1,"relative volume")
    answers=[]
    for k in depths:
        v,G,L=assemble(axes,M,k)
        for bits in (192,384,768,1536):
            lo=bounds(G,L,v,bits,1)
            hi=bounds(G,L,v,bits,-1)
            if lo is None or hi is None: continue
            if max(hi[j][j]-lo[j][j] for j in range(len(hi))) < (1<<(bits-32)):
                break
        if lo is None or hi is None:
            answers.append({"k":k,"unresolved":"rounding"})
            continue
        need(all(hi[j][j]>=lo[j][j] for j in range(len(hi))),"bound ordering")
        a=counts(lo,bits)
        b=counts(hi,bits)
        need(all(i<=j for i,j in zip(a,b)),"inertia ordering")
        info=diagnostic(lo,bits)
        item=dict(k=k,bits=bits,lower_counts=a,upper_counts=b,
                  sums8=[small_sum(lo,bits,n,r) for n,r in ((5,3),(14,8))],**info)
        if task.get("shape") in ("ellipsoid","sphere"):
            need(not any(a[:2]) and not info["first_all"] and not info["z_joint"] and not info["z_first"],"control")
        if k==depths[-1] or task.get("all",False):
            item["matrix"]=[hex(lo[i][j]) for i in range(len(lo)) for j in range(i+1)]
        item["width"]=hex(max(hi[i][i]-lo[i][i] for i in range(len(lo))))
        answers.append(item)
    return {"bound":bd,"volume":str(V),"receivers":len(axes),"moments":len(M),
            "degree":max(req),"results":answers}

