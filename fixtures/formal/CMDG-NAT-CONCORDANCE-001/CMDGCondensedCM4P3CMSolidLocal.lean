import Mathlib.Condensed.Solid
import Mathlib.CategoryTheory.ObjectProperty.Local
import Mathlib.CategoryTheory.MorphismProperty.IsSmall
import Mathlib.Algebra.Ring.ULift

/-! The integer solid subcategory is the orthogonality class of the
actual profinite solidification maps. Its limits are ambient limits. -/
noncomputable section
open CategoryTheory Limits
universe u v w
namespace CM

abbrev ZLift : Type (u+1) := ULift.{u+1} ℤ
abbrev Ambient := CondensedMod.{u} ZLift

def solidMaps : MorphismProperty Ambient.{u} :=
  MorphismProperty.ofHoms (fun S : Profinite.{u} =>
    (Condensed.profiniteSolidification ZLift).app S)

theorem isSolid_iff_local (A : Ambient.{u}) :
    CondensedMod.IsSolid ZLift A ↔ solidMaps.isLocal A := by
  constructor
  · intro h X Y f hf
    cases hf
    exact (CategoryTheory.isIso_iff_bijective _).mp (h.isIso_solidification_map _)
  · intro h
    constructor
    intro S
    apply (CategoryTheory.isIso_iff_bijective _).mpr
    exact h _ ⟨S⟩

def solidObjects : ObjectProperty Ambient.{u} :=
  CondensedMod.IsSolid ZLift

theorem solidObjects_eq_local : solidObjects.{u} = solidMaps.isLocal := by
  funext A
  exact propext (isSolid_iff_local A)

instance (J : Type v) [Category.{w} J] :
    solidObjects.{u}.IsClosedUnderLimitsOfShape J := by
  rw [solidObjects_eq_local]
  infer_instance

instance : MorphismProperty.IsSmall.{u+1, u+1, u+2} solidMaps.{u} :=
  MorphismProperty.isSmall_ofHoms.{u+1,u+1,u+1,u+2} (fun S : Profinite.{u} =>
    (Condensed.profiniteSolidification ZLift).app S)

theorem isSolid_of_isLimit {J : Type v} [Category.{w} J]
    {F : J ⥤ Ambient.{u}} {c : Cone F} (hc : IsLimit c)
    (hF : ∀ j, CondensedMod.IsSolid ZLift (F.obj j)) :
    CondensedMod.IsSolid ZLift c.pt :=
  solidObjects.prop_of_isLimit hc hF

#print axioms isSolid_of_isLimit
#print axioms isSolid_iff_local
#print axioms solidObjects_eq_local
end CM
