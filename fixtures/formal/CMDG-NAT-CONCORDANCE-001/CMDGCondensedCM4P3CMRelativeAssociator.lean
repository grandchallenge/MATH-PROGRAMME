import CMDGCondensedCM4P3CMRelativeTensorCoherence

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





/-! The reflected roof through intermediate projective replacements
has the prescribed solid associator as its comparison. -/

private theorem reflectedMap_identity (P : ChainComplex CM.Ambient.{u} ℕ) :
    reflectedMap (𝟙 P) = 𝟙 (reflectedComplex P) :=
  (solidify.mapHomologicalComplex c).map_id P

private theorem solidTensorMap_comp'
    {P Q R U V W : ChainComplex Solid.{u} ℕ}
    (f : P ⟶ Q) (g : Q ⟶ R) (a : U ⟶ V) (b : V ⟶ W) :
    solidTensorMap (f ≫ g) (a ≫ b) =
      solidTensorMap f a ≫ solidTensorMap g b :=
  tensorMap_comp (curriedTensor Solid.{u}) f g a b

private theorem replacementComparison_cancel {P Q U : ChainComplex CM.Ambient.{u} ℕ}
    (f : U ⟶ ambientTensorComplex P Q) :
    derivedTensorReplacementComparison f ≫ (tensorTotalIso P Q).hom = reflectedMap f := by
  unfold derivedTensorReplacementComparison
  simp only [Category.assoc, Iso.inv_hom_id, Category.comp_id]
  rfl

theorem relativeAssociator_left {P Q R U : ChainComplex CM.Ambient.{u} ℕ}
    (f : U ⟶ ambientTensorComplex P Q) :
    solidTensorMap (derivedTensorReplacementComparison f) (𝟙 (reflectedComplex R)) ≫
      (HomologicalComplex.associator (reflectedComplex P) (reflectedComplex Q) (reflectedComplex R)).hom ≫
      tensorTotalRight P Q R =
    (tensorTotalIso U R).hom ≫ reflectedMap (ambientTensorMap f (𝟙 R)) ≫
      reflectedMap (HomologicalComplex.associator P Q R).hom := by
  rw [← tensorTotalIso_associativity]
  unfold tensorTotalLeft
  rw [← Category.assoc, ← Category.assoc,
    ← solidTensorMap_comp', Category.id_comp]
  rw [replacementComparison_cancel]
  rw [← reflectedMap_identity R, tensorTotalIso_natural f (𝟙 R), Category.assoc]

theorem relativeAssociator_right {P Q R V : ChainComplex CM.Ambient.{u} ℕ}
    (g : V ⟶ ambientTensorComplex Q R) :
    solidTensorMap (𝟙 (reflectedComplex P)) (derivedTensorReplacementComparison g) ≫
      tensorTotalRight P Q R =
    (tensorTotalIso P V).hom ≫ reflectedMap (ambientTensorMap (𝟙 P) g) := by
  unfold tensorTotalRight
  rw [← Category.assoc, ← solidTensorMap_comp', Category.id_comp]
  rw [replacementComparison_cancel, ← reflectedMap_identity P, tensorTotalIso_natural]

def modelMapInv {C : Type*} [Category* C] [Abelian C] [HasDerivedCategory C]
    {P Q : ChainComplex C ℕ} (f : P ⟶ Q) (hf : QuasiIso f) :
    modelObj Q ⟶ modelObj P :=
  letI : IsIso (modelMap f) := projectiveModelLocalization_isIso f hf
  inv (modelMap f)

theorem relativeAssociator_solidRight_quasiIso
    {P Q R V : ChainComplex CM.Ambient.{u} ℕ}
    (g : V ⟶ ambientTensorComplex Q R) [Epi g] (hg : QuasiIso g)
    (hP : ∀ n, Projective (P.X n)) (hQ : ∀ n, Projective (Q.X n))
    (hR : ∀ n, Projective (R.X n)) (hV : ∀ n, Projective (V.X n)) :
    QuasiIso (solidTensorMap (𝟙 (reflectedComplex P)) (derivedTensorReplacementComparison g)) := by
  letI := reflectedComplex_projective P hP
  letI := reflectedComplex_projective V hV
  letI := reflectedTensorComplex_projective Q R hQ hR
  exact tensorMap_quasiIso_of_projective (curriedTensor Solid.{u}) _ _ inferInstance
    (derivedTensorReplacementComparison_quasiIso g hg hQ hR hV)

theorem relativeAssociator_ambientRight_quasiIso
    {P Q R V : ChainComplex CM.Ambient.{u} ℕ}
    (g : V ⟶ ambientTensorComplex Q R) [Epi g] (hg : QuasiIso g)
    (hP : ∀ n, Projective (P.X n)) (hQ : ∀ n, Projective (Q.X n))
    (hR : ∀ n, Projective (R.X n)) (hV : ∀ n, Projective (V.X n)) :
    QuasiIso ((tensorTotalIso P V).hom ≫ reflectedMap (ambientTensorMap (𝟙 P) g)) := by
  letI := reflectedIntermediateTensor_right g hg hQ hR hV hP
  infer_instance

theorem relativeAssociator_roof [HasDerivedCategory Solid.{u}]
    {P Q R U V : ChainComplex CM.Ambient.{u} ℕ}
    (f : U ⟶ ambientTensorComplex P Q) (g : V ⟶ ambientTensorComplex Q R)
    [Epi g] (hg : QuasiIso g)
    (hP : ∀ n, Projective (P.X n)) (hQ : ∀ n, Projective (Q.X n))
    (hR : ∀ n, Projective (R.X n)) (hV : ∀ n, Projective (V.X n)) :
    modelMap (solidTensorMap (derivedTensorReplacementComparison f) (𝟙 (reflectedComplex R)) ≫
      (HomologicalComplex.associator (reflectedComplex P) (reflectedComplex Q) (reflectedComplex R)).hom) ≫
      modelMapInv (solidTensorMap (𝟙 (reflectedComplex P)) (derivedTensorReplacementComparison g))
        (relativeAssociator_solidRight_quasiIso g hg hP hQ hR hV) =
    modelMap ((tensorTotalIso U R).hom ≫ reflectedMap (ambientTensorMap f (𝟙 R)) ≫
      reflectedMap (HomologicalComplex.associator P Q R).hom) ≫
      modelMapInv ((tensorTotalIso P V).hom ≫ reflectedMap (ambientTensorMap (𝟙 P) g))
        (relativeAssociator_ambientRight_quasiIso g hg hP hQ hR hV) := by
  let a := modelMap (solidTensorMap (derivedTensorReplacementComparison f) (𝟙 (reflectedComplex R)) ≫
    (HomologicalComplex.associator (reflectedComplex P) (reflectedComplex Q) (reflectedComplex R)).hom)
  let b := modelMap (solidTensorMap (𝟙 (reflectedComplex P)) (derivedTensorReplacementComparison g))
  let t := modelMap (tensorTotalRight P Q R)
  let x := modelMap ((tensorTotalIso U R).hom ≫ reflectedMap (ambientTensorMap f (𝟙 R)) ≫
    reflectedMap (HomologicalComplex.associator P Q R).hom)
  let y := modelMap ((tensorTotalIso P V).hom ≫ reflectedMap (ambientTensorMap (𝟙 P) g))
  have hx : a ≫ t = x := by
    dsimp only [a,t,x]
    rw [← modelMap_comp, Category.assoc, relativeAssociator_left]
  have hy : b ≫ t = y := by
    dsimp only [b,t,y]
    rw [← modelMap_comp, relativeAssociator_right]
  haveI : QuasiIso (reflectedMap (ambientTensorMap (𝟙 P) g)) :=
    reflectedIntermediateTensor_right g hg hQ hR hV hP
  letI : IsIso y := projectiveModelLocalization_isIso _ inferInstance
  letI := reflectedComplex_projective P hP
  letI := reflectedComplex_projective V hV
  letI := reflectedTensorComplex_projective Q R hQ hR
  have hb : QuasiIso (solidTensorMap (𝟙 (reflectedComplex P)) (derivedTensorReplacementComparison g)) :=
    tensorMap_quasiIso_of_projective (curriedTensor Solid.{u}) _ _ inferInstance
      (derivedTensorReplacementComparison_quasiIso g hg hQ hR hV)
  letI : IsIso b := projectiveModelLocalization_isIso _ hb
  change a ≫ inv b = x ≫ inv y
  apply (cancel_mono y).1
  calc
    (a ≫ inv b) ≫ y = a ≫ inv b ≫ b ≫ t := by rw [← hy, Category.assoc]
    _ = a ≫ t := by rw [IsIso.inv_hom_id_assoc]
    _ = x := hx
    _ = (x ≫ inv y) ≫ y := by simp

#print axioms relativeAssociator_roof
#print axioms relativeAssociator_left
#print axioms relativeAssociator_right
end CM
