> **Release v0.3.0 note.** Internal audit note: spatial curl rules out exact plateau paths.
>
> Provenance: see [SOURCES.md](../SOURCES.md). Companion notes retain the original notation: where a note writes `J` for the volume second moment matrix, the v0.3.0 summary writes `M`.

# A spatial obstruction to the constant part of the nested witness

30 December 2026. I checked the signs and coefficients of
[nested_certificate.md](../proofs/nested_criterion.md),
SHA-256 prefix 167CDBC0. In (5) the concave secant is multiplied
by \(e_i^2g_i/j_i\), which gives the desired cumulative integral.
The two endpoint coefficients use
\(e^\top J^{-2}e=p^2(1+k)\) and \(e^\top Je=\Lambda/p\).
The equality argument uses \(G_0=0\) and the strict positivity
of \(v_s^\top Jv_s\) at every finite s. The example in §4 is
valid in the stated abstract relaxation. In that example,
\(\dot w(0)=f(0)-v_0\) because
\(f=(H^{-1}w_h,0)+y v\). The limiting term
\(w_*^\top B_0 w_*=p+1/\kappa\) follows by the block inverse.
The example cannot be realized **exactly** by physical fields
even on the open, constant middle part. This note proves that
last assertion using a spatial curl identity. It does not rule
out approximation or supply a uniform positive gap.

## 1. A distributional identity

Use outward time s and its corresponding inward time t,
\(\dot t=-1/(2I)\), \(J_s=J+s\,\mathrm{Id}\),
\(B_s=J_s^{-1}\), \(v_s=B_s e\).
Write \(X=-2\nabla\Delta^{-1}F,\ W=\dot X\) as in the
[physical flow](../proofs/flow_square.md).
Use \(Z,L\) of [SECTOR_AUDIT](../proofs/sector_audit.md), and define
\[
  \mathcal P=(p F,3Z-2L),\qquad
  L^*=R+2v\psi=W-B(X+\mathcal P).
\]
Here p is horizontal position, and the scalar L in \(\mathcal P\)
is distinct from the vector \(L^*\). Indeed
\(3Z-2L=zF+U-2\psi\). Spatial curl commutes with time
differentiation, and W is a gradient. Using \(\dot B=-B^2\)
gives
\[
 \boxed{\qquad
     \operatorname{curl}(B\dot{\mathcal P})
        =-\operatorname{curl}(\dot L^*+B L^*) .
       \qquad}                                                \tag{1}
\]
This holds in space-time distributions on any compact interior
s window. In fact
\(\dot L^*=\dot W-B L^*-B\dot{\mathcal P}\).
All fields are locally integrable and the dots of \(\mathcal P\)
are ordinary a.e. derivatives as locally bounded scalar functions
of time and space. One need not differentiate W in the energy norm.

## 2. Consequence of an exact constant interval

Suppose on an open interior time interval
\[
      \psi_s=\psi_*,\qquad Q_s=Q_*>0,\qquad w_s=w_*,
           \qquad R_s=G_s\psi_s/Q_s
\]
as in the constant middle part of §4 of the nested witness.
Since \(f_s=B_s w_*\) and \(G_s=J_s\dot f_s+v_s Q_*\),
one has \(L_s^*=B_s(3e-w_*/Q_*)\psi_*\).
The right hand side of (1) vanishes. Also
\[
    \dot{\mathcal P}=\dot t(xV-eP)
           =\frac1{2I}\partial_z(xP),
\]
using \(V=-P_z,\ \dot\psi=0\). Thus for almost every level
in the interval,
\[
         \operatorname{curl}(B_s x P)=0.                       \tag{2}
\]
Indeed its z derivative vanishes, and the distribution has
bounded spatial support. A countable dense family of spatial
test functions suffices to pass from the space-time identity
to almost every level. At the same levels
\((\ell\cdot p-m)V=0\) a.e. by \(\dot\psi=0\), so almost
every vertical line has at most one gap and its midpoint is
\(\ell\cdot p\).

## 3. The gap and its first field

At one such level use \(y=B_s^{1/2}x\).
The one-form with vector \(B_s x P\) becomes
\(P(B_s^{-1/2}y)\,y\cdot dy\), so (2) says all infinitesimal
rotations of its scalar factor vanish distributionally.
The factor is therefore invariant under rotations, as can be
seen by differentiating rotated test functions along each of
the coordinate-plane rotation groups. Thus
\(P(x)=\Phi(x^\top B_s x)\) a.e. for a nonnegative measurable
function \(\Phi\).

Write
\[
      x^\top B_s x=p^\top H^{-1}p+(z-\ell\cdot p)^2/d
                   =\sigma_0(p)+(z-\ell\cdot p)^2/d .
\]
On almost every fixed vertical line the gap parabola gives
\(\Phi(\sigma)=\frac d2(c(p)-\sigma)_+\) for almost every
\(\sigma>\sigma_0(p)\), with \(c(p)=\sigma_0(p)+h(p)^2/d\)
and \(h=0\) on empty lines. Choose good p tending to zero.
The factor is nonzero on a set of positive measure away from
zero since \(\int P>0\). For all sufficiently small such p
the displayed formulas must therefore have the same positive
threshold c. It follows that
\[
      P(x)=\tfrac d2(c-x^\top B_s x)_+
\]
a.e. Hence \(D_t\) agrees in volume with the ellipsoid
\(E=\{x:x^\top B_s x<c\}\), and they have the same closure
by openness. In particular \(\rho_t\) is supported in
\(\overline E\).

To see that \(F_t\) is affine on the gaps, take the first
field \(\widetilde F\) of a constant positive density on E
with vertical slope t. This uses the classical Newtonian
formula inside an ellipsoid, with strictly positive axial
coefficient. The coefficient is unchanged under a dilation
of the ellipsoid with the same density. We have
\[
 [F_t,\widetilde F]=t\,\widetilde M
                    =\|\widetilde F\|^2,
\]
by testing the bounded density \(\widetilde\rho\) of total
mass \(\widetilde M\) against \(\partial_z F_t=t\) a.e. in E.
On the other hand enlarge E by a factor \(1+\epsilon\) at
the same density. Its first field is affine with slope t in
a neighborhood of \(\operatorname{supp}\rho_t\). Testing
against \(\rho_t\) and then taking the limit gives
\[
 [F_t,\widetilde F]=t|\Omega|=\|F_t\|^2 .
\]
The enlarged fields converge in energy by the \(L^2\)
multiplier bound on their gradients and convergence of the
densities. This argument avoids any boundary trace of the
gradient of the physical gap field on its own source measure.
Consequently \(F_t=\widetilde F\), and the support and moment
identities give \(\omega=B_s b\), i.e. \(G_s=0\).

But on the constant interval \(G_s=B_s(Q_*e-w_*)\), which is
nonzero since \(w_*\) is horizontal and \(Q_*>0\). This is a
contradiction. The argument detects failure of the literal
plateau. The cost of differentiating the error in (1) remains
a problem if the fields are merely close in integrated energy.
