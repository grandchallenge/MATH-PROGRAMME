import CMDGCondensedCM4P3CMTensorLocalization
import Mathlib.CategoryTheory.Localization.Adjunction
import Mathlib.CategoryTheory.Localization.Monoidal.Braided

/-! The full solid category acquires its coherent symmetric closed monoidal
structure by localization at the morphisms inverted by the actual reflector. -/
noncomputable section
set_option backward.isDefEq.respectTransparency false
set_option maxHeartbeats 200000
open CategoryTheory Limits MonoidalCategory MonoidalClosed
open CMDG.CondensedCM5R0.BreenDeligneProbe
universe u
namespace CM

def solidEquivalences : MorphismProperty CM.Ambient.{u} :=
  (MorphismProperty.isomorphisms Solid.{u}).inverseImage solidify

instance : solidEquivalences.{u}.IsMultiplicative := by
  unfold solidEquivalences
  infer_instance

instance : solidify.{u}.IsLocalization solidEquivalences.{u} :=
  solidifyAdjunction.isLocalization

theorem solidify_whiskerRight_isIso {A B : CM.Ambient.{u}} (f : A ⟶ B)
    (hf : IsIso (solidify.map f)) (X : CM.Ambient.{u}) :
    IsIso (solidify.map (f ▷ X)) := by
  letI := hf
  letI := solidify_tensorUnit_isIso A X
  letI := solidify_tensorUnit_isIso B X
  let g := solidObjects.ι.map (solidify.map f)
  letI : IsIso g := inferInstance
  have h : solidify.map (f ▷ X) ≫ solidify.map (solidifyUnit B ▷ X) =
      solidify.map (solidifyUnit A ▷ X) ≫ solidify.map (g ▷ X) := by
    rw [← Functor.map_comp, ← Functor.map_comp, ← comp_whiskerRight, ← comp_whiskerRight]
    exact congrArg (fun k => solidify.map (k ▷ X)) (solidifyAdjunction.unit.naturality f)
  haveI : IsIso (solidify.map (f ▷ X) ≫ solidify.map (solidifyUnit B ▷ X)) := by
    rw [h]
    infer_instance
  exact IsIso.of_isIso_comp_right _ (solidify.map (solidifyUnit B ▷ X))

theorem solidify_whiskerLeft_isIso {A B : CM.Ambient.{u}} (f : A ⟶ B)
    (hf : IsIso (solidify.map f)) (X : CM.Ambient.{u}) :
    IsIso (solidify.map (X ◁ f)) := by
  letI := solidify_whiskerRight_isIso f hf X
  have h := BraidedCategory.braiding_naturality_right X f
  have h' : X ◁ f = (β_ X A).hom ≫ (f ▷ X) ≫ (β_ X B).inv := by
    rw [← Category.assoc, ← h, Category.assoc, Iso.hom_inv_id, Category.comp_id]
  rw [h',Functor.map_comp,Functor.map_comp]
  infer_instance

instance : solidEquivalences.{u}.IsMonoidal where
  whiskerLeft X _ _ f hf := solidify_whiskerLeft_isIso f hf X
  whiskerRight f hf X := solidify_whiskerRight_isIso f hf X

@[instance_reducible]
def solidMonoidalCategory : MonoidalCategory Solid.{u} :=
  inferInstanceAs (MonoidalCategory (LocalizedMonoidal
    (L := solidify) (W := solidEquivalences) (Iso.refl _)))

attribute [local instance] solidMonoidalCategory

@[instance_reducible]
def solidSymmetricCategory : SymmetricCategory Solid.{u} :=
  inferInstanceAs (SymmetricCategory (LocalizedMonoidal
    (L := solidify) (W := solidEquivalences) (Iso.refl _)))

instance solidifyMonoidal : solidify.{u}.Monoidal :=
  inferInstanceAs (Localization.Monoidal.toMonoidalCategory
    (L := solidify) (W := solidEquivalences) (Iso.refl _)).Monoidal

instance solidifyBraided : letI := solidSymmetricCategory.{u}; solidify.{u}.Braided :=
  inferInstanceAs (Localization.Monoidal.toMonoidalCategory
    (L := solidify) (W := solidEquivalences) (Iso.refl _)).Braided

@[instance_reducible]
def solidMonoidalClosed : MonoidalClosed Solid.{u} :=
  Monoidal.Reflective.monoidalClosed solidifyAdjunction

def solidTensorIso (A B : Solid.{u}) : A ⊗ B ≅ solidTensor A B :=
  (tensorIso (asIso (solidifyAdjunction.counit.app A))
    (asIso (solidifyAdjunction.counit.app B))).symm ≪≫
      Functor.Monoidal.μIso solidify A.obj B.obj

def freeSolidCompare (S : Profinite.{u}) :
    solidify.obj (F S) ≅ freeSolidObject S :=
  solidObjects.isoMk (freeSolidCompareIso S)

def freeSolidTensorProductIso (S T : Profinite.{u}) :
    freeSolidObject S ⊗ freeSolidObject T ≅ freeSolidObject (Profinite.of (S × T)) :=
  (tensorIso (freeSolidCompare S) (freeSolidCompare T)).symm ≪≫
    Functor.Monoidal.μIso solidify (F S) (F T) ≪≫
      solidify.mapIso (freeProbeProductIso S T) ≪≫
        freeSolidCompare (Profinite.of (S × T))

#print axioms solidEquivalences
#print axioms solidMonoidalCategory
#print axioms solidSymmetricCategory
#print axioms solidifyMonoidal
#print axioms solidMonoidalClosed
#print axioms solidTensorIso
#print axioms freeSolidTensorProductIso
end CM
