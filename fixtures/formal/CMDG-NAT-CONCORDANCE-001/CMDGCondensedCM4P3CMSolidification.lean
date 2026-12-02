import CMDGCondensedCM4P3CMSolidPresentable
import CMDGCondensedCM4Blocker
import Mathlib.CategoryTheory.Adjunction.FullyFaithful

/-! The actual reflector, its canonical unit and its agreement with the
already-proved free solid objects. -/
noncomputable section
open CategoryTheory Limits
universe u v w
namespace CM

def solidify : Ambient.{u} ⥤ solidObjects.{u}.FullSubcategory := by
  letI := solid_inclusion_isRightAdjoint_unconditional.{u}
  exact solidObjects.ι.leftAdjoint

def solidifyAdjunction : solidify.{u} ⊣ solidObjects.{u}.ι := by
  letI := solid_inclusion_isRightAdjoint_unconditional.{u}
  exact Adjunction.ofIsRightAdjoint _

abbrev solidReflective : Reflective solidObjects.{u}.ι :=
  ⟨solidify, solidifyAdjunction⟩

theorem solid_hasLimitsOfShape (J : Type v) [Category.{w} J]
    [HasLimitsOfShape J Ambient.{u}] :
    HasLimitsOfShape J solidObjects.{u}.FullSubcategory := by
  letI := solidReflective.{u}
  exact hasLimitsOfShape_of_reflective solidObjects.ι

theorem solid_hasColimitsOfShape (J : Type v) [Category.{w} J]
    [HasColimitsOfShape J Ambient.{u}] :
    HasColimitsOfShape J solidObjects.{u}.FullSubcategory := by
  letI := solidReflective.{u}
  exact hasColimitsOfShape_of_reflective solidObjects.ι

theorem solidify_preservesColimitsOfShape (J : Type v) [Category.{w} J] :
    PreservesColimitsOfShape J solidify.{u} := by
  letI := solidifyAdjunction.isLeftAdjoint
  infer_instance

abbrev solidifyUnit (A : Ambient.{u}) : A ⟶ (solidify.obj A).obj :=
  solidifyAdjunction.unit.app A

def solidifyHomEquiv (A : Ambient.{u}) (B : solidObjects.{u}.FullSubcategory) :
    ((solidify.obj A).obj ⟶ B.obj) ≃ (A ⟶ B.obj) :=
  (show ((solidify.obj A).obj ⟶ B.obj) ≃ (solidify.obj A ⟶ B) from
    { toFun := ObjectProperty.homMk
      invFun := fun f => f.hom
      left_inv := fun _ => rfl
      right_inv := fun _ => rfl }).trans (solidifyAdjunction.homEquiv A B)

theorem solidifyHomEquiv_apply (A : Ambient.{u}) (B : solidObjects.{u}.FullSubcategory)
    (f : (solidify.obj A).obj ⟶ B.obj) :
    solidifyHomEquiv A B f = solidifyUnit A ≫ f := by
  exact solidifyAdjunction.homEquiv_unit A B (ObjectProperty.homMk f)

theorem solidifyUnit_bijective (A : Ambient.{u}) (B : solidObjects.{u}.FullSubcategory) :
    Function.Bijective (fun f : (solidify.obj A).obj ⟶ B.obj => solidifyUnit A ≫ f) := by
  have he : (fun f : (solidify.obj A).obj ⟶ B.obj => solidifyUnit A ≫ f) =
      (solidifyHomEquiv A B : _ → _) :=
    funext (fun f => (solidifyHomEquiv_apply A B f).symm)
  rw [he]
  exact (solidifyHomEquiv A B).bijective

theorem solidify_counit_isIso (B : solidObjects.{u}.FullSubcategory) :
    IsIso (solidifyAdjunction.counit.app B) := by
  infer_instance

abbrev freeObject (S : Profinite.{u}) : Ambient.{u} :=
  (Condensed.profiniteFree ZLift).obj S
abbrev freeSolidObject (S : Profinite.{u}) : solidObjects.{u}.FullSubcategory :=
  ⟨(Condensed.profiniteSolid ZLift).obj S,
    CMDG.CondensedCM4.cm4Target_via_pointFunctional S⟩
abbrev freeUnit (S : Profinite.{u}) : freeObject S ⟶ (freeSolidObject S).obj :=
  (Condensed.profiniteSolidification ZLift).app S

theorem freeUnit_bijective (S : Profinite.{u}) (B : solidObjects.{u}.FullSubcategory) :
    Function.Bijective (fun f : (freeSolidObject S).obj ⟶ B.obj => freeUnit S ≫ f) :=
  (isSolid_iff_local B.obj).mp B.property _ ⟨S⟩

def freeSolidCompareHom (S : Profinite.{u}) :
    (solidify.obj (freeObject S)).obj ⟶ (freeSolidObject S).obj :=
  (solidifyHomEquiv (freeObject S) (freeSolidObject S)).symm (freeUnit S)

theorem freeSolidCompareHom_fac (S : Profinite.{u}) :
    solidifyUnit (freeObject S) ≫ freeSolidCompareHom S = freeUnit S := by
  rw [← solidifyHomEquiv_apply]
  exact (solidifyHomEquiv (freeObject S) (freeSolidObject S)).apply_symm_apply _

def freeSolidCompareInv (S : Profinite.{u}) :
    (freeSolidObject S).obj ⟶ (solidify.obj (freeObject S)).obj :=
  (Equiv.ofBijective _ (freeUnit_bijective S (solidify.obj (freeObject S)))).symm
    (solidifyUnit (freeObject S))

theorem freeSolidCompareInv_fac (S : Profinite.{u}) :
    freeUnit S ≫ freeSolidCompareInv S = solidifyUnit (freeObject S) :=
  (Equiv.ofBijective _ (freeUnit_bijective S (solidify.obj (freeObject S)))).apply_symm_apply _

def freeSolidCompareIso (S : Profinite.{u}) :
    (solidify.obj (freeObject S)).obj ≅ (freeSolidObject S).obj where
  hom := freeSolidCompareHom S
  inv := freeSolidCompareInv S
  hom_inv_id := by
    apply (solidifyUnit_bijective (freeObject S) (solidify.obj (freeObject S))).1
    simp only [← Category.assoc, freeSolidCompareHom_fac, freeSolidCompareInv_fac, Category.comp_id]
  inv_hom_id := by
    apply (freeUnit_bijective S (freeSolidObject S)).1
    simp only [← Category.assoc, freeSolidCompareInv_fac, freeSolidCompareHom_fac, Category.comp_id]

#print axioms solid_hasLimitsOfShape
#print axioms solid_hasColimitsOfShape
#print axioms solidify_preservesColimitsOfShape
#print axioms solidifyAdjunction
#print axioms solidifyUnit_bijective
#print axioms solidify_counit_isIso
#print axioms freeSolidCompareIso
#print axioms freeSolidCompareHom_fac
end CM
