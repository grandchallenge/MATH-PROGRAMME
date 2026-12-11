import CMDGCondensedCM4P3CMSolidifyDerivedAcyclic
import Mathlib.CategoryTheory.Monoidal.Closed.Braided

/-! Relative acyclicity of tensors of actual ambient projectives.
The ambient tensor need not itself be projective. -/
noncomputable section
set_option backward.isDefEq.respectTransparency false
set_option maxHeartbeats 200000
open CategoryTheory Limits MonoidalCategory MonoidalClosed
open CMDG.CondensedCM5R0
open CMDG.CondensedCM5R0.BreenDeligneProbe
universe u
namespace CM
private noncomputable instance : HasExt.{u+2} CM.Ambient.{u} := HasExt.standard _
local instance : solidObjects.{u}.IsClosedUnderCokernels := solid_cokernels_unconditional
local instance : solidObjects.{u}.ι.PreservesEpimorphisms := solidInclusion_preservesEpi
local instance : MonoidalCategory Solid.{u} := solidMonoidalCategory
local instance : SymmetricCategory Solid.{u} := solidSymmetricCategory
local instance : MonoidalClosed Solid.{u} := solidMonoidalClosed
local instance : EnoughProjectives CM.Ambient.{u} := ambientEnoughProjectives

theorem relativeAcyclic_retract {A X : CM.Ambient.{u}} (s : A ⟶ X) (r : X ⟶ A)
    (h : s ≫ r = 𝟙 A) (hx : SolidifyRelativeAcyclic X) : SolidifyRelativeAcyclic A :=
  fun B q e => ext_zero_of_source_retract s r h (q+1) (hx B q) e

theorem relativeAcyclic_iso {A X : CM.Ambient.{u}} (i : A ≅ X)
    (hx : SolidifyRelativeAcyclic X) : SolidifyRelativeAcyclic A :=
  relativeAcyclic_retract i.hom i.inv i.hom_inv_id hx

theorem relativeAcyclic_coproduct {J : Type (u+1)} (X : J → CM.Ambient.{u})
    (h : ∀ j, SolidifyRelativeAcyclic (X j)) : SolidifyRelativeAcyclic (∐ X) :=
  fun B q e => large_coproduct_extPositive_zero X B.obj q (fun j => h j B q) e

theorem freeTensor_relativeAcyclic (S T : Profinite.{u}) :
    SolidifyRelativeAcyclic (F S ⊗ F T) :=
  fun B q e => freeTensor_solid_extZero S T B.obj B.property q e

theorem generatorTensor_relativeAcyclic (A B : CM.Ambient.{u}) :
    SolidifyRelativeAcyclic ((∐ generatorFamily A) ⊗ (∐ generatorFamily B)) := by
  apply relativeAcyclic_iso (PreservesCoproduct.iso (tensorLeft (∐ generatorFamily A)) (generatorFamily B))
  apply relativeAcyclic_coproduct
  intro j
  apply relativeAcyclic_iso (PreservesCoproduct.iso (tensorRight (generatorFamily B j)) (generatorFamily A))
  apply relativeAcyclic_coproduct
  intro i
  exact freeTensor_relativeAcyclic (Stonean.toProfinite.obj i.1) (Stonean.toProfinite.obj j.1)

theorem ambientProjectiveTensor_relativeAcyclic (A B : CM.Ambient.{u})
    [Projective A] [Projective B] : SolidifyRelativeAcyclic (A ⊗ B) := by
  letI := generatorCover_epi A
  letI := generatorCover_epi B
  obtain ⟨s,hs⟩ := Projective.factors (𝟙 A) (generatorCover A)
  obtain ⟨t,ht⟩ := Projective.factors (𝟙 B) (generatorCover B)
  apply relativeAcyclic_retract (s ⊗ₘ t) (generatorCover A ⊗ₘ generatorCover B)
  · rw [tensorHom_comp_tensorHom,hs,ht,id_tensorHom_id]
  · exact generatorTensor_relativeAcyclic A B

theorem solidify_projective_of_relativeAcyclic (A : CM.Ambient.{u})
    (h : SolidifyRelativeAcyclic A) : Projective (solidify.obj A) where
  factors {E X} g f _ := by
    letI : Epi f.hom := inferInstanceAs (Epi (solidObjects.ι.map f))
    let K : Solid.{u} := ⟨kernel f.hom,solidObjects.prop_kernel f.hom E.property X.property⟩
    let S := ShortComplex.kernelSequence f.hom
    letI : Epi S.g := inferInstanceAs (Epi f.hom)
    have hS : S.ShortExact := ⟨ShortComplex.kernelSequence_exact f.hom⟩
    obtain ⟨b,hb⟩ := hom_lift_of_extOne_zero S hS A (h K 0)
      ((solidifyAdjunction.homEquiv A X) g)
    refine ⟨(solidifyAdjunction.homEquiv A E).symm b,?_⟩
    apply (solidifyAdjunction.homEquiv A X).injective
    rw [Adjunction.homEquiv_naturality_right, Equiv.apply_symm_apply]
    exact hb

theorem reflectedProjectiveTensor_projective (A B : CM.Ambient.{u})
    [Projective A] [Projective B] : Projective (solidify.obj A ⊗ solidify.obj B) :=
  Projective.of_iso (Functor.Monoidal.μIso solidify A B).symm
    (solidify_projective_of_relativeAcyclic _ (ambientProjectiveTensor_relativeAcyclic A B))

theorem solidProjectiveTensor_projective (A B : Solid.{u}) [Projective A] [Projective B] :
    Projective (A ⊗ B) := by
  let P := ∐ generatorFamily A.obj
  let Q := ∐ generatorFamily B.obj
  letI : Projective P := projective_coproduct (generatorFamily A.obj) (fun j => freeStonean_projective j.1)
  letI : Projective Q := projective_coproduct (generatorFamily B.obj) (fun j => freeStonean_projective j.1)
  let r := (solidifyAdjunction.homEquiv P A).symm (generatorCover A.obj)
  let v := (solidifyAdjunction.homEquiv Q B).symm (generatorCover B.obj)
  have er : Epi r := by
    letI := generatorCover_epi A.obj
    have hh : Epi (solidifyUnit P ≫ r.hom) := by
      change Epi ((solidifyAdjunction.homEquiv P A) r)
      rw [Equiv.apply_symm_apply]
      infer_instance
    exact solidObjects.ι.epi_of_epi_map (epi_of_epi (solidifyUnit P) r.hom)
  have ev : Epi v := by
    letI := generatorCover_epi B.obj
    have hh : Epi (solidifyUnit Q ≫ v.hom) := by
      change Epi ((solidifyAdjunction.homEquiv Q B) v)
      rw [Equiv.apply_symm_apply]
      infer_instance
    exact solidObjects.ι.epi_of_epi_map (epi_of_epi (solidifyUnit Q) v.hom)
  obtain ⟨s,hs⟩ := Projective.factors (𝟙 A) r
  obtain ⟨t,ht⟩ := Projective.factors (𝟙 B) v
  letI := reflectedProjectiveTensor_projective P Q
  exact (show Retract (A ⊗ B) (solidify.obj P ⊗ solidify.obj Q) from
    ⟨s ⊗ₘ t,r ⊗ₘ v,by rw [tensorHom_comp_tensorHom,hs,ht,id_tensorHom_id]⟩).projective

#print axioms ambientProjectiveTensor_relativeAcyclic
#print axioms solidify_projective_of_relativeAcyclic
#print axioms solidProjectiveTensor_projective
end CM
