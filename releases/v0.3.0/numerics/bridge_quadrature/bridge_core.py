"""Five-dimensional harmonic conductors and finite clamped comparisons.

All integrals divided by |S^4|. Each test is numerical. See BRIDGE.md.
No filesystem access, workers or accelerator use in this module.
"""
from functools import lru_cache
import numpy as np
from scipy.optimize import brentq
from scipy.special import elliprd, elliprf, roots_legendre

MULT = np.array([1., 1., 3.])
PI = np.pi

def _dot(a, b):
    return float(np.sum(MULT * np.array(a) * np.array(b)))

def _perp(a):
    return a - np.dot(a, MULT) / 5.

@lru_cache(None)
def _level(d):
    """Confocal parameter at unit exterior value. min d is zero."""
    a, b, c = d
    if d == (0., 0., 0.):
        return 1.
    if elliprd(a + 1.e-22, b + 1.e-22, c + 1.e-22) <= 1.:
        raise ValueError("unit level cannot enclose this focal set")
    return float(brentq(lambda t: elliprd(a+t, b+t, c+t)-1., 1.e-22, 2.,
                        xtol=1.e-25, rtol=2.e-15))

def _D(d):
    d = np.asarray(d, dtype=float)
    return tuple(map(float, d - np.min(d)))

def _confocal(x, d):
    """Positive squared coordinates grouped 1,1,3. Newton from below
    for the concave reciprocal of sum x/(d+l)."""
    a,b,c = d
    X,Y,Z = x
    rr = X + Y + Z
    if max(d) == 0.:
        return rr
    p = np.maximum(rr - max(d), X*(a == 0.) + Y*(b == 0.) + Z*(c == 0.))
    for _ in range(32):
        u,v,w = 1./(p+a), 1./(p+b), 1./(p+c)
        t = X*u + Y*v + Z*w
        dt = X*u*u + Y*v*v + Z*w*w
        p = p + t*(t-1.)/dt
        if np.max(abs(t-1.)) < 3.e-13:
            return p
    raise ArithmeticError("confocal solve failed")

def _coeffs(abc):
    """u, the three confocal integrals and a constant for J."""
    a,b,c = abc
    u = elliprd(a,b,c)
    inv = 1./(c*np.sqrt(a*b*c))
    Lx = None if np.array_equal(a,c) else (u-elliprd(c,b,a))/(a-c)
    Ly = None if np.array_equal(b,c) else (u-elliprd(c,a,b))/(b-c)
    Lv = (3.*inv - (0. if Lx is None else Lx) - (0. if Ly is None else Ly)) / (
        3 + int(Lx is None) + int(Ly is None))
    L = np.array([Lv if Lx is None else Lx, Lv if Ly is None else Ly, Lv])
    offset = -1.5*elliprf(a,b,c) + .5*c*u
    return u, L, offset

@lru_cache(None)
def _reference(d):
    """Compact data for the unit level of one emitter."""
    s = np.array(d) + _level(d)
    u,L,J0 = _coeffs(s)
    k = np.sqrt(np.prod(s))*s[-1]/3.
    B = k*L
    v = 1.-s*L
    P = 3.*s/5.
    I = -1.5*J0 - .25*_dot(P,v)
    lam = float(min(B/v))
    assert np.max(abs(np.array([u-1., _dot(B,1.)-1., _dot(v,1.)-2.]))) < 2.e-9
    return s, k, B, v, P, I, lam, J0

def _mode(x2, d, need_J):
    """Exterior u, -grad u divided by coordinates, one primitive and its gradient."""
    a,b,c = d
    t = _confocal(x2,d)
    abc = np.array([a+t,b+t,c+t])
    D = np.sum(x2/(abc*abc),axis=0)
    g = (3./(np.sqrt(np.prod(abc,axis=0))*abc[-1]*D))/abc
    if not need_J:
        return elliprd(*abc),g,None,None
    u,L,J0 = _coeffs(abc)
    grad = u - np.array(d)[:,None]*L
    return u,g,J0-.5*t*u+.5*np.sum(x2*grad,axis=0),grad

def _sphere(order):
    """Positive octant. v is the vertical fraction."""
    w,q = roots_legendre(order)
    v = (1.+w)/2.
    phi = PI/4.*(w+1.)
    a = np.cos(phi)**2
    v2 = v[:,None]**2
    nx = (1.-v2)*a[None,:]
    ny = (1.-v2)*(1.-a[None,:])
    nz = np.broadcast_to(v2, nx.shape)
    weight = .75*v2*q[:,None]*q[None,:]
    return np.stack([nx.ravel(),ny.ravel(),nz.ravel()]),weight.ravel()

def _avgd(modes):
    return _D(sum(w*(np.array(d)+5.*shift**2*(np.array(d)>0.))
                  for w,d,shift in modes))

def _mixture(x2, modes, need_J):
    u,g,J,P = 0.,0.,0.,0.
    for w,d,shift in modes:
        for mul in ((-1.,1.) if shift else (0.,)):
            x = x2
            ratio = 1.
            weight = w
            if shift:
                j = int(np.argmax(d))
                assert d[-1] == 0. and np.count_nonzero(d) == 1
                assert 0. < shift <= .5*np.sqrt(d[j])
                q = np.sqrt(x2[j])
                x = x2.copy()
                x[j] = (q-mul*shift)**2
                ratio = (q-mul*shift)/q
                weight *= .5
            a,b,c,e = _mode(x,d,need_J)
            if shift:
                b[j] *= ratio
                if need_J:
                    e[j] *= ratio
            u = u + weight*a
            g = g + weight*b
            if need_J:
                J = J + weight*c
                P = P + weight*e
    return u,g,J,P

def _surface(n, modes, check):
    radii2 = np.array([1./np.sum(n/_reference(d)[0][:,None],axis=0) for w,d,c in modes])
    if len(modes)==1 and modes[0][-1]==0.:
        rad = np.sqrt(radii2[0])
    else:
        frac = np.array([c/np.sqrt(max(_reference(d)[0])) for w,d,c in modes])[:,None]
        lo = np.min((1.-frac)*np.sqrt(radii2),axis=0)
        hi = np.max((1.+frac)*np.sqrt(radii2),axis=0)
        rad = np.sqrt(lo*hi)
        for cnt in range(69):
            if cnt % 5 == 0:
                check()
            x2 = n*rad**2
            u,g,_,_ = _mixture(x2,modes,False)
            done = (abs(u-1.) < 5.e-13)|((hi-lo) < 6.e-15*rad)
            if done.all():
                break
            lo = np.where(u>1.,rad,lo)
            hi = np.where(u<1.,rad,hi)
            slope = rad*np.sum(n*g,axis=0)
            new = rad + 3.*u*(u**(1./3.)-1.)/slope
            new = np.where((new<=lo)|(new>=hi),.5*(lo+hi),new)
            rad = np.where(done,rad,new)
        else:
            raise ArithmeticError("unit level solve failed")
    x2 = n*rad**2
    u,g,J,P = _mixture(x2,modes,True)
    return rad,x2,u,g,J,P

def _body(modes, order, check, chart=1.):
    n,W = _sphere(order)
    az = np.array(_avgd(modes))
    chart_s = _reference(_D(az))[0] ** chart
    n = n*chart_s[:,None]
    denom = np.sum(n,axis=0)
    n = n/denom
    W = W*(np.sqrt(np.prod(chart_s))*chart_s[-1])/denom**2.5
    parts = []
    for j in range(0,len(W),6144):
        check()
        parts.append(_surface(n[:,j:j+6144],modes,check))
    r,x2,u,g,J,Jg = (np.concatenate(v,axis=-1) for v in zip(*parts))
    g2 = np.sum(x2*g**2,axis=0)
    nr = W*r**5/np.sum(x2*g,axis=0)
    dm = nr*g2
    xn = x2*g*nr
    V = np.dot(W,r**5)/5.
    P = (x2@dm)/MULT
    I = V - .5*(np.dot(dm,J) + np.sum(xn*Jg))
    m = dm.sum()
    B = .2 + (1.-5.*n/MULT[:,None])@(W*np.log(r))
    v = (1.-3.*n/MULT[:,None])@(dm/(3.*r**3))
    J0 = -np.sum(dm/r)/3.
    N0 = -np.dot(W,r*r)/6.
    d0 = 3.*N0 + 2.5*V
    e0 = 3.*J0 + 2.5*I
    d1 = _dot(P,B) - 3.*V
    e1 = _dot(P,v) - I
    a = V/P[2]
    first = np.sqrt(np.dot(dm*x2[2],(g[2]/g2/a-1.)**2)/P[2])
    tests = dict(monopole=abs(m/3.-1.),origin=abs(np.dot(dm,1./r**3)/3.-1.),
                 chart=abs(W.sum()-1.),monotone=max(0.,-float(g.min())),
                 level=np.max(abs(u-1.)),pohozaev=abs(np.dot(W,r**5*g2)/9.-1.),
                 pole2=max(abs(_perp(P-.6*az)))/max(P),
                 flux=max(abs(np.sum(xn,axis=1)/MULT/V-1.)),
                 trace=abs(_dot(1.,v)-2.))
    angle = []
    for i,j in [(0,1),(0,2),(1,2)]:
        rel = (g[i]-g[j])/np.maximum(g[i]+g[j],1.e-300)
        angle.append([float(rel.min()),float(rel.max())])
    data = dict(V=V,P=P,I=I,B=B,v=v,N0=N0,J0=J0,d0=d0,e0=e0,d1=d1,e1=e1,
                a=a,first=first,tests=tests,angular_ranges=angle)
    data["speed"] = np.sum(nr)
    return data,(x2,dm,xn,n,r,W,nr)

def _integrals(d, surf, check):
    """J_E and its gradient on the actual surface. E has the same capacity."""
    x2,dm,xn,n,r,W,nr = surf
    s,k,B,v,P,I,lam,J0 = _reference(d)
    J = J0 + .5*(v@x2)
    Jg = np.broadcast_to(v[:,None],x2.shape).copy()
    outer = np.flatnonzero(np.sum(x2/s[:,None],axis=0)>1.)
    for j in range(0,len(outer),8192):
        check()
        ix = outer[j:j+8192]
        y = x2[:,ix]
        l = _confocal(y,d)
        abc = np.array(d)[:,None]+l
        u,L,c0 = _coeffs(abc)
        gn = u - s[:,None]*L
        J[ix] = c0+.5*(_level(d)-l)*u+.5*np.sum(gn*y,axis=0)
        Jg[:,ix] = gn
    cross = -.5*np.dot(dm,J)
    # Integrate only the departure from the inner gradient. The total flux
    # of the continued quadratic is exactly twice the body volume.
    penalty = .5*np.sum(xn[:,outer]*(v[:,None]-Jg[:,outer]))
    return cross,penalty

def _record(modes,order,check,chart=1.,top=False):
    d = _avgd(modes)
    K,surface = _body(modes,order,check,chart)
    x2,dm,xn,n,r,W,nr = surface
    p = float(min(K["P"]))
    V,I,Sp = K["V"],K["I"],K["speed"]
    # Squared coordinates group two horizontal and three vertical components.
    flux,cross2,Hp = 0.,0.,0.
    for j in range(0,len(r),8192):
        check()
        ix = slice(j,j+8192)
        h,_,J,grad = _mode(x2[:,ix],d,True)
        flux += np.sum(xn[:,ix]*grad)
        cross2 -= np.dot(dm[ix],J)
        Hp += np.dot(nr[ix],h-1.)
    H = p*.5 + V - .5*flux
    B = p + 2.*I - cross2
    Z = I - 2.*p
    Zp = 6.*V - 2.*p
    Zpp = 10.*V - 6.*Sp
    # Homogeneous version of (5), no division by Z or H.
    gap = (H*Z-.5*B*Zp)/(V*V)
    wr = (Hp*Zp-H*Zpp)/(V*V)
    s,k,_,_,P0,I0,Lmax,_ = _reference(d)
    Hmin = .5*(p-min(P0))
    err = max(K["tests"].values())
    L,LT,fail,idx = _bound(K["P"],V,I)
    tensor = (H-LT*B)*Z/(V*V)
    data = dict(V=V,p=p,I=I,H=H,B=B,Z=Z,Zp=Zp,Zpp=Zpp,Hp=Hp,Hmin=Hmin,
                gap=tensor,trace_gap=gap,wr=wr,error=err,first=K["first"],
                L=L,LT=LT,invalid_at_zero=fail,active_pair=idx)
    if top:
        X,pen = _integrals(d,surface,check)
        data.update(P=K["P"].tolist(), D=list(d),s=s.tolist(),I_E=I0,V_E=.6*k,
                    le=Lmax,tests=K["tests"],B0=K["B"].tolist(),v0=K["v"].tolist(),
                    angular_ranges=K["angular_ranges"],
                    centers=[K[key] for key in ["d0","e0","d1","e1","N0","J0"]],
                    clipped_h=Hmin+pen,clipped_b=p-min(P0)+2.*(I-X),a=K["a"])
    return {k:float(v) if isinstance(v,np.floating) else v for k,v in data.items()}

def _one(modes,order,check,levels,chart):
    if min(w for w,d,s in modes)<=0. or abs(sum(w for w,d,s in modes)-1.)>1.e-12:
        raise ValueError("bad mixture")
    head = _record(modes,order,check,chart,True)
    V = head["V"]
    # t=x^3. Rescale the geometry by x before each evaluation.
    # For normalized fields H_new(1)=x^2 H(x^3), B_new(1)=B(x^3)/x.
    # Use an independent angular chart for the level integral.
    nodes,weights = roots_legendre(levels)
    Bq,Zq = 0.,0.
    profile = []
    # Integral of Z' on t in [0,1]. Z'_new(1)=x^2 Z'(t).
    err = head["error"]
    for z,w in zip(nodes,weights):
        x = float(.5*(z+1.))
        scaled = [(a,tuple(q*x*x for q in d),shift*x) for a,d,shift in modes]
        row = _record(scaled,order,check,chart*.86)
        Bq += 3.*w*row["H"]
        Zq += 1.5*w*row["Zp"]
        err = max(err,row["error"])
        profile.append([x]+[row[k] for k in PROFILE])
    bhat = abs(Bq-head["B"])/V
    zhat = abs(Zq-head["Z"])/V
    gaperr = abs(head["H"]*(Zq-head["Z"])-.5*(Bq-head["B"])*head["Zp"])/V**2
    gaperr = max(gaperr,abs(head["Z"]*head["LT"]*(Bq-head["B"]))/V**2)
    sensitivity = err*(1.+head["I"]/V)*(1.+head["p"]/V)
    head.update(Bq=float(Bq),Zq=float(Zq),db=float(bhat),dz=float(zhat),
                check_max=err,gap_error=float(max(sensitivity,gaperr)),profile=profile)
    return head

PROFILE = ("V","p","I","H","B","Z","Zp","Zpp","Hp","Hmin","gap","wr","error","first",
           "trace_gap","L","LT","invalid_at_zero","active_pair")

def _modes(item):
    return [(float(w),_D(d),float(shift)) for w,d,shift in item]

def evaluate(case,order,check):
    """One independently restorable block with a fixed one-parameter sweep."""
    n = int(order)
    levels = case.get("levels",max(18,round(order*.16)))
    chart = case.get("chart",.72)
    if case.get("control",False):
        levels = case.get("levels",9)
    rows = []
    for item in case["profiles"]:
        check()
        rows.append(_one(_modes(item),n,check,levels,chart))
    # The minimum uses all terminal geometries. Profile extrema are secondary
    # and may be compared after recovery on fixed geometries and common nodes.
    which = int(np.argmin([r["gap"] for r in rows]))
    ck = dict(moment=max(r["check_max"] for r in rows)<2.e-5,
              volume=min(r["V"] for r in rows)>0.,
              level_B=max(r["db"] for r in rows)<5.e-4,
              level_Z=max(r["dz"] for r in rows)<5.e-4)
    if case.get("ellipsoid", False):
        ck["analytic"] = max(max(abs(r["I_E"]-r["I"]),abs(r["V_E"]-r["V"]),
                                  abs(r["H"]),abs(r["B"]),abs(r["first"]),
                                  max(abs(x) for x in r["centers"][:4]))
                             for r in rows)<2.e-9
    return dict(gap=rows[which]["gap"],worst=which,levels=levels,checks={k:bool(v) for k,v in ck.items()},
                gap_error=max(r["gap_error"] for r in rows),rows=rows,
                profile_columns=["x",*PROFILE])

def _ell(d):
    return dict(case=dict(control=True,ellipsoid=True,profiles=[[[1.,d,0.]]]),
                expected_gap=0.,tolerance=2.e-9)

controls = [_ell(d) for d in ([0.,0.,0.],[1.4,.55,0.],[.2,0.,.4])]
controls.append(dict(case=dict(control=True,profiles=[[[.7,[1.,0.,0.],0.],
                                                        [.3,[0.,0.,0.],0.]]]),
                     expected_gap=0.00035212786,tolerance=3.e-9))

def _rod(x,phi):
    a = np.sqrt(x/(1.+5.*phi**2))
    return [[1.,[float(a*a),0.,0.],float(a*phi)]]

def _term(x,y,z=0.,shift=0.,w=.5):
    return [float(w),list(map(float,(x,y,z))),float(shift)]

def _pair(index,rng,count):
    # Adjacent members have identical averaged trace-free second moment.
    kind = index%6
    amp = np.linspace(.18,.96,count) if count>1 else [.63]
    L,R = [],[]
    if kind==0:
        x = float(np.exp(rng.uniform(np.log(4.),np.log(85.))))
        label = "common-rod"
        for a in amp:
            L.append(_rod(x,.5*a))
            R.append([_term(x*(1.+a),0.),_term(x*(1.-a),0.)])
    elif kind==1:
        x = float(np.exp(rng.uniform(np.log(.35),np.log(10.))))
        y = x*float(np.exp(rng.uniform(np.log(.04),0.)))
        b = rng.uniform(.4,1.)
        label = "planar-correlation"
        for a in amp:
            for s,out in ((1.,L),(-1.,R)):
                out.append([_term(x*(1.+a),y*(1.+a*b*s)),_term(x*(1.-a),y*(1.-a*b*s))])
    elif kind==2:
        label = "crossed-segments"
        x = float(np.exp(rng.uniform(np.log(1.),np.log(20.))))
        y = x*rng.uniform(.12,1.)
        w = rng.uniform(.25,.75)
        for a in amp:
            for s,out in ((1.,L),(-1.,R)):
                ph = .48*a
                px,py = (ph,.22) if s>0 else (.22,ph)
                X,Y = x/(1.+5.*px**2),y/(1.+5.*py**2)
                out.append([_term(X,0.,shift=np.sqrt(X)*px,w=w),
                            _term(0.,Y,shift=np.sqrt(Y)*py,w=1.-w)])
    elif kind==3:
        label = "vertical-and-mixed"
        x,y = rng.uniform(.06,.48,2)
        z = rng.uniform(.03,.32)
        for a in amp:
            for s,out in ((1.,L),(-1.,R)):
                out.append([_term(x*(1.+a),y*(1.+s*a),z*(1.-a)),
                            _term(x*(1.-a),y*(1.-s*a),z*(1.+a))])
    elif kind==4:
        label = "aspect-and-skew"
        x = float(np.exp(rng.uniform(np.log(2.),np.log(45.))))
        y = x*float(np.exp(rng.uniform(np.log(.003),np.log(.13))))
        w = rng.uniform(.17,.36)
        for a in amp:
            for s,out in ((1.,L),(-1.,R)):
                delta = a*(1.-w if s>0 else -w)*.9
                out.append([_term(x*(1.+delta/w),y*(1.-a),w=w),
                            _term(x*(1.-delta/(1.-w)),y*(1.+a*w/(1.-w)),w=1.-w)])
    else:
        label = "matched-three"
        x = float(np.exp(rng.uniform(np.log(.6),np.log(8.))))
        y = x*rng.uniform(.16,1.)
        w = rng.uniform(.14,.37)
        b = rng.uniform(.21,.46)
        for a in amp:
            for s,out in ((1.,L),(-1.,R)):
                X = x/(1.+5.*b**2)
                out.append([_term(X,0.,shift=np.sqrt(X)*b,w=w),
                            _term(x*(1.+a),y*(1.+s*a),w=(1.-w)/2),
                            _term(x*(1.-a),y*(1.-s*a),w=(1.-w)/2)])
    return [dict(family=label,pair=index,member=i,profiles=p) for i,p in enumerate([L,R])]

def propose_cases(seed,num,count=5):
    rng = np.random.default_rng(seed)
    cases = []
    for index in range((num+1)//2):
        cases.extend(_pair(index,rng,count))
    return cases[:num]

def _bound(P,V,I):
    """Necessary bound from all adjacent support pairs and pressure trace."""
    p = np.repeat(np.asarray(P,dtype=float),[1,1,3])/V
    p.sort()
    z = I/V
    # A ball or its last-bit perturbation needs no bound.
    if np.max(abs(p-3.))<1.e-9 and abs(z-6.)<1.e-9:
        return .5,.5,0.,-1
    L = max(0.,min(.5,(3.-p[0])/(z-2.*p[0]))) if p[0]<3. and z>2*p[0] else 0.
    # The most restrictive discrete chord supports suffice. At lambda=0
    # the upper constraint Q >= 0 is kept separately via the trace bound.
    def test(lam,lo,hi):
        return (sum(p)-z-3.*(lo+hi)+lo*hi
                -lam*np.sum((p-lo)*(p-hi)/(1.+lam*p)))
    LT = L
    worst = 0.
    tag = -1
    for j in range(4):
        lo,hi = p[j],p[j+1]
        if lo==hi and j and p[j-1]==lo:
            continue
        if test(LT,lo,hi)<-2.e-11:
            if test(0.,lo,hi)<=0.:
                LT = 0.
                worst = min(worst,test(0.,lo,hi))
            else:
                LT = brentq(test,0.,LT,args=(lo,hi),xtol=1.e-14,rtol=1.e-14)
            tag = j
    return float(L),float(LT),float(worst),tag
