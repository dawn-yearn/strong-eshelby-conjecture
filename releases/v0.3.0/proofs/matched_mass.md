> **Release v0.3.0 note.** Derived identities: mass surplus and focal average of the field-matched ellipsoid.
>
> Provenance: see [SOURCES.md](../SOURCES.md). Companion notes retain the original notation: where a note writes `J` for the volume second moment matrix, the v0.3.0 summary writes `M`.

# How much mass is needed to match the second field?

30 December 2026. This connects [Song's matching construction](../notes/song_comparison.md),
its [extension to zero](field_matching_zero.md), the
[clock inequality](dual_clock.md) and the earlier [probability
gap](../notes/probability_gap.md). It distinguishes
the two different reference ellipsoids. All masses below are
relative to the mass of the physical body. No shape regularity
is imposed beyond the project hypotheses.

Let \(c\le0\), \(\mu=1_\Omega/V\) centered with covariance J.
Use the operator \(W=-\partial_{ee}\Delta^{-2}+c\Delta^{-1}\)
without the positive normalization \(1/(1-c)\). Write
\[
 {\cal K}(\rho)=\int W\rho\,d\rho,\qquad
  W\mu=Q=q-x^\top Cx/2\quad\hbox{in }\Omega.
\]
For positive definite L, denote by \(\nu_L\) the uniform
probability on the ellipsoid \(E_L=(5L)^{1/2}B_1\) and set
\(K_L={\cal K}(\nu_L),\
W\nu_L=Q_L+\phi_L\),
where \(Q_L=q_L-x^\top C_L x/2\) is its interior polynomial
and \(\phi_L\ge0\) everywhere. Let \(m\nu_L\) be the unique
field match, so \(Q=mQ_L\). Explicitly, if the unit-density
body was matched by \(\theta 1_{E_*}\), then \(E_*=E_L\)
and \(m=\theta |E_*|/V\).

## 1. The mass surplus

A first consequence of matching is
\[
  C_L:(J-L)=0,\qquad {\cal K}(\mu)=m K_L .
\]
Indeed the virial gives \(q=5{\cal K}(\mu)/4=5C:J/2\),
and similarly for L. The same relation gives
\(\int Q_L\,d\mu=K_L\).

We obtain a decomposition into nonnegative terms,
\[
 \boxed{\quad
 (m-1)K_L={\cal K}(\mu-\nu_L)+2\int\phi_L\,d\mu
           ={\cal K}(\mu-\nu_J)+2\int\phi_J\,d\mu+(K_J-K_L).
 \quad}                                                          \tag{1}
\]
For the first equality expand the quadratic form using the
preceding integral. Use the matched covariance to expand the
second expression. Finally \(K_J-K_L\ge0\) by the same expansion
with \(\nu_J\) in place of \(\mu\) and the comparison with L.
This last difference vanishes only for \(J=L\). In all these
proofs strict positivity of the symbol a.e. is enough, including
the axial weight at zero. In particular
\[
               m>1\quad\text{for every nonellipsoid}.
\]
Neither containment nor an a priori comparison of the actual
and matched densities is needed. A single equation for mass
would therefore suffice to finish the nonpositive range, if an
independent reason for \(m\le1\) were available.

Even the volume-independent statement
\(m\ge1+\delta_\kappa\) holds for nonellipsoidal solutions at
bounded covariance condition \(\kappa\). Indeed normalize
\(\operatorname{tr}(5J)=3\). By the chord result it suffices to
use \(-1<c\le0\). The nonpositive probability gap lower bounds
\({\cal K}(\mu-\nu_J)\), and the same proof bounds
\(K_L\le K_J\) above uniformly. This gap is nonconstructive.
Both m and the covariance condition are invariant under dilation.

## 2. Interpreting it in two ways

At \(c=0\), (1) and (5) of the dual clock give the exact relation
\[
   (m-1)K_L= K_J-K_L+
              \int_0^\infty\big(t(s)-e^\top M_{J_s}e\big)ds .    \tag{2}
\]

For general \(c\le0\) the right side of (2) has the additional
term \((-c)(\|\nabla N_\mu\|_2^2-\|\nabla N_{\nu_J}\|_2^2)\),
again nonnegative by the weight-one comparison. On the other
hand matching the trace gives
\[
       a_\mu-c/V=m(a_L-c/|E_L|),\qquad a_L=e^\top M_L e .
\]
Thus for a nonellipsoid at zero the initial value and integral
of the positive clock excess \(h(s)=t(s)-e^\top M_{J_s}e\)
are linked by
\[
      h(0)-\frac{a_L}{K_L}\int_0^\infty h(s)\,ds
                       =\frac{a_L}{K_L}K_J-a_J .                \tag{3}
\]
The right side compares *different* ellipsoids. It cannot simply
be set equal to zero.

For all the nonpositive parameters put \(\Phi=W\mu-Q\).
Reciprocity and (1) give
\[
  -\int\Phi\,d\nu_L
    =(m-1)K_L-\int\phi_L\,d\mu
    =\tfrac12\left((m-1)K_L+{\cal K}(\mu-\nu_L)\right).
\]
Since \(\Delta\Phi\ge0\) by the vertical law, the same lower
bound holds for the negative average on every inner confocal
member and on its focal probability by continuity. In particular
a nonellipsoid must have a **negative focal average** at most
\(-\tfrac12 (m-1)K_L\), strengthening the statement that some
focal point has to be missing. The confocal averaging step is
[the earlier elementary formula](../notes/focal_covariance.md).
On the normalized compact covariance class the negative magnitude
is bounded away from zero by (1) and the same probability gap.
This sign is for the unknown body's excess on the focal measure,
not for the matched ellipsoid's own excess.
