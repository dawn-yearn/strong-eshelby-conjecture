# Polynomial squared roofs with repeated leading directions

30 December 2026. Proof candidate using embedded resolution
and a compact period of the axial second derivative. The
earlier single-coordinate period
assumed simple leading roots, none on the isotropic axes.
The argument here uses both horizontal observation
coordinates at once. It includes all isotropic multiplicities
allowed by reality, and a range of repeated leading directions.

## 1. Result

Let $u=X_1+iX_2,\ v=X_1-iX_2$. Let $P(u,v)$
be a polynomial of degree $d\ge3$, real on
$v=\bar u$. Suppose $D$ is a nonempty bounded
connected component of $P(u,\bar u)>0$, with smooth
regular zero boundary. Put
$$
       \Omega=\{(X_1,X_2,z):(X_1,X_2)\in D,\ z^2<P(u,\bar u)\}.
$$
If every linear factor of the top binary form $P_d$
over $\mathbb C$ has multiplicity
$$
                          m\le \tfrac23(d-1),                \tag{1}
$$
then $N_z$ for $N=\Delta^{-1}1_\Omega$ cannot be
affine throughout $\Omega$.

No smoothness of the complex affine zeros is assumed,
and $P$ need not be square-free. In particular the
condition includes
$P_d=(uv)^{d/2}$ for every even $d\ge4$, and
every top form having no factor of multiplicity above
$d/2$. In degree three use also
[the separate cubic result](ODD_SPHERE.md), with
no multiplicity condition. By reality a violation of
(1) is at a single real projective direction.

## 2. A nonzero constant period

Translate the horizontal origin into $D$.
By reflection an affine $N_z$ would be $az$.
The sheet formula on the midplane gives, at any
interior pole with horizontal coordinates $x,\bar x$,
$$
       a=N_{zz}
         =\frac{i}{4\pi}\int_D
             \frac{\sqrt{P}\,du\wedge dv}
                 {[P+(u-x)(v-\bar x)]^{3/2}}>0.              \tag{2}
$$
This follows by one boundary integration for $N_z$
and differentiation at the observation, or from the
axis layer formula (9) of
the lifting proof. Near the
origin the two horizontal coordinates of the observation
may be varied independently in the complex plane.
The period must still equal $a$ by holomorphic
uniqueness from the real slice.

For compact transport use the entire closed real
surface $z^2=P$ over the closed component, with the
orientation of the upper graph above and the lower
graph reversed. The integrand with $z$ in place
of $\sqrt P$ gives twice the integral in (2).
This form is smooth on the complex surface near the
cycle and holomorphic with the chosen denominator
root. In a collar of the real rim move $z$ slightly
in the positive imaginary direction on this surface,
with a cutoff to zero outside a larger collar. This
is possible by regularity of the rim, as in Section 2
of the single-coordinate period. The integral is
unchanged by closedness. The projected compact cycle
now misses $P=0,\ P+uv=0$ and both roots continue.
The second avoidance holds since $P+uv>0$ on the
original closed component. It misses the moving
denominator divisor for all sufficiently small
observations as well.

Choose generic complex constants $X,Y$ as specified
below and take the pole $(x,y)=(X/s,Y/s)$. We
start with large finite $s$, and continue to small
positive real $s$. In scaled coordinates $U=su$,
$V=sv$, put
$$
      R=s^2P(U/s,V/s),\qquad Q=R+(U-X)(V-Y).
$$
The form in (2), apart from its fixed factor and a
choice of roots, becomes
$$
                    \omega=\frac{R^{1/2}}{Q^{3/2}}
                                         dU\wedge dV .       \tag{3}
$$
We will show that every compact continued period
under consideration tends to zero at $s=0$.

## 3. A compactification independent of the pole direction

We use embedded resolution of a divisor with principalization
of finitely many ideals in characteristic zero, isomorphic
off the divisor and the supports of the ideals. This is
the usual log resolution theorem. The elementary
[transport estimate](PERIOD_TRANSPORT.md) will be used
after resolution. The external resolution input is
substantial.

Work on $\mathbb P^2_{[U:V:H]}\times\mathbb P^1_s$,
initially near finite $s$. Define the homogeneous
polynomial and rational sections
$$
 \begin{gathered}
   P_s=(sH)^d P\big(U/(sH),V/(sH)\big),\\
   R=P_s/(sH)^{d-2},\qquad W=R+UV,\qquad
   J=W/H,\qquad Q=W-H(XV+YU-XYH).
 \end{gathered}
$$
Here $R,W,Q$ are sections of degree two and $J$
of degree one in the projective plane coordinates.
All local computations use ordinary trivializations.
Resolve the divisors of $s,H,P_s$ and
$P_s+(sH)^{d-2}UV$, including the fiber at
$s=\infty$. At the same time principalize the
ideals defining the numerator-denominator pairs for
$R,J$, so each is locally regular or has regular
reciprocal. The divisors of zeros and poles of
$R,W,J$ are supported on this simple normal
crossing divisor. None of these operations requires
changing a point of the affine complement at finite
nonzero $s$ used by the cycles. We call this
resolved manifold $Z$.

Near the central fiber the extra divisor of $Q$
is simple normal crossing with this system for generic
$X,Y$. Here are the details. At a pole of $R$,
$Q/R$ is a unit. At $H=0$ with $R$ finite
and $J$ infinite, $Q/W$ is a unit. With $J$
finite, the remaining factor after extracting $H$
is
$$
                       J-XV-YU+XYH.                         \tag{4}
$$
Its derivative in the parameters is nonzero at
$H=0$, since $U,V$ there cannot both vanish.
At $H\ne0$ and $R$ finite, use the affine
chart $H=1$ and the factor $Q$ itself. The
parameter differential of this factor at a zero
can vanish only if $U=X,\ V=Y,\ R=0$. At
$s=0$ with $R$ finite one must have
$P_d(U,V)=0$, so exclude $P_d(X,Y)=0$.
At finite nonzero $s$ a simultaneous zero with
$U=X,\ V=Y$ requires $P(X/s,Y/s)=0$, a finite
set of parameter values $s$ which may be discarded.

Consequently on each stratum of the resolved divisor
in the central fiber the incidence of an extra zero
is smooth in the total variables including $X,Y$.
Generic smoothness, or Sard applied to its projection
to $(X,Y)$, gives transversality on that stratum.
Apply this to the finitely many strata. This proves
the assertion on a neighborhood of the compact
central fiber. In particular, at a vertical prime
divisor where $R$ is finite and $H=0$, the
generic order of $Q$ equals
$$
                        \min(\operatorname{ord}W,
                                      \operatorname{ord}H).  \tag{5}
$$
No component of (4) contains a vertical prime divisor.

For clarity, the finite part of the continuation
can be obtained by taking a log resolution of the
total divisor including $Q$, unchanged on the
normal crossing locus just constructed. Alternatively
over the punctured $s$-line use a separate log
resolution, leaving the affine complement unchanged.
A proper smooth ambient space with a normal crossing
divisor has, away from finitely many parameters of
this algebraic curve, a smooth map transverse to
all strata. Indeed one removes the critical values
on the smooth intersections of the components, and
the images of components with constant image, using
generic smoothness. Smooth local lifts of the
parameter tangent to all components patch by a
partition of unity. Properness gives transport along
every compact path there. Start at a large allowed
$s$ and end at sufficiently small positive $s_0$
along a path omitting the finite excluded set. The
cycle stays in the original affine complement, where
all resolutions are isomorphisms. This proves the
needed continuation to the interval for the local
transport near $s=0$. In the original affine
coordinates each compact cycle can be frozen for a
small change of $s$, so the continued periods are
holomorphic germs. Thus the constant in (2) persists.

## 4. Orders in the logarithmic coframe

In the normal crossing charts take the coframe of
the transport note, modulo $ds/s$ to obtain relative
forms along fibers. The quotient bundle is locally
free since $ds/s=\sum m_i dz_i/z_i$ in these
charts. For a form with rational coefficients,
its order along a divisor means the minimum order
of its coefficients in a local frame of this bundle.
For (3) include the half-orders of the defining
functions. Orders can be checked at a generic
point of each prime divisor. In particular a
holomorphic function of order $b$ along a prime
divisor has logarithmic differential in the sense
of its **ordinary differential written in the log
frame** of order at least $b$. A unit times a
power of the local equation proves this assertion.
Only the prime divisors lying over $s=0$ need
positive orders.

First consider the chart $H=1$ at a vertical
prime divisor. When $R$ has a pole, $Q$
has the same order and (3) has positive order.
When $R$ is finite, $Q$ is generically nonzero
by Section 3. The map $(U,V)$ on the divisor
has image in $P_d=0$. Its differential has
rank at most one along the divisor at the generic
point. The form $dU\wedge dV$ therefore has
positive order in the logarithmic coframe. Normal
differentials contain a factor of the local defining
coordinate. This gives the required positivity
even if $R$ is a unit.

At a prime divisor over $H=0$ take $V=1$,
write $w=U/V,\ h=H/V$, and use $R,Q,W$
in this trivialization. The other chart is obtained
by interchanging $U,V$. Up to a sign, (3) becomes
$$
             \omega=
                  R^{1/2} Q^{-3/2}\,dw\wedge dh/h .          \tag{6}
$$
This follows from the factor $h^2$ contributed
by the ratio and $h^{-3}$ contributed by the
ordinary wedge. If $R$ has a pole, positivity
is again immediate. Suppose $R$ is finite,
and write
$$
       e=\operatorname{ord}s>0,\quad b=\operatorname{ord}h>0,
                  \qquad c=\operatorname{ord}Q .
$$
By (5), $0\le c\le b$ and
$\operatorname{ord}W\ge c$.
The function $w$ takes a constant value $w_0$
on the divisor since $P_d(w_0,1)=0$. Write
$m$ for the multiplicity of this root.

The following improvement on the order of $dw$
is the main point. Set $\rho=s h$ and let
$$
      F(w,\rho)=\rho^d P(w/\rho,1/\rho)+w\rho^{d-2}
                           =\rho^{d-2}W.
$$
By Weierstrass preparation and the convergent Puiseux
factorization near $(w_0,0)$,
$$
               F(w,\rho)=\mathrm{unit}\,
                             \prod_{\nu=1}^{m}
                                 (w-w_\nu(\rho)).
$$
One can take a finite root of a local equation at
the generic point of the divisor to make these
branches single-valued, since $\rho$ is a unit
times a power there. The logarithmic coframes are
unchanged up to an invertible matrix on such a cover,
and orders are divided back by its ramification
index. For at least one $\nu$ we have
$$
           \operatorname{ord}(w-w_\nu(\rho))
                    \ge \frac{(d-2)(e+b)+c}{m}.
$$
On the fixed $s$-fiber,
$dw_\nu(\rho)\wedge dh/h=0$. The same lower
bound thus holds for $dw\wedge dh/h$ by taking
the ordinary differential of the difference in the
logarithmic coframe. Hence (6) has order at least
$$
       \frac{(d-2)(e+b)+c}{m}-\frac32 c
           \ \ge\ \frac{d-2}{m} e
                 +\left(\frac{d-1}{m}-\frac32\right)b>0       \tag{7}
$$
by (1). This proves positivity along all vertical
divisors, including isotropic directions.

## 5. End of the argument

In any chart the algebraic root factors in (3) or
(6) are units times products of powers of the local
divisor coordinates, with possible half-integer
exponents. After extracting them the relative
differential has meromorphic coefficients with poles
only on those divisors. The positive orders just
proved at generic points therefore give a bound
of the form in Section 3 of
[the transport note](PERIOD_TRANSPORT.md) on compact
subcharts away from the horizontal divisors. This
uses that divisibility by each coordinate power
implies divisibility by their product in normal
crossing coordinates. The transported period tends
to zero, contrary to (2).

The argument does not handle the possibility of
a single direction of larger multiplicity causing
nonpositive order in (7). It is independent of any
second material law.
