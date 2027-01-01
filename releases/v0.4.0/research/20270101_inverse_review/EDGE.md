# The limiting equal-weight matrix and a trivalent tree representation

1 January 2027. Consequences of [the fixed-order theorem](ALL_ORDERS.md)
at the highly contracted endpoint \(\rho=1\). This includes every
fixed zonal harmonic as the total frequency grows. No material
correction or nonlinear multipliers are included.

## 1. A matrix limit by congruence

Fix a finite list of positive partitions \(P\) of the same total
\(M\), initially with integer parts. For each pair \(P,Q\), label
the parts of \(P\) positive and those of \(Q\) negative. Use (1)
of the fixed-order theorem with **unnormalized** heights
\(h_T=\min(A_T,B_T)\). Write \(n=|P|+|Q|\) for the number of
occurrences, including repeats. The limiting kernel is
\[
              B(P,Q)=M^{2-n}P'_S(M).
\]
Indeed scaling all heights by \(M\) scales the coefficient
\(g_T\) by \(M^{|T|-1}\). This follows inductively from the
partition recursion.

Multiply all part sizes by an integer \(L\to\infty\). Consider the
coefficient matrix in the actual formal response \(Z\) on these
monomials for a common output \(Y_{j,j,0}\), with \(j=o(L)\).
Set \(k=LM-j\). Divide the matrix by the common positive factor
\(2 C(LM,LM,k)\) and multiply each row and each corresponding
column by
\[
             \frac{\prod_m(\mathrm{mult}_P(m))!}
                  {(2k)^{|P|-1}} .
\]
The result tends to \(B\), since
\((k)_{\underline{n-2}}/k^{n-2}\to 1\).
Consequently the inertia of any fixed **nonsingular** limiting
block holds also for the raw matrix at sufficiently large \(L\).
The same holds for any fixed positive linear combination of fixed
zonal rows, using \(LM\) in place of \(k\) in the diagonal scaling
and the corresponding positive combination of the common factors.

## 2. A finite formula for any pair of partitions

Write \(D_T=A_T-B_T\). At \(0\le t\le1\) put
\(V_T(t)=P_T(B_T+tD_T)\). Applying the additive shift identity
at the indicated additive arguments and extracting the coefficient
linear in an extra scalar gives, for \(|T|\ge2\),
\[
       V'_T(t)=D_T\sum_{\{J,K\}\vdash T} V_J(t)V_K(t),           \tag{1}
\]
with unordered bipartitions into nonempty blocks. Singletons are
one. For \(D_T>0\) integrate from zero, where \(V_T(0)=0\).
For \(D_T<0\) integrate backwards from one, where \(V_T(1)=0\).
For \(D_T=0\) a nonsingleton is identically zero. At the full
balanced set the same shift gives, for any \(t\),
\[
             P'_S(M)=\sum_{\{J,K\}\vdash S} V_J(t)V_K(t).         \tag{2}
\]

Define \(H(P,Q)\) by summing over unrooted trivalent trees with
the distinct labelled leaves in \(S\). Orient the edges to carry
positive flow from the positive leaves to the negative leaves,
with conservation at internal vertices. This determines each
edge flow by the magnitude of the excess on one side of its cut.
Discard a tree with zero flow. Give positive leaves time zero and
negative leaves time one. Integrate Lebesgue measure over one
time in \((0,1)\) for each internal vertex, requiring times to
increase along each edge. Weight this volume by the product of
the flows on **internal** edges only. Thus a tree contributes the
product times the number of compatible vertex orders divided by
\((n-2)!\). For the two-leaf case set \(H=1/M\).

Then
\[
                     B(P,Q)=M^{3-n}H(P,Q).                       \tag{3}
\]
In fact (1) recursively generates the two sides of a tree cut at
time \(t\). A nonsingleton side contributes the flow of its
attachment edge and the integral for its adjacent vertex. A
singleton contributes one. Fix a tree and almost any compatible
assignment of vertex times. For each edge crossing \(t\), (2)
counts it once by the bipartition of its leaf set, and the integrand
has the full internal product times that crossing flow. An internal
cut edge has supplied its flow twice, and an external cut edge once.
The crossing flows sum to \(M\) by conservation. Thus
\(P'_S(M)=M H(P,Q)\), also true directly at two leaves.
This derivation does not require an external enumeration theorem.

## 3. Two-part inertia

Scale \(M=1\) and write the partitions as \((p,1-p)\) and
\((r,1-r)\) with \(0<p,r\le1/2\). The three four-leaf trees give
\[
 B(P,Q)=\tfrac12(1+|p-r|+|p+r-1|)=1-\min(p,r).
\]
For a zero-sum vector \(v\) on distinct smaller parts,
\[
           v^*Bv=-\int_0^{1/2}
                    \left|\sum_{p>u}v_p\right|^2\,du.
\]
The right side is strictly negative unless \(v=0\), by consecutive
differences of the partial sums. Any nonempty block of \(m\)
distinct such partitions has one positive and \(m-1\) negative
eigenvalues, since the diagonal entries are positive. Inclusion
of the singleton adds the row and column identically one.
For example (1) gives this singleton formula by setting the sole
positive part equal to the whole mass. Every proper subset
containing this part has positive excess, so at \(t=0\) in (2)
only the singleton against the pure negative block contributes.
The Schur complement is therefore \(-\min(p,r)\), strictly negative
definite with no zero-sum restriction. Section 1 transfers both
inertias to raw Taylor blocks at large dilations. For a two-part
block, its products can be set independently because the unordered
pairs share no frequency. This observation does not remove
higher-order or other-frequency contributions to the physical laws.

## 4. Exact higher-part tests

[edge.py](edge.py) computes (1) of the fixed-order theorem using
integer polynomial arithmetic and checks (3) by independently
integrating the tree at the **last** trivalent vertex. At this
vertex either two negative leaves are supplied by one incoming
edge, or a negative leaf receives two positive incoming flows
from a bipartition of all remaining leaves. In the first case
replace the pair of negative leaves by their sum and multiply by
its flow. In the second case cap both earlier components by a
negative leaf of the corresponding incoming flow, multiply their
two values by those flows, and sum over unordered splits.
The two-leaf convention cancels the flow on any external edge.
Integration of the common terminal time multiplies the sum by
\(1/(n-2)\), since there are \(n-3\) earlier vertices.

The [exact replay](edge.log) checks 1,316 entries for all integer
partitions of \(M=5,\ldots,10\) through length four. Rational
symmetric elimination on the combined blocks, ordered by
increasing length, gives the following counts of pivots.

| \(M\) | length 1 positive | length 2 negative | length 3 positive | length 4 negative |
|---:|---:|---:|---:|---:|
|5|1|2|2|1|
|6|1|3|3|2|
|7|1|3|4|3|
|8|1|4|5|5|
|9|1|4|7|6|
|10|1|5|8|9|

These finite inertia results transfer by Section 1. The signs by
length concern the successive Schur complements. The standalone
three-part and four-part blocks can be indefinite, as recorded in
the replay. Alternation at arbitrary lengths or totals remains
unproved.
