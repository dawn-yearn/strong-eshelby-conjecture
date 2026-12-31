# Questions for an independent reader

*Release v0.3.0 draft, 31 December 2026.*

The most efficient way to check this draft is to attack the following five
points. Each is a single displayed step or a short chain; a counterexample or
a missing hypothesis at any of them is a decisive, welcome outcome.

## Q1. Endpoint limits of the flow (Section 5 of the main note)

In [proofs/arbitrary_tilt_inertia.md](proofs/arbitrary_tilt_inertia.md) §5
and [proofs/flow_square.md](proofs/flow_square.md) §4:
does \(\Phi(t)\to0\) as \(t\downarrow0\), is \(g_s\to0\) as \(s\downarrow0\),
and is \(R_s\) outlined at the physical top enough to conclude the ellipsoid?
Specifically:

* Are \(G\to0\), \(Q(0)=d(0)f_z(0)\) and \(0\le Q_s\le C(1+s)^{-1/2}\)
  correct without any extra smoothness of the free boundary?
* In §4 of the flow note, the passage from "\(R\) vanishes at a sequence of
  levels tending to \(a\)" to "\(\Omega\) is an ellipsoid" uses the limiting
  parabola \(P\), weak convergence of \(\rho_t\) and boundary continuity.
  Check the step "the limiting \(P\) equals a constant minus
  \(I x^\top M^{-1}x/2\)".

## Q2. The static energy identity (Proposition 6.1 and its sources)

Verify [proofs/static_bv_energy.md](proofs/static_bv_energy.md):

* the jump constraint (5) \(\Delta P\,\Delta\mathbf a+\Delta V\,\Delta\mathbf b=0\)
  obtained by opposite one-sided temporal smoothing;
* the reduction (6)–(7): on a refined parent the difference quotient
  \(\Delta\mathbf b/\Delta P\) is constant in height, so
  \(\Delta\mathbf g^\phi=w\,\Delta D^\phi\);
* the measure identity (10) and the factor \(1/3\) relating the vertical
  energy to \(\int(P^-+P^+)\) on the positive measure \(dt\,d\rho_t\).

This is the technical heart of the replacement for the moving-trial energy.
An error here propagates to both (6.1) and (6.2) of the main note.

## Q3. The scalar decomposition and its equality case (Section 7)

In [proofs/arbitrary_tilt_inertia.md](proofs/arbitrary_tilt_inertia.md) §7–8
and [proofs/sector_audit.md](proofs/sector_audit.md) §3:

* the completion of squares (7.3) and the claim that equality in (7.4)
  forces either \(Q(0)=0\) or a contradiction with \(g_s\to0\);
* the endpoint inclusion: does (8.1)–(8.2) really give \(T>0\) at
  \(j_+/j_-=7+4\sqrt3\)?
* the summary assertion that the strict inequality (2.1) uses only the first
  law while the second law enters only through (5.3) and the sign of \(c\).

## Q4. Field matching at \(c=0\) (the rank-two exclusion)

In [proofs/field_matching_zero.md](proofs/field_matching_zero.md) §2:

* the variational claims for the minimisation of \(J(D)\) over \(D\succeq0\)
  at \(t=0\) and rank \(D=2\): \(\Pi Q\Pi=\Pi Z\Pi\), \(Qb=Q_{bb}b\),
  \(Z_{bb}=\operatorname{tr}(\Pi Z\Pi)\);
* the pairing of \(\mathcal T((b\cdot x)\chi)\) against \((b\cdot x)\chi\)
  with the identity \(N_{ee}=\operatorname{tr}Q\) at \(c=0\), which produces
  the strict inequality \(2Q_{bb}<\operatorname{tr}Q\);
* the uniqueness of the matched ellipsoid and density (§2, scaling of
  \(D\)) and the use of the uniform exterior ball (§4, from
  [notes/exterior_escape.md](notes/exterior_escape.md)).

## Q5. The global bridge constants (non-effective sector)

In [proofs/global_bridge.md](proofs/global_bridge.md) §§2–4:

* the uniform support and slope bounds for \(c/V\to0\);
* the absorption step comparing laws at the same small \(t\) with an
  initial \(C^2\) distance \(D\) (`d_2(\sigma_S,\nu_*)\le C t(S)D`);
* the compactness statement in §5 that the operator produces a contradiction
  with the through-zero probability gap.

## Other checkable items

* [nested_criterion.md](proofs/nested_criterion.md) §4: is the abstract
  negative path valid for every \(\Lambda>4\)? If yes, any improvement of the
  uniform threshold needs information beyond those identities.
* [field_matching_zero.md](proofs/field_matching_zero.md) §1: the power
  \(\epsilon(s/a)^5\) and the claim that both constants are independent of
  the nonpositive load.
* [aligned_shifted_hessian.md](proofs/aligned_shifted_hessian.md) (1): the
  constant \((1-2c)|\Omega|/(2688\pi R^3)\) and its hypotheses.
* [variance_certificate.md](proofs/variance_certificate.md) (1), (7).
