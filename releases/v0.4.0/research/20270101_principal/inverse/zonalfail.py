"""The four-input obstruction using the direct rational recursion."""
from formal import solve
from fractions import Fraction as F

def entry(p,q):
    terms=p+tuple(-x for x in q)
    labels=sorted(set(terms))
    nodes=[(abs(x),x) for x in labels]
    alpha=tuple(terms.count(x) for x in labels)
    v=solve(nodes,alpha,len(terms))[1][alpha]
    return [x*(-1)**(len(terms)+1) for x in v]

P=[(3,8),(4,7),(5,6)]
x=[3,-8,5]
block=[[entry(p,q) for q in P] for p in P]
s=[sum(x[i]*x[j]*block[i][j][k] for i in range(3) for j in range(3))
   for k in range(12)]
print('weights 3..11',*[str(r) for r in s[3:]])
assert not any(s[10:])
for j in reversed(range(3,10)):
    col=entry((j,),(j,))
    assert col[-1]==2
    alpha=-s[j]/2
    print('singleton',j,'coefficient',alpha)
    assert alpha>0
    for i,y in enumerate(col):s[i]+=alpha*y
assert not any(s[3:])
for a,b in [(3,3),(3,4),(3,6),(3,8),(4,7)]:
    c=a+b
    def d(i):return F(2*i*c,2*(c+i)-1)
    assert entry((a,b),(c,))[c-1]==F(4,1+int(a==b))*(2*d(c)-d(a)-d(b))
print('PASS')
