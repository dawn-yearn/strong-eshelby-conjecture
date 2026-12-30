# Removing a loss at the second leading direction

30 December 2026. This supplements
[the pressure period](POLYNOMIAL_PRESSURE.md) in the two
integer cases missed by (4) there. We subtract an exact
form in a neighborhood of the second direction. The
primitive is allowed to have large norm since only its
integral over a closed cycle is used.

## 1. The two integer cases and their branches

If one root has multiplicity $>2(d-1)/3$, a different
root can have multiplicity $m>2(d-1)/5$ only for
$$
                         (d,m)=(5,2),\ (8,3).
$$
Indeed $d>16$ is excluded by adding the lower bounds,
as is $d=16$ by strictness. For $4\le d\le15$
the sum of the two least admissible integers is,
in order, $5,5,7,8,8,10,11,12,13,14,15,16$.
Both roots are real projective directions in the
two possible cases, by conjugation and the degree
bound. Thus in the $V=1$ chart of the
[repeated-root proof](REPEATED_PERIOD.md) the second
direction is a finite $w_1\ne0$. It is different
from the first direction.

Use $\rho=sh$ and normalized orders $\nu$ divided
by $\operatorname{ord}\rho$ as in Section 1 of
[the transverse order note](TRANSVERSE_ORDERS.md).
We continue to write $\tau=\nu(Q)\le\nu(h)<1$
at any vertical prime divisor over $h=0$ and
$w=w_1$ with $R$ finite. Let $w_i(\rho)$
denote all $m$ roots of $F=\rho^{d-2}W$ at
that direction. As before
$$
   t_i=\nu(w-w_i(\rho)),\quad t=\max_i t_i,\qquad
     \sum t_i\ge d-2+\tau,\qquad
       \nu(dw\wedge dh/h)\ge t .
$$
If the positive estimate $t>5\tau/2$ holds at
each such divisor we are done. Otherwise choose a
divisor where it fails. Then each contact at that
divisor satisfies
$$
           t_i\ge d-2+\tau-(m-1)5\tau/2
            \ >\ \begin{cases}
                     3/2 &(d,m)=(5,2),\\
                     2   &(d,m)=(8,3).
                  \end{cases}
$$
Consequently **all** these roots have the same
expansion through order $3/2$ or $2$, respectively.
That common expansion is in integer powers of $\rho$
since the set of branches is invariant under Puiseux
conjugation. The next possible exponents are $2$
or $7/3$, by the denominator bound $m$. Write
$$
       K=(d-1)/m,\qquad
       w_i(\rho)=w_c(\rho)+O(\rho^K)
$$
where $w_c$ is the common truncation. This is a
property of the branches themselves, independent of
the divisor chosen.

## 2. A relative vector field

In this chart use the vector field at fixed $s$
$$
      V_*= h\partial_h+
        \left(K(w-w_c(\rho))+\rho w_c'(\rho)\right)\partial_w .
$$
It has divergence $K$ relative to
$dw\wedge dh/h$. The following estimate holds
at **each** of the divisors under consideration:
$$
                      \nu((V_*-1)W)\ge\tau+1/m .             \tag{1}
$$
To prove this put $\xi=w-w_c$. The expansion
$F=\sum c_{ij}\xi^i\rho^j$ has
$Ki+j\ge Km=d-1$ wherever the coefficient is
nonzero, and $c_{m0}\ne0$. Indeed the product
of the $m$ factors with root displacements
$O(\rho^K)$ has this property and has a
nonvanishing remaining analytic factor. Since
$W=\rho^{2-d}F$, the operator $V_*-1$
annihilates all terms of equality in that weight
bound. If $\nu(\xi)\ge K$, the other terms
have order at least $1+1/m$. If
$a=\nu(\xi)<K$, the term $c_{m0}\xi^m$
is the unique term of least order in $F$;
also $ma\ge d-2$ since $R$ is finite.
For $i\le m$ every surviving term has order
at least $ma+1/m$ in $F$ by the weight gap.
For $i>m$ the improvement is at least $a>1$.
This proves (1) since $\nu(W)\ge\tau$.

In particular $a\ge(d-2)/m>1$ in either case,
and $\nu(V_* w)\ge1$. Since
$Q=W-h(X+Yw-XYh)$, write
$$
       \nu\big((V_*-1)Q\big)
                      \ge\tau+\min(1/m,\nu(h)).              \tag{2}
$$
For $\tau>0$ we have $R=W-w$ a unit, and
the homogenized numerator $\mathcal N$ of
(3) in the pressure note is also a unit since the
direction is different from the first one. The
derivatives $V_*R,\ V_*\mathcal N$ have orders
at least $\tau$. Here $V_*s=0$.

## 3. The exact subtraction

Up to a sign the local form is
$$
      \omega=R^{1/2}\mathcal N Q^{-5/2}\,dw\wedge dh/h .
$$
Use a smooth cutoff $\chi$ supported where
$|h|,|w-w_1|,|W|$ are all small, equal to one
on a smaller such box. The three bounds can be
taken small enough that $R=W-w$ and
$\mathcal N$ are bounded away from zero there
for small $s$. The neighborhoods are in the
projective coordinates of the chart; the cutoff
is pulled back to the root cover off the excluded
divisors. Replace $\omega$ by
$$
        \omega-\frac{1}{K-5/2}\,
                       d\big(\chi\,\iota_{V_*}\omega\big) .   \tag{3}
$$
All operations are along each fixed fiber. The
denominator is nonzero in both cases. The added
term integrates to zero on every closed lifted
cycle. On the smaller box use $d\omega=0$.
Cartan's identity gives
$$
        \mathcal L_{V_*}\omega=
        \left(K-\tfrac52+
           \frac{V_*R}{2R}
              +\frac{V_*\mathcal N}{\mathcal N}
              -\frac52\frac{(V_*-1)Q}{Q}\right)\omega.
$$
At $\tau>0$ the new coefficient relative to
$\omega$ gains at least $\min(\tau,1/m)$
by (1)–(2). Therefore the logarithmic order of
the new form is at least
$$
                 (d-2+\tau)/m-5\tau/2+\min(\tau,1/m)>0 .
$$
For $\tau\ge1/m$ evaluate the decreasing
expression at $\tau=1$, obtaining $0$ for
$(5,2)$ and $1/6$ for $(8,3)$, with
strict improvement since $\tau<1$. At the
smaller values of $\tau$ strict positivity
is immediate.

For completeness, the cutoff does not introduce
uncontrolled terms at corners. The rational functions
$R,W,Q$ in this chart have monomial divisors
on the resolution. On the closure of the cutoff
support $R,\mathcal N$ are units and $W$ is
finite. The coefficient formula for (3) where
$\chi=1$ has positive order also along vertical
divisors with $\tau=0$, because $Q$ is a unit
there and $dw\wedge dh/h$ already has positive
order. The latter assertion holds in the scaled
affine chart too when $h$ has order zero. In
that chart $R$ finite forces $w$ to be a
leading root in this neighborhood at $s=0$.
It is $w_1$, since this is the only leading
root in the chosen box. Equations (1) and (2)
are still valid with $\nu(h)=\tau=0$.
Indeed $\rho=sh$ still has positive order,
and the proof of (1) uses only $R$ finite,
$\nu(W)\ge\tau$ and the root expansions.
Hence $V_*R,V_*Q$ are bounded at these components.

Every point of a vertical divisor on which
$\tau>0,\ h=0,\ w=w_1$ in the support has
$W=0$ and lies in the smaller box. Hence the
transition region can meet only vertical divisors
where $Q$ has order zero. Away from the horizontal
divisors as in the transport lemma, $d\chi$ is
bounded in the real logarithmic coframe, since the
three functions used to make it extend there.
The contraction in (3) has positive order there:
it contains $dw$ or $V_* w$, both vanishing
in the logarithmic frame on the vertical components
where $w=w_1$. The other terms have the positive
order of $\omega$ or better. These bounds on
compact subcharts follow by ordinary divisibility
as in Section 5 of the repeated-root proof, applied
before multiplication by the smooth cutoff and its
differential. No estimate of the primitive is needed
on the inner box itself.
