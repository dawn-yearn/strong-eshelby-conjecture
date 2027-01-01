"""Recover small integral combinations of the four degree-ten axial rows."""
from decic import *
import sympy as S, math
from recover import crt
def reduced(ps,rows,n=9):
 A=np.array([row[2] for row in rows],dtype='int64')
 rng=np.random.default_rng(2384)
 sample=list(rng.choice(np.flatnonzero(A[0].any(axis=0)),n,replace=False))
 m=math.prod(ps)
 R=S.Matrix(4,n,lambda i,j:crt(A[:,int(i),sample[int(j)]],ps)[0])
 Z=S.eye(4).row_join(R).col_join(S.zeros(n,4).row_join(m*S.eye(n)))
 import sympy.polys.matrices.lll as L
 old=L.mfloor
 try:
  L.mfloor=lambda x:x.numerator//x.denominator
  W=Z.lll()
 finally:L.mfloor=old
 print('widths',[max(abs(int(x)).bit_length() for x in row) for row in W.tolist()])
 P=W[:4,:4]
 print('det bits',int(P.det()).bit_length())
 return P
def recover(ps):
 rows=[store(p)[0] for p in ps]
 pv=rows[0][1]
 assert all(eps==-1 and pv==piv for eps,piv,_ in rows)
 assert len(set(ps))==len(ps) and all(K.prime(p) for p in ps)
 P=reduced(ps,rows,6)
 assert P.det()
 M=math.prod(ps)
 pieces=[np.array([[(int(x)%p) for x in row] for row in P.tolist()],dtype='int64')@np.array(A,dtype='int64')%p for p,(_,_,A) in zip(ps,rows)]
 def centered(X):
  v,m=crt(X,ps)
  assert m==M
  return v-int(v>m//2)*m
 A=[[centered(X) for X in row.T] for row in np.array(pieces).transpose(1,0,2)]
 assert S.Matrix([[v[j] for j in pv] for v in A])==P
 from recover import reconstruct
 D=[math.lcm(*(reconstruct(x%M,M).denominator for x in v)) for v in A]
 print('denominators',D)
 A=[[(x*d+M//2)%M-M//2 for x in v] for v,d in zip(A,D,strict=True)]
 assert S.Matrix([[v[j] for j in pv] for v in A])==S.diag(*D)*P
 sizes=[max(abs(x).bit_length() for x in v) for v in A]
 print('row height bits',sizes,'CRT modulus bits',M.bit_length())
 assert max(sizes)*2<M.bit_length()
 return A
primes=[60013,60017,60029,60037,60041,60077,60083,60089,60091,60101,60103,60107,60127,60133,60139,60149,60161,60167,60169,60209,60217,60223,60251]
if __name__=='__main__':
 A=recover(primes)
 for p in [60257,60259,60271,60289,60293,60317,60331,60337,60343,60353,60373,60383]:
  if not (here/f'decic_{p}.json').exists():continue
  eps,pvt,G=store(p)[0]
  assert eps==-1
  for v in A:
   assert all((y-sum(v[j]*x for j,x in zip(pvt,col,strict=True)))%p==0 for y,col in zip(v,zip(*G),strict=True))
  print('holdout succeeds',p)
 doc=encode(10,0,'axial',J,A)
 dest=here/'axial10s0.json'
 if dest.exists():assert json.loads(dest.read_bytes())==doc
 else:dest.write_text(json.dumps(doc,separators=(',',':'))+'\n',encoding='ascii')
