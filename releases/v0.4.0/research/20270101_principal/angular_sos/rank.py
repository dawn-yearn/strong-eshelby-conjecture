"""Straight finite prime-field row certificate for even sextic inverse radii."""
from moments import Model
from collections import Counter


def proof(m=Model(6),prime=1009):
    cols=m.invariant(4)
    order={I:i for i,I in enumerate(cols)}
    print("variables",m.n,"columns",len(cols),"by degree in defect",
          sorted(Counter(m.grade(x) for x in cols).items()))
    pivots={}
    counts={}
    rows=list(m.ideal(4))
    for key,r in rows:
        assert all(m.grade(I)>0 for I,c in r.items() if c)
        v={order[I]:c%prime for I,c in r.items() if c%prime}
        while v:
            j=min(v)
            if j not in pivots:
                f=pow(v[j],-1,prime)
                pivots[j]={i:u*f%prime for i,u in v.items()}
                break
            h=v[j]
            for i,b in pivots[j].items():
                q=(v.get(i,0)-h*b)%prime
                if q: v[i]=q
                elif i in v: del v[i]
        counts[key[0]]=len(pivots)
    print("rows",len(rows),"prime",prime,"ranks including moments up to",counts)
    target={i for I,i in order.items() if m.grade(I)>0}
    print("attains upper bound",target==set(pivots))
    assert target==set(pivots)


if __name__=='__main__':
    proof()
