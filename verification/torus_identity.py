"""Exact algebra check of the physical equations for Y and F.

Run with SymPy. At t>0, the jets W_{i,0} and W_{i,1} are unrestricted.
All derivatives with a larger t index are eliminated using Delta_3 W=1.
"""
import sympy as s
X,t=s.symbols("X t")
def w(i,j):
    return s.Symbol(f"w{i}{j}")
def derivative(expr,axis):
    pieces=[s.diff(expr,axis)]
    for v in expr.free_symbols:
        if v.name.startswith('w'):
            i,j=map(int,v.name[1:])
            pieces.append(s.diff(expr,v)*w(i+(axis==X),j+(axis==t)))
    return sum(pieces)
def dx(expr):return derivative(expr,X)
def dt(expr):return derivative(expr,t)
def check(label,expr):
    num=s.fraction(s.together(expr))[0]
    for j in (5,4,3,2):
        subs={w(i,j):((i==0)*(j==2)-2*X*w(i+2,j-2)
                       -(2*i+2)*w(i+1,j-2)-(2*j-3)*w(i,j-1))/(2*t)
              for i in range(6-j)}
        num=s.fraction(s.together(num.xreplace(subs)))[0]
    ok=s.expand(num)==0
    print(label,ok,flush=True)
    assert ok
k=w(0,2)
p=-w(1,1)/k
def D(expr):return dx(expr)+p*dt(expr)
g=2*k*(t+X*p*p)
Z=X**2*(w(2,0)-k*p*p)
Y=D(Z)
F=-Z/X**2
Q=-X*D(p)
e=X*dt(p)
B=1-6*p+12*Q+6*p*e
C=2*dt(p)+6*X*(dx(dt(p))+p*dt(dt(p))+dt(p)**2)
def principal(expr):
    return 2*X*dx(dx(expr))+2*t*dt(dt(expr))
check("g_X",D(g)+2*Y/X)
check("Q",Q-dt(Z)/(k*X))
check("B",B-7+12*t*(1+p-2*Q)*k/g-12*p*Y/g)
check("Z",principal(Z)+(-2+4*e)*dx(Z)+(1-4*p-4*X*dx(p))*dt(Z))
check("F",principal(F)+(6+4*e)*dx(F)+(1-4*p-4*X*dx(p))*dt(F)+8*dt(p)*F)
check("Y",principal(Y)+6*e*dx(Y)+B*dt(Y)+C*Y-4*Q**2*k)

