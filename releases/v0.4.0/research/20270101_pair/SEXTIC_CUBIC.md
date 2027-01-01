# An arbitrary cubic term in the spheroidal sextic theorem

1 January 2027. This strengthens [SEXTIC](SEXTIC.md) using the
undifferentiated second law. The new point is to exclude an
order-three resonance by the order-five and order-six equations.
The numerical constants below are counts of exact polynomial
coefficients. [sextic_cubic_rows.py](sextic_cubic_rows.py)
checks the angular algebra from the original power sums, and
[sextic_cubic_sign.py](sextic_cubic_sign.py) verifies all signs.
See the [row log](sextic_cubic_rows.log) and
[sign log](sextic_cubic_sign.log).

## Statement

Let \(Q_i\), \(i=2,3,6\), be real homogeneous polynomials of
the indicated degrees with \(Q_2,Q_6\) positive away from zero.
Assume that \(Q_2\) is invariant under rotations about the
loading direction e. Put
\[
 \Omega=\{0\}\cup\{x\ne0: Q_6(x)+Q_3(x)Q_2(x)<Q_2(x)^2\}.
\]
Suppose \(N_e\) is affine and \(H_{ee}-cN\) is quadratic near
the origin, with the conventions of [SEXTIC](SEXTIC.md).
Then \(\Omega\) is an ellipsoid for every real c. In particular
this treats unrestricted cubic and sextic numerators, including
the mixed noncentrally symmetric case. The denominator remains
an aligned spheroid.

## 1. Angular reduction

Use the same normalization \(Q_2(C_0 X)=|X|^2\),
\(P=Q_3(C_0\omega)\), \(Q=Q_6(C_0\omega)\) on the reference
sphere. Write
\[
 t=e\cdot\omega,\quad s=t^2,\quad w=\omega_1+i\omega_2,
 \quad u=1-s=w\bar w,\qquad D=1+\rho s,\quad \rho>-1 .
\]
The two signed reciprocal radii solve \(z^2-Pz-Q=0\).
Let \(F_j\) be their power sum of order \(j-2\) as in the
[quartic proof](../20270101_principal/song/quartic.md).
For \(j=3,4,5,6\), write \(S=Q+P^2/2\). Then
\[
 F_3=P,\quad F_4=2S,\quad F_5/3=PS-P^3/6,\quad
 F_6/2=S^2+P^2 S-P^4/4 .                                      \tag{1}
\]
At each degree the two tests (1) in SEXTIC apply to \(F_j\).
There is also the full second law
\[
 \int_{S^2} (B_j F_j)\left(\frac{(1+\rho)t^2}{D^2}
                       -\frac{c}{D}\right)p_j=0,              \tag{2}
\]
for homogeneous \(p_j\) of degree j. Indeed use the same
shell formula before taking the last derivative in e.
The angular multiplier of \(-H_{ee}+cN\), up to a positive
factor, is the one displayed in (2).

Use the one-grade observation at \(j=3\) and the two-grade
observation at \(j=4\) in SEXTIC. These give
\[
 \begin{aligned}
 P&=L t+2\Re(B w+A w^3),\\
 S&=a+bs+2\Re\{C wt+d w^2+w^4(H+Js)+Ew^5t+F w^6\}.
 \end{aligned}                                                   \tag{3}
\]
Here \(L,a,b\) are real, \(a>0\) since \(S>0\).
The letters H and F in (3) are scalar coefficients.
If \(A=0\), the linear-on-the-sphere P means
\(Q_3=l Q_2\) for a linear form l. The result then follows
from SEXTIC. Assume henceforth \(A\ne0\).

In the zonal component of \(F_5/3\), the only term of degree
above three is \(-|A|^2 L t u^3\). The two-grade observation
at \(j=5\) therefore gives \(L=0\). If \(B\ne0\), rotate about
e and rescale so that \(B=1\). This is legitimate since the
substitution \(P\mapsto\kappa P,\ Q\mapsto\kappa^2 Q\) with
\(\kappa>0\) multiplies each \(F_j\) by \(\kappa^{j-2}\) and
preserves positivity. The case \(B=0\) is kept separately.

## 2. Notation for the two rows

For \(0\le m\le j\), \(\epsilon\equiv j-m\pmod 2\) with
\(\epsilon=0,1\), define the real two-vector \(T_{jm}[p]\)
using the input \(w^m t^\epsilon p(s)\). Set
\[
 G(t)=\sum_{k=j,j+2,\ldots\le12}[v^j]L_k(v)\,L_k^{(m)}(t)
 \frac{\int_{-1}^1 u^m L_k^{(m)}(t)t^\epsilon p(s)\,dt}
      {\int_{-1}^1 u^m (L_k^{(m)}(t))^2\,dt},
 \quad
 T_{jm}[p]=\int_0^1 u^m G(t)
       \left(\frac{t^{j-m}}D,\frac{t^{j-m+2}}{D^2}\right)dt .
                                                                    \tag{4}
\]
Here \(L_k\) is the Legendre polynomial and \(L_k^{(m)}\)
its ordinary m-th derivative. Every input has total degree
at most twelve. For \(m\le j-1\) the two tests with
\(\bar w^m t^{j-1-m}\) give \(T_{jm}[p]=0\) for the
corresponding component of \(F_j\). Complex coefficients
are handled by linearity. For \(m=j\) use (2).

Denote two-vector determinants by brackets. Since \(A\ne0\)
the order-three test (2) fixes the resonance
\[
 c=(1+\rho)\frac{T_{33}[1]_2}{T_{33}[1]_1},
\]
whose denominator is nonzero by the nonzero multiplier of
the pure order-three harmonic and the positive weight.
Consequently the order-j condition (2) with
\(p_j=\bar w^j\) gives \(K_j[p]=0\), where
\[
 K_j[p]=[T_{33}[1],T_{jj}[p]],\qquad
 k_j=K_j[1],\quad h_j=K_j[s].
\]
In particular \(k_4 H+h_4 J=0\).

For use below, the positive orders of \(F_5/3\) after removing
\(w^m t^\epsilon\) are the following, omitting terms of total
degree below five.
\[
 \begin{array}{c|l}
 m& p(s)\\ \hline
 1&A(\bar d-\bar B^2/2)u^2+\bar A(H-A B+Js)u^3\\
 2&A\bar C u+\bar A E u^3\\
 3&bA s+\bar B (H-A B+Js)u+\bar A(F-A^2/2)u^3\\
 5&A(d-B^2/2)+B(H+Js)+\bar B(F-A^2/2)u
 \end{array}                                                     \tag{5}
\]
These formulas follow by expansion of (1) with \(w\bar w=u\).
For example at order one the omitted part is
\(B(a+bs)-B^2\bar B u/2+\bar B d u\). The order-two
determinant
\[
 D_2=[T_{52}[u],T_{52}[u^3]]
\]
is positive by §5, hence \(C=E=0\).

## 3. Solving the lower rows

Write
\[
 \begin{array}{lll}
 U_1=T_{51}[u^2],& V_1=T_{51}[u^3],& W_1=T_{51}[s u^3],\\
 U_3=T_{53}[s],& V_3=T_{53}[s u],& W_3=T_{53}[u^3].
 \end{array}
\]
Put
\[
 (T_0,X_0,Y_0)=([V_1,W_1],[W_1,U_1],[U_1,V_1]),\quad
 D_1=k_4 X_0+h_4 Y_0,\qquad D_3=[U_3,W_3].
\]
Both \(D_1,D_3\) are strictly negative by §5.

If \(B=0\), the three coefficients in the order-one row of
(5) are multiples of \((T_0,X_0,Y_0)\). The order-four
condition \(k_4 H+h_4 J=0\) gives \(d=H=J=0\) since
\(D_1\ne0\). The order-three row gives \(b=0,\ F=A^2/2\)
since \(D_3\ne0\). Thus \(Q=a-|A|^2 u^3\).
The zonal part of \(F_6\) is \(2a^2+4a|A|^2u^3\). Its
degree-six term is impossible by the pure-grade test at
\(j=6\). This excludes \(B=0\).

Let \(B=1\). Define real numbers by
\[
 \begin{aligned}
 (t_0,x_0,y_0)&=-k_4(T_0,X_0,Y_0),\\
 Z&=-y_0[U_3,V_3],&
 b_0&=x_0D_3-y_0[V_3,W_3],\\
 (\tau,x,\eta)&=(t_0,x_0,y_0)/D_1,& z&=Z/(D_1D_3).
 \end{aligned}                                                   \tag{6}
\]
The order-one row in (5) divided by \(|A|^2\) and
\(K_4[H+Js]=0\) imply
\[
      d=\tfrac12+\tau A,\qquad H=A(1+x),\qquad J=A\eta .
\]
Indeed the three row coefficients after division are
\(\overline{(d-1/2)/A},\ H/A-1,\ J/A\), proportional to
the cofactor vector in (6). Its scalar multiplier is real
and equal to \(-k_4/D_1\). Now divide the order-three row
by A and use \(T_{53}[1]=0\). This gives
\[
       b=b_0/(D_1D_3),\qquad F=A^2/2+z A/\bar A.
\]
Explicitly the vector equation is
\((b-x)U_3+\eta V_3+(\bar A/A)(F-A^2/2)W_3=0\).

Define
\[
 v=t_0 k_5,\qquad \ell=(x_0+D_1)k_5+y_0 h_5,\qquad
 m_0=Z(k_5-h_5).
\]
The order-five scalar equation \(K_5[p]=0\) in (5) now
reduces after division by A to
\[
          A+\ell/v+\frac{m_0}{D_3 v}\frac1{\bar A}=0 .
\]
By §5, \(v,\ell>0,\ m_0<0,\ D_3<0\). Thus
\(A(1+m_0/(D_3 v |A|^2))=-\ell/v\) and **A is real negative**.

## 4. Final order-four contradiction

At \(j=6\) the component of order four of \(F_6/4\), after
removal of \(w^4\), is modulo affine terms in u
\[
  (A^3\tau+A b\eta+A\tau z-A\eta+z)u^2
      +A(A^2(x+\eta)+z)u^3-A^3\eta u^4 .                        \tag{7}
\]
This is a direct expansion of (1) with \(A\) real,
\(F=A^2/2+z,\ C=E=0\). The constant term lies below degree
six. To remove the remaining linear term put
\[
 R_i=T_{64}[u^i],\quad
 (g,h,j_*)=([R_1,R_2],[R_1,R_3],[R_1,R_4]).
\]
Apply \(T_{64}\) and take determinant with \(R_1\) first.
After division by g this gives
\[
 \alpha A^3+\beta A+z=0,\qquad
 \alpha=\frac{\alpha_0}{D_1g},\quad
 \beta=\frac{\beta_0}{D_1^2D_3g},
\]
where
\[
 \alpha_0=g t_0+h(x_0+y_0)-j_*y_0,\qquad
 \beta_0=(b_0-D_1D_3)y_0 g+t_0 Zg+D_1 h Z .
\]
The signs in §5 give \(\alpha,\beta>0,\ z<0\).
Every term in this cubic is negative, a contradiction.

## 5. Exact signs

Use the same variables \(y,q\) as in §3 of SEXTIC, where
\(\rho=4y/(1-y)^2\) and \(0<q<1\) parametrizes the exact
remainder of the twelve-term expansion. The scalar y here
is unrelated to the coefficient \(\eta\).
All integrals in (4) use powers of t through 20 only.
In [sextic_cubic_sign.py](sextic_cubic_sign.py) each
component in (4) is computed using the moment recurrence
of [sextic_sign.py](sextic_sign.py), with exact division by
\(y^{10}\) after combination. This multiplies each vector
by the same positive factor \(4^{10}(1+y)^2\). Each sign
expression is homogeneous in the vectors, so no sign is
changed. At \(y=0\) use continuity as in SEXTIC.

For each polynomial R of bidegree \((n,m)\), check its
indicated sign by clearing denominators after the substitutions
\[
        y=\pm X/(1+X),\qquad q=Y/(1+Y).
\]
The coefficient of \(X^rY^k\) in the transformed polynomial
after multiplication by \((1+X)^n(1+Y)^m\) is
\[
 \sum_{i\le r,\ j\le k} [y^i q^j]R\,(\pm1)^i
     \binom{n-i}{r-i}\binom{m-j}{k-j}.
\]
After multiplying by the claimed sign the constant coefficient
is strictly positive and every coefficient is nonnegative.
The exact counts of strictly positive coefficients are

| Expression | Sign | Degrees | Minus | Plus |
|---|---:|---:|---:|---:|
| \(D_2\) | + |43,2|120|99|
| \(D_1\) | − |81,4|374|320|
| \(D_3\) | − |43,2|120|105|
| \(v\) | + |121,6|776|686|
| \(\ell\) | + |120,6|769|686|
| \(m_0\) | − |162,8|1313|1179|
| \(Z\) | − |122,6|783|672|
| \(g\) | + |44,2|123|108|
| \(\alpha_0\) | − |126,6|791|700|
| \(\beta_0\) | − |248,12|2948|2535|

For a normalization check, at \(\rho=0\) the two entries
of \(T_{33}[1]\) are \(8/7,8/63\), so the resonance is
\(c=1/9\). In that case substitution in (6) gives
\[
 (\tau,x,\eta,b,z)=\left(\frac{416}{945},
 -\frac{299}{945},-\frac{221}{945},-\frac{1118}{2835},
 -\frac{3757}{34020}\right),\qquad
 \left(\frac{\ell}{v},\frac{m_0}{D_3v}\right)
   =\left(\frac{731}{1040},\frac{289}{1920}\right).
\]
The coefficient checks give all signs for every positive axis ratio. This
conclusion uses the asserted polynomial shape and an aligned
quadratic denominator. The full conjecture has no such
prescribed form.
