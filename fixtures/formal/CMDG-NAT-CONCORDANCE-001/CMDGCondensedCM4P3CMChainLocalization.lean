import CMDGCondensedCM4P3CMModelCylinder
import Mathlib.CategoryTheory.Localization.Composition
import Mathlib.CategoryTheory.Localization.Monoidal.Basic

noncomputable section
set_option backward.isDefEq.respectTransparency false
open CategoryTheory CategoryTheory.Functor Limits HomologicalComplex
namespace CM
variable {C : Type*} [Category* C] [Abelian C] [HasDerivedCategory C]
local notation "c" => ComplexShape.down ℕ
variable (A : ObjectProperty C)
local notation "K" => ObjectProperty.FullSubcategory (modelChainObjects A)
local notation "H" => ObjectProperty.FullSubcategory (modelHomotopyObjects A)
local notation "N" => ObjectProperty.FullSubcategory (nonnegativeDerivedObjects C)

def modelChainLocalization : K ⥤ N := modelQuotient A ⋙ modelHomotopyLocalization A

theorem modelChainLocalization_isIso_iff {X Y : K} (f : X ⟶ Y) :
    IsIso ((modelChainLocalization A).map f) ↔ modelChainWeakEquivalence A f :=
  (modelHomotopyLocalization_isIso_iff A ((modelQuotient A).map f)).trans
    (modelChainWeakEquivalence_iff A f).symm

omit [HasDerivedCategory C] in
theorem modelChainWeakEquivalence_map :
    modelHomotopyWeakEquivalence A ≤ (modelChainWeakEquivalence A).map (modelQuotient A) := by
  intro X Y f hf
  let X' : K := ⟨X.obj.as,X.property⟩
  let Y' : K := ⟨Y.obj.as,Y.property⟩
  let f' : X' ⟶ Y' := (modelQuotient A).preimage (show (modelQuotient A).obj X' ⟶
    (modelQuotient A).obj Y' from f)
  have he : (modelQuotient A).map f' = f := (modelQuotient A).map_preimage (show (modelQuotient A).obj X' ⟶ (modelQuotient A).obj Y' from f)
  refine ⟨X',Y',f', (modelChainWeakEquivalence_iff A f').2 (by rw [he]; exact hf),
    ⟨eqToIso (congrArg Arrow.mk he)⟩⟩

theorem modelChainLocalization_isLocalization [EnoughProjectives C]
    (hp : ∀ X : C, Projective X → A X)
    (hiso : ∀ {X Y : C}, (X ≅ Y) → A X → A Y)
    (hbp : ∀ {X Y : C}, A X → A Y → A (X ⊞ Y)) :
    (modelChainLocalization A).IsLocalization (modelChainWeakEquivalence A) := by
  letI := modelQuotient_isLocalization A hiso hbp
  letI := modelHomotopyLocalization_isLocalization A hp
  apply Functor.IsLocalization.comp (W₁ := modelChainHomotopyEquivalence A) (W₂ := modelHomotopyWeakEquivalence A) (modelQuotient A) (modelHomotopyLocalization A) (modelChainWeakEquivalence A)
  · intro X Y f hf
    exact (modelChainLocalization_isIso_iff A f).2 hf
  · intro X Y f hf
    exact homotopyEquivalences_le_quasiIso C c _ hf
  · exact modelChainWeakEquivalence_map A

instance modelChainWeakEquivalence_multiplicative : (modelChainWeakEquivalence A).IsMultiplicative :=
  inferInstanceAs (((HomologicalComplex.quasiIso C c).inverseImage (modelChainObjects A).ι).IsMultiplicative)

#print axioms modelChainLocalization_isLocalization
end CM
