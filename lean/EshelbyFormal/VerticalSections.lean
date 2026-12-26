module
public import Mathlib

public section
open Set
namespace EshelbyFormal.Vertical

/-- The closed zero set of a continuous vertical field with strictly negative
    derivative at every nonzero point has interval sections (§2). This is
    an actual one-dimensional analytic lemma, not merely an algebraic check.
    The problem-specific work establishing the derivative sign is separate. -/
theorem between_zeros (f : ℝ → ℝ) (hf : Continuous f)
    (hd : ∀ x : ℝ, f x ≠ 0 → deriv f x < 0)
    {a b z : ℝ} (ha : f a = 0) (hb : f b = 0)
    (haz : a ≤ z) (hzb : z ≤ b) : f z = 0 := by
  by_contra hn
  rcases lt_or_gt_of_ne hn with hneg | hpos
  · obtain ⟨x, hx, hmin⟩ := isCompact_Icc.exists_isMinOn
        (show (Icc a b).Nonempty from ⟨z, haz, hzb⟩) hf.continuousOn
    have hxf : f x < 0 := lt_of_le_of_lt (hmin (show z ∈ Icc a b from ⟨haz, hzb⟩)) hneg
    have hax : a < x := by
      refine lt_of_le_of_ne hx.1 ?_
      intro he
      rw [← he, ha] at hxf
      exact (lt_irrefl 0) hxf
    have hxb : x < b := by
      refine lt_of_le_of_ne hx.2 ?_
      intro he
      rw [he, hb] at hxf
      exact (lt_irrefl 0) hxf
    have hzero := (hmin.isLocalMin (Icc_mem_nhds hax hxb)).deriv_eq_zero
    exact (ne_of_lt (hd x (ne_of_lt hxf))) hzero
  · obtain ⟨x, hx, hmax⟩ := isCompact_Icc.exists_isMaxOn
        (show (Icc a b).Nonempty from ⟨z, haz, hzb⟩) hf.continuousOn
    have hxf : 0 < f x := lt_of_lt_of_le hpos (hmax (show z ∈ Icc a b from ⟨haz, hzb⟩))
    have hax : a < x := by
      refine lt_of_le_of_ne hx.1 ?_
      intro he
      rw [← he, ha] at hxf
      exact (lt_irrefl 0) hxf
    have hxb : x < b := by
      refine lt_of_le_of_ne hx.2 ?_
      intro he
      rw [he, hb] at hxf
      exact (lt_irrefl 0) hxf
    have hzero := (hmax.isLocalMax (Icc_mem_nhds hax hxb)).deriv_eq_zero
    exact (ne_of_lt (hd x (ne_of_gt hxf))) hzero

/-- On each vertical line the zero set is order-convex. -/
theorem zero_set_ordConnected (f : ℝ → ℝ) (hf : Continuous f)
    (hd : ∀ x : ℝ, f x ≠ 0 → deriv f x < 0) :
    Set.OrdConnected {x | f x = 0} := by
  constructor
  intro a ha b hb z hz
  exact between_zeros f hf hd ha hb hz.1 hz.2

/-- A zero to the right cannot be preceded by a negative value. -/
theorem nonneg_before_zero (f : ℝ → ℝ) (hf : Continuous f)
    (hd : ∀ x : ℝ, f x ≠ 0 → deriv f x < 0)
    {a b : ℝ} (hab : a ≤ b) (hb : f b = 0) : 0 ≤ f a := by
  by_contra hn
  have hfa : f a < 0 := lt_of_not_ge hn
  let Z := Icc a b ∩ {x | f x = 0}
  have hcompact : IsCompact Z :=
    isCompact_Icc.inter_right (isClosed_eq hf continuous_const)
  have hne : Z.Nonempty := ⟨b, ⟨hab, le_rfl⟩, hb⟩
  obtain ⟨z, hz⟩ := hcompact.exists_isLeast hne
  have hza : a < z := by
    refine lt_of_le_of_ne hz.1.1.1 ?_
    intro he
    have hzero : f z = 0 := hz.1.2
    rw [he, hzero] at hfa
    exact (lt_irrefl 0) hfa
  have hanti : StrictAntiOn f (Icc a z) := by
    apply strictAntiOn_of_deriv_neg (convex_Icc a z) hf.continuousOn
    intro x hx
    rw [interior_Icc] at hx
    apply hd
    intro hzero
    have hxZ : x ∈ Z := ⟨⟨hx.1.le, (hx.2.le.trans hz.1.1.2)⟩, hzero⟩
    exact (not_lt_of_ge (hz.2 hxZ)) hx.2
  have hlt := hanti (show a ∈ Icc a z from ⟨le_rfl, hza.le⟩)
    (show z ∈ Icc a z from ⟨hza.le, le_rfl⟩) hza
  have hzero : f z = 0 := hz.1.2
  linarith

/-- A zero to the left cannot be followed by a positive value. -/
theorem nonpos_after_zero (f : ℝ → ℝ) (hf : Continuous f)
    (hd : ∀ x : ℝ, f x ≠ 0 → deriv f x < 0)
    {a b : ℝ} (hab : a ≤ b) (ha : f a = 0) : f b ≤ 0 := by
  by_contra hn
  have hfb : 0 < f b := lt_of_not_ge hn
  let Z := Icc a b ∩ {x | f x = 0}
  have hcompact : IsCompact Z :=
    isCompact_Icc.inter_right (isClosed_eq hf continuous_const)
  have hne : Z.Nonempty := ⟨a, ⟨le_rfl, hab⟩, ha⟩
  obtain ⟨z, hz⟩ := hcompact.exists_isGreatest hne
  have hzb : z < b := by
    refine lt_of_le_of_ne hz.1.1.2 ?_
    intro he
    have hzero : f z = 0 := hz.1.2
    rw [he] at hzero
    rw [hzero] at hfb
    exact (lt_irrefl 0) hfb
  have hanti : StrictAntiOn f (Icc z b) := by
    apply strictAntiOn_of_deriv_neg (convex_Icc z b) hf.continuousOn
    intro x hx
    rw [interior_Icc] at hx
    apply hd
    intro hzero
    have hxZ : x ∈ Z := ⟨⟨hz.1.1.1.trans hx.1.le, hx.2.le⟩, hzero⟩
    exact (not_lt_of_ge (hz.2 hxZ)) hx.1
  have hlt := hanti (show z ∈ Icc z b from ⟨le_rfl, hzb.le⟩)
    (show b ∈ Icc z b from ⟨hzb.le, le_rfl⟩) hzb
  have hzero : f z = 0 := hz.1.2
  linarith

/-- Full nonincrease along a vertical line, including contact values. -/
theorem antitone_of_neg_off_zero (f : ℝ → ℝ) (hf : Continuous f)
    (hd : ∀ x : ℝ, f x ≠ 0 → deriv f x < 0) : Antitone f := by
  intro a b hab
  by_cases hZ : ∃ z ∈ Icc a b, f z = 0
  · obtain ⟨z, hz, hzero⟩ := hZ
    exact (nonpos_after_zero f hf hd hz.2 hzero).trans
      (nonneg_before_zero f hf hd hz.1 hzero)
  · have hanti : StrictAntiOn f (Icc a b) := by
      apply strictAntiOn_of_deriv_neg (convex_Icc a b) hf.continuousOn
      intro x hx
      apply hd
      exact fun he => hZ ⟨x, interior_subset hx, he⟩
    exact hanti.antitoneOn ⟨le_rfl, hab⟩ ⟨hab, le_rfl⟩ hab

#print axioms nonneg_before_zero
#print axioms nonpos_after_zero
#print axioms antitone_of_neg_off_zero

#print axioms between_zeros
#print axioms zero_set_ordConnected

/-- Pointwise sign argument in the projected-density uniqueness proof (§2). -/
theorem signed_product_nonpos (v w1 w2 : ℝ)
    (hp : 0 < v → w1 ≤ 0 ∧ 0 ≤ w2)
    (hn : v < 0 → 0 ≤ w1 ∧ w2 ≤ 0) :
    v * (w1-w2) ≤ 0 := by
  rcases lt_trichotomy v 0 with h | h | h
  · exact mul_nonpos_of_nonpos_of_nonneg h.le (sub_nonneg.mpr ((hn h).2.trans (hn h).1))
  · simp [h]
  · exact mul_nonpos_of_nonneg_of_nonpos h.le (sub_nonpos.mpr ((hp h).1.trans (hp h).2))

open MeasureTheory
/-- The sign closes the energy contradiction once integration by parts and
the pointwise interval sign facts have been proved for the physical potentials. -/
theorem uniqueness_energy_zero {α : Type*} [MeasurableSpace α]
    (μ : Measure α) (v w1 w2 : α → ℝ) (E : ℝ)
    (hp : ∀ x, 0 < v x → w1 x ≤ 0 ∧ 0 ≤ w2 x)
    (hn : ∀ x, v x < 0 → 0 ≤ w1 x ∧ w2 x ≤ 0)
    (hE : E = ∫ x, v x * (w1 x-w2 x) ∂μ) (hnonneg : 0 ≤ E) : E = 0 := by
  apply le_antisymm _ hnonneg
  rw [hE]
  apply integral_nonpos
  intro x
  exact signed_product_nonpos (v x) (w1 x) (w2 x) (hp x) (hn x)

#print axioms signed_product_nonpos
#print axioms uniqueness_energy_zero

end EshelbyFormal.Vertical
