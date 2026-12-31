import CMDGCondensedCM4P3CMProbeModelFlat
import CMDGCondensedCM4P3CMTensorUnit

noncomputable section
set_option backward.isDefEq.respectTransparency false
set_option maxHeartbeats 200000
set_option synthInstance.maxHeartbeats 10000
open CategoryTheory Limits MonoidalCategory MonoidalClosed HomologicalComplex HomologicalComplex.mapBifunctor
open CMDG.CondensedCM5R0
open CMDG.CondensedCM5R0.BreenDeligneProbe
universe u
namespace CM
scoped instance : solidObjects.{u}.IsClosedUnderCokernels := solid_cokernels_unconditional
scoped instance : MonoidalCategory Solid.{u} := solidMonoidalCategory
scoped instance : SymmetricCategory Solid.{u} := solidSymmetricCategory
scoped instance : MonoidalClosed Solid.{u} := solidMonoidalClosed
scoped instance : solidify.{u}.IsLeftAdjoint := solidifyAdjunction.isLeftAdjoint
scoped instance : solidify.{u}.Additive :=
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

scoped instance : MonoidalPreadditive CM.Ambient.{u} := closed_monoidalPreadditive _
scoped instance : MonoidalPreadditive Solid.{u} := closed_monoidalPreadditive _
scoped instance (J : Type) : HasCoproductsOfShape J Solid.{u} :=
  solid_hasColimitsOfShape (Discrete J)
open scoped CM
local notation "c" => ComplexShape.down ℕ






/-! Monoidal model subcategories of the actual signed chain tensor. -/
def projectiveTerm (C : Type*) [Category* C] [HasZeroMorphisms C] : ObjectProperty C :=
  fun X => Projective X

abbrev AmbientModels := (modelChainObjects (probeModel.{u})).FullSubcategory
abbrev SolidModels := (modelChainObjects (projectiveTerm Solid.{u})).FullSubcategory

scoped instance : EnoughProjectives CM.Ambient.{u} := ambientEnoughProjectives
scoped instance : EnoughProjectives Solid.{u} := solid_enoughProjectives

theorem solidProjective_biprod {X Y : Solid.{u}} (hx : Projective X) (hy : Projective Y) :
    Projective (X ⊞ Y) := by
  letI := hx
  letI := hy
  constructor
  intro E B f g hg
  obtain ⟨s,hs⟩ := Projective.factors (biprod.inl ≫ f) g
  obtain ⟨t,ht⟩ := Projective.factors (biprod.inr ≫ f) g
  refine ⟨biprod.desc s t,?_⟩
  apply biprod.hom_ext'
  · simp only [biprod.inl_desc_assoc, hs]
  · simp only [biprod.inr_desc_assoc, ht]

scoped instance : (modelChainObjects (probeModel.{u})).IsMonoidal where
  prop_unit := by
    intro n
    change probeModel (((single CM.Ambient.{u} c 0).obj (𝟙_ CM.Ambient.{u})).X n)
    by_cases hn : n=0
    · subst n
      exact probeModel_iso (singleObjXSelf c 0 (𝟙_ CM.Ambient.{u})).symm
        (probeModel_projective _ ambientUnit_projective)
    · exact probeModel_projective _ (isZero_single_obj_X c 0 (𝟙_ CM.Ambient.{u}) n hn).projective
  prop_tensor P Q hP hQ := by
    intro n
    change probeModel ((mapBifunctor P Q (curriedTensor CM.Ambient.{u}) c).X n)
    apply probeModel_iso (tensorDiagonalCoproductIso P Q n)
    apply probeModel_coproduct_small
    intro i
    exact probeModel_tensor (hP i.val) (hQ (n-i.val))

scoped instance : (modelChainObjects (projectiveTerm Solid.{u})).IsMonoidal where
  prop_unit := by
    intro n
    change Projective (((single Solid.{u} c 0).obj (𝟙_ Solid.{u})).X n)
    by_cases hn : n=0
    · subst n
      exact Projective.of_iso (singleObjXSelf c 0 (𝟙_ Solid.{u})).symm solidUnit_projective
    · exact (isZero_single_obj_X c 0 (𝟙_ Solid.{u}) n hn).projective
  prop_tensor P Q hP hQ := solidTensorComplex_projective P Q hP hQ

scoped instance : (modelChainWeakEquivalence (probeModel.{u})).IsMonoidal where
  whiskerLeft X Y Z f hf := by
    change QuasiIso (mapBifunctorMap (𝟙 X.obj) f.hom (curriedTensor CM.Ambient.{u}) c)
    exact ambientTensorLeftComplex_quasiIso X.obj (fun n => probeModel_flat (X.property n)) f.hom hf
  whiskerRight {X Y} f hf Z := by
    change QuasiIso (mapBifunctorMap f.hom (𝟙 Z.obj) (curriedTensor CM.Ambient.{u}) c)
    exact ambientTensorRightComplex_quasiIso Z.obj (fun n => probeModel_flat (Z.property n)) f.hom hf

scoped instance : (modelChainWeakEquivalence (projectiveTerm Solid.{u})).IsMonoidal where
  whiskerLeft X Y Z f hf := by
    letI : ∀ n, Projective (X.obj.X n) := X.property
    letI : ∀ n, Projective (Y.obj.X n) := Y.property
    letI : ∀ n, Projective (Z.obj.X n) := Z.property
    change QuasiIso (mapBifunctorMap (𝟙 X.obj) f.hom (curriedTensor Solid.{u}) c)
    exact tensorMap_quasiIso_of_projective (curriedTensor Solid.{u}) _ _ inferInstance hf
  whiskerRight {X Y} f hf Z := by
    letI : ∀ n, Projective (X.obj.X n) := X.property
    letI : ∀ n, Projective (Y.obj.X n) := Y.property
    letI : ∀ n, Projective (Z.obj.X n) := Z.property
    change QuasiIso (mapBifunctorMap f.hom (𝟙 Z.obj) (curriedTensor Solid.{u}) c)
    exact tensorMap_quasiIso_of_projective (curriedTensor Solid.{u}) _ _ hf inferInstance

#print axioms solidProjective_biprod
end CM
