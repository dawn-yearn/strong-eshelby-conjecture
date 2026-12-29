# A line spectral inequality and the loading operator

> Selected AI-assisted working note. Not an independently verified proof. Unreleased dependencies are explicitly marked; the selection is not a complete proof archive. Original source SHA-256: `7AEFC738C85015960883A2E2A59AC556B187BB8AB61CBD1A985FDB79826E1EC3` (before public link formatting).

28 December. This is a direct three-dimensional calculation. All results use the original Lipschitz hypothesis. It does not require convexity or a smooth lift. In particular the positive line forms in (1) below remain positive for disconnected sections.

## 1. A one-dimensional spectral form

For $v\in S^2$, write $x=p+s v$, $p\perp v$, $D=\{s:p+s v\in\Omega\}$. For scalar $u$ on the body set
$$
 L_v u(p,s)=\frac12\int_D\frac{u(p,s)-u(p,r)}{|s-r|}\,dr ,
 \qquad L=\langle L_v\rangle
 =\int_\Omega\frac{u(x)-u(y)}{4\pi |x-y|^3}\,dy
$$
where the last equality denotes action on $u$ and angle brackets are probability area. Use the volume inner product in the body. For vector $f$ put
$$
       E_v(f)=\langle v\cdot f,(L_v-I)v\cdot f\rangle_\Omega .
$$
For $f=\nabla B$, with $B$ the restriction of a $C^2$ function up to and across the closure with zero boundary trace,
$$
 \boxed{\quad E_v(\nabla B)\ \ge\
   \frac12\int_{p\in v^\perp}\sum_{I\subset D}
       \inf_{\alpha,\beta}\int_I
             |\partial_v B-\alpha-\beta s|^2\,ds\,dp\quad}         \tag{1}
$$
where the sum runs over interval components. More precisely one may **add** on the right
$$
 \frac14 \int_{p\in v^\perp}\sum_{I\ne I'}\int_I\int_{I'}
          \frac{|\partial_v B(p,s)-\partial_v B(p,r)|^2}{|s-r|}
                                                           \,dr\,ds\,dp .
$$

Indeed on one interval the operator preserves polynomials of degree at most $j$, and the coefficient on $s^j$ is $H_j=1+1/2+\cdots+1/j$ for $j\ge1$, zero on constants. Divide the difference of powers by $s-r$, then integrate on either side of $s$. Symmetry now diagonalizes the operator in the shifted Legendre basis. For each interval the input $\partial_v B$ has mean zero. Its first mode has eigenvalue one and all higher ones at least $3/2$. These lower bounds follow by testing the form on finite orthogonal projections and passing to the limit by polynomial density, with nonnegative remaining Dirichlet energy. Interactions of different intervals are the displayed positive term. If $B\not\equiv0$ and equality to zero holds in the spherical average of $E_v$, $B$ is quadratic. Indeed almost all its line restrictions are quadratic on each component, hence $\partial_v^3 B=0$ in distributions on the body for almost all $v$, and by polarization all third derivatives vanish. Connectedness, boundedness and zero boundary values force the body to be an ellipsoid. For example take a positive interior maximum after choosing the sign. Its Hessian must be negative definite since a null line would reach the boundary with the same value. The boundary lies on the zero ellipsoid and the open connected body fills its interior.

For any constant matrix $P$, the cross term in $E_v(\nabla B+Px)$ vanishes. In fact $L_v(s)=\tfrac12\int_D\mathrm{sgn}(s-r)dr$ differs from $s$ by a constant on each interval. The affine field by itself has a **nonpositive** form. In the centered coordinates of the chord calculation *(unreleased working reference: `research/20261226_principal/chords.md`)*,
$$
 E_v(Px)=\frac{(v^\top P v)^2}{v^\top J^{-1}v}(1-\delta(v))
                     -v^\top P J P^\top v,\qquad J=\int_\Omega xx^\top .
$$
Use the rank calculation there and Cauchy–Schwarz.

## 2. Two angular identities

Let $\mathbb T=\nabla\Delta^{-1}\operatorname{div}$ denote the whole-space gradient projection, and $T=\partial_{ee}\Delta^{-1}$ the scalar projection multiplier with symbol $t^2=(v\cdot e)^2$ on the Fourier sphere. Inputs on $\Omega$ are extended by zero before applying either operator. Let $Y=D^2N|_\Omega$. Write $g=(I-\mathbb T)(f\chi)$ on all space. One always has
$$
 \boxed{\quad 3\langle E_v(f)\rangle =
          (f,Lf)_\Omega-\int_\Omega f^\top Y f-\|g\|_2^2 .\quad}  \tag{2}
$$
Here and below $L$ acts componentwise. Take $f$ smooth through the closure. In particular $g=0$ for $f=\nabla B$ as in (1).

Under both physical laws $N_e=A\cdot x,\ H_{ee}-cN=Q_0+x^\top Cx/2$, put
$$
 a=e\cdot A,\quad d=1-2c,\quad M=aI+2A e^\top-2C,\qquad U=T+2cL .
$$
Then $Lz=A\cdot x,\ U x=M x$ on the body, $z=e\cdot x$. Indeed $Lx=\nabla N$, and
$\Delta^{-1}(x_i\chi)=x_i N-2\partial_i H$
by the fundamental solution. Differentiating twice along $e$ gives the formula. Moreover
$$
\boxed{\begin{split}
 3\langle(5t^2-d)E_v(f)\rangle
   ={}&(f,U f)_\Omega-\int_\Omega f^\top M f
              +2(f_e,L f_e-A\cdot f)_\Omega\\
     &-2\|g_e\|_2^2-2c\|g\|_2^2 .
\end{split}}                                                  \tag{3}
$$

For the proof let $L_\omega=\langle\omega(v)L_v\rangle$ for an even weight, scalar or matrix. The subtracted kernels of the second derivatives of $N$ give
$$
 L_{3vv^\top-I}=\mathbb T-Y .
$$
Here $\mathbb T$ is restricted after action and $Y$ acts by multiplication. Indeed the delta terms cancel by taking the difference against the value at the pole. This proves (2). For (3) use the angular Hessian of $H_{ee}-cN$ from the log calculation *(unreleased working reference: `research/20261227_principal/log_entropy.md`)*:
$$
 L_{3(5t^2-d)vv^\top+(d-3t^2)I+2ee^\top-6t(ve^\top+ev^\top)}
     =-2(T-c)\mathbb T+2C .
$$
All compositions on the right are made on all space before restriction. Subtract the unwanted terms by the preceding second-derivative formula. With $\mathbb T_e$ the column of scalar multipliers $\mathbb T e$, one gets
$$
 L_{3(5t^2-d)vv^\top}=
 -2(T-c)\mathbb T+2C+(U-a)I+2L ee^\top
  +2[(\mathbb T_e-A)e^\top+e(\mathbb T_e-A)^\top].
$$
For the line form also subtract $2(cI+ee^\top)$, the mean matrix of this weight. The whole-space terms other than $U I$ have form
$$
 -2\|(\mathbb T f)_e\|^2+4(f_e,(\mathbb T f)_e)-2\|f_e\|^2
   +2c(\|\mathbb T f\|^2-\|f\|^2),
$$
which proves (3). No boundary derivative of a singular potential is needed.

## 3. A directional constraint on a solenoidal projection

Taking $f=x$ eliminates the first two terms of each row in the first line of (3), since $Ux=Mx,\ Lz=A\cdot x$. Hence with $g=(I-\mathbb T)(x\chi)$,
$$
 \frac32\left\langle(5t^2-d)
       \left(v^\top Jv-\frac{1-\delta(v)}{v^\top J^{-1}v}\right)\right\rangle
                     =\|g_e\|^2+c\|g\|^2 .                     \tag{4}
$$
The directional deficit here is stronger than the line merging deficit when the inertia is anisotropic. It is zero identically only on balls. For $c\ge0$ the right side is strictly positive off balls. Indeed if $g_e=0$, the decaying gradient projection is independent of $z$ as a potential in the open exterior, hence zero there by continuation from a high half-space and exterior connectedness under the first law. For the explicit potential $N+x\cdot\nabla N$ with Laplacian $\operatorname{div}(x\chi)$, this also forces $x_e=\partial_e(N+x\cdot\nabla N)$ inside. Then $g$ vanishes in the exterior and in the body is the gradient of $|x|^2/2-N-x\cdot\nabla N$. It is orthogonal to this gradient by testing on a compactly supported cutoff. Thus $g=0$, the potential is a constant plus $|x|^2/2$ inside and vanishes on the boundary, proving the ball conclusion. The connected exterior used here follows also by interval sections under the first law.

At $c=0$, the left side of (4) is therefore positive unless the body is a ball. This does not rule out triaxial ellipsoids. Multiplying by a nonscalar matrix on $x$ requires retaining all terms in (3). The resulting tests overlap the rotation moment *(unreleased working reference: `research/20261228_principal/angular_variance.md`)* and energy tensor *(unreleased working reference: `research/20261228_principal/energy_tensor.md`)* calculations.

## Check

[Exact symbolic tests](line_operator_check.py) integrate both sides of (2), (3) on the ball, including cubic and quartic zero-trace gradients and a traceless affine field with nonzero solenoidal projection. An initial implementation mistakenly used $(f,Tf)=\|f_e\|^2$ also for the affine test. This substitution is for zero-extended gradients only. The discrepancy was $-6/25$ at normalized volume one and agreed with independent evaluation by $T x=(I+2ee^\top)x/5$. The corrected tests use that evaluation plus the gradient projection for the mixed term and pass identically as polynomials in the load parameter and the affine coefficient. Equation (3) itself retains $T$ throughout.

## 4. Exact pair square

For a zero-trace $B$ as above define the antisymmetric difference
$$
 D_B(x,y)=2(B(x)-B(y))-(x-y)\cdot(\nabla B(x)+\nabla B(y)).
$$
Then on **each direction**, with no connected-section assumption,
$$
 E_v(\nabla B)=\frac14\int_{v^\perp}\int_D\int_D
                  \frac{D_B(p+s v,p+r v)^2}{|s-r|^3}\,ds\,dr\,dp.       \tag{5}
$$
Indeed on a line write $F=B,\ f=F'$, and take $s>r$. Direct differentiation gives
$$
 \frac{D_B^2}{(s-r)^3}
    =\frac{(f(s)-f(r))^2}{s-r}
        -2\partial_s\partial_r\frac{(F(s)-F(r))^2}{s-r}.
$$
The integral of the mixed derivative over two separate interval components is zero since the primitive is zero at their four corners. Over the ordered triangle of one component it is $\int_I f^2$, since the upper diagonal limit of the $s$-derivative is $f(s)^2$, and the lower edge integrates to zero. Finite unions suffice by exhaustion, using nonnegativity on both squared terms. It follows in particular for every bounded even angular weight $\omega$ that
$$
 \boxed{\quad\langle\omega E_v(\nabla B)\rangle
  =\frac1{8\pi}\int_{\Omega^2}
       \omega\left(\frac{x-y}{|x-y|}\right)\frac{D_B(x,y)^2}{|x-y|^5}\,dx\,dy .\quad}
$$
The factor uses the two orientations of the same line. This pair identity uses only the physical body. The Legendre inequality gives additional control of the departure from affine slopes in each individual interval. Compare the different surface square *(unreleased working reference: `research/20261227_principal/surface_commutator.md`)*.
