"""Check (2)-(3) of bulk_speed, including indefinite metrics."""
import numpy as np
rng = np.random.default_rng(291241)
s, weight = np.polynomial.legendre.leggauss(224)
errors = []
for k in range(240):
    L, A, b = rng.normal(size=(3, 2))
    xi = rng.uniform(-0.997, 0.997)
    if k % 4 == 0:
        b, xi = -L, 0.
    G = np.eye(3)
    G[:2, 2] = G[2, :2] = -2*L
    G[2, 2] = 3-2*L@L
    W = np.column_stack([A+s[:,None]*b, s])
    C = .5*np.dot(weight, s**2/(1+xi*s))
    D = 1/(1-xi**2)-C
    r = C/D
    avg = .5*np.dot(weight, np.sum((W@G)*W,axis=1)/(1+xi*s))
    end = .5*sum((np.dot(A+t*b,A+t*b)+1)/(1+t*xi) for t in [-1,1])
    pred = D*(np.linalg.norm(b-xi*A+2*r*L)**2+(1-2*r)*(1+2*r*L@L))
    errors.append(abs(end-avg-pred)/(1+abs(end)+abs(avg)))
    assert pred >= -1e-11 and (k%4 or abs(end-avg)<1e-10)
    X=rng.normal(size=(3,3))
    J=X@X.T+.1*np.eye(3)
    H=J[:2,:2]
    ell=np.linalg.solve(H,J[:2,2])
    d=J[-1,-1]-ell@J[:2,2]
    tstar=np.trace(np.linalg.inv(H))+3*(1+ell@ell)/d
    errors.append(abs(np.trace(G@np.linalg.inv(J))-tstar+2*np.linalg.norm(L-ell)**2/d)/(1+tstar))
assert max(errors)<1.e-11
print('PASS: 240 gap and 240 moment tests. Max scaled error %.3g'%max(errors))
