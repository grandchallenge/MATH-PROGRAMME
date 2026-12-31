import CMDGCondensedCM4P3CMTensorAssociativity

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




/-! Intermediate replacements become homotopy equivalences after reflection. -/
theorem reflectedIntermediate_projective (P Q : ChainComplex CM.Ambient.{u} ℕ)
    (hP : ∀ n, Projective (P.X n)) (hQ : ∀ n, Projective (Q.X n)) (n : ℕ) :
    Projective ((reflectedComplex (ambientTensorComplex P Q)).X n) :=
  Projective.of_iso ((HomologicalComplex.eval Solid.{u} c n).mapIso (tensorTotalIso P Q))
    (reflectedTensorComplex_projective P Q hP hQ n)

theorem reflectedIntermediate_quasiIso {P Q U : ChainComplex CM.Ambient.{u} ℕ}
    (f : U ⟶ ambientTensorComplex P Q) [Epi f] (hf : QuasiIso f)
    (hP : ∀ n, Projective (P.X n)) (hQ : ∀ n, Projective (Q.X n))
    (hU : ∀ n, Projective (U.X n)) : QuasiIso (reflectedMap f) :=
  solidify_projectiveReplacement_quasiIso f hf hU (ambientTensorComplex_relativeAcyclic P Q hP hQ)

theorem reflectedIntermediateTensor_left {P Q U R : ChainComplex CM.Ambient.{u} ℕ}
    (f : U ⟶ ambientTensorComplex P Q) [Epi f] (hf : QuasiIso f)
    (hP : ∀ n, Projective (P.X n)) (hQ : ∀ n, Projective (Q.X n))
    (hU : ∀ n, Projective (U.X n)) (hR : ∀ n, Projective (R.X n)) :
    QuasiIso (reflectedMap (ambientTensorMap f (𝟙 R))) := by
  letI := reflectedComplex_projective U hU
  letI := reflectedComplex_projective R hR
  letI := reflectedIntermediate_projective P Q hP hQ
  haveI : QuasiIso (solidTensorMap (reflectedMap f) (reflectedMap (𝟙 R))) :=
    tensorMap_quasiIso_of_projective (curriedTensor Solid.{u}) _ _
      (reflectedIntermediate_quasiIso f hf hP hQ hU)
      (by exact reflectedMap_quasiIso_projective (𝟙 R) inferInstance hR hR)
  have h := tensorTotalIso_natural f (𝟙 R)
  letI : QuasiIso (solidTensorMap (reflectedMap f) (reflectedMap (𝟙 R)) ≫
      (tensorTotalIso (ambientTensorComplex P Q) R).hom) := inferInstance
  haveI : QuasiIso ((tensorTotalIso U R).hom ≫ reflectedMap (ambientTensorMap f (𝟙 R))) := by
    rw [← h]
    infer_instance
  exact quasiIso_of_comp_left (tensorTotalIso U R).hom _

theorem reflectedIntermediateTensor_right {P Q U R : ChainComplex CM.Ambient.{u} ℕ}
    (f : U ⟶ ambientTensorComplex P Q) [Epi f] (hf : QuasiIso f)
    (hP : ∀ n, Projective (P.X n)) (hQ : ∀ n, Projective (Q.X n))
    (hU : ∀ n, Projective (U.X n)) (hR : ∀ n, Projective (R.X n)) :
    QuasiIso (reflectedMap (ambientTensorMap (𝟙 R) f)) := by
  letI := reflectedComplex_projective U hU
  letI := reflectedComplex_projective R hR
  letI := reflectedIntermediate_projective P Q hP hQ
  haveI : QuasiIso (solidTensorMap (reflectedMap (𝟙 R)) (reflectedMap f)) :=
    tensorMap_quasiIso_of_projective (curriedTensor Solid.{u}) _ _
      (by exact reflectedMap_quasiIso_projective (𝟙 R) inferInstance hR hR)
      (reflectedIntermediate_quasiIso f hf hP hQ hU)
  have h := tensorTotalIso_natural (𝟙 R) f
  letI : QuasiIso (solidTensorMap (reflectedMap (𝟙 R)) (reflectedMap f) ≫
      (tensorTotalIso R (ambientTensorComplex P Q)).hom) := inferInstance
  haveI : QuasiIso ((tensorTotalIso R U).hom ≫ reflectedMap (ambientTensorMap (𝟙 R) f)) := by
    rw [← h]
    infer_instance
  exact quasiIso_of_comp_left (tensorTotalIso R U).hom _

#print axioms reflectedIntermediateTensor_left
#print axioms reflectedIntermediateTensor_right
end CM
