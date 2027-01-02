# Detecting constant multiplier fields from ordinary moments

2 January 2027. Principal derivation after A15. This gives a finite exclusion test, an exact limiting characterization, and a mechanism for exponential separation of nonconstant responses. It does not prove that only ellipsoids pass the tests.

## 1. The compression

Center and scale so the inclusion is contained in the unit ball B with positive missing volume. No condition on where the origin lies relative to the inclusion is needed. Write \(dm=dx/|B|\) globally, \(V=m(\Omega)\), \(E=B\setminus\Omega\), \(\chi=1_\Omega\), and let \(T_p\) be the whole-space Fourier multiplier with real bounded even symbol \(p(\xi/|\xi|)\). It is self-adjoint. For independent real polynomials \(f_i\), put
\[
 m_i=\int_\Omega f_i\,dm,\quad
 G_{ij}=\int_E f_i f_j\,dm+m_i m_j/V,\qquad
 L_i(p)=\int_\Omega T_p(f_i1_B)\,dm,\qquad
 \mathcal H(p,q)=L(p)^T G^{-1}L(q)/V.                     \tag{1}
\]
G is strictly positive definite since a nonzero polynomial cannot vanish on a set of positive measure. The same moments of the *same* body occur in all three expressions. All multipliers below are smooth on the sphere.

**The test.** If \(T_{p_j}\chi\) is constant on \(\Omega\) for each j, then
\[
             \sum_j \mathcal H(p_j,p_j)
                 \le \sup_{S^2}\sum_j |p_j|^2.             \tag{2}
\]
Indeed on \(L^2(B,dm)\) let P keep everything on E but replace the value on \(\Omega\) by its mean there. It is an orthogonal projection. Then \(G\) is the Gram of \(P f_i\). By self-adjointness and the constant response, \(L_i(p)=\langle P f_i,T_p\chi\rangle_B\). Bessel bounds the left side by the global sum of squared norms divided by V. Plancherel gives (2). The same proof works with separate probe spaces for different symbols.

Compared to a direct polynomial approximation to a singular kernel, (1) moves the multiplier onto the whole reference ball. It costs only ordinary moments through twice the maximal polynomial degree. There is no truncation error in (2). A finite successful test can exclude a specified load, an axis or an entire shape, according to the symbols used. Finite non-exclusion has no positive implication.

## 2. The spectrum for the physical problem

Use probability area on the unit sphere. Denote the real spherical harmonics of degree l by \(\mathcal Y_l\). The [physical equivalence](../../knowledge/EQUIVALENCE.md) gives constant responses on the inclusion for
\[
       (e\cdot v)v_i,\qquad ((e\cdot v)^2-c)v_iv_j .       \tag{3}
\]
This follows by differentiating the two potential laws. Conversely constancy of this list implies the two laws on a connected open body, by integration. The constant symbol acts as the identity and can always be subtracted. This step fixes one c throughout.

The first list modulo constants spans three independent vectors in \(\mathcal Y_2\). For the second list, multiply a trace-free quadratic q by \((e\cdot v)^2-c\) and project onto \(\mathcal Y_4\). The projection is injective. Its kernel would require \(|v|^2\) to divide \((e\cdot v)^2 q\) as a polynomial, hence to divide q. A trace-free multiple of \(|v|^2\) vanishes. The remaining trace is supplied by the first list. Thus **eight** independent mean-zero symbols in \(\mathcal Y_2\oplus\mathcal Y_4\) must have constant response.

Let \(\lambda_1\le\cdots\le\lambda_d\) be the generalized eigenvalues of (1) relative to the angular \(L^2\) Gram on a full space of dimension d. Any orthonormal subset has sum of squared point values bounded above by d, by completion to a basis and rotation invariance. The sum of the r smallest eigenvalues minimizes the trace on r-dimensional subspaces, as follows by expanding an orthonormal frame in the eigenbasis. Applying (2) on the unknown physical subspace proves
\[
 \sum_{j\le3}\lambda_j(\mathcal Y_2)\le5,\qquad
 \boxed{\sum_{j\le8}\lambda_j(\mathcal Y_2\oplus\mathcal Y_4)\le14}.  \tag{4}
\]
In particular three eigenvalues strictly above 5 in the first test exclude every first-law direction. Seven strictly above 14 in the second exclude **every axis and every real c at once**. No symmetry of \(\Omega\) is used. An ellipsoid passes for the entire symbol space by the quadratic and quartic potential identities. Thus a violation also rules out ellipsoidality. The scalar and simple-spectrum premises imply all quadratic responses constant. For a purely self-contained exclusion of those two branches via (4) one can additionally use the known implication from quadratic Newtonian potential to ellipsoid, or a direct first-space violation.

For testing particular axes the reflection \(U(v)=2vv^T-I\) supplies the two vector symbols
\[
       Ue,\qquad W_e=2(e^TUe)Ue-e .
\]
They have norm one. The second expands to \(8(e\cdot v)^3v-4(e\cdot v)v-4(e\cdot v)^2e+e\). Each component is in the span (3) and constants for every c. The two sums in (2) taken separately are bounded by one. The first sum is quadratic in e. The code tests its matrix minus I for positive definiteness. W by itself drops the horizontal spin-two condition. Full matrices are stored to investigate the two missing material directions \( ((e\cdot v)^2-c)\,(v_1^2-v_2^2,2v_1v_2)\) in an adapted frame.

## 3. Why the method can see more than finite rank

For an increasing sequence of all ball polynomials of degree at most n, \(\mathcal H_n(p,p)\) is nondecreasing by the Rayleigh quotient formula \(\sup_f |L_f(p)|^2/(V\|P f\|_B^2)\). It is bounded precisely when \(T_p\chi\) is constant a.e. on \(\Omega\). Indeed boundedness implies \(L_f\) is continuous in \(\|P f\|\). By polynomial density and continuity in the ordinary norm, \(L\) then vanishes on the kernel of P, the mean-zero functions supported on \(\Omega\). The converse is (2).

There is a quantitative dichotomy. For a nonconstant interior field choose two interior points \(a,b\) with distinct values, each at distance at least \(\delta>0\) from the complement. The fields here are analytic inside by the Poisson equations. Use
\[
 q_{j,a}(x)=(1-|x-a|^2/4)^j,\qquad
 f=q_{j,a}/\int_\Omega q_{j,a}dm-q_{j,b}/\int_\Omega q_{j,b}dm.
\]
On B the factors lie in [0,1]. Each denominator is bounded below by \(Cj^{-3/2}\) for large j by integrating on a ball of radius \(j^{-1/2}\). The normalized kernels concentrate at the two centers, including in the pairings with the exterior \(L^2\) field, whose distant contribution decays exponentially. Thus \(L_f\) tends to a nonzero difference, whereas \(\|P f\|_B\le C'j^{3/2}(1-\delta^2/4)^j\). Consequently
\[
       \mathcal H_{2j}(p,p)\ \ge\ C''j^{-3}(1-\delta^2/4)^{-2j}.
\]
On any fixed finite symbol space the same lower bound holds uniformly on the unit sphere of the orthogonal complement of the constant-response kernel. Choose finitely many pairs of interior points whose differences separate this complement by iteratively decreasing the kernel dimension. The maximum of the absolute differences has a strictly positive minimum there. All convergence estimates are uniform by finite dimensionality. Thus the number of bounded eigenvalues at infinite order equals the dimension of the constant-response space. In particular a limiting seven-direction divergence is a sufficient exclusion mechanism. Whether every nonellipsoid has that property is an **open stronger question**. Rank loss alone would still need to contain the special physical subspace (3).

The full test with the specific symbols also has a compact parameter version. Replace the material pair \(1,c\) by normalized \(\alpha,\beta\), \(\alpha^2+\beta^2=1\), and the factor by \(\alpha(e\cdot v)^2-\beta\). At \(\alpha=0\) all quadratic components are constant, hence the physical scalar-loading premise holds. If some axis and normalized parameter pass the individual (2) bounds for all the listed components up to each n, nested compactness gives one common axis and parameter at every degree. The density argument gives constancy. For a fixed body failing the physical premise, some finite degree therefore excludes it. This supplies no uniform degree over all shapes. The finite, non-nested probe lists in this campaign are diagnostics and are not the entire limiting hierarchy.

## 4. Exact transfer on the reference ball

For \(Y_l\in\mathcal Y_l\) and \(0\le l\le n,\ n-l\) even, set
\[
 S_{n,l}(x)=\int_{S^2}P'_{n+1}(v\cdot x)Y_l(v)\,d\omega(v).
\]
Here \(P_j\) is the Legendre polynomial. The boundary trace is \(Y_l\) since \(P'_{n+1}=\sum_{j=n,n-2,\ldots}(2j+1)P_j\). The polynomial S is orthogonal on B to lower degrees. Indeed the average of a lower polynomial on a plane disk is a lower polynomial in the signed height, and \(P'_{n+1}\) is orthogonal to such polynomials with weight \(1-t^2\) by integration by parts. The same reasoning applied to S shows its plane integral along normal u is
\[
        \pi(1-t^2)P'_{n+1}(t)Y_l(u)/P'_{n+1}(1),\quad |t|<1.
\]
An even angular multiplier multiplies its one-dimensional slice transform by \(p(u)\) by the Fourier slice identity. Polar Fourier inversion is \(-1/(2\pi)\) times the probability-sphere average of the second derivative of the plane integral. Since
\(-[(1-t^2)P'_{n+1}]''=(n+1)(n+2)P'_{n+1}\), and interior points never reach the endpoint distributions,
\[
     T_p(S_{n,l}1_B)(x)=\int P'_{n+1}(u\cdot x)\,p(u)Y_l(u)\,d\omega(u)
             \quad(x\in B).
\]
Thus each orthogonal ball degree is preserved and the angular product is projected to degrees at most n. The Fourier step is distributional, or follows by regularization on compact interior subsets. This extends the use of ball slices in [the earlier adjoint argument](../20261226_principal/interior_defect.md). In contrast with the formal inverse at a sphere, the source here need only be an indicator inside the reference ball. No assumed continuation across a boundary is involved.
