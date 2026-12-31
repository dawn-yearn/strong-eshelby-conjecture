> **Release v0.3.0 note.** Internal check note: overlaps of two stopped fields at different levels.
>
> Provenance: see [SOURCES.md](../SOURCES.md). Companion notes retain the original notation: where a note writes `J` for the volume second moment matrix, the v0.3.0 summary writes `M`.

# Overlap of two stopped fields on the vertical envelope

30 December 2026. This continues [SECTOR_AUDIT](../proofs/sector_audit.md).
Use increasing inward levels \(0<t<b\le a\), with \(s_t=s(t)\)
the outward clock. Let \(\psi_t,Q_t\) be the actual stopped
field and its squared energy from that note, and set
\(p_{tb}=[\psi_t,\psi_b]\), reserving p without subscripts for the
horizontal coordinate. Use the convention \(m_r=z,\ V_r=P_r=0\)
off the open gaps at level r. The following identities hold.
\[
 \begin{aligned}
 Q_t-p_{tb}&=\int_t^b\!\int(\ell_r\cdot p-m_r)V_r\,d\rho_t\,dr,\\
 Q_b-p_{tb}&=\int_t^b\!\left(
       \int z m_r\,d\rho_b-\int(\ell_r\cdot p)m_r\,d\rho_t
                                       \right)dr,              \tag{1}\\
 \|\psi_b-\psi_t\|^2
   &=\int_t^b\!\left(\int(m_r-\ell_r\cdot p)^2\,d\rho_t
                  -(1+|\ell_r|^2)(s_t-s_r)\right)dr
                        -\tfrac12\|U_t-U_b\|^2 .
 \end{aligned}
\]
In the second line the first term at \(b=a\) is simply
\(\int_\Omega m_a m_r\,dx\), since \(m_r\) is constant on
each physical interval up to null sets. All norms without
subscript are Dirichlet norms.

## 1. Proof of the overlap

Write \(D=U_t-U_b,\ \delta F=F_t-F_b=D_z\), and
\[
   g=\psi_b-\psi_t,\qquad
   h=-zD+\int_t^b (\ell_r\cdot p)P_r\,dr.
\]
These functions are compactly supported and Lipschitz by the
static bounds, or directly by integration by parts in time
for h and the polynomial-in-\((V,P)\) representation for g.
In particular \(h_z\) is continuous, by time integration by
parts with the bounded variation coefficient \(\ell\) and the
jointly continuous \(F_r\). On each interval of the earlier gap,
g has zero mean and \(z g\) has the same integral as h. Indeed
on a later gap \(\int zV=\int P\) and
\(\int zP=m\int P\). The zero means extend to derivatives in
the form needed below by first separating the levels strictly.
Endpoints of the earlier intervals then have neighborhoods
free of the support of the later increments on almost every
line. Use rational cut heights in these neighborhoods and
differentiate the integral of each zero-mean combination in
the horizontal variables. Finally remove the separation by
energy continuity. This is the same argument as for static
orthogonality.

Since \(\partial_z(U_t-\psi_t)\) is affine on \(D_t\), its
pairing with the later mean-zero increment g vanishes. Thus
\[
     p_{tb}-Q_t=[U_t,g]=-\int g\,d\rho_t=[F_t,h].               \tag{2}
\]
The middle expression gives the first formula in (1). The last
identity uses the interpolation
\(\nabla U_t=\text{constant}+z\nabla F_t\) on each earlier
interval, with \(\nabla F_t\) constant there. First
\([U_t,g]=[F_t,z g]\), since \(F_{t,z}=t\) on the gaps and g
has zero mean. Then \([F_t,z g-h]=0\) by the zero means of
the derivatives. This step requires no pointwise second
derivative of \(U_t\) against a later contact measure.

Use \(D_z=\delta F\) in two integrations by parts to obtain
\[
 \begin{aligned}
 [F_t-F_b,z D]&=-\tfrac12\|D\|^2-\int(\delta F)^2,\\
 [F_b,z D]&=\int(D+z\delta F)\,d\rho_b,\\
 A_t-A_b&=\|D\|^2-2\int D\,d\rho_b .
 \end{aligned}                                                 \tag{3}
\]
For the first line \(\int z\nabla D_z\cdot\nabla D
=-\|D\|^2/2\) and \(\int D D_{zz}=-\int D_z^2\).
The second follows by mollifying the test with its continuous
vertical derivative. For the same reason the second term of h
pairs with \(F_t\) to give
\(-\int_t^b\!\int(\ell_r\cdot p)V_r\,d\rho_t\,dr\).
By nesting,
\(\int V_u V_r=I(\max(u,r))\). Consequently
\[
  \int(\delta F)^2=2\int_t^b (r-t)I(r)\,dr
                           =\int_t^b(s_r-s_b)\,dr .
\]
Substitute these formulas into (2) and use
\(Q_b-Q_t=\int_t^b(j+s_r-q^\top\ell_r)\,dr-(A_b-A_t)/2\).
The identities \(z=V_r+m_r\),
\(\int z^2\,d\rho_b=j+s_b\) and \(\int pz\,d\rho_t=q\)
give the second line of (1).

For the third line add the first two. The part involving
\(m_r\) against a difference of measures becomes
\[
 \begin{aligned}
 \int_t^b\!\int z m_r\,d(\rho_b-\rho_t)\,dr
  &=\int z((b-t)z+\delta F)\,d(\rho_b-\rho_t)\\
  &=(b-t)(s_b-s_t)-\tfrac12\|D\|^2+\int(\delta F)^2 .
 \end{aligned}
\]
Indeed \(\int z\delta F\,d(\rho_b-\rho_t)=[zD_z,D]\).
The remaining completion of the square uses
\(q^\top\ell_r=\ell_r^\top H_r\ell_r\) and
\(H_r-H_t=(s_r-s_t)\mathrm{Id}\).
This proves (1).

## 2. A common pairing all the way to the physical top

Set \(v=J_{s_t}^{-1}e\), \(G=[R_t,U_t]\), and
\[
     R^*=R_t+2v\psi_t,\qquad Z_*=[R^*,\psi_t]=G+2vQ_t .
\]
For **every** \(b\ge t\),
\[
                        [R^*,\psi_b]=Z_* .                     \tag{4}
\]
In fact \(R^*\) annihilates every later mean-zero increment g
considered above, including later affine static increments.
To see this directly, write \(L_0=\nabla\Delta^{-1}\).
Then
\[
 R^*=W_t+2J_{s_t}^{-1}L_0F_t
       -J_{s_t}^{-1}(xF_t-eU_t)-2v(U_t-\psi_t).
\]
The last two tests have affine vertical derivatives on the
earlier gap. For the other two use \(\int V_t\nabla g=0\)
and \(\int F_t\nabla g=0\) by zero means of the derivatives
on the earlier gaps and \(\int z\nabla g=-e\int g=0\) globally.
This proves (4) without cutting off an exceptional boundary
set of unknown capacity.

The physical square at t is \(\|R^*\|^2-2v\cdot Z_*\).
It follows that the first term is at least \(|Z_*|^2/D_{tb}\),
where
\[
     D_{tb}=\min_{\alpha\in\mathbb R}
           \|(1-\alpha)\psi_t+\alpha\psi_b\|^2
       =\frac{Q_t Q_b-p_{tb}^2}{Q_t+Q_b-2p_{tb}}               \tag{5}
\]
if the denominator is positive, and \(D_{tb}=Q_t\) otherwise.
If the minimum is zero the common pairing vanishes. The simpler
bound \(D_{tb}\le\min(Q_t,Q_b)\) already gives a fixed upper
bound \(Q_a\) for the effective denominator at every t.

## 3. Two orthogonal systems related to the Gram matrix

Use \(Z,L\) of [SECTOR_AUDIT](../proofs/sector_audit.md) and put
\[
    B_t=Z(t)-L(t),\qquad
    \Theta_t=B_t+\psi_t=(zF_t+U_t-Z(t))/2.
\]
This B is an energy field. It is distinct from the inverse
inertia in the principal notation. The derivative integrand
of \(\Theta_t\) is the mean-zero even parabola
\(\tfrac12((z-m)^2-h^2/3)\) on a gap and zero outside.
It has **both** zero integral and zero first moment there.
The later \(\Theta\) increments therefore pair to zero against
\(U_t\), by the interpolation used in (2), and against any
earlier field with affine vertical derivative. This includes
\(\psi_t\) after subtraction of \(U_t\). Hence
\[
 \begin{aligned}
 [\Theta_t,\Theta_b]&=A_t/6,\qquad
 [B_t,B_b]=Q_t+A_t/6,\\
 [\psi_t,\Theta_b]&=0,\qquad
 [\Theta_t,\psi_b]=p_{tb}-Q_t\qquad (t\le b).                   \tag{6}
 \end{aligned}
\]
For the diagonal entries, the static pairings give
\(\|B_t\|^2=Q_t+A_t/6,\ [\psi_t,B_t]=-Q_t\).
The earlier \(B_t\) pairs to zero against the later
\(\psi_b-\psi_t\), yielding the last identity.
In particular the two systems B and \(\Theta\) each have
orthogonal increments, with cross terms specified by (6).

For a fixed earlier level t, all earlier B increments are
annihilated by \(R_t\) since their vertical derivatives are
affine on its gaps. The stopped field \(\psi_t\) pairs against
an earlier B increment over \([r,s]\) as \(Q_r-Q_s\).
Projection onto their span yields
\[
    |G|^2\le\|R_t\|^2
       \left[Q_t-\int_0^t\frac{(Q'_u)^2}{d_u-A'_u/3}\,du\right].
                                                                  \tag{7}
\]
Indeed the increments have squared energy
\(\int_r^s(d_u-A'_u/3)du\), and optimization over step functions
gives the projected norm. Equivalently use the continuous
linear functional represented by \(\psi_t\) on this weighted
\(L^2\) space. It forces \(Q'=0\) where the weight vanishes,
and the quotient is taken to be zero there. The same argument
allows arbitrary **later** B and \(\Theta\) increments to be
removed from either test in (5) by (4).

The identities supply actual overlaps. I have not established
the unrestricted sign of the resulting integral.
