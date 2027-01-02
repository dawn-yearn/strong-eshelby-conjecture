"""Portable exact replay of selected frozen inverse-response evidence.

The full overnight archive is not distributed. Complete original Gram payloads and
two mixed-sign examples are included; detuning headers are exact excerpts.
"""
import gzip, hashlib, json, sys
from collections import Counter
from fractions import Fraction as F
from math import factorial, prod
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
research=ROOT/'research'
archive=research/'20270101_office/inverse/results/office/el_01n_inverse/collected'
manifest_bytes=(archive/'output/result.json').read_bytes()
assert hashlib.sha256(manifest_bytes).hexdigest()=='1fefa223f3df541b0234c0aeab9531985046e67d121b1ec6a834a0361b5c6dc5'
report=json.loads(manifest_bytes)
assert report['accepted']==1751 and report['planned']==1968
assert report['status']=='budget_complete'
for unit,word in [(75,(-6,)*7+(3,)*3),(146,(-4,)*10+(4,)*3)]:
    rel=f'science/{unit:04d}/rows.gz'
    raw=(archive/rel).read_bytes()
    assert hashlib.sha256(raw).hexdigest()==report['inventory'][rel]
    records=iter(gzip.decompress(raw).splitlines())
    header=json.loads(next(records)); assert header['version']==1
    hits=0
    for row in records:
        I,D,V,X=json.loads(row)
        if tuple(I)!=word: continue
        hits+=1
        coeff=F((-1)**(len(I)+1)*int(V[1],16),int(D,16)*prod(factorial(n) for n in Counter(I).values()))
        assert coeff<0 and all(int(z,16)==0 for z in V[2:])
        m=abs(sum(I))
        assert F(int(X[0],16)*(-1)**(len(I)+1),int(X[1],16))==-coeff*F(2*(m+1)*(2*m+1),(2*m+3)*(2*m+5))
        assert (sum(map(abs,I))-m)//2==len(I)-1
        if unit==75:
            assert coeff==F(-116584138017180101477656368962224288952322359296,36286360634865819151242841505486582085355593028125)
        print('mixed coefficient',unit,word,'spin',m,'value',coeff,'higher indices zero')
    assert hits==1
# Replay the finite frozen c=0 primal in the original exact basis.
p=research/'20270102_weight15'
sys.path.insert(0,str(p))
import exact
basis=exact.basis(15)
coefficients=exact.load(324)[1]; assert coefficients==exact.load(71)[1]
tests=exact.reference(coefficients,basis,F(0))
proposal=json.loads((p/'runs/A15_02/zero.proposal.json').read_bytes())
out=exact.verify(basis,tests,'primal',proposal['certificate'])
assert out['strict_pivots']==74 and out['terms']==142
print('weight 15 c=0:',out)
# Detuning header excerpts: check signs on all available exact sequences.
def positive_hankel(seq):
    n=(len(seq)+1)//2
    A=[[seq[i+j] for j in range(n)] for i in range(n)]
    while A:
        d=A[0][0]
        assert d>0
        A=[[v-r[0]*s/d for v,s in zip(r[1:],A[0][1:])] for r in A[1:]]
headers=json.loads((ROOT/'verification/detuning_headers.json').read_bytes())
assert len(headers)==23
for rec in headers:
    unit=rec['unit']; key=f'science/{unit:04d}/rows.gz'
    assert rec['source_rows_sha256']==report['inventory'][key]
    seq=[F(int(n,16),int(d,16)) for _,h,(n,d) in rec['header']['material'] if not h]
    for shift in (0,1): positive_hankel(seq[shift:])
print('strict ordinary and shifted Hankel pivots on 23 exact header excerpts')
print('PASS: selected archive evidence, not a full archive reconstruction or a global rigidity proof')

