import CMDGCondensedCM4P3CMConnectiveSolidEquivalence
import Mathlib.CategoryTheory.Adjunction.Restrict

noncomputable section
set_option backward.isDefEq.respectTransparency false
set_option maxHeartbeats 250000
open CategoryTheory CategoryTheory.Functor Limits HomologicalComplex
namespace CM
section
variable {C D : Type*} [Category* C] [Category* D] [Preadditive C] [Preadditive D]
  {F : C ⥤ D} {G : D ⥤ C} [F.Additive] [G.Additive]
variable {I : Type*} (c : ComplexShape I) (a : F ⊣ G)

def additiveChainAdjunction :
    F.mapHomologicalComplex c ⊣ G.mapHomologicalComplex c where
  unit := {
    app X := {
      f := fun n => a.unit.app (X.X n)
      comm' := fun i j _ => (a.unit.naturality (X.d i j)).symm }
    naturality X Y f := by
      apply Hom.ext
      funext n
      exact a.unit.naturality (f.f n) }
  counit := {
    app X := {
      f := fun n => a.counit.app (X.X n)
      comm' := fun i j _ => (a.counit.naturality (X.d i j)).symm }
    naturality X Y f := by
      apply Hom.ext
      funext n
      exact a.counit.naturality (f.f n) }
  left_triangle_components X := by
    apply Hom.ext
    funext n
    exact a.left_triangle_components (X.X n)
  right_triangle_components X := by
    apply Hom.ext
    funext n
    exact a.right_triangle_components (X.X n)

def additiveHomotopyAdjunction :
    F.mapHomotopyCategory c ⊣ G.mapHomotopyCategory c where
  unit := {
    app X := (HomotopyCategory.quotient C c).map ((additiveChainAdjunction c a).unit.app X.as)
    naturality X Y f := by
      obtain ⟨X,rfl⟩ := HomotopyCategory.quotient_obj_surjective X
      obtain ⟨Y,rfl⟩ := HomotopyCategory.quotient_obj_surjective Y
      obtain ⟨f,rfl⟩ := (HomotopyCategory.quotient C c).map_surjective f
      change (HomotopyCategory.quotient C c).map f ≫
          (HomotopyCategory.quotient C c).map ((additiveChainAdjunction c a).unit.app Y) =
        (HomotopyCategory.quotient C c).map ((additiveChainAdjunction c a).unit.app X) ≫
          (HomotopyCategory.quotient C c).map (((F.mapHomologicalComplex c) ⋙ G.mapHomologicalComplex c).map f)
      rw [← Functor.map_comp,← Functor.map_comp]
      exact congrArg (HomotopyCategory.quotient C c).map ((additiveChainAdjunction c a).unit.naturality f) }
  counit := {
    app X := (HomotopyCategory.quotient D c).map ((additiveChainAdjunction c a).counit.app X.as)
    naturality X Y f := by
      obtain ⟨X,rfl⟩ := HomotopyCategory.quotient_obj_surjective X
      obtain ⟨Y,rfl⟩ := HomotopyCategory.quotient_obj_surjective Y
      obtain ⟨f,rfl⟩ := (HomotopyCategory.quotient D c).map_surjective f
      change (HomotopyCategory.quotient D c).map (((G.mapHomologicalComplex c) ⋙ F.mapHomologicalComplex c).map f) ≫
          (HomotopyCategory.quotient D c).map ((additiveChainAdjunction c a).counit.app Y) =
        (HomotopyCategory.quotient D c).map ((additiveChainAdjunction c a).counit.app X) ≫
          (HomotopyCategory.quotient D c).map f
      rw [← Functor.map_comp,← Functor.map_comp]
      exact congrArg (HomotopyCategory.quotient D c).map ((additiveChainAdjunction c a).counit.naturality f) }
  left_triangle_components X := by
    obtain ⟨X,rfl⟩ := HomotopyCategory.quotient_obj_surjective X
    change (HomotopyCategory.quotient D c).map ((F.mapHomologicalComplex c).map
      ((additiveChainAdjunction c a).unit.app X)) ≫
      (HomotopyCategory.quotient D c).map ((additiveChainAdjunction c a).counit.app
        ((F.mapHomologicalComplex c).obj X)) = 𝟙 _
    rw [← CategoryTheory.Functor.map_comp]
    exact (congrArg (HomotopyCategory.quotient D c).map ((additiveChainAdjunction c a).left_triangle_components X)).trans ((HomotopyCategory.quotient D c).map_id _)
  right_triangle_components X := by
    obtain ⟨X,rfl⟩ := HomotopyCategory.quotient_obj_surjective X
    change (HomotopyCategory.quotient C c).map ((additiveChainAdjunction c a).unit.app
      ((G.mapHomologicalComplex c).obj X)) ≫
      (HomotopyCategory.quotient C c).map ((G.mapHomologicalComplex c).map
        ((additiveChainAdjunction c a).counit.app X)) = 𝟙 _
    rw [← CategoryTheory.Functor.map_comp]
    exact (congrArg (HomotopyCategory.quotient C c).map ((additiveChainAdjunction c a).right_triangle_components X)).trans ((HomotopyCategory.quotient C c).map_id _)
end
#print axioms additiveChainAdjunction
#print axioms additiveHomotopyAdjunction
end CM
