> **Release v0.3.0 note.** Candidate proof note: the physical (aligned) statement of the positive-sector Hessian criterion.
>
> Provenance: see [SOURCES.md](../SOURCES.md). Companion notes retain the original notation: where a note writes `J` for the volume second moment matrix, the v0.3.0 summary writes `M`.

# The aligned result through a positive interval of physical Hessians

30 December 2026. I checked the variable-shift improvement of an internal companion
in [SHIFTED_DIPOLE](../notes/shifted_dipole.md). Here is
the physical statement and an independent derivation of the scalar
step. The notation of [the aligned theorem](aligned_positive_sector.md)
is used, with no new geometric regularity assumption.

**Corollary.** Let \(0<c<1/2\), \(N_z=az\) in centroid coordinates
and let \(\Omega\) lie in a ball of radius R. Define
\[
        \eta=\frac{|\Omega|}{4\pi a R^3},\qquad
        \delta=\max\left\{\frac{\eta^2}{64},
                                  \frac{\eta}{320+81\eta}\right\}.
\]
The body is an ellipsoid provided
\[
 \lambda_{\max}(\mathsf C_h)\ \le\ \frac{(1-2c)a}{2}\delta,
           \qquad \mathsf C=D^2(H_{zz}-cN)|_\Omega .             \tag{1}
\]
In particular it suffices to have the right side replaced by
\((1-2c)|\Omega|/(2688\pi R^3)\).
The restriction uses only the two horizontal entries in a horizontal
eigenframe. A single ball containing the physical domain suffices,
since by reflection its center may be projected onto the midplane and
the lift fits in the same radius. In dimension five the total charge
of that lift is \(2\pi|\Omega|/a\), from the marginal in §5 of the
linked note. The ball capacity is \(3|\mathbb S^4|R^3=8\pi^2R^3\).
This proves the formula \(0<\eta\le1\). The passage through the
Lipschitz hypothesis uses the regularity inputs stated there.

At positive regular levels use the symbols of the coordinate theorem.
Drop the index, and put
\[
 b=tC/P,\quad r=1-T/(tP),\quad \kappa=br-1,\quad \beta=V/P,
 \quad w=tS^{-1}X-bX,\quad e=D_i-\beta X,\quad v=\|w\|_2^2/P .
\]
With \(h=\langle e,SX\rangle/P\), the compact difference and
extension derivatives give
\[
 tb'=b-b^2+2t\beta b-v,\qquad
 tr'=1-r-2t\beta r-4h,\qquad
 t\kappa'=-b\kappa-rv-4bh .
\]
Thus \( (t\sum r-3t)'=2\sum\|e\|_S^2/V\), by the trace
of \(\|D_i\|_S^2\). For \(y=b-\alpha(t)>0\), subtract the
derivative of \(t\kappa/y\) in each slot. Multiplying this
subtraction by \(y^2\) gives the additional terms
\[
     [(1-b)\alpha+2t\beta b-t\alpha']\kappa
       +(1-\alpha r)v+4byh .
\]
The \(2t\beta b\kappa\) and \(4byh\) terms complete the energy
square with \(e-\beta w/y\), since
\(\langle w,Sw\rangle=tPb\kappa,\ \langle e,Sw\rangle=-Pbh\).
The remaining expression is nonnegative under
\[
   S/t\le 1/d\text{ on the centered space},\quad
    1\le\alpha<d,\qquad t\alpha'\le d^2-(2d-1)\alpha .          \tag{2}
\]
Indeed Cauchy with \(t-dS\) on \(X,tS^{-1}X\) yields
\((1-dr)v\ge d(b-d)\kappa\). Since \(r\ge1/b\), the ratio
\((1-\alpha r)/(1-dr)\ge(b-\alpha)/(b-d)\) in the nontrivial
case \(r<1/d\). The case \(r=1/d\) is supported entirely
at the endpoint of the spectrum and has \(v=\kappa=0\).

In particular \(b>d\) if \(\kappa>0\), giving strict positivity
from \((d-\alpha)(b-d)\) in that case. The quantity
\[
             t\left(\sum_i\frac{1-\alpha r_i}{b_i-\alpha}-3\right)
\]
therefore increases from zero and is positive at one unless K
is an ellipsoid. For passage through critical levels use the
same one-sided Lipschitz argument as for the coordinate theorem.
On any compact positive level interval \(b_i-\alpha\) is uniformly
positive for the choices below, and the shifted fraction is
nonincreasing in b. Zero initial limit follows from
\(0\le(1-\alpha r)/(b-\alpha)\le r\le1\).

For explicit choices write \(d=(1-\varepsilon)^{-1}\).
The kernel minimum gives (2)'s spectral hypothesis for
\(\varepsilon=\eta/8\) and alternatively
\(\varepsilon(t)=1/[8(1+(t/\eta)^{1/3})^3]\) by the two diameter
bounds in [§4](../notes/shifted_dipole.md).
In the first case \(\alpha=(1-\varepsilon^2)^{-1}\) works.
In the second take \(f=\alpha-1=(4/5t)\int_0^t\varepsilon^2\).
With \(z=(t/\eta)^{1/3}/(1+(t/\eta)^{1/3})\) this integral is
\((3\eta/64)(z^3/3-z^4/2+z^5/5)\), hence \(f\le\varepsilon/10\)
and \(f(1)\ge\eta/1600\). These imply
\(tf'+f=(4/5)\varepsilon^2\le(d-1)^2-2(d-1)f\), as required.
This yields the preliminary allowance \(\eta/(1600+\eta)\).

For (1) use the stronger
[second moment estimate in §6](../notes/shifted_dipole.md).
In the pair probability proportional to
\((h(X)-h(Y))^2d\mu(X)d\mu(Y)\) for centered h, the second
distance moment is at most
\(\sup |X|^2+(\operatorname{tr}P+2\lambda_{\max}(P))/m\)
where P is the full coordinate moment and m the charge.
For \(r_t=(m/(3|\mathbb S^4|t))^{1/3}\), coarea and isoperimetry
give \(P(t)\preceq P(1)+m r_t^2 {\rm Id}/5\).
Writing \(x=R/r_t\) and p for the length of the ball center divided
by R, the second distance moment divided by \(r_t^2\) is at most
\((1+(1+p)x)^2+3(1-p^2)x^2+7/5\le 17/5+8x^2\).
Use \(p\le1\) and \(2(1+p)x\le1+(1+p)^2x^2\).
Jensen gives \(\varepsilon\ge1/(9+32x^3)\) for the available
gap since \((17/5)^3/9^2+8^3/32^2<1\) by direct arithmetic
and Hölder. Take \(d=1+1/(8+32t/\eta)\) and
\(\alpha=1+(d-1)/10\), which gives equality in the last
part of (2). Thus \(1-1/\alpha(1)=\eta/(320+81\eta)\).
Together with the constant shift this gives \(\delta\ge\eta/336\),
using the first term if \(\eta\ge4/21\) and the second otherwise.

Finally on the top face
\[
   D_i+\lambda X_i=(Q_i+\lambda) S^{-1}X_i,\qquad
   e_i=(Q_i+\lambda)w_i,\qquad
   b_i-\lambda/(Q_i+\lambda)=\beta_i/(Q_i+\lambda)>0 .
\]
Here \(Q_i+\lambda=(V+\lambda P_i)/C_i>0\). By
\(\sum\langle D_i,SX_i\rangle=3V\) it follows directly that
\[
 \sum r_i-3=-\sum_i P_i h_i/V
       =\sum_i\frac{\kappa_i}{b_i-\lambda/(Q_i+\lambda)}.
\]
Only horizontal terms can have \(\kappa_i>0\), since the exact
first law gives \(e_i=0\) on the vertical triple. In those two
directions \(Q_i=-\mathsf C_i/c\),
\(\lambda=(1-2c)a/(2c)\), so (1) gives
\(\alpha(1)\ge\lambda/(Q_i+\lambda)\). The shifted quantity at
one is nonpositive, proving the claim.

The pressure-only limitation is substantial. See
[the relaxed branches](../notes/clamped_branch.md).
The argument uses the first law to suppress three possible losses.
Removing the sign bound in general needs more information than
the clamped equation alone.
