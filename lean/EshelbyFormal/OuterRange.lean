import EshelbyFormal.RegularOpen

open MeasureTheory Set Matrix
namespace EshelbyFormal.Target

/-- Explicitly reuse Song's already-proved outer-parameter-range result
with the Cartesian Lipschitz hypothesis of this workbench. This is an
ellipsoid conclusion, not the remaining all-c axisymmetric theorem. -/
theorem outer_range_ellipsoid {Ω : Set V} (ho : IsOpen Ω)
    (hb : Bornology.IsBounded Ω) (hconn : IsPreconnected Ω)
    (hne : Ω.Nonempty) (hL : CartesianLipschitz Ω)
    (nu mu k1 k3 : ℝ) (hn : -1 < nu) (hn' : nu < 1/2)
    (hm : 0 < mu) (hk : k3 ≠ k1)
    (hc : k1*(1-2*nu)/(k3-k1) ≥ 1/2 ∨ k1*(1-2*nu)/(k3-k1) ≤ -1)
    {u : J → V → ℝ} {G : Grad}
    (hg : WholeV4.WeakGrad u G)
    (he : WholeV4.Balance (2*mu*nu/(1-2*nu)) mu G
      (WholeV4.load ho.measurableSet (WholeV4.finiteVol hb)
        (GeminiEshelbyV4.axisymStress k1 k3)))
    (hs : UniformStrain Ω G) :
    ∃ (o : V) (H : M), H.PosDef ∧ Ω = JohnV4.openQuad o H := by
  obtain ⟨A, hA⟩ := hs
  obtain ⟨o,H,hH,_,_,hreg⟩ :=
    WholeV4.eshelby_v4 ho hb hconn hne nu mu k1 k3 hn hn' hm hk hc hg he A hA
  exact ⟨o,H,hH,hreg (cartesianLipschitz_regular ho hL)⟩

#print axioms outer_range_ellipsoid

end EshelbyFormal.Target
