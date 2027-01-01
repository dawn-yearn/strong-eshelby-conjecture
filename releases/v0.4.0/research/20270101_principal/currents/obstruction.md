# A transverse obstruction at every degree

1 January 2027. Candidate method theorem. The scalar remainder uses
a short exact rank check. The principal part has an analytic proof.
The angular determinant criterion (working reference not included: research/20270101_principal/jacobian.md) motivated the
search. The result rules out a class of certificates, leaving the
[original conjecture](../../../GOAL.md) open.

## 1. The class and the conclusion

Assume all hypotheses below for every r in an open interval of
positive radii. Work locally with two functions
on \(x,y,r\) satisfying
\[
 \Delta u=-2u_r/r,\qquad \Delta w=-4w_r/r,\qquad u_r,w_r>0 .
\]
The Laplacian here has three ordinary coordinates. Denote the gradients
by U,V and the trace-free parts of the Hessians by H,K. These last two
matrices are arbitrary elements of \(\mathrm{Sym}^2_0(\mathbb R^3)\).
Put \(X=(U,V)\) and
\[
 J=U_x V_y-U_y V_x,\qquad Y=H J_U+K J_V .
\]
Thus Y is the part of \(\nabla J\) linear in the free Hessians.
For a function of X alone write \(D_{H,K}=H\partial_U+K\partial_V\),
a vector of commuting first-order operators.

Consider a smooth flux affine in the two free Hessians,
\[
               C=a(r,X)+L(r,X)[H,K] ,
\]
such that its divergence on these jets has no free third derivatives.
Assume the coefficients are real analytic in X on \(U_r,V_r>0\).
Suppose the divergence is nonnegative for every local jet above and
call its homogeneous quadratic part in H,K by Q. In particular
\(Q\ge0\) everywhere. Assume
\[
        Q(H,K)=0\qquad\text{whenever }J=0,\quad Y=0             \tag{T}
\]
at least for both horizontal gradients nonzero. Then **Q vanishes
identically**. The whole divergence is a polynomial of degree at most
two in the six physical gradient entries at each fixed r.

If in addition the divergence vanishes at proportional gradients
\(V=tU,\ t>0\) for at least one pair of free Hessians at each such X,
the divergence is identically zero. This last hypothesis follows for
the weighted currents (working reference not included: research/20270101_principal/currents/problem.md) with the stated boundary conditions
and decay. On every ellipsoid face the normalized divergence vanishes.
Scaling each gradient and Hessian by its own positive constant preserves
the normalized jets and rescales the weighted divergence by a positive
factor. All directions and positive radii occur on these faces.

Condition (T) is **extra**. For example it is necessary for a sum
of squares of expressions linear in J and the three physical derivatives
of J with arbitrary smooth gradient coefficients. It also holds if the
full sign vanishes on all jets with \(J=\nabla J=0\). At a regular
parallel pair the Hessian map onto the three components of \(\nabla J\)
is surjective. One can impose these three affine conditions, then vary
in their homogeneous kernel. The two body laws alone do not impose
(T) on a general candidate flux. The proof makes no restriction to
rotationally invariant C.

## 2. The principal operator

For each of the two inputs H,K separately the linear map in the flux
belongs to an eight-dimensional vector space. Explicitly, for a
trace-free symmetric matrix M it is
\[
        M b+\operatorname{ax}(M B-B M),                          \tag{1}
\]
where b is a vector, B is symmetric trace-free, and
\(\operatorname{ax}(A)=(A_{23},A_{31},A_{12})\).
Indeed the symmetric trace-free third derivative is free, and each
of the two displayed types kills it by the trace and antisymmetry.
The map from all \(3\cdot5\) coefficients onto the dual of the seven
free entries is surjective by embedding symmetric trace-free cubics
as such tensors. The eight displayed maps are independent. Evaluation
on trace-free diagonal M separates each \(b_i\) and each off-diagonal
\(B_{jk}\) by independent diagonal entries \(M_{ii},M_{jj}-M_{kk}\).
Commuting with all M then leaves a scalar B and hence zero.

Differentiating the flux gives
\[
                     Q=D_{H,K}\cdot L[H,K] .                   \tag{2}
\]
All trace and explicit radial terms are of lower Hessian degree.
This is a first-order **constant coefficient** operator on the
six-dimensional gradient space, with r a parameter. Its symbol at
\((\xi,\eta)\) maps L to
\[
                  (H\xi+K\eta)\cdot L[H,K].
\]
In particular every constant coefficient differential identity below
can be proved by testing this symbol at arbitrary real covectors.
An invertible linear mixing of the two fields preserves (1)–(2)
under the corresponding change of gradient and Hessian coordinates.
Horizontal rotations do too. The lower-order field equations need not
be invariant for this observation.

We record a fact about a single diagonal block. For \(H=0\) the
symbol is \((K\eta)\cdot L[0,K]\). For any \(\eta\), this is a
linear functional of \(\operatorname{cof}K\). For the vector term
use \(K^2=\operatorname{cof}K-(\operatorname{tr}\operatorname{cof}K)I\).
The commutator term uses the two-by-two minors
\(\epsilon_{ijk}K_{ip}K_{jq}=\epsilon_{pqs}(\operatorname{cof}K)_{ks}\).
The coefficient tensor is unique, since rank-two trace-free K with
prescribed null vector have cofactor a negative multiple of the
projection on that vector. Write
\[
                   Q(0,K)=B_V:\operatorname{cof}K .
\]
The symbol of \(B_V\) satisfies
\(\eta^\top B_V(\xi,\eta)\eta=0\), by taking \(K\eta=0\).
Consequently \(\operatorname{div}_V\operatorname{div}_V B_V=0\).

## 3. Removal of a preliminary power of J

On a chart with both horizontal gradients nonzero, J is a regular
coordinate near its zero locus. Suppose
\[
                         Q=J^k R                               \tag{3}
\]
there, for k even and nonnegative. Then R is nonnegative by
continuity. We claim R vanishes at \(J=Y=0\). At \(k=0\) this is
exactly (T). For \(k\ge2\) it is automatic.

At the point of interest rotate and mix the fields by **constant**
matrices to arrange \(U_h=(1,0), V_h=(0,0)\). The subscript h
here denotes the horizontal pair. In this chart J changes by a
nonzero constant factor and may be taken to be \(U_xV_y-U_yV_x\).
The transformed gradient domain is still open and contains the
transformed point. At that point the normal covector of J is
\((0,e_y)\) and \(Y=Ke_y\).

Apply the preceding double divergence identity to (3). Its coefficient
at order \(J^{k-2}\), after division by \(k(k-1)\), gives
\(e_y^\top B_{V,R}e_y=0\) on the locus. Thus \(R(0,K)=0\)
for \(Ke_y=0\). Here \(B_{V,R}\) denotes the tensor representing
\(R(0,K)\), obtained by linear extraction and continuity from
\(J\ne0\).

For the other input let T be any symmetric trace-free cubic in three
dimensions. Test the symbol of (2) by substituting
\[
                  H=T\eta,\qquad K=-T\xi
\]
in its quadratic output. The result vanishes because
\(H\xi+K\eta=0\). In differential form, substitute
\(T\partial_V,-T\partial_U\) for H,K in Q with both derivatives
acting on its coefficients. This second-order expression vanishes.
Again the coefficient of \(J^{k-2}\) gives \(R(Te_y,0)=0\).
Every trace-free symmetric matrix occurs as \(Te_y\).
Indeed prescribe all entries with one y by that matrix, and the
trace conditions for x and the third axis can be met by the two
pure remaining diagonal cubics. The y trace is already zero.
Thus R vanishes on the sum of these two subspaces by nonnegativity.
This proves the claim.

## 4. An eight-term identity and the curvature of J

At each point of \(J=0\) the nonnegative quadratic form R now
factors through Y. In the coordinates of §3 it is a quadratic form
in \(Ke_y\). It also is a linear functional of \(K^2\), by §2 and
the invertible linear relation of the square with the cofactor.
It follows that
\[
                    R=\alpha |Y|^2\quad(J=0).                  \tag{4}
\]
For detail, write \(R(0,K)=B:K^2\). For \(K_0e_y=0\) its mixed
polarization with arbitrary K vanishes. Hence \(BK_0+K_0 B\)
is scalar. Its yy entry vanishes, so it is zero. Varying over all
trace-free \(2\times2\) matrices in the orthogonal plane forces
the planar block and the off-plane column of B to vanish. Only
\(B_{yy}\) remains. The coefficient \(\alpha\) is smooth on the
locus by the surjective map onto Y. Extend it smoothly nearby.
We have \(R=\alpha |Y|^2+J R_1\), where \(R_1\) vanishes on
\(J=Y=0\). Indeed R and \(|Y|^2\) each attain a zero minimum
there for the fixed H,K and hence have zero first derivatives.

Here is the identity that prevents a positive coefficient in (4).
Use z for the third coordinate r in the subscripts. Restrict the
input matrices to
\[
 H=\begin{pmatrix}0&0&0\\0&p&q\\0&q&-p\end{pmatrix},\qquad
 K=\begin{pmatrix}x&0&z\\0&0&0\\z&0&-x\end{pmatrix}.
\]
The four independent entries are \(p,q,x,z\), separate from
physical coordinates. Use \([x^2]Q,[p^2]Q\) for coefficients and
\(Q_{\rm mix}(p,q;x,z)\) for the bilinear terms. Put
\(a=\partial_{U_y}, b=\partial_{U_z}, c=\partial_{V_x},
d=\partial_{V_z}\). As operators on the coefficients,
\[
 \boxed{\ (a^2+b^2)[x^2]Q+(c^2+d^2)[p^2]Q
            -Q_{\rm mix}(b,-a;d,-c)=0 .\ }                   \tag{5}
\]
To verify (5), replace the derivatives by covector entries.
Then \(H(b,-a)\xi=-(a^2+b^2)e_z\),
\(K(d,-c)\eta=-(c^2+d^2)e_z\). From (1),
\(L_y[H(1,0),0]=L_z[H(0,1),0]\) and
\(L_x[0,K(1,0)]=L_z[0,K(0,1)]\). Consequently the symbol's
pure \([x^2]\) coefficient is \(-L_z[0,K(d,-c)]\), and
the pure \([p^2]\) coefficient is \(-L_z[H(b,-a),0]\).
These two terms are exactly the mixed evaluation. This proves (5).

Take \(U_x=1,\ V_y=t\), vary \(U_y=u,\ V_x=v\) and both
vertical entries, and evaluate (5) at \(u=v=0\). We have
\(J=t-uv,\ Y=-v H e_y-u K e_x\).
Only the order \(t^k\) term is needed. In \(J^{k+1}R_1\) every
first derivative of J used here vanishes at the evaluation point.
The possible term with a second derivative of J has a factor
\(t^k R_1=O(t^{k+1})\) by its contact vanishing. In the other
term both derivatives must hit \(|Y|^2\). Explicitly
\[
 |Y|^2=v^2(p^2+q^2)+u^2(x^2+z^2)+2uv qz .
\]
The three contributions in (5) at order \(t^k\) are
\(2\alpha,2\alpha,-2\alpha\). Thus \(\alpha=0\).

It follows that R vanishes for all Hessians on \(J=0\).
Nonnegativity makes its first transverse derivative zero as well,
so (3) holds with \(k+2\). Induction gives vanishing to every
order and analyticity in X implies \(Q\equiv0\) throughout.
The computation that led to (5) is preserved in
alpha_witness.py (working reference not included: research/20270101_principal/currents/alpha_witness.py). The proof above verifies
the identity independently of the search.

## 5. The scalar remainder

Once Q is zero, the linear part in the free Hessians must vanish
too by arbitrary jet signs. We show that the remaining scalar
has degree at most two in the physical gradients X. The small
finite check finite_check.py (working reference not included: research/20270101_principal/currents/finite_check.py) uses only
integer operations modulo 1009. Its output (working reference not included: research/20270101_principal/currents/finite_check.log)
provides lower rank bounds over the rationals.

At a fixed X, an order n derivative of L in X is a symmetric
tensor on six variables with values in the sixteen-dimensional
space (1) for two inputs. The map taking it to order \(n-1\)
derivatives of (2) has columns indexed by a generator C of that
space and an unordered multi-index u of length n. For each
distinct \(t\in u\), at output index \(u\setminus t\) put the
coefficients of the quadratic form
\[
                     (H,K)_{t,\cdot}\cdot C(H,K).
\]
Here \((H,K)_{t,\cdot}\) means row t of the vertical stack,
indexed from zero. There is no multiplicity because these are
derivative tensors. The analogous linear map for derivatives
of a uses the three unit vectors as columns of generators.
The resulting dimensions and lower bounds are

| Map | Order n | Columns | Lower bound for rank | Nullity at most |
|---|---:|---:|---:|---:|
| Quadratic | 2 | 336 | 168 | 168 |
| Quadratic | 3 | 896 | 518 | 378 |
| Quadratic | 4 | 2016 | 1260 | 756 |
| Linear | 3 | 168 | 168 | 0 |
| Linear | 4 | 378 | 378 | 0 |

All three quadratic nullities are attained by curls. Specifically
take a vector \(W(X)\) homogeneous of degree \(n+1\) in the
displacement from the gradient point. The physical spatial curl
of \(W(\nabla u,\nabla w)\) contributes a coefficient of degree n
in front of the free Hessians. Its divergence vanishes identically
and the map to this coefficient is injective. Indeed zero would
make each of \(W_U H,W_V K\) symmetric for all trace-free
symmetric H,K. Testing diagonal and then off-diagonal entries
forces \(W_U,W_V\) separately scalar matrices. Each component of W
then depends only on the two corresponding entries, and equality
of the diagonal derivatives makes all those derivatives constant.
Homogeneity gives zero. Thus there are \(3\binom{n+6}{5}\)
independent tensors, exactly the upper bounds in the table.

Fix any gradient point and keep r variable. By subtracting physical
curls, one for each of \(n=2,3,4\), we may annul all three indicated
derivatives of L at that point throughout an r interval. The choices
are smooth in r by the constant injective maps above. The curls also
modify a, which we keep as the new zeroth-order coefficient. The
spatial Hessians differ from H,K by scalar matrices linear in X.
Their differentiated traces are linear combinations of H,K,X with
coefficients depending only on r. The free third derivatives drop
out by (1). Thus the coefficient linear in H,K in the divergence
has the following types of terms, with fixed tensor contractions
and factors depending smoothly on r,
\[
       D_{H,K}\cdot a,\qquad \partial_r L,\qquad
                       X\,\partial_X L,\qquad L .
\]
In this display \(\partial_r\) differentiates explicit dependence
with X held fixed. Taking two and three X derivatives kills the
last three types at the chosen point. The last two rows of the
table force \(\partial_X^3 a=\partial_X^4 a=0\) there, for every
r in the interval. The scalar part has only terms of types
\(\partial_r a,\ X\,\partial_X a,\ X L\), so its third X derivative
is zero at that point. The point was arbitrary, and subtraction
of curls did not change the divergence. This proves the degree claim.

Finally a scalar quadratic vanishing at all \(V=tU,\ t>0\) must
be only a skew bilinear cross term, by separate positive rescalings
and polarization. Nonnegativity in an open neighborhood of those
pairs forces its derivative in V there to vanish and hence the
skew matrix is zero.

## Interpretation

This excludes the class with (T), including arbitrary analytic
weights and dependence on the two gradients beyond polynomial
slopes, provided the other stated hypotheses hold. The conforming
way to evade it is to control *other* Hessian directions already
when \(J=Y=0\), to use other physical fields, or to use positivity
on fewer than all local jets. None of these alternatives is
excluded by this calculation. The periodic obstruction (working reference not included: research/20270101_principal/currents/plate.md)
and highest-degree test (working reference not included: research/20270101_principal/currents/leading.md) concern different hypotheses.

### Check of the interval assumption

The independent argument (working reference not included: research/20270101_pair/CURL.md) gives a
differential replacement for the finite ranks. The reviewer pointed
out the need to state the r interval explicitly. On one radius
\(r_0\) alone the flux \((r-r_0)J^2 e_r\) has divergence \(J^2\)
there and would invalidate the scalar conclusion. This example is
excluded by the interval formulation.
