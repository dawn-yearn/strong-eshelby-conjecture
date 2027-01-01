# Review of the material transfer and exact pole support on a one-opposite input

1 January 2027. Reviewed [transfer.md](../20270101_principal/inverse/transfer.md)
against [pencil.md](../20270101_principal/inverse/pencil.md)
and [the shell identities](ONE_SIDE.md). I find the proposed
one-opposite theorem valid as a formal coefficient statement.
The additional results below concern the output harmonics with
both indices positive. They do not control arbitrary phases.

## 1. Normalization and positivity audit

With the notation in transfer.md, \(\gamma_m=\ell_1(m+1)\) is
the positive factor multiplying the negative material channel in
the \(c=0\) coordinate. This agrees with the sign in the monic
normalization, since the degree-\(m+2\) test polynomial of the
physical law is \(-(2m+3)Y_{1,m+1}\) for the negative channel.
At a holomorphic background, positive corrections have \(b=0\)
and remain there, including under \(W\). They cannot reenter any
channel at issue.

In the two-grade calculation the identity between grades is
essential. Left multiplication by \(L_1\) and right multiplication
by \(L_0\) commute on these intertwiners. For their arguments
\(s,t\) the inverse factor is
\[
 \frac{f(s)-f(t)}{f(s)-f(t)-2s[h(f(s))-h(f(t))]}
  =\frac{f(s)-f(t)}{s-t}\frac{t}{f(t)}.
\]
For the coefficient of the divided difference at output \(b\)
the telescoping sum is
\[
 \sum_{j=0}^{n-1}
 \frac{(2b+1)(2b+3)}2
 \left(\frac1{2b+2j+1}-\frac1{2b+2j+3}\right)
   =\frac{n(2b+3)}{2b+2n+1}.
\]
This verifies the diagonal placement in \(C=E f'(L_0) E^{-1}
(L_0/f(L_0))\). With \([L_0,E]=2L_0\), the last parenthesis
commutes with \(B_0=f(L_0)\) and drops out of \(CB_0 C^{-1}\).
The remaining factors give exactly the positive expression (6)
of the proposed proof. None of the formal quotients requires
inverting a backward shift.

For the grade-one strict term, with the first leaf of degree \(p\),
the \(p-1\) copies of \(f\) supply \(p-1+\sum_{\rm rest}p_i\)
lowerings, by nesting all remaining nodes in one copy. In a higher
grade the \(r-1\) outer lowerings of the proposed proof remain in
that grade. They leave \(P-r+1\) zero-order factors, sufficient
for \(a\) raises and \(k-r+1\) lowerings. Auxiliary low variables
enter through \(\eta_m=g_m+\ell_1(m+1)(Wg)_{1,m+1}\) with prescribed
low \(g_m\). The correction has strictly positive background order
and does not create a linear coupling at zero. These points verify
the two strictness arguments including \(q=2\).

## 2. A sharp support criterion for the transfer parameters

Fix one opposite seed \(q\ge2\) and a multiset \(I\) of \(r\ge1\)
positive degrees \(p_i\ge2\), with \(P=\sum_I p_i\). Write
\[
 r-1\le k\le\min(P-1,q-1),\qquad a=P-k,\quad b=q-k .
\]
Let \(T_x(I,q,k)\) denote the ordinary coefficient in \(Y_{a,b}\)
after the material coordinate change, where \(x=-1/c\). Allow
independent transfer factors
\[
 t_m=\frac{2m+3}{x+2m+3}\quad(m\ge3)
\]
and set \(t_m=1\) instead for any retained spin. The one-opposite
response is **multiaffine with nonnegative coefficients** in the
\(t_m\), and its constant coefficient is strictly positive.
For all spins eliminated, the variables actually appearing are
exactly
\[
 \boxed{\quad
 m=q-\sum_{i\in J}p_i\ge3,\qquad
 \varnothing\ne J\subsetneq I,\qquad
 \sum_{i\in J}(p_i-1)\le k-r+1 .
 \quad}                                                         \tag{1}
\]
This criterion is for the multiaffine representation before any
univariate pole cancellations.

To verify it write \(T_\infty\) for the \(c=0\) coefficients
with every high mode eliminated. The single negative occurrence
enforces a chain, since every nontrivial insertion contains it.
For \(d=\sum_J p_i,\ m=q-d,\ U=I\setminus J\), the first insertion
from the seed toward the root gives
\[
 T_x(I,q,k)=T_\infty(I,q,k)+
 \sum_J t_m\gamma_m T_\infty(J,q,d-1)\,
                            T_x(U,m,k-d).                         \tag{2}
\]
The sum is over submultisets, counted once in ordinary coefficients.
The first inserted output is \(Y_{1,m+1}\) and obeys the strict
support conditions as soon as \(m\ge3\). The residual root needs
\(k-d\ge |U|-1\), precisely the last inequality in (1). Its
upper bounds follow from \(a,b\ge1\). Each insertion strictly
decreases the remaining negative frequency. Thus no variable
can repeat, and every variable produced at a later step is also
permitted by (1) by taking the union of all preceding consumed
blocks. Conversely the chain with just one insertion already
gives a strictly positive coefficient of each listed variable.
This proves both claims.

In particular, when all spins are eliminated the only possible
poles are simple, with shifts in (1). If no shift occurs the
output is independent of material. Otherwise set \(m_*\) to the
smallest listed \(m\). Then \(x=-(2m_*+3)\) is a genuine simple
pole with **positive residue**. All other factors are finite and
positive there, and the chain with just this variable contributes.
Consequently \(T_x\) is strictly completely monotone on the
larger row-specific interval \(x>-(2m_*+3)\), in the sense that
every derivative has strict alternating sign. It is negative
immediately to the left of that pole. The continuation here is
only of this rational coefficient. At an actual resonance the
retained-coordinate convention still matters.

## 3. A negative residue on a forbidden row

Complete monotonicity does not force all simple-pole residues to be
positive. With \(I=(3,3,3), q=10, k=7\), the output is
\(Y_{2,3,0}\) of degree five and spin \(-1\), hence forbidden by
the axial law. Exact computation gives
\[
 \mathop{\rm Res}_{x=-11}T_x=\frac{79626240}{66079},\qquad
 \mathop{\rm Res}_{x=-17}T_x=-\frac{557383680}{1834963}.
\]
The [replay](material.log) gives the four terms of the polynomial
in \(1,t_4,t_7,t_4t_7\). [material.py](material.py) compares
(2) with the raw shell action by using the raw response in place
of \(T_\infty\) and \(t_m-1\) in place of \(t_m\) at each step.
This latter identity follows directly by solving the material
equation for the raw negative input. The two evaluations agree
at 1,210 rational points counted across 242 coefficients. These
are internal consistency checks using the same raw derivative.
They are independent of the transfer proof's operator conjugation.
