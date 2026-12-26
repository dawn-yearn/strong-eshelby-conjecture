module

public import Mathlib

public section

/-! # Algebra of the exterior jet equations

These are finite-jet identities in §§5–7 of AXISYMMETRIC_RIGIDITY.md.
They are NOT the analytical regularity, sign-continuation or rigidity theorem.
All input jet relations are explicit hypotheses, not additional axioms.
The statements use denominator-cleared forms to avoid implicit division by zero.
-/

namespace EshelbyFormal.Jets

/-- Eq. (5.2): X * Dg + 2Y = 0.
Here k = W_tt, kp = -W_Xt; hx and ht are the X and t derivatives
of 2X W_XX + 2W_X + 2t W_tt + W_t = 1. -/
theorem g_X (X t k p w11 w20 w30 w21 w12 w03 dp : ℝ)
    (h11 : w11 = -k * p)
    (hx : 2 * X * w30 + 4 * w20 + 2 * t * w12 + w11 = 0)
    (ht : 2 * X * w21 + 2 * w11 + 2 * t * w03 + 3 * k = 0) :
    let dk := w12 + p * w03
    let dg := 2 * dk * (t + X * p^2) + 2 * k * (p + p^2 + 2 * X * p * dp)
    let Y := 2 * X * (w20 - k * p^2) +
      X^2 * (w30 + p * w21 - dk * p^2 - 2 * k * p * dp)
    X * dg + 2 * Y = 0 := by
  dsimp only
  rw [h11] at hx ht
  linear_combination X * hx + X * p * ht

/-- Eq. (5.2): k X Q = Z_t, differentiating kp = -W_Xt. -/
theorem Q (X k p px pt kx kt w21 : ℝ)
    (hpx : k * px + kx * p + w21 = 0)
    (hpt : k * pt + kt * p + kx = 0) :
    let q := -X * (px + p * pt)
    let zt := X^2 * (w21 - kt * p^2 - 2 * k * p * pt)
    k * X * q = zt := by
  dsimp only
  linear_combination -X^2 * hpx + X^2 * p * hpt

/-- Eq. (5.5): relation for the horizontal drift e = X p_t.
The relation Dk = -k p_t follows from differentiating kp = -W_Xt. -/
theorem e_relation (X t k p pt dk dp Y : ℝ)
    (hdk : dk = -k * pt)
    (hY : X * (2 * dk * (t + X * p^2) +
      2 * k * (p + p^2 + 2 * X * p * dp)) + 2 * Y = 0) :
    let g := 2 * k * (t + X * p^2)
    let q := -X * dp
    let e := X * pt
    e * g = 2 * X * p * k * (1 + p - 2 * q) + 2 * Y := by
  dsimp only
  rw [hdk] at hY
  linear_combination -hY

/-- Eq. (5.5): the second expression for B, in cleared-denominator form. -/
theorem B (X t k p q e Y : ℝ)
    (he : e * (2 * k * (t + X * p^2)) =
      2 * X * p * k * (1 + p - 2 * q) + 2 * Y) :
    let g := 2 * k * (t + X * p^2)
    let b := 1 - 6 * p + 12 * q + 6 * p * e
    g * (b - 7) + 12 * t * (1 + p - 2 * q) * k - 12 * p * Y = 0 := by
  dsimp only
  linear_combination 6 * p * he

/-- Eq. (5.7) follows from the physical equation for Z after
the substitution Z = Z0 - X^2 F. Each displayed derivative is expanded
by the product rule; the constant Z0 drops out. -/
theorem F_conjugation (X t pt b F FX FXX Ft Ftt : ℝ) :
    let e := X * pt
    let ZX := -2 * X * F - X^2 * FX
    let ZXX := -2 * F - 4 * X * FX - X^2 * FXX
    let Zt := -X^2 * Ft
    let Ztt := -X^2 * Ftt
    2 * X * ZXX + 2 * t * Ztt + (-2 + 4 * e) * ZX + b * Zt =
    -X^2 * (2 * X * FXX + 2 * t * Ftt + (6 + 4 * e) * FX + b * Ft + 8 * pt * F) := by
  dsimp only
  ring

/-- Eq. (5.8): the value of F at the origin, in cleared-denominator form.
Here k = -N_tt, the two linear relations are the differentiated
harmonic equation at X = t = 0. -/
theorem F_origin (k nxx nxt ntt : ℝ)
    (hk : ntt = -k)
    (hx : 4 * nxx + nxt = 0)
    (ht : 2 * nxt + 3 * ntt = 0) :
    8 * k * nxx + 8 * nxt^2 = 15 * k^2 := by
  have h1 : nxt = 3 * k / 2 := by linarith
  have h2 : nxx = -3 * k / 8 := by linarith
  rw [h1, h2]
  ring

/-- The quotient transformation in §7: coefficient of t in N5. -/
theorem N5_coefficient (a c kappa0 t f q : ℝ) :
    f + a * t - 2 * (q + c * f + (kappa0 + c * a) * t / 3) =
    f - 2 * (q + c * f) + (a - 2 * (kappa0 + c * a) / 3) * t := by
  ring

#print axioms g_X
#print axioms Q
#print axioms e_relation
#print axioms B
#print axioms F_conjugation
#print axioms F_origin
#print axioms N5_coefficient

end EshelbyFormal.Jets
