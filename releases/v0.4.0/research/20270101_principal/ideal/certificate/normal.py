"""Principal independent small-rank and sensitivity check, using only local receipts."""
from ingest import receipts, K, here
from collections import defaultdict
from functools import cache
import numpy as np
import json

def reduce(G,p):
    A=np.array(G,dtype=np.int64).reshape((-1,12))%p
    r=0
    for j in range(12):
        nz=np.flatnonzero(A[r:,j])
        if not len(nz):continue
        k=r+nz[0];A[[r,k]]=A[[k,r]]
        a=A[r]*pow(int(A[r,j]),-1,p)%p
        A=(A-A[:,j:j+1]*a)%p
        A[r]=a;r+=1
    return A[:r].tolist()

def load(p,c):
    return None if c is None else c[0]*pow(c[1],-1,p)%p

@cache
def checkrows(p,c,ax):
    rows=[]
    for label,pt in K.probes(p,load(p,c)):
        _,tang=K.tangent(pt,p,c is None,ax)
        tests=[(0,np.array(tang,dtype=np.int64))]
        if label=='face':
            for j in [1,2,3]:
                u=np.ones(9,dtype=np.int64)
                W=K.symbol(u*pt[0],u*pt[1],u,np.arange(len(u),dtype=np.int64),u*pt[6],p,j)
                tests.append((j,W))
            tests.append((4,np.eye(12,dtype=np.int64)))
        rows.append((label,pt,tests))
    return rows

def clean(name,probe,k,lev,p,c,ax):
    label,pt,tests=probe
    if not k:return []
    assert name['probe']==label and name['p']==pt
    assert name['dimension']==len(reduce(tests[0][1],p))
    rows=name['both_spins']
    assert len(rows)<=2*k and len(rows)==len(reduce(rows,p))
    G=np.array(rows,dtype=np.int64).reshape(-1,12)
    if ax:assert not G[:,[5,11]].any()
    for j,W in tests:
        if j<=lev:assert not ((G@W.T)%p).any(), (label,lev,j,p,c,ax,pt,G)
    return rows

def process(records):
    groups=defaultdict(dict)
    seen=set();results={};raw={}
    for cfg,D in records:
        if cfg['task']!='normal':continue
        ax=cfg['mode']=='axial';p=cfg['prime']
        c=cfg['c'];c=tuple(c) if c else None
        mode=cfg['mode']+('' if c is None else '%d/%d'%c)
        key=(mode,cfg['degree'],cfg['limit'] or 0,cfg['spin'])
        assert (key,p) not in seen
        seen.add((key,p))
        probes=checkrows(p,c,ax)
        seq=[(0,D['kernel'],D['gradients'])]
        orders=[1,2,3,4] if load(p,c)==0 and not ax else [1,2,4]
        assert [r['order'] for r in D['levels']]==orders[:len(D['levels'])]
        for r in D['levels']:seq.append((r['order'],r['survived'],r['gradients']))
        assert len(seq)==1+len(orders) or seq[-1][1]==0
        seq.extend((j,0,[]) for j in orders[len(seq)-1:])
        report=[D['columns']]
        prev=None
        for lev,k,grad in seq:
            assert len(grad)==len(probes)*(k>0)
            span=[clean(grad[i] if k else {},probe,k,lev,p,c,ax) for i,probe in enumerate(probes)]
            if prev is not None:
                for U,V in zip(prev,span):
                    assert len(reduce(U+V,p))==len(U)
            prev=span
            report.append([lev,k,[len(rows) for rows in span]])
            group=key[:3]+(p,lev)
            if group not in groups:groups[group]=[[] for _ in probes]
            for i,rows in enumerate(span):groups[group][i]+=rows
        results[key,p]=report
    different=[]
    for key,p in sorted(seen):
        if p==1009 and (key,2017) in seen and results[key,p]!=results[key,2017]:
            different.append((key,results[key,p],results[key,2017]))
    print('individual',len(seen),'paired',sum(p==1009 and (key,2017) in seen for key,p in seen),'different',len(different))
    for row in different[:12]:print('difference',row)
    print('Combined both-spin ranks by stage. For fixed c, order M2 M3 Face Tilt Axis Equator.')
    print('For free, append M2 M3 Face Tilt at plus and minus one quarter.')
    print('After the colon, raw and successive sums of nullities across dispatched spins (no negative copies).')
    stack={}
    for key,p in sorted(seen):
        grp=key[:3]+(p,)
        stack.setdefault(grp,[]).append(results[key,p])
    combined={}
    for grp,rows in sorted(stack.items()):
        p=grp[-1]
        counts=[sum(x[1] for x in col) for col in zip(*(row[1:] for row in rows))]
        spans=[[len(reduce(r,p)) for r in groups[grp+(j,)]] for j,k,g in rows[0][1:]]
        combined[grp]=[counts,spans]
        if p==2017 and combined.get(grp[:-1]+(1009,))==[counts,spans]:continue
        print(*grp,' '.join(''.join(map(str,row)) for row in spans),':',' '.join(map(str,counts)))
    doc={'by_spin':[[k,p,r] for (k,p),r in sorted(results.items())],'paired_mismatches':different,
          'totals':[[k,r] for k,r in sorted(combined.items())]}
    (here/'normal.json').write_text(json.dumps(doc,separators=(',',':'))+'\n',encoding='ascii')

if __name__=='__main__':process(receipts(False))
