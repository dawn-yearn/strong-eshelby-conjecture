import Rigidity
import Mathlib

open MeasureTheory Filter Set Matrix
open LeanSolid.Elastostatics LeanSolid.Elastostatics.Eshelby
open GeminiEshelbyV4 (axisymStress)
open scoped Topology
noncomputable section

namespace EshelbyFormal.Reduction
open WholeV4

/-- Reuse the checked weak-equilibrium uniqueness and affine-strain argument.
Unlike Song's final rigidity theorem this statement uses no loading-ratio
restriction. It is a verified first reduction for the present candidate. -/
theorem affine_kelvin_all_loadings {Ω : Set V} (ho : IsOpen Ω)
    (hb : Bornology.IsBounded Ω) (hconn : IsPreconnected Ω) (hne : Ω.Nonempty)
    (lam mu : ℝ) (τ : M) (hm : mu ≠ 0) (hd : 3*lam+2*mu ≠ 0)
    (hl : lam+2*mu ≠ 0)
    {u : J → V → ℝ} {G : Grad} (gu : WeakGrad u G)
    (he : Balance lam mu G (load ho.measurableSet (finiteVol hb) τ))
    (A : M) (hs : ∀ i j, (fun x => (1/2 : ℝ)*(G i j x + G j i x)) =ᵐ[volume.restrict Ω]
      fun _ => A i j) :
    ∃ ε : M, LeanSolid.LinearElasticity.stress lam mu ε = τ ∧
      ∃ (A0 : M) (b0 : V), ∀ x ∈ Ω,
        kelvinRegionField Ω lam mu ε x = A0 *ᵥ x + b0 := by
  obtain ⟨ε, hε⟩ := WholeV4.compliance lam mu hm hd τ
  have he' : Balance lam mu G (load ho.measurableSet (finiteVol hb)
    (LeanSolid.LinearElasticity.stress lam mu ε)) := by
    rw [hε]
    exact he
  have eq := WholeV4.compareGrad ho.measurableSet (finiteVol hb) lam mu ε hm hl gu he'
  refine ⟨ε, hε, ?_⟩
  apply GeminiEshelbyV4.kelvinRegionField_affine_of_weak_const_strain ho hb hconn hne
    lam mu ε hm hl A
  intro hf U i j
  rw [Sobolev.strain_apply, ← eq i j, ← eq j i]
  filter_upwards [hs i j,
    ae_restrict_of_ae (Lp.coeFn_smul (1/2 : ℝ) (G i j + G j i)),
    ae_restrict_of_ae (Lp.coeFn_add (G i j) (G j i))] with x hx hy hz
  rw [hy,Pi.smul_apply,hz]
  exact hx

/-- The affine Kelvin representation expressed using the two scalar kernels
of §1.  Pole.n has the manuscript's negative Newtonian convention,
Pole.f is its vertical derivative and Pole.k is H_zz-c N. -/
theorem affine_potential_combination {Ω : Set V} (ho : IsOpen Ω)
    (hb : Bornology.IsBounded Ω) (hconn : IsPreconnected Ω) (hne : Ω.Nonempty)
    (lam mu k1 k3 : ℝ) (hm : mu ≠ 0) (hd : 3*lam+2*mu ≠ 0)
    (hl : lam+2*mu ≠ 0) (hlm : lam+mu ≠ 0) (hk : k3-k1 ≠ 0)
    {u : J → V → ℝ} {G : Grad} (gu : WeakGrad u G)
    (he : Balance lam mu G (load ho.measurableSet (finiteVol hb) (axisymStress k1 k3)))
    (A : M) (hs : ∀ i j, (fun x => (1/2 : ℝ)*(G i j x + G j i x)) =ᵐ[volume.restrict Ω]
      fun _ => A i j) :
    let nu := lam/(2*(lam+mu))
    let c := k1*(1-2*nu)/(k3-k1)
    let Cstar := -(k3-k1)/(2*mu*(1-nu))
    let ρ := Ω.indicator (1 : V → ℝ)
    ∃ (A0 : M) (b0 : V), ∀ x ∈ Ω, ∀ j : J,
      Cstar * (Pole.D j (Pole.conv ρ (Pole.k c)) x -
        (2-2*nu) * (if 2 = j then 1 else 0 : ℝ) * Pole.conv ρ Pole.f x) =
        (A0 *ᵥ x + b0) j := by
  intro nu c Cstar ρ
  obtain ⟨ε, hε, A0, b0, haff⟩ :=
    affine_kelvin_all_loadings ho hb hconn hne lam mu (axisymStress k1 k3) hm hd hl gu he A hs
  refine ⟨A0,b0,?_⟩
  intro x hx j
  have hrep := GeminiEshelbyV4.kelvinRegionField_eq_vField ho.measurableSet hb
    lam mu k1 k3 ε hε hm hlm hl hk x j
  have hρ : Pole.Density ρ := GeminiEshelbyV4.indicator_density ho.measurableSet hb
  have hv := GeminiEshelbyV4.BField_eq_grad_K_sub_F hρ c x j
  change kelvinRegionField Ω lam mu ε x j =
    Cstar * GeminiEshelbyV4.vField nu c ρ x j at hrep
  rw [GeminiEshelbyV4.vField, hv] at hrep
  have h := congrFun (haff x hx) j
  rw [hrep] at h
  convert h using 1
  ring

/-- The skew derivatives of affine displacement fix horizontal derivatives
of the first scalar potential, assuming equality of the mixed Hessian entries. -/
theorem horizontal_derivative (mu d kap m3j mj3 Fj K3j Kj3 : ℝ)
    (hd : d ≠ 0) (hK : K3j = Kj3)
    (h1 : mu*m3j = d*(Fj-kap*K3j))
    (h2 : mu*mj3 = -d*kap*Kj3) :
    Fj = mu*(m3j-mj3)/d := by
  apply (eq_div_iff hd).2
  rw [hK] at h1
  linear_combination -h1 + h2

/-- The trace of affine displacement fixes the vertical derivative because
ΔK = F_z - c and 1-κ is nonzero in the physical range. -/
theorem vertical_derivative (mu d kap c trM Fz lapK : ℝ)
    (hd : d ≠ 0) (hk : 1-kap ≠ 0)
    (hK : lapK = Fz-c)
    (h1 : mu*trM = d*(Fz-kap*lapK)) :
    Fz = (mu*trM-d*kap*c)/(d*(1-kap)) := by
  apply (eq_div_iff (mul_ne_zero hd hk)).2
  rw [hK] at h1
  linear_combination -h1

#print axioms affine_kelvin_all_loadings
#print axioms affine_potential_combination
#print axioms horizontal_derivative
#print axioms vertical_derivative

end EshelbyFormal.Reduction
