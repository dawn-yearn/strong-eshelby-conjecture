# Which normal derivatives can detect a departure from the ellipsoid model?

1 January 2027. All assertions concern local smooth Cauchy data and
explicit polynomials. No regularity of a general loading instance is
assumed here. Let \(X,B\) be the [determining cubic pair](../cubic/pair.md)
with spin coordinates used in [the joint relation](../cubic/mixed.md).
Write \(Z=(X,B)\) in the 12-dimensional real space of two trace-free
tensors. Let \(\mathcal M_c(n,S,\ell)\) be the six-parameter model
from that note. At a face take \(\ell=0\), so \(S\) is the second
fundamental form with the convention \(S=dn\). In these definitions
\(n\) is a unit normal, e is fixed and c is fixed. Generic means
outside a proper algebraic subset of the real parameter space.

## 1. Principal parts

Put \(V=A\cdot x-N_e,\ \Phi=Q-K\), as in [the paired boundary
calculation](../projective/paired.md). On the exterior
\[
 \Delta V=0,\quad\Delta\Phi=V_e-c,\qquad
 X=-D^2 V,\quad B=-2D^3\Phi-\mathcal E_e X ,
\]
where \((\mathcal E_e X)_{ijk}=e_i X_{jk}+e_j X_{ki}+e_k X_{ij}\).
Cauchy data at the face are \(V=\Phi=0,\ V_n=t=e\cdot n,\ \Phi_n=0\).
In particular \(D^2\Phi=(t^2-c)nn^\top\).

For \(j\ge0\), consider the part of the j-th straight normal
derivative of Z which is linear in derivatives of the local
boundary graph of order \(j+2\), with lower derivatives fixed.
Call its polarization on repeated covectors \(\zeta\) the column
\(C_j(\zeta)\). Only the frozen tangent plane, loading and normal
enter. There is a short recurrence for all these columns.
In tangential coordinates take the displacement \(e^{\zeta\cdot y}\).
Use a normal coordinate q with origin at the point and write
\(v_i,\phi_i\) for the i-th q derivatives of the principal variations
of V and \(\Phi\) at zero, with the exponential suppressed. Set
\[
 s=-\zeta\cdot\zeta,\quad l=e_{\rm tan}\cdot\zeta,\qquad
 v_0=-t,\ v_1=-l,\quad \phi_0=0,\ \phi_1=c-t^2.
\]
Then
\[
 v_{i+2}=s v_i,\qquad
 \phi_{i+2}=s\phi_i+t v_{i+1}+l v_i.                            \tag{1}
\]
Apply the displayed operators for X and B to these sequences,
starting with index j, taking a tangential derivative by multiplication
and a normal derivative by increment of the index.

Indeed the displacement changes the zero trace of V by \(-t\)
times the displacement and changes \(V_n\) at top order by minus
the tangential derivative along \(e_{\rm tan}\). Its effect on the
trace of \(\Phi_n\) is minus \(\Phi_{nn}\) times the displacement.
The equations give (1). Equivalently one may differentiate the
Cauchy identities on the surface and recursively recover normal
derivatives by the Poisson equations in fixed Cartesian coordinates.
A derivative hitting a frozen lower coefficient costs at least one
order of the graph variation, so does not enter these columns.
This argument concerns point jets. It requires no global deformations
through solutions of the two interior laws. The entries of \(C_j\)
are homogeneous of degree \(j+2\) in \(\zeta\).
Biharmonicity gives \(C_{j+4}=2s C_{j+2}-s^2 C_j\).

## 2. Rank theorem

Start with the tangent columns to the **whole** six-parameter model at
a generic face, including its \(\ell\) derivative. Append the \(C_j\)
in increasing order \(j=1,2,3\), testing all directions. The zeroth
variation is already tangent since it varies S. The cumulative ranks are

| model | tangent | through 1 | through 2 | through 3 |
|---|---:|---:|---:|---:|
| fixed real \(c\ne0\) | 6 | 8 | 12 | 12 |
| fixed \(c=0\) | 6 | 8 | 10 | 12 |
| axial pair in ten variables | 6 | 8 | 10 | 10 |

For the axial pair keep just the five B slots of weights −2 to 2,
adding \(2cX\) to them. This is a fixed linear projection and shift
which removes c, so the zero-load check suffices for that row.

**Upper bound through order one.** Center an arbitrary ellipsoid
at a normal tip initially, with a positive definite given S there.
For a more general contact use the translated local quadric equation
\[
 q+\tfrac12 y^\top S y+q\,b\cdot y+\tfrac12 a q^2=0 .
\]
For \(a>b^\top S^{-1}b\) this is an ellipsoid with the same n and S.
Its graph starts
\(-y^\top S y/2+(y^\top S y)(b\cdot y)/2\).
Changing b gives two independent cubic variations. Each variation
changes the first normal derivative of Z only by a tangent vector
to \(\mathcal M_c\), since the exterior ellipsoid jet is in this
model and the face parameters are fixed. All graph cubics together
have dimension four. Thus the rank increases by at most two.
The bound extends by polynomial identities from positive S. The
two remaining directions measure the cubic modulo products of
the second fundamental form with a linear form. In the strictly
convex case this is the affine trace-free cubic information.

**Lower bounds.** symbol_rank.py (working reference not included: research/20270101_principal/ideal/symbol_rank.py) computes small
determinants over \(\mathbb Q[c]\), with
\(n=(z,0,t),\ (t,z)=((1-u^2)/(1+u^2),2u/(1+u^2))\) and
\(S=\left(\begin{smallmatrix}a&i f\\i f&b\end{smallmatrix}\right)\)
in the frame \((t,0,-z),(0,1,0)\).
A nonzero determinant in the complexification detects a nonzero
polynomial also on the real form. The tangent columns in order are
azimuth (the spin weights), meridian rotation, then \(a,b,f,\ell\).
The next blocks use \(\zeta=(i_0,i)\) in that frame for
integers \(0\le i_0\le j+2\). The frequency i in the second slot
is the imaginary unit and accounts for the sign in (1).
At \(u=2,\ (a,b,f)=(7,13,11)\), columns 0–5, 6–7 and 10–13
give a twelve-row determinant with **monic part \(c^2\)**.
The first eight columns on the first eight rows at this sample
and at \(u=3,\ (a,b,f)=(3,5,7)\) give coprime linear minors.
The rank counts at zero and the axial ranks on the same samples
are direct rational computations. See the log (working reference not included: research/20270101_principal/ideal/symbol_rank.log).

**Upper bound through order two at zero.** Set \(r=t/z\) and
assume \(t z\ne0\). A covector is specified by its entries on the
nonnegative X spins and the nonnegative B spins, respectively.
Complete by odd or even index reversal. Two independent covectors
annihilating the first three groups of columns are
\[
\begin{aligned}
 O_X={}&(0,-2(r^4-1)/r^2,-2(r^2+1)/r),\\
 O_B={}&(0,(r^4-3r^2+1)/r^2,2(r^2-1)/r,1),\\
 E_X={}&(6(r^4+2r^2-1)/r^3,-2(r^4-5)/r^2,-2(r^2+2)/r),\\
 E_B={}&(-2(3r^4-6r^2+1)/r^3,(r^4-9r^2+5)/r^2,2(r^2-2)/r,1).
\end{aligned}
\]
This is verified for arbitrary S by zero.py (working reference not included: research/20270101_principal/ideal/zero.py) and
its log (working reference not included: research/20270101_principal/ideal/zero.log), multiplying O by \(t^2 z^2\) and E by \(t^3 z^2\).
The verification uses integer polynomial reduction modulo
\(t^2+z^2-1\). The covectors do not involve S. In fact on
\(C_3(u,i v)\) those cleared covectors give, respectively,
\(-4v(u^2-t^2 v^2)^2\) and \(4u(u^2-t^2 v^2)^2\).
The quadratic factor becomes \(t^2|\xi|^2\) for a real horizontal
frequency \(\xi\) inducing the tangential covector \((t\xi_1,\xi_2)\).

## 3. Consequences and limits

For a polynomial relation P on the ellipsoid model, its gradient
at a face annihilates the six tangent columns. Its normal derivative
on **every** formal face vanishes if and only if its gradient
annihilates \(C_1\) at every face. Necessity follows by varying the
graph cubic. Sufficiency follows by comparing to an ellipsoid with
the same S, then extending from positive S by polynomial identities.
Thus the first derivative test is complete. At higher orders we
test **only the top-order graph variation**, without presuming
sufficiency for the entire derivative. For \(c\ne0\) a polynomial
passing even the principal tests through order two already has
zero gradient on the face family. For \(c=0\) the analogous conclusion
holds through order three. These facts say nothing about its gradient
at an exterior point of the model. They give neither global propagation
nor a local determination of a body by the pointwise jets.
