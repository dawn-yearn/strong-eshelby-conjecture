# Two fourth-order pairings and the sign in solid angle

Principal, 1 January 2027. Work with a smooth bounded solid K in
dimension \(n\ge3\), with the constant-potential charge
\(\mu=h\,dS,\ h>0\) from [the covariance identity](square.md).
For the boundary arguments assume smoothness of T and L to the
closed solid with \(T=0,\ \partial_\nu T=-2/h\). In the smooth
aligned lifts these follow as in the reciprocal calculation (working reference not included: research/20261230_continuum/LIFTED_T.md).
Use \(u\) for the finite part exterior integral with kernel
\(r^{-n}/\sigma_n\) and \(\sigma_n=|\mathbb S^{n-1}|\). Set
\[
 Z=1/T,\quad L=-2u-\log T,\quad G=-\tfrac12\nabla T,\quad
 D=D_Y=\nu_Y/h_Y,\quad r=|d|,\quad d=Y-X,\quad C=\int dd^T\,d\zeta_X.
\]
Write
\[
 E=T-(G+D)\cdot d,\qquad Q=T-2G\cdot d-DG[d,d].
\]
Recall from the first two pairings (working reference not included: research/20261230_principal/trapezoid.md)
that \(E,Q=O(r^3)\) and
\[
 n\int E\,d/r^2\,d\zeta_X=\tfrac12\nabla L,\qquad
 n\int E/r^2\,d\zeta_X=\tfrac12\Delta L .
\]
All differentiations below are with respect to X in the interior.

## 1. Two squares with the same principal term

Put \(F=\int |D-G|^2 d\zeta_X,\ B=\int E^2/r^2\,d\zeta_X\).
Directly
\[
 \nabla E=D-G-DG\,d,\quad
 d\cdot\nabla E=Q-E,\quad
 \Delta E=\tfrac12 d\cdot\nabla\Delta T .
\]
Apply the arbitrary comparison field form of the covariance
identity and use \( \int(D-G)d\zeta_X=\nabla u-G/T=-\nabla L/2\).
Differentiate B separately, observing
\(\Delta r^{-n-2}=4(n+2)r^{-n-4}\). This gives
\[
\begin{aligned}
 \Delta F&=2n\int|\nabla E|^2/r^2\,d\zeta_X
                     -\tfrac12\nabla\Delta T\cdot\nabla L,\\
 n\Delta B&=2n\int|\nabla E|^2/r^2\,d\zeta_X
             +\tfrac12\nabla\Delta T\cdot\nabla L
             +4n(n+2)\int E Q/r^4\,d\zeta_X .
\end{aligned}                                                     \tag{1}
\]

In fact the difference is local up to a harmonic term. Let
\(A=\int D(D\cdot d)d\zeta_X\), a vector double layer and hence
harmonic. Then
\[
 \begin{split}
 F-nB
 &= -\operatorname{div} A-4G\cdot\nabla u
    -T^2\Delta Z/2+2T G\cdot\nabla Z+2T\Delta u\\
 &= -\operatorname{div} A+\tfrac12\Delta T+2\operatorname{div}(T\nabla u)\\
 &= -\operatorname{div} A-\tfrac12\Delta T-\operatorname{div}(T\nabla L).
 \end{split}                                                       \tag{2}
\]
Indeed the \(D^2\) terms produce the first term on the right,
the \(G^2\) terms cancel by isotropy and
\(n\int (D\cdot d)d/r^2\,d\zeta_X=\nabla u\) by the divergence
theorem. The remaining terms follow by ordinary differentiation of
\(Z=\int d\zeta_X,\ \nabla u=\int D\,d\zeta_X\).

Subtract in (1), apply (2), and write
\(\mathcal H=\partial_{ij}C_{kl} T_{ij}T_{kl}\) with summed
indices. Thus
\[
 \boxed{\tfrac12\Delta^2T+
 \Delta\operatorname{div}(T\nabla L)-\nabla\Delta T\cdot\nabla L
       =4n(n+2)\int E Q/r^4\,d\zeta_X .}                            \tag{3}
\]
Independently, (3) of the reciprocal calculation in these conventions
is \(-\Delta^2T=8n(n+2)\int Q^2/r^4\,d\zeta_X-2\mathcal H\).
It follows that
\[
 \boxed{\mathcal H+\Delta\operatorname{div}(T\nabla L)
              -\nabla\Delta T\cdot\nabla L
      =4n(n+2)\int Q(E+Q)/r^4\,d\zeta_X .}                          \tag{4}
\]
These identities require just one equilibrium layer. For \(n=5\)
under the aligned laws \(\mathcal H=-2c\,D_p^4N_3[D_p^2T,D_p^2T]\).
Its coefficient can have either sign in the physical range.

## 2. Convex sign with an interior loss

Suppose K is convex. Fix Y on the face. Along the inward ray
\(X=Y+tv,\ 0<t<\rho(v,Y)\) let \(f(t)=T(Y+tv)\). Then
\(E=f-t(f'+f'(0))/2,\ Q=f-tf'+t^2f''/2=E-tE'\). In the
integrals of (3) and (4) over K the measure for fixed Y is
\(dS(v)dt/(\sigma_n t^5)\) after removing \(d\mu(Y)\).
The exact one-dimensional relations are
\[
 \begin{aligned}
 \int_0^\rho EQ\,dt/t^5
   &=-\int_0^\rho E^2\,dt/t^5-E(\rho)^2/(2\rho^4),\\
 \int_0^\rho Q(E+Q)\,dt/t^5
   &=\int_0^\rho(E+Q)^2\,dt/t^5+E(\rho)^2/(2\rho^4).
 \end{aligned}                                                      \tag{5}
\]
Both follow from \(E(E+Q)/t^5=-(E^2/(2t^4))'\). All integrals
are ordinary convergent ones by the third-order vanishing.
Equality in either sign forces E to vanish everywhere. For the
second sign use \(2E-tE'=0\) and \(E=O(t^3)\). Then
\(\nabla E=0\) gives affine D and an ellipsoid as in the
covariance note. Thus the integrated left sides of (3) and (4)
are strictly negative and positive respectively for a convex
nonellipsoid. For a nonconvex body there are signed endpoints
from additional intervals and the same conclusion does not follow.

The earlier weight \(dt/t^3\) in the integrated \(EQ/r^2\)
identity produced only endpoint terms. The extra two powers here
retain the interior error. No opposite sign has yet been obtained
from the two laws.
