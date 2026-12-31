# Saturated sequences: the necessary resonance and strip profiles

*Release v0.3.0, 31 December 2026. A conditional summary of a long chain of
working notes that are not all included in this draft; statuses differ
between its steps.*

## 1. Setting and quantifiers

Work with the original bounded connected Lipschitz class and both laws (L1),
(L2). Let \(A\) be the gradient of the affine field \(N_e=A\cdot x+b\)
(first law), \(n=A/|A|\), \(q=e\cdot n\), and put
\(s=1-|A|/q\). Take a sequence of nonellipsoidal bodies with
\(A_j\ne0\), \(q_j\to q_*>0\), \(s_j\to0\) and \(c_j\to c_*\ne0\) finite.
The notes of this project call this regime the *first-response* or
*saturated* regime. Review status labels below are those recorded by the
project; the assembly note is an author self-audit, not independent review.

## 2. The claims

1. **Necessary resonance.** For a sequence as in §1 with \(q_*>0\),
   \(c_*\ne0\) finite and \(s\to0\), the reviewed chain through the cylinder
   argument requires
   $$
   q_*^2=2c_* .
   $$
   (The claim rests on a long sequence of finite-exclusion and linear/rod
   estimates with separate independent checks recorded in the internal
   review notes; it is conditional on those steps.)
2. **Strip profiles when \(0<q_*<1\).** After passing to a left eigenvector
   frame and units \(\sup|z|=s\), every horizontal translate has a locally
   uniform limiting profile after a further subsequence; at least one
   translate retains a nonzero profile, and each such profile has the form
   $$
   g(p)=\sqrt{\bigl(R^2-(v\cdot p-b)^2\bigr)_+},\qquad
   v\perp\eta,\quad |v|=1,
   $$
   where \(\eta\ne0\) is the horizontal component of the limiting loading
   axis. Moreover \(A_p/s\to0\), \(L_{pp}/s\to0\) and
   \(Z_0/s^2\to -t^2/2\) in the same frame. The constants \(R>0\), \(b\) may
   depend on the translate. No uniform transverse confinement of the body
   is asserted.
3. **Critical rod.** The critical-rod argument would further require the
   planar load to be parallel to the strip axis; this is a condition for
   that specific closure, not a conclusion about all bodies.
4. **Endpoint.** The case \(q_*=1,\ c_*=\frac12\) is treated separately and
   is not resolved by items 1–3.

## 3. Limits

* Nothing is claimed about the endpoint \(q_*=1,\ c_*=\frac12\), about
  vanishing response, or about general non-saturating shapes. No compactness
  of normalized solutions and no counterexample is obtained.
* The strips are *not* excluded as limits by items 1–2; excluding them is
  exactly what the plate and rod arguments attempt under their stated extra
  hypotheses.
* The detailed notes (`CLAIMS.md` and the critical-plate and critical-rod
  reviews of the internal working archive) are not reproduced in this
  draft. Read this page only as a pointer to that conditional chain.
