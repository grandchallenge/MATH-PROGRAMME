import CMDGCondensedCM4P3CMReflectionSymmetric
import Mathlib.CategoryTheory.Localization.Monoidal.Functor

noncomputable section
set_option backward.isDefEq.respectTransparency false
set_option maxHeartbeats 400000
open CategoryTheory Limits MonoidalCategory MonoidalClosed HomologicalComplex
open scoped CM
universe u
namespace CM

local notation "c" => ComplexShape.down ℕ

theorem relativeReflection_quasiIso {Q R : ChainComplex CM.Ambient.{u} ℕ}
    (f : Q ⟶ R) (hf : QuasiIso f)
    (hQm : ∀ n, SolidifyRelativeAcyclic (Q.X n)) (hRm : ∀ n, SolidifyRelativeAcyclic (R.X n)) :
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
    (fun n => hRm n)
  letI : QuasiIso (F.map p) := solidify_relative_quasiIso_of_epi p hp
    (fun n => probeModel_relativeAcyclic (probeModel_projective _ (hQ n)))
    (fun n => hQm n)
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


def relativeTerm : ObjectProperty CM.Ambient.{u} := SolidifyRelativeAcyclic

abbrev RelativeModels := (modelChainObjects relativeTerm.{u}).FullSubcategory

theorem relativeTerm_projective (X : CM.Ambient.{u}) (h : Projective X) :
    relativeTerm X :=
  probeModel_relativeAcyclic (probeModel_projective X h)

theorem relativeTerm_biprod {X Y : CM.Ambient.{u}} (hX : relativeTerm X)
    (hY : relativeTerm Y) : relativeTerm (X ⊞ Y) := by
  let V : WalkingPair → CM.Ambient.{u} := fun j => WalkingPair.casesOn j X Y
  let U : ULift.{u+1} WalkingPair → CM.Ambient.{u} := fun j => V j.down
  have h : SolidifyRelativeAcyclic (∐ U) := relativeAcyclic_coproduct U (by
    intro j
    rcases j with ⟨j⟩
    cases j <;> assumption)
  let e : (∐ U) ≅ (∐ V) := Sigma.reindex (Equiv.ulift : ULift.{u+1} WalkingPair ≃ WalkingPair) V
  let i : (∐ V) ≅ X ⨿ Y :=
    { hom := Sigma.desc (fun j => by cases j; exact coprod.inl; exact coprod.inr)
      inv := coprod.desc (Sigma.ι V WalkingPair.left) (Sigma.ι V WalkingPair.right)
      hom_inv_id := by apply Sigma.hom_ext; intro j; cases j <;> simp [V]
      inv_hom_id := by apply coprod.hom_ext <;> simp [V] }
  exact relativeAcyclic_iso ((biprod.isoCoprod X Y) ≪≫ i.symm ≪≫ e.symm) h

theorem inclusionRelativeTerm (X : Solid.{u}) (h : Projective X) :
    relativeTerm X.obj :=
  fun B q e => solidProjective_relativeExtZero X B h q e

local instance : PreservesFiniteLimits solidObjects.{u}.ι := solidInclusion_preservesFiniteLimits
local instance : PreservesFiniteColimits solidObjects.{u}.ι := solidInclusion_preservesFiniteColimits
local instance : solidObjects.{u}.ι.Additive := inferInstance

def chainInclusion : ChainComplex Solid.{u} ℕ ⥤ ChainComplex CM.Ambient.{u} ℕ :=
  solidObjects.ι.mapHomologicalComplex c

def relativeReflection : RelativeModels.{u} ⥤ SolidModels.{u} :=
  (modelChainObjects (projectiveTerm Solid.{u})).lift
    ((modelChainObjects relativeTerm.{u}).ι ⋙ chainReflection)
    (fun X n => solidify_projective_of_relativeAcyclic _ (X.property n))

def relativeInclusion : SolidModels.{u} ⥤ RelativeModels.{u} :=
  (modelChainObjects relativeTerm.{u}).lift
    ((modelChainObjects (projectiveTerm Solid.{u})).ι ⋙ chainInclusion)
    (fun X n => inclusionRelativeTerm _ (X.property n))

def relativeModelAdjunction : relativeReflection.{u} ⊣ relativeInclusion.{u} where
  unit := {
    app X := ObjectProperty.homMk {
      f := fun n => solidifyAdjunction.unit.app (X.obj.X n)
      comm' := by intro i j h; exact (solidifyAdjunction.unit.naturality (X.obj.d i j)).symm }
    naturality X Y f := by
      apply ObjectProperty.hom_ext
      apply Hom.ext
      funext n
      exact solidifyAdjunction.unit.naturality (f.hom.f n) }
  counit := {
    app X := ObjectProperty.homMk {
      f := fun n => solidifyAdjunction.counit.app (X.obj.X n)
      comm' := by intro i j h; exact (solidifyAdjunction.counit.naturality (X.obj.d i j)).symm }
    naturality X Y f := by
      apply ObjectProperty.hom_ext
      apply Hom.ext
      funext n
      exact solidifyAdjunction.counit.naturality (f.hom.f n) }
  left_triangle_components X := by
    apply ObjectProperty.hom_ext
    apply Hom.ext
    funext n
    exact solidifyAdjunction.left_triangle_components (X.obj.X n)
  right_triangle_components X := by
    apply ObjectProperty.hom_ext
    apply Hom.ext
    funext n
    exact solidifyAdjunction.right_triangle_components (X.obj.X n)

#print axioms relativeReflection_quasiIso
#print axioms relativeTerm_biprod
#print axioms relativeModelAdjunction
end CM
