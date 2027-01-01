# A material transfer theorem and a positive edge recursion

1 January 2027. This was prompted by the signs of hundreds of rational functions interpolated in the [pilot](pilot_spectrum.log). We use the [material coordinates](pencil.md) and the [shell operators](../../20270101_inverse_review/ONE_SIDE.md). All assertions are formal at the sphere. Signs refer to coefficients in independent variables and in the monic harmonic basis, with the convention \(X=-U,\ Z=-\mathcal V(-X)\). They do not give a sign on a real body with arbitrary phases.

## 1. Transfer of the full nonlinear response

Write \(\lambda_m=2m+3,\ \gamma_m=\lambda_m/b_m\) for \(m\ge3\), and use \(x=-1/c\) as in the pencil note. Let \(T^x(Y)\) be the response Z after changing coordinates by (1) of that note, without retaining any high spin, away from resonance. Write \(T^\infty\) for the \(c=0\) map. At output \(Y_{a,b,0}\) the notation for harmonics follows the shell note. In particular the material channel at positive m is \(Y_{m+1,1,0}\). Denote the extraction of the two signed material channels by \(\mathcal B_m\). This extracts coefficients of Z, without subtracting the linear part of the material equation.

**Transfer.** As rational functions of x at each perturbation coefficient,
\[
 T^x(Y)=T^\infty(D),\qquad
 D_m=Y_m+\frac{\lambda_{|m|}\gamma_{|m|}}{x+\lambda_{|m|}}\,
                  \mathcal B_m T^\infty(D),\qquad |m|\ge3.       \tag{1}
\]
The lower inputs are carried along unchanged. Indeed at fixed X the coordinates are \(Y_m=X_m+\gamma_{|m|} x\,\mathcal B_m Z/(x+\lambda_{|m|})\) and \(D_m=X_m+\gamma_{|m|}\mathcal B_m Z\). Their difference is exactly (1), which has a unique formal solution because the extracted terms have order at least two.

Consequently, if the coefficients of \(T^\infty\) are nonnegative on all material channels and on a requested output for the chosen alphabet, and the alphabet allows all generated high modes, the corresponding coefficients at general x are finite sums
\[
                     \sum_\alpha a_\alpha\prod_m
                     (x+\lambda_m)^{-\alpha_m},\qquad a_\alpha\ge0.
 \tag{2}
\]
This follows by substituting (1) successively in perturbation order. In particular these functions are completely monotone for \(x>-9\), meaning all derivatives of order j have sign \((-1)^j\) or vanish. This includes all negative c and \(c>1/9\). The value at infinity is the least one in this range. These are individual coefficient statements. Even validity for every coefficient would not supply a positive definite phase test.

For a pole bound (2) from the pencil note, list its shifts in **increasing** order \(\mu_1\le\cdots\le\mu_d\), with repetitions. Each denominator in (2) uses a submultiset by the same tree bound. Clearing the bound leaves products of subsets of the linear factors \(x+\mu_j\). Every such product expands with nonnegative coefficients in the Newton basis \(1,(x+\mu_1),\ldots,\prod_{j=1}^d(x+\mu_j)\). Multiply the selected factors successively in increasing order. On a basis element of degree k the next factor contributes the basis element of degree \(k+1\) and \((\mu_j-\mu_{k+1})\) times the original, where \(j\ge k+1\). Conversely a nonnegative expansion in this basis gives (2). One must use the **full bound**, since cancellation of factors need not preserve a certificate expressed in that basis.

## 2. An exact single-opposite theorem

Let the positive background be \(h(w)=\sum_{p\ge2}h_p w^p\) without any other low inputs. Work coefficient by coefficient, so h can be taken polynomial. Add a single negative input at \(\bar w^q,\ q\ge2\). For r positive occurrences of degrees \(p_1,\dots,p_r\), put \(P=\sum p_i\). Then at \(c=0\) the coefficient in the output \(Y_{P-k,q-k,0}\), for
\[
                     r-1\le k\le\min(P-1,q-1),\qquad r\ge1,
 \tag{3}
\]
is **strictly positive**. All other coefficients with both indices positive vanish. The same result holds with the signs exchanged. The nonzero coefficients have the representation (2) with strictly positive constant term for general x, and in particular keep their strict sign for \(x>-9\). A quadratic input here is a free low input, kept unchanged.

### 2.1. Why the zero-material coordinate is a boundary row of multiplication

At the background, \(Z=h+h^2\) is holomorphic and \(X=Y=D=h\). Let W be the derivative \(D_X Z\) there and M multiplication by the physical horizontal coordinate transported through the shell derivative. Suppress the last index zero. The identities of the shell note are
\[
 W=1+2h(M),\quad M=A+LW,\quad
 A Y_{a,b}=Y_{a+1,b},\qquad
 L Y_{a,b}=\ell_a(b)Y_{a,b-1},\quad
 \ell_a(b)=\frac{2b(2b-1)}{(2a+2b-1)(2a+2b+1)}.                 \tag{4}
\]
Set \(\ell_a(0)=0\). These identities follow from \(R^2=1+2h(Rw)\) on this background and splitting coordinate multiplication into harmonic raising and lowering. Both M and W can only increase a and decrease b in the weak sense. Thus any additional variation of the positive input, supported at \(b=0\), is irrelevant for every output under consideration, including the negative material rows. The low input is fixed except for a possible specified negative quadratic seed.

Write the negative variation of X as \(g=\sum_{b\ge0}g_b Y_{0,b}\), allowing auxiliary low terms for now. A direct match of constants gives
\[
 \ell_1(m+1)=\frac{2(m+1)(2m+1)}{(2m+3)(2m+5)}=\gamma_m .
\]
Thus the negative variation of D at \(m\ge3\) is
\[
            \eta_m=g_m+\ell_1(m+1)(Wg)_{1,m+1}=(Mg)_{1,m}.
 \tag{5}
\]
Use the right-hand side to define \(\eta_m\) temporarily also at \(m=0,1,2\). There is no physical equation at those indices.

### 2.2. Exact conjugation of the first two grades

Regard M as a block matrix in a, and identify successive grades by their b index. Write \(L_a\) for the corresponding weighted backward shift. Define f by \(f(t)=t(1+2h(f(t)))\) with \(f(0)=0\), and write \(f(t)=\sum_{n\ge1}f_nt^n\). All coefficients in the \(h_p\) are nonnegative, and \(f_1=1\). Then
\[
 B_a=M_{aa}=f(L_a),\qquad C=M_{10},\quad \eta=Cg.
\]
The first off-diagonal of (4) gives
\[
 C=1+2L_1\sum_p h_p\sum_{j=0}^{p-1} B_1^{p-1-j} C B_0^j .
\]
Treat left multiplication by \(L_1\) and right multiplication by \(L_0\) as commuting variables s and t applied to the identity between grades. The scalar solution is
\[
 \left(1-2s\frac{h(f(s))-h(f(t))}{f(s)-f(t)}\right)^{-1}
     =\frac{f(s)-f(t)}{s-t}\frac{t}{f(t)} .
\]
All quotients are formal divided differences or series with removable factor. Put \(L_*=L_0\), \(E_{bb}=2b+3\). At output b the coefficient of \(L_1^j L_*^{n-1-j}\) divided by that of \(L_*^{n-1}\) equals
\[
 \prod_{u=1}^j\frac{2(b+u)-1}{2(b+u)+3}
      =\frac{(2b+1)(2b+3)}{(2b+2j+1)(2b+2j+3)} .
\]
Summing this from 0 to \(n-1\) telescopes to \(n(2b+3)/(2b+2n+1)\). Hence
\[
 C=E f'(L_*) E^{-1}\frac{L_*}{f(L_*)}.
\]
Now \(L_* E-E L_*=2L_*\), and therefore
\[
 \boxed{\quad R=C B_0 C^{-1}
   = E \big(f(L_*)+2 f'(L_*) E^{-1} L_*\big)E^{-1}.\quad}       \tag{6}
\]
Indeed \(E^{-1}f(L_*)E=f(L_*)+2E^{-1}L_*f'(L_*)\). Conjugate this by \(f'(L_*)\) and cancel the adjacent inverses. The inverse series in C has disappeared and (6) is coefficientwise nonnegative. Each step can first be carried out with b bounded above by q, since the operators never raise b.

### 2.3. Positive propagation and removal of auxiliary data

Let \(G_j=M^j g\). In grade one,
\[
     (G_j)_1=\sum_{i=0}^{j-1}B_1^{j-1-i}R^i\eta,\qquad j\ge1.
\]
In grades \(a\ge2\), the relation
\[
 G_j=A G_{j-1}+L G_{j-1}
                 +2L\sum_p h_p G_{j-1+p},\quad j\ge1,
\]
proves nonnegativity in the independent \(\eta\)'s by induction first on h-order and then on j. The initial \(G_0\) vanishes in positive grades. It follows that \((Wg)_{a,b}\) is nonnegative there. Restore the specified low \(g_m\) at \(m=0,1,2\) by solving (5) for those three auxiliary \(\eta_m\) with the other \(\eta_m\) fixed. Their right-hand correction has strictly positive h-order and nonnegative coefficients in all the \(\eta\)'s. Iteration therefore preserves the sign, with a unit contribution to \(\eta_q\) from the indicated input even for \(q=2\).

For strictness choose one of the r occurrences as the outer term of \(2h(M)g\), leaving \(G_j\) with \(j=p\ge2\). If the requested a is one, the term \(B_1^{j-1}\eta\) realizes every remaining monomial by positivity of \(f(t)^{j-1}\) at power \(j-1+\sum_{\rm remaining} p_i\). This last fact follows directly from \(f=t(1+2h(f))\) by nesting the desired occurrences in order. If \(a\ge2\), use the last summand of the recursion once for each remaining occurrence, lowering b a total of \(r-1\) times. The remaining power at order zero is \((A+L)^{P-r+1}\) on the unit negative input. It realizes a raises and \(k-r+1\) further lowerings. Every required lowering has positive coefficient by (3). No other k is possible by spin and the degree bound. Repeated labels introduce only positive combinatorial factors.

Finally, for the transfer (1) with one opposite label, each nontrivial insertion must contain this label, since a pure holomorphic background produces no material row. A positive-spin insertion uses up the only negative label and the remaining holomorphic outer expression cannot contribute to a mixed output. A negative-spin insertion reduces to the same single-opposite problem. Induction therefore proves (2) for these coefficients. The value at infinity is strictly positive by the preceding proof.

## 3. Limits

The argument does not control two or more occurrences on each side. That case has no preferred holomorphic background for the first derivative. The rational-parameter experiment tests the zero-material response and the Newton expansion, with independent mixed, low-mode and phase controls. A failure at an individual output rejects that sign mechanism there. Even a fully positive response array would require a separate phase or coercivity argument.
