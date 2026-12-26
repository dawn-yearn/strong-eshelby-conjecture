module

public import Mathlib
public import LeanSolid.Constitutive.LinearElasticity.Lame.Definitions

public section

namespace EshelbyFormal

/-- Admissibility of the Lamé parameterization used in §1. -/
theorem lame_admissibility (mu nu : ℝ) (hm : 0 < mu)
    (hn : -1 < nu) (hn' : nu < 1 / 2) :
    let lam := 2 * mu * nu / (1 - 2 * nu)
    0 < lam + mu ∧ 0 < lam + 2 * mu ∧ 0 < 3 * lam + 2 * mu := by
  dsimp
  have hd : 0 < 1 - 2 * nu := by linarith
  have h1 : 2 * mu * nu / (1 - 2 * nu) + mu = mu / (1 - 2 * nu) := by
    field_simp [ne_of_gt hd]
    ring
  have h2 : 3 * (2 * mu * nu / (1 - 2 * nu)) + 2 * mu =
      2 * mu * (1 + nu) / (1 - 2 * nu) := by
    field_simp [ne_of_gt hd]
    ring
  have hp : 0 < mu / (1 - 2 * nu) := div_pos hm hd
  have hq : 0 < 1 + nu := by linarith
  constructor
  · rw [h1]
    exact hp
  constructor
  · linarith
  · rw [h2]
    exact div_pos (mul_pos (by positivity) hq) hd

/-- Match the manuscript's Poisson-ratio convention to LeanSolid's definition. -/
theorem poisson_convention (mu nu : ℝ) (hm : 0 < mu)
    (hn' : nu < 1 / 2) :
    LeanSolid.LinearElasticity.poissonFromLame
      (2 * mu * nu / (1 - 2 * nu)) mu = nu := by
  unfold LeanSolid.LinearElasticity.poissonFromLame
  have hd : 0 < 1 - 2 * nu := by linarith
  have h1 : 2 * mu * nu / (1 - 2 * nu) + mu = mu / (1 - 2 * nu) := by
    field_simp [ne_of_gt hd]
    ring
  rw [h1]
  field_simp [ne_of_gt hm, ne_of_gt hd]

/-- Equality of the Eshelby parameter in the Poisson and Lamé conventions. -/
theorem loading_parameter (mu nu k1 k3 : ℝ) (hm : 0 < mu)
    (hn' : nu < 1 / 2) (hk : k3 ≠ k1) :
    k1 * (1 - 2 * nu) / (k3 - k1) =
      k1 * mu / ((2 * mu * nu / (1 - 2 * nu) + mu) * (k3 - k1)) := by
  have hd : 0 < 1 - 2 * nu := by linarith
  have hs : k3 - k1 ≠ 0 := sub_ne_zero.mpr hk
  have h1 : 2 * mu * nu / (1 - 2 * nu) + mu = mu / (1 - 2 * nu) := by
    field_simp [ne_of_gt hd]
    ring
  rw [h1]
  field_simp [ne_of_gt hm, ne_of_gt hd, hs]

#print axioms lame_admissibility
#print axioms poisson_convention
#print axioms loading_parameter

end EshelbyFormal
