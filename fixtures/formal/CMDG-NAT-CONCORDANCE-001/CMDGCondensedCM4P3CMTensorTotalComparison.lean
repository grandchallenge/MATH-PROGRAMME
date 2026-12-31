import CMDGCondensedCM4P3CMProjectiveTensorAcyclic
import Mathlib.Algebra.Homology.Bifunctor
import Mathlib.CategoryTheory.Monoidal.Preadditive

/-! Comparison of signed tensor total complexes, not merely their graded
objects. Work with nonnegative chain degrees, hence finite diagonals. -/
noncomputable section
set_option backward.isDefEq.respectTransparency false
set_option maxHeartbeats 100000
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
def ambientTensorComplex (K Q : ChainComplex CM.Ambient.{u} ℕ) :=
  mapBifunctor K Q (curriedTensor CM.Ambient.{u}) c
def reflectedComplex (K : ChainComplex CM.Ambient.{u} ℕ) :=
  (solidify.mapHomologicalComplex c).obj K
def solidTensorComplex (K Q : ChainComplex Solid.{u} ℕ) :=
  mapBifunctor K Q (curriedTensor Solid.{u}) c
def reflectedTensorComplex (K Q : ChainComplex CM.Ambient.{u} ℕ) :=
  solidTensorComplex (reflectedComplex K) (reflectedComplex Q)

def tensorTotalDegreeIso (K Q : ChainComplex CM.Ambient.{u} ℕ) (n : ℕ) :
    (reflectedTensorComplex K Q).X n ≅ solidify.obj ((ambientTensorComplex K Q).X n) := by
  let J := {p : ℕ × ℕ // p.1 + p.2 = n}
  let A : J → CM.Ambient.{u} := fun j => K.X j.val.1 ⊗ Q.X j.val.2
  let B : J → Solid.{u} := fun j => solidify.obj (K.X j.val.1) ⊗ solidify.obj (Q.X j.val.2)
  change (∐ B) ≅ solidify.obj (∐ A)
  exact Sigma.mapIso (fun j => Functor.Monoidal.μIso solidify (K.X j.val.1) (Q.X j.val.2)) ≪≫
    (PreservesCoproduct.iso solidify A).symm

@[reassoc]
theorem tensorTotalDegreeIso_ι (K Q : ChainComplex CM.Ambient.{u} ℕ)
    (i j n : ℕ) (h : i+j=n) :
    ιMapBifunctor (reflectedComplex K) (reflectedComplex Q) (curriedTensor Solid.{u}) c i j n h ≫
      (tensorTotalDegreeIso K Q n).hom =
    Functor.LaxMonoidal.μ solidify (K.X i) (Q.X j) ≫
      solidify.map (ιMapBifunctor K Q (curriedTensor CM.Ambient.{u}) c i j n h) := by
  let J := {p : ℕ × ℕ // p.1+p.2=n}
  let A : J → CM.Ambient.{u} := fun j => K.X j.val.1 ⊗ Q.X j.val.2
  let B : J → Solid.{u} := fun j => solidify.obj (K.X j.val.1) ⊗ solidify.obj (Q.X j.val.2)
  let p : J := ⟨(i,j),h⟩
  change Sigma.ι B p ≫ (tensorTotalDegreeIso K Q n).hom = _ ≫ solidify.map (Sigma.ι A p)
  change Sigma.ι B p ≫ ((Sigma.mapIso (fun j : J => Functor.Monoidal.μIso solidify (K.X j.val.1) (Q.X j.val.2))) ≪≫ (PreservesCoproduct.iso solidify A).symm).hom = _
  rw [Iso.trans_hom, Sigma.ι_mapIso_hom_assoc, Iso.symm_hom, PreservesCoproduct.inv_hom, ι_comp_sigmaComparison]
  rfl

theorem ambientTensorComplex_relativeAcyclic (K Q : ChainComplex CM.Ambient.{u} ℕ)
    (hK : ∀ n, Projective (K.X n)) (hQ : ∀ n, Projective (Q.X n)) (n : ℕ) :
    SolidifyRelativeAcyclic ((ambientTensorComplex K Q).X n) := by
  let J := {p : ℕ × ℕ // p.1+p.2=n}
  let A : J → CM.Ambient.{u} := fun j => K.X j.val.1 ⊗ Q.X j.val.2
  change SolidifyRelativeAcyclic (∐ A)
  apply relativeAcyclic_iso (Sigma.reindex (Equiv.ulift : ULift.{u+1} J ≃ J) A).symm
  apply relativeAcyclic_coproduct
  intro j
  letI := hK j.down.val.1
  letI := hQ j.down.val.2
  exact ambientProjectiveTensor_relativeAcyclic _ _

theorem solidTensorComplex_projective (K Q : ChainComplex Solid.{u} ℕ)
    (hK : ∀ n, Projective (K.X n)) (hQ : ∀ n, Projective (Q.X n)) (n : ℕ) :
    Projective ((solidTensorComplex K Q).X n) := by
  let J := {p : ℕ × ℕ // p.1+p.2=n}
  let A : J → Solid.{u} := fun j => K.X j.val.1 ⊗ Q.X j.val.2
  change Projective (∐ A)
  apply projective_coproduct A
  intro j
  letI := hK j.val.1
  letI := hQ j.val.2
  exact solidProjectiveTensor_projective _ _

theorem tensorTotalDegreeIso_ιOrZero (K Q : ChainComplex CM.Ambient.{u} ℕ)
    (i j n : ℕ) :
    ιMapBifunctorOrZero (reflectedComplex K) (reflectedComplex Q)
      (curriedTensor Solid.{u}) c i j n ≫ (tensorTotalDegreeIso K Q n).hom =
    Functor.LaxMonoidal.μ solidify (K.X i) (Q.X j) ≫
      solidify.map (ιMapBifunctorOrZero K Q (curriedTensor CM.Ambient.{u}) c i j n) := by
  by_cases h : i+j=n
  · rw [ιMapBifunctorOrZero_eq _ _ _ _ _ _ _ h,
      ιMapBifunctorOrZero_eq _ _ _ _ _ _ _ h, tensorTotalDegreeIso_ι]
  · rw [ιMapBifunctorOrZero_eq_zero _ _ _ _ _ _ _ h,
      ιMapBifunctorOrZero_eq_zero _ _ _ _ _ _ _ h, zero_comp, Functor.map_zero, comp_zero]

theorem tensorTotal_d₁ (K Q : ChainComplex CM.Ambient.{u} ℕ) (i j n : ℕ) :
    d₁ (reflectedComplex K) (reflectedComplex Q) (curriedTensor Solid.{u}) c i j n ≫
      (tensorTotalDegreeIso K Q n).hom =
    Functor.LaxMonoidal.μ solidify (K.X i) (Q.X j) ≫
      solidify.map (d₁ K Q (curriedTensor CM.Ambient.{u}) c i j n) := by
  by_cases h : (ComplexShape.down ℕ).Rel i ((ComplexShape.down ℕ).next i)
  · rw [d₁_eq' _ _ _ _ h, d₁_eq' _ _ _ _ h]
    rw [Linear.units_smul_comp, Category.assoc, tensorTotalDegreeIso_ιOrZero,
      Functor.map_units_smul, Linear.comp_units_smul, Functor.map_comp]
    congr 1
    change (solidify.map (K.d i ((ComplexShape.down ℕ).next i)) ▷ solidify.obj (Q.X j)) ≫
      Functor.LaxMonoidal.μ solidify (K.X ((ComplexShape.down ℕ).next i)) (Q.X j) ≫ _ = _
    rw [Functor.LaxMonoidal.μ_natural_left_assoc]
    rfl
  · rw [d₁_eq_zero _ _ _ _ _ _ _ h, d₁_eq_zero _ _ _ _ _ _ _ h,
      zero_comp, Functor.map_zero, comp_zero]

theorem tensorTotal_d₂ (K Q : ChainComplex CM.Ambient.{u} ℕ) (i j n : ℕ) :
    d₂ (reflectedComplex K) (reflectedComplex Q) (curriedTensor Solid.{u}) c i j n ≫
      (tensorTotalDegreeIso K Q n).hom =
    Functor.LaxMonoidal.μ solidify (K.X i) (Q.X j) ≫
      solidify.map (d₂ K Q (curriedTensor CM.Ambient.{u}) c i j n) := by
  by_cases h : (ComplexShape.down ℕ).Rel j ((ComplexShape.down ℕ).next j)
  · rw [d₂_eq' _ _ _ _ i h, d₂_eq' _ _ _ _ i h]
    rw [Linear.units_smul_comp, Category.assoc, tensorTotalDegreeIso_ιOrZero,
      Functor.map_units_smul, Linear.comp_units_smul, Functor.map_comp]
    congr 1
    change (solidify.obj (K.X i) ◁ solidify.map (Q.d j ((ComplexShape.down ℕ).next j))) ≫
      Functor.LaxMonoidal.μ solidify (K.X i) (Q.X ((ComplexShape.down ℕ).next j)) ≫ _ = _
    rw [Functor.LaxMonoidal.μ_natural_right_assoc]
    rfl
  · rw [d₂_eq_zero _ _ _ _ _ _ _ h, d₂_eq_zero _ _ _ _ _ _ _ h,
      zero_comp, Functor.map_zero, comp_zero]

def tensorTotalIso (K Q : ChainComplex CM.Ambient.{u} ℕ) :
    reflectedTensorComplex K Q ≅ reflectedComplex (ambientTensorComplex K Q) := by
  refine Hom.isoOfComponents (tensorTotalDegreeIso K Q) ?_
  intro n m hnm
  change (tensorTotalDegreeIso K Q n).hom ≫ solidify.map ((ambientTensorComplex K Q).d n m) =
    (reflectedTensorComplex K Q).d n m ≫ (tensorTotalDegreeIso K Q m).hom
  apply mapBifunctor.hom_ext
  intro i j h
  rw [tensorTotalDegreeIso_ι_assoc]
  change Functor.LaxMonoidal.μ solidify (K.X i) (Q.X j) ≫
      solidify.map (ιMapBifunctor K Q (curriedTensor CM.Ambient.{u}) c i j n h) ≫
      solidify.map ((ambientTensorComplex K Q).d n m) = _
  rw [← Functor.map_comp]
  change Functor.LaxMonoidal.μ solidify (K.X i) (Q.X j) ≫
    solidify.map (ιMapBifunctor K Q (curriedTensor CM.Ambient.{u}) c i j n h ≫
      (mapBifunctor K Q (curriedTensor CM.Ambient.{u}) c).d n m) = _
  rw [mapBifunctor.d_eq, Preadditive.comp_add, ι_D₁, ι_D₂,
    Functor.map_add, Preadditive.comp_add]
  change _ = ιMapBifunctor (reflectedComplex K) (reflectedComplex Q)
    (curriedTensor Solid.{u}) c i j n h ≫
      (mapBifunctor (reflectedComplex K) (reflectedComplex Q) (curriedTensor Solid.{u}) c).d n m ≫
      (tensorTotalDegreeIso K Q m).hom
  rw [← Category.assoc, mapBifunctor.d_eq, Preadditive.comp_add, ι_D₁, ι_D₂,
    Preadditive.add_comp, tensorTotal_d₁, tensorTotal_d₂]

#print axioms tensorTotalIso
#print axioms tensorTotalDegreeIso
#print axioms tensorTotalDegreeIso_ι
#print axioms ambientTensorComplex_relativeAcyclic
#print axioms solidTensorComplex_projective
end CM
