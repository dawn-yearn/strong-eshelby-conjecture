import EshelbyFormal.Goal

open Set Filter Matrix
open scoped Topology

namespace EshelbyFormal.Target
noncomputable section

theorem cartesianLipschitz_regular {Ω : Set V} (ho : IsOpen Ω)
    (hL : CartesianLipschitz Ω) : Ω = interior (closure Ω) := by
  refine Set.Subset.antisymm ho.subset_interior_closure ?_
  intro p hp
  by_contra hn
  have hfront : p ∈ frontier Ω :=
    ⟨interior_subset hp, fun hi => hn (interior_subset hi)⟩
  obtain ⟨Q, δ, f, K, hQ, hδ, hf0, hf, hgraph⟩ := hL p hfront
  have hQt : Q * Q.transpose = 1 := mul_eq_one_comm.mp hQ
  let inv : V → V := fun x => Q.transpose *ᵥ (x-p)
  let fw : V → V := fun y => p + Q *ᵥ y
  have hci : Continuous inv := (JohnV4.mvCont Q.transpose).comp (continuous_id.sub continuous_const)
  have hcf : Continuous fw := continuous_const.add (JohnV4.mvCont Q)
  have hif : ∀ y, inv (fw y) = y := by
    intro y
    dsimp [inv, fw]
    rw [add_comm p, add_sub_cancel_right, mulVec_mulVec, hQ, one_mulVec]
  have hfi : ∀ x, fw (inv x) = x := by
    intro x
    dsimp [inv, fw]
    rw [mulVec_mulVec, hQt, one_mulVec]
    abel
  let coord := fun x : V => ![inv x 0, inv x 1]
  have hcoord : Continuous coord := by
    unfold coord
    fun_prop
  have hcoord2 : Continuous (fun x : V => inv x 2) := by fun_prop
  let U := {x : V | ‖inv x‖ < δ ∧ inv x 2 < f (coord x)}
  have hUopen : IsOpen U :=
    (isOpen_lt hci.norm continuous_const).inter (isOpen_lt hcoord2 (hf.continuous.comp hcoord))
  have hUdis : ∀ x ∈ U, x ∉ Ω := by
    intro x hx hxΩ
    have hh := (hgraph (inv x) hx.1).mp (by rwa [hfi] : fw (inv x) ∈ Ω)
    exact (not_lt_of_ge hx.2.le) hh
  let g : ℝ → V := fun t => fw ![0,0,t]
  have hg : Continuous g := hcf.comp (by fun_prop)
  have hg0 : g 0 = p := by
    have hvec : (![0,0,(0 : ℝ)] : V) = 0 := by
      ext j
      fin_cases j <;> rfl
    simp [g,fw,hvec]
  have ht : Tendsto g (𝓝[<] 0) (𝓝 p) := by
    rw [← hg0]
    exact hg.continuousAt.continuousWithinAt
  have hnhood : ∀ᶠ x in 𝓝 p, x ∈ closure Ω := mem_interior_iff_mem_nhds.mp hp
  have hδN : ∀ᶠ t in 𝓝[<] (0 : ℝ), |t| < δ :=
    nhdsWithin_le_nhds ((isOpen_lt continuous_abs continuous_const).eventually_mem
      (by simpa using hδ : (0 : ℝ) ∈ {t | |t| < δ}))
  obtain ⟨t, htcl, hta, htn⟩ := ((ht.eventually hnhood).and (hδN.and self_mem_nhdsWithin)).exists
  have htin : g t ∈ U := by
    have hgv : inv (g t) = ![0,0,t] := hif _
    constructor
    · rw [hgv, pi_norm_lt_iff hδ]
      intro j
      fin_cases j <;> simp [Real.norm_eq_abs, hδ, hta]
    · change inv (g t) 2 < f ![inv (g t) 0, inv (g t) 1]
      rw [hgv]
      have hv : (![0,0] : Fin 2 → ℝ) = 0 := by
        ext i
        fin_cases i <;> rfl
      simpa [hv, hf0] using htn
  apply (mem_closure_iff_frequently.mp htcl)
  filter_upwards [hUopen.eventually_mem htin] with x hx
  exact hUdis x hx

#print axioms cartesianLipschitz_regular
end
end EshelbyFormal.Target
