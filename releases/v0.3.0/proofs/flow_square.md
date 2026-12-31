> **Release v0.3.0 note.** Candidate proof note: the physical flow and its square identity. Internally checked.
>
> Provenance: see [SOURCES.md](../SOURCES.md). Companion notes retain the original notation: where a note writes `J` for the volume second moment matrix, the v0.3.0 summary writes `M`.

# A local square identity on the physical vertical envelope

30 December 2026. The idea is to recover the coordinate comparison
without assuming evenness or lifting. The main identity (6) needs
only the elementary envelope theory and the first law. There is
one indefinite term, removed on every level with affine intercept.
It measures a departure from affinity on **intermediate** levels.
The second law determines the endpoint. Its axial part gives a further
cancellation in §5. No general sign is asserted.

## 1. Setup

Use the [vertical envelope](../notes/vertical_envelope.md) of
the original three-dimensional potential. Take the physical volume
centroid as origin, \(e=e_3\), \(x=(p,z)\),
\(J=\int_\Omega xx^\top\), \(N=\Delta^{-1}\chi_\Omega\).
Assume just \(N_z=A_0\cdot x\) on the body, \(a=A_0\cdot e>0\).
Use the following portions only of
[ENVELOPE_EVENTS §§1–3](../notes/envelope_events.md),
including the regularity of the initial first field. No derivative
of a free surface, triangular variance law or sorting of splits will
be used. For \(0<t<a\) write
\[
 U=\operatorname{conc}_z(N-tz^2/2)+tz^2/2,\qquad
 F=U_z,\quad \rho=\Delta U,\quad D_t=\{U>N\}.
\]
Here the majorant is taken on each vertical line. On each component
interval of the gap, of center m and half-length h,
\[
 F=t z+\beta(p),\qquad P=(h^2-(z-m)^2)/2,\qquad V=z-m .
\]
The intercept is specific to the interval. Set P,V to zero outside.
The derivatives in time are \(U'=-P,\ F'=V\), and
\[
 I=\int P=\int V^2,\quad s=2\int_t^a I,\quad
     J_t=\int xx^\top d\rho=J+s\,{\rm Id},\quad B=J_t^{-1},
                    \quad v=B e .
\]

The functions \(U,F\) are Lipschitz in space and locally uniformly
Lipschitz in t on positive windows. They agree with \(N,N_z\)
off the bounded gap. The positive measure \(\rho\) is supported
in \(\overline{D_t}\), has the original mass and first moments
and obeys \(\rho(B_r(x))\le C r^2\). Almost all its support lies
in \(D_q\) for each \(0<q<t\), by strict nesting and the exceptional
set estimate. The top values are taken at \(U=N,\rho=\chi_\Omega\)
with \(D_a\) interpreted as \(\Omega\) for constraints. The
following elementary pairings clarify which side of a possibly
singular measure is used.

Work in \(\dot H^1(\mathbb R^3)\) with Dirichlet inner product and
write \([f,g]_{ij}=\langle f_i,g_j\rangle\) for columns.
Let \(L f=\nabla\Delta^{-1}f\), an isometry of scalar \(L^2\) into
three copies of this space. Define
\[
 Y=xF+eU-2LF=\partial_z\Delta^{-1}(x\rho),\qquad
 W=LV/I,\qquad R=W-BY .
\]
Indeed apply the Laplacian to Y. Its distributional source is
\(\partial_z(x\rho)\), and the fields have finite energy and the
required decay by the exterior behavior of N and F. For smooth
compactly supported g with \(\partial_z g\) affine on the gap
with linear part \(\lambda\), one has
\[
       [W,g]=\lambda,\qquad [Y,g]=J_t\lambda,\qquad [R,g]=0.   \tag{1}
\]
The W pairing follows from
\(\int V\nabla g=\int P\,\partial_z\nabla g\) on the gap.
For Y use smooth tests with the prescribed derivative on a
neighborhood of the support or use continuity on its closure.
The pairing is \(\int x\partial_z g\,d\rho\). The same result
extends by energy closure. Continuous piecewise data with bounded
first derivatives and this affine slope on an earlier gap are
also admissible by mollification and strict nesting.

## 2. Removing derivatives of the measure

Set
\[
 E=[Y,Y],\quad A=\int|\nabla U|^2,\quad g=\int F\nabla U,
 \quad K=\int F^2,\quad D=[LF,LF].
\]
Here \(g\) now denotes a vector, and \(D\) a matrix, not a gap
nor an event variance. The exact moment formula is
\[
       E=tJ_t + Aee^\top-2(eg^\top+ge^\top)+4D-K\,{\rm Id}.    \tag{2}
\]
Indeed by integration by parts with the Newtonian stress,
\[
       b=\int x F\,d\rho=\tfrac12 Ae-g,\qquad [Y,U]=b .
\]
For the first equality mollify U in space, use the product rule
on the approximants and take the limit by uniform convergence of
F on bounded sets and convergence of gradients in energy.
For the second use the continuous representative of Y against
\(\rho\), or \([Y,U]=\int x F\,d\rho\) by testing the equation
for Y against mollifications of U.

One also has
\[
   [Y,xF]=t J_t+b e^\top,\qquad
   [Y,LF]=\tfrac12 K\,{\rm Id}+e g^\top-2D .
\]
For the first, test first with \(x F_q,\ q<t\), mollified.
At \(\rho\)-almost every point the vertical derivative of
\(F_q\) is q in a neighborhood. Pass by bounded convergence,
then take \(q\uparrow t\) by weak energy convergence on the left
and uniform convergence on the support on the right. Cutoff at
infinity costs \(o(1)\) since \(xF=O(|x|^{-1})\) with one more
power for the gradient. The second formula follows from
\([Y,LF]_{ij}=\int F\partial_jY_i\). Substitution proves (2).

The shifted field and scalar that eliminate the possibly difficult
derivative of A are
\[
 \bar Y=Y-eU=xF-2LF,\qquad
 \Phi=\operatorname{tr}(BE)-3t+2(t-v\cdot b).
\]
In particular
\[
 \begin{split}
 [\bar Y,\bar Y]&=E+eg^\top+ge^\top,\\
 \Phi&=\operatorname{tr}(B[\bar Y,\bar Y])-t-(e^\top v)A\\
     &=2t-2v\cdot g+4B:D-K\operatorname{tr}B .                  \tag{3}
 \end{split}
\]
At \(a\), \(b=J A_0\), so the correction \(2(t-v\cdot b)\)
vanishes. At zero all terms on the last line tend to zero.
Indeed \(0\ge U\ge N\) tends to zero locally uniformly by the
chord trial, and N decays at infinity. Hence
\(A=-\int U\,d\rho\to0\) by fixed mass. The other terms are
bounded by constants times A or t, using \(B\preceq J^{-1}\).

## 3. The square identity

Write \(\omega=I^{-1}\int P\nabla F\), so \(\omega_z=t\).
On every compact positive time interval the last line of (3)
is absolutely continuous. Its derivatives use only
\[
 K'=2tI,\qquad g'=2I\omega,\qquad
 D'=I([LF,W]+[W,LF]),\qquad B'=2I B^2 .                        \tag{4}
\]
The K derivative follows from \(F'=V\) in \(L^2\).
For g the change in either factor pairs with the other by moving
one derivative, giving \(2\int P\nabla F\), since \(V=-P_z\).
For rigor use finite differences with one derivative moved onto
one of the two fixed-time F fields. These spatial derivatives are
bounded in \(L^2\) on positive windows and weakly continuous by
spatial Lipschitz bounds and the fixed exterior. The difference
quotient of U converges strongly in \(L^2\) to \(-P\) a.e. in t,
by boundedness and a common compact support for the difference.
This proves the claimed derivative and local Lipschitz bound.
The D formula uses only the isometry. On each interval one
further has
\[
      [\bar Y,W]= t\,{\rm Id}+e\omega^\top-2[LF,W] .           \tag{5}
\]
Indeed integrate \(\nabla(x F)\) against V by parts vertically,
using \(F_z=t\) and \(\partial_z\nabla F=0\) inside each gap.
This needs no derivative of V in horizontal variables. Formula
(5) follows also directly by cancellation of the intercept in
the first moment of \(z-m\).

Combining (3)–(5) gives
\[
 \boxed{\quad
    \Phi'=2I\left(\|W-B\bar Y\|_{\dot H^1}^2-|v|^2 A\right)
          =2I\left(\|R\|_{\dot H^1}^2+2v\cdot[R,U]\right).
                  \quad}                                       \tag{6}
\]
To check, the derivative of (3), divided by \(2I\), is
\(1/I-2(Bv)\cdot g-2v\cdot\omega+4B^2:D+
4B:[LF,W]-t\operatorname{tr}B-K\operatorname{tr}(B^2)\).
Expand the first square using \(\|W\|^2=1/I\), (5), and
the first line of (3). This gives each term including its sign.
In particular
\[
      [R,U]=\omega-Bb,\qquad [R,U]_z=t-v\cdot b.               \tag{7}
\]
Thus the correction in (3) is twice just the axial entry of
this vector, which vanishes at both endpoints.

The cross term is integrable all the way down to zero even
without a power-law estimate on gradients of the intercept.
Indeed \(\int_0^a 2I |v|^2 A\,dt<\infty\) by changing to s
and using bounded A and \(\int_0^\infty |(J+sI_3)^{-1}e|^2 ds
=e^\top J^{-1}e\). Integrate the first version of (6), and
use the endpoint limits of (3) to get square integrability
of \(W-B\bar Y\), then of R, in \(2I\,dt\).

## 4. Consequence at the physical top

At the top the [chord trace](../notes/chords.md)
and the two physical equations give, in the notation there,
\[
 \boxed{\qquad
 c\int_{\mathbb S^2}\delta(n)d\omega(n)
       =\int_0^a I(t)\big(\|R\|^2+2v\cdot(\omega-Bb)\big)\,dt .
                      \qquad}                                  \tag{8}
\]
Indeed in the material
\(\partial_zY=a x+2e(A_0\cdot x)-2c\nabla N-2\mathsf Cx\)
with \(\operatorname{tr}\mathsf C=a-c\).
Pairing against \(x\chi_\Omega\) and taking the weighted trace
gives \(\operatorname{tr}(BE)-3a=2c\int\delta\).
At positive levels R has a direct geometric description:
\[
             R=-\partial_z\Delta^{-1}
                         \big(\nabla P/I+B x\rho\big).          \tag{9}
\]
This holds distributionally even at a level with more than one
gap, since \(V=-\partial_zP\). If R vanishes at a sequence of
levels tending to a, then \(\Omega\) is an ellipsoid. Indeed
the expression in parentheses is compactly supported, so its
zero vertical derivative makes it zero. The positive limiting
I is the physical integral of the section parabolas. To see
this directly, the nested gaps have no limiting excess off
\(\overline\Omega\). A noncollapsing limiting chord there would
give an interval where \(N_{zz}=a\) off the body, and a collapsing
one would give this equality at the point, both contrary to the
strict exterior inequality. At a point of an interior section
the limiting chord contains that section. It cannot extend
beyond its endpoints on almost every line by the same argument
and the vertical interval property. Dominated convergence therefore
gives the claim about I and convergence in \(L^1\) of P.

The measures \(\rho\) converge weakly to \(\chi_\Omega dx\)
by distributional convergence and positivity. Thus vanishing at such
a sequence gives \(\nabla P=-I J^{-1}x\chi_\Omega\) at the top.
The limiting P has a Lipschitz representative, is zero in the
exterior and equals a constant minus \(I x^\top J^{-1}x/2\) in
the body. This gives the ellipsoid by boundary continuity and
connectedness. The first-law inputs here are from
[vertical rigidity](../notes/vertical_first_law.md).

As an immediate sufficient test, if \(c\le0\) and the integral of
\(I v\cdot[R,U]\) is nonnegative, the body is ellipsoidal. This
holds if \(F\) is globally affine on the gaps at almost every
intermediate level, since then \(\omega=Bb\) by continuity and
the support theorem. The result cannot be applied simply by
checking affinity at the top. For aligned bodies admitting the
smooth radial lift, the cross term vanishes by reflection and
centered connected gaps on each vertical line. Indeed for fixed p
the exterior harmonic field \(N_z/z\)
lifted to dimension five decreases in the radial variable. Its
radial derivative divided by radius is harmonic in dimension seven,
nonpositive on the smooth lifted boundary by the normal formula
and zero at infinity. On \(z>0\) the derivative of \(N-tz^2/2\)
is therefore positive up to the crossing (if any) and afterwards
nonpositive and decreasing. Its even concave majorant fills the
middle interval by the maximum and agrees with it outside.

## 5. What is actually visible to the harmonic tests

Use s now as increasing outward time, with \(B_s=(J+s\,{\rm Id})^{-1}\)
and \(v_s=B_s e\). Put
\[
       X_s=-2 L F_s,\qquad Z_s=x F_s-e U_s,\qquad
                         Y_s=Z_s+2 e U_s+X_s ,
\]
where subscripts s denote the **level**, and a dot means its
derivative. Then \(\dot X_s=W_s\) in energy almost everywhere and
\(\partial_z Z_s=t x\) in the gap. For \(s>0\) let \(\mathcal Q_s\)
be the orthogonal complement of the energy closure of compactly
supported Lipschitz functions with affine vertical derivative on
the gaps at **some** larger value \(r>s\) of outward time.
These tests form a linear subspace by nesting. For \(s=0\) use
the orthogonal complement of all energy fields with affine vertical
derivative in \(\Omega\), where (1) follows by volume testing.
Then \(\mathcal Q_s\) increases with s and R belongs to it
componentwise by (1) and strict nesting. Denote the projection
onto it by \(Q_s\). In particular \(Q_s Z_r=0\) when \(r>s\),
by cutoff at infinity, and also at \(r=s\) by weak continuity.

Set \(\widetilde R_s=R_s+2v_sQ_s U_s\). Then
\[
 \begin{split}
    \widetilde R_s
       &=Q_s(W_s-B_s X_s)=B_s^{-1}Q_s (B_s X_s)^{\displaystyle\cdot},\\
    B_s Q_s X_s&=-\int_s^\infty B_r Q_s\widetilde R_r\,dr,\\
    2c\int\delta&=\int_0^\infty
                   \langle R_s,\widetilde R_s\rangle\,ds .      \tag{10}
 \end{split}
\]
The middle identity integrates the first with the projection
**frozen** using \(Q_s Q_r=Q_s\) for \(r\ge s\).
The upper endpoint limit is zero by the energy bound on F.
Bochner integrability follows by Cauchy with \(B_r\in L^2(dr)\)
and (6), since \(Q_s\) is contractive. Strong measurability of
the projections on each vector follows by monotonicity,
polarization and separability.

The vector \(\partial_z\widetilde R_s\) is componentwise harmonic
on the gaps. Indeed \(\Delta\partial_z X_s=-2\nabla F_z=0\)
there, likewise \(\Delta\partial_z W_s=\nabla V_z/I=0\), and
the part removed by \(Q_s\) has affine vertical derivative on each
gap set, with common coefficients. At zero the second physical
law gives **the exact axial cancellation**
\[
                e^\top Q_0 X_0=0,\qquad
        \int_0^\infty (B_s J e)^\top Q_0\widetilde R_s\,ds=0 .  \tag{11}
\]
since \(e^\top X_0=-2 H_{zz}\) has affine vertical derivative
there. For the second assertion multiply the middle line of (10)
at zero on the left by \(e^\top J\). The weight is
\(B_s J e=e-s v_s\), even for a fully tilted inertia matrix.
Equation (11) is an identity of energy fields. In
\[
  \|R\|^2+2v\cdot[R,U]=\|\widetilde R\|^2-2v\cdot[\widetilde R,U]
\]
only the projection of U onto the closed subspace of \(\mathcal Q_s\)
with harmonic vertical derivative can contribute. The subspace
is closed by distributional testing. It is not legitimate to
discard this last pairing just because the first field is affine
on \(\Omega\).

There is a useful positive bound with moving projections. In the
norm with matrix \(B_0\), (10) and Cauchy give
\[
 \|Q_0 X_0\|_{B_0}^2 \le \int_0^\infty\|\widetilde R_r\|^2\,dr .
\]
Diagonalize J and use
\(\int_0^\infty(j_i+r)^{-2}dr=1/j_i\) in each row. The left side
vanishes at \(c=0\) since then \(\partial_z X_0=-2\nabla H_{zz}\)
is affine. At \(c\ne0\) its vanishing would imply the Newtonian
field is affine throughout \(\Omega\).

## 6. A Fourier representation of the square

In this section write \(\eta=J_s^{1/2}\xi,\ k=|\xi|^2\), and
\(f(s,\eta)=\widehat{\rho_s}(J_s^{-1/2}\eta)\), with unitary
Fourier normalization. In the original frequency variable,
\(\widehat{\rho_s}{}^{\displaystyle\cdot}=-k\widehat P/(2I)\)
at fixed \(\xi\). Thus
\[
   \widehat R_s(\xi)
     =\frac{\xi_z}{k}
          \left(\frac{2\xi}k\,\partial_s\widehat{\rho_s}(\xi)
                                  -B_s\nabla_\xi\widehat{\rho_s}\right).
\]
Indeed the transform of \(Y\) is \(\xi_z\nabla_\xi\widehat\rho/k\).
Taking parallel and transverse parts with respect to \(\xi\)
and using \(\partial_s(J_s^{-1/2}\eta)=-B_s\xi/2\) gives
\[
 \boxed{\quad
   \|R_s\|^2=
       \frac1{\sqrt{\det J_s}}
       \int_{\mathbb R^3}\frac{\xi_z^2}k\left(
           \frac4k|\partial_s f|^2+
         |({\rm Id}-\xi\xi^\top/k)J_s^{-1/2}\nabla_\eta f|^2
                                           \right)d\eta .\quad} \tag{12}
\]
The derivative of f on the right holds \(\eta\) fixed. It follows
directly by differentiating the compactly supported measures weakly,
or testing \(\Delta(U_s-N)\) against plane waves on a common compact
window. The factors at zero frequency are interpreted almost
everywhere. Finiteness follows from the original energy fields,
without a density assumption on \(\rho_s\).
