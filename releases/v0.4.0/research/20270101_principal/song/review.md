# Independent reading of PC-90197 #18073

1 January 2027. [Submission](https://github.com/OpenRSI-Foundation/physics-commons/issues/18073) and [Song v1.0.0, TeX](https://github.com/ssong26/Special_Eshelby_Inclusions/blob/v1.0.0/paper/special_inclusions.tex). Checked the source text of the five proofs. Git tree 737224451845be5fb1fa60d661b31d595802f040, TeX blob bfe6a21df1c03b1b2fdca84d314ff24732d03973. The author reports no human verification of the manuscript. I used my own rational check for the two numerical tables in the proof. I found no material error in the five arguments. This is a research assessment, without formal verification or a claim of priority.

## The matched case

In coordinates of the matched ellipsoid write the volume as $V$, the matched density as $\theta$, the plane areas as $f_u(s)$ and the angular mean with the positive transformed weight divided by its integral as $\langle\cdot\rangle$. Put $v_u=\int s^2 f_u/V$. The centroid is at zero by antisymmetry of the gradient and invertibility of the quadratic part. The homogeneous kernel virial and the ball sections give $\langle v_u\rangle=1/5$. The operator in Song §3 is exactly the divergence of the field used in the project's 27 December identity (working reference not included: research/20261227_principal/radon_tail.md), up to normalization and application to the signed discrepancy. The same calculation on the density of the actual body gives
$$
 \left\langle\int [(1-s^2) f_u'^2-f_u^2]\right\rangle=0,
 \qquad
 \left\langle\int f_u'^2\right\rangle=2\pi\theta V .
 \tag{1}
$$
For the first formula use the contraction of $5\int xx^\top-VI$ against the quadratic coefficient, which is zero by the averaged moment. The second follows by tracing the Hessian. Alternatively integrate the degenerate operator directly over the body, using the interior polynomial. This works in the open-set setting by $W^{2,2}$ approximation. In the signed-discrepancy proof the zero boundary flux on the unit sphere and the parabolic section of the matched ball supply the same cancellation.

In particular if the support lies inside the closed unit ball, use the earlier calibrated identity (6) with comparator $3V(1-s^2)_+/4$. Even if the two density parameters differ, both Hessian matrices are proportional to $\langle uu^\top\rangle$. Hence the right side is zero. On the left there is no tail and each profile discrepancy has **zero mass**. The Legendre bound starts with eigenvalue two, so the discrepancy vanishes. Fourier uniqueness and regular openness give equality. Song's uncalibrated version instead cancels the negative constant mode against degree two in the angular average. Both routes work for positive-a.e. angular multiplier, including the matched endpoint at zero. The containment condition is not known for general solutions.

### A consequence for protruding bodies

If $\Omega\subset R B$ in this chart with $R>1$, write $\beta=V/(\theta |B|)$, $p_j(u)=V^{-1}\int f_u(s)L_j(s/R)\,ds$, and $\operatorname{Var}(v)=\langle(v-1/5)^2\rangle$. Then
$$
 \frac{1}{\beta}\ \ge\
 \frac{7R^2-3}{4R^5}+
 \frac{75\,\operatorname{Var}(v)}{4R^5(R^2-1)}
 +\frac{\sum_{j\ge3}(2j+1)(j(j+1)-1)\langle p_j^2\rangle}
 {3R(R^2-1)} .
 \tag{2}
$$
Indeed the left side of (1) with $R^2-s^2$ becomes $2\pi\theta V(R^2-1)$. Use the Legendre bound on $[-R,R]$ with $p_0=1$, $p_1=0$, $p_2=(3v/R^2-1)/2$ and divide. The leading term tends to one as $R\downarrow1$. The coefficient of the variance diverges. This estimate does not force absence of protrusions. The known density bound $\beta\le1$ here follows by comparing $\langle\int f_u^2\rangle=4\pi\theta V/5$ with the parabolic minimum at fixed mass and averaged second moment, as in the profile deficit (working reference not included: research/20261227_principal/radon_density.md).

## The four shape classes

* **Quadratic in the loading direction.** In §4 integration in $t=z/|y|$ lowers the effective degree of the surviving terms to $m-2$ for the horizontal derivative of order $m$. For $c=0$ an extra two powers are needed. In the tilted induction, a lower even frequency $h$ of $D^l$ goes to the earlier index $(h+\delta)/2+1+l$. The generating functions for the remaining top coefficients have independent powers of a nonconstant rational function, even when the linear numerator vanishes at one pole. Without a first harmonic the polynomial dependence on the additional even derivative order excludes all but a single frequency for exceptional nonpositive integers, and squaring excludes that one. See [poles](poles.md) for a different argument enlarging the shape class under either single law.
* **Quartics.** In §5 the two signed reciprocals are used after normalizing $Q_2$. For a positive-a.e. symbol the nonzero diagonal Legendre coefficient in each pure top degree gives a positive integral, so $Q_3$ then $Q_4$ reduce by traces. This use of positivity does not extend to the indefinite range. The [two-test conversion](quartic.md) instead uses earlier project results on each harmonic in the chart.
* **Two consecutive even degrees.** The Kelvin split at degree $l$ in §6 has leading coefficient $-1/(2l-1)$, since $\Delta(|x|^2 h_l)=-(4l-2)h_l$ for the exterior multipole. The first law removes the lower degree and both moment rows survive with the stated angular-order restriction. At $k=n/2-1$, strict monotonicity on the positive half-line applied to $q^k-Q^k$ proves the claim. Without the angular-order restriction the missing sectoral modes are a real obstruction to that step.
* **Sextic.** The two rows on $q$ leave angular orders four through six beyond the quadratic. I checked the product decompositions at orders zero, two, three and four in $q^2$. For instance order three has the positive pairs $(4,-1),(5,-2),(1,2)$ and no other nonzero independent pair. Its two high-degree equations give the required relation between $B\bar E$ and $C\bar F$. At order two the two columns are independent for all complex ratios because their normalized determinant has nonzero imaginary slope and strictly positive restriction to the real line. If $B=0$ the order-zero combination eliminates the others. If $B\ne0$ the remaining order-four equations contradict the positive rotational mean. The independent [Python script](legendre_check.py) uses only integer binomial coefficients and rational arithmetic, with [output](legendre_check.log) for both tables and the determinant.

These arguments provide a way to pass from special finite representations to exact rigidity. The body in the original problem has no prescribed representation and no restriction on the energy in the angular orders omitted by the two-row test.
