module
public import Mathlib

public section

namespace EshelbyFormal.Geometry

/-- The logarithmic coefficient in §3 vanishes when the interior radial
projection approaches the axis and the potential remains bounded. -/
theorem log_coeff_zero (b d C M : ℝ) (hM : 0 ≤ M)
    (hsmall : ∀ ε > 0, ∃ r : ℝ, 0 < r ∧ r < ε ∧
      |b*r^2/2 + d*Real.log r + C| ≤ M) : d = 0 := by
  by_contra hd
  have hp : 0 < |d| := abs_pos.mpr hd
  let A := (M + |b| + |C| + 1)/|d|
  have hA : 0 < A := by
    unfold A
    positivity
  have hexp : 0 < Real.exp (-A) := Real.exp_pos _
  obtain ⟨r, hr, hre, hbound⟩ := hsmall (min 1 (Real.exp (-A)))
    (lt_min (by norm_num) hexp)
  have hr1 : r < 1 := hre.trans_le (min_le_left _ _)
  have hr2 : r^2 ≤ 1 := by nlinarith
  have hlog := Real.log_lt_log hr (hre.trans_le (min_le_right _ _))
  rw [Real.log_exp] at hlog
  have hlogneg : Real.log r < 0 := hlog.trans (neg_neg_of_pos hA)
  have hloglarge : (M + |b| + |C| + 1)/|d| < -Real.log r := by
    change A < -Real.log r
    linarith
  have hlarge := (div_lt_iff₀ hp).mp hloglarge
  have hmul : |b*r^2/2| ≤ |b| := by
    rw [abs_div, abs_mul, abs_of_nonneg (sq_nonneg r), abs_of_nonneg (by norm_num : (0:ℝ) ≤ 2)]
    have hle := mul_le_mul_of_nonneg_left hr2 (abs_nonneg b)
    rw [mul_one] at hle
    linarith [abs_nonneg b]
  have hupper : |d*Real.log r| ≤ M + |b| + |C| := by
    calc
      |d*Real.log r| = |(b*r^2/2 + d*Real.log r + C) - (b*r^2/2+C)| := by
        congr 1
        ring
      _ ≤ |b*r^2/2 + d*Real.log r + C| + |b*r^2/2+C| := abs_sub _ _
      _ ≤ M + (|b*r^2/2|+|C|) := add_le_add hbound (abs_add_le _ _)
      _ ≤ M + |b| + |C| := by linarith
  rw [abs_mul, abs_of_neg hlogneg] at hupper
  linarith

/-- In §4, where J≤0 the 2x2 meridional Hessian is positive definite:
its determinant is strictly positive by the two vertical derivative bounds. -/
theorem meridional_det_pos (Y J B : ℝ) (hY : 0 < Y) (hJ : J ≤ 0)
    (hB : B^2 < Y*(1-Y)) :
    0 < (1-Y-J)*Y-B^2 := by
  nlinarith [mul_nonneg hY.le (neg_nonneg.mpr hJ)]

/-- Where the meridional directional second derivative has a negative
minimum, the calculated radial correction in §4 is strictly negative.
The condition on the radial component is essential. -/
theorem radial_correction_neg (er r WEE J : ℝ)
    (her : er ≠ 0) (hr : 0 < r) (hW : WEE < 0) (hJ : 0 < J) :
    2*er^2/r^2*(WEE-J) < 0 := by
  have hp : 0 < 2*er^2/r^2 := by positivity
  exact mul_neg_of_pos_of_neg hp (sub_neg.mpr (hW.trans hJ))

#print axioms log_coeff_zero
#print axioms meridional_det_pos
#print axioms radial_correction_neg

end EshelbyFormal.Geometry
