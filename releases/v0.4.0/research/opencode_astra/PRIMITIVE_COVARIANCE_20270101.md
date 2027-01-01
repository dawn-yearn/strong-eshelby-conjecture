# Which angular covariances can come from two constant interior fields?

Independent experiment design for the principal agent · 1 January 2027 · advisory only

**Recommendation: budget 12 hours for one two-sided calculation.** Search for an identity that forces the chord deficit to vanish by testing the *signed line primitives of both measured axial multipliers* against the occupied rank, in every direction. In parallel within the same calculation, try to construct an exact covariance that defeats the entire proposed family of tests. The central output should be either a coercive inequality with a verified infinite tail, or an explicit description of what information these tests still lose. I give two pencil-and-paper checks below that separate this proposal from the previous triangle relaxation.

**First target:** physical centroid inertia $J=mI$, fixed $c=1/8$, allowing gaps in oblique line sections. Run the convex comparison on the same matrices. No polynomial shape, finite rank spectrum, proximity, axial symmetry of the body or prescribed response. Scalar inertia **is an additional hypothesis**; whitening a general body changes the symbols. A successful proof would cover a sector of [GOAL](../../GOAL.md). The point of starting here is that an exact obstruction is available, the spherical reference has rational entries, and the positive load lies below the scalar-inertia exclusion (working reference not included: research/20261226_analytic/multipole_gap.md). I would favor this question over spending the next run on higher degrees of a polynomial boundary.

This recommendation uses the research record through the 14:56 UTC state entry (working reference not included: STATE.md), including the [octic certificate](../20270101_principal/angular_sos/certificate/THEOREM.md) and [independent audit](../20270101_octic_audit/AUDIT.md), the [two angular witnesses](../20270101_principal/triangle/triangle.md) and the [true-marginal pair obstruction](../20270101_pair/REALIZABLE.md). The octic result suggests separating discovery from short integer replay. The other two results suggest testing the relation between **two fields at the same occupied point** before increasing order. The experiment below uses angular order to resolve that relation and to search for its equality cases. No pilot, experiment, runtime measurement or job inspection was performed for this proposal.

The principal's new [moment inversion](../20270101_principal/inverse/drop.md) isolates a quadratic mixed row with a formal higher-frequency remainder. The [zonal obstruction](../20270101_principal/inverse/obstruction.md) rules out scalar positivity at each total input frequency in that expansion. Here even a zonal weight multiplies a product of fields with all spatial frequencies present; the matrices couple angular degrees and retain the fixed material condition. The distinction can be tested at resonance: §6 gives an explicit nonzero leading covariance with diagonal proportional to $1-z^{2n}$. It passes the proposed leading tests even though nonlinear compatibility of a shape remains a separate question. This design is independent of the pending inverse-moment calculation.

## 1. A direction-by-direction restriction from the physical equations

Write $e=e_3$, $X$ for centered position, $h$ for a unit line direction, $z=e\cdot h$, $x=z^2$, and $\theta$ for a Fourier direction. Use probability area on the sphere, angular brackets for its integral, and $(u,v)=m^{-1}\int_\Omega uv$. The coordinates $X_i$ are orthonormal. For $\chi=1_\Omega$ let

$$
 R(h,X)=\tfrac12\int_{\mathbb R}\mathrm{sgn}(s)\chi(X-sh)\,ds,
 \quad U_h=L_-L_+,\qquad L_\pm=\int_0^\infty\chi(X\pm sh)\,ds.
$$

Use the [chord identity](../../../v0.3.0/notes/chords.md) and [triangle notation](../20270101_principal/triangle/triangle.md):

$$
 (X_i,R_h)=b(h)h_i,\quad d=1-b,\quad r_h=R_h-b(h)h\cdot X,
 \quad C(h,k)=(r_h,r_k),\quad g(h)=\frac1{2m}\int_{\Omega^c}U_h.
$$

Here $0<b\le1$, $C\succeq0$, and $d=C(h,h)+d^2+g$. Indeed $\partial_h U_h=-2\chi R_h$ in space, $\int U_h/(2m)=b$ and $\int_\Omega U_h/(2m)=(R_h,R_h)$. The rank has mean zero on each entire occupied line. It need not have mean zero on an individual component.

The [physical pair](../../knowledge/EQUIVALENCE.md) is $F=N_e$ affine and $K=H_{ee}-cN$ quadratic throughout the same body, $N=\Delta^{-1}\chi$, $H=\Delta^{-2}\chi$. It implies

$$
 L=3x-1+2c,\quad \langle Ld\rangle=0,\qquad
 r(\cdot,X)\perp W=\operatorname{span}\{z,Lh_1,Lh_2,Lh_3\}.
$$

These use $F=\langle zR\rangle$ and $\nabla K=eF-\langle LhR\rangle/2$. Retain also the two constant multipliers $T_j\chi=\alpha_j$ inside, with symbols $\theta_e^j$, $j=2,4$: these are $N_{ee}$ and $H_{eeee}=K_{ee}+cF_e$. The response is determined by the same $d$:

$$
 \alpha_j=\bar a_j-\lambda_j(d),\qquad
 \bar a_j=1/(j+1),\quad \lambda_j(f)=\langle l_j f\rangle,
 \quad l_2=x,\quad l_4=\tfrac32 x(1-x).
$$

For instance regressing $H_{eee}=K_e+cF$ against $X_3$ gives $\alpha_4=(1+c)\langle xb\rangle-\langle Lxb\rangle/2$. Keeping $W$ and $L$ matters: the two axial constants alone lose horizontal information and the fixed load.

On odd angular functions let $\mathcal D_\ell=P'_\ell(0)$ on harmonics of degree $\ell$ (Legendre $P_\ell(1)=1$), and define

$$
 S_j=\mathcal D^{-1}M_{z^j}\mathcal D,\qquad
 H_j f=\sum_{i=1}^3 h_i S_j(h_i f) \quad (f\text{ even}).
$$

$M$ denotes multiplication; $H_j$ here is an angular operator. The signed-primitive formula (working reference not included: research/20261227_principal/rank_operator.md) and plane derivative representation (working reference not included: research/20261227_common_global/QUARTIC_ENERGY.md) give $S_jR=R_{T_j\chi}$, with the same signed integral as for $R$. In particular $S_4=S_2^2$. This is composition on the whole angular field, before spatial restriction of the sources. One proof uses the Fourier kernel $\mathrm{pv}(h\cdot\theta)^{-1}$, whose eigenvalues are $1/P'_\ell(0)$. Polynomial multiplication has finite bandwidth, and $\mathcal D_{\ell+2}/\mathcal D_\ell=-(\ell+2)/(\ell+1)$, so these conjugations are bounded on odd $L^2$. Compact-source approximation works as in the signed-primitive proof: both multipliers are bounded on spatial $L^2$ and their convolution tails are $O(|X|^{-3})$. Also $H_j1=\bar a_j$, by applying the formula on a ball, where $R=h\cdot X$ and the directional derivative of $S_jR$ is $\bar a_j$.

Define $C:S_j(h)=(r_h,(S_jr)_h)$ and the signed exterior term

$$
 p_j(h)=\frac1{2m}\int_{\Omega^c} U_h(\alpha_j-T_j\chi)\,dX.
$$

Integration by parts along the **whole** line gives $(R_h,(S_jR)_h)=\alpha_j b-p_j$. Subtract the affine regression, whose contribution is $bH_j b$. Thus, almost everywhere,

$$
 \boxed{\quad C:S_j(h)=(1-d(h))\big[H_jd(h)-\lambda_j(d)\big]-p_j(h),\qquad j=2,4.\quad} \tag{1}
$$

In particular this couples the diagonal of a transformed covariance to a linear transform of the true chord data, with a specified quadratic correction. The scalar integrated pressure identity is earlier work. Here the computational variables will be **two arbitrary polynomial weights of direction**, with the full regression correction in (1). A circle Hilbert transform of a primitive is constant on whole lines even without the two laws; that orthogonality has a different origin. The check below tests independence from the previous triangle equations directly.

**Why two axial tests?** Consider all the measured symbols $\theta_e\theta_i$ and $(\theta_e^2-c)\theta_i\theta_j$. Contract an index with $h$ before taking the signed primitive along $h$. The factor $h\cdot\theta$ cancels the principal value, giving $F$ and $\partial_iK$, respectively. These are affine, so the contracted residuals vanish. The corresponding contracted gap integrals vanish by integration by parts against $U_h$ and the zero interior discrepancy of the potentials. The tensor trace has symbol $\theta_e^2-c$; the constant symbol has a tautological row by the diagonal identity. For polynomial vector and symmetric tensor weights equivariant under the orthogonal transformations fixing $e$, the generators are $e,h$ and $I,ee^T,eh^T+he^T,hh^T$ with polynomial coefficients in $z$ (resolve horizontal components along the horizontal part of $h$ and its perpendicular). Thus after these contractions and parity, (1) retains the independent types of **invariant diagonal pairings** with $r_h$. This reduction does not address off-diagonal tests, other spatial factors or the pole test below.

## 2. Two exact checks before spending computer time

### A bounded weighted test already separates the degree-five witness

Take the [degree-five witness $C_0,D_0$](../20270101_principal/triangle/triangle.md#4-obstruction-to-strict-coercivity) at $c=1/8$. At leading order set $C=tC_0$, $d=tD_0$. The first pressure $p_2$ is nonnegative by the [vertical lemma](../../../v0.3.0/notes/vertical_first_law.md). Hence (1) requires $C_0:S_2\le H_2D_0-\lambda_2(D_0)$. This leading-order test also makes sense directly as a test of the homogeneous relaxation.

At $h=e_1$, the right side is $D_0(0)-1=5444/27904$: $\langle D_0\rangle=1$, $\langle xD_0\rangle=1/4$, and $H_2D_0(e_1)=D_0(0)-2\langle h_1^2D_0\rangle$. To see the last evaluation, at the equator $S_2$ on order one is evaluation minus twice the first moment in the evaluation direction. More generally (2) in the rank operator (working reference not included: research/20261227_principal/rank_operator.md) gives on $Y_{\ell m}$, $\ell\ge3$, the equatorial factor $1-(m^2-1)/(\ell(\ell+1)-2)$, and the factor on horizontal degree one is $1/3$.

Use $B_m$ as printed in primal.txt (working reference not included: research/20270101_principal/triangle/primal.txt), i.e. **before** division by 27904. The even orders vanish at the first argument. For order three use $z^2(h_1+ih_2)^3$ with degree-three part $(h_1+ih_2)^3/9$. The other side is

$$
 27904\,(C_0:S_2)(e_1)=
 (5/7,11/21)B_1(11/105,37/315)^T
 +(1,0)B_3(1/5,-2/35)^T+6976/7=5780.
$$

The excess is **$21/1744>0$**, with the wrong sign even if gap pressure is allowed. Both sides for the witness are polynomials. The strict error persists on an open belt, so some bounded polynomial weight $(1-x)^k$ detects it after integration. Finding the first such $k$ is a useful exact implementation check. This does not exclude an altered witness with additional modes.

### A horizontal material test separates the finite-amplitude family

At scalar inertia, symmetry of the regression of $\langle LhR\rangle$ and of $D^2K$ implies $e\nabla F^T$ symmetric. Thus $F=aX_3$, and the vertical lemma gives reflection in $X_3=0$ and centered interval columns. Put $w=\theta_1+i\theta_2$ and $a_*(\theta)=(\theta_e^2-c)\bar w^2$. This is a complex combination of horizontal Hessian entries of $K$. The source $T_{a_*}\chi$ is even in height and constant inside. Its signed primitive on $e$ is odd and linear in height inside each such column, with the **same** slope. Its spatial residual therefore vanishes:

$$
 (\mathcal D^{-1} M_{a_*}\mathcal D r)(e)=0. \tag{2}
$$

For the polynomial $y(h)=(h_1+ih_2)^2z$ of pure degree three the functional in (2) equals

$$
 -\tfrac32\langle (x-c)(1-x)^2\rangle=-\tfrac45(1/7-c)=-1/70\qquad (c=1/8).
$$

The order-two block of [the finite-amplitude family](../20270101_principal/triangle/triangle.md#5-finite-amplitude-obstruction-with-the-exact-diagonal) contains this vector and is positive definite throughout the stated interval by [the endpoint certificates](../20270101_principal/triangle/certificate.txt). Its transformed variance is strictly positive for every positive amplitude. The same check applies to $C_0$. For this use, a polynomial covariance implies a finite angular expansion in spatial $L^2$. The physical primitive is continuous in direction in local spatial $L^2$ by translation continuity on bounded segments and uniform far-tail decay. Hence its value at the pole agrees with that expansion. **Do not insert pole evaluation as a bounded row on angular $L^2$.** Use (2) as a discriminator of exact polynomial adversaries, separate from the all-degree dual below. An infinite tail could repair a finite pole error.

## 3. A computable allowance for nonconvexity

For convex bodies, $g=p_2=p_4=0$. For general bodies at this nonzero load I would also test the following sufficient bound, conditional on the project's [regularity argument](../../../v0.3.0/notes/analytic_boundary.md) and exterior distance estimates (working reference not included: research/20261230_principal/pressure_distance.md). This part should be independently audited before any theorem is claimed.

In the exterior use $V=A\cdot X-F$, $W_0=B\cdot X-H_{eee}$, where the linear functions are their respective interior values, $G=\nabla V$, $P=G\cdot e$, $q=P-|G|^2\ge0$. Write $r_0=1-x$. If $g>0$ take expectation $E$ under $U_h1_{\Omega^c}/(2mg)$. Then

$$
 h\cdot EG=h\cdot E\nabla W_0=0,\qquad P_0=EP=p_2/g,\quad e\cdot E\nabla W_0=p_4/g.
$$

Indeed both potentials vanish inside and $\partial_h U_h=-2\chi R_h$. Thus $|EG|^2\ge P_0^2/r_0$, $0\le P_0\le r_0$ and $Eq\le P_0-P_0^2/r_0$ for $r_0>0$. With $R_*=W_0-PV$ and boundary distance $\delta_*$, the linked note gives $|R_*|\le12\delta_*\sqrt q$, $\delta_*|D^2V|\le\sqrt{3q}$. Its Stokes test with the constant frozen at $P(X)$ gives

$$
 |\nabla W_0-PG|^2\le3q+|R_*||D^2V|\le(3+12\sqrt3)q<25q
$$

when $q>0$, with the weak bound at zero. Center the product $PG$ before projecting onto $e-zh$. Set $A_0=P_0-P_0^2/r_0$. Then $E|G-EG|^2\le A_0-Eq$, and Cauchy–Schwarz gives $|E[(P-P_0)(G-EG)]|\le A_0-Eq$. Since $h\cdot EG=h\cdot E\nabla W_0=0$,

$$
 |p_4/g-P_0^2|\le\sqrt{r_0}\big(A_0-Eq+5\sqrt{Eq}\big)\le5\sqrt{r_0 A_0}.
$$

The last step uses monotonicity of $5\sqrt t-t$ on $[0,A_0]\subseteq[0,1/4]$. Thus for some $s\in[0,1]$,

$$
 \boxed{p_2/g=r_0s,\qquad |p_4/g-r_0^2s^2|\le5r_0\sqrt{s(1-s)}.} \tag{3}
$$

In particular both endpoints have zero allowance for the second pressure about the squared first pressure. Zero gap gives zero pressures and the pole follows directly by projection. The $p_2$ bound alone uses only first-field facts. Record the comparison with $p_4$ omitted and with zero gaps. Do not infer a general sign for $p_4$ or move the sphere's inertia hypothesis to an arbitrary affine chart.

## 4. The actual search: an identity on two Hilbert spaces

Use the averaged triangle forms $K_{kp}$ and linear functionals $\langle D_{kp}d\rangle$ from [triangle §3](../20270101_principal/triangle/triangle.md#3-a-dual-test). Explicitly, in the great circle normal to $n$, choose its first axis along the projection of $e$, put $F_j(f)=\langle f(h(\phi))e^{ij\phi}\rangle_\phi$, and average

$$
 (e\cdot n)^{2p}(1-(e\cdot n)^2)^k\Re\sum_{j=1,3,\ldots,2k-1}F_j(f)F_{2k-j}(f)
$$

over $n$. Replacing the sum by $F_{2k}(d)$ gives $\langle D_{kp}d\rangle$. With $M_i=M_{h_i}$, the triangle identity is $K_{kp}[C]+\sum_i K_{kp}[M_i d]=\langle D_{kp}d\rangle$. A quadratic form on $C$ means its integrated spatial pairing, equivalently the trace pairing with this positive trace-class kernel.

Choose real weights $u_2(x),u_4(x)$, coefficients $a_{kp}$ and $\kappa$. Define $f\odot l$ by its quadratic form $v\mapsto\langle fv\rangle\langle lv\rangle$, and $\operatorname{sym}T=(T+T^*)/2$. Form

$$
\begin{aligned}
 k_j &=H_j^*u_j-\langle u_j\rangle l_j,\\
 \rho&=\kappa L-\sum a_{kp}D_{kp}-k_2-k_4,\\
 Q_o&=M_\rho+\sum a_{kp}K_{kp}+\sum_{j=2,4}\operatorname{sym}(M_{u_j}S_j),\\
 Q_e&=\sum_i M_i Q_o M_i-\sum_{j=2,4}u_j\odot l_j.
\end{aligned}
$$

Multiply (1) by $u_j$ and integrate. The term linear in $d$ is $\langle k_jd\rangle$ and the subtracted quadratic is $\langle d u_j H_jd\rangle-\langle du_j\rangle\lambda_j(d)$. Combining with the triangles, the diagonal decomposition and the load gives the exact balance

$$
 \boxed{Q_o[C]+Q_e[d]+\langle\rho g+u_2p_2+u_4p_4\rangle=0.} \tag{4}
$$

The last rank-two corrections in $Q_e$ are essential at finite amplitude. Search for $Q_o\succeq\epsilon I$ on odd $W^\perp$ and $Q_e\succeq\epsilon I$ on even $L^\perp$ with $\epsilon>0$. The even test need only hold on functions also invariant under height reflection: $d(h_1,h_2,-z)=d(h_1,h_2,z)$ by §2. Together with $d(-h)=d(h)$ this discards every odd azimuthal order from that test. Keep **all** orders of the odd residual, since the reflection there also acts on $X$.

For gaps a cheap sufficient condition, using $|p_4|/g\le r_0(s+5\sqrt{s(1-s)})$ from (3), is, for both $\sigma=\pm1$ and $0\le x\le1$,

$$
 \begin{pmatrix}
 \rho & (5/2)(1-x)u_4\\
 (5/2)(1-x)u_4 & \rho+(1-x)(u_2+\sigma u_4)
 \end{pmatrix}\succeq0. \tag{5}
$$

Test against the two square roots of $1-s,s$ with either relative sign. If this is expensive in margin, **replace** (5) by the sharper test from (3): require both signs of

$$
 \rho+r_0s u_2+r_0^2s^2u_4\ \pm\ 5r_0u_4\sqrt{s(1-s)}\ge0. \tag{5a}
$$

Use $s=t^2/(t^2+(1-t)^2)$ for $0\le t\le1$ and clear the positive squared denominator. This gives two polynomial tests on the unit square, linear in the unknown weights. Use rational sample cuts for discovery and Bernstein subdivision for strict positivity, with exact treatment of zeros if present. Compare the margins of (5), (5a) and the convex case, which drops both. An even strict bound and odd semidefiniteness also suffice. Either certificate forces $d=0$, hence a ball by the chord characterization and regular openness. This implication does not require reconstruction of an indicator from arbitrary covariances.

**Discovery question.** Does the sign come from a short recurrence in the weights, a factorization of the odd blocks, or a small set of exceptional azimuthal orders? Do the two pressures remove the surviving directions of the triangle forms? The natural high-degree symbol of both blocks is

$$
 f(x,y)=\rho(x)+u_2(x)y+u_4(x)y^2,\qquad x,y\ge0,\ x+y\le1. \tag{6}
$$

Here $x$ is the squared physical axial coordinate and $y$ the squared axial component of a perpendicular Fourier direction. There is a useful coincidence: (5) with a strict margin implies the same lower bound on (6), since the allowance in (3) contains $p_2/g=y$, $p_4/g=y^2$. Test whether a much smaller family than the full triangle array suffices to correct the low degrees once (6) has a margin. Fit any apparent recurrence on alternate orders and predict held-out higher orders, including the extreme spin $m=\ell$. Check it symbolically before assigning it mathematical significance.

## 5. Exact high-order implementation and a route past the cutoff

In the computation sections $K$ as an integer denotes the order of the weights, and $m$ in a harmonic index denotes azimuthal order. Neither changes the physical potential or inertia.

1. **Assembly.** At order $K$ use $1\le k\le K$, $0\le p\le K-k$ and both $u_j$ of degree at most $K$ in $x$. Use shifted Chebyshev or Bernstein coordinates with rational conversion. Keep all azimuthal orders. Rotation and reflection about $e$ split the **forms**, without averaging a body or setting its nonzonal coefficients to zero. In each order use $(h_1+ih_2)^m P_\ell^{(m)}(z)$, dropping normalization for exact congruences. Norm squares are rational. Build $S_2$ by the three-term Legendre recurrence and the $\mathcal D$ ratio; compose for $S_4$, and use the same multiplication matrices and their weighted adjoints for $H_j$. Include the full halo before restricting an output. In particular do not square a cropped matrix.
2. **Triangles: one scalar integral for a whole column of spins.** For low degrees substitute $h_+=-s\cos\phi-i\sin\phi$, $z=\sqrt{1-s^2}\cos\phi$, $s=e\cdot n$, as in the rational implementation (working reference not included: research/20270101_principal/triangle/primal.py); integrate even powers by $1/(2j+1)$. For production change the normal weights at fixed $k$ to $P_J^{2k}(s)$, $J=2k,2k+2,\ldots,2K$, where $P_a^b(s)=(1-s^2)^{b/2}P_a^{(b)}(s)$ with the parenthesized superscript denoting ordinary differentiation. This is a rational triangular basis change. Viewed in an arbitrary frame about $n$, the weight with its phase is a degree-$J$ spherical harmonic of the axis $e$ of order $2k$: the phase compensates the rotation of the circle sum. Thus as $e$ varies the operator transforms in angular momentum $J$, so $|\ell-\ell'|\le J\le\ell+\ell'$.

   Write $A_m$ for the coefficient from $Y_{\ell' m}$ to $Y_{\ell m}$ in the unnormalized basis of step 1, for the operator representing the real quadratic form, extended complex linearly. The Legendre addition formula gives the seed

   $$
   B_{\ell j}(s)=\frac{(\ell-j)!}{(\ell+j)!}P_\ell^j(0)P_\ell^j(s),\qquad
   A_0=(2\ell+1)\int_{-1}^1 P_J^{2k}(s)\sum_{j=1,3,\ldots,2k-1} B_{\ell j}(s) B_{\ell',2k-j}(s)\,\frac{ds}{2},
   $$

   with out-of-range $B$ zero. The factor $2\ell+1$ divides by the output norm squared. Set $d_a=a(a+1)$ and $b_{a,m}=d_a-m(m+1)$. Applying the rotation Casimir to the operator (angular momentum acting on the output minus that on the input) gives

   $$
   2d_\ell A_1=(d_\ell+d_{\ell'}-d_J)A_0,\qquad
   b_{\ell,m} A_{m+1}=(d_\ell+d_{\ell'}-d_J-2m^2)A_m-b_{\ell',m-1}A_{m-1}.
   $$

   Use the second relation for $1\le m<\min(\ell,\ell')$. Indeed on this basis raising has coefficient $-1$ and lowering from $m+1$ has coefficient $-b_{\ell,m}$ for $m\ge0$; at zero the two neighboring terms agree by reflection. Multiply by the output norm squared to recover form entries. The spin recurrence is **independent of $k$ at fixed $J$**. Search for exact dependencies or rational recurrences in the smaller seed table indexed by $k,J,\ell,\ell'-\ell$ before storing all the spin blocks. A pattern there could eliminate entire families of tests.

   For maximum input/output degree $N$ including the halo, the seed integrand is a polynomial in $s^2$ of degree at most $N+K$. Over each prime use $N+K+1$ distinct squared nodes and weights solving the moment equations $\sum_i w_i s_i^{2a}=1/(2a+1)$ through that degree. Strip the square root from each odd-order associated polynomial and restore the paired factor $1-s^2$. This avoids approximate quadrature and repeated polynomial convolutions. Check against direct circle expansion in both parities of $m$, including endpoint spins, both Fourier signs and the factor of two on off-diagonals. Use modular arithmetic for discovery and exact rational or verified interval replay for signs.
3. **Discovery and elimination.** Store the upper bands in each parity and spin; a safe half-bandwidth in steps of two degrees is $K+4$. Remove $W,L$ exactly using small rational nullspace bases. Compute ranks, dependencies, minimal supported combinations and the odd and even blocks separately over at least three distinct large primes avoiding all denominators. A nonzero minor gives a rational lower bound on rank. Verify proposed dependencies and upper bounds by exact substitution. Compare triangle only, plus $u_2$, plus both weights with (5), and the convex version. Normalize the coefficient vector by a fixed weighted $\ell^1$ bound; maximize a common margin. Numerical eigenvectors and linear cuts may propose rational weights. For fixed weights certify the signs of (5) by polynomial minors and root isolation or Bernstein subdivision. Certify (6) on the closed triangle, including all edges. Recompute selected finite blocks independently using rationals or directed intervals and verified $LDL^T$. Neither a modular PSD test nor a solver return code is a sign certificate.
4. **A rigorous tail target.** For the odd matrix in an orthonormal spin basis, multiplication by $z$ has edges $b_\ell=\sqrt{(\ell^2-m^2)/(4\ell^2-1)}$. Freeze $m/\ell_0=\mu$ in a high window. The step-two matrix $M_x$ has diagonal $b_\ell^2+b_{\ell+1}^2$ and off-diagonal $b_{\ell+1}b_{\ell+2}$. Its frozen Laurent symbol is $(1-\mu^2)\cos^2(\xi/2)$. The two $\mathcal D$ ratios flip the off-diagonal signs in the limit, giving $y=(1-\mu^2)\sin^2(\xi/2)$ for $S_2$. This derives (6) for the noncompact terms. The fixed triangle terms are small on high degrees: the squared norm of the map $f_\ell\mapsto F_j(f_\ell)$ averaged over frames, relative to $\|f_\ell\|^2$, is

   $$
   \frac{\binom{\ell-j}{(\ell-j)/2}\binom{\ell+j}{(\ell+j)/2}}{4^\ell}
   $$

   for allowed parity and $|j|\le\ell$, and zero otherwise. This follows from equatorial harmonic evaluation and rotation orthogonality. Different degrees are orthogonal for that norm. Bound a high compression of each $K_{kp}$ by summing the products of the two corresponding supremum norms times the maximum angular weight, by Cauchy–Schwarz. The squared factors decrease along allowed degrees and are $O_j(1/\ell)$.
5. **Certify the join as well as the tail.** Here is one concrete sufficient test. On each odd spin sequence indexed in steps of two, put $A=Q_o-\epsilon I$. Take a rational taper $a_i=(i+1)(w-i)$, $0\le i<w$, zero elsewhere, $w$ larger than the bandwidth. Write $c_d=\sum_i a_i a_{i+d}/\sum_i a_i^2$. For every integer translate take the window submatrix $A_{ij}/c_{|i-j|}$ on its intersection with the sequence. Multiply on both sides by the translated diagonal taper and divide by $\sum a_i^2$. Summing gives **exactly** $A$, including windows starting before the first index. No limit at the interface is discarded.

   Prove that each corrected window starting at degree $\ell_0\ge M$ is PSD. Compare with the finite Toeplitz compression of (6) minus $\epsilon$; bound the row-sum error from freezing, the triangle norm above and the inflation $1/c_d-1$ separately. For example, enclose $b_{\ell_0+j}^2$ as $((1+jv)^2-\mu^2)/(4(1+jv)^2-v^2)$ for $v=1/\ell_0\in[0,1/M]$, over the entire window plus halo, $0\le\mu\le1$. Bound adjacent products between the smaller and larger squares. Edges through degrees below $m$ are zero; if the halo reaches this edge, $1-\mu^2$ is itself bounded by twice the halo length divided by $M$. Propagate errors through each product by telescoping, or use subdivided intervals in $(v,\mu)$. Inflation costs at most the sum over bands of their absolute entry bounds times $|1/c_d-1|$, counting both sides. A strictly larger Toeplitz margin proves the test uniformly. Try $w=32,64,128$ and increase $M$ only with a measured error budget. A poor bound may be inconclusive.

   Sum the remaining windows exactly into a finite matrix $B$ (all starts with first degree below $M$, including clipped windows; classify by first **present** degree). Then $Q_o\succeq\epsilon I+B$ on the whole odd space. Check this lower bound on $W^\perp$, and check $\epsilon I+\sum_i M_i B M_i-\sum_j u_j\odot l_j$ on $L^\perp$. Only finite blocks remain, extending the support of $B$ by one degree and including all low weights and constraints. This simultaneous check avoids assuming positivity of the low odd block on $W$ itself. If the cutoff is unaffordable, report the verified finite statement, the necessary tail margin and the unresolved range explicitly.

## 6. Search for a proof-method obstruction at the same time

Look for an axially averaged real polynomial kernel $B(t)=B_0+tB_1$ of odd degrees through $N$, with $d=tD$, $C=tB(t)$, $g=0$. Start with $D=15(1-x)(7x+5)/64$ from the finite-amplitude obstruction. Impose $B(t)W=0$, pole zero, $\langle D\rangle=1$, $\langle LD\rangle=0$, $0\le tD<1$, and the following as **polynomial identities**:

$$
\begin{aligned}
 B(t)(h,h)&=D-tD^2,\\
 T_k[B(t)]&=F_{2k}(D)-t T_k^E(D),\\
 B(t):S_j&=(1-tD)(H_jD-\lambda_j(D)),\qquad j=2,4.
\end{aligned}
$$

Here $T_k$ is the unaveraged circle sum, $T_k^E(D)=\sum_i T_k(h_iD)$. Require every circle, including the full polynomial dependence on the normal; include frequencies up to the maximum degree on either side. Compare coefficients including the halo raised by $S_4,H_4$. For fixed $D$ this is linear in the two matrices. Use the constant term first, allowing $D$ to vary linearly in that test, with $D=\operatorname{diag} B_0$. Solve at $N=5,7,9,13,17,23$ as supported by the pilot. If needed try a rational leading profile found there for the full affine family. Check PSD at $0$ and a rational $t_*>0$ by exact congruence, after quotienting forced kernels. Interpolation then proves PSD throughout. Repeat with (2) imposed as a kernel condition on the order-two block. A signed or rank-defective numerical fit is insufficient.

* An exact leading witness satisfying these identities at $t=0$ defeats a **strict odd** bound for every weight order in (4). It need not defeat even strictness. Redirect effort to that distinction immediately.
* An exact positive-amplitude witness defeats the proposed simultaneous sign argument for **all** polynomial weights, even for the convex comparison. If only (2) kills it, prioritize a quantitative angular trace estimate or a positive-area family of material tests. If it survives (2), identify the lowest missing spatial transport or slice-moment equation. A finite-band realization cannot be a nonball by rank spectrum §3 (working reference not included: research/20261229_principal/rank_spectrum.md). It would be a rigorous counterexample to the relaxation only.
* Failure to find a polynomial witness proves no coercivity. Document exact separating rows at each obstructed finite order and inspect their spin support. For a rapidly migrating negative eigenvector study (6) and the boundary $m/\ell\to1$.

### A physical control at every spherical resonance

Here is a nonzero **leading** witness that the implementation should keep. It explains the choice of $1/8$ for the main search. At $c_n=1/(2n+3)$, $n\ge3$, a strictly coercive odd form in (4) is impossible. Test instead for a forced kernel and a strict even form there. This assertion concerns the proposed identities; the local two-field obstruction (working reference not included: research/20261226_resonance/COMMON_FIELDS.md) already precludes promoting this perturbation to a nearby solution.

Use the real and imaginary parts of $f(\omega)=(\omega_1+i\omega_2)^n$ as separate radial perturbations $1+\eta\Re f$ and $1+\eta\Im f$ of the unit ball. Restore centered scalar inertia by linear maps $I+O(\eta^2)$: the first moments and inertia have zero first variation by degree, and the discrete rotations and height reflection already give centering and diagonal inertia. Take $m_B=\int_B X_3^2$. For $p=X-(h\cdot X)h$, $a=\sqrt{1-|p|^2}$ the complex first variation of $R_h-h\cdot X$ is

$$
 Y_n(h,X)=\frac{f(p-ah)-f(p+ah)}{2a}.
$$

Indeed the two endpoint distances vary by the respective boundary amplitudes divided by $a$. Odd powers of $a$ cancel the denominator, giving a polynomial of angular degree at most $2n-1$. The expansion on a fixed ball after smooth pullback is uniform through tangency: the sum of the two endpoint heights and their product are smooth in the parameters by the quadratic fold argument (working reference not included: research/20261227_principal/log_chord.md) applied with $\eta$ also a parameter. In particular $U_h-U_e=O(\eta)$ uniformly, since all chord products equal $1-|X|^2$ on the ball. Convexity gives $d=\|R_h-h\cdot X\|^2$ in the normalized spatial norm, so $d=O(\eta^2)$ and $Y_n$ is also the first variation of the regression residual.

Sum the two real leading Grams, i.e. take $C_n(h,k)=m_B^{-1}\Re\int_B Y_n(h,X)\overline{Y_n(k,X)}\,dX$. With $dS$ ordinary sphere area and $\sigma_h$ reflection in $h^\perp$, its diagonal is

$$
 D_n(h)=\frac1{4m_B}\int_{S^2}|f-f\circ\sigma_h|^2dS
       =\frac{\int_{S^2}|f|^2dS}{2m_B}(1-x^n).
$$

The first equality integrates the length $2a$ and uses $dS=dp/a$ on each hemisphere. For the second, the isotropic moment pairing of $(b\cdot\omega)^n$ with $(\sigma_h\bar b\cdot\omega)^n$, $b=(1,i,0)$, has only cross contractions because $b\cdot b=0$. The normalized pairing is $(b\cdot\sigma_h\bar b/2)^n=x^n$. In particular $\langle LD_n\rangle=0$ exactly at $c_n$. The triangle equations pass directly to order $\eta^2$.

To check the physical rows, the interior shell potential $\dot N$ is proportional to the solid harmonic $f(X)$ by rotation invariance and harmonicity. Since $\Delta\dot H=\dot N$, the same angular degree gives $\dot H=|X|^2\dot N/(4n+6)$ plus a multiple of $f(X)$. Hence $\dot F=\dot H_{eee}=0$ and $\dot K=(c_n-c)\dot N$. This proves $C_nW=0$ at resonance. Away from it the horizontal gradient of $\dot K$ is nonaffine: keep this as a check that the material row is active.

There is a subtlety at second order: these perturbed bodies do **not** solve the two laws. For each body define $\alpha_j$ by the regression in §1, valid as a regression even off solution. The interior $T_j\chi-\alpha_j$ is $O(\eta^2)$ in pulled-back $L^2$ by the zero first variations above and the coercive pullback Taylor estimate (working reference not included: research/20261226_resonance/SMALL_PARAMETER.md) for the measured gradients. The reference gradients are constant, so the material derivative agrees inside with the fixed-point shell derivative. The error to add on the right of (1) for a convex trial is $(2m)^{-1}\int_\Omega U_h(T_j\chi-\alpha_j)$. Replacing $U_h$ by $U_e$ changes this by $O(\eta^3)$. The latter integral is exactly zero: $R_e=X_3$, and integration by parts gives the regression against $X_3$ of $F$ or $H_{eee}$. Consequently $C_n:S_j=H_jD_n-\lambda_j(D_n)$ for both rows. This supplies all the leading equations, so $Q_o[C_n]=0$ for every choice of weights at $c_n$. The obstruction is independent of the high-frequency cutoff.

For exact controls use $n=3,4$ first, then selected $n$ up to 32 via the polynomial divided difference and ball monomial integration (the common $\pi$ cancels with $m_B$). To avoid expanding both endpoints, set $b=(1,i,0)$ as above, $u=b\cdot p$, $v=b\cdot h$. Then $Y_0=0$, $Y_1=-v$ and $Y_{n+2}=2uY_{n+1}-(u^2-a^2v^2)Y_n$ by the two endpoint roots. Project one spin at a time. At resonance a positive semidefinite compression of $Q_o$ to $W^\perp$ must annihilate the range of this Gram within that subspace. Test whether the observed kernels are precisely these ranges and whether they recur at nonresonant loads. This gives a geometrically specified comparison for any conjectured factorization, including orders beyond those used to select it.

## 7. Twelve-hour budget and release criteria

These are **design estimates**, for a prepared implementation and a separately authorized, idle machine. The clock covers a pilot and computation; implementation and independent mathematical review are separate. Use a CPU pool initially of four low-priority single-thread workers, with no GPU allocation. Split by prime, spin range and independent replay. The work is dominated by exact coefficient generation, sparse elimination and repeated small banded problems. Do not build a dense covariance SDP over all harmonics.

| Wall time | Task and decision |
|---|---|
| 0–0.75 h | Pilot $K=3,5$, degrees 15, 31. Reproduce the ball ($S_2 h_i=((1-2x)h_i+2ze_i)/3$), the old triangle witnesses with primitive rows off, the $21/1744$ and $-1/70$ checks, and the first separating polynomial weight. Check $C_3,C_4$ at and off resonance, direct circle expansion against the fast recurrence, and raw (1) against (4). Time one complete prime, one elimination, a tail bound, a checkpoint/restart and a replay. On mismatch stop. |
| 0.75–3 h | Exact matrix production and dependency analysis at $K=6,8,10$, harmonic degrees 63–127. Start the leading and finite-amplitude adversary systems. Verify new rows survive after quotienting the triangle and diagonal equations. Test both pressures, each alone, and gap costs. |
| 3–8 h | Main discovery at $K=12$ and degrees 127, 191, 255, with a held-out higher band. Extract sparse weights, exact low-spin nullspaces, factor patterns and sharp failure directions. Use $K=16$ or degree 383 only if the measured cost and new information justify it. Divert capacity to the adversary if an exact obstruction is close. |
| 8–11 h | Freeze candidates; spend the largest available blocks on the join and uniform tail or on rational recovery of the complete adversary. If the primary case has resolved early, test the predicted mechanism at $c=1/7$ and the forced kernel at $1/9$ on independent matrices, without sharing an assumed response across loads. |
| 11–12 h | Fresh-process replay from minimal data, certificate checks, list of unresolved inequalities and handoff. Allow up to 15 h only for a prebudgeted decisive replay or a specific remaining tail band. Stop early for a decisive obstruction, a failed pilot or redundant rows. |

At $K=12$ there are $78+26+1=105$ weights including the load multiplier. Through degree 255 there are 32,896 nonnegative-spin labels across both parities. With 17 upper-band slots per label this is at most 58.8 million entries per full weight table, about 235 MB per 32-bit residue table or 470 MB per double table before metadata. Stream primes and reconstruct selected combinations. At $K=16$, degree 383 the same bound is about 265 million entries. Plan for **8–16 GiB aggregate RAM**, 5–12 GiB scratch with rolling checkpoints; remeasure exact coefficient bit growth, sparse fill-in and actual peak resident memory. Avoid retaining Python rational objects for every entry. A $K=12$ three-prime table in four wall hours needs roughly 12,300 stored residues/s aggregate including zero slots; measure end-to-end times for the actual recurrence and reduction. Fit cost separately for assembly, elimination, interval windows and replay from two sizes. Require a projected finish with at least 25% contingency in the relevant stage, else reduce the degree or skip the extension. The analytic tail threshold $M$ is an output, and need not be near 255.

Reconfirm authorization, exclusivity and live capacity before any future launch. Follow the current resource policy (working reference not included: research/20270101_principal/office_future/POLICY.md), including whole-pool protection and the existing admission and monitoring rules even for CPU-only work. One operator, fresh namespace, bounded cooperative units, timestamped atomic shards keyed by source/configuration digest, basis, prime, spin, halo and order; save pivot minors, failed reconstructions, exact coefficients, enclosure logs and last complete shard. Verify restart against a known next shard. Archive a small independent checker with the shortest successful certificate or obstruction. No changes to an existing campaign are needed.

## 8. How the result would change the research

**Uniform certificate with gaps.** Audit the exterior estimates and all normalizations, then promote the exact scalar-inertia result. With a strict margin, test a rational interval of $c$ by keeping the weights fixed and enclosing the moving low-dimensional constraints. Next redo the regression with $q_h=h^TJ^{-1}h$, $X_h=h^TJ^{-1}X/q_h$ and reference rank $X_h$; the gap-weighted line integration itself works at arbitrary tilt. The spherical band and spin reduction generally changes. Do not claim that an affine change of variables transfers this certificate unchanged.

**Convex certificate only.** Extract the signed combination of $p_2,p_4$ whose cost blocked (5). The next mathematical question is a specific exterior inequality against the same $U_h$, including where it needs improvement in $x$ and in $s$. A proof using only $u_2$ would remove the second pressure estimate while retaining the material law through $W,L$.

**Exact obstruction or no separation.** Distinguish a verified all-weight witness from a finite negative search. In the former case stop raising the dual degree and test which spatial condition restores separation. In the latter case report the unproved step, the smallest failing spin and a reproducible vector or unresolved tail bound. A candidate route beyond covariance is to keep the slice-offset weights in the triangle identity and the vertical derivatives of the rank; the harmonic-rank criterion (working reference not included: research/20261230_global/HARMONIC_RANK.md) specifies a sufficient geometric endpoint. No finite angular fit, positive or negative, resolves the original conjecture by itself.
