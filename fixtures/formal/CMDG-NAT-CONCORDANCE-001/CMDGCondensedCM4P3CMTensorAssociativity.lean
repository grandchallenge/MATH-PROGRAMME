import CMDGCondensedCM4P3CMUniversalDerivedDescent
import Mathlib.Algebra.Homology.Monoidal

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



/-! Associativity of the actual total-complex tensorator. -/

def tensorTotalLeft (P Q R : ChainComplex CM.Ambient.{u} ℕ) :
    solidTensorComplex (reflectedTensorComplex P Q) (reflectedComplex R) ⟶
      reflectedComplex (ambientTensorComplex (ambientTensorComplex P Q) R) :=
  solidTensorMap (tensorTotalIso P Q).hom (𝟙 _) ≫ (tensorTotalIso (ambientTensorComplex P Q) R).hom

def tensorTotalRight (P Q R : ChainComplex CM.Ambient.{u} ℕ) :
    solidTensorComplex (reflectedComplex P) (reflectedTensorComplex Q R) ⟶
      reflectedComplex (ambientTensorComplex P (ambientTensorComplex Q R)) :=
  solidTensorMap (𝟙 _) (tensorTotalIso Q R).hom ≫ (tensorTotalIso P (ambientTensorComplex Q R)).hom

@[reassoc] theorem tensorTotalLeft_ι (P Q R : ChainComplex CM.Ambient.{u} ℕ) (i j k n : ℕ)
    (h : (i+j)+k=n) :
    mapBifunctor₁₂.ι (curriedTensor Solid.{u}) (curriedTensor Solid.{u}) (reflectedComplex P) (reflectedComplex Q)
      (reflectedComplex R) c c i j k n h ≫ (tensorTotalLeft P Q R).f n =
    (Functor.LaxMonoidal.μ solidify (P.X i) (Q.X j) ▷ solidify.obj (R.X k)) ≫
      Functor.LaxMonoidal.μ solidify (P.X i ⊗ Q.X j) (R.X k) ≫
      solidify.map (mapBifunctor₁₂.ι (curriedTensor CM.Ambient.{u}) (curriedTensor CM.Ambient.{u}) P Q R c c i j k n h) := by
  rw [mapBifunctor₁₂.ι_eq (curriedTensor Solid.{u}) (curriedTensor Solid.{u}) _ _ _ c c i j k (i+j) n rfl h,
    mapBifunctor₁₂.ι_eq (curriedTensor CM.Ambient.{u}) (curriedTensor CM.Ambient.{u}) _ _ _ c c i j k (i+j) n rfl h]
  change (ιMapBifunctor (reflectedComplex P) (reflectedComplex Q) (curriedTensor Solid.{u}) c i j (i+j) rfl ▷
      solidify.obj (R.X k)) ≫
    ιMapBifunctor (reflectedTensorComplex P Q) (reflectedComplex R) (curriedTensor Solid.{u}) c (i+j) k n h ≫
      (mapBifunctorMap (tensorTotalIso P Q).hom (𝟙 (reflectedComplex R)) (curriedTensor Solid.{u}) c).f n ≫
      (tensorTotalDegreeIso (ambientTensorComplex P Q) R n).hom = _
  rw [ι_mapBifunctorMap_assoc]
  change _ ≫ ((tensorTotalDegreeIso P Q (i+j)).hom ▷ solidify.obj (R.X k)) ≫
    (solidify.obj ((ambientTensorComplex P Q).X (i+j)) ◁ 𝟙 (solidify.obj (R.X k))) ≫
    ιMapBifunctor (reflectedComplex (ambientTensorComplex P Q)) (reflectedComplex R) (curriedTensor Solid.{u}) c (i+j) k n h ≫
      (tensorTotalDegreeIso (ambientTensorComplex P Q) R n).hom = _
  rw [whiskerLeft_id, Category.id_comp, tensorTotalDegreeIso_ι, ← comp_whiskerRight_assoc,
    tensorTotalDegreeIso_ι, comp_whiskerRight_assoc]
  let a : P.X i ⊗ Q.X j ⟶ (ambientTensorComplex P Q).X (i+j) := ιMapBifunctor P Q (curriedTensor CM.Ambient.{u}) c i j (i+j) rfl
  let b : (ambientTensorComplex P Q).X (i+j) ⊗ R.X k ⟶ (ambientTensorComplex (ambientTensorComplex P Q) R).X n := ιMapBifunctor (ambientTensorComplex P Q) R (curriedTensor CM.Ambient.{u}) c (i+j) k n h
  change (Functor.LaxMonoidal.μ solidify (P.X i) (Q.X j) ▷ solidify.obj (R.X k)) ≫
    (solidify.map a ▷ solidify.obj (R.X k)) ≫ Functor.LaxMonoidal.μ solidify _ _ ≫ solidify.map b =
    (Functor.LaxMonoidal.μ solidify (P.X i) (Q.X j) ▷ solidify.obj (R.X k)) ≫
    Functor.LaxMonoidal.μ solidify _ _ ≫ solidify.map ((a ▷ R.X k) ≫ b)
  rw [Functor.LaxMonoidal.μ_natural_left_assoc, Functor.map_comp]

@[reassoc] theorem tensorTotalRight_ι (P Q R : ChainComplex CM.Ambient.{u} ℕ) (i j k n : ℕ)
    (h : (i+j)+k=n) :
    mapBifunctor₂₃.ι (curriedTensor Solid.{u}) (curriedTensor Solid.{u}) (reflectedComplex P) (reflectedComplex Q)
      (reflectedComplex R) c c c i j k n h ≫ (tensorTotalRight P Q R).f n =
    (solidify.obj (P.X i) ◁ Functor.LaxMonoidal.μ solidify (Q.X j) (R.X k)) ≫
      Functor.LaxMonoidal.μ solidify (P.X i) (Q.X j ⊗ R.X k) ≫
      solidify.map (mapBifunctor₂₃.ι (curriedTensor CM.Ambient.{u}) (curriedTensor CM.Ambient.{u}) P Q R c c c i j k n h) := by
  have h' : i+(j+k)=n := by omega
  rw [mapBifunctor₂₃.ι_eq (curriedTensor Solid.{u}) (curriedTensor Solid.{u}) _ _ _ c c c i j k (j+k) n rfl h',
    mapBifunctor₂₃.ι_eq (curriedTensor CM.Ambient.{u}) (curriedTensor CM.Ambient.{u}) _ _ _ c c c i j k (j+k) n rfl h']
  change (solidify.obj (P.X i) ◁ ιMapBifunctor (reflectedComplex Q) (reflectedComplex R) (curriedTensor Solid.{u}) c j k (j+k) rfl) ≫
    ιMapBifunctor (reflectedComplex P) (reflectedTensorComplex Q R) (curriedTensor Solid.{u}) c i (j+k) n h' ≫
      (mapBifunctorMap (𝟙 (reflectedComplex P)) (tensorTotalIso Q R).hom (curriedTensor Solid.{u}) c).f n ≫
      (tensorTotalDegreeIso P (ambientTensorComplex Q R) n).hom = _
  rw [ι_mapBifunctorMap_assoc]
  change _ ≫ (𝟙 (solidify.obj (P.X i)) ▷ (reflectedTensorComplex Q R).X (j+k)) ≫
    (solidify.obj (P.X i) ◁ (tensorTotalDegreeIso Q R (j+k)).hom) ≫
    ιMapBifunctor (reflectedComplex P) (reflectedComplex (ambientTensorComplex Q R)) (curriedTensor Solid.{u}) c i (j+k) n h' ≫
      (tensorTotalDegreeIso P (ambientTensorComplex Q R) n).hom = _
  rw [id_whiskerRight, Category.id_comp, tensorTotalDegreeIso_ι, ← whiskerLeft_comp_assoc,
    tensorTotalDegreeIso_ι, whiskerLeft_comp_assoc]
  let a : Q.X j ⊗ R.X k ⟶ (ambientTensorComplex Q R).X (j+k) := ιMapBifunctor Q R (curriedTensor CM.Ambient.{u}) c j k (j+k) rfl
  let b : P.X i ⊗ (ambientTensorComplex Q R).X (j+k) ⟶ (ambientTensorComplex P (ambientTensorComplex Q R)).X n := ιMapBifunctor P (ambientTensorComplex Q R) (curriedTensor CM.Ambient.{u}) c i (j+k) n h'
  change (solidify.obj (P.X i) ◁ Functor.LaxMonoidal.μ solidify (Q.X j) (R.X k)) ≫
    (solidify.obj (P.X i) ◁ solidify.map a) ≫ Functor.LaxMonoidal.μ solidify _ _ ≫ solidify.map b =
    (solidify.obj (P.X i) ◁ Functor.LaxMonoidal.μ solidify (Q.X j) (R.X k)) ≫
    Functor.LaxMonoidal.μ solidify _ _ ≫ solidify.map ((P.X i ◁ a) ≫ b)
  rw [Functor.LaxMonoidal.μ_natural_right_assoc, Functor.map_comp]

theorem tensorTotalIso_associativity (P Q R : ChainComplex CM.Ambient.{u} ℕ) :
    tensorTotalLeft P Q R ≫ reflectedMap (HomologicalComplex.associator P Q R).hom =
    (HomologicalComplex.associator (reflectedComplex P) (reflectedComplex Q) (reflectedComplex R)).hom ≫
      tensorTotalRight P Q R := by
  apply Hom.ext
  funext n
  apply mapBifunctor₁₂.hom_ext (K₁ := reflectedComplex P) (K₂ := reflectedComplex Q)
    (K₃ := reflectedComplex R) (F₁₂ := (curriedTensor Solid.{u})) (G := (curriedTensor Solid.{u})) (c₁₂ := c) (c₄ := c)
  intro i j k h
  change _ ≫ (tensorTotalLeft P Q R).f n ≫
    solidify.map ((HomologicalComplex.associator P Q R).hom.f n) =
      _ ≫ (HomologicalComplex.associator (reflectedComplex P) (reflectedComplex Q) (reflectedComplex R)).hom.f n ≫
        (tensorTotalRight P Q R).f n
  have ha := ι_mapBifunctorAssociatorX_hom (curriedAssociatorNatIso CM.Ambient.{u}) P Q R c c c i j k n h
  have hs := ι_mapBifunctorAssociatorX_hom_assoc (curriedAssociatorNatIso Solid.{u}) (reflectedComplex P) (reflectedComplex Q) (reflectedComplex R) c c c i j k n h ((tensorTotalRight P Q R).f n)
  rw [tensorTotalLeft_ι_assoc, ← Functor.map_comp]
  change _ ≫ _ ≫ solidify.map (_ ≫ (mapBifunctorAssociatorX (curriedAssociatorNatIso CM.Ambient.{u}) P Q R c c c n).hom) = _
  rw [ha]
  change _ = _ ≫ (mapBifunctorAssociatorX (curriedAssociatorNatIso Solid.{u}) (reflectedComplex P) (reflectedComplex Q) (reflectedComplex R) c c c n).hom ≫ _
  rw [hs, tensorTotalRight_ι]
  change _ ≫ _ ≫ solidify.map ((α_ (P.X i) (Q.X j) (R.X k)).hom ≫ _) =
    (α_ (solidify.obj (P.X i)) (solidify.obj (Q.X j)) (solidify.obj (R.X k))).hom ≫ _
  rw [Functor.map_comp, Functor.LaxMonoidal.associativity_assoc]

#print axioms tensorTotalIso_associativity
end CM
