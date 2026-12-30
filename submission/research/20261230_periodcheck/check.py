"""Independent local tests for the polynomial pressure proof. No PDE claim."""
from fractions import Fraction as Fr
from math import gcd
import sympy as sp

t, s, h, w = sp.symbols("t s h w")
X, Y, eps = 2, 3, sp.Rational(1, 10**8)
rho = s*h
L1, L2 = (w+1)/2, (w-1)/(2*sp.I)
num = (w+1-(X+Y)*h)**2


def order(p):
    terms = sp.Poly(sp.expand(p), t).terms()
    assert terms[-1][1] != 0
    return int(terms[-1][0][0])


def half_branch():
    # P + uv = 1 + eps*(p1**2 - 2*p2)**2. Take the matching root cluster.
    C = 2*(1+sp.I)
    W = rho**2 + eps*(L1**2-2*rho*L2)**2 / rho**2
    vals = {s:t**2, h:t**198, w:-1+C*t**100+t**199}
    ord_t = lambda p: order(sp.expand(p.subs(vals)))
    Q = W - h*(X+Y*w-X*Y*h)
    R = W-w
    corrected = num-C**2*rho*(1-Y*h)
    orders = tuple(ord_t(p) for p in (R,W,Q,num,corrected))
    assert orders == (0,198,198,200,298), orders
    # Restore the free factors h = t**198 H**2 and perturbation t**199 Z.
    # The relative wedge is 2*t**199 dZ ^ dH / H.
    before, after = [199 + ord_t(p) - Fr(5,2)*ord_t(Q)
                     for p in (num,corrected)]
    assert (before,after) == (-96,2)
    print(f"d=4  ord(R,W,Q,N,N_corr)={orders}  log order {before} -> {after}")


def second_root(d,m,e,b,l):
    # P + uv = 1 + eps*p1**(d-m)*p2**m. At w=1, w_c=1.
    K = sp.Rational(d-1,m)
    vals = {s:t**e, h:t**b, w:1+t**l}
    evaluate = lambda p: sp.expand(p.subs(vals))
    V = lambda p: h*sp.diff(p,h)+K*(w-1)*sp.diff(p,w)
    W = rho**2 + eps*rho**(2-d)*L1**(d-m)*L2**m
    Q = W - h*(X+Y*w-X*Y*h)
    R = W-w
    r, q, n, vr, vn, dq = map(evaluate,(R,Q,num,V(R),V(num),V(Q)-Q))
    # Twice the numerator after putting the three Lie terms over R*N*Q.
    lie = sp.expand(vr*n*q+2*r*vn*q-5*r*n*dq)
    orders = tuple(order(p) for p in (r,evaluate(W),q,n,lie))
    # Restore h=t**b H, w=1+t**l Z. Wedge order exactly l.
    before = l + Fr(order(r),2)+order(n)-Fr(5,2)*order(q)
    after = before + order(lie)-order(r)-order(n)-order(q)
    assert (before,after) == {5:(-97,103),8:(-15,87)}[d]
    print(f"d={d}  ord(R,W,Q,N,Lie numerator)={orders}  log order {before} -> {after}")


def finite_cases():
    pairs, exceptional = [], set()
    for d in range(4,301):
        hi = (2*(d-1))//3+1
        pairs += [(d,m) for m in range(1,d-hi+1) if 5*m > 2*(d-1)]
        assert 5*((d-hi)//2) < 2*(d-1)
        for q in range(3,d+1):
            # Worst r=floor(d/q). At tau=1, the bound decreases in p.
            r = d//q
            for p in (range(1,q) if d<=5 else [q-1]):
                if gcd(p,q)>1:
                    continue
                a = Fr(p,q)
                margin = 3*a+(d-1-d*a)/r-Fr(5,2)
                if margin < 0:
                    exceptional.add((d,a))
        assert -1+Fr(d-2,2*((d-2)//2)) >= 0
    assert pairs == [(5,2),(8,3)]
    assert exceptional == {(4,Fr(2,3)),(4,Fr(3,4)),(5,Fr(4,5))}
    print("d=4..300, second directions",pairs,"and exceptional exponents",sorted(exceptional))


if __name__ == "__main__":
    print("sympy",sp.__version__)
    half_branch()
    second_root(5,2,2,200,403)
    second_root(8,3,1,102,240)
    finite_cases()
