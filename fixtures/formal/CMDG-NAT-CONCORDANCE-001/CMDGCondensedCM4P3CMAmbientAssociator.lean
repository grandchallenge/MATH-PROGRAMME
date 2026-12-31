import CMDGCondensedCM4P3CMAmbientKFlat
import CMDGCondensedCM4P3CMRelativeAssociator

noncomputable section
set_option backward.isDefEq.respectTransparency false
set_option maxHeartbeats 200000
set_option synthInstance.maxHeartbeats 10000
open CategoryTheory Limits MonoidalCategory MonoidalClosed HomologicalComplex HomologicalComplex.mapBifunctor
open CMDG.CondensedCM5R0
open CMDG.CondensedCM5R0.BreenDeligneProbe
universe u
namespace CM
local instance : solidObjects.{u}.IsClosedUnderCokernels := solid_cokernels_unconditional
local instance : MonoidalCategory Solid.{u} := solidMonoidalCategory
local instance : SymmetricCategory Solid.{u} := solidSymmetricCategory
local instance : MonoidalClosed Solid.{u} := solidMonoidalClosed
local instance : solidify.{u}.IsLeftAdjoint := solidifyAdjunction.isLeftAdjoint
local instance : solidify.{u}.Additive :=
  rightExactFunctor_le_additiveFunctor _ _ _ (by rw [rightExactFunctor_iff]; infer_instance)

private theorem closed_monoidalPreadditive (C : Type*) [Category* C] [Abelian C]
    [MonoidalCategory C] [SymmetricCategory C] [MonoidalClosed C] :
    MonoidalPreadditive C := by
  have hL (X : C) : (tensorLeft X).Additive :=
    rightExactFunctor_le_additiveFunctor _ _ _ (by rw [rightExactFunctor_iff]; infer_instance)
  have hR (X : C) : (tensorRight X).Additive :=
    rightExactFunctor_le_additiveFunctor _ _ _ (by rw [rightExactFunctor_iff]; infer_instance)
  exact ⟨fun {X Y Z} => (tensorLeft X).map_zero Y Z,
    fun {X Y Z} => (tensorRight X).map_zero Y Z,
    fun {X Y Z} f g => (tensorLeft X).map_add,
    fun {X Y Z} f g => (tensorRight X).map_add⟩

local instance : MonoidalPreadditive CM.Ambient.{u} := closed_monoidalPreadditive _
local instance : MonoidalPreadditive Solid.{u} := closed_monoidalPreadditive _
local instance (J : Type) : HasCoproductsOfShape J Solid.{u} :=
  solid_hasColimitsOfShape (Discrete J)
local notation "c" => ComplexShape.down ℕ













/-! Termwise flat nonnegative complexes invert all quasi-isomorphisms
between nonnegative complexes, not only epimorphic ones. -/
local instance : EnoughProjectives CM.Ambient.{u} := ambientEnoughProjectives
local instance : HasDerivedCategory CM.Ambient.{u} := HasDerivedCategory.standard _


theorem ambientIntermediateTensor_left {P Q U R : ChainComplex CM.Ambient.{u} ℕ}
    (f : U ⟶ ambientTensorComplex P Q) (hf : QuasiIso f)
    (hR : ∀ n, Projective (R.X n)) : QuasiIso (ambientTensorMap f (𝟙 R)) :=
  ambientTensorRightComplex_quasiIso R
    (fun n => by letI := hR n; exact ambientProjective_flat (R.X n)) f hf

theorem ambientIntermediateTensor_right {P Q R V : ChainComplex CM.Ambient.{u} ℕ}
    (g : V ⟶ ambientTensorComplex Q R) (hg : QuasiIso g)
    (hP : ∀ n, Projective (P.X n)) : QuasiIso (ambientTensorMap (𝟙 P) g) :=
  ambientTensorLeftComplex_quasiIso P
    (fun n => by letI := hP n; exact ambientProjective_flat (P.X n)) g hg

/-- The associator on actual localized iterated tensor models. -/
def ambientAssociatorRoof
    {P Q R U V : ChainComplex CM.Ambient.{u} ℕ}
    (f : U ⟶ ambientTensorComplex P Q) (g : V ⟶ ambientTensorComplex Q R)
    (hf : QuasiIso f) (hg : QuasiIso g)
    (hP : ∀ n, Projective (P.X n)) (hR : ∀ n, Projective (R.X n)) :
    modelObj (ambientTensorComplex U R) ≅ modelObj (ambientTensorComplex P V) := by
  letI : IsIso (modelMap (ambientTensorMap f (𝟙 R))) :=
    projectiveModelLocalization_isIso _ (ambientIntermediateTensor_left f hf hR)
  letI : IsIso (modelMap (ambientTensorMap (𝟙 P) g)) :=
    projectiveModelLocalization_isIso _ (ambientIntermediateTensor_right g hg hP)
  letI : IsIso (modelMap (HomologicalComplex.associator P Q R).hom) :=
    projectiveModelLocalization_isIso _ inferInstance
  exact asIso (modelMap (ambientTensorMap f (𝟙 R))) ≪≫
    asIso (modelMap (HomologicalComplex.associator P Q R).hom) ≪≫
    (asIso (modelMap (ambientTensorMap (𝟙 P) g))).symm

theorem ambientAssociatorRoof_square
    {P Q R U V : ChainComplex CM.Ambient.{u} ℕ}
    (f : U ⟶ ambientTensorComplex P Q) (g : V ⟶ ambientTensorComplex Q R)
    (hf : QuasiIso f) (hg : QuasiIso g)
    (hP : ∀ n, Projective (P.X n)) (hR : ∀ n, Projective (R.X n)) :
    (ambientAssociatorRoof f g hf hg hP hR).hom ≫ modelMap (ambientTensorMap (𝟙 P) g) =
      modelMap (ambientTensorMap f (𝟙 R)) ≫
        modelMap (HomologicalComplex.associator P Q R).hom := by
  letI : IsIso (modelMap (ambientTensorMap (𝟙 P) g)) :=
    projectiveModelLocalization_isIso _ (ambientIntermediateTensor_right g hg hP)
  simp [ambientAssociatorRoof, Category.assoc]

theorem ambientAssociatorRoof_unique
    {P Q R U V : ChainComplex CM.Ambient.{u} ℕ}
    (f : U ⟶ ambientTensorComplex P Q) (g : V ⟶ ambientTensorComplex Q R)
    (hf : QuasiIso f) (hg : QuasiIso g)
    (hP : ∀ n, Projective (P.X n)) (hR : ∀ n, Projective (R.X n))
    (a : modelObj (ambientTensorComplex U R) ⟶ modelObj (ambientTensorComplex P V))
    (ha : a ≫ modelMap (ambientTensorMap (𝟙 P) g) =
      modelMap (ambientTensorMap f (𝟙 R)) ≫
        modelMap (HomologicalComplex.associator P Q R).hom) :
    a = (ambientAssociatorRoof f g hf hg hP hR).hom := by
  letI : IsIso (modelMap (ambientTensorMap (𝟙 P) g)) :=
    projectiveModelLocalization_isIso _ (ambientIntermediateTensor_right g hg hP)
  exact (cancel_mono (modelMap (ambientTensorMap (𝟙 P) g))).1
    (ha.trans (ambientAssociatorRoof_square f g hf hg hP hR).symm)

#print axioms ambientIntermediateTensor_left
#print axioms ambientIntermediateTensor_right
#print axioms ambientAssociatorRoof
#print axioms ambientAssociatorRoof_unique
end CM
