"""Local independent acceptance of powers, material transforms, spectra and receipts."""
from fractions import Fraction as F
from pathlib import Path
from collections import Counter
from itertools import combinations
import hashlib,math,tempfile,sys,gzip,json,random
import psutil
import campaign as k
import observables as o
import transform as t
import make_plan as b
import pilot_runtime as run
import pilot_spectrum as sp
import pilot_validate as ref

def validate_plan():
    cfg,totals=b.build()
    assert k.canonical(cfg)==(k.BASE/'plan.json').read_bytes()
    assert k.canonical(totals)==(k.BASE/'costs.json').read_bytes()
    print('compiled plan',k.key(cfg),flush=True)
    keys=set()
    for row in cfg['controls']+cfg['blocks']:
        assert row['key'] not in keys
        keys.add(row['key'])
        g=row['config']
        typ=g['type']
        if typ=='control':continue
        if typ=='spectrum':g=g['graph']
        assert g['type'] in ('catalog','gram','stripe','packet','family')
        if g['type']=='stripe':
            assert g['p']>=g['q']>=g['lo']>=2
            assert 0<=g['begin']<g['end']<=len(b.parts(g['p'],g['lo']))
            assert 0<=g['qbegin']<g['qend']<=len(b.parts(g['q'],g['lo']))
            assert g['p']>g['q'] or g['qbegin']<g['end']
        if g['type']=='packet':
            assert g['targets']
            for x,y in g['targets']:
                assert min(x+y)>=3 and x==sorted(x) and y==sorted(y)
        if g['type']=='family':
            modes=g.get('modes',[g['r']])
            assert g['r']>=3 and modes[0]==g['r'] and len(modes)==len(set(modes))
            assert g['order']>=5 and g['zonal']>=0
            if g.get('law')=='fixed':
                assert set(g.get('retain',[g['r']]))=={i for i in modes if i>=3}
            if g.get('law')=='branch':
                assert len(modes)==1 and not g.get('tilt')
        if typ=='gram':
            assert g['law']=='raw' and 0<g['mass']<=18 and g['tests']
    print('unique',len(keys),Counter(g['config']['type'] for g in cfg['blocks']),flush=True)

def exact_congruence():
    def d(p,q):return F(2*p*q,2*(p+q)-1)
    def a(m):return F(2*(m+1),2*m+3)
    def explicit(p,q,c):
        z=2*d(p+1,q+1)-d(p,q)-a(p)-a(q)
        if c is not None:z+=sum(1/(o.slope(m)*(c-o.resonance(m))) for m in (p,q))
        return 4*z
    def mul(a,b):return [sum(a[i]*b[j-i] for i in range(j+1)) for j in range(len(a))]
    pairs=[(p,q) for p in range(3,9) for q in range(3,p+1)]
    H=4
    target=[(-p,)+(0,)*H+(q,) for p,q in pairs]
    nd=t.closure(target)
    check=0
    for c in (None,F(0),F(-1,3),F(1,8),F(1,10),F(-23,633)):
        S,X,C={},{},{}
        cfg=dict(law='raw' if c is None else 'pullback',r=3,c=str(c or 0))
        for I in nd:S[I],X[I]=o.law_node(I,S,X,C,cfg,lambda:None)
        if c is None:raw=S
        for p,q in pairs:
            v=lambda m:[(-1)**j*X[(-m,)+(0,)*j] for j in range(H+1)]
            T=mul(v(p),v(q))
            for i in range(2,q+1):
                def row(A):
                    return [(-1)**(j+1)*t.rational(I,A[I])[i] for j in range(H+1)
                            for I in [(-p,)+(0,)*j+(q,)]]
                assert mul(T,row(raw))==row(S)
                if i==q:assert row(S)[1]==explicit(p,q,c)
                check+=H+1
    print('response congruence incl cubic',check,'verified',flush=True)

def directed_signs():
    rng=random.Random(1729)
    for m in range(1,12):
        for _ in range(15):
            a=[[F(rng.randint(-120,120),rng.randint(1,75)) for _ in range(m)] for _ in range(m)]
            a=[[a[i][j]+a[j][i] for i in range(m)] for j in range(m)]
            sig=o.interval_pivots(a)[0]
            try:refsig=''.join(o.sgn(u) for u in ref.gaussian(a))
            except ZeroDivisionError:continue
            assert all(u=='?' or u==v for u,v in zip(sig,refsig))
    for _ in range(150):
        a=sorted(rng.sample(range(-30,30),8))
        q=[1]
        for root in a:q=[-root*q[0]]+[x-root*y for x,y in zip(q,q[1:])]+[q[-1]]
        for l,r in [(1,None),(-9,-2),(-11,-9),(-13,-11)]:
            assert o.variations_on(q,l,r)==sum(u>l and (r is None or u<r) for u in a)
    print('165 symmetric pivot trials, 600 rational root-count intervals PASS')

def small_execution():
    with tempfile.TemporaryDirectory(dir=k.BASE) as z:
        for i,q in enumerate([
            b.family(4,10,'fixed',1,2,2,2),b.family(4,11,'branch',2),
            b.family(4,8,'pullback',1,2,5,2,'0'),b.family(4,9,'fixed',0,0,5),
            b.catalog(11,'1/11'),b.gram(12,[2,3],[None,'1/9'],450),
            dict(type='stripe',p=13,q=13,lo=3,begin=2,end=7,qbegin=1,qend=4,law='pullback',r=3,c='0'),
            b.spec(dict(type='packet',targets=[[[6,6,6],[3,4,5]],[[7,7],[3,3,3,3]]])),
            b.spec(dict(type='stripe',p=12,q=10,lo=3,begin=1,end=7,qbegin=0,qend=4)),
            b.spec(dict(type='family',r=4,zonal=1,order=6,tilt=2,modes=[4,3],other=2),'tilt')]):
            base=Path(z)/str(i)
            ret=k.run_block(q,lambda:None,base)
            assert k.run_block(q,lambda:None,base)==ret and json.loads(k.canonical(ret))==ret
            assert json.loads((base/'complete.json').read_bytes())['body']==ret
            for file,h in ret['files'].items():
                assert hashlib.sha256((base/file).read_bytes()).hexdigest()==h
            if q['type']=='spectrum':sp.independent(base,q)
            if q['type']=='gram':
                doc=json.loads((base/'result.json').read_bytes())
                assert ret['certified']>=1
                S=t.solve(t.mixed(q['mass']))
                for test in doc['search']:
                    if not test['proved']:continue
                    labels,G=o.gram_basis(S,q['mass'],test['degree'],F(test['c']) if test['c'] else None,lambda:None)
                    w={(tuple(p),i):int(n,16) for p,i,n in test['witness']}
                    for M,H in G.items():
                        A=[[sum(w.get(labels[j],0)*v for j,v in E.items()) for E in line] for line in H]
                        assert min(ref.gaussian(A))>0
            print('accepted sample',i,q['type'],ret['nodes'],ret.get('certified'),flush=True)
        # Adverse control. An extra prescribed amplitude at m=6 is not
        # a solved nonresonant input in a fixed c3 map.
        q=b.family(3,5,'fixed',0,0,6)
        del q['retain']
        try:k.run_block(q,lambda:None,Path(z)/'wrong')
        except ValueError as e:assert 'balance failed' in str(e)
        else:raise ValueError('Failed to catch undeclared extra seed')
        print('rejected undeclared seed')

if __name__=='__main__':
    assert __debug__
    proc=psutil.Process()
    proc.cpu_affinity([min(proc.cpu_affinity())])
    if hasattr(psutil,'BELOW_NORMAL_PRIORITY_CLASS'):proc.nice(psutil.BELOW_NORMAL_PRIORITY_CLASS)
    validate_plan()
    ref.compare()
    directed_signs()
    exact_congruence()
    run.replay()
    sp.resume()
    small_execution()
    print('PASS')
