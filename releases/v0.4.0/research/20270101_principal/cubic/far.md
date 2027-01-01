# Far-field rigidity of the determining pair

1 January 2027. This is a conditional rigidity theorem, with the
exterior propagation step open. The tensors and their six-parameter
model are those of [pair.md](pair.md), (1)–(4). Write \(C(n,S)\)
for (3), \(D(n,S,\ell)\) for its derivative under (4), and
\[
 {\cal M}_c(n,S,\ell)=(C(e,\cdot,\cdot),D-2cC).
\]
The two tangent coordinates of the normal, three entries of the
symmetric tangent endomorphism, and \(\ell\) are independent. The
unmeasured horizontal harmonic part of the Newtonian cubic is never
assumed known.

## Theorem

Take a body in the original class, with affine \(N_e\), centered at
its centroid. Multiply both potentials by the same constant so that
the source has total mass \(4\pi/3\). Put \(P_\theta=I-\theta\theta^t\),
\(J(R,\theta)=R^4(X,B)(R\theta)\), and
\(J_0(\theta)={\cal M}_c(\theta,P_\theta,1)\).
Assume \(c\ne-2,-3\). Either of the following hypotheses suffices
for the body to be an ellipsoid.

* For large R and real unit directions near e, J belongs to the
  smooth local image of \({\cal M}_c\) at the monopole parameters
  \((\theta,P_\theta,1)\).
* The six local graph defects of this image at J vanish to every
  order in \(1/R\) for such directions. Equivalently one can use
  relations vanishing on the model whose differentials span its
  conormal at \(J_0\) on a nonempty open set near e.

In the second version, if relations are only given on the smaller
open set, analytic continuation is applied to the leading difference
in the tangent test below. Membership in an unspecified algebraic
branch need not imply either hypothesis. For the original two laws
the omitted parameters lie inside the previously resolved range
\(c\le-1\).

**Local graph.** At the north pole with S equal to the tangent
identity, let \(a=\operatorname{tr}(S)/2\), \(q=a\ell\). The
differentials of \(C[e,e,e]\), \(C[h,e,e]\), \(C[h,h,e]\)
are \(2\,da,4h\cdot dn,-dS[h,h]\), respectively, for the two
horizontal complex null vectors \(h=(1,\pm i,0)\). They determine
\(dn,dS\) with the tangent constraint. The derivative of
\((D-2c C)[e,e,e]\) in q is \(-8\). The analytic inverse function
theorem thus gives a graph over \(X,B[e,e,e]\) in a neighborhood
of the pole, predicting the other six entries of B. The graph is
invariant under rotations fixing e, with the natural tensor action.

## Comparison

The centered ellipsoid with squared axes matrix five times the
covariance of uniform volume on the body, assigned the same total
mass, matches all moments through order two. Its scaled pair is in
the indicated local image and tends to \(J_0\). Indeed multiplying
the density multiplies S by the same constant and divides \(\ell\)
by it. Scaling the pair by \(R^4\) has the same effect with factor
\(R^4\). At infinity the monopole potential is \(-1/(3R)\), hence
the limiting normal and shape data in [pair.md](pair.md) are
\(\theta,P_\theta,1\) in these units.

Consider the first nonzero homogeneous difference \((N_l,H_l)\)
of the two potentials near infinity, at moment order \(l\ge3\).
The degrees are \(-l-1,1-l\), respectively. The convergent expansions
and all the required derivatives follow by Taylor expansion of
the two kernels outside a sufficiently large ball. In particular
\(\Delta N_l=0,\ \Delta H_l=N_l\). The argument allows either
term to vanish. By subtraction and linearization,
\[
 \left(A_l(e,\cdot,\cdot),\, 2D^3\partial_{ee}H_l
                 -\mathscr E A_l-2c A_l\right)_\theta
                  \in T_{J_0(\theta)}{\cal M}_c,\qquad A_l=D^3N_l.
                                                        \tag{1}
\]
Here the tangent denotes the differential image. Indeed the
difference of the two scaled pairs is \(R^{-l}\) times the displayed
pair plus \(O(R^{-l-1})\). The first derivative of each graph
defect therefore kills this pair. Lower shared multipoles do not
enter (1). The same conclusion follows using the spanning
differentials. The graph formulation makes this condition
real analytic in \(\theta\) near e.

## Null rays

Use \(\xi=x+i y,\eta=x-i y\) and z along e. By the rotation
covariance and linearity of (1), each azimuthal Fourier component
satisfies (1) separately. For real fields it suffices to test
\(m\ge0\). By analyticity and homogeneity we may write, with
\(L=l+m+1,\ L_j=L+2j\),
\[
 N_l=\sum_{j\ge0} a_j \xi^{m+j}\eta^j z^{-L_j},\qquad
 H_l=\sum_{j\ge0} b_j \xi^{m+j}\eta^j z^{-L_j+2}.
\]
All expressions in (1) extend analytically from real unit directions
near e to \(z=\sqrt{1-\xi\eta}\) near \(\xi=\eta=0\).
The derivatives of the potentials are taken in ambient coordinates
before restriction. The Laplacian is \(4\partial_\xi\partial_\eta+
\partial_{zz}\), so with \(W_j=4(j+1)(m+j+1)\),
\[
 W_j a_{j+1}=-L_j(L_j+1)a_j,\qquad
 W_j b_{j+1}=a_j-(L_j-2)(L_j-1)b_j .
\]
Let \(p_0=1,\ W_jp_{j+1}=-L_j(L_j+1)p_j,\ \alpha=a_0\),
and \(\beta=2(L-2)(L-1)b_0\). Then
\[
 a_j=p_j\alpha,\qquad
       2(L_j-2)(L_j-1)b_j=p_j(\beta-2j\alpha).
                                                        \tag{2}
\]
This does not divide by the Newtonian amplitude.

Write subscript r for inserting r copies of \(h=(1,-i,0)\)
and \(3-r\) of e into a cubic. Thus \(h\cdot\nabla=2\partial_\xi\).
Write \(U=A_l,\ V=2D^3\partial_{ee}H_l-\mathscr E A_l\).
On the two rays the nonzero possible entries are
\[
\begin{array}{lll}
 \eta=0,\quad r\le m: &U_r=2^r m^{\underline r}(-1)^{3-r}
               (L)_{3-r}\xi^{m-r}\alpha, & j=0,\\
 \xi=0,\quad r\ge m: &U_r=2^r r!(-1)^{3-r}
               (L_j)_{3-r}\eta^{r-m} p_j\alpha, & j=r-m .
\end{array}                                               \tag{3}
\]
Here \((L)_k\) is rising. Replace the terminal \(\alpha\) by
\(\beta-(2j+3-r)\alpha\) for \(V_r\). A model tangent, written
\((dC,dD)\), must satisfy
\[
     dC_r=U_r,\quad dD_r=V_r\quad (0\le r\le2),\qquad
     dD_3-2c\,dC_3=V_3-2c\,U_3 .                           \tag{4}
\]
The last equation cannot generally be separated into two.

## Tangent calculations

On \(\xi=0\), let \(p=(1,i,0)\). For \(m\ge0\) it suffices on
this ray to vary
\[
 n=e+u p/2,\quad S=a P_n+b p p^t/4,\quad q=a\ell
                    \quad\text{at }(a,q,u,b)=(1,1,\eta,0).
\]
Indeed the unique parameter variation recovered from (1) by the
local graph is equivariant. A scalar variation of weight m
has Taylor terms \(\xi^i\eta^j\) with \(i-j=m\). A contraction
with h lowers the weight by one and with p raises it by one.
Consequently \(p\cdot dn=0\) and the p,p component of the
tangent trace-free shape variation is zero on this ray.
The other normal component is \(du\), and the h,h trace-free
component is \(db\). Both scalar variations \(da,dq\) vanish
for \(m>0\). Equations (3)–(4) in [pair.md](pair.md) give
\[
 \begin{split}
 (C_0,C_1,C_2,C_3)&=(2a,4au,5au^2-b,5au^3-3bu),\\
 \dot u&=(1-2q)u,\quad\dot a=(1-4q)a,\\
 \dot b&=(1-6q)b+2a(q-1)u^2 .
 \end{split}
\]
It follows that on \(\xi=0\)
\[
 \begin{split}
 dD_r+(3+r)dC_r&=-(8,24,42,56)_r\,\eta^r\,dq,\\
 dC_3&=\tfrac52\eta^3 dC_0-\tfrac{15}4\eta^2dC_1+3\eta dC_2 .
 \end{split}                                                \tag{5}
\]

On \(\eta=0\) use \(n=e+\xi h/2\). The necessary relations for
an arbitrary tangent are
\[
 dC_3=dD_3=0,\qquad dD_2=-5dC_2,\qquad
                    dD_1+4dC_1=6\xi\,dC_2.                 \tag{6}
\]
Here is an explicit table for substitution in the model formulas.
Use independent variations \(da,dq\), and normal changes \(P_n p/2\),
\(P_n h/2\), transported with the tangent identity. For shape
changes take the trace-free parts of \((P_np)^{\otimes2}/4\)
and \((P_nh)^{\otimes2}/4\) in the tangent plane. All variations
have zero entries for slots 1,2,3 of both cubics except
\[
\begin{array}{c|rrr|rrr}
 &dC_1&dC_2&dC_3&dD_1&dD_2&dD_3\\ \hline
 P_np/2 &4&0&0&-16&0&0\\
 \operatorname{tf}((P_np)^{\otimes2}/4)&\xi&-1&0&-10\xi&5&0 .
\end{array}
\]
These vectors are a basis near the pole by continuity. The script
[far_check.py](far_check.py) independently differentiates the
ambient formulas and checks (5), (6) and the two factorizations
below in characteristic zero.

## Elimination

* For \(m\ge2\) use the first ray of (3). Slot 2 of (6) forces
  \(\beta=-4\alpha\). If \(m\ge3\), slot 3 of (4),(6) forces
  \((-4-2c)\alpha=0\). If \(m=2\), slot 1 of (6) gives
  \(-2U_1=6\xi U_2\). Since \(U_1=-(L+1)\xi U_2/2\), the only
  exception would be \(L=5\), or \(l=2\).
* For \(m=1\) use the second ray. At the pole (5) in slot 1
  gives \(\beta=-2\alpha\). Thus \(V_3=-6U_3\), and
  \(dD_3=-6dC_3\). For \(c\ne-3\) this gives \(U_3=dC_3\).
  Upon substitution, four times the discrepancy \(U_3-dC_3\)
  equals \(\eta^2 U_1 (L-3)(L-4)/2\). The possible orders
  are \(l=1,2\).
* For \(m=0\), use (5) in slots 0 and 1. The two left sides
  are the corresponding coefficients of \(U_0,U_1\) with
  \(\alpha\) replaced by \(\beta\). Their coefficient ratio
  is \(\eta(L+3)/2\). Unless \(L=3\) this forces
  \(\beta=dq=0\). Slot 3 gives \(U_3=dC_3\) as before. Now
  \(4(U_3-dC_3)=\eta^3 U_0(L-1)(L-2)(L-3)/12\), leaving only
  \(l=0,1,2\).

Thus every mode has \(\alpha=\beta=0\). Equation (2) contradicts
the first nonzero difference. Therefore the two Newtonian potentials
agree near infinity. To return to physical unit density, shift all
three squared axes of the comparison ellipsoid by the same real
constant until its volume equals that of the original body. Such a
shift exists uniquely above minus the smallest squared axis.
At fixed mass the exterior Newtonian potential near infinity is
unchanged, directly by shifting the integration variable in the
confocal formula. Finally the first-law recovery argument (working reference not included: research/20270101_principal/cubic.md)
gives equality of the open bodies.

## Scope

This replaces a far-field test using the entire Newtonian cubic
by one involving only tensors that vanish inside the body. Their
exterior face values have the required representation at smooth
points. It is still necessary to obtain a suitable exterior
propagation statement, a weaker sign condition, or another global
mechanism. Boundary membership alone has not been propagated.
