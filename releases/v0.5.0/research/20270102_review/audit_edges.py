"""Read-only audit of accepted archive rows. No jet computation or parameter scan."""
import json, gzip, hashlib
from collections import Counter
from fractions import Fraction as F
from math import factorial,prod
from pathlib import Path

here=Path(__file__).resolve().parent
R=here.parent/'20270101_office/inverse/results/office/el_01n_inverse/collected'
report=json.loads((R/'output/result.json').read_bytes())
def data(path):
    b=(R/path).read_bytes()
    assert hashlib.sha256(b).hexdigest()==report['inventory'][path]
    return b

jobs=json.loads(data('manifests/plan.json'))[:report['accepted']]
stats=Counter()
neg={}
counter=Counter()
examples={(-7,-3,-3,-3,2,2,2),(-6,)*7+(3,)*3,(-4,)*10+(4,)*3}
for j,g in enumerate(jobs):
    path=f'science/{j:04d}/'
    r=json.loads(data(path+'result.json'))
    cfg=r['config']
    assert hashlib.sha256((json.dumps(cfg,sort_keys=True,separators=(',',':'))+'\n').encode()).hexdigest()==g['config_sha256']
    t=cfg['type']
    if t=='spectrum' and cfg['graph']['type'] in ('stripe','packet'):
        for k in ('edge_newton_ok','interior_newton_ok','edge_newton_failure','interior_newton_failure','axial','negative_none','-9_none'):
            stats[k]+=r['stats'].get(k,0)
    if cfg.get('law')!='pullback' or cfg.get('c')!='0':continue
    for k,n in r['kind'].items():
        if 'edge' in k or 'interior' in k:counter[k]+=n
    if not r['kind'].get('two_sided_edge-',0):continue
    total=0
    with gzip.open(R/(path+'rows.gz'),'rt',encoding='ascii') as f:
        next(f)
        for l in f:
            I,D,V,X=json.loads(l)
            I=tuple(I)
            if min(map(abs,I))<2 or len(V)<2:continue
            a=int(V[1],16)*(-1)**(len(I)+1)
            if a>=0:continue
            val=F(a,int(D,16)*prod(factorial(k) for k in Counter(I).values()))
            s=abs(sum(I))
            assert s>=3 and F(int(X[0],16)*(-1)**(len(I)+1),int(X[1],16))==-val*F(2*(s+1)*(2*s+1),(2*s+3)*(2*s+5))
            H=(sum(map(abs,I))-s)//2
            assert H>=len(I)-1
            assert neg.setdefault(I,val)==val
            total+=1
            if I in examples:
                assert H==len(I)-1 and all(int(x,16)==0 for x in V[2:])
                print('top',j,I,'spin',s,'coefficient',str(val))
    assert total==r['kind']['two_sided_edge-']
print('counts including repeated coverage',counter,stats)
for lo in (2,3):
    w=[I for I in neg if min(map(abs,I))>=lo]
    print('min abs >=',lo,'distinct negatives',len(w),'orders',sorted(Counter(map(len,w)).items()))
    print('shortest',min(w,key=lambda I:(len(I),abs(sum(I)),I)))
    print('at maximal index',sum((sum(map(abs,I))-abs(sum(I)))//2==len(I)-1 for I in w))
    print('single pair',sorted({(abs(I[0]),len(I)) for I in w if len(set(map(abs,I)))==1}))
print('PASS')
