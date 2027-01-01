"""Independent finite reconstruction of the first Office Gram witness.

No transform, observables, interval LDL or discovery solver imported.
Small exact Taylor series come from the slower reference program.
"""
from fractions import Fraction as F
from functools import cache
from itertools import product
from collections import Counter
from pathlib import Path
import json,hashlib,sys
from formal import solve

HERE=Path(__file__).resolve().parent
OPS=HERE.parent.parent/'20270101_office/inverse'
PILOT=OPS/'results/local_smoke/20270101T153825266086Z/science/0007'
def digest(d):return hashlib.sha256((json.dumps(d,separators=(',',':'),sort_keys=True)+'\n').encode()).hexdigest()

def partitions(M,upper=None):
    if M==0:
        yield ()
        return
    for x in range(min(M,upper or M),2,-1):
        for p in partitions(M-x,x):yield p+(x,)

@cache
def z(p,q):
    I=p+tuple(-x for x in q)
    modes=sorted(set(I))
    n=len(I)
    a=tuple(I.count(x) for x in modes)
    v=solve([(abs(x),x) for x in modes],a,n)[1][a]
    return tuple((-1)**(n+1)*x for x in v)

def row(p,q,i,c):
    v=z(p,q)
    w=v[i] if len(v)>i else F(0)
    if c is not None and len(p)+len(q)==1 and i==1:
        m=sum(p+q)
        # Directly from the beta variance and the angular equation.
        A=(1-2*c)*(2*m+3)/(2*m+1)-1
        var=F(4*(m+1),(2*m+3)**2*(2*m+5))
        w+=A/((2*m+3)*var)
    return w

def positive(w):
    c=F(w['c']) if w['c'] is not None else None
    n=w['layers']
    W=[(tuple(leaf),i,int(t,16)) for leaf,i,t in w['witness']]
    assert len(W)==len({(s,i) for s,i,t in W})
    for s,i,t in W:
        assert len(s)<=w['degree'] and all(q>=3 for q in s)
        assert i>=(3 if not s else 2 if c is None else 1)
    def entry(p,q):
        v=F(0)
        for word,i,u in W:
            if not word:
                v+=u*row(p,q,i,c)
                continue
            for a,b in [(p,q),(q,p)]:
                rem=list(a)
                for t in word:
                    if t not in rem:break
                    rem.remove(t)
                else:v+=u*row(tuple(rem),b,i,c)
        return v
    dimensions=[]
    for m in range(3,n+1):
        Q=list(partitions(m))
        A=[[entry(a,b) for a in Q] for b in Q]
        assert all(A[i][j]==A[j][i] for i in range(len(A)) for j in range(i))
        dimensions.append(len(A))
        while A:
            pivot=A[0][0]
            assert pivot>0
            A=[[v-r[0]*s/pivot for v,s in zip(r[1:],A[0][1:])] for r in A[1:]]
    print('strict PD via reference series and exact Schur complements',c,n,dimensions,'total',sum(dimensions))

def verify(root):
    data=json.loads((root/'result.json').read_bytes())
    rec=[json.loads(line) for line in (OPS/'live_owners_controls.jsonl').read_text('utf-8-sig').splitlines()]
    rec=next(r for r in rec if r.get('index')==7)
    sealed=json.loads((root/'complete.json').read_bytes())
    assert digest(sealed['body'])==sealed['sha256'] and sealed['body']==rec['result']
    assert hashlib.sha256((root/'result.json').read_bytes()).hexdigest()==rec['result']['files']['result.json']
    local=json.loads((PILOT/'result.json').read_bytes())
    assert hashlib.sha256((PILOT/'rows.gz').read_bytes()).hexdigest()==rec['result']['files']['rows.gz']
    left=local.pop('search')
    right=data.pop('search')
    assert local==data and len(left)==len(right)
    print('same config, sources, coefficient digest and all nonsearch fields')
    for a,b in zip(left,right):
        print('c',a['c'],'different fields',[(k) for k in sorted(set(a)|set(b)) if a.get(k)!=b.get(k)])
        assert (a['c'],a['proved'],a['layers'],a['degree'])==(b['c'],b['proved'],b['layers'],b['degree'])
        if b['proved']:
            for tag,w in [('pilot',a),('Office',b)]:
                print(tag,len(w['witness']),digest(w['witness']))
                positive(w)
    print('PASS',z.cache_info())

if __name__=='__main__':
    assert __debug__
    verify(Path(sys.argv[1]) if len(sys.argv)>1 else OPS/'first_gram_validation')
