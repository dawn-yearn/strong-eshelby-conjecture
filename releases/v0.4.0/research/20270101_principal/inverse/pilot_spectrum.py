"""Local validation of the exact load pencils, including interrupted sweeps."""
from pathlib import Path
from fractions import Fraction as F
from time import monotonic
from math import comb
import tempfile,json,gzip,sys
import psutil
import campaign as k
import observables as o
import transform as t

def read(root):
    with gzip.open(root/'rows.gz','rt',encoding='ascii') as f:
        h=json.loads(next(f))
        assert h['version']==2
        for line in f:
            I,g,channels=json.loads(line)
            yield tuple(I),[(i,int(h,16),dict(D),[int(a,16) for a in P]) for i,h,D,P in channels]

def independent(root,cfg):
    nodes,T=k.spectrum_nodes(cfg,lambda:None)
    cnt=0
    # Two rational points outside the training and internal held-out set.
    for x in (F(-37,3),F(17,4)):
        S,X,C={},{},{}
        for I in nodes:S[I],X[I]=o.law_node(I,S,X,C,dict(type='sample',law='pullback',r=3,c=str(-1/x)),lambda:None)
        for I,rows in read(root):
            V=t.rational(I,S[I])
            for i,h,D,P in rows:
                p=sum(a*x**j for j,a in enumerate(P))
                assert p/(F(h)*o.pole_product(D,x))==(-1)**(len(I)+1)*V[i]
                cnt+=1
    print('outside-grid replays',cnt,flush=True)

def resume():
    class Interrupted(BaseException):pass
    with tempfile.TemporaryDirectory(dir=k.BASE) as z:
        a=Path(z)/'full'
        b=Path(z)/'resume'
        cfg=dict(type='spectrum',graph=dict(type='family',r=3,zonal=2,tilt=2,order=6),indices=[0,1,2,3,4])
        def stop():
            p=b/'grid.pending'
            if p.exists() and json.loads(p.read_bytes())['body']['count']==3:raise Interrupted()
        try:k.run_block(cfg,stop,b)
        except Interrupted:pass
        else:raise ValueError('failed to interrupt')
        with (b/'grid.part').open('ab') as f:f.write(b'uncommitted bytes')
        one=k.run_block(cfg,lambda:None,b)
        assert one==k.run_block(cfg,lambda:None,a)==k.run_block(cfg,lambda:None,b)
        independent(a,cfg)
        observed=dict(read(a))
        print('recovered',one,flush=True)
        assert [r for r in observed[-3,0,3] if r[0]==3]==[(3,165,{3:1},[5064,-184])]
        assert [r for r in observed[-3,0,1] if r[0]==1]==[(1,3003,{3:1},[36168,-2776])]
        print('branch sign changes OK')

def profile(g,tag):
    root=k.BASE/tag
    start=monotonic()
    p=psutil.Process()
    t0=[start,start,0.,0.]
    def beat():
        u=monotonic()
        t0[2]=max(t0[2],u-t0[1])
        t0[1]=u
        if u-t0[0]>.15:
            t0[0]=u
            t0[3]=max(t0[3],p.memory_info().rss/2**20)
    cfg=dict(type='spectrum',graph=g,indices=list(range(7)))
    ans=k.run_block(cfg,beat,root)
    d=json.loads((root/'result.json').read_bytes())
    print(tag,g,'closure',d['closure'],'degree',d['bound'],'order',d['max_order'],
          'seconds',round(monotonic()-start,3),'peak MiB',round(t0[3],3),'gap s',round(t0[2],4),
          'gzip MiB',round((root/'rows.gz').stat().st_size/2**20,4),'stats',d['stats'],flush=True)

if __name__=='__main__':
    pr=psutil.Process()
    pr.cpu_affinity([min(pr.cpu_affinity())])
    if hasattr(psutil,'BELOW_NORMAL_PRIORITY_CLASS'):pr.nice(psutil.BELOW_NORMAL_PRIORITY_CLASS)
    resume()
    for n in map(int,sys.argv[1:]):
        profile(dict(type='stripe',p=n,q=n,lo=3,begin=0,end=len(list(t.parts(n)))),'pilot_mass'+str(n))
    print('PASS')
