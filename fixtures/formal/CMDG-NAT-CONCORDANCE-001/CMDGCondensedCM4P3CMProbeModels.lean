import CMDGCondensedCM4P3CMAmbientAssociator
import CMDGCondensedCM4P3CMChainLocalization

noncomputable section
set_option backward.isDefEq.respectTransparency false
set_option maxHeartbeats 200000
open CategoryTheory Limits MonoidalCategory MonoidalClosed Opposite HomologicalComplex
open CMDG.CondensedCM5R0
open CMDG.CondensedCM5R0.BreenDeligneProbe
universe u
namespace CM

/-- Retracts of arbitrary small coproducts of genuine profinite free modules. -/
def probeModel : ObjectProperty CM.Ambient.{u} := fun A =>
  ∃ (J : Type (u+1)) (U : J → Profinite.{u})
    (s : A ⟶ ∐ fun j => F (U j)) (r : (∐ fun j => F (U j)) ⟶ A), s ≫ r = 𝟙 A

theorem probeModel_retract {A B : CM.Ambient.{u}} (s : A ⟶ B) (r : B ⟶ A)
    (h : s ≫ r = 𝟙 A) (hB : probeModel B) : probeModel A := by
  obtain ⟨J,U,a,b,hab⟩ := hB
  exact ⟨J,U,s ≫ a,b ≫ r,by rw [Category.assoc, ← Category.assoc a b r, hab, Category.id_comp, h]⟩

theorem probeModel_iso {A B : CM.Ambient.{u}} (i : A ≅ B)
    (hA : probeModel A) : probeModel B :=
  probeModel_retract i.inv i.hom i.inv_hom_id hA

theorem probeModel_sum {J : Type (u+1)} (U : J → Profinite.{u}) :
    probeModel (∐ fun j => F (U j)) :=
  ⟨J,U,𝟙 _,𝟙 _,Category.id_comp _⟩

theorem probeModel_projective (A : CM.Ambient.{u}) (h : Projective A) : probeModel A := by
  letI := h
  letI := generatorCover_epi A
  obtain ⟨s,hs⟩ := Projective.factors (𝟙 A) (generatorCover A)
  exact ⟨generatorIndex A,fun j => Stonean.toProfinite.obj j.1,s,generatorCover A,hs⟩

theorem probeModel_coproduct {J : Type (u+1)} (A : J → CM.Ambient.{u})
    (hA : ∀ j, probeModel (A j)) : probeModel (∐ A) := by
  choose L U s r h using hA
  let V : J → CM.Ambient.{u} := fun j => ∐ fun k => F (U j k)
  have hr : Limits.Sigma.map s ≫ Limits.Sigma.map r = 𝟙 (∐ A) := by
    rw [Sigma.map_comp_map]
    simp only [h,Sigma.map_id]
  apply probeModel_retract (Limits.Sigma.map s) (Limits.Sigma.map r) hr
  apply probeModel_iso (sigmaSigmaIso L (fun j k => F (U j k))).symm
  exact probeModel_sum (fun p : Σ j, L j => U p.1 p.2)

theorem probeModel_tensor {A B : CM.Ambient.{u}} (hA : probeModel A) (hB : probeModel B) :
    probeModel (A ⊗ B) := by
  obtain ⟨J,U,s,r,hs⟩ := hA
  obtain ⟨L,V,t,v,ht⟩ := hB
  apply probeModel_retract (s ⊗ₘ t) (r ⊗ₘ v)
    (by rw [tensorHom_comp_tensorHom,hs,ht,id_tensorHom_id])
  let X := ∐ fun j => F (U j)
  let Y := ∐ fun k => F (V k)
  apply probeModel_iso (PreservesCoproduct.iso (tensorLeft X) (fun k => F (V k))).symm
  apply probeModel_coproduct
  intro k
  apply probeModel_iso (PreservesCoproduct.iso (tensorRight (F (V k))) (fun j => F (U j))).symm
  apply probeModel_iso (Sigma.mapIso (fun j => (freeProbeProductIso (U j) (V k)).symm))
  exact probeModel_sum (fun j => Profinite.of (U j × V k))

theorem probeModel_relativeAcyclic {A : CM.Ambient.{u}} (hA : probeModel A) :
    SolidifyRelativeAcyclic A := by
  obtain ⟨J,U,s,r,h⟩ := hA
  apply relativeAcyclic_retract s r h
  apply relativeAcyclic_coproduct
  intro j B q e
  exact (all_solid_probeExtPositive B.obj B.property q (U j)).1 e

theorem probeModel_reflect_projective {A : CM.Ambient.{u}} (hA : probeModel A) :
    Projective (solidify.obj A) :=
  solidify_projective_of_relativeAcyclic A (probeModel_relativeAcyclic hA)

#print axioms probeModel_projective
#print axioms probeModel_coproduct
#print axioms probeModel_tensor
#print axioms probeModel_reflect_projective
end CM
