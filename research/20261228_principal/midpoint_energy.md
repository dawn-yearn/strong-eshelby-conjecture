# A positive kernel measuring variation of the vertical midpoint

> Selected AI-assisted working note. Not an independently verified proof. Unreleased dependencies are explicitly marked; the selection is not a complete proof archive. Original source SHA-256: `678B9CCB9EE02BF70E74E8F0B3FFBD5068796CAF698C41B4AEC35B444C6054A7` (before public link formatting).

28 December. Use $F=N_z=A\cdot x,\ a=A_z$, and suppose the physical body has interval sheets with $S=R^2/2$ and $m$ smooth on the closed planar base, as in the fold argument *(unreleased working reference: `research/20261226_principal/analytic_boundary.md`)*. Write
$$
 x=(p,m(p)+s),\quad y=(q,m(q)+t),\quad
 B(x)=S(p)-s^2/2,\qquad I(p)=\int B\,ds=2R(p)^3/3 .
$$
Put $h=p-q,\ u=m(p)-m(q)$. All $s,t$ integrals below are over their respective column intervals. Let
$$
 K(\delta)=\frac1{4\pi(|h|^2+\delta^2)^{3/2}},\qquad
 J=\iint K(u+s-t)\,dsdt,
 \qquad Z(p,q)=-\frac1u\iint B(x) K'(u+s-t)\,dsdt .
$$
At $u=0$ take the continuous divided difference. Distinguish $Z(p,q)$ and $Z(q,p)$. Although related to the symmetric midpoint operators *(unreleased working reference: `research/20261227_common_global/MIDPOINT_OPERATORS.md`)*, the weight of the target column will matter.

## 1. Two exact comparisons

For $h\ne0$,
$$
 Z(p,q)>0,\quad 0<Z(p,q)+Z(q,p)<J ,
 \qquad\iint (u+s-t) K(u+s-t)\,dsdt
                 =u[J-Z(p,q)-Z(q,p)].                           \tag{1}
$$
In fact $ -u Z(p,q)=\iint s K(u+s-t)\,dsdt$ by integration by parts. The integral in $t$ is even and strictly decreasing in $|u+s|$, proving strict positivity by opposite $s$'s, also by differentiation at $u=0$. Exchanging the two columns gives the identity. The last left side has the sign of $u$ and a positive derivative at zero. This follows by pairing positive and negative values of $\delta=u+s-t$ with the even trapezoidal convolution of two interval indicators, which is nonincreasing away from zero and has a strictly decreasing part. This proves (1). In particular $J\le C/|h|^2$ controls $Z$, and the energy integrals below converge absolutely.

For every interior $p$,
$$
   \int h u Z(p,q)\,dq=-I(p) A_h .                               \tag{2}
$$
Indeed the horizontal derivative of $F$ at fixed physical height is the integral of $h K'(u+s-t)$. As in the symmetric midpoint operators, integrate the source height first. This gives two endpoint terms with absolute integral in $s$ bounded by $C/|h|$. Multiply by $B(x)$ and integrate $s$. If $H_{zzz}=D\cdot x$ is affine,
$$
   \int |h|^2 u Z(p,q)\,dq=2 I(p)(D_h\cdot p+D_z m(p)) .           \tag{3}
$$
The kernel before the height integration is $-|h|^2 K'/2$, so this follows by the same calculation. In the full problem $D=C e+c A$.

## 2. A precise lower bound

Let $L$ be the three-dimensional line operator of [the spectral calculation](line_operator.md). With $m$ viewed as a function on the body,
$$
 \begin{split}
 \mathcal R&=(m,Lm-F)_\Omega
       =\iint u^2 Z(p,q)\,dp\,dq,\\
 G(p)&=\int hh^\top Z(p,q)\,dq,\qquad b(p)=-I(p)G(p)^{-1} A_h,\\
 \mathcal R&=\int I(p)^2 A_h^\top G(p)^{-1} A_h\,dp+
                \iint (u-b(p)\cdot h)^2 Z(p,q)\,dp\,dq .        \tag{4}
 \end{split}
$$
The first identity follows by symmetrizing and applying (1), the last by (2). Every $G(p)$ is positive definite by the open base and (1). The remainder is zero exactly for an affine midpoint. Indeed zero even at one fixed interior $p$ after integration in $q$ forces the affine formula for $m(q)$ everywhere, by positivity and continuity. Conversely (2) recovers the affine slope pointwise. Centering removes the intercept.

Under (3), one can replace $h$ in the Gram calculation by $(h,|h|^2)$ and $-I A_h$ by $I(-A_h,2D_h\cdot p+2D_z m(p))$. This strengthens the lower bound, with remainder zero precisely for $m(q)$ in the span of $1,q_1,q_2,|q|^2$. The enlarged Gram matrix is positive definite since a polynomial vanishing on an open set is zero. The increase from adding the last coordinate is the squared scalar residual
$$
     \frac{(2I(p)D\cdot(p,m(p))-b(p)\cdot\int h|h|^2Z(p,q)\,dq)^2}
       {\inf_{\beta}\int(|h|^2-\beta\cdot h)^2 Z(p,q)\,dq}
$$
integrated over $p$.

## 3. Link to the full line identity

Write $f=\nabla B=(\nabla S+s\nabla m,-s)$. In (3) of the line calculation the term sensitive to vertical displacement is
$$
 \boxed{\quad (f_e,L f_e-A\cdot f)_\Omega
    =\mathcal R+\int I A_h\cdot\nabla m\,dp
    =\iint u\,(u-h\cdot\nabla m(p))\, Z(p,q)\,dp\,dq .\quad}    \tag{5}
$$
Indeed $f_e=m-z$, $Lz=F$, and the $F$ terms cancel the $a$-terms after integrating against $-s$. The $Lm$ contribution follows from $\int\!\int sK=-uZ$. The last equality is (2). In particular (5) vanishes for affine midpoints. On the pair-square side of the same line identity,
$$
 D_B(x,y)=2(S(p)-S(q))-h\cdot(\nabla S(p)+\nabla S(q))
        +s(u-h\cdot\nabla m(p))+t(u-h\cdot\nabla m(q)).
$$
This follows by expanding and uses the two **same-sign** coefficients of $s,t$. The average residual in (4) uses a least-squares slope at each $p$, whereas (5) uses the actual differential. One may not discard their difference. In particular no general sign of (5) is asserted.
