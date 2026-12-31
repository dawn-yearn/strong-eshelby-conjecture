"""Smooth radial examples for joint_trace.md. Empirical layer quadrature only."""
import hashlib
import sys
from pathlib import Path
import numpy as np
from numpy.linalg import norm, svd, qr
from numpy.polynomial.legendre import leggauss

print("python", sys.version.split()[0], "numpy", np.__version__)
print("script-sha256", hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
ell = 1.0


def targets(r, m, phase=0.0):
    j = np.arange(m)
    z = 1 - (2*j+1)/m
    a = np.pi*(3-np.sqrt(5)) * j + phase
    w = np.sqrt(1-z*z) * np.exp(1j*a)
    return r*np.column_stack([w.real, w.imag, z])


def layer(n, m, eps, axes, target):
    # Gauss in height and shifted trapezoidal in longitude.
    z, wt = leggauss(n)
    a = 2*np.pi*(np.arange(2*n)+.223)/(2*n)
    u = np.sqrt(1-z[:, None]**2) * np.exp(1j*a)
    h = np.column_stack([u.real.ravel(), u.imag.ravel(), z.repeat(2*n)])
    u = u.ravel()
    r = 1 + eps*(u**m).real
    df = eps*m*u**(m-1)
    grad = np.column_stack([df.real, -df.imag, np.zeros_like(r)])
    grad -= h*np.sum(h*grad, axis=1)[:, None]
    y = (h*r[:, None])*axes
    normal = (r[:, None]**2*h - r[:, None]*grad)*np.prod(axes)/axes
    normal *= (wt.repeat(2*n)/(4*n))[:, None]
    charges = np.column_stack([normal, (y[:, :, None]*normal[:, None, :]).reshape(-1, 9)])
    return np.vstack([(1/norm(x[:, None, :]-y, axis=2)) @ charges
                      for x in np.array_split(target, 10)])

def measure(values, pt):
    x, y, z = pt.T
    Q = qr(np.array([np.ones(len(pt)), x, y, z, x*y, x*z, y*z,
                     x*x-z*z, y*y-z*z]).T)[0]
    F = values[:, :3]
    Y = values[:, 3:].reshape(-1, 3, 3)
    u = ((pt*F).sum(1)-Y.trace(axis1=1, axis2=2))/2-(pt*pt).sum(1)/6
    scale = np.sqrt(len(pt))
    A = (F-Q[:, :4] @ (Q[:, :4].T @ F))/(scale*ell)
    b = (u-Q @ (Q.T @ u))/(scale*ell**2)
    sym = ((Y+Y.transpose(0, 2, 1))/2).reshape(-1, 9)
    B = (sym-Q @ (Q.T @ sym))/(scale*ell**2)
    _, ss, V = svd(A, full_matrices=False)
    e = V[-1]
    d = ss[-2]**2-ss[-1]**2
    L = svd(B, compute_uv=False)[0]
    def fit(x):
        v = B @ np.outer(x, x).ravel()
        c = np.clip(-(b@v)/(2*(b@b)), -1, .5) if norm(b)>1e-14 else 0.
        return c, norm(v+2*c*b)
    c, r = fit(e)
    lower = np.sqrt(ss[-1]**2 + d*r*r/(d+2*L*L)) if d>0 else ss[-1]
    trial = np.vstack([targets(1, 140, .21), e])
    upper = min(np.hypot(norm(A @ x), fit(x)[1]) for x in trial)
    assert lower <= upper + 2e-16
    return np.array([ss[-1], ss[-2], norm(b), r, lower, upper, c])

print("m eps radius  sigma1 sigma2 norm_b r lower upper clipped_c(e1)  max_layer_change")
for m, eps, axes in [(2, 0., (1.13, 1., .92)), (3, .09, (1., 1., 1.)),
                      (5, .07, (1.13, 1., .92))]:
    for rad, count in [(.43, 137), (.60, 191)]:
        assert min(axes)*(1-abs(eps)) > rad
        obs = targets(rad, count, .159*rad)
        a = layer(42, m, eps, axes, obs)
        b = layer(64, m, eps, axes, obs)
        err = np.max(abs(b-a))
        result = measure(b, obs)
        print(m, eps, rad, *(f"{x:.7g}" for x in result), f"{err:.3g}")
        if eps == 0:
            assert np.max(abs(result[:-1])) < 5e-12
        else:
            assert result[4] > 100*err
print("PASS empirical only")
