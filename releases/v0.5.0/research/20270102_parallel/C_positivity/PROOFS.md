# Proofs and exact constructions

Notation follows `GOAL.md`, `THEOREM.md`, and branch G.  `B` is the unit
ball, `dm=dx/|B|`, `V=m(\Omega)>0`, `\chi=\chi_\Omega`, and
`\widehat f(\xi)=\int f(x)e^{-ix\cdot\xi}dx` (unnormalized).

## 1. The common angular measure and the matrix inequality

Define the probability measure on `S^2`
\[
  d\mu_\Omega(v)=\frac{1}{V|B|(2\pi)^3}
  \left(\int_0^\infty|\widehat\chi(rv)|^2r^2\,dr\right)d\Omega(v).
\]
Equivalently, for bounded `q` on `S^2`,
\[
  \int_{S^2}q(v)\,d\mu_\Omega(v)
  =\frac{1}{V|B|(2\pi)^3}
     \int_{\mathbb R^3}q(\xi/|\xi|)|\widehat\chi(\xi)|^2\,d\xi . \tag{1}
\]
Its total mass is one because `(2\pi)^{-3}\int|\widehat\chi|^2=|\Omega|=V|B|`.
For the whole-space Fourier multiplier `T_p` with symbol `p(\xi/|\xi|)`,
Plancherel in `L^2(\mathbb R^3,dm)` gives
\[
  \frac1V\|T_p\chi\|^2_{dm}
  =\int_{S^2}|p(v)|^2\,d\mu_\Omega(v). \tag{2}
\]
If `p\in W(e,c)` and `T_p\chi` is constant on `\Omega`, then for the finite
probe list `f_i` and the orthogonal projection `P` (identity on
`E=B\setminus\Omega`, replacement by the mean on `\Omega`),
`L_i(p)=<Pf_i,T_p\chi>_B`.  Projection and restriction are contractions, hence
\[
  \mathcal H(p,p)\le \frac1V\|T_p\chi\|_{L^2(\mathbb R^3,dm)}^2
  =\int_{S^2}p(v)^2\,d\mu_\Omega(v). \tag{3}
\]
Polarization yields
\[
  \boxed{\ \mathcal H|_{W(e,c)}\preceq
  M_\mu:=\left[\int_{S^2}p_i(v)p_j(v)\,d\mu_\Omega(v)\right]\ }
\tag{4}
\]
in every basis of `W(e,c)`, with the same `\mu_\Omega` for all symbols and
all compatible probe spaces.  For any finite list `q_j\in W(e,c)`,
\[
  \sum_j\mathcal H(q_j,q_j)
   \le\int_{S^2}\sum_j q_j(v)^2\,d\mu_\Omega(v). \tag{5}
\]

## 2. Spherical moment consistency and positivity

* `\mu_\Omega` is even because `|\widehat\chi|^2` is even.
* `\int 1\,d\mu_\Omega=1`.  The covariance `P=\int vv^\top\,d\mu_\Omega` is
  PSD with `\operatorname{tr}P=1`.
* All moment matrices `\int p_i p_j\,d\mu_\Omega` for polynomials of
  degree at most four are positive semidefinite; `M_\mu` in (4) is their
  principal block of degree up to eight.
* If `T_p\chi=c_p` on `\Omega`, then
  \[
    \int_{S^2}p\,d\mu_\Omega
      =\frac1V\langle\chi,T_p\chi\rangle_{dm}
      =c_p . \tag{6}
  \]
  Thus the first moments of the physical symbols under `\mu_\Omega` equal
  their interior response constants.

## 3. Sharp density floor from the second ordinary moment

Let `b=|\Omega|^{-1}\int_\Omega x\,dx`, `T=5|\Omega|^{-1}\int_\Omega
(x-b)(x-b)^\top dx`, and `s_v^2=v^\top Tv/5` be the variance of the
projected coordinate `v\cdot(x-b)` under probability volume on `\Omega`.
Let `g_v` be the probability density of `v\cdot x`.  Since
`\widehat\chi(rv)=|\Omega|\widehat g_v(r)` and `g_v` is real,
one-dimensional Plancherel on the half-line is
\[
  \int_0^\infty r^2|\widehat g_v(r)|^2\,dr
   =\pi\int_{\mathbb R}|g_v'(s)|^2\,ds .
\]
(Indeed `|\widehat g|^2` is even, so the full-line Plancherel gives twice the
half-line integral, with factor `1/(2\pi)`.)  Converting from surface area
`d\Omega=4\pi d\sigma` gives
\[
  \rho_\mu(v):=\frac{d\mu_\Omega}{d\sigma}(v)
   =\frac{|\Omega|}{2\pi}\int_{\mathbb R}|g_v'(s)|^2\,ds . \tag{7}
\]

### Sharp one-dimensional inequality

Let `g\ge0` be a probability density on `\mathbb R` with variance `s^2` and
finite derivative energy.  Put
\[
  R=\sqrt7\,s,\qquad b(s)=\frac{15}{16R}
     \left(1-\frac{s^2}{R^2}\right)_+^2 .
\]
Then `\int b=1`, `\int s^2b=s^2`, and direct differentiation gives
\[
  \int_{\mathbb R}(b')^2\,ds=\frac{15}{7R^3}=\frac{15}{7^{5/2}s^3}. \tag{8}
\]
Inside `|s|<R`, `-b''(s)=15/(4R^3)(1-3s^2/R^2)`; outside it is zero.  The
formula `15/(4R^3)(1-3s^2/R^2)` extended to all `s` is everywhere no larger
than `-b''` (outside `R` it is negative while `-b''=0`).  Using the same mass
and second moment,
\[
  \int g' b'=-\int g b''\ge
  \int g\,\frac{15}{4R^3}\left(1-\frac{3s^2}{R^2}\right)\,ds
  =\frac{15}{4R^3}\left(1-\frac{3}{7}\right)
  =\frac{15}{7R^3}. \tag{9}
\]
Cauchy--Schwarz and (8) give
\[
  \int|g'|^2\ge\frac{(15/(7R^3))^2}{15/(7R^3)}
  =\frac{15}{7R^3}. \tag{10}
\]
Apply (10) to `g=g_v`, with `s^2=v^\top Tv/5`, so `R^2=7v^\top Tv/5`:
\[
  \rho_\mu(v)
   \ge\frac{V|B|}{2\pi}\frac{15}{7}
       \left(\frac5{7v^\top Tv}\right)^{3/2}
   =\lambda_*\frac{V}{(v^\top Tv)^{3/2}},
  \qquad
  \lambda_*:=\frac{10}{7}\left(\frac57\right)^{3/2}
   \approx0.86240 . \tag{11}
\]
Since `v^\top Tv\le\lambda_{\max}(T)`,
\[
  \boxed{\ \frac{d\mu_\Omega}{d\sigma}(v)\ge\kappa_*:=
  \frac{\lambda_*\,V}{\lambda_{\max}(T)^{3/2}}>0
  \quad\text{for all }v\in S^2\ } \tag{12}
\]
and the directional form (11) is strictly stronger for anisotropic `T`.
The bound is scale invariant.  The earlier cosine estimate gave only
`\lambda=32\sqrt{10}/(63\pi)\approx0.5113`; (11) improves it by a factor
about `1.687`.

## 4. Strengthened trace and list inequalities

Write `\mu_\Omega=\kappa_*\sigma+\nu`, `\nu\ge0`, `\nu(S^2)=1-\kappa_*`.
For any functions `q_j` and `K=\sum_jq_j^2`,
\[
  \int K\,d\mu_\Omega\le
  \kappa_*\sum_j\|q_j\|_{L^2(\sigma)}^2
  +(1-\kappa_*)\sup_{v}K(v). \tag{13}
\]
Together with (5),
\[
  \boxed{\ \sum_j\mathcal H(q_j,q_j)\le
  \kappa_*\sum_j\|q_j\|_{L^2(\sigma)}^2
  +(1-\kappa_*)\sup_v\sum_jq_j(v)^2\ } \tag{14}
\]
For an orthonormal family in an `r`-dimensional subspace of `W(e,c)`, the
first term is `\kappa_*r` and the supremum is at most `14`, so
\[
  \sum_{j=1}^r\mathcal H(q_j,q_j)\le14-(14-r)\kappa_*,
  \qquad 1\le r\le8. \tag{15}
\]
In particular `r=8` gives the joint trace threshold
\[
  \sum_{j\le8}\lambda_j(Y_2\oplus Y_4)\le14-6\kappa_* . \tag{16}
\]
The physical `Y_2` subspace `V_2(e)` has pointwise bound `5` and dimension
three, giving
\[
  \sum_{j\le3}\lambda_j(Y_2)\le5-2\kappa_* . \tag{17}
\]
All thresholds are strict improvements because `\kappa_*>0`; `r=1` also gives
the operator bound `\lambda_{\max}(\mathcal H|_{W})\le14-13\kappa_*`.

## 5. Sharp pointwise physical kernel

Let `p_1,\ldots,p_8` be an orthonormal basis of `W(e,c)` and
`K_W(v,c)=\sum p_a(v)^2`.  Then `\int K_Wd\sigma=8` and `K_W\le14` because
`W(e,c)\subset Y_2\oplus Y_4` and the full addition kernel is `14`.
At `v=e`, the full evaluation kernel is
`K_{Y_2\oplus Y_4}(v,e)=5P_2(e\cdot v)+9P_4(e\cdot v)`.  Both zonal pieces
belong to `W(e,c)`: the first list contains `(e\cdot v)^2`, supplying `P_2`;
a combination of second-list generators, e.g.
`q(v)(v_1^2+v_2^2-2v_3^2)` with `q=(e\cdot v)^2-c`, has a nonzero `Y_4`
zonal projection independent of `c`, and subtracting the `P_2` part supplies
`P_4`.  Hence the full evaluation kernel at `e` lies in `W(e,c)`, so
\[
  \boxed{\ \sup_{v\in S^2}K_W(v,c)=K_W(e,c)=14
  \quad\text{for every }e,c.\ } \tag{18}
\]
Similarly the physical three-dimensional `Y_2` space contains the zonal
`P_2`, so its supremum is `5`, sharp at `v=\pm e`.
`kernel_projection.py` checks the exact polynomial `K_W(t,c)`, its pole
value `14`, and average `8`.

## 6. Exact rational certification and pilot thresholds

Use `\kappa_{\rm lo}=\lambda_{\rm lo}V/U`, where
\[
  \lambda_{\rm lo}=\frac{169}{196}
   <\frac{10}{7}\left(\frac57\right)^{3/2}
   \quad(\sqrt{5/7}>169/200),
\]
`L` is an exact Gershgorin upper bound for `\lambda_{\max}(T)`, and
`U=L\sqrt[\uparrow]{L}\ge L^{3/2}`.  Then `\kappa_{\rm lo}<\kappa_*`, so
`T_{14}^{\rm safe}=14-6\kappa_{\rm lo}` and
`T_3^{\rm safe}=5-2\kappa_{\rm lo}` are safe upper bounds for the necessary
thresholds.  `common_measure.py` uses exact `Fraction` arithmetic and stored
lower matrices/sums.

With this sharpened floor the first sampled universal joint exclusions are:
unit 2 depth 8, unit 5 depth 6, unit 8 depth 8, unit 9 depth 8, unit 11
depth 8, **unit 12 depth 8 (new)**, unit 15 depth 9; units 3,4,6,7,10,13,14
are not joint-excluded at sampled depths.  In addition unit 3 depth 10 is a
new first-law exclusion from (17) (`sums8[0]/8=4>T3`), absent from earlier
criteria.  For unit 12 depth 8, `T14≈9.1932` versus `sums8/8=9.75`; unit 8
depth 8 `≈9.3333` versus `11.75`; unit 15 depth 9 `≈9.6892` versus `13.375`.
Exact rational certificates are in `common_measure.log`.

## 7. Off-diagonal dual and an exact separation from trace

For a physical subspace `W`, (4) is equivalent to: for every `Z\succeq0` on
`W`,
\[
  \operatorname{tr}(Z\mathcal H|_W)
  \le \int_{S^2}p(v)^\top Zp(v)\,d\mu_\Omega(v)
  \le \kappa_*\operatorname{tr}Z
      +(1-\kappa_*)\max_{v\in S^2}p(v)^\top Zp(v). \tag{19}
\]
The scalar trace test is `Z=I`; rank-one `Z=uu^\top` already gives constraints
not implied by trace.

**Exact synthetic separation.**  Let `\varphi=\sqrt{15}xz`.  It is a unit
vector in `L^2(\sigma)`, belongs to `V_2(e_3)` (hence `W(e_3,c)` for all
`c`), and
\[
  \|\varphi\|_{L^2(\sigma)}^2=1,\qquad
  \max_{S^2}\varphi^2=\frac{15}{4}.
\]
Let `\mathcal H_0=5|\varphi\rangle\langle\varphi|` and `\kappa=3/4`.
Scalar trace tests pass:
\[
  \operatorname{tr}_{W}\mathcal H_0=5<\frac{19}{2}=14-6\kappa,
  \qquad \text{smallest-eight full-space sum}=0,
\]
but the rank-one dual fails:
\[
  \mathcal H_0(\varphi,\varphi)=5
  >\kappa+(1-\kappa)\frac{15}{4}=\frac{27}{16}.
\]
Thus no probability measure with floor `\kappa` satisfies (4) for this
`\mathcal H_0`, while the strengthened scalar trace criteria accept it.
`offdiagonal_certificate.py` checks `5>27/16` and `5<19/2` exactly.

**Fixed-loading physical trace observation.**  For stored unit 2 depth 4,
at `e=e_3,c=0`, the exact value of `\operatorname{tr}\mathcal H|_W` is
\[
  \frac{136446406922195759045898104525841159947462113292894435081118353}
       {329547841107800740101378944718402486845373660834361811927040}
  \approx414.0413,
\]
above `T14≈9.0465`, while the full-space spectral trace bound at that depth
is only `0.25`.  This is an exact exclusion for the indicated loading, not
for all `(e,c)`; numerical sampling over axes and `c` gives no smaller value
in the explored set, but a global lower bound over all `(e,c)` is not proved
and is not claimed.  It is a concrete target for `(e,c)`-optimized dual
certificates.

## 8. Artificial measures: repaired statement

Let `\mu` be a true angular measure from an indicator, and let `f(v)` be a
certified lower density with `\mu\ge f\sigma` and
`\int f\,d\sigma=\kappa<1` (for example `\kappa_*`, or `(1-\varepsilon)`
times the directional floor (11)).  Write
\[
  \mu=f\sigma+\nu,\qquad \nu\ge0,\qquad \nu(S^2)=1-\kappa>0 .
\]
Let `D=\sum_{\ell=0}^8(2\ell+1)=81`.  The moment vector
`(\int p\,d\nu)` over spherical polynomials of degree at most eight lies in
the convex hull of point-evaluation vectors.  By Carathéodory, the
probability measure `\nu/(1-\kappa)` is moment-equivalent through degree
eight to a finite sum of at most `D+1=82` point masses.  Symmetrizing with
antipodes (`\delta_v+(\delta_{-v})/2`) preserves all even moments through
degree eight and gives an even atomic measure `\nu_{\rm atom}` with at most
`164` atoms.  Then
\[
  \mu_{\rm art}=f\sigma+\nu_{\rm atom} \tag{20}
\]
has exactly the same polynomial moments through degree eight as `\mu`, hence
the same `M_\mu` on products of physical symbols (degree at most eight), and
satisfies every finite-moment and fixed-`H` constraint depending only on
those moments, as well as the floor `\mu_{\rm art}\ge f\sigma`.  But it has
atoms and is not absolutely continuous, whereas every actual `\mu_\Omega`
has an `L^1` density with respect to `\sigma` and no atoms.  Thus no
finite-degree positivity/matrix relaxation characterizes indicator measures.
This repairs the earlier naive `\kappa\sigma+(1-\kappa)\delta` example,
which need not satisfy the matrix inequality for a given `H`: the atomic
part must match the actual moments first.

## 9. Finite-depth structural obstruction

Fix any finite probe space and a ball `B_t`, `0<t<1`.  For a nonzero
`p\in W(e,c)`, `g_p=T_p\chi_{B_t}` vanishes inside `B_t` (meanzero harmonic
content) but is a nonzero decaying potential field outside the reference ball
`B`; hence `\|g_p\|_{\mathbb R^3,dm}^2>\|g_p\|_{L^2(B,dm)}^2`.  For every
finite-dimensional probe space, self-adjointness and projection give
`\mathcal H(p,p)\le\|g_p\|_B^2/V`, so
\[
  \int_{S^2}p^2\,d\mu=\frac1V\|g_p\|_{\mathbb R^3}^2>\mathcal H(p,p)
\]
strictly for every nonzero `p`; compactness gives a positive definite margin
`M_\mu-\mathcal H|_W\succ0`.  A smooth small zonal higher-harmonic
perturbation of the ball that is not an ellipsoid changes all quantities
continuously, so the strict inequality persists for sufficiently small
amplitude.  Therefore:

> **No fixed finite-depth common-measure matrix test can exclude all
> non-ellipsoids.**  Passing a fixed finite-depth test is compatible with
> non-ellipsoidal geometry, even with strict margin.

This is compatible with the pilot exclusions: those exclude particular
bodies at particular depths, not a whole neighborhood of the ball uniformly
in depth.  To prove global rigidity one must use the limit over all probe
degrees/depths or additional analytic/ordinary-moment information not
captured by the finite-degree measure relaxation.  In particular:
* finite-moment positivity and the density floor alone cannot suffice
  (atomic quadrature (20));
* finite depth alone cannot suffice (strict ball margin);
* the missing input is infinite-depth/analytic compatibility of
  `\mu_\Omega` with the ordinary moments of `\Omega` and the actual
  indicator constraint, or a uniform family of certificates as depth grows.

## 10. Depth-4 all-`(e,c)` exclusion is IMPOSSIBLE for unit 2 (rigorous obstruction)

This section settles the open quantitative target of §7 / HANDOFF item 8 in
the **negative**, and corrects the earlier numerical belief.

**Theorem 10.1 (exact obstruction loading).**  For stored pilot unit 2 at
depth 4, at the symmetry-axis loading `e=e_3`, `c=14/125`, the true depth-4
compression satisfies
\[
  \mathcal H_4|_{W(e_3,14/125)}\ \prec\ M_\mu
\]
strictly.  Hence **every** common-measure necessary condition (matrix, dual,
rank-one, trace) holds there, and no depth-4 common-measure certificate can
exclude this loading.  The all-axis, all-material-parameter depth-4 exclusion
target is therefore impossible.

*Proof.*  At `e=e_3` the eight selected generators are
`zx,zy,zz` and `(z^2-c)\{x^2,xy,xz,y^2,yz\}` (the `zz` second-list generator
is dependent because `g_{xx}+g_{yy}+g_{zz}` has mean-zero part in the
first-list span, for every `c`).  Their mean-zero harmonic rows give
`B(c)=B_0+cB_1` with exact rational `B_0,B_1` (`dip_certificate.build_B0_B1`).
With `G(c)=B N B^\top` and `HW(c)=B\,\mathcal H_4\,B^\top`,
\[
  \operatorname{tr}(c):=\operatorname{tr}\big(\mathcal H_4|_{W(e_3,c)}\big)
   =\operatorname{tr}(G^{-1}HW)=P(c)/Q(c),\qquad Q=\det G>0 .
\]
Exact Lagrange interpolation through `c=0,\dots,20` gives **`\deg P=\deg Q=4`**,
verified at the extra rational points `1/2,-3,25,11/100,1/7`.  At `c=14/125`,
\[
  \operatorname{tr}(14/125)=0.6556179499\ldots
   <\kappa_{\rm lo}=0.8255828280\ldots
\]
(exact `Fraction`; `verify_exact.log`).  The compression
`\mathcal H_4=L^\top G^{-1}L/V\succeq0`, so on the 8-space
`\lambda_{\max}(\mathcal H_4|_W)\le\operatorname{tr}(\mathcal H_4|_W)=0.6556`.
The density floor (12) gives `M_\mu\succeq\kappa_* I_W` with
`\kappa_*\ge\kappa_{\rm lo}=0.8256`.  Therefore
\[
  \lambda_{\max}(\mathcal H_4|_W)\le0.6556<0.8256\le\kappa_*
   \le\lambda_{\min}(M_\mu),
\]
i.e. `\mathcal H_4|_W\prec M_\mu`.  All consequences (4),(5),(14),(19) hold.
The computation was repeated on the **true** compression recomputed exactly
from the frozen shape (`verify_exact.py`, `science.assemble` + exact
`G^{-1}`); `\mathcal H_{\rm true}-\mathcal H_{\rm lo}\succeq0` was checked, and
the trace agrees to 10 decimals (stored width `\sim10^{-42}`).  ∎

**Theorem 10.2 (Sturm window, minimum, limiting regimes).**  With
`F(c)=P(c)-T_{14}Q(c)` (`T_{14}=14-6\kappa_{\rm lo}`), `\deg F=4` and `F` has
exactly two real roots.  Since `Q>0`, `\operatorname{tr}(c)<T_{14}` exactly
between them.  A certified rational sub-window is
\[
  c\in\Big(\tfrac{13660649975}{137438953472},\
            \tfrac{8519729575}{68719476736}\Big)
   \approx(0.099394,\ 0.123978),
\]
containing `11/100` and `14/125`.  The global minimum over `c\in\mathbb R` at
`e_3` is `\operatorname{tr}_{\min}=0.6544041260\ldots`, bracketed at
`c\in(1921613049/17179869184,\ 960806525/8589934592)\approx0.1118526`
(unique critical point of `P'Q-PQ'` in `(0,1)`).  Limiting regimes:
`\operatorname{tr}(0)=414.0413`, `\lim_{c\to\pm\infty}\operatorname{tr}
=P_{\rm lead}/Q_{\rm lead}=1574.0764`, both `>T_{14}`.  Thus the dip is an
isolated resonance, not a large-`c` or `c=0` effect.  (`dip_certificate.log`.)

**Mechanism (near-null resonance).**  The generalized spectrum of
`\mathcal H_4` against the angular Gram `N` has eight small eigenvalues
`0.033,0.034,0.034,0.058,0.066,0.066,0.146,0.179` summing to `0.6169`
(the Ky Fan minimum of `\operatorname{tr}(\mathcal H_4|_W)` over all 8-spaces;
the stored lower Riemann bound is `sums8[1]/8=0.25`).  The dip value `0.654`
nearly attains this minimum: at `c^*\approx0.1113` the physical subspace
`W(e_3,c^*)` rotates into near-alignment with the eight-dimensional near-null
space of the depth-4 compression.  This is why the finite-depth test is blind
there (cf. §9), now exhibited concretely for a stored body and loading.

**Correction.**  HANDOFF item 8 and §7 previously reported that numerical
axis/`c` sampling "shows no smaller value" than the fixed-loading trace
`\approx414`.  That sampling used `c\in\{-10,-1,0,1/3,1,2,10\}` and missed the
resonance at `c\approx0.11`.  The all-`(e,c)` depth-4 lower bound is **false**;
the exact minimum is `\approx0.654`, far below `T_{14}\approx9.05`.

## 11. Resolution by the common-measure depth hierarchy

`W(e_3,c)` is depth-independent, so the same `B(c)=B_0+cB_1` and `Q=\det G`
serve every depth; only `P_n` changes with `\mathcal H_n`.  Exact Sturm on
`F_n=P_n-T_{14}Q` (`certificate_hierarchy.log`):

| depth `n` | `\deg P_n` | real roots of `F_n` | `\min_c\operatorname{tr}_n(e_3,c)` | vs `T_{14}=9.0465` |
|---|---|---|---|---|
| 4 | 4 | 2 | 0.6544 | **below** (obstruction) |
| 6 | 4 | 0 | 12.9108 | above (all `c` excluded) |
| 8 | 4 | 0 | 622.864 | above |
| 10 | 4 | 0 | 23315.5 | above |

At depths 6/8/10, `F_n` has **no real root** and `F_n>0`, so
`\operatorname{tr}_n(e_3,c)>T_{14}` for **every** `c\in\mathbb R` (including
`c\to\pm\infty`, where `\operatorname{tr}_6\to76805`).  The obstruction loading
`(e_3,c^*\approx0.1113)` is the global worst axis/parameter at every depth
(float scan, labelled): the trace there grows
`0.845\to17.68\to818.8\to32658` across depths 4/6/8/10, the monotone
`\mathcal H_n(p,p)` divergence of THEOREM §3.

**All-axis resolution at depth 6 (rigorous, c-independent).**  The first-law
space `V_2(e)=\operatorname{span}\{(e\cdot v)v_i\}_{\rm meanzero}` is
c-independent.  Exactly, `\operatorname{tr}(\mathcal H_6|_{V_2(e_3)})=8.42725083`
`>T_3=5-2\kappa_{\rm lo}=3.3488` and `>5` (`verify_exact.log`).  The stored
reflection-frame diagnostic `first_all=True` at depth 6 (exact Sylvester on
`\mathcal H_6`, replayed) excludes **every axis** by the scalar first-law test;
since the first-law symbols do not depend on `c`, this excludes **every
`(e,c)`**.  The common-measure threshold `T_3<5` only strengthens it.

**Stronger representation.**  The single indicator measure `\mu_\Omega` ties
all depths: `\mathcal H_n|_{W}\preceq M_\mu` for every `n` with the *same*
`M_\mu`.  At the dip loading the depth-4 constraint is satisfiable
(Theorem 10.1) but the depth-6 constraint is violated
(`\operatorname{tr}_6=17.68>T_{14}`).  The joint hierarchy
`\{\mathcal H_n|_W\preceq M_\mu\}_n` is therefore strictly stronger than any
fixed finite depth, and resolves the depth-4 blind spot at depth 6.  The
minimal exclusion depth for the worst loading of unit 2 is 6.

**Comparison with existing scalar and axis-specific tests (unit 2).**
At the obstruction loading `(e_3,c^*\approx0.1113)` every depth-4 test fails
to exclude, and the depth-6 tests succeed:

| test (threshold) | depth 4 | depth 6 |
|---|---|---|
| full-space scalar joint `\sum_{j\le8}\lambda_j\le14` (`sums8[1]/8`) | `0.25` — no exclusion | `3.5` — still `<14` |
| strengthened common-measure joint `\operatorname{tr}(\mathcal H|_W)\le T_{14}=9.05` | `\min_c0.654` — **fails** (dip) | `\min_c12.91>T_{14}` — excludes (e_3, all c) |
| scalar first-law axis (`first_all`, reflection Sylvester) | `False` — fails | `True` — **excludes every axis** |
| common-measure first-law `\operatorname{tr}(\mathcal H|_{V_2(e)})\le T_3=3.35` | `0.38` — fails | `8.43>T_3` — excludes |
| axis-specific `z_first`/`z_joint` (stored) | `False`/`False` | `True`/`False` |

The full-space scalar joint test excludes unit 2 only at depth 8+
(`sums8[1]/8=0.25,3.5,46,71.25` for depths 4/6/8/10).  The decisive depth-6
all-`(e,c)` exclusion is the **c-independent first-law axis test**
(`first_all=True`), which the common-measure strengthening (`T_3<5`) only
reinforces; the new common-measure joint Sturm certificate at `e_3` is an
independent all-`c` confirmation at the worst axis.

## 12. c-independent core reduction (stronger common-measure representation)

Define the **c-independent core**
\[
  S(e):=\bigcap_{c\in\mathbb R}W(e,c)=V_2(e)\oplus K(e),
  \qquad K(e)=\{u+\varphi_0(u):u\in\ker\psi\},
\]
where `W(e,c)=V_2(e)\oplus\{u+\varphi_0(u)-c\psi(u):u\in V_4(e)\}` is the graph
decomposition (`V_4(e)\subset Y_4` and the `Y_4`-projection are c-independent;
`\psi:V_4(e)\to U_2(e)` is the c-linear tilt into the 2-dim `m=\pm2`
complement).  `\dim S(e)=6` (verified exactly at `e_3`, generically elsewhere).
Operationally `S(e)=W(e,0)\cap W(e,1)` (`exact_S.core_S`, exact Fraction
nullspace intersection).

Since `S(e)\subset W(e,c)` for every `c` and `\mathcal H_n\succeq0`,
\[
  \boxed{\ \operatorname{tr}(\mathcal H_n|_{W(e,c)})\ \ge\
   h_n(e):=\operatorname{tr}(\mathcal H_n|_{S(e)})\quad\text{for all }c.\ }
\]
This reduces the all-`c` exclusion to a **c-independent** 6-dimensional trace.
At depth 6, exactly,
\[
  h_6(e_3)=\frac{2249562232762204366640442387684277384233142667807008958303141}
   {188313052061600422915073682696229992483070663333921035386880}
   =11.9458646553\ldots>T_{14}=9.0465\ldots
\]
(`exact_S.log`).  At every exact rational sphere point probed,
`h_6(e)\ge h_6(e_3)` with enormous margin (e.g. `h_6(3,4,12)/13=14880.4`,
`h_6(1,2,2)/3=67352.0`).  A float scan gives `\min_e h_6=h_6(e_3)`, `e_3` the
unique global minimiser, with `h_6(e)-h_6(e_3)\gtrsim10^5\sin^2\theta` and
azimuthal ripple `<0.3\%`; `e_3` is an isotropic strict minimum (the `D_{3h}`
symmetry of the `m=3` body forces an isotropic Hessian at the axis).

Consequently `\operatorname{tr}_6(e,c)\ge h_6(e)\ge h_6(e_3)=11.95>T_{14}` for
all `(e,c)` — an all-axis, all-parameter common-measure depth-6 certificate.
The inequality `\operatorname{tr}_6\ge h_6` and the value `h_6(e_3)>T_{14}` are
**rigorous**; the global minimality `\min_e h_6=h_6(e_3)` is verified
numerically and at all exact rational probes (labelled), while the rigorous
all-axis coverage at depth 6 is independently secured by `first_all=True`
(§11).  Closing `\min_e h_6=h_6(e_3)` rigorously (a degree-6 `D_{3h}`-invariant
positivity on `S^2`) is the remaining step to make the core certificate fully
exact for all axes; it is not needed for the exclusion, which §11 already
establishes.
