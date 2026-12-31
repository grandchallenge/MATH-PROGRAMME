import CMDGCondensedCM4P3CMMonoidalReflection
import Mathlib.CategoryTheory.Localization.Monoidal.Functor

noncomputable section
set_option backward.isDefEq.respectTransparency false
set_option maxHeartbeats 400000
open CategoryTheory Limits MonoidalCategory MonoidalClosed HomologicalComplex
open scoped CM
universe u
namespace CM

local notation "c" => ComplexShape.down ℕ

theorem probeReflection_quasiIso {Q R : ChainComplex CM.Ambient.{u} ℕ}
    (f : Q ⟶ R) (hf : QuasiIso f)
    (hQm : ∀ n, probeModel (Q.X n)) (hRm : ∀ n, probeModel (R.X n)) :
    QuasiIso (chainReflection.map f) := by
  letI : HasDerivedCategory CM.Ambient.{u} := HasDerivedCategory.standard _
  obtain ⟨Q',p,ep,hp,hQ⟩ := exists_epi_quasiIso_projective_nat Q
  obtain ⟨R',q,eq,hq,hR⟩ := exists_epi_quasiIso_projective_nat R
  letI := ep
  letI := eq
  letI := hp
  letI := hq
  letI := hf
  letI := hQ
  letI := hR
  letI : IsIso (modelMap q) := projectiveModelLocalization_isIso q hq
  obtain ⟨g,hg⟩ := projectiveDerivedMap_exists Q' R' (modelMap (p ≫ f) ≫ inv (modelMap q))
  have he : modelMap (g ≫ q) = modelMap (p ≫ f) := by
    rw [modelMap_comp, show modelMap g = _ from hg]
    simp
  have hgi : QuasiIso g := by
    haveI : IsIso (modelMap (p ≫ f)) := projectiveModelLocalization_isIso _ inferInstance
    haveI : IsIso (modelMap (g ≫ q)) := by rw [he]; infer_instance
    haveI : IsIso (modelMap g ≫ modelMap q) := by rw [← modelMap_comp]; infer_instance
    haveI : IsIso (modelMap g) := IsIso.of_isIso_comp_right (modelMap g) (modelMap q)
    exact (HomotopyCategory.quotient_map_mem_quasiIso_iff g).1
      ((modelLocalization_isIso_iff ((HomotopyCategory.quotient CM.Ambient.{u} c).map g)).1
        (show IsIso (modelMap g) from inferInstance))
  obtain ⟨h⟩ := (projectiveDerivedMap_eq_iff_homotopy (g ≫ q) (p ≫ f)).1 he
  let F := chainReflection.{u}
  haveI : QuasiIso (F.map g) := reflectedMap_quasiIso_projective g hgi hQ hR
  letI : QuasiIso (F.map q) := solidify_relative_quasiIso_of_epi q hq
    (fun n => probeModel_relativeAcyclic (probeModel_projective _ (hR n)))
    (fun n => probeModel_relativeAcyclic (hRm n))
  letI : QuasiIso (F.map p) := solidify_relative_quasiIso_of_epi p hp
    (fun n => probeModel_relativeAcyclic (probeModel_projective _ (hQ n)))
    (fun n => probeModel_relativeAcyclic (hQm n))
  haveI : QuasiIso (F.map (g ≫ q)) := by rw [Functor.map_comp]; infer_instance
  have H := solidify.mapHomotopy h
  haveI : QuasiIso (F.map (p ≫ f)) := by
    rw [quasiIso_iff]
    intro n
    rw [quasiIsoAt_iff_isIso_homologyMap]
    change IsIso (homologyMap ((solidify.mapHomologicalComplex c).map (p ≫ f)) n)
    rw [← H.homologyMap_eq n]
    exact (quasiIsoAt_iff_isIso_homologyMap (F.map (g ≫ q)) n).1 inferInstance
  haveI : QuasiIso (F.map p ≫ F.map f) := by rw [← Functor.map_comp]; infer_instance
  exact quasiIso_of_comp_left (F.map p) (F.map f)

variable [HasDerivedCategory CM.Ambient.{u}] [HasDerivedCategory Solid.{u}]

scoped instance : ambientDerivedLocalization.{u}.IsLocalization (modelChainWeakEquivalence probeModel.{u}) :=
  inferInstanceAs ((modelChainLocalization probeModel.{u}).IsLocalization _)

scoped instance : solidDerivedLocalization.{u}.IsLocalization (modelChainWeakEquivalence (projectiveTerm Solid.{u})) :=
  inferInstanceAs ((modelChainLocalization (projectiveTerm Solid.{u})).IsLocalization _)

omit [HasDerivedCategory CM.Ambient.{u}] in
theorem modelReflection_inverts :
    (modelChainWeakEquivalence probeModel.{u}).IsInvertedBy
      (modelReflection ⋙ solidDerivedLocalization) := by
  intro X Y f hf
  apply Localization.inverts solidDerivedLocalization
    (modelChainWeakEquivalence (projectiveTerm Solid.{u}))
  exact probeReflection_quasiIso f.hom hf X.property Y.property

def derivedSolidification : AmbientDerivedMonoidal.{u} ⥤ SolidDerivedMonoidal.{u} :=
  Localization.lift (modelReflection ⋙ solidDerivedLocalization)
    modelReflection_inverts ambientDerivedLocalization

def derivedSolidification_fac :
    ambientDerivedLocalization ⋙ derivedSolidification.{u} ≅
      modelReflection ⋙ solidDerivedLocalization :=
  Localization.fac (modelReflection ⋙ solidDerivedLocalization)
    modelReflection_inverts ambientDerivedLocalization

scoped instance : Localization.Lifting ambientDerivedLocalization
    (modelChainWeakEquivalence probeModel.{u})
    (modelReflection ⋙ solidDerivedLocalization) derivedSolidification :=
  ⟨derivedSolidification_fac⟩

scoped instance derivedSolidificationMonoidal : derivedSolidification.{u}.Monoidal :=
  Localization.Monoidal.functorMonoidalOfComp ambientDerivedLocalization
    (modelChainWeakEquivalence probeModel.{u}) derivedSolidification
    (modelReflection ⋙ solidDerivedLocalization)

#print axioms probeReflection_quasiIso
#print axioms derivedSolidification
#print axioms derivedSolidificationMonoidal
end CM
