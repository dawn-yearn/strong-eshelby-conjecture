> **Release v0.3.0 note.** Candidate linear gap estimate for positive loading.
>
> Provenance: see [SOURCES.md](../SOURCES.md). Companion notes retain the original notation: where a note writes `J` for the volume second moment matrix, the v0.3.0 summary writes `M`.

# Linear gap audit and a Lipschitz extension

Independent calculation, 30 Dec 2026. I obtain the smooth estimates
in linear gap (LG), including
the full law at \(c\ne0\) with \(q+|c|\), and give a direct route
to the same conclusions on bounded Lipschitz bodies. I use LG's
symbols \(V,W,\Phi,U,g,P,H,q,R,d,p,f,A,B,M,L,S,T,\delta\).
The face and infinity identifications for smooth solutions are
as in the earlier audit. At nonzero loading,
\(D^2U=-c\,nn^\top\) on the exterior face and the far slope of
\(\nabla U\) is \({\rm Cov}(t\theta)-c\,\mathbb E[\theta\theta^\top]\).
Each row has norm at most \(q_\infty+|c|\).

## 1. Zero flux

The geometric part of the endpoint lemma
uses interior smoothness, positive harmonic weight, zero flux
through spheres contained in the open exterior, and continuous
zero boundary values of the numerator. Assume the two suprema
there are finite. The proof also works with a nonsmooth face.

Indeed in the contradictory sequence its normalized product
\(w_j=F_j h_j\) has gradient bounded by \(1+o(1)\). Extension
by zero preserves that Lipschitz bound by splitting straight
segments at their first and last face intersections. On each
compact chain in the positive component of the locally uniform
limit \(w\), one has \(|\nabla\log F_j|=o(1)\). This gives
\(F_j\to1\), hence \(h_j\to w\) and smooth interior convergence
by harmonicity of \(1/h_j\). In particular \(|\nabla w(0)|=1\).
With \(S_0=|\nabla w|^2\), \(n=\nabla w/\sqrt{S_0}\) when
nonzero, the tangential two-dimensional trace bound gives
\[
 \Delta S_0-2\nabla w\cdot\nabla S_0/w\ge w_{nn}^2
\]
using \(\Delta w=2 S_0/w\). At \(S_0=0\) the left side is
nonnegative directly. The strong maximum principle yields
\(S_0=1\), then equality in the tangential estimate forces
\(D^2(w^2/2)=I\). Thus \(w=|y-a|\) on its positive component.
Its boundary can contain only \(a\), so connectedness of
\(\mathbb R^3\setminus\{a\}\) identifies the component with
that whole punctured space. A sphere about \(a\) then lies
in the approximating domains, and the flux of \(1/h_j\) there
converges to \(-4\pi\), impossible. No assumption on what
the sphere encloses is used.

For LG fix \(x\) and apply this only to the harmonic majorant
\(h=d+|g-g(x)|^2\). The gradient of \(h\) is the negative
curl of \((e-2g(x))\times\nabla V\), so every required flux
vanishes. For \(\eta>0\), \(h\ge\eta\). Finiteness of
\(\sup |f|\,|\nabla(1/h)|\) follows from
\(|f|\le C_\Omega\delta\) and \(\delta|\nabla h|\le3h\).
The interior derivative estimate thus gives
\(|\nabla(f/h)|\le C M\), leading to LG (3) by the straight
segment to a nearest point. The same tangent gives
\(\delta|\nabla d|\le3d\).

## 2. High values of the test

I independently obtain LG (4)–(6). With \(\ell=\nabla\log d\)
and \(J=H/\sqrt d\) one has
\[
 \Delta\ell=-\nabla(|\ell|^2+2|J|^2),\qquad
 \Delta J=(|J|^2+3|\ell|^2/4)J-T[\ell]/\sqrt d .
\]
Thus \(\Delta L^2\ge2S^2-C L^2 S-C L^4\). For the unweighted
part the cancellation reads
\[
 \tfrac12\Delta(|p|^2-fd_a)=|A|^2-d_a^2/2+2f H:T[a].
\]
The error \(E\) in LG after (5) equals
\[
 E=\tfrac16 d_a p+\tfrac12 f\nabla d_a
             -\alpha f p L^2-\tfrac12\alpha f^2\nabla L^2 .
\]
On \(B>M^2/2\), \(|p|^2/(Bd^2)=1+O(1/M+\alpha)\).
The trace-free estimate and tangent to the squared norm at
\(B d\nabla d\) therefore give the leading positive contribution
\(3B|\nabla d|^2/2\) in (6). The two absorptions each use at
most \(\alpha f^2 S^2/4\), with total lower order loss bounded by
\[
 C(\alpha+1/M+1/(\alpha M^2))M^2d^2 L^2+
 C d^2 L|\nabla B| .
\]
There is no division by \(L\), \(S\) or \(f\). The resulting
inequality
\[
 \Delta B \ge c_0 M^2 L^2-C_0 L|\nabla B|
          \ge -K|\nabla B|^2/M^2                               \tag{1}
\]
holds for large members of any proposed countersequence
\(\alpha\downarrow0,\ M\ge\alpha^{-3}\), with an absolute
\(K>0\). It follows that
\[
      w=\big(\exp(K B/M^2)-\exp(K/2)\big)_+                     \tag{2}
\]
is bounded subharmonic. This follows by composition on the
positive set and the submean inequality at the remaining zeros.
This observation avoids a boundary estimate for the drift in (1).

## 3. An elementary boundary maximum principle

Let \(D\) be a bounded Lipschitz domain. Suppose \(w\) is bounded,
continuous and subharmonic in \(D\), with nontangential limsup
at most zero at surface-almost every point. Then \(w\le0\).
Here is a proof to make clear the exact regularity used. Replace
\(w\) by its positive part. Fix an interior point \(x_0\).

Take a finite cover of the boundary by smaller Lipschitz graph
charts, each compactly within a larger one of the same kind.
In each, a unit direction \(b_i\) points inwards with
\(b_i\cdot n_{\rm in}\ge c>0\) almost everywhere. Take a smooth
nonnegative mollifier \(\rho\), supported in the closed unit
ball, strictly positive inside and with integral one. Set
\[
 D_\epsilon=\{\rho_\epsilon*\mathbf1_D>1-\kappa\}
\]
for a fixed sufficiently small \(\kappa>0\). At each boundary
point the convolution misses mass at least \(2\kappa\) by the
uniform outer cone in a chart. Its gradient is at most
\(C/\epsilon\), so the level lies at distance at least
\(c'\epsilon\) from the boundary. Outside \(D\) the convolution
also misses mass at least \(2\kappa\) for all small \(\epsilon\),
by the same graph cone from the exterior point when close to
the boundary, and by zero convolution at distance \(\ge\epsilon\).
Thus the level lies in \(D\) and at distance at most \(\epsilon\)
from its boundary.

The derivative of the mollification is the average of inward
normals against \(\rho_\epsilon\,dS\). On the level this measure
has positive mass since the averaging ball meets both sides.
The dot product with \(b_i\) is at least \(c\) times its mass.
This gives a smooth regular level with the same bound
\(b_i\cdot n_{{\rm in},\epsilon}\ge c\) throughout each smaller
chart. There is a single graph over each sufficiently small base
disk, since the convolution is nondecreasing in \(b_i\) there,
strictly increasing at the level, and assumes both endpoint
values on a slightly larger chart. The graphs have uniformly
bounded slopes and are displaced vertically by \(O(\epsilon)\)
from the original graphs. Thus points above a fixed base
approach nontangentially. Dominated convergence gives
\(\|w\|_{L^2(\partial D_\epsilon)}\to0\), using finitely many
such graphs.

For the component containing \(x_0\), take its positive
Dirichlet Green function \(G_\epsilon\) for \(-\Delta\) with
that pole. There is a fixed smooth vector field \(X\) supported
in a collar away from \(x_0\), with
\(X\cdot n_{{\rm out},\epsilon}\le-c\) on the level, by a
partition of unity among the \(b_i\). Integrate the divergence
of
\[
 |\nabla G_\epsilon|^2X
       -2(X\cdot\nabla G_\epsilon)\nabla G_\epsilon .
\]
The boundary term is
\(-\int (X\cdot n_{{\rm out},\epsilon})|\partial_n G_\epsilon|^2\).
In the volume the second derivatives cancel by harmonicity near
the support. The remaining integral is bounded by a fixed
constant times \(\int_{\operatorname{supp}X}|\nabla G_\epsilon|^2\).
This is uniformly bounded by testing the Green equation with
\(\zeta^2G_\epsilon\) for a fixed cutoff equal to one on the
collar and supported away from \(x_0\). Indeed \(G_\epsilon=0\)
on the level and \(0\le G_\epsilon(y)\le(4\pi|y-x_0|)^{-1}\).
The Poisson kernel at \(x_0\) is thus uniformly bounded in
\(L^2\) on this component's boundary. Harmonic comparison gives
\(w(x_0)\le C\|w\|_{L^2(\partial D_\epsilon)}\to0\), as claimed.
No uniform domain constants from this argument enter LG (1)–(2).

## 4. Traces for Lipschitz bodies

Assume the same polynomial identities inside a bounded Lipschitz
body. The truncation argument of clamped Hessian
gives global Lipschitz \(V,W\) and, in the full problem, global
Lipschitz \(\nabla\Phi\). Indeed the order-zero multipliers
\(\nabla\partial_e\Delta^{-1}\) and
\(\nabla\partial_e^3\Delta^{-2}\) have smooth angular symbols,
the required kernel estimates and prescribed constant outputs
inside. All these fields vanish on the closed body, and so does
\(\Phi\). Extend \(P=\partial_eV\) by zero in the material.
On the entire space the distributional equations are
\[
 \Delta V=-\partial_e\chi,\qquad
 \Delta W=\partial_{ee}V,\qquad
 \Delta\Phi=P-c(1-\chi).
\]
The last uses the full laws and \(\Delta Q=A_{\rm first}\cdot e-c\),
where \(A_{\rm first}\) is the slope of \(N_e\).

At a differentiability point of the boundary graph with outward
normal \(n\), translate to that point and dilate by \(r\downarrow0\).
The rescaled \(V/r,W/r,\Phi/r^2\) converge on bounded sets to
\[
   t(y\cdot n)_+,\qquad t^3(y\cdot n)_+,\qquad
             (t^2-c)(y\cdot n)_+^2/2,\qquad t=e\cdot n .
\]
Indeed the indicators converge to the material half-space, and
every compact set off the plane eventually lies on its indicated
side. The Lipschitz estimates give local compactness, also for
the rescaled gradient of \(\Phi/r^2\). The limiting equations
follow in distributions. At each stage the displayed function
solves the resulting equation and vanishes in the material
half-space. The difference is harmonic on all of space and
zero on an open half-space, hence zero. Interior convergence
is smooth on the open exterior side by successive local
Poisson estimates. Along arbitrary nontangential approaches
one may take \(r\) equal to distance from the fixed boundary
point, leaving the rescaled receiver in a compact portion of
that side. Consequently \(g\to tn,\ q\to0,\ \delta H\to0\),
and \(\nabla W\to t^3 n,\ D^2\Phi\to(t^2-c)nn^\top\).
These traces hold almost everywhere by graph differentiability.

The nonnegativity of \(q\) follows already from the
[first-field result](vertical_first_law.md).
Alternatively apply §3 to the bounded subharmonic \(-q\) on
a large exterior truncation, using these traces and the positive
far limit of \(q\). The bounded gradient of \(V\) gives
\(\delta |H|\lesssim1\) by interior harmonic estimates. In
particular each scalar numerator \(f=R\) or \(f=\partial_a U\)
has \(|f|\le C_\Omega\delta\) and bounded gradient \(p\) in the
exterior. Thus the regularized suprema for §1 are finite.
At almost every face point the preceding traces show that
\(p\to0\) in the first case and \(p\to-c(n\cdot a)n\) in the
second. Also \(\delta|\nabla d|\to0\) by
\(\nabla d=H(e-2g)\), so \(\delta L\to0\) at fixed \(\eta>0\).
Hence \(B\) has nontangential limsup at most one, even though
none of these conclusions is needed at exceptional points.

For a proposed countersequence in §2 choose \(\eta>0\) for
the scalar and \(\eta>|c|\) in the full problem. For each
member separately take a sufficiently large outer sphere on
and beyond which (2) is identically zero by the far bounds.
Apply §3 to (2) on that truncation. This contradicts the
nonempty superlevel of LG. All constants in the resulting
bound on \(M\) are numerical. Now apply LG (3) and decrease
\(\eta\) to zero or \(|c|\) respectively. This proves the
same linear estimates directly in the Lipschitz class.

## 5. All nonnegative shifts

Put \(D=P+\alpha,\ Y=V+R/D\) for \(\alpha\ge0\) in the
exterior. Here \(P>0\) by the first-field result. LG (1) and
\(\delta|\nabla P|\le3P\) give
\[
 |\nabla(Y-V)|+|Y-V|/\delta\le C q/D,\qquad
 |Y_e-|\nabla Y|^2-q|\le C' q/D
\]
since \(q\le P\le D\). In particular \(Y=W/P\) at zero shift
extends by zero on the body as a globally Lipschitz function
with universal constant. The relative determinant error is
\(O(1/D)\). This leaves its sign undetermined for small \(D\).

## 6. The value of the clamped potential

Assume both full laws. Then
\[
           |U|\le C'\delta^2(q+|c|).                           \tag{3}
\]
For \(d=q+\eta,\ \eta>|c|\), we have
\(|\nabla U|\le C\delta d,\ |\Delta U|\le d,\ \Delta d\le0\).
Consider each of the quotients
\[
                   \frac{\pm U-\epsilon}{\delta^2 d},
                               \qquad \epsilon>0 .
\]
It is negative next to the face by continuity and compactness.
At infinity its limsup is at most \(1/2\) by the far slope
matrix of \(\nabla U\). Any supremum \(M>1/2\) is therefore
attained in the open exterior. Fix a nearest point there and
write \(r\) for distance to this point. The smooth comparison
\(\pm U-\epsilon-Mr^2d\) has maximum zero at the receiver since
\(r\ge\delta\). By radial stationarity
\(Mr d_r\le(C-2M)d\). Its Laplacian yields
\[
 -d\le\pm\Delta U\le M(6d+4r d_r+r^2\Delta d)\le(4C-2M)d .
\]
Thus \(M\le 2C+1/2\). Take \(\epsilon\downarrow0\) and
\(\eta\downarrow |c|\). This proof needs no boundary derivatives.

For each fixed \(k\ge1\) we have
\(\delta^k|D^k q|\le C_k q\). Indeed at any \(x\) take the
harmonic tangent \(h\) from §1 at \(\eta=0\).
On \(B(x,\delta/2)\), \(0<q\le h\le Cq(x)\) by the positive
harmonic ball estimate, and \(|g-g(x)|^2\le h\). Differentiate
\(q=h-|g-g(x)|^2\) at the center using interior harmonic
derivative estimates on \(h\) and \(g-g(x)\).
Consequently \(R/q\) extended by zero is globally Lipschitz,
and
\[
                   Z=\frac{U}{q+|c|}
\]
extended by zero is globally \(C^{1,1}\) with numerical
Hessian bound. Indeed \(|Z|\le C\delta^2,\ |\nabla Z|\le C\delta\)
and \(|D^2 Z|\le C\) in the exterior by (3), LG and these
derivative estimates. These bounds identify the derivative at
every face point and give the global estimate along segments.
This gives local compactness in \(C^1\) for sequences after
any translations placing a body point at zero and any physical
dilations with \(Z\) scaled quadratically. For \(c\le0\),
\(d=q+|c|\) and
\[
          \Delta Z+2\nabla\log d\cdot\nabla Z
                       -2|H|^2Z/d=1 .
\]
The same normalization has different leading behavior on smooth
faces. It gives \(Z=\delta^2/6+O(\delta^3)\) at \(c=0\) by
Hopf for \(q\), the vanishing Hessian of \(U\) on the face
and \(\partial_n\Delta U=\partial_n q\). At a fixed \(c<0\)
one gets \(Z=\delta^2/2+O(\delta^3)\) instead. Those remainders
are body dependent and do not imply a uniform positive collar.
