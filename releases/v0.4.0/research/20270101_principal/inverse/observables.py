"""Physical constraints in Newtonian coordinates and exact discovery observables."""
from fractions import Fraction as F
from math import comb, factorial, lcm, gcd
from collections import Counter
from itertools import product
from transform import shape,canon,solve_node,demand,fact,parts,sectoral,closure,matrices,matvec

def resonance(m):
    return F(1,2*m+3)

def slope(m):
    return F((2*m+5)*(2*m+3)**2,2*(m+1)*(2*m+1))

def load_value(cfg):
    return F(cfg['c']) if 'c' in cfg else resonance(cfg['r'])

def add_input(row,dx):
    """Add a sectoral derivative to U, hence to s and V at this order."""
    if not dx:return row
    D,A,V=row
    E=lcm(D,dx.denominator)
    f=E//D
    if f!=1:
        for a in A:
            for i in range(len(a)):a[i]*=f
        V=[v*f for v in V]
    w=dx.numerator*(E//dx.denominator)
    A[0][0]+=w
    V[0]+=w
    return E,A,V


def law_node(I,S,inputs,material,config,beat):
    """S holds normalized derivatives. inputs and material use ordinary coefficients.

    Source amplitudes for Newtonian coordinates U are positive formal variables.
    Evaluation at X=-U is by reversing odd signs in U and c-c_r and using Z=-V.
    """
    node=solve_node(I,S,beat)
    m,e,H=shape(I)
    m=abs(m)
    typ=config['law']
    z=F(1 if len(I)==1 else 0)
    if typ=='raw' or m<3 or e or len(I)==1:return node,z
    r=config['r']
    f=fact(I)
    v=F(node[2][1],node[0]*f) if H else F(0)
    u=v/slope(m)
    if typ=='branch':
        demand(all(x in (r,-r,0) for x in I),'branch symmetry')
        a,b,h=I.count(r),I.count(-r),I.count(0)
        a,b=max(a,b),min(a,b)
        if m==r:
            demand(a==b+1 and (b or h) and (b,h) not in material,'material pivot')
            material[b,h]=u
            return node,z
        for j in range(b+1):
            for k in range(h+1):
                if not j and not k:continue
                K=canon((-r,)*(b-j)+(0,)*(h-k)+(r,)*(a-j))
                y=inputs[K]
                if y:
                    demand((j,k) in material,'missing material term')
                    u-=material[j,k]*y
    elif typ=='pullback':
        # Y_m=X_m-Z_{m+1,1}/[slope(m)(c-c_m)] away from resonance.
        # Each seed is a free Y. The linear material remainder must be retained.
        if load_value(config)==resonance(m):return node,z
    else:
        demand(typ=='fixed','unexpected material choice')
        if m in config.get('retain',[r]):return node,z
    gap=load_value(config)-resonance(m)
    demand(gap and r>=3,'singular projection pivot')
    z=u/gap
    node=add_input(node,z*f)
    return node,z

def shapes(config):
    typ=config['type']
    if typ=='family':
        r=config['r']
        h=config['zonal']
        total=config['order']
        base=config.get('modes',[r])
        tilt=config.get('tilt',0)
        other=config.get('other',0)
        nodes=set()
        # Selections of signed labels, capped in total order, axial anisotropy,
        # tilt and the sum of all amplitudes other than the distinguished pair.
        def recur(k,cap,J):
            if k==len(base):
                for j in range(min(cap,h)+1):
                    for p in range(min(cap-j,tilt)+1):
                        for a in range(p+1):
                            I=J+(0,)*j+(-1,)*a+(1,)*(p-a)
                            if I:nodes.add(canon(tuple(sorted(I))))
                return
            u=base[k]
            for n in range(min(cap,other if k else cap)+1):
                for a in range(n+1):
                    recur(k+1,cap-n,J+(-u,)*a+(u,)*(n-a))
        recur(0,total,())
        return sorted(nodes,key=lambda v:(len(v),v)),None
    if typ=='stripe':
        p=config['p']
        q=config['q']
        lo=config.get('lo',3)
        P=list(parts(p,lo))
        Q=list(parts(q,lo))
        l=config.get('qbegin',0)
        h=config.get('qend',len(Q))
        targets=[canon(sectoral(x,y)) for a,x in enumerate(P[config['begin']:config['end']],config['begin'])
                  for b,y in enumerate(Q[l:h],l) if p>q or b<=a]
        return closure(targets),set(targets)
    if typ=='packet':
        # Arbitrary finite Cartesian blocks of selected partitions.
        T={canon(sectoral(a,b)) for a,b in config['targets']}
        return closure(T),T
    raise ValueError('plan type')

def project(config,beat=lambda:None):
    S,X,c={},{},{}
    nodes,keep=shapes(config)
    for I in nodes:
        S[I],X[I]=law_node(I,S,X,c,config,beat)
    return S,X,c,keep

def all_residuals(S,X,c,cfg,beat=lambda:None):
    """Independent forward assembly. Return all signed sectoral differences."""
    out={}
    for l,(I,(D,A,V)) in enumerate(S.items()):
        if not l%128:beat()
        s,e,H=shape(I)
        m=abs(s)
        if m<3 or e:continue
        f=fact(I)
        v=F(V[1],D*f) if H else F(0)
        out[I]=v-slope(m)*(load_value(cfg)-resonance(m))*X[I]
    # Multiply forward by the common material series, independent of the pivot loop.
    for l,(J,y) in enumerate(X.items()):
        if not l%128:beat()
        s,e,H=shape(J)
        if abs(s)<3 or not y:continue
        for (j,k),g in c.items():
            I=canon(tuple(sorted(J+(-cfg['r'],)*j+(cfg['r'],)*j+(0,)*k)))
            if I in out:out[I]-=slope(abs(s))*y*g
    return out

def direct(U):
    """Return the anomalous coordinates in the sign X=-U."""
    for I,(D,A,V) in U.items():
        c=(-1)**(len(I)+1)
        F0=D*fact(I)
        yield I,[F(c*x,F0) for x in V]

def inspect(cfg):
    import time
    import psutil
    start=time.perf_counter()
    proc=psutil.Process()
    S,X,c,keep=project(cfg)
    print('core',round(time.perf_counter()-start,3),len(S),
          'max denominator bits',max(D.bit_length() for D,A,V in S.values()),
          'MiB',round(proc.memory_info().rss/2**20,2))
    C=Counter()
    err=all_residuals(S,X,c,cfg)
    if cfg['law']=='branch':demand(not any(err.values()),'branch unbalanced')
    for I,v in direct(S):
        s,e,H=shape(I)
        if keep is not None and I not in keep:continue
        if any(x and i>H+2-len(I) for i,x in enumerate(v)) and len(I)>1:
            C['above_cut']+=1
        if s==0 and len(v)>3 and not any(abs(x)<2 for x in I):
            if v[3]<0:C['neg_zonal']+=1
            if v[3]>0:C['pos_zonal']+=1
            if cfg['type']=='family' and len(I)<=14:
                print('weight',len(I),float(v[3]))
        C['terms']+=len(v)
        C['nonzero']+=sum(bool(x) for x in v)
    print(C,'solved input',sum(bool(v) for v in X.values()),
          'free residuals',sum(bool(v) for v in err.values()),flush=True)
    if c:print('detuning',[(k,round(float(y*(-1)**k[1]),9)) for k,y in sorted(c.items())[:12]])

if __name__=='__main__':
    import json,sys
    inspect(json.loads(sys.argv[1]))

# Exact sign and recurrence observables

def sgn(x):
    return '+' if x>0 else '-' if x<0 else '0'

def interval_pivots(A,beat=lambda:None,levels=(136,320,720)):
    """Leading LDL signs from directed integer rounding. '?' is inconclusive.

    Diagonal congruences are powers of two. All endpoints at one precision
    are in units 2^-bits. The elimination divides intervals not containing 0.
    """
    n=len(A)
    if not n:return '',0
    powers=[]
    for i,row in enumerate(A):
        demand(len(row)==n,'square matrix needed')
        u=abs(row[i]) or max(map(abs,row)) or 1
        powers.append((u.numerator.bit_length()-u.denominator.bit_length())//2)
    best=''
    for bits in levels:
        w=[]
        for i in range(n):
            beat()
            a=[]
            for j in range(i+1):
                x=A[i][j]
                demand(x==A[j][i],'symmetry')
                s=bits-powers[i]-powers[j]
                top=x.numerator<<max(0,s)
                bot=x.denominator<<max(0,-s)
                low=top//bot
                a.append((low,-((-top)//bot)))
            w.append(a)
        signs=''
        for k in range(n):
            beat()
            g,h=w[k][k]
            if g>0:signs+='+'
            elif h<0:signs+='-'
            else:break
            for i in range(k+1,n):
                if i%32==0:beat()
                a,b=w[i][k]
                for j in range(k+1,i+1):
                    c,d=w[j][k]
                    t0,t1,t2,t3=a*c,a*d,b*c,b*d
                    v0=min(t0,t1,t2,t3)
                    v1=max(t0,t1,t2,t3)
                    lo=min(v0//g,v0//h,v1//g,v1//h)
                    hi=-min((-v0)//g,(-v0)//h,(-v1)//g,(-v1)//h)
                    t,u=w[i][j]
                    w[i][j]=(t-hi,u-lo)
        if len(signs)>len(best):best=signs
        if len(best)==n:break
    return best+'?'*(n-len(best)),bits

def modular_rank(rows,p):
    piv={}
    for raw in rows:
        q=[x%p for x in raw]
        for j in range(len(q)):
            if not q[j]:continue
            if j in piv:
                x=q[j]
                q=[(u-x*v)%p for u,v in zip(q,piv[j])]
            else:
                x=pow(q[j],-1,p)
                piv[j]=[(v*x)%p for v in q]
                break
    return len(piv)

def recurrence(seq,beat):
    """Search low-complexity polynomial recurrences, retaining 3 test rows."""
    out=[]
    for p in (1000000007,1000000009):
        if any(x.denominator%p==0 for x in seq):
            out.append([p,'denominator'])
            continue
        s=[x.numerator*pow(x.denominator,-1,p)%p for x in seq]
        count=0
        found=[]
        for k in range(1,7):
            beat()
            for r in range(5):
                d=(r+1)*(k+1)
                if len(s)-k<d+3:continue
                count+=1
                rows=[[pow(n,j,p)*s[n+i]%p for i in range(k+1) for j in range(r+1)]
                      for n in range(len(s)-k)]
                before=modular_rank(rows[:-3],p)
                if before<d:found.append([k,r,d,before,modular_rank(rows,p)])
        out.append([p,count,found])
    return out

def sequence_summary(y,beat):
    def hank(seq):
        n=(len(seq)+1)//2
        return list(interval_pivots([seq[i:i+n] for i in range(n)],beat))
    m=len(y)
    out=dict(signs=''.join(map(sgn,y)),pivots=[hank(y),hank(y[1:])],
             ratio=''.join(sgn(y[j-1]*y[j+1]-y[j]**2) for j in range(1,m-1)))
    if m>=8 and any(y):out['recurrence']=recurrence(y,beat)
    if m>=3 and y[0]:
        # 1-a_0/A. The coefficient signs test a possible positive renewal relation.
        b=[0]
        for i in range(1,m):
            beat()
            b.append((y[i]-sum(b[j]*y[i-j] for j in range(1,i)))/y[0])
        out['renewal']=''.join(map(sgn,b[1:]))
    return out

def series_table(cfg,S,X,c,beat):
    """Real radial rays, the pressure correction and direct channel comparisons."""
    N=cfg['order']
    r=cfg['r']
    R={}
    for a in (0,1,2,3,4,5):
        y=[]
        for j in range(1,N//2+1):
            I=(-r,)*j+(r,)*j
            D,_,V=S[I]
            if a<=j*(r-2)+2 and a<len(V):y.append(-F(V[a],D*fact(I)))
        R['z'+str(a)]=sequence_summary(y,beat)
    if c:
        R['detuning']=sequence_summary([c[j,0] for j in range(1,(N-1)//2+1)],beat)
    if cfg['law']!='raw':
        # Induced X at spin 2r, factoring out the first allowable a^3*abar.
        y=[-X[(-r,)*(j+2)+(r,)*j] for j in range(1,(N-2)//2+1)]
        R['second']=sequence_summary(y,beat)
    modes=cfg.get('modes',[r])
    if len(modes)==2:
        t=modes[1]
        L=min(N,cfg['other'])
        C=[]
        for l,(I,(D,A,V)) in enumerate(S.items()):
            if not l%128:beat()
            if sum(I) or len(I)>L or len(V)<=3 or any(abs(x) not in modes for x in I):
                continue
            v=-F(V[3]*(-1)**len(I),D*fact(I))
            if I!=tuple(-x for x in reversed(I)):v*=2
            if v:C.append((len(I)-2,I.count(t),I.count(-t),v))
        for a,b,d in [(1,0,1),(-1,0,1),(1,0,4),(-1,0,4),(1,0,10),(-1,0,10),
                      (1,0,20),(-1,0,20),(0,1,1),(3,4,5),(-3,4,20)]:
            y=[F(0) for _ in range(max(0,L-1))]
            Re=[1];Im=[0]
            for _ in range(L):
                u,v=Re[-1],Im[-1]
                Re.append(u*a-v*b);Im.append(v*a+u*b)
            for n,x,z,v in C:
                y[n]+=v*F(Re[x]*Re[z]+Im[x]*Im[z],d**(x+z))
            R['ray_%d_%d_%d'%(a,b,d)]=sequence_summary(y,beat)
    return R

def signatures(S,M,lo,beat):
    P=sorted(parts(M,lo),key=lambda p:(len(p),p))
    expected=''.join('+' if len(p)%2 else '-' for p in P)
    y={}
    for k in range(min(M,7)+1):
        K=[]
        for p in P:
            beat()
            row=[]
            for q in P:
                I=canon(sectoral(p,q))
                D,A,V=S[I]
                row.append(F((-1)**(len(I)+1)*V[k],D*fact(I)))
            K.append(row)
        y[str(k)]=list(interval_pivots(K,beat))
    return dict(mass=M,by_length=expected,signs=y)

def coefficient_tests(cfg,S,X,c,keep,beat):
    """No conjectural inequality is used for accepting a work unit."""
    stats=Counter()
    first={}
    kinds=Counter()
    for l,(I,(D,A,V)) in enumerate(S.items()):
        if not l%128:beat()
        if keep is not None and I not in keep:continue
        n=len(I)
        m,e,H=shape(I);m=abs(m)
        demand(D>0 and len(A)==n and len(V)==H+1,'node schema')
        stats['nodes']+=1
        stats['max_order']=max(stats['max_order'],n)
        stats['max_degree']=max(stats['max_degree'],2*H+m+e)
        stats['max_bits']=max(stats['max_bits'],D.bit_length())
        pure=all(abs(i)>=2 for i in I)
        left=sum(i>=2 for i in I)
        right=sum(i<=-2 for i in I)
        for i,t in enumerate(V):
            stats['projections']+=1
            if t:stats['nonzero']+=1
            if n>1 and i>H+2-n:
                demand(t==0,'violation of proven degree reduction')
                stats['drop_zeros']+=1
                continue
            if n<2:continue
            if not t:stats['additional_zeros']+=1
            sign=sgn(t*(-1)**(n+1))
            if pure:
                sides='two_sided' if min(left,right)>1 else 'one_side'
                kinds[sides+sign]+=1
                if i>0:
                    channel='edge' if i==1 else 'interior'
                    kinds[sides+'_'+channel+sign]+=1
                    if sign!='+':first.setdefault(sides+'_'+channel+sign,[list(I),i])
                if sign!='+':first.setdefault('sectoral'+sign,[list(I),i])
            if i*2+m+e>=5 and i*2+e>=3:
                stats['axial_slots']+=1
                if t:stats['axial_nonzero']+=1
                if i==3 and m==e==0:
                    key='zonal6_'+('pure' if pure else 'ellipsoid')+sign
                    kinds[key]+=1
                    first.setdefault(key,[list(I),i])
            if m>=3 and e==0 and i==1:stats['material_slots']+=1
    out=dict(stats=dict(stats),kind=dict(kinds),first=first)
    if cfg['law']!='raw':
        errors=all_residuals(S,X,c,cfg,beat)
        retain=set() if cfg['law']=='branch' else set(cfg.get('retain',[cfg['r']]))
        def allowed(I):
            if cfg['law']=='pullback':
                return len(I)==1 or load_value(cfg)==resonance(abs(sum(I)))
            return abs(sum(I)) in retain
        demand(all(not v or allowed(I) for I,v in errors.items()),'common pressure balance failed')
        out['balance']=dict(checked=len(errors),retained=sum(bool(v) for v in errors.values()),
                            material_terms=len(c),induced=sum(bool(x) for I,x in X.items() if len(I)>1))
    if cfg['type']=='family':
        out['series']=series_table(cfg,S,X,c,beat)
    return out

def gram_basis(S,N,d,c,beat):
    """Allowed scalar consequences in separate positive frequency weights.

    Each term Z_(s+i,i) is multiplied by a word of conjugate harmonics
    of total spin -s. Sum with its conjugate. At i=1 use the residual of
    the one common material equation. Inputs have no quadratic background.
    """
    lookup={}
    subs={}
    labels={}
    matrices_by_mass={}
    def entries(a,b):
        I=canon(sectoral(a,b))
        if I not in lookup:
            D,_,V=S[I]
            den=D*fact(I)
            v=[F(y*(-1)**(len(I)+1),den) for y in V]
            if c is not None and len(I)==1:
                r=abs(I[0])
                demand(r>=3 and len(v)==1,'input support')
                v.append(-slope(r)*(c-resonance(r)))
            lookup[I]=v
        return lookup[I]
    def cuts(p):
        if p not in subs:
            items=[]
            counts=Counter(p)
            for powers in product(*(range(h+1) for h in counts.values())):
                if not 1<=sum(powers)<=d:continue
                left=tuple(x for x,j in zip(counts,powers) for _ in range(j))
                rem=tuple(x for (x,h),j in zip(counts.items(),powers) for _ in range(h-j))
                items.append((left,rem))
            subs[p]=items
        return subs[p]
    for M in range(3,N+1):
        P=sorted(parts(M),key=lambda p:(len(p),p))
        B=[]
        for p in P:
            beat()
            row=[]
            for q in P:
                H=Counter({((),k):u for k,u in enumerate(entries(p,q)) if k>=3 and u})
                for a,b in [(p,q),(q,p)]:
                    for head,tail in cuts(a):
                        for i,v in enumerate(entries(b,tail)):
                            if i>=(2 if c is None else 1) and v:H[head,i]+=v
                row.append({labels.setdefault(k,len(labels)):v for k,v in H.items() if v})
            B.append(row)
        matrices_by_mass[M]=B
    return list(labels),matrices_by_mass

def verify_gram(mats,vec,beat):
    proof=[]
    for M,B in mats.items():
        beat()
        A=[[sum(y*vec[j] for j,y in C.items()) for C in row] for row in B]
        s,b=interval_pivots(A,beat)
        proof.append([M,s,b])
        if s!='+'*len(B):return False,proof
    return True,proof

def gram_search(S,N,d,c,steps,beat):
    """Floating search is untrusted, certified outcomes require exact interval LDL."""
    import numpy as np
    from scipy.linalg import qr,solve_triangular
    beat()
    labels,mats=gram_basis(S,N,d,c,beat)
    L=[]
    a=sum(len(B)**2 for B in mats.values())
    n=len(labels)
    demand(a*n<20000000,'inappropriate Gram size')
    A=np.zeros((a,n))
    k=0
    for B in mats.values():
        beat()
        l=len(B)
        L.append((slice(k,k+l*l),l))
        for row in B:
            for r in row:
                for j,u in r.items():A[k,j]=float(u)
                k+=1
    diag=labels.index(((),3))
    for sl,l in L:
        t=np.sqrt(np.maximum(1.e-20,abs(A[sl,diag].reshape(l,l).diagonal())))
        A[sl]/=np.outer(t,t).reshape(l*l,1)
    norm=np.linalg.norm(A,axis=0)
    demand(np.isfinite(A).all() and min(norm)>0,'nonfinite or zero Gram column')
    A/=norm[None,:]
    beat()
    Q,R,p=qr(A,mode='economic',pivoting=True)
    beat()
    rank=int(sum(abs(np.diag(R))>1.e-10))
    V=Q[:,:rank].copy()
    del Q,A
    T=V.T.copy()
    Id=np.concatenate([np.eye(n).ravel() for sl,n in L])
    x=Id.copy()
    y=np.empty_like(x)
    best=-1.e100
    ans=dict(layers=N,degree=d,c=None if c is None else str(c),
             numerical_rank=rank,labels=n,ncoeff=a,proved=False)
    for k in range(steps):
        if not k%6:beat()
        for sl,n in L:
            G=x[sl].reshape(n,n)
            H=(G+G.T)*.5
            val,U=np.linalg.eigh(H)
            y[sl]=((U*np.maximum(val,1.))@U.T).ravel()
        u=T@(2*y-x)
        z=V@u
        x+=1.7*(z-y)
        if k%50 and k+1<steps:continue
        ms=[]
        for sl,n in L:
            t=z[sl].reshape(n,n)
            ms.append(float(np.linalg.eigvalsh((t+t.T)*.5)[0]))
        if min(ms)>best:
            best=min(ms)
            ans.update(best_step=k+1,best_minimum=best,worst_mass=ms.index(best)+3,
                       norm=float(np.linalg.norm(z)))
        if min(ms)>.001:
            b=np.zeros_like(norm)
            b[p[:rank]]=solve_triangular(R[:rank,:rank],u)
            b/=norm
            # One common positive scalar is immaterial. Dyadic rounding is untrusted.
            q=[round(float(v)*2**110) for v in b]
            g=gcd(*q)
            if not g:continue
            q=[x//g for x in q]
            ok,sig=verify_gram(mats,q,beat)
            if ok:
                ans.update(proved=True,step=k+1,pivots=sig,
                           witness=[[list(word),index,hex(a)] for (word,index),a in zip(labels,q) if a])
                break
    ans['iterations']=k+1
    return ans

# A continuum of fixed physical parameters from exact rational interpolation.
# x = -1/c. x=0 is the raw map, x=infinity denotes c=0.

def pole_forest(nodes,beat):
    """A laminar upper bound at every possible material pole, separately."""
    from transform import split
    tables={}
    for r,I in enumerate(nodes):
        if r%48==0:beat()
        n=len(I)
        g={}
        if n>1:
            s,e,H=shape(I)
            if H:
                for j,(A,B,_) in enumerate(split(I)):
                    if j and j%1024==0:beat()
                    a,b=tables[canon(A)],tables[canon(B)]
                    for k,v in a.items():
                        total=v+b.get(k,0)
                        if total>g.get(k,0):g[k]=total
                    for k,v in b.items():
                        if k not in a and v>g.get(k,0):g[k]=v
                if not e and abs(s)>=3 and H>=n-1:
                    m=abs(s)
                    g[m]=g.get(m,0)+1
        tables[I]=g
    return tables

def sample_config(x):
    return dict(type='sample',r=3,law='raw' if x==0 else 'pullback',
                c='0' if x is None or x==0 else str(F(-1,x)))

def pole_product(bound,x):
    d=1
    for m,j in bound.items():
        d*=(x+2*m+3)**j
    return d

def poly_eval(P,x):
    v=0
    for y in reversed(P):v=v*x+y
    return v

def poly_reduce(P,h):
    while len(P)>1 and not P[-1]:P.pop()
    g=gcd(h,*P)
    if g!=1:P=[x//g for x in P];h//=g
    return P,h

def interpolate(v):
    """Ordinary coefficients from values at 0,...,d by finite differences."""
    h=lcm(*(x.denominator for x in v))
    a=[x.numerator*(h//x.denominator) for x in v]
    diag=[]
    while a:
        diag.append(a[0])
        a=[x-y for x,y in zip(a[1:],a)]
    P=[diag[-1]]
    w=1
    for j in range(len(diag)-2,-1,-1):
        w*=j+1
        P=[diag[j]*w-j*P[0]]+[p-j*q for p,q in zip(P,P[1:])]+[P[-1]]
    return poly_reduce(P,h*w)

def div_linear(P,a):
    """Divide by x-a if possible."""
    if len(P)<2:return None
    q=[P[-1]]
    for k in range(len(P)-2,0,-1):q.append(P[k]+a*q[-1])
    if P[0]+a*q[-1]:return None
    return q[::-1]

def recover_function(bound,v,grid):
    """v_j=Z_i evaluated at grid[j]. The last entries include both real chambers and infinity."""
    d=sum(bound.values())
    y=[u*pole_product(bound,j) for j,u in enumerate(v[:d+1])]
    P,h=interpolate(y)
    for x,w in zip(grid[d+1:],v[d+1:]):
        if x is None:
            demand(F(P[d] if len(P)>d else 0,h)==w,'c=0 held-out mismatch')
        else:
            demand(poly_eval(P,x)*w.denominator==w.numerator*h*pole_product(bound,x),
                   'finite material held-out mismatch')
    D={}
    if any(P):
        for m,j in sorted(bound.items()):
            while j:
                q=div_linear(P,-2*m-3)
                if q is None:break
                P=q
                j-=1
            if j:D[m]=j
    return P,h,D

def changes(P):
    q=[x>0 for x in P if x]
    return sum(a!=b for a,b in zip(q,q[1:]))

def shifted(P,a):
    q=list(P)
    for i in range(len(P)-1,-1,-1):
        for j in range(i,len(P)-1):q[j]+=a*q[j+1]
    return q

def variations_on(P,a,b):
    """Descartes bound on (a,b), using an integer projective substitution."""
    if a is None:return changes([v*(-1)**i for i,v in enumerate(shifted(P,b))])
    if b is None:return changes(shifted(P,a))
    u=shifted(P,a)
    v=[x*(b-a)**i for i,x in enumerate(u)]
    return changes(shifted(v[::-1],1))

def modular_gcd(A,B,p):
    def trim(x):
        while x and not x[-1]:x.pop()
        return x
    a=trim([u%p for u in A])
    b=trim([u%p for u in B])
    while b:
        inv=pow(b[-1],-1,p)
        while len(a)>=len(b):
            q=a[-1]*inv%p
            start=len(a)-len(b)
            for i,y in enumerate(b):a[start+i]=(a[start+i]-q*y)%p
            trim(a)
        a,b=b,a
    return a

def newton_signs(P,D,bound):
    """Restore the unreduced denominator and test the ordered positive basis."""
    q=P.copy()
    for m,k in bound.items():
        for _ in range(k-D.get(m,0)):
            a=2*m+3
            q=[a*q[0]]+[x+a*y for x,y in zip(q,q[1:])]+[q[-1]]
    q=q[::-1]
    signs=[]
    for m,k in sorted(bound.items()):
        for _ in range(k):
            if not q:signs.append('0');continue
            t=[q[0]]
            for a in q[1:]:t.append(a-(2*m+3)*t[-1])
            signs.append(sgn(t[-1]))
            q=t[:-1]
    demand(len(q)<=1,'Newton bound failure')
    signs.append(sgn(q[0]) if q else '0')
    return ''.join(signs)

def spectrum_summary(I,functions,bound,stats,first):
    """Record implications, separately for forbidden axial rows and other rows."""
    s,e,H=shape(I)
    total=[]
    p=1000000007
    g=None
    def mark(label,i):
        stats[label]+=1
        first.setdefault(label,[list(I),i])
    for i,(P,h,D) in functions:
        stats['channels']+=1
        if not any(P):
            mark('identically_zero',i)
            continue
        stats['nonzero']+=1
        d=sum(D.values())
        stats['actual_factors']+=d
        stats['max_pole']=max(stats['max_pole'],max(D.values(),default=0))
        if i>0:
            channel='edge' if i==1 else 'interior'
            mark(channel+'_c0_'+sgn(P[-1] if d==len(P)-1 else 0),i)
            signs=newton_signs(P,D,bound)
            mark(channel+('_newton_failure' if '-' in signs else '_newton_ok'),i)
            if min(P)<=0:mark(channel+'_not_strict_monomial',i)
            degree=len(P)-1
            if min(P)>0 and any(P[j]**2*j*(degree-j)<P[j-1]*P[j+1]*(j+1)*(degree-j+1)
                                for j in range(1,degree)):
                mark(channel+'_newton_inequality_failure',i)
        if abs(s)+2*i+e<5 or 2*i+e<3:continue
        stats['axial']+=1
        if s==0 and not e and i==3:stats['zonal6']+=1
        if not D:mark('axial_polynomial',i)
        if len(P)<d+1:mark('axial_zero_c0',i)
        if len(P)>d+1:raise ValueError('unexpected pole at infinity')
        # x>1 is -1<c<0. -9<x<-2 is 1/9<c<1/2.
        # The next two windows are separated by exact material resonances.
        for a,b in [(1,None),(-9,-2),(-11,-9),(-13,-11)]:
            w=variations_on(P,a,b)
            name=('negative' if a==1 else str(a))+'_'+('none' if not w else 'single' if w==1 else 'multi')
            mark(name,i)
        total.append(P)
    # A constant modular gcd excludes a common algebraic root when all
    # leading coefficients survive. Nonconstant modular gcd is only a lead.
    if len(total)>=2:
        if all(u[-1]%p for u in total):
            g=total[0]
            for v in total[1:]:
                g=modular_gcd(g,v,p)
                if len(g)==1:break
            mark('common_candidate' if len(g)>1 else 'no_common_root',-1)
        else:mark('gcd_skipped',-1)
