"""Deterministic integer proof driver for homogeneous model relations."""
import json,sys,math,subprocess,time
from pathlib import Path
from functools import cache
from collections import defaultdict
from chart import slots
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parents[0]))
import kernel as K
from sympy.polys.rings import ring
from sympy.polys.domains import ZZ

@cache
def prepared(mode):
    U=slots(mode)
    assert len(U)==12
    for i,W in enumerate(U):
        assert all(r<=7 and j+k<=1+u and u+v<=int(i>=5)
                for r,j,k,u,v in W)
        assert all(x>=0 for w in W for x in w)
    return [dict(y) for y in U]

def encode(mode,terms,unbounded=False):
    U=prepared(mode)
    d=len(next(iter(terms)))
    assert all(tuple(sorted(I))==I and len(I)==d and type(w) is int and w!=0 and
               all(0<=i<=11 and (mode!='axial' or i not in (5,11)) for i in I)
               for I,w in terms.items())
    lim=max(sum(i>=5 for i in I) for I in terms)
    assert lim>=1
    widths=(7*d+1,d+lim+1,d+lim+1,lim+1,lim+1 if mode=='free' else 1)
    def index(coord):
        k=0
        for j,n in reversed(list(zip(coord,widths,strict=True))):
            assert 0<=j<n
            k=n*k+j
        return k
    norm=[int(sum(abs(x) for x in W.values())) for W in U]
    bound=sum(abs(w)*math.prod(norm[i] for i in I) for I,w in terms.items())
    assert 0<bound and (unbounded or bound<2**128)
    lines=[f'{d} {len(terms)} {math.prod(widths)}']
    for W in U:
        lines.append(str(len(W)))
        lines.extend(f'{index(k)} {v}' for k,v in W.items())
    # Each monomial receives a deterministic ordering. Put expensive slots
    # earlier in the trie so more multiplications by them are shared.
    order=sorted(range(12),key=lambda i:-len(U[i]))
    for I,w in sorted(terms.items()):
        lines.append(str(w)+' '+' '.join(map(str,sorted(I,key=order.index))))
    lines.append('END')
    return ('\n'.join(lines)+'\n').encode('ascii'),bound

def verify(mode,terms,expect=True,unbounded=False):
    data,bound=encode(mode,terms,unbounded)
    start=time.monotonic()
    exe=('reduce_mpz' if unbounded else 'reduce')+('.exe' if sys.platform=='win32' else '')
    out=subprocess.run([here/exe],input=data,stdout=subprocess.PIPE,timeout=270)
    result=out.stdout.decode('ascii').strip()
    print('terms',len(terms),'bound_bits',bound.bit_length(),result,'seconds',round(time.monotonic()-start,2),flush=True)
    assert out.returncode==(0 if expect else 3)
    assert (' nonzero=0' in result)==expect

def controls():
    # Known cubic multiplied by a dense independent spin-zero quintic.
    R,*v=ring(','.join('x'+str(i) for i in range(12)),ZZ)
    M=K.mixed(v[:5],v[5:])
    G=defaultdict(int)
    for k,I in enumerate(K.indices(5,0)):
        for w,h in M.items():
            J=tuple(sorted((*I,*(j for j,n in enumerate(w) for _ in range(n)))))
            G[J]+=int(h)*(k+1)
    D={I:w for I,w in G.items() if w}
    verify('free',D)
    q=next(iter(D))
    D[q]+=3*2**64
    verify('free',D,False)
    # Exact perturbation is invisible both in the low word and in characteristic three.
    for mode in ('free','axial'):
        verify(mode,{(2,2,8):1},False)

def replay(path,unbounded=False):
    doc=json.loads(path.read_bytes())
    for j,row in enumerate(doc['forms']):
        terms={tuple(I):w for I,w in row}
        assert len(terms)==len(row)
        assert all(len(I)==doc['degree'] and sum(K.SPIN[i] for i in I)==doc['spin'] for I in terms)
        print(path.name,j,doc['mode'],flush=True)
        verify(doc['mode'],terms,unbounded=unbounded)

if __name__=='__main__':
    if len(sys.argv)==1:controls()
    else:
        for path in sys.argv[1:]:replay(Path(path))
