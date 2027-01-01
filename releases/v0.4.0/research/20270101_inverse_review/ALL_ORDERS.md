# Every fixed mixed order in the high-frequency limit

1 January 2027. This extends [the quartic calculation](BULK.md).
The proof uses the exact shell series of Section 2 and the normalized
contraction estimate of Section 3 there. The positivity argument is a
scalar Lagrange inversion at supporting planes of a concave function.

## 1. Result

Take \(n\ge2\) distinct input *occurrences* indexed by a set \(S\)
of size \(n\). Each contributes \(x_i w^{m_i}\) or
\(x_i\bar w^{m_i}\) to \(X=-U\), with positive integer \(m_i\).
Both signs occur. Let \(A_T,B_T\) be the sums of the positive and
negative frequencies in a subset \(T\), and \(A=A_S,\ B=B_S\).
For \(n-2\le k\le\min(A,B)\) let \(z_{S,k}\) be the coefficient
of \(\prod_{i\in S}x_i\) at the monic harmonic \(Y_{A-k,B-k,0}\)
in \(Z=-\mathcal V(-X)\). If equal signed frequencies are identified
as a single variable, divide \(z_{S,k}\) by the product of their
multiplicity factorials.

Fix \(n\) and the signs. Let \(N=A+B\to\infty\), assume each
\(m_i/N\) has a strictly positive limit, and suppose
\[
 \frac{k(A+B-k)}{AB}\longrightarrow \rho\in[0,1].
\]
In defining the limiting function use the same letters for all sums
of limiting proportions. Set
\[
 d(a,b)=\begin{cases}
 \tfrac12(a+b-\sqrt{(a+b)^2-4\rho ab}),& \rho>0,\\
 ab/(a+b), & \rho=0
 \end{cases}
\]
at nonzero pairs, \(d(0,0)=0\), and \(h_T=d(A_T,B_T)/d(A,B)\).
Thus \(h_S=1\). Form the polynomials
\[
 P_T(t)=\sum_{\pi\ {\rm partition\ of}\ T}
                 t^{|\pi|-1}\prod_{J\in\pi}g_J,\qquad
 g_{\{i\}}=1,\quad P_T(h_T)=0\quad(|T|>1).                       \tag{1}
\]
This determines \(g_T\) recursively as the constant term of \(P_T\).

**Theorem.** In the stated limit, with \(C\) from [the quartic note](BULK.md),
\[
 \boxed{\displaystyle
 \frac{z_{S,k}}
 {2^{n-1}(k)_{\underline{n-2}}\, C(A,B,k)}
 \ \longrightarrow\ P'_S(1)\ \ge0 .}                             \tag{2}
\]
The limit is strictly positive if

* \(\rho<1\), or
* \(A=B\) in the limiting proportions, or
* a part on the larger side is strictly greater than \(|A-B|\)
  in the limiting proportions.

In all other cases it is zero. Compactness therefore gives eventual
strict positivity uniformly on compact subsets of the stated strict
region, with no effective threshold asserted. In particular every
allowed output at every fixed mixed order has a strict sign for
sufficiently large comparable parts with equal totals on the two
sides. This last corollary covers bounded \(k\), a growing interior
range of \(k\), and the maximally contracted endpoint.

## 2. Reduction of arbitrary fixed order to (1)

Let \(Q=Q_1,\ K=Q^{-1}Q'_1\) as in [Section 2](BULK.md), and put
\(H_j=Q^{-1}Q_1^{(j)}\). Use the implicit graph variable \(G\)
of [the planar calculation](FOUR.md). The exact equations are
\[
 \begin{aligned}
 X&=\sum_{j\ge0}\frac{2^j}{(j+1)!}H_j(G^{j+1}),\\
 Z-X&=Q\sum_{j\ge0}\frac{2^{j+1}}{(j+2)!}H_j(G^{j+2}).
 \end{aligned}                                                    \tag{3}
\]
The first identity uses the fact that \(Q^{-1}X=X\) on the
sectoral input. Work entirely at a fixed finite order and with
polynomial coefficients. The first line determines the coefficient
of each set of labels in \(G\) by a sum over partitions with at
least two blocks. A partition into \(b\) blocks carries the factor
\(-2^{b-1}H_{b-1}\). In the second line a root partition into
\(b\ge2\) blocks carries the factor \((b-1)2^{b-1}H_{b-2}\).
These counts follow from \(b!\) orders of distinct blocks.
On full recursive substitution the exponents of 2 sum to \(n-1\)
and the indices of the \(H\)'s sum to \(n-2\).

Here is the limit rule for each such expression. Normalize its final
projection by \((k)_{\underline{n-2}} C(A,B,k)\). **Every**
\(H_j\) acting on the product of leaves in \(T\) may then be
replaced, in the limit, by the scalar \(h_T^j\).

To verify the rule, write \(H_j(t)=Q_t^{-1}Q_t^{(j)}\).
The recursion \(H_{j+1}(t)=H_j'(t)+K_tH_j(t)\) starts at the
identity. Thus each \(H_j\) is a sum of ordered products of factors
\(K_t^{(r)}|_{t=1}\) with costs \(r+1\) summing to \(j\). The
unique term involving no derivatives is \(K^j\) with coefficient
one. Each derivative factor lowers both exponents of its current
monomial by \(u\ge r+1\) with weight
\((u-1)_{\underline r}\kappa(I,J,u)\) from (3) in the quartic note.

Process these factors from children to parents in any fixed order
compatible with the products. At one step let \(A',B',k'\) be the
remaining totals, obtained from \(A,B,k\) by subtracting all
previous lowerings. Let \(I,J\) be the current exponents of the
monomial at that step, obtained from the subset sums by subtracting
the lowerings in its subtree only. Inserting the ratio
\[
 \frac{C(A'-u,B'-u,k'-u)}{C(A',B',k')}
\]
at this step is exact because these ratios telescope from the
original denominator to the final projection coefficient. With
remaining cost \(d_0\) the normalized transition weight is therefore
\[
 \omega_u\,
 \frac{(u-1)_{\underline r}}{(k'-1)_{\underline r}}\,
 \frac{(k'-u)_{\underline{d_0-r-1}}}
      {(k'-r-1)_{\underline{d_0-r-1}}},                         \tag{4}
\]
where \(\omega_u\) uses \(I,J,A',B',k'\) as in Section 3 of the
quartic note. Impossible steps are omitted, including \(k'<d_0\).
Both extra ratios in (4) are at most one. Thus each transition has
total mass at most one. At a one-sign subset every actual lowering
is zero, in agreement with \(h_T=0\).

For fixed preceding lowerings, the limiting proportions are
unchanged. If \(k\to\infty\), the last ratio tends to one for
fixed \(u\), and the middle ratio tends to zero for \(r>0\).
If \(k\) stays bounded, only \(u=1\) has nonzero limiting
\(\omega_u\), with the same conclusions. The tight tail estimate
in Section 3 of the quartic note applies in either case. Since
there are finitely many steps and each remaining mass is at most
one, successive truncation of the sums proves the claimed
replacement rule. In particular it discards every differentiated
factor and gives \(h_T^j\) from \(K^j\). Subsequences with bounded
or diverging \(k\) exhaust the alternatives.

The first line of (3), after removing the powers of two, now has
the limiting recursion (1). For the root in the second line the
factor \((b-1) h_S^{b-2}\) is exactly differentiation of the root
polynomial. This proves the limit in (2). For \(n=2\) it is also
immediate from the quadratic response, including \(k=0\).

## 3. Positivity by an additive shift

For any real numbers \(\ell_i\) put \(L_T=\sum_{i\in T}\ell_i\).
For arbitrary weights \(g_J\) the partition polynomials obey
\[
 P_T(t+L_T)=\sum_{\pi\ {\rm partition\ of}\ T}
                  t^{|\pi|-1}\prod_{J\in\pi}P_J(L_J).             \tag{5}
\]
To prove this let \(G(x)=\sum_{J\ne\varnothing} g_J\prod_{i\in J}x_i\)
and solve the scalar formal equation
\(Y=zG((x_i e^{\ell_i Y})_i)\). Extract the squarefree monomial
of \(T\) from \((e^{tY}-1)/t\) at \(z=1\). Only finitely many
powers of \(z\) contribute. Lagrange inversion at power \(b\)
gives \(1/b\) times the coefficient of \(u^{b-1}\) in
\(e^{tu}G((x_i e^{\ell_i u})_i)^b\). The squarefree term from each
partition into \(b\) blocks yields \((t+L_T)^{b-1}\) times its
weights. At \(t=0\) this identifies the squarefree coefficients
of \(Y\) as \(P_J(L_J)\). Expanding the exponential of \(Y\)
directly now gives (5).

The function \(d\) is concave and homogeneous of degree one, as
checked in Section 4 of [the quartic note](BULK.md). For a mixed
subset \(T\), take a linear upper support of \(d/d(A,B)\) at
\((A_T,B_T)\), assigning its value at each leaf to \(\ell_i\).
For \(0\le\rho<1\) take the tangent. For \(\rho=1\) take the
smaller coordinate or their mean at equality, with the same
normalization. Thus \(L_T=h_T,\ L_J\ge h_J\) on every subset.
For a one-sign \(T\), all \(h_J=0\) and \(P_T(t)=t^{|T|-1}\).
Induct in the size of the set. The constant term at \(h_T\)
vanishes for nonsingletons, and (5) shows all higher coefficients
at \(h_T\) are nonnegative by induction on the proper blocks.
Also \(P_T\) is monic, hence \(P_T(u)>0\) for \(u>h_T\).
This gives \(P'_S(1)\ge0\).

When \(0\le\rho<1\) both partial derivatives at the mixed total
are strictly positive, and the same holds for the mean support
at equal totals when \(\rho=1\). The partition into the two
one-sign blocks therefore contributes strictly positively to the
linear term in (5). If \(\rho=1,\ A>B\), use \(L_T=B_T/B\).
A nonsingleton contributes positively precisely when \(B_T>A_T\).
In a two-block partition at least one block has a positive excess
on the \(A\)-side, so this block must be a singleton. The other
block contributes positively exactly when the removed positive
part exceeds \(A-B\), also true in the two-singleton case.
Interchanging the signs proves the remaining case.

## 4. Scope

The strict result holds at each fixed order. It gives neither a
uniform estimate in the order nor a sum over the phases of a real
input. The zero-limit edge does not imply a zero coefficient. No
control of low ellipsoid parameters is included. In particular
the theorem supplies an analytic sign mechanism for the Taylor
experiment and leaves rigidity of a real body open.

The [independent scalar implementation](limit.py) evaluates the
partition recursion and the contraction operators in (3). Its
[small replay](limit.log) compares 65 exact projections of orders
two through seven with direct spherical inversion, and checks (5)
at an additional signed shift for each example and both endpoint
values of \(\rho\). The last lines illustrate finite-frequency
errors, including slow decay at one zero-limit edge. They do not
establish the limit.
