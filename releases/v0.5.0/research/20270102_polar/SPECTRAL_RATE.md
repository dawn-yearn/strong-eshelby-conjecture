# A predicted slope and a rank test at two depths

2 January 2027. Derivation following the local pilot. Use (1) of [the moment test](THEOREM.md), with a fixed pole at zero, \(B_\delta\subset\Omega\subset B\), and \(\delta=\operatorname{dist}(0,\Omega^c)\in(0,1)\). Let \(\mathcal P\) be a finite space of even symbols of degrees up to four and \(u_p=T_p\chi\). Each \(u_p\) is biharmonic inside, since applying \(\Delta^2\) differentiates the constant density by a homogeneous fourth-order operator. Use a finite list of distinct real spherical harmonics \(Y_i\) of positive degree \(l_i\), orthogonal within each degree, and include the scalar probe. At depth k the polynomials are
\[
 q_{i,k}(x)=(1-|x|^2)^k |x|^{l_i}Y_i(\hat x),\qquad q_{0,k}=(1-|x|^2)^k.
\]
Denote their compression by \(\mathcal H_k\). These are not nested. The following statement concerns *unrounded* exact forms, not fixed-precision storage at arbitrarily large k.

For \(r<\delta\), the regular spherical expansion gives
\[
 \int Y_i(v)u_p(rv)d\omega(v)
   =r^{l_i}\big(A_i(p)+r^2B_i(p)\big).
\]
Indeed the radial Laplace operator acts on \(r^sY_l\) by the factor \(s(s+1)-l(l+1)\) and lowers the degree by two. Among regular analytic terms of the right parity the double Laplacian permits only the displayed two powers. The covectors A and B are determined by the interior Taylor coefficients.

**Proposition.** Let \(D\) be the rank of the stacked covectors \((A_i,B_i)_{i>0}\) on \(\mathcal P\). For any fixed positive integer b, precisely the largest D eigenvalues of \(\mathcal H_k+\mathcal H_{k+b}\) grow exponentially. Each has limiting logarithmic slope
\[
                         -2\log(1-\delta^2).
\]
All other eigenvalues have nonpositive upper logarithmic slope (use \(\log0=-\infty\)). In particular D above six for the fourteen mean-zero symbols excludes the two laws. D is the rank of the sampled positive degrees only. A small D does not classify the body.

**Proof.** Set \(d=1-\delta^2\). The exterior Gram of the probes is bounded above by \(C d^{2k}I\). For every \(0<h<d\) the part of E with \(1-r^2>h\) contains a nonempty open subset, by Lipschitz regularity at a closest boundary point. Polynomial independence on that subset bounds the exterior Gram below by \(c_h h^{2k}I\), also a lower bound for G. All constants may depend on the body and chosen modes. The numerator L is uniformly bounded on unit p. This gives upper exponent at most \(-2\log d\) by taking h up to d.

For \(i>0\) define \(f_{i,k}=q_{i,k}-(m_{i,k}/m_{0,k})q_{0,k}\) to center on the body. The numerator of the ratio is \(O(d^k)\) by angular cancellation on the full ball. The denominator is comparable to \(k^{-3/2}\) by integration in a fixed subball. Thus the centered probe has squared P-norm \(O(d^{2k})\). Inside the centered ball use the displayed angular expansion. Extend these *two radial powers* separately to radius one, at cost \(O(d^k)\). The actual integral on the remainder is \(O(d^k)\) by Cauchy and the global norm bound. Hence
\[
 L_{f_{i,k}}(p)=a_{k,l_i}\left(A_i(p)+
                 \frac{2l_i+3}{2k+2l_i+5} B_i(p)\right)
                     +O(k^{3/2}d^k),
 \qquad a_{k,l}=\tfrac32\mathrm B(l+3/2,k+1)\asymp k^{-l-3/2}.
\]
The subscript denotes evaluation on the indicated probe. The same holds at \(k+b\). The two coefficients of B differ by a nonzero quantity of order \(k^{-2}\). On the orthogonal complement of the kernel of the stacked map, the largest of its outputs on a unit vector is bounded below by a positive constant. Thus at least one centered pairing over the two depths is bounded below by an inverse power of k, uniformly on that unit sphere. The Rayleigh quotient and the min-max principle give the matching lower exponent for the first D descending eigenvalues.

On the kernel of the stacked map, the positive-degree pairings are \(O(d^k)\). For the scalar pairing subtract the constant \(L_{0,k}(p)/m_{0,k}\) from the field. This number grows at most polynomially, and the subtracted constant contributes at most polynomial cost by (2) for the constant symbol. All pairings of the remainder are bounded by a polynomial times \(d^k\) because \(m_{i,k}=O(d^k)\) for positive degrees. The lower bound on G now bounds the remainder's quadratic form by a polynomial times \((d/h)^{2k}\). Take h up to d, apply min-max on this kernel, and obtain the final assertion.

**Interpretation.** In comparing growth, using an observed relative rate alone can mistake the geometry of the enclosing shell for a physical distinction. The quantities to discover are the dimension and orientation of the growing subspace, the separation between first and joint tests, and the loss from unresolved spins. Comparisons of the two depth matrices are valid for (4) of the moment test after dividing their sum by two. Before using an empirical rank plateau as evidence, vary the probe list, test enclosure widths and retain the separate material directions. This proposition is a finite-probe analytical result. It confers no uniform rate over all bodies and supplies no universal lower bound on D.
