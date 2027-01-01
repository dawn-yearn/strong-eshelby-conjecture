"""Guarded Office kernel. See CAMPAIGN.md. All results are search data."""
from collections import Counter
from fractions import Fraction as F
from pathlib import Path
import hashlib
import json
import math
import os
import time
import numpy as np
from scipy.sparse import coo_matrix
from lift import Fast,Lift,Model,harmonic,multiplicity,amp,fastcoeff

CASES=('free','positive','resonance','resonance_positive')
CONTROLS=('sextic','rows','resume')
STEP=300


def require(b,msg):
    if not b: raise ValueError(msg)


def localizing(m):
    """Return invariant quadratic inequalities implied by positivity on circles."""
    out=[]
    for s,freq in [(F(0),[4,6,8]),(F(1,9),[4,5,7]),(F(1,2),[1,2,3])]:
        def amplitudes(k):
            D={}
            for i,(l,j) in enumerate(m.vars):
                if j!=k:continue
                D[i]=sum(a*s**(h//2) for h,a in enumerate(harmonic(l,k)) if a)
            return D
        z=amplitudes(0)
        for k in freq:
            a=amplitudes(k)
            r=Counter()
            for i,u in z.items():
                for j,v in z.items(): r[tuple(sorted((i,j)))]+=u*v
            f=(1-s)**k*s**(k%2)
            for i,u in a.items():
                for j,v in a.items():
                    r[tuple(sorted((i,m.j[j])))]-=f*u*v
            out.append(((s,k),{p:x for p,x in r.items() if x}))
    return out


class Scheme:
    def __init__(self,K,positive):
        self.K=K
        self.positive=positive
        self.cs=[]
        self.kt=[]
        self.maps=[]
        self.op=None
        self.bnd=K.bound
        if not positive:return
        K.beat()
        m=K.m
        assert K.d==6
        base=[]
        block=[]
        low=[]
        for s,L in sorted(m.monomials(2).items()):
            if s<0:continue
            z=[I for I in L if m.grade(I)]
            if not z:continue
            block.append((len(base),len(z)))
            for I in z:
                a=m.conj(I)
                for J in z:
                    H=m.orbit(tuple(sorted(a+J)))
                    base.append(H)
                    low.append(math.sqrt(multiplicity(I)*multiplicity(J))*(2 if s else 1))
        orbits=sorted(set(base))
        index={I:i for i,I in enumerate(orbits)}
        self.ids=np.array([index[I] for I in base],dtype=np.int32)
        self.w4=np.array(low)
        self.side=len(base)
        r=[];c=[];v=[]
        for l,(tag,g) in enumerate(localizing(m)):
            K.beat()
            self.maps.extend((self.side*l+i,n) for i,n in block)
            for a,I in enumerate(orbits):
                for J,x in g.items():
                    b=K.idx[m.orbit(tuple(sorted(I+J)))]
                    r.append(b);c.append(a+l*len(orbits))
                    v.append(float(x)*math.prod(K.factor[i] for i in J)/K.sqrtcnt[b])
        self.nc=len(localizing(m))
        U=coo_matrix((v,(r,c)),shape=(K.n,self.nc*len(orbits))).tocsr()
        self.op=U
        self.tp=U.T.tocsr()
        # Estimate the norm of the positive-multiplier map by power iteration.
        p=np.random.default_rng(192).normal(size=K.n)
        for k in range(60):
            p=self.synth(self.adj(p))
            nr=np.linalg.norm(p)
            p/=nr
        self.factor=.55*math.sqrt(K.bound/nr)
        self.op=U*self.factor
        self.tp=self.op.T.tocsr()
        self.bnd+=.32*K.bound
        K.log('localizing columns',self.nc*self.side,'factor',self.factor)

    def synth(self,z):
        y=np.concatenate([np.bincount(self.ids,row*self.w4)
                         for row in z.reshape(self.nc,self.side)])
        return self.op@y

    def adj(self,p):
        q=(self.tp@p).reshape(self.nc,-1)
        return (q[:,self.ids]*self.w4).ravel()

    def cone(self,v):
        out=np.empty_like(v)
        for start,n in self.maps:
            sl=slice(start,start+n*n)
            w,P=np.linalg.eigh(v[sl].reshape(n,n))
            out[sl]=((P*np.maximum(w,0.))@P.T).ravel()
        return out

    def initial(self):
        K=self.K
        j=self.nc*self.side if self.positive else 0
        return [np.zeros_like(K.diag),np.zeros(K.B.shape[1]),np.zeros(j)]*2

    def point(self,state):
        H,a,T=state[:3]
        K=self.K
        b=K.null(a)
        q=K.B@b
        if self.positive: q-=self.synth(T)
        G=H+K.adjoint(q-K.forward(H))
        return G,b,T

    def advance(self,state,index):
        K=self.K
        K.beat()
        t=index/(index+3)
        x=[a+t*(a-b) for a,b in zip(state[:3],state[3:])]
        G,lam,Z=self.point(x)
        R,info=K.negative(G-K.diag)
        r=K.forward(R)
        X=x[0]-(R-K.adjoint(r))
        b=lam-K.null(K.T@r)/self.bnd
        if self.positive:
            Z=self.cone(Z+self.adj(r)/self.bnd)
        return [X,b,Z]+state[:3],info

    def report(self,state,step):
        K=self.K
        G,b,T=self.point(state)
        R,(lo,hi,neg)=K.negative(G-K.diag)
        vec=K.forward(G)-K.B@b
        if self.positive:vec+=self.synth(T)
        info=dict(step=step,minimum=float(lo+1),maximum=float(hi+1),below_one=int(neg),
             loss=float(np.linalg.norm(R)),gram=float(np.linalg.norm(G)),
             multipliers=float(np.linalg.norm(b)),localizers=float(np.linalg.norm(T)),
             low=float(np.linalg.norm(K.C@b[K.act])),
             residual=float(np.linalg.norm(vec)))
        require(all(math.isfinite(v) for v in info.values()),'nonfinite state')
        require(info['low']<1.e-6 and info['residual']<1.e-6,'unreliable projection')
        return info


def signature(cfg):
    h=hashlib.sha256(json.dumps(cfg,sort_keys=True,separators=(',',':')).encode())
    for name in ('campaign.py','moments.py','lift.py'):
        h.update(Path(__file__).with_name(name).read_bytes())
    return h.hexdigest()


def seal(path):
    h=hashlib.sha256()
    with path.open('rb') as f:
        for x in iter(lambda:f.read(1<<20),b''): h.update(x)
    return h.hexdigest()


def save(folder,sig,state,summary,history):
    k=summary['step']
    slot=(k//STEP)%2
    name=folder/('lift%d.npz'%slot)
    tmp=name.with_suffix('.pending')
    marker=name.with_suffix('.json')
    with tmp.open('wb') as f:
        np.savez(f,*state,signature=np.array(sig),step=np.array(k,dtype=np.int64))
        f.flush();os.fsync(f.fileno())
    obj=dict(step=k,signature=sig,sha256=seal(tmp),summary=summary,history=history)
    buf=marker.with_suffix('.writing')
    buf.write_text(json.dumps(obj,separators=(',',':'),allow_nan=False),encoding='ascii')
    os.replace(tmp,name)
    os.replace(buf,marker)
    return obj['sha256']


def restore(folder,sig,S):
    markers=[]
    empty=S.initial()
    for slot in (0,1):
        name=folder/('lift%d.npz'%slot)
        marker=name.with_suffix('.json')
        if not marker.exists():continue
        x=json.loads(marker.read_text(encoding='ascii'))
        require(x['signature']==sig,'checkpoint source or config changed')
        markers.append((x['step'],name,x))
    for k,name,x in sorted(markers,reverse=True):
        if not name.is_file() or seal(name)!=x['sha256']: continue
        with np.load(name,allow_pickle=False) as z:
            require(str(z['signature'])==sig and int(z['step'])==k,'state identity')
            state=[z['arr_'+str(i)] for i in range(len(empty))]
            require(all(a.shape==b.shape and a.dtype==b.dtype and np.isfinite(a).all()
                   for a,b in zip(state,empty)),'bad state vectors')
        require(k==x['history'][-1]['step']==x['summary']['step'],'log state discrepancy')
        return k,state,x['history'],x['sha256']
    require(not markers,'no valid checkpoint among committed receipts')
    return 0,empty,[],None


def control(case,cfg,beat,folder):
    beat()
    if case=='rows':
        count=0
        for n in (6,8):
            fm=Fast(n,4,beat)
            M=Model(n)
            for k in (1,2,3,4):
                for m in range(1+min(2*k+1,n*(4-k))):
                    beat()
                    require(fm.rows(k,m)==M.rows(k,m),'angular tables disagree')
                    count+=2
        rr=Fast(8,6,beat,resonance=True)
        require(all(not r for s in range(5) for r in rr.rows(1,s)),'resonance elimination')
        return dict(passed=True,agreements=count)
    sig=signature(cfg)
    if case=='sextic':
        K=Lift(Fast(6,4,beat),4,beat=beat,verbose=False)
        S=Scheme(K,False)
        x=S.initial()
        for i in range(600):x,_=S.advance(x,i)
        check=S.report(x,600)
        require(check['minimum']>.25,'sextic positive control')
        return dict(passed=True,check=check)
    require(case=='resume','unknown control')
    K=Lift(Fast(6,6,beat),6,beat=beat,verbose=False)
    S=Scheme(K,True)
    x=S.initial()
    for i in range(3):x,_=S.advance(x,i)
    info=S.report(x,3)
    save(folder,sig,x,info,[info])
    k,y,history,_=restore(folder,sig,S)
    require(k==3 and history==[info] and all(np.array_equal(a,b) for a,b in zip(x,y)),
        'resume roundtrip')
    u,_=S.advance(x,3)
    v,_=S.advance(y,3)
    require(all(np.allclose(a,b,rtol=1.e-12,atol=1.e-13) for a,b in zip(u,v)),
        'resume replay')
    return dict(passed=True,check=S.report(v,4))


def _run_block(config,heartbeat,run_folder):
    """One stable folder per assignment. Caller owns resource monitoring."""
    heartbeat()
    folder=Path(run_folder)
    case=config['case']
    require(folder.is_dir(),'own assignment directory needed')
    if case in CONTROLS:return control(case,config,heartbeat,folder)
    require(case in CASES,'unexpected variant')
    require(type(config['steps']) is int and 1<=config['steps']<=48000,'bad step budget')
    sig=signature(config)
    m=Fast(8,6,heartbeat,resonance=case.startswith('resonance'))
    K=Lift(m,6,beat=heartbeat,verbose=False)
    S=Scheme(K,case.endswith('positive'))
    k,state,history,digest=restore(folder,sig,S)
    require(k<=config['steps'],'invalid resume step')
    start=k
    while k<config['steps'] and (not history or history[-1]['minimum']<.25):
        state,info=S.advance(state,k)
        k+=1
        if k%STEP==0 or k==config['steps'] or info[0]>-.7:
            heartbeat()
            summary=S.report(state,k)
            history.append(summary)
            digest=save(folder,sig,state,summary,history)
            heartbeat()
    return dict(passed=True,case=case,summary=history[-1],signature=sig,
             start=start,sha256=digest,side=K.total,rows=len(K.keys),
             local=bool(S.positive),strict_candidate=history[-1]['minimum']>=.25)


def run_block(config,heartbeat,run_folder):
    try:
        return _run_block(config,heartbeat,run_folder)
    finally:
        for f in (Fast.rows,Fast.monomials,Model.rows,Model.monomials,fastcoeff,amp):
            f.cache_clear()
