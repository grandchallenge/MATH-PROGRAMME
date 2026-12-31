import CMDGCondensedCM4P3CMInternalHomHomotopy

noncomputable section
set_option backward.isDefEq.respectTransparency false
set_option maxHeartbeats 500000
set_option synthInstance.maxHeartbeats 100000
open CategoryTheory CategoryTheory.Functor Limits MonoidalCategory MonoidalClosed HomologicalComplex
open scoped CM
universe u
namespace CM
local notation "c" => ComplexShape.down ℕ
local notation "K" => ChainComplex Solid ℕ
local notation "H" => HomotopyCategory Solid c

local instance (P : ChainComplex Solid.{u} ℕ) : (solidChainInternalHom P).Additive := by
  letI := (solidChainTensorHomAdjunction P).isRightAdjoint
  exact leftExactFunctor_le_additiveFunctor _ _ _ (by rw [leftExactFunctor_iff]; infer_instance)

def solidInternalHomMapHomotopy (P : ChainComplex Solid.{u} ℕ) {Y Z : ChainComplex Solid.{u} ℕ}
    {f g : Y ⟶ Z} (h : Homotopy f g) :
    Homotopy ((solidChainInternalHom P).map f) ((solidChainInternalHom P).map g) := by
  apply Homotopy.equivSubZero.symm.toFun
  rw [← (solidChainInternalHom P).map_sub]
  exact solidInternalHomNullHomotopy P (Homotopy.equivSubZero h)

def signedHomotopyTensor (P : ChainComplex Solid.{u} ℕ) : HomotopyCategory Solid.{u} c ⥤ HomotopyCategory Solid.{u} c :=
  CategoryTheory.Quotient.lift _ (tensorLeft P ⋙ HomotopyCategory.quotient _ c)
    (fun _ _ _f _g ⟨h⟩ => HomotopyCategory.eq_of_homotopy _ _
      (mapBifunctorMapHomotopy₂ (𝟙 P) h (curriedTensor Solid.{u}) c))

def signedHomotopyInternalHom (P : ChainComplex Solid.{u} ℕ) : HomotopyCategory Solid.{u} c ⥤ HomotopyCategory Solid.{u} c :=
  CategoryTheory.Quotient.lift _ (solidChainInternalHom P ⋙ HomotopyCategory.quotient _ c)
    (fun _ _ _f _g ⟨h⟩ => HomotopyCategory.eq_of_homotopy _ _ (solidInternalHomMapHomotopy P h))

def signedHomotopyTensorHomAdjunction (P : ChainComplex Solid.{u} ℕ) :
    signedHomotopyTensor P ⊣ signedHomotopyInternalHom P where
  unit := {
    app X := (HomotopyCategory.quotient _ c).map ((solidChainTensorHomAdjunction P).unit.app X.as)
    naturality X Y f := by
      obtain ⟨X,rfl⟩ := HomotopyCategory.quotient_obj_surjective X
      obtain ⟨Y,rfl⟩ := HomotopyCategory.quotient_obj_surjective Y
      obtain ⟨f,rfl⟩ := (HomotopyCategory.quotient _ c).map_surjective f
      change (HomotopyCategory.quotient _ c).map f ≫
        (HomotopyCategory.quotient _ c).map ((solidChainTensorHomAdjunction P).unit.app Y) =
        (HomotopyCategory.quotient _ c).map ((solidChainTensorHomAdjunction P).unit.app X) ≫
        (HomotopyCategory.quotient _ c).map (((tensorLeft P) ⋙ solidChainInternalHom P).map f)
      rw [← CategoryTheory.Functor.map_comp, ← CategoryTheory.Functor.map_comp]
      exact congrArg (HomotopyCategory.quotient _ c).map ((solidChainTensorHomAdjunction P).unit.naturality f) }
  counit := {
    app X := (HomotopyCategory.quotient _ c).map ((solidChainTensorHomAdjunction P).counit.app X.as)
    naturality X Y f := by
      obtain ⟨X,rfl⟩ := HomotopyCategory.quotient_obj_surjective X
      obtain ⟨Y,rfl⟩ := HomotopyCategory.quotient_obj_surjective Y
      obtain ⟨f,rfl⟩ := (HomotopyCategory.quotient _ c).map_surjective f
      change (HomotopyCategory.quotient _ c).map (((solidChainInternalHom P) ⋙ tensorLeft P).map f) ≫
        (HomotopyCategory.quotient _ c).map ((solidChainTensorHomAdjunction P).counit.app Y) =
        (HomotopyCategory.quotient _ c).map ((solidChainTensorHomAdjunction P).counit.app X) ≫
        (HomotopyCategory.quotient _ c).map f
      rw [← CategoryTheory.Functor.map_comp, ← CategoryTheory.Functor.map_comp]
      exact congrArg (HomotopyCategory.quotient _ c).map ((solidChainTensorHomAdjunction P).counit.naturality f) }
  left_triangle_components X := by
    obtain ⟨X,rfl⟩ := HomotopyCategory.quotient_obj_surjective X
    change (HomotopyCategory.quotient _ c).map ((tensorLeft P).map
      ((solidChainTensorHomAdjunction P).unit.app X)) ≫
      (HomotopyCategory.quotient _ c).map ((solidChainTensorHomAdjunction P).counit.app
        ((tensorLeft P).obj X)) = 𝟙 _
    rw [← CategoryTheory.Functor.map_comp]
    exact (congrArg (HomotopyCategory.quotient _ c).map
      ((solidChainTensorHomAdjunction P).left_triangle_components X)).trans ((HomotopyCategory.quotient _ c).map_id _)
  right_triangle_components X := by
    obtain ⟨X,rfl⟩ := HomotopyCategory.quotient_obj_surjective X
    change (HomotopyCategory.quotient _ c).map ((solidChainTensorHomAdjunction P).unit.app
      ((solidChainInternalHom P).obj X)) ≫
      (HomotopyCategory.quotient _ c).map ((solidChainInternalHom P).map
        ((solidChainTensorHomAdjunction P).counit.app X)) = 𝟙 _
    rw [← CategoryTheory.Functor.map_comp]
    exact (congrArg (HomotopyCategory.quotient _ c).map
      ((solidChainTensorHomAdjunction P).right_triangle_components X)).trans ((HomotopyCategory.quotient _ c).map_id _)

#print axioms solidInternalHomMapHomotopy
#print axioms signedHomotopyTensorHomAdjunction
end CM
