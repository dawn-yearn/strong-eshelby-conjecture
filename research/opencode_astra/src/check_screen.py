"""Exact two-force line identities and extremal diagonal trace certificate."""
from pathlib import Path
import sympy as sp

s,A,p,x,y,C,D,z = sp.symbols('s A p x y C D z')
J = sp.Matrix([[0,-1],[1,0]])
t = sp.Matrix([x,y])
n = J*t
u = sp.Matrix([C,D])
g = sp.Matrix([x*(1+2*s-3*s*x*x),y*(1-3*s*x*x)])
R = sp.diag(1-p/s,1)
force = (1-2*s+(1+2*s)*p/s-A)*x
G = R*g+sp.Matrix([force,0])
def prime(F):
    return x*F.diff(y)-y*F.diff(x)


def check(f):
    rem = sp.cancel(f).as_numer_denom()[0]
    for var, mod in [(y,x*x+y*y-1),(C,C*C+D*D-1)]:
        rem = sp.rem(rem,mod,var)
    assert not sp.expand(rem), rem


def disc(q):
    return sp.factor(sp.discriminant(q,z))


def run():
    a = A+3*(1-s-A-3*p)*z+15*p*z*z
    B = a+1-3*s*z
    gap = 1-A+3*p*z
    gamma = C*D*(1-A+3*p*D**2)/(1-s*D**2)
    H = G-gamma*J*g
    check(H.dot(t)-prime(H.dot(n))-a.subs(z,x**2))
    check(G[0]-x*(1-3*s*x*x+gap.subs(z,x*x)))
    check(G[1]-y*(1-3*s*x*x))
    # Independent computation via the Fourier trace, j+j''.
    j = (1-s*x*x)*n.dot(R*n)+y*y*force/x
    check(j+prime(prime(j))-a.subs(z,x*x))
    check((u.dot(t)*H.dot(u)-(u.dot(t))**2*(1-3*s*x*x+
           (C*C-3*s*C*D*x*y)/(1-s*D*D))).subs({A:0,p:0}))
    check((H.dot(t)-(1-3*s*x*x+x*x-2*s*gamma*x*y)).subs({A:0,p:0}))
    out = ['src/check_screen.py; QQ and QQ(sqrt(10)); exact polynomial remainders',
           'PASS divergence, Fourier trace, both angular fits, rank-one splitting']
    s0 = sp.Rational(16,25)
    B0 = B.subs({A:0,p:0,s:s0})
    F = 4*(1-s0)*B0*(1+B0)-9*s0**2*z*(1-z)
    assert disc(F)<0 and F.subs(z,0)>0 and B0.subs(z,1)>0
    out += ['general determinant x4: '+str(sp.expand(F)), 'discriminant: '+str(disc(F))]
    S = (10-sp.sqrt(10))/9
    U = sp.simplify(1-2/(3*S))
    V = sp.simplify(2/(3*S)-U)
    pp = sp.simplify(S/(10*(V-U)))
    AA = sp.simplify(15*pp*U**2)
    lam = sp.simplify((3*V-1)/(1-3*U))
    assert 0<U<sp.Rational(1,3)<V<1 and 0<AA<1 and pp>0 and lam>0
    for f,r in [(a,U),(B,V)]:
        assert sp.simplify(f.subs({s:S,p:pp,A:AA})-15*pp*(z-r)**2)==0
    assert sp.simplify(lam*a.subs(z,U)+B.subs(z,V)-3*(lam*U+2*V)*(S-s))==0
    out += [f'S={S}',f'U={U}; V={V}',f'p={pp}; A={AA}; lambda={lam}',
            'PASS both double roots and the dual identity for symbolic s,A,p']
    text = '\n'.join(out)+'\n'
    print(text)
    (Path(__file__).resolve().parents[1]/'results'/'screen.txt').write_text(text,encoding='utf8')


if __name__=='__main__':
    run()
