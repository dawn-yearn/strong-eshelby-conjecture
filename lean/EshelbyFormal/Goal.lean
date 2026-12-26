import Rigidity

/-! Exact candidate proposition, not a theorem or axiom. -/
open MeasureTheory Set Matrix
open scoped Topology

namespace EshelbyFormal.Target
noncomputable section

abbrev V := WholeV4.V
abbrev J := WholeV4.J
abbrev M := WholeV4.M
abbrev Grad := WholeV4.Grad

def rotateAbout (o : V) (θ : ℝ) (x : V) : V :=
  ![o 0 + Real.cos θ * (x 0 - o 0) - Real.sin θ * (x 1 - o 1),
    o 1 + Real.sin θ * (x 0 - o 0) + Real.cos θ * (x 1 - o 1),
    x 2]

def Coaxial (Ω : Set V) (o : V) : Prop :=
  ∀ θ : ℝ, ∀ x : V, x ∈ Ω ↔ rotateAbout o θ x ∈ Ω

def CartesianLipschitz (Ω : Set V) : Prop :=
  ∀ p ∈ frontier Ω,
    ∃ (Q : M) (δ : ℝ) (f : (Fin 2 → ℝ) → ℝ) (K : NNReal),
      Q.transpose * Q = 1 ∧ 0 < δ ∧ f 0 = 0 ∧ LipschitzWith K f ∧
      ∀ y : V, ‖y‖ < δ →
        (p + Q *ᵥ y ∈ Ω ↔ f ![y 0, y 1] < y 2)

def openSpheroid (o : V) (z0 r s : ℝ) : Set V :=
  {x | ((x 0 - o 0)^2 + (x 1 - o 1)^2) / r^2 +
    (x 2 - z0)^2 / s^2 < 1}

def UniformStrain (Ω : Set V) (G : Grad) : Prop :=
  ∃ A : M, ∀ i j : J,
    (fun x => (1/2 : ℝ) * (G i j x + G j i x)) =ᵐ[volume.restrict Ω]
      fun _ => A i j

/-- This is the full aligned-axisymmetric statement, still unproved. -/
def AxisymmetricRigidity : Prop :=
  ∀ (Ω : Set V) (o : V)
    (ho : IsOpen Ω) (hb : Bornology.IsBounded Ω),
    IsPreconnected Ω → Ω.Nonempty → CartesianLipschitz Ω → Coaxial Ω o →
    ∀ (nu mu k1 k3 : ℝ), -1 < nu → nu < 1/2 → 0 < mu → k3 ≠ k1 →
    ∀ (u : J → V → ℝ) (G : Grad),
      (∀ i, MemLp (u i) 6 volume) →
      WholeV4.WeakGrad u G →
      WholeV4.Balance (2*mu*nu/(1-2*nu)) mu G
        (WholeV4.load ho.measurableSet (WholeV4.finiteVol hb)
          (GeminiEshelbyV4.axisymStress k1 k3)) →
      UniformStrain Ω G →
      ∃ z0 r s : ℝ, 0 < r ∧ 0 < s ∧ Ω = openSpheroid o z0 r s

end
end EshelbyFormal.Target
