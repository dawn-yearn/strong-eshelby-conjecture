> **Release v0.3.0 note.** Candidate proof note: quantitative bridge from the residual energy to weak isolation, opening a non-effective sector around the closed criterion.
>
> Provenance: see [SOURCES.md](../SOURCES.md). Companion notes retain the original notation: where a note writes `J` for the volume second moment matrix, the v0.3.0 summary writes `M`.

# From the joint envelope residual to weak ellipsoid isolation

30 December 2026. The [directional criterion](nested_criterion.md)
uses only one trace from the physical laws. Here that comparison
can be combined with the earlier probability gap to obtain an
**open** rigidity region including small positive load relative
to the material volume. The essential bridge is the vertical primitive
of a test for the moving measures. It identifies
the common limit from the far end of the flow, with no uniform
Lipschitz character or lower bound on volume. This is a project
proof with explicit dependencies on earlier local isolation.
The first-law compactness statements below do not need the
local isolation result.

## 1. Normalization and main consequence

Fix the volume centroid at zero, \(\mu=\chi_\Omega/V\),
\(V=|\Omega|,\ J=\int xx^\top d\mu,\ \operatorname{tr}(5J)=3\)
by scalar dilation. Use \(J\) for the **probability covariance**.
We use the ordinary physical c throughout, in particular the
dimensionless ratio \(c/V\) below refers to this normalization.
Let \(\mathcal S\) be the set of pairs \((J,e)\) with J positive
definite and e unit that satisfy (1) of
[the nested comparison](nested_criterion.md), endpoints included.

**Consequence.** For any compact subset of \(\mathcal S\) there
are a neighborhood of it and a number \(\epsilon>0\) such that
every two-law body with \((J,e)\) in that neighborhood and
\(c/V\le\epsilon\) is an ellipsoid. In particular there exists
\(\epsilon_0>0\) such that
\[
   \boxed{\quad
     \operatorname{cond}J\le7+4\sqrt3+\epsilon_0,\qquad
      c\le\epsilon_0 V\quad\Longrightarrow\quad
                    \Omega\ \hbox{is an ellipsoid}.\quad}        \tag{1}
\]

The positive side is **volume dependent**. We prove no universal
positive interval, even at fixed covariance condition. On the
nonpositive side the earlier closed criterion has a shorter
proof and requires no local probability gap.

All envelope quantities are now in mass-one units. In
[the physical flow](flow_square.md), divide \(N,U,F,t,a,\rho\)
and the outward clock s and the physical inertia by V,
evaluating at the corresponding level. I and the section
parabola are unchanged. The energy fields W and R are unchanged,
the scalar trial \(\psi\) is divided by V and Q by \(V^2\).
The formula for the trace difference in these units is
\[
               T=\frac{2c}{V}\int\delta(n)d\omega(n).            \tag{2}
\]
The geometrical \(\delta\) is still the original unscaled
[chord deficit](../notes/chords.md). All square
identities and (2)–(4) of [the sector](archived_inertia_criterion.md)
hold unchanged in the new variables. The change follows also
by homogeneity in the source mass.

## 2. Uniform estimates

Work with a sequence of nonellipsoidal physical solutions for
which \(J\) stays in a compact positive definite set and
\(\limsup c/V\le0\). The same estimates apply on a subsequence
with c nonpositive or positive and \(c/V\to0\).
We need a common support ball and a uniform upper bound for a.
Here is a direct justification, following the beginning of the
[probability gap](../notes/probability_gap.md).
Write \(W_*=-H_{ee}+cN=q_0-x^\top C x/2\) inside, with potentials
of \(\mu\), \(z_\xi=\widehat\xi\cdot e\) for the unit frequency
direction, and \(w=z_\xi^2-c\). Use the unitary Fourier transform.

The virial identity and interior Hessian average give
\[
 \int W_*\,d\mu=2C:J=\int w|\widehat\mu|^2/|\xi|^2\,d\xi,\quad
 q_0=\tfrac52 C:J,\quad
 C=\int w\,\widehat\xi\widehat\xi^\top|\widehat\mu|^2\,d\xi,\quad
 \operatorname{tr}C=a-c/V .
\]
The first two use the symmetric kernel of degree minus one
and the affine gradient. Put
\(C_+=C+c_+\int\widehat\xi\widehat\xi^\top|\widehat\mu|^2\),
where \(c_+=\max(c,0)\). This matrix has a uniform positive
lower bound by \(z_\xi^2\) on a fixed ball of low frequencies,
using the bounded second moment and mass one. Also
\(\|C-C_+\|\le c_+/V=o(1)\) by Plancherel. The chord theorem
gives \(-1<c<1/2\) on this sequence. For a fixed large L,
\[
     2\lambda_{\min}(J)\operatorname{tr}C_+
       \le O(1)c_+/V+O(L)+L^{-2}\operatorname{tr}C_+ .
\]
Indeed discard the negative frequency weight, split into low
and high frequencies and bound the transform by the mass.
This bounds \(\operatorname{tr}C_+\ge a\) and \(q_0\).
On the other hand \(W_*\ge-c_+\,O(V^{-1/3})\) everywhere
by the nonnegative kernel of \(-H_{ee}\) and the pointwise
bound on the Newtonian field of the uniform probability,
obtained by splitting at \(V^{1/3}\). The volume is bounded
by the normalized second moment, for example half the mass
lies in a fixed ball. The quadratic and \(C\succcurlyeq c_* I\)
now bound the support uniformly. The origin of the affine
first field is fixed by the odd kernel and the centroid.

The remaining estimates need only the first law, the support
and a bounds, and compact positive covariance. The gap radius
is at most \(C t^{-1/3}\) and \(s(t)\le C t^{-2/3}\), uniformly.
For a long chord use a point in its middle half with height
comparable to its length. The exterior monopole bound there
bounds t times the squared length. Bounded length is harmless,
and a gap must meet either the fixed near region or the region
where the exterior vertical second derivative exceeds t.
These arguments use only the far-field bounds, even if the
top density is unbounded along the sequence.
The estimate on s follows by the second moments of the positive
measure in that ball. The relation \(s(t)\to\infty\) at zero
follows as in [the variance proof](../notes/envelope_variance.md)
or from §3. In particular
\[
 0\le Q_s=\int_0^{t(s)} d(u)\,du-A_s/2
       \le C\,t(s)^{1/3}\le C'(1+s)^{-1/2}.                    \tag{3}
\]
Here \(A_s=\|\nabla U_s\|^2\), \(d=1/(e^\top B_s e)\),
and \(d(u)\) in an inward integral means the value at
\(s=s(u)\). Also \(A_s\le C(1+s)^{-1/2}\).
On bounded s intervals Y is uniformly bounded in energy
by (2) of [the flow](flow_square.md), since \(F_s\)
is a component of \(\nabla U_s\) and \(tJ_s\) is bounded.

One more consequence of the [static energy](static_bv_energy.md)
is
\[
  d-A'/3\ge0,\qquad -d/2\le Q'\le d,                           \tag{4}
\]
where primes in (4) are in t. Indeed use static increments
\(G^z-\ell\cdot G^p\) with deterministic instantaneous coefficients
as in [the stopped Gram calculation](../notes/stopped_gram.md).
Their norm density is the first expression. Use \(A'\ge0\)
and \(Q'=d-A'/2\).

## 3. Vanishing physical residual forces an ellipsoidal weak limit

Independently of the second law, under the just stated uniform
bounds we claim
\[
 \boxed{\qquad
       \int_0^\infty\|R_s\|^2\,ds\ \longrightarrow0
       \quad\Longrightarrow\quad W_1(\mu,\nu_J)\to0 ,
       \qquad}                                                 \tag{5}
\]
where \(\nu_J\) is the uniform probability on
\((5J)^{1/2} B_1\). First identify the far endpoint uniformly.

Rotate the axis to the same e along a sequence. For \(t\to0\)
scale space by \(t^{1/3}\), so the scaled potential
\(t^{-1/3}U_t(t^{-1/3}x)\) is the vertical majorant at
parameter **one** of the similarly scaled N. The source of
the latter has mass one in a ball of radius \(O(t^{1/3})\).
The potentials before taking the majorant converge uniformly
off any ball about zero to \(-1/(4\pi|x|)\). This follows
by estimating the kernel gradient there. At zero their depths
need not be uniformly bounded.

The majorant of the monopole is the potential of the uniform
ball of radius \(r_*=(4\pi)^{-1/3}\) and density three. It is
\(|x|^2/2-3r_*^2/2\) inside, the monopole outside. The first
derivatives match, the outside vertical second derivative is
at most one, and the interior subtracted function is the straight
chord joining its endpoint contacts on each crossing line.
The scaled majorants converge uniformly to this one. For the
upper bound, add a small positive constant to the limiting
majorant. It dominates on the outside of a small ball by uniform
convergence, and inside it by
\(-N_{\rm scaled}(x)\ge1/(4\pi(|x|+O(t^{1/3})))\).
For the lower bound use the exact sphere contact chords on
crossing lines inside the ball of radius \(r_*\), and the
scaled obstacle elsewhere. Thus the scaled measures converge
weakly by distributional convergence of the Laplacians, with
common compact support by §2. Their covariances
\(t^{2/3}J_s\) converge to \(r_*^2\,\mathrm{Id}/5\).
Consequently the measures pushed forward by \(J_s^{-1/2}\)
converge to the uniform probability \(\nu_*\) on the ball of
radius \(\sqrt5\), uniformly in this class as \(s\to\infty\).
Indeed \(t(s)\to0\) uniformly by the radius bound.
These estimates also show a common bound \(C\sqrt{1+s}\)
for the support radius of the gaps at every s.

Here is a direct test proof of (5), suggested in the independent
review in place of using only the parallel summand in the Fourier
formula. In fact it proves, writing
\({\cal E}=\int_0^\infty\|R_s\|^2\,ds\),
\[
                    W_1(\mu,\nu_J)\le C {\cal E}^{1/4}.         \tag{6}
\]
Constants in this section depend only on the fixed bounds above.
They are uniform in volume. Take \(\varphi\) smooth on a fixed
ball containing the normalized supports, extending to a larger
ball, and put \(h_s(x)=\varphi(J_s^{-1/2}x)\). With
\({\bf X}_s=\nabla P/I+B_s x\rho_s\), the outward time change
and \(\Delta U_s=\rho_s\) give
\[
 \frac{d}{ds}\int h_s\,d\rho_s
  =-\tfrac12\langle{\bf X}_s,\nabla h_s\rangle
  =\tfrac12\sum_i [R_{s,i},g_{s,i}],\qquad
 g_{s,i}=\chi_s(x)\int_0^z\partial_i h_s(p,y)\,dy .             \tag{7}
\]
Take a cutoff \(\chi_s\) equal to one on a neighborhood of
the gaps, supported on twice a bounding ball of radius
\(C\sqrt{1+s}\), with the reciprocal gradient bound.
The second equality uses (9) of
[the flow](flow_square.md) in distributions. The first follows
from \(\dot\rho_s=\Delta P/(2I)\) and
\(\dot h_s=-B_s x\cdot\nabla h_s/2\). It holds for absolutely
continuous integrals on compact s intervals by the mass and
compact support bounds, or by taking differences before the
change of time. In particular the absence of spatial smoothness
of P across split columns is harmless.

In (7), \(|\nabla g_{s,i}|\le C(1+s)^{-1/2}\|\varphi\|_{C^2}\),
so its energy norm is at most
\(C(1+s)^{1/4}\|\varphi\|_{C^2}\). Write \(d_2\) for the supremum
over tests of \(C^2\) norm at most one on the whole space.
Smooth tests suffice by convolution. Denote the pushforward of
\(\rho_s\) by \(J_s^{-1/2}\) by \(\sigma_s\). Cauchy gives
\[
 d_2(\sigma_0,\sigma_S)\le C(1+S)^{3/4}\sqrt{\mathcal E}.
                                                                    \tag{8}
\]
This and the uniform far limit already imply (5).

**Absorption at a finite level.** The independent review suggested
retaining the error of the initial distribution even in the
far comparison. Here are details. Compare to \(\nu_J\) at the
same small **t**, not at the same s. For this reference the
normalized law is exactly \(\nu_*\) at every level. Indeed the
ellipsoidal probabilities \(\nu_{J+s\,\mathrm{Id}}\), of density
\(d_s^*\) on \(x^\top B_s x<5\), satisfy
\[
 \partial_s\nu_{J+s\,\mathrm{Id}}
  =-\operatorname{div}(B_s x\nu_{J+s\,\mathrm{Id}})/2
  =\Delta\{d_s^*(5-x^\top B_s x)_+/4\}.
\]
The first equality follows from linear transport and the second
by taking one weak gradient first. Thus their Newtonian potentials
increase, with exact equality to the original outside the
current ellipsoid. The interior vertical curvature t decreases
strictly to zero, with derivative \(-d_s^* e^\top B_s e/2\)
by the displayed identity and limit by scaling or the bounded
density tending to zero. The classical ellipsoid formula gives
constant interior curvature and exterior curvature at most t
by the boundary jump and maximum principle. The endpoint
chords now identify this potential as exactly the majorant.
Initial reference curvature is uniformly positive by compactness.

Put \(D=d_2(\sigma_0,\nu_*)\). In the scaled comparison above,
on \(|x|\ge r_0\) for a sufficiently small **fixed** \(r_0>0\),
the original scaled potentials differ by at most \(C t D\).
To see this, expand the kernel \(-1/(4\pi|x-t^{1/3}J^{1/2}y|)\)
through degree two in y. Both whitened laws have mean zero
and covariance identity. On their common bounding ball the
remainder has \(C^2_y\) norm \(O(t)\), also after multiplying
by a fixed smooth cutoff equal to one there. On \(|x|\le r_0\)
each obstacle is strictly below both majorants, by the depth
estimate and uniform convergence above. Consequently adding
\(CtD\) to either scaled majorant makes it admissible for the
other problem everywhere. Their uniform distance is at most
\(CtD\).

Taking distributional Laplacians and testing with a common
compact cutoff gives distance at most \(CtD\) in \(d_2\) for
the two scaled probability laws. Coordinate quadratics on the
same compact set yield an \(O(tD)\) difference of their covariance
matrices, uniformly positive definite by the monopole limit.
Applying inverse square roots to the two laws therefore preserves
this bound up to a fixed constant. As one normalized law is
exactly \(\nu_*\), this proves
\[
                  d_2(\sigma_S,\nu_*)\le C t(S)D .
\]
Choose S large but fixed so the last factor \(C t(S)\le1/2\).
Together with (8) this yields \(D\le C\sqrt{\mathcal E}\).
For bounded supports, mollifying a unit Lipschitz test after
subtracting a constant and cutting it off costs \(O(\eta)\)
and gives \(C^2\) norm \(O(1/\eta)\) for \(0<\eta<1\).
Optimizing and undoing the bounded linear map proves (6),
including the trivial large-energy range.

## 4. A second coercive residual

Use the scalar \(\psi_s\), vector f and the notation in
[the sector proof](archived_inertia_criterion.md) with s outward. For any
constant \(\beta\), define
\[
 Z_s=R_s-(\beta J-\mathrm{Id})v_s\psi_s,\qquad
 {\cal D}_\beta=\int_0^\infty\|Z_s\|^2ds,\qquad
 g_\beta=|(\mathrm{Id}-\beta J)v_s|^2-2\beta v_s^\top Jv_s .
\]
There is an exact identity
\[
                    T={\cal D}_\beta-\int_0^\infty g_\beta Q_s\,ds .
                                                                   \tag{9}
\]
Indeed the extra linear term in the expansion is
\(2\beta (Je)\cdot\int_0^\infty\dot f_s ds=0\), since
\(e^\top J f_0=0\), \(f_\infty=0\).
Here \(J_s\dot f_s=G_s-v_sQ_s,\ G_s=[R_s,\psi_s]\)
and \(e^\top J_s f_s=0\).

**Claim.** With the uniform bounds of §§2–3, if the triples
\((J,e,\beta)\) converge to a finite triple with
\(u=2e-\beta Je\ne0\) at the limit and
\(\mathcal D_\beta\to0\), then \(\mathcal E\to0\).
We need only compactness, not an explicit modulus.

First \(Q_s\) has a subsequence converging locally uniformly to
a continuous function \(Q_*(s)\). Indeed, on every compact
s interval \([0,S]\), for \(0\le s_1\le s_2\le S\),
\[
 2(t(s_1)-t(s_2))
    =\int_{s_1}^{s_2}\|W_s\|^2ds
    \le C_S(s_2-s_1)+3\mathcal D_\beta .
\]

This uses \(W=Z+(\beta J-\mathrm{Id})v\psi+B_sY\),
\(\|W\|^2=1/I\), the time change and (3). Thus (4) gives
asymptotic equicontinuity. The inverse change of variable is
locally absolutely continuous up to \(s=0\) for each individual
body since the limiting I is positive there. This argument
requires no common lower bound on I.

Now write \(b_s=e^\top B_s u,\ h_s=[Z_s,\psi_s]\).
By (3), \(h_s\to0\) in \(L^2(ds)\). The vector equation
\(J_s\dot f_s=-B_su Q_s+h_s\) and the constraint give
\[
     \dot f_z=\dot b_s Q_s+v_s^\top h_s,\qquad
     f_z=b_s Q_s-e^\top h_s .
\]
Taking distributions in the limit gives
\(b_*\dot Q_*=0\). The rational function \(b_*\) cannot vanish
identically. In the distinct eigenspaces of the limiting J
its residues are \((2-\beta j)|\Pi_j e|^2\). If they all vanish,
\(u=0\). Thus only finitely many zeros are possible and continuity
makes \(Q_*\) constant, necessarily zero by (3). Dominated
convergence gives \(\int |(\beta J-\mathrm{Id})v_s|^2 Q_s ds\to0\).
The triangle inequality proves the claim, first on the extracted
subsequence, hence on the whole sequence.

This step uses an actual PDE restriction through the speed of t.
In the relaxed path problem the arbitrarily fast initial ramp is
precisely what the bound on the speed excludes.

## 5. Opening the sector

If the stated neighborhood failed, take nonellipsoidal solutions
with \(c/V\le1/n\) and data converging to a pair in \(\mathcal S\).
Use **one** multiplier \(\beta=bp_*\) admissible for the limit in
[the nested comparison](nested_criterion.md). When e is an
eigenvector of the limiting J choose \(b=1\). Thus \(u_*\ne0\)
in all cases. The sequence is under the bounds of §2.
Write \(m(s)=\min_{0\le r\le s}Q_r\) separately for each body.
Formula (4) in the nested comparison gives
\[
 T\ \ge\
       6\beta\int v_s^\top Jv_s(Q_s-m(s))\,ds
                       -\int g_\beta(s)m(s)\,ds.                \tag{10}
\]
The limiting kernel \(g_*\) has nonpositive integral over every
initial interval by the secant argument there. Thus
\(\int g_* m\le0\) for **each** such m. The kernels converge in
\(L^1(ds)\) by compact positive definiteness, and (3) bounds m.
Consequently \(\int g_\beta m\le o(1)\).
By (2), \(T\le 2/n\) since \(0\le\delta\le1\) with probability area.
Thus (10) forces
\(\int v_s^\top Jv_s(Q_s-m(s))\,ds\to0\). As
\(|g_\beta|\le C v_s^\top Jv_s\), (9) now implies
\(\mathcal D_\beta\to0\). Sections 3–4 give \(W_1(\mu,\nu_J)\to0\).

This contradicts the [through-zero probability gap, (1)](../notes/positive_annulus.md)
using the [nonpositive gap](../notes/probability_gap.md)
on the negative side. The hypotheses there hold since J is
uniformly nondegenerate, the dilation and centering are identical,
and \(-1<c\le V/n\) with bounded V.

Finally \(\operatorname{cond}J\le7+4\sqrt3\) implies admissibility
by choosing \(\beta\) with \(2-\sqrt3\le\beta j_i\le2+\sqrt3\)
for every eigenvalue. After the trace normalization these pairs
form a compact subset of \(\mathcal S\). Compactness also puts
all pairs with condition at most \(7+4\sqrt3+\epsilon_0\)
in the resulting neighborhood for sufficiently small
\(\epsilon_0>0\). This proves (1).

**Scope.** The result uses two separate sources of rigidity.
The global identity drives the weak distance to zero on a would-be
escaping sequence. The earlier probability gap supplies exact
isolation only after that step. Neither gives that implication at
an arbitrary fixed nondegenerate oblique pair outside the sector.
The constants in the opening are not effective here. The closed
criterion for \(c\le0\) does not rely on the through-zero gap.
See also the [independent analysis](../notes/open_sector.md).
