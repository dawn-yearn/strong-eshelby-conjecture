"""Deterministic payload generator, not an Office launcher.

Costs are empirical local single-core seconds for ordering and scope checks.
They are neither mathematical inputs nor an ETA on an individual worker.
"""
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import product
from pathlib import Path
from math import prod, ceil
import json
import hashlib
import transform as t
from campaign import canonical, key

BASE=Path(__file__).resolve().parent
groups=defaultdict(list)
seen=set()
indices=list(range(7))

def add(level,purpose,cfg,cost):
    k=key(cfg)
    if k in seen:raise ValueError(('duplicate',level,purpose,cfg))
    seen.add(k)
    groups[level].append((purpose,cfg,cost))

def family(r,N,law='raw',z=0,t=0,j=0,a=None,c=None):
    f=dict(type='family',r=r,law=law,zonal=z,order=N)
    if j:
        f.update(modes=[r,j],other=N if a is None else a)
        if law=='fixed':f.update(retain=[r,j] if j>=3 else [r])
    if t:f.update(tilt=t)
    if c is not None:f.update(c=c)
    return f

def spec(g,selection=None):
    o=dict(type='spectrum',graph=g,indices=indices)
    if selection:o.update(selector=selection)
    return o

def catalog(N,c=None,lo=3):
    return dict(type='catalog',r=3,mass=N,lo=lo,law='raw' if c is None else 'pullback',
                **({} if c is None else dict(c=c)))

def gram(N,d,c,k):
    # Each Gram job contains distinct multiplier settings on one exact table.
    return dict(type='gram',mass=N,law='raw',r=3,tests=[[j,v,k] for v in c for j in d])

@lru_cache(None)
def parts(n,lo):return tuple(t.parts(n,lo))

@lru_cache(None)
def subparts(a):
    c=Counter(a)
    return frozenset(tuple(x for x,j in zip(c,k) for _ in range(j))
                     for k in product(*(range(v+1) for v in c.values())))

def blocks(p,q,lo,limit):
    """Tile only when needed. A certified closure bound is the product of
    the counts of all distinct subpartitions on the two sides."""
    P=parts(p,lo)
    Q=parts(q,lo)
    def cells(a,b,c,d):
        if p==q and c>=b:return
        if p==q:d=min(d,b)
        u=set().union(*(subparts(x) for x in P[a:b]))
        v=set().union(*(subparts(x) for x in Q[c:d]))
        z=len(u)*len(v)
        identical=p==q and a==c and b==d
        if identical:z=len(u)*(len(u)+1)//2
        if z<=limit:
            g=dict(type='stripe',p=p,q=q,lo=lo,begin=a,end=b,qbegin=c,qend=d)
            yield g,z
            return
        if (len(u)>=len(v) and b>a+1) or d==c+1:
            assert b>a+1
            m=(a+b)//2
            yield from cells(a,m,c,d)
            yield from cells(m,b,c,d)
        else:
            m=(c+d)//2
            yield from cells(a,b,c,m)
            yield from cells(a,b,m,d)
    chart=set()
    for g,z in cells(0,len(P),0,len(Q)):
        for i in range(g['begin'],g['end']):
            for j in range(g['qbegin'],g['qend']):
                if p>q or j<=i:
                    assert (i,j) not in chart
                    chart.add((i,j))
        yield g,z
    assert len(chart)==len(P)*len(Q) if p>q else len(chart)==len(P)*(len(P)+1)//2

def stripe(level,p,q,lo=3,limit=8500,law='spectrum',purpose=None):
    assert p>=q>=lo
    for g,z in blocks(p,q,lo,limit):
        # Calibrated on full squares at 14,16,17. Polynomial order and
        # available opposite signs dominate cost on the sparse tiles.
        w=(p+q)/2
        b=w*3/lo
        unit=.00042*(max(w,10)/17)**1.7*(max(b,9)/17)**2.5
        if law=='spectrum':
            cost=z*unit*(4+27*(b/17)**2.6)
            add(level,purpose or ('balance' if p==q else 'cross'),spec(g),cost)
        else:
            g.update(r=3,law='pullback' if law=='zero' else 'raw')
            if law=='zero':g['c']='0'
            add(level,purpose or 'finite_'+law,g,z*unit)

def fixed_family(level,r,n,law,z=0):
    sec=8*(n/30)**10.35*(r/3)**3.55*(1 if not z else 1.28*(1+z)**1.45)
    add(level,'detune' if law=='branch' else 'harmonics',family(r,n,law,z),sec)

def ray(level,r,s,n,law):
    sec=43*(n/16)**11.7*((s+r)/9)**3.25
    add(level,'phase',family(r,n,law,j=s,c='0' if law=='pullback' else None),sec)

def inclined(level,r,n,j,other,tilt,z,law):
    proj=law=='spectrum'
    g=family(r,n,'raw' if proj else law,z,tilt,j,other,'0' if law=='pullback' else None)
    sec=12*(n/15)**8.7*((r+.22*(j-3))/3)**2.5*((1+other)/3)**1.8*((1+tilt)/3)**1.9*((1+z)/2)**1.5
    if proj:
        # Include all shifts when doing low-order controls.
        g.pop('law')
        add(level,'tilt_pencil',spec(g,'tilt' if n>=13 else None),sec*max(10,(r*n/6)**1.68))
    else:add(level,'tilt_series',g,sec)

def vanishing(level,b,n,regime):
    # Compare exact arithmetic just inside, on and beyond the boundary at
    # which the limiting derivative vanishes. These are new signed multisets.
    a=(b+n-2)//(n-1)
    if regime==0:modes=[[a]*n,[a-1]+[a]*(n-1),[a-1]*n,[a]*(n-1)+[a+1]]
    elif regime==1:modes=[[b]*n,[b]*(n-1)+[b+3],[b]*(n-1)+[2*b]]
    else:modes=[[a-1,a+2]+[a]*(n-2),[a+1,a+2]+[a]*(n-2)]
    parts_q={tuple(sorted((i,b-i))) for i in [3,4,b//4,b//3,b//2] if i>=3}
    for k in [3,4,5]:
        if b>=3*k:
            u=b//k
            parts_q.add((u,)*(k-1)+(b-u*(k-1),))
            if b<=32:parts_q.add((3,)*(k-1)+(b-3*(k-1),))
    rows=[[sorted(P),list(Q)] for P in modes for Q in sorted(parts_q) if min(P)>=3 and sum(P)>b]
    g=dict(type='packet',targets=rows)
    sec=8*(b/16)**2.7*(n/3)**2*(len(rows)/32)
    add(level,'endpoint',spec(g),sec)

# The first four include all kernel types except the direct stripe exporter.
# No order, sign or rank from these science blocks gates the later search.
add(0,'first_pencil',spec(dict(type='stripe',p=12,q=12,lo=3,begin=0,end=9,qbegin=0,qend=9)),1)
add(0,'first_common',family(3,23,'branch',1),2)
add(0,'first_modes',catalog(15,'0'),2)
add(0,'first_gram',gram(11,[2],[None,'1/9'],800),1)
# Coverage of the transition between axial-only and common-material Gram tests.
for n in [12,13,14,15,16]:
    add(1,'multipliers',gram(n,[1,2,3],[None,'1/9','0','1/11'],8000),3.2*1.8**(n-12)*5)
for n in [17,18]:
    for c in [None,'1/9','1/11','0','-1/4']:
        add(2,'multipliers',gram(n,[2,3],[c],16000),85*(1.8**(n-17)))
for n in [15,16,17,18]:
    add(3,'multipliers',gram(n,[4,6],['1/9','0'],22000),55*(1.85**(n-15)))
# Full matrices through mass 21. The pilot had selected isolated masses
# and an older diagnostic implementation, not these pinned certificates.
for n in range(6,22):
    if n==12:continue
    stripe(1 if n<=19 else 2,n,n,limit=14500)
for n in (20,):
    for c in [None,'0','1/9','1/11','-1/4','1/10']:
        add(1,'inertia',catalog(n,c),34)
for b in (12,18,24,30,36,48,60):
    for n in [2,3,4,6]:
        if b<3*(n-1) or (n==2 and b<=12):continue
        for regime in ([0] if n==2 else [0,1]):
            vanishing(1 if b<=18 else 2 if b<=30 else 3,b,n,regime)
for b in [15,21,27,33,39]:
    for n in [3,4,5]:
        vanishing(2 if b<=21 else 3,b,n,2)
for c in [None,'0','1/9','1/11']:
    add(1,'horizontal',catalog(16,c,2),38)
# The nonzero spin equations not captured by zonal matrices.
for q in (8,10,12,14,16):
    for s in (1,2,3,4,6,9):
        stripe(1 if q<=12 else 2,q+s,q,limit=9000)
for n in (10,12,14,16):
    stripe(1 if n<=12 else 2,n,n,2,limit=8000,purpose='horizontal_pencil')
# Deep coefficients beyond the first moment and Hankel obstructions.
for r,n in [(3,44),(4,40),(5,36),(6,34),(7,32),(8,30),(10,28),(12,26)]:
    for law in ['branch','fixed','raw']:
        fixed_family(1 if r in (3,4,5) else 2,r,n,law)
for r,n in [(3,30),(4,28),(5,26),(6,24),(8,22)]:
    for law in ['branch','raw']:fixed_family(2,r,n,law,5)
# Material/crossing controls on a nonzero quadratic and tilted background.
for r,j in [(3,2),(3,4),(4,2),(4,5),(5,2),(5,3),(6,2),(6,7)]:
    for law in ['spectrum','fixed','pullback','raw']:
        n=(12 if r<=4 else 11) if law=='spectrum' else (18 if r<=4 else 16)
        inclined(1 if r==3 else 2,r,n,j,2,2,1,law)
for r,s,n in [(3,4,20),(3,5,19),(3,6,19),(4,5,19),(4,8,18),(3,9,18),
              (5,6,18),(5,10,17),(6,9,17),(7,8,16)]:
    for law in ['raw','fixed','pullback']:
        ray(1 if (r,s)==(3,6) else 2,r,s,n,law)
# Larger weights and nonspherical settings. Later tiers are interruptible.
for n in (22,23,24):
    stripe(3 if n==22 else 4,n,n,limit=8200)
for q in [17,18,19]:
    for s in [1,3,5,8]:
        stripe(3 if q==17 else 4,q+s,q,limit=8000)
for q in [12,14]:
    for s in [2,3,6]:
        stripe(3,q+s,q,lo=2,limit=7500,purpose='horizontal_cross')
for r,j in [(3,2),(3,5),(4,2),(4,3),(5,2),(5,6),(6,2),(6,4)]:
    inclined(3,r,14 if r<=4 else 13,j,2,2,2,'spectrum')
    for law in ['pullback','fixed']:
        inclined(3,r,19 if r<=4 else 17,j,2,3,2,law)
for r,n in [(3,48),(4,43),(5,40),(6,37),(9,32)]:
    fixed_family(3,r,n,'branch')
for r,n in [(3,32),(4,30),(6,26),(9,22)]:
    fixed_family(3,r,n,'branch',7)
# Two fixed maps on complete, far higher mixed weights.
for n in range(21,30):
    for law in ('zero','raw'):
        stripe(3 if n<=25 else 4,n,n,limit=26500,law=law)
# Expansion tiers. Use otherwise spare hours for complete 2+2, 2+3 and
# higher off-diagonal families instead of repeating any lower prefix.
for p,q in [(25,25),(29,21)]:
    stripe(5,p,q,limit=6900)
for p,q in [(18,18)]:
    stripe(5,p,q,lo=2,limit=6500,purpose='horizontal_deep')

def build():
    controls=[dict(key='control_'+name,reserve_seconds=60,config=dict(type='control',name=name))
              for name in ('harmonic','reference','ellipsoid','obstruction')]
    blocks_out=[]
    totals={}
    for level,row in sorted(groups.items()):
        # Shorter high-priority units first. No runtime-dependent selection.
        if level:row=sorted(row,key=lambda s:(s[2],s[0],key(s[1])))
        costs=Counter()
        types=Counter()
        for j,(purpose,cfg,sec) in enumerate(row):
            label='L%d_%04d_%s'%(level,j,purpose)
            blocks_out.append(dict(key=label,config=cfg,reserve_seconds=max(45,min(500,ceil(sec*.52)))))
            types[purpose]+=1
            costs[purpose]+=sec
        totals[level]=dict(count=len(row),local_seconds=round(sum(costs.values())),
                           max_local=round(max(s[2] for s in row)),
                           by_purpose={k:[types[k],round(y)] for k,y in sorted(costs.items())})
    plan=dict(id='el_01n_inverse',seconds=45000,controls=controls,blocks=blocks_out)
    assert len(blocks_out)+4<=10000
    print(len(blocks_out),'ordinary jobs',len(canonical(plan)),'bytes',key(plan))
    print(json.dumps(totals,sort_keys=True))
    return plan,totals

if __name__=='__main__':
    plan,totals=build()
    (BASE/'plan.json').write_bytes(canonical(plan))
    (BASE/'costs.json').write_bytes(canonical(totals))
