# An octic rigidity certificate at the sectoral resonance

1 January 2027. Computer-assisted partial theorem. The source for the angular formulation is [the shell expansion](../../song/quartic.md) following [Song, v1.0.0](https://github.com/ssong26/Special_Eshelby_Inclusions/blob/v1.0.0/paper/special_inclusions.tex). This proof uses only integer arithmetic in the finite part. No optimizer convergence is assumed.

## Statement

Let a centrally symmetric body be given in spherical coordinates about its center by \(0\le r<q(v)^{-1/2}\), where q is a strictly positive real even spherical polynomial of degree at most eight. Equivalently \(q(v)=Q_8(v)\) on the sphere, with \(Q_8\) homogeneous of degree eight, so that the open body away from zero has \(Q_8(x)<|x|^6\). Choose **any** unit loading direction e. Suppose that for the potentials \(\Delta N=\chi_\Omega,\ \Delta H=N\) with the standard whole-space kernels, \(N_e\) is affine and \(H_{ee}-N/11\) is quadratic near zero. Then q has degree at most two and the body is an ellipsoid.

This includes the degree-four sectoral resonance at the ball. There is no alignment hypothesis on the polynomial or its quadratic part. The fixed c and the shape class are restrictions relative to [GOAL](../../../../GOAL.md).

## Angular equations

Choose e vertical and write \(t=v_3,\ w=v_1+i v_2\). Use integer-normalized unassociated Legendre derivatives \(h_{lm}(t)\) obtained from the m-th derivative of the Legendre polynomial \(P_l\), with positive leading coefficient and primitive integer coefficients. The basis at order m is \(w^m h_{lm}\) for \(m\ge0\), and its conjugate for the opposite order. Coefficients obey \(x_{l,-m}=\overline{x_{lm}}\).

Let \(j=2k+2,\ k\ge1\). The two axial laws give
\[
 \int q^k\bar w^m h_{lm}\,dS=0,\qquad
 l=j,j+2,\quad 0\le m\le j-1 .                                  \tag{1}
\]
In fact the shell formula gives \(B=\sum_{l\ge j}[z^j]P_l(z)\Pi_l q^k\) orthogonal to \(t p\) and \(t^3 p\) for every homogeneous p of degree \(j-1\). Here \(\Pi_l\) is spherical harmonic projection. Testing with \(p=\bar w^m t^{j-1-m}\), the first product selects grade j with nonzero leading coefficient in t. The second product then selects grade \(j+2\) with nonzero leading coefficient. Orthogonality discards all higher projections. The full second law also gives \(\int B(t^2-c)\bar w^j=0\). Since
\[
 \frac{[z^j]P_{j+2}(z)}{[z^j]P_j(z)}=-\frac{2j+1}{2},
 \qquad \Pi_j(t^2\bar w^j)=\bar w^j/(2j+3),
\]
it reduces at \(c=1/11\) to
\[
       \int q^k\bar w^j (9-11(2j+1)t^2)\,dS=0 .                  \tag{2}
\]
For \(k=1\), (1) removes orders zero through three of grades four and six. The extra test (2) is a multiple of the conjugate degree-six order-four harmonic. It removes that coefficient and leaves the corresponding degree-four one free. The remaining 29 labels count the two conjugate signs separately. A **defect** is any variable of grade greater than two.

## Integer evidence and its interpretation

Use the rows (1) and (2) for \(2\le k\le6\). For each row multiply by every monomial of degree \(6-k\) and spin \(-m\), keeping the real part. Spin means the sum of the signed orders of a product. At m zero, choose just one of each conjugate pair of multipliers. After azimuthal integration all coefficients are rational up to a common nonzero factor. The checker uses the recurrence for \(2^lP_l\), ordinary differentiation and primitive integer normalization. The remaining integral is half the integral of \(p(t)(1-t^2)^g\) over \([-1,1]\). The degree is at most \(8k+2k+4\le64\), so the common denominator \(\mathrm{lcm}(1,3,\ldots,65)\) suffices by the binomial formula. The multinomial factors in \(q^k\) are included.

Call the resulting real polynomials \(R_j\), now indexing the list of 20,529 multiples. In computing them coefficients of conjugate monomials are added because their real parts agree. Choose the positive integer variable scales \(s_i\) of the witness, equal on each conjugate pair, and write \(x_i=s_i X_i\). For every nonnegative spin r let \(z_r\) be the vector of cubic monomials in X containing at least one defect and of spin r. The check computes the exact real polynomial
\[
 P(X)=\sum_j v_j R_j(sX)
    -D\sum_r z_r^* (C_r C_r^\top+\operatorname{diag}d_r)z_r .
 \tag{3}
\]
The \(v_j,D,C_r,d_r\) are integers from the witness, \(D>0,\ d_{ri}>0\). It checks that every nonzero real-part monomial of P is a spin-zero sextic containing at least two defects. Split any such monomial into two triples with at least one defect each. After conjugating a negative-spin triple both absolute values occur in the vector list, possibly at the same entry. Thus the absolute value of its real part is at most \(\sum_r\|z_r\|^2\). Writing E for the sum of absolute coefficients of P suffices. For the stored witness the exact result is
\[
                   \left\lfloor D\min d_{ri}/E\right\rfloor=918277.
\]
Consequently the first sum in (3) is strictly positive if any \(z_r\ne0\). It vanishes by (1) and (2), so every cubic containing a defect vanishes. Every defect cube occurs up to conjugation. This proves the theorem since a positive quadratic on the sphere homogenizes to a positive definite form.

## Reproduction

Run the standard-library [checker](check.py) with [resonance.json.gz](resonance.json.gz) as its only argument, for instance from this directory with the a standard Python 3 interpreter.

~~~powershell
python -B "check.py" "resonance.json.gz"
~~~

The witness SHA-256 is 6DB5AF2C8393ABF2ECF0AFAC58F1F7EF9D70EB4F3176D888C8CEC9D3E9245100. [Recorded check](resonance.log). The stored [sextic control](control.json.gz) instead uses degree four in the certificate, both axial rows, and no sectoral condition. The same splitting proof applies with two pairs.

The search is dispensable for verification. [recover.py](recover.py) uses the approximate Office state, projects the low part exactly by rational elimination, and rounds the Cholesky factors after retaining a diagonal. [Recovery log](recovery.log), [campaign](../CAMPAIGN.md), source of the immutable 7200-step state (working reference not included: research/20270101_office/angular/provisional_resonance_7200). The candidate used **no positivity localizers**. The arithmetic proves a statement about the real polynomial equations even before one assumes that they come from a body.
