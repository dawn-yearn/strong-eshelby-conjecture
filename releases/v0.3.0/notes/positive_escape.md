> **Release v0.3.0 note.** Candidate proof note: quantitative exterior clearance for positive loading.
>
> Provenance: see [SOURCES.md](../SOURCES.md). Companion notes retain the original notation: where a note writes `J` for the volume second moment matrix, the v0.3.0 summary writes `M`.

# Quantitative paths and clearance for positive loading

30 December 2026. Principal research. Use the two full laws on
the original bounded connected Lipschitz class, \(c>0\),
and the linear gap theorem. Combine the
[exterior path argument for nonpositive loads](exterior_escape.md)
with a different clamped function, and then use connectedness
at the logarithmic capacity threshold in three dimensions.

Write \(E=\mathbb R^3\setminus\overline\Omega\),
\(\delta={\rm dist}(\cdot,\overline\Omega)\),
\(\rho=\min(c,1),\ L=1+|\log\rho|\). All constants below
are numerical. The following hold at arbitrary tilt.

* For every \(x\in\overline E\) there is a 1-Lipschitz path
  from \(x\) to infinity with
  \(\delta(X(t))\ge k\sqrt{\rho}\,L^{-3/2}(\delta(x)+t)\).
* For \(x\in E\), one can reach clearance \(2\delta(x)\)
  along a path of length at most \(C L^{3/2}\delta(x)\)
  with clearance at least \(k\sqrt{\rho}\delta(x)\) throughout.
  This path need not be the first one.
* In particular any \(B(x,r)\), \(x\in\overline E\),
  contains a ball of radius \(k L^{-3/2}r\) in \(E\).
  The distances needed to leave a narrow region in the
  exterior have at most a logarithmic power loss as \(c\to0^+\).
  No uniform path aperture at that limit is claimed.

## 1. A positive lower bound on a Laplacian

Use \(V,P,g,\Phi\) as in the linear estimate and set
\[
        f=-\Phi+\frac{V^2}{4c},\qquad d=(P+c)/5 .
\]
In \(E\), \(d\) is positive harmonic and
\[
          \Delta f=c-P+\frac{|g|^2}{2c}\ge d ,
\]
since \(|g|^2\ge P^2\) and \(5s^2-12s+8>0\) for real \(s=P/c\).

We have the asymmetric estimate
\[
         -C\delta^2d\le f\le C\rho^{-1}\delta^2d .              \tag{1}
\]
Indeed \(|V|\le(2+\sqrt3)\delta\sqrt P\) by the argument
in Section 2 of the linked path proof, which is independent
of \(c\). By [the value bound](linear_gap.md)
\(|\Phi-V^2/2|\le C\delta^2(q+c)\), where
\(q=P-|g|^2\). Thus \(|\Phi|\le C\delta^2(P+c)\).
Together these imply (1).

Section 4 of the path proof uses only \(\Delta f\ge d\) and
the **lower** bound in (1) when applied on a component with
\(f\le0\). Indeed its comparison of \(-f\) with the quadratic
barrier, and then with the Green function, uses the Laplacian
inequality in this direction throughout. Thus Section 5 gives
an initial path from any \(x\) of clearance \(r>0\) to a
point \(y\) with \(f(y)>0\), of length at most \(C r\)
and with clearance at least \(k_0 r\), uniformly in \(c\).
The spherical means on \(B(y,s)\subset E\) satisfy
\[
        \fint_{\partial B(y,s)} f\ge f(y)+d(y)s^2/6
\]
by comparison with the radial mean equation. Section 3
therefore applies with step \(\sigma\sqrt{f/d}\) at each
positive vertex and \(\sigma=k_1\sqrt\rho\), by the upper
bound of (1). The factor \(1-(1+\sigma^2/6)^{-1/2}\) is
at least \(k_2\rho\). Concatenate as in Section 5 and take
limits at boundary starts. This proves the preliminary John
bound with factor \(k\rho\). The stronger bound follows below.

## 2. A logarithmic Poincaré estimate

Rescale so the initial clearance is one. If
\({\rm diam}(\Omega)<1\), the second assertion follows by
moving away from a nearest point along the outward ray.
Indeed, all material lies within that diameter of the nearest
point and outside the unit starting ball, hence behind the
starting plane orthogonal to the ray. Below suppose
\({\rm diam}(\Omega)\ge1\).

For \(0<\epsilon<1/8\) and a compactly supported Lipschitz
function \(v\) vanishing on \(\{\delta\le\epsilon\}\) and on
\(\{\delta\ge2\}\), we have
\[
       \int v^2\le C(1+|\log\epsilon|)\int|\nabla v|^2.          \tag{2}
\]
For each unit grid cube on which \(v\) is nonzero choose a
material point \(Y\) within distance three of the cube.
There is a continuous path in the material from \(Y\)
to distance \(1/4\) from it. Push uniform probability
on \([0,1/4]\) along this path to the first point at each
radius. This is measurable by monotonicity of the first
hitting times. The resulting probability gives mass at most
\(8s\) to each ball of radius \(s\), by radial projection.

Smooth it with a probability mollifier at scale \(\epsilon/2\),
obtaining \(\mu\) where \(v\) vanishes. Its ball masses
are at most \(C\min(s,s^3/\epsilon^2,1)\). Thus
\(\iint |X-Z|^{-1}d\mu(X)d\mu(Z)\le C(1+|\log\epsilon|)\)
by integration over radii. If \(Q\) is the enlarged concentric
cube of side 16, let \(\psi\) cut off inside \(Q\), equal to
one near the support of \(\mu\), with bounded gradient.
For the average \(\bar v_Q\),

\[
  |\bar v_Q|^2
    =\left|\int\psi(v-\bar v_Q)d\mu\right|^2
    \le C(1+|\log\epsilon|)
                         \int_Q|\nabla v|^2 .
\]
Use the Dirichlet integral of the Newton potential of \(\mu\),
integration by parts, Cauchy and ordinary Poincaré on \(Q\).
Apply ordinary Poincaré again and sum using bounded overlap.
This proves (2).

## 3. Growth of a truncated positive part

Take
\[
     j=\frac{\rho f}{1+c},\qquad
     j\le C_1\delta^2,\qquad
     \Delta j\ge \frac{\rho c}{5(1+c)}\ge \rho^2/10.
\]
Stop immediately if the initial path reaches clearance two.
Otherwise its terminal point \(y\) has \(k_0\le\delta(y)<2\)
and \(j(y)>0\). Fix \(s_0<k_0/4\) positive. The ball mean
of \(f\) on \(B(y,s_0)\) is at least \(s_0^2 d(y)/10\)
by the lower Laplacian bound and harmonicity of \(d\).
Use the harmonic threshold proposed in the
[independent audit](exterior_escape_audit.md).
With \(a_0=s_0^2/20\), set
\[
       v=\frac{\rho}{1+c}(f-a_0d)_+,\qquad \epsilon=k_3\sqrt\rho
\]
with \(k_3\) sufficiently small that
\(2\epsilon<s_0\) and \(4 C\epsilon^2<a_0\rho\) in (1).
Thus \(v\) is subharmonic, vanishes for \(\delta\le2\epsilon\),
and its ball mean is at least \(a_0\rho d(y)/(1+c)\ge
a_0\rho^2/10\). Hence
\[
                   \int_{B(y,s_0)} v^2\ge k_4\rho^4 .
\]

Let \(s(X)\) be the intrinsic distance in \(\{\delta>\epsilon\}\)
from \(y\), infinite outside its component. Suppose every point
at distance \(s(X)<T\) has clearance less than two.
For \(s_0\le t<t+l<T\), take the cutoff \(\eta\) which is one
up to distance \(t\) and decreases linearly to zero over length
\(l\). Its gradient has norm at most \(1/l\) locally in the
component. Multiplying by \(v\) and extending by zero gives a
compactly supported Lipschitz function, since \(v\) vanishes in
a collar of the distance level \(\delta=\epsilon\).
By subharmonicity tested with \(\eta^2v\),
\(\int|\nabla(\eta v)|^2\le\int v^2|\nabla\eta|^2\).
Hence (2) gives
\[
 M(t):=\int_{\{s<t\}}v^2
          \le C L l^{-2} M(t+l).
\]
Take \(l=C_2\sqrt L\) for the last factor to be at most \(1/2\).
By contrast \(M(t)\le C_3 t^3\), since these points are within
Euclidean distance \(t\) of \(y\) and \(v\le4C_1\).
Growth by a factor two per step from \(k_4\rho^4\) forces
\(T\le C_4 L^{3/2}\). Indeed already \(C_5 L\) steps violate
the upper bound for a sufficiently large numerical \(C_5\).
The definition of intrinsic distance gives the path asserted
in the second claim after concatenation with the initial path.
Repeating from the first double-clearance point at each scale
proves the stronger first claim, since at distance scale \(r\)
the total path length so far is at most \(2C_6 L^{3/2} r\).
Boundary starts follow by a locally uniform limit.

For the final claim, start in the open exterior. Double successively
until clearance is at least \(r/(4C_6 L^{3/2})\); the sum of
the lengths is at most \(r/2\) by the geometric series for
sufficiently large \(C_6\). For boundary starts use interior
approximants and a smaller constant.
