# Two affine fields in the planar line-Hilbert test

> Selected AI-assisted working note. Not an independently verified proof. Unreleased dependencies are explicitly marked; the selection is not a complete proof archive. Original source SHA-256: `8318DB4BD77AA6AC85174F7DD18513447A1C448D35617AC3BB6B5D516A4818FF` (before public link formatting).

28 December 2026. Candidate theorem and obstruction. This concerns a
limiting screen system, except for the stated sequential consequence.

## Statement

Let `0≤h∈H^(1/2)(R²)` be compactly supported, nonzero and centered. Write
`Λ=|D|`, `P=Λ⁻¹h`, and let `P_s` be obtained by multiplying the Fourier
transform of P by `1−s+s ξ₁²/|ξ|²`, with `0<s<1`. Suppose on `{h>0}`
almost everywhere **both** `−∇P_s` and `−∂₁P` agree with single affine
fields (the second is scalar). No conditions on connectedness, the boundary,
or a common constant of the undifferentiated potentials are needed. Set
`Π=∫h xxᵀ`, `D=Π⁻¹`, `m=∫h³/3`. Then

$$
       h(x)^2=(C_*-m x^T D x)_+\quad\text{a.e.}                  \tag{1}
$$

for some positive constant in either of the following ranges:

1. `s ≤ 16/25` for arbitrary Π;
2. `s ≤ S=(10−√10)/9` if Π is diagonal in this frame.

For s=0 only the vector law is needed. The second threshold is sharp for
**uniformity over positive diagonal Π in the specified pointwise sign
test**, even permitting the trace to depend on Π. This sharpness gives
no nonelliptic solution beyond S.

## 1. Measurable support and directional estimates

Write Ω₊ for `{h>0}`. If `G,φ∈H^(1/2)` and `Gφ=0` a.e., then
`⟨∂ᵢG,φ⟩=0`: in the forward difference pairing the absolute translated
product is bounded by the product of the two increments. Each has L²
norm `o(√t)` by Fourier dominated convergence. The difference quotients
converge in `H^(−1/2)`. Localize each affine residual by a smooth cutoff
equal to one near the compact support. Thus all derivatives of the two
affine laws hold when tested against `H^(1/2)` functions supported a.e.
on Ω₊. In particular, since `−ΔP_s=(1−s)Λh−s∂₁₁P`, we have
`⟨Λh,φ⟩=a₀∫φ` for such tests, with `a₀>0` by testing h itself.

Here h is automatically bounded; only the easy scalar part of
screen convexity *(unreleased working reference: `research/20261227_principal/screen_convexity.md`)* is needed.
For nonnegative smooth compact ψ, split ψ into `ψ min(h/ε,1)` and
`ψ rε(h)` with `rε(t)=(1−t/ε)₊` on nonnegative t. For the latter test
the Dirichlet form of Λ integrates
`(h(x)−h(y))(ψ(x)rε(h(x))−ψ(y)rε(h(y)))` against a positive multiple of
`|x−y|⁻³`. Its pointwise limit is nonpositive, and the positive part is
bounded by `|h(x)−h(y)||ψ(x)−ψ(y)|`, integrable with that weight. Reverse
Fatou gives `Λh≤a₀` distributionally. Integrate the Poisson semigroup
derivative to get `h≤exp(−Λ)h+a₀` a.e. (positive Poisson kernels preserve
the order, by cutoff approximation in `H^(1/2)` and L¹). This gives an
L∞ bound and `h³∈H^(1/2)`. We may use h³ as a derivative test.

Use probability angular measure on the circle, `θ=(x,y)` in angular
formulas only, `Jθ=θ′=(−y,x)`, and `q=θᵀDθ`. For `Vθ=Hθ h` with line
kernel `1/(πt)`, `Λθ=∂θ Hθ` (spatial directional derivative) put
`β=∫h (θ·X)Vθ`, X the planar spatial variable. The estimates are

$$
  \int h X V_\theta=\beta\theta,\quad
  0<q\beta^2\le m,\qquad
  \frac1{3m}\langle h^3,\Lambda_\theta h\rangle\ge m/\beta.        \tag{2}
$$

These are LINE_HILBERT, §1 *(unreleased working reference: `research/20261227_disproof/LINE_HILBERT.md`)*.
To recall the proof, antisymmetrization yields the vector identity and
β is the squared line-mass integral divided by 2π. The Tricomi identity
`2Hθ(hVθ)=Vθ²−h²` gives `∫hVθ²=m`, hence the fit bound. For smooth h the
operator `Lf=Λθ(hf)−fΛθ h` is symmetric positive in `L²(h)` by its line
difference form. It sends `θ·X` to Vθ and Vθ to `−h∂θ h` by Tricomi.
The two diagonal energy entries are β and `⟨h³,Λθh⟩/3`, the off-diagonal
entry is m. Cauchy gives (2); positive mollification gives the general
case by strong `H^(1/2)` convergence and bounded, weakly converging cubes
in that space. This step uses no regularity of Ω₊.

## 2. Joint trace

For any constant matrix L and vector w take the vector field
`Y=Lᵀ(−∇P_s)+w(−∂₁P)`. It is affine on Ω₊. Put `z=x²` and

$$
  g=(x(1+2s-3sz),y(1-3sz)),\quad G=L^Tg+xw,\quad
  a=G\cdot\theta-(G\cdot\theta')',\qquad b=G^T D\theta/q.
$$

Then `Y=(π/2)∫G Vθ dω` and `div Y=(π/2)∫ a Λθ h dω`. For the first
identity differentiate the spatial kernel `(1−s x²)/(2π|X|)` of P_s
in polar coordinates, x the directional cosine of X. Equivalently for
unit frequency n the symbol is `−i(π/2)∫G sign(n·θ)dω`, using
`g=kθ−k′θ′`, `k=1−sz`, and integration by parts. For the second use
`sign(n·θ) n·θ′=∂angle |n·θ|` and integrate by parts. All are bounded
order-zero or order-one identities. Their angular integrals can be
tested in the stated Sobolev spaces. Equivalently `a=j+j″` with
`j=(1−sz)θ′ᵀ L θ′+(θ′·e₁)(θ′·w)`.

Fit Y against h times the coordinates, then fit its divergence against
`h³/(3m)`. Equating traces and using `u=√q`, `Dθ/u=uθ+u′θ′` gives

$$
   0=\int\left[\frac{a}{3m}\langle h^3,\Lambda_\theta h\rangle
                        -b q\beta\right]d\omega,\qquad
   (a-b)u=-(uG\cdot\theta')'.
$$

Thus if `a≥0`, setting `f=β√(q/m)` and subtracting the zero mean above,

$$
  0\ge\int\sqrt{m q}\left[(a+b)(1-f)+a(1-f)^2/f\right]d\omega.  \tag{3}
$$

Our sign test is `a≥0`, `a≢0`, `a+b≥0`. The nonzero trigonometric
polynomial a is positive a.e., so `f=1` a.e. by (2)–(3).

## 3. Exact certificates

For `s>0` use real A,p and a skew correction γ:

$$
   L=\operatorname{diag}(1-p/s,1)+\gamma J,
   \qquad w=(1-2s+(1+2s)p/s-A)e_1.
$$

Direct differentiation gives

$$
 a=A+3(1-s-A-3p)z+15pz^2,\quad B=a+1-3sz,\quad C=1-A+3pz,
$$
$$
 G=(x(1-3sz+C),y(1-3sz))-\gamma Jg .                            \tag{4}
$$

**Arbitrary D.** Take `A=p=0`, so `a=3(1−s)z`, `B=1+3(1−2s)z`.
Write D as a positive multiple of I plus a nonnegative multiple of
`vvᵀ`, `v=(v₁,v₂)` unit. Choose `γ=v₁v₂/(1−s v₂²)`.
The numerator `q(a+b)` depends linearly on D. For I it is
`B+z−2sγxy≥1−s/(2√(1−s))>0` for `s≤16/25`, using
`B+z≥1` and `|γ|≤1/(2√(1−s))` by AM-GM. For the rank-one term it is

$$
  \frac{(v\cdot\theta)^2}{1-s v_2^2}
  [(B+1)v_1^2+(1-s)B v_2^2-3sxy v_1v_2].
$$

The determinant times four is `4(1−s)B(B+1)−9s²z(1−z)`. B stays
positive on `[0,1]` and this expression is decreasing in s. At s=16/25
the quadratic has positive leading coefficient and discriminant
`−257904/390625`. For s=0 take `L=I,w=0` and obtain `a=b=1`.

**Diagonal D.** Take γ=0 and set

$$
 U=1/3-\sqrt{10}/15,\quad V=1/3+2\sqrt{10}/15,\quad
 p=(\sqrt{10}-1)/18,\quad A=\sqrt{10}/6-1/2.
$$

At `s=S`, `a=15p(z−U)²`, `B=15p(z−V)²`. For smaller s both
are no smaller. Also `C>0` and `q(a+b)=D₁₁ z(B+C)+D₂₂(1−z)B`.
This proves the two sign certificates. Algebra was checked in
[check_screen.py](src/check_screen.py) with [exact output](results/screen.txt).

## 4. Sharpness over all diagonal D within (3)

Fix s in `(S,1)`. For diagonal D average any sign certificate over the
reflection fixing the first axis. All conditions are linear in the
coefficients and the nonzero nonnegative a stays nonzero. Now L is
diagonal and w parallel to e₁. The angular formula for div Y at unit
frequency `e₂` gives `(π/2)∫a |y|dω=(1−s)L₂₂>0`. Normalize L₂₂ to
one. The parameters A,p in (4) now span all choices. They are uniformly
bounded at fixed s since `∫a |y|dω` is fixed, a is nonnegative, and
the weighted L¹ norm controls all coefficients on the finite-dimensional
polynomial space. If a certificate existed for every `D=diag(ε,1)`,
let ε decrease to zero and pass to a convergent subsequence. At `z=V<1`
the limiting inequality gives `B(V)≥0`, while `a(U)≥0`. But identically
for every A,p,

$$
                2a(U)+B(V)=3(2U+2V)(S-s)<0.
$$

Thus for sufficiently small ε **even a D-dependent choice fails**. The
restriction is on the proof method; realizing such a D by an actual
nonelliptic solution has not been shown.

## 5. Equality and three-dimensional use

The equality argument in PLATE_COMPACTNESS, §4 *(unreleased working reference: `research/20261227_disproof/PLATE_COMPACTNESS.md`)*
is short. Equality of the weighted projection implies `Vθ=β θᵀD X` a.e.
on Ω₊ for almost every θ. On almost every such line this fit is `at+b₀`
with `a=βq>0`. Tricomi and `H(tf)=tHf−∫f/π` give
`h²=(2a/π)∫line h−(at+b₀)²` where positive. Where h vanishes the
quadratic for the real Hilbert transform forces this right side to be
nonpositive. Thus every nonempty good line is filled with a semicircle,
and `h²+m XᵀDX` is constant there since `qβ²=m`. Polar coordinates on
pairs of occupied points give one constant a.e.; applying the same pair
argument to any omitted positive-area part of the ellipse proves (1).

In ONE_AXIS_SCREEN *(unreleased working reference: `research/20261227_disproof/ONE_AXIS_SCREEN.md`)* align the
first planar coordinate with ℓ when nonzero. Since `δ²+|ℓ|²=1`, the
parameter here is `s=|ℓ|²/(1−2k_*)`. The first derivative law follows
from its first screen equation, and the vector law from its second after
rescaling by the positive constant. The case ℓ=0 uses s=0. This proves
the ellipsoidal limit for all inclinations if `k_*≤−9/32`, and in the
diagonal case for `k_*≤(1−1/S)/2`. The screen theorem supplies strong L¹
convergence to a centered stack of constant density, and all moments.
Formula (1) makes this stack an ellipsoid. After dividing the planar
coordinates by `diag(b_*,1)`, its covariance is `I/5`; hence it is the
unit ball. The masses fix the density and give `λ→1` for the physical
volume divided by matched volume. Changing the converging planar scale
to its sequence value preserves L¹ convergence by continuity of linear
changes on L¹. Together with the **separate** rod conclusions indexed
in [the parent state](../../RESEARCH_PROGRESS.md), this gives a candidate normalized
ball limit for every degenerating inertia sequence in `−1≤c≤−9/32`.
This last synthesis depends on the parent compactness and rod proofs.
No finite-thickness isolation follows from this limit alone.
