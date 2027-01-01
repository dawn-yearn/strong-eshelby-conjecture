"""Exact joint cubic relation on the whole rational chart, over Z."""
from sympy.polys.rings import ring
from sympy.polys.domains import ZZ
from model import chart
from mixed import mixed
R,t,z,a,b,f,l,c=ring("t,z,a,b,f,l,c",ZZ)
p=t*t+z*z-1
X,B=chart(t,z,a,b,f,l,c,p,False)
value=mixed(X[1:6],B)
print("unreduced terms",len(value))
print("reduced",value%p)
assert value%p==0
