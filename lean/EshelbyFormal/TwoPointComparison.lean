module
public import Mathlib

public section
open Set
open scoped Topology

namespace EshelbyFormal.TwoPoint

/-- The trace contradiction in §8 at a regular two-point constrained maximum.
n1,n2 are squared gradient lengths and k1,k2 the positive vertical
derivatives.  The Hessian inequalities for paired normalized frame vectors
have already been obtained from the constrained maximum. -/
theorem regular_trace_contradiction
    (lam k1 k2 g1 g2 n1 n2 : ℝ)
    (hlam : 0 < lam) (hk1 : 0 < k1) (hk2 : 0 < k2)
    (hg1 : 0 < g1) (horder : g1 < g2)
    (hn1 : n1 = k1*g1) (hn2 : n2 = k2*g2)
    (a1 a2 : Fin 7 → ℝ)
    (htrace1 : ∑ i, a1 i = -2*lam*k1)
    (htrace2 : ∑ i, a2 i = -2*lam*k2)
    (hessian : ∀ i, a2 i/n2 ≤ a1 i/n1) : False := by
  have hg2 : 0 < g2 := hg1.trans horder
  have hp1 : 0 < n1 := by rw [hn1]; exact mul_pos hk1 hg1
  have hp2 : 0 < n2 := by rw [hn2]; exact mul_pos hk2 hg2
  have hsum : ∑ i : Fin 7, a2 i/n2 ≤ ∑ i : Fin 7, a1 i/n1 :=
    Finset.sum_le_sum (fun i _ => hessian i)
  simp only [← Finset.sum_div, htrace1, htrace2] at hsum
  have hprod := (div_le_div_iff₀ hp2 hp1).mp hsum
  rw [hn1, hn2] at hprod
  have hgap : 0 < g2-g1 := sub_pos.mpr horder
  have hpositive : 0 < 2*lam*k1*k2*(g2-g1) := by positivity
  nlinarith only [hprod, hpositive]

/-- The critical-point variant: the first point's gradient vanishes,
so pairs with a zero second frame component are tangent. -/
theorem critical_trace_contradiction (lam k : ℝ) (hlam : 0 < lam) (hk : 0 < k)
    (a : Fin 7 → ℝ) (htrace : ∑ i, a i = -2*lam*k)
    (hessian : ∀ i, 0 ≤ a i) : False := by
  have hn : 0 ≤ ∑ i, a i := Finset.sum_nonneg (fun i _ => hessian i)
  rw [htrace] at hn
  nlinarith [mul_pos hlam hk]

/-- At contact all the horizontal-derivative terms of the transformed
equation vanish. The remaining coefficients give v_UUU=4+2g_U.
The condition v_UU=-2 is itself the undifferentiated boundary equation. -/
theorem contact_cubic (gU vUU vUUU : ℝ)
    (h2 : vUU + 2 = 0)
    (h3 : gU*vUU + vUUU + 2*vUU = 0) :
    vUUU = 4 + 2*gU := by
  linear_combination h3 - (gU+2)*h2

/-- One integration of a positive derivative is strictly positive,
including at the right endpoint. -/
theorem positive_after_zero (f g : ℝ → ℝ) (r : ℝ)
    (hf0 : f 0 = 0)
    (hder : ∀ x ∈ Icc 0 r, HasDerivAt f (g x) x)
    (hg : ∀ x ∈ Ioo 0 r, 0 < g x) :
    ∀ x ∈ Ioc 0 r, 0 < f x := by
  have hmono : StrictMonoOn f (Icc 0 r) := by
    apply strictMonoOn_of_deriv_pos (convex_Icc 0 r)
    · intro x hx
      exact (hder x hx).continuousAt.continuousWithinAt
    · intro x hx
      have hx' := interior_subset hx
      rw [(hder x hx').deriv]
      rw [interior_Icc] at hx
      exact hg x hx
  intro x hx
  have h0x : 0 ≤ r := hx.1.le.trans hx.2
  have hh := hmono (show 0 ∈ Icc 0 r from ⟨le_rfl,h0x⟩)
    (show x ∈ Icc 0 r from ⟨hx.1.le,hx.2⟩) hx.1
  rwa [hf0] at hh

/-- Strict positivity of the cubic contact difference, without assuming a
Taylor remainder theorem: three applications of the real mean-value theorem.
This closes the local sign implication once the analytic boundary derivative
identities of §8 and a continuous positive third derivative are established. -/
theorem positive_cubic_difference (f0 f1 f2 f3 : ℝ → ℝ) (δ : ℝ)
    (hδ : 0 < δ) (h0 : f0 0 = 0) (h1 : f1 0 = 0) (h2 : f2 0 = 0)
    (h3 : 0 < f3 0) (hc : ContinuousAt f3 0)
    (hd0 : ∀ x ∈ Icc 0 δ, HasDerivAt f0 (f1 x) x)
    (hd1 : ∀ x ∈ Icc 0 δ, HasDerivAt f1 (f2 x) x)
    (hd2 : ∀ x ∈ Icc 0 δ, HasDerivAt f2 (f3 x) x) :
    ∃ r > 0, r ≤ δ ∧ ∀ x ∈ Ioc 0 r, 0 < f0 x := by
  have hpos : {x : ℝ | 0 < f3 x} ∈ 𝓝 0 := hc (Ioi_mem_nhds h3)
  obtain ⟨ε, hε, hball⟩ := Metric.mem_nhds_iff.mp hpos
  let r := min δ (ε/2)
  have hr : 0 < r := lt_min hδ (by linarith)
  have hrd : r ≤ δ := min_le_left _ _
  have hre : r < ε := lt_of_le_of_lt (min_le_right _ _) (by linarith)
  have hpos3 : ∀ x ∈ Ioo 0 r, 0 < f3 x := by
    intro x hx
    apply hball
    rw [Metric.mem_ball, Real.dist_eq, sub_zero, abs_of_pos hx.1]
    exact hx.2.trans hre
  have hsub : Icc (0 : ℝ) r ⊆ Icc 0 δ := Icc_subset_Icc le_rfl hrd
  have hp2 := positive_after_zero f2 f3 r h2 (fun x hx => hd2 x (hsub hx)) hpos3
  have hp1 := positive_after_zero f1 f2 r h1 (fun x hx => hd1 x (hsub hx))
    (fun x hx => hp2 x ⟨hx.1, hx.2.le⟩)
  exact ⟨r, hr, hrd, positive_after_zero f0 f1 r h0
    (fun x hx => hd0 x (hsub hx)) (fun x hx => hp1 x ⟨hx.1, hx.2.le⟩)⟩

#print axioms regular_trace_contradiction
#print axioms critical_trace_contradiction
#print axioms contact_cubic
#print axioms positive_after_zero
#print axioms positive_cubic_difference

/-- First-order Lagrange multiplier at a regular equality-constrained
extremum (§8), using Mathlib's proven strict Fréchet derivative theorem.
The regularity hypothesis is the nonvanishing of the constraint derivative. -/
theorem regular_multiplier {E : Type*} [NormedAddCommGroup E]
    [NormedSpace ℝ E] [CompleteSpace E] {f φ : E → ℝ} {x₀ : E}
    {f' φ' : StrongDual ℝ E}
    (hx : IsLocalExtrOn φ {x | f x = f x₀} x₀)
    (hf : HasStrictFDerivAt f f' x₀)
    (hφ : HasStrictFDerivAt φ φ' x₀)
    (hreg : f' ≠ 0) : ∃ lam : ℝ, φ' = lam • f' := by
  obtain ⟨a,b,hab,hm⟩ := hx.exists_multipliers_of_hasStrictFDerivAt_1d hf hφ
  have hb : b ≠ 0 := by
    intro hb
    subst b
    simp only [zero_smul, add_zero] at hm
    have ha : a = 0 := (smul_eq_zero.mp hm).resolve_right hreg
    subst a
    exact hab rfl
  refine ⟨-a/b, ?_⟩
  ext x
  have hh := congrArg (fun L : StrongDual ℝ E => L x) hm
  simp only [add_apply, smul_apply,
    smul_eq_mul, zero_apply] at hh ⊢
  field_simp [hb]
  linarith

#print axioms regular_multiplier

end EshelbyFormal.TwoPoint
