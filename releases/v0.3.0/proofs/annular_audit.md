> **Release v0.3.0 note.** Independent internal audit of the torus gap.
>
> Provenance: see [SOURCES.md](../SOURCES.md). Companion notes retain the original notation: where a note writes `J` for the volume second moment matrix, the v0.3.0 summary writes `M`.

# Check of the meridian branch and the gap

30 December 2026. I examined [annular_gap.md](annular_first_law_gap.md),
SHA-256 B23AA57968D15B166DFCE5C0C8A04456CC39F9A61F23A20EE815845CC55F2B26.
I find the asserted sign and the local existence argument sound for
each fixed \(s>0\). Constants may deteriorate at either endpoint of
that range. This test concerns the first law only.

* Keeping \(r,r'\) fixed, let \(I\) denote the zeroth angular
  integral before its surface factor. Direct half-angle substitution
  gives \(\sqrt{rr'} I=2kK\). In the same normalization the first
  cosine integral is \(2(kK-2E/k+2tkK)\) and the inverse cube
  integral is \(-2\sqrt{rr'}\,\partial_{Q^2}I=2kE/Q^2\).
  The surface factor \(r'/(4\pi)\), receiver measure \(2\pi r\)
  and volume \(2\pi\int r\,du\,dz\) give (4) and (8) including
  their factors of two. Using the cited logarithmic series as
  input with complementary modulus \(\sqrt{t/(1+t)}\) gives,
  through linear order, \(kK=L+t(1-L)/4\),
  \(E/k=1+t(L+1/2)/2\), \(kE=1+t(L-3/2)/2\).
* Both signs of a Fourier mode of order \(n\) in a divided
  difference give \(|n|\) terms, at most one per source frequency,
  whose individual absolute frequency sums are at most
  \(|n|+1\). This checks both bounds in the mixed algebra. In
  the fixed logarithm term the actual multiplier is zero at
  \(j+l=0\) and \(-1/(2|j+l|)\) otherwise, sufficient for a
  source derivative in the norm of order \(m-1\). Its coefficient
  only uses undivided differences. The order-\(\epsilon\ell\)
  correction follows from \(\int u'\nu'\,d\sigma'=(A,0)\)
  for every profile. The remaining log coefficient is divisible
  by \(\epsilon^2\) before applying the implicit function theorem.
  The fixed oblique derivative suffices by Hopf at both extrema.
* Radial variation by \(f_n\) transports planar area at rate
  \(s f_n\,d\phi\). The trace factor \(-s(1+\kappa^n)/(2n)\)
  and radial derivative \(n(1-\kappa^n)\) of the indicated
  polynomial, divided by its trace coefficient \(1+\kappa^n\),
  give (6). Uniform convergence of the gradient difference
  quotients on moving boundaries follows from the algebra
  argument. Harmonic polynomial approximation of the limits
  justifies using fixed interior derivatives. The inverse is
  bounded since \(1-\kappa^n\ge 1-|\kappa|^2\) for \(n\ge2\),
  and \(d\) controls the only missing nonconstant mode.
* In units of \(1/(2\pi)\), the factor
  \((3u^2-2uu'-u'^2)/8\) contributes \(-Au/4\) to \(N_u\)
  and zero to \(N_z\). The terms \(3Q^2/16,-Q^2/16\) give
  \(-3Au/8,Az/8\) respectively. Subtraction of the target
  adds \(Au/2\) in those units. The resulting oblique forcing
  \(-s^2\cos(2\phi)/16\) gives
  \(\rho_\tau=-(1+s)^2\cos(2\phi)/32\).
  The infinitesimal ellipse with relative axial variations
  \(d_2,-d_2\) has radial variation \(d_2\cos(2\phi)\),
  giving planar \(a_\tau=-s/16\).
* The signed surface multiplier after the two derivatives is
  \(2\omega_z^4-\omega_z^2\). The explicit log coefficient in
  (8) is \(-1/(16\pi A)\) times
  \(\iint(z-z')^2\nu_z\nu'_z\,d\sigma\,d\sigma'=-2A^2\).
  The planar energy equals \(a+s\,da/ds=a^2\) by averaging
  before the disk scaling. Thus the net correction to \(D\)
  is \(s/8-as/8=s^2/[8(1+s)]\). Reflection cancels the odd
  order, so the physical gap indeed has the opposite sign
  for all sufficiently large \(R\).
