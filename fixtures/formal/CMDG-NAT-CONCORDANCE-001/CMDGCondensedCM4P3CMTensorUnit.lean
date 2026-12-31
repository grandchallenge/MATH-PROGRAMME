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





/-! The chain-level unit comparison is the ordinary monoidal unit in degree zero. -/
def tensorUnitComparison :
    HomologicalComplex.tensorUnit Solid.{u} c ≅
      reflectedComplex (HomologicalComplex.tensorUnit CM.Ambient.{u} c) :=
  (single Solid.{u} c 0).mapIso (Functor.Monoidal.εIso solidify) ≪≫
    ((singleMapHomologicalComplex solidify c 0).app (𝟙_ CM.Ambient.{u})).symm

theorem tensorUnitComparison_f_zero :
    tensorUnitComparison.{u}.hom.f 0 =
      (singleObjXSelf c 0 (𝟙_ Solid.{u})).hom ≫
      Functor.LaxMonoidal.ε solidify ≫
      solidify.map (singleObjXSelf c 0 (𝟙_ CM.Ambient.{u})).inv := by
  change ((single Solid.{u} c 0).map (Functor.LaxMonoidal.ε solidify)).f 0 ≫
    ((singleMapHomologicalComplex solidify c 0).inv.app (𝟙_ CM.Ambient.{u})).f 0 = _
  rw [single_map_f_self, singleMapHomologicalComplex_inv_app_self]
  simp only [Category.assoc, Iso.inv_hom_id_assoc]

theorem tensorTotalIso_leftUnit (P : ChainComplex CM.Ambient.{u} ℕ) :
    (HomologicalComplex.leftUnitor (reflectedComplex P)).hom =
    solidTensorMap tensorUnitComparison.hom (𝟙 (reflectedComplex P)) ≫
      (tensorTotalIso (HomologicalComplex.tensorUnit CM.Ambient.{u} c) P).hom ≫
        reflectedMap (HomologicalComplex.leftUnitor P).hom := by
  apply (cancel_epi (HomologicalComplex.leftUnitor (reflectedComplex P)).inv).1
  rw [Iso.inv_hom_id]
  apply Hom.ext
  funext n
  change 𝟙 (solidify.obj (P.X n)) =
    (HomologicalComplex.leftUnitor (reflectedComplex P)).inv.f n ≫
    (solidTensorMap tensorUnitComparison.hom (𝟙 (reflectedComplex P))).f n ≫
    (tensorTotalDegreeIso (HomologicalComplex.tensorUnit CM.Ambient.{u} c) P n).hom ≫
    solidify.map ((HomologicalComplex.leftUnitor P).hom.f n)
  change 𝟙 (solidify.obj (P.X n)) =
    (leftUnitor' (reflectedComplex P)).inv n ≫ _
  rw [leftUnitor'_inv]
  simp only [Category.assoc]
  rw [show ιTensorObj (HomologicalComplex.tensorUnit Solid.{u} c) (reflectedComplex P) 0 n n (zero_add n) =
    ιMapBifunctor (HomologicalComplex.tensorUnit Solid.{u} c) (reflectedComplex P) (curriedTensor Solid.{u}) c 0 n n (zero_add n) from rfl]
  change _ = _ ≫ _ ≫ _ ≫
    (mapBifunctorMap tensorUnitComparison.hom (𝟙 (reflectedComplex P)) (curriedTensor Solid.{u}) c).f n ≫ _ ≫ _
  rw [ι_mapBifunctorMap_assoc, tensorTotalDegreeIso_ι_assoc]
  let X := P.X n
  let a := (singleObjXSelf c 0 (𝟙_ CM.Ambient.{u})).inv
  let b := ιMapBifunctor (HomologicalComplex.tensorUnit CM.Ambient.{u} c) P (curriedTensor CM.Ambient.{u}) c 0 n n (zero_add n)
  let l := (HomologicalComplex.leftUnitor P).hom.f n
  change 𝟙 (solidify.obj X) = (λ_ (solidify.obj X)).inv ≫
    ((singleObjXSelf c 0 (𝟙_ Solid.{u})).inv ▷ solidify.obj X) ≫
    (tensorUnitComparison.hom.f 0 ▷ solidify.obj X) ≫
    (solidify.obj ((HomologicalComplex.tensorUnit CM.Ambient.{u} c).X 0) ◁ 𝟙 (solidify.obj X)) ≫
    Functor.LaxMonoidal.μ solidify _ X ≫ solidify.map b ≫ solidify.map l
  let t : (HomologicalComplex.tensorUnit Solid.{u} c).X 0 ⟶ solidify.obj ((HomologicalComplex.tensorUnit CM.Ambient.{u} c).X 0) := tensorUnitComparison.hom.f 0
  change _ = (λ_ (solidify.obj X)).inv ≫
    ((singleObjXSelf c 0 (𝟙_ Solid.{u})).inv ▷ solidify.obj X) ≫
    (t ▷ solidify.obj X) ≫
    (solidify.obj ((HomologicalComplex.tensorUnit CM.Ambient.{u} c).X 0) ◁ 𝟙 (solidify.obj X)) ≫
    Functor.LaxMonoidal.μ solidify _ X ≫ solidify.map b ≫ solidify.map l
  rw [whiskerLeft_id, Category.id_comp, ← comp_whiskerRight_assoc]
  have ht : t = (singleObjXSelf c 0 (𝟙_ Solid.{u})).hom ≫ Functor.LaxMonoidal.ε solidify ≫ solidify.map a :=
    tensorUnitComparison_f_zero
  rw [ht, Iso.inv_hom_id_assoc, comp_whiskerRight_assoc]
  change _ = _ ≫ _ ≫ (solidify.map a ▷ solidify.obj X) ≫
    Functor.LaxMonoidal.μ solidify _ X ≫ solidify.map b ≫ solidify.map l
  rw [Functor.LaxMonoidal.μ_natural_left_assoc, ← Functor.map_comp, ← Functor.map_comp]
  have h : (λ_ X).inv ≫ (a ▷ X) ≫ b ≫ l = 𝟙 X := by
    have hh := congrArg (fun f => Hom.f f n) (HomologicalComplex.leftUnitor P).inv_hom_id
    change (leftUnitor' P).inv n ≫ l = 𝟙 X at hh
    rw [leftUnitor'_inv] at hh
    simpa only [Category.assoc] using hh
  have hl : (a ▷ X) ≫ b ≫ l = (λ_ X).hom := by
    apply (cancel_epi (λ_ X).inv).1
    rw [Iso.inv_hom_id]
    exact h
  rw [hl]
  rw [← Functor.LaxMonoidal.left_unitality, Iso.inv_hom_id]

theorem tensorTotalIso_rightUnit (P : ChainComplex CM.Ambient.{u} ℕ) :
    (HomologicalComplex.rightUnitor (reflectedComplex P)).hom =
    solidTensorMap (𝟙 (reflectedComplex P)) tensorUnitComparison.hom ≫
      (tensorTotalIso P (HomologicalComplex.tensorUnit CM.Ambient.{u} c)).hom ≫
        reflectedMap (HomologicalComplex.rightUnitor P).hom := by
  apply (cancel_epi (HomologicalComplex.rightUnitor (reflectedComplex P)).inv).1
  rw [Iso.inv_hom_id]
  apply Hom.ext
  funext n
  change 𝟙 (solidify.obj (P.X n)) =
    (HomologicalComplex.rightUnitor (reflectedComplex P)).inv.f n ≫
    (solidTensorMap (𝟙 (reflectedComplex P)) tensorUnitComparison.hom).f n ≫
    (tensorTotalDegreeIso P (HomologicalComplex.tensorUnit CM.Ambient.{u} c) n).hom ≫
    solidify.map ((HomologicalComplex.rightUnitor P).hom.f n)
  change 𝟙 (solidify.obj (P.X n)) =
    (rightUnitor' (reflectedComplex P)).inv n ≫ _
  rw [rightUnitor'_inv]
  simp only [Category.assoc]
  rw [show ιTensorObj (reflectedComplex P) (HomologicalComplex.tensorUnit Solid.{u} c) n 0 n (add_zero n) =
    ιMapBifunctor (reflectedComplex P) (HomologicalComplex.tensorUnit Solid.{u} c) (curriedTensor Solid.{u}) c n 0 n (add_zero n) from rfl]
  change _ = _ ≫ _ ≫ _ ≫
    (mapBifunctorMap (𝟙 (reflectedComplex P)) tensorUnitComparison.hom (curriedTensor Solid.{u}) c).f n ≫ _ ≫ _
  rw [ι_mapBifunctorMap_assoc, tensorTotalDegreeIso_ι_assoc]
  let X := P.X n
  let a := (singleObjXSelf c 0 (𝟙_ CM.Ambient.{u})).inv
  let b := ιMapBifunctor P (HomologicalComplex.tensorUnit CM.Ambient.{u} c) (curriedTensor CM.Ambient.{u}) c n 0 n (add_zero n)
  let l := (HomologicalComplex.rightUnitor P).hom.f n
  change 𝟙 (solidify.obj X) = (ρ_ (solidify.obj X)).inv ≫
    (solidify.obj X ◁ (singleObjXSelf c 0 (𝟙_ Solid.{u})).inv) ≫
    (𝟙 (solidify.obj X) ▷ (HomologicalComplex.tensorUnit Solid.{u} c).X 0) ≫
    (solidify.obj X ◁ tensorUnitComparison.hom.f 0) ≫
    Functor.LaxMonoidal.μ solidify X _ ≫ solidify.map b ≫ solidify.map l
  let t : (HomologicalComplex.tensorUnit Solid.{u} c).X 0 ⟶ solidify.obj ((HomologicalComplex.tensorUnit CM.Ambient.{u} c).X 0) := tensorUnitComparison.hom.f 0
  change _ = (ρ_ (solidify.obj X)).inv ≫
    (solidify.obj X ◁ (singleObjXSelf c 0 (𝟙_ Solid.{u})).inv) ≫
    (𝟙 (solidify.obj X) ▷ (HomologicalComplex.tensorUnit Solid.{u} c).X 0) ≫
    (solidify.obj X ◁ t) ≫
    Functor.LaxMonoidal.μ solidify X _ ≫ solidify.map b ≫ solidify.map l
  rw [id_whiskerRight, Category.id_comp, ← whiskerLeft_comp_assoc]
  have ht : t = (singleObjXSelf c 0 (𝟙_ Solid.{u})).hom ≫ Functor.LaxMonoidal.ε solidify ≫ solidify.map a :=
    tensorUnitComparison_f_zero
  rw [ht, Iso.inv_hom_id_assoc, whiskerLeft_comp_assoc]
  change _ = _ ≫ _ ≫ (solidify.obj X ◁ solidify.map a) ≫
    Functor.LaxMonoidal.μ solidify X _ ≫ solidify.map b ≫ solidify.map l
  rw [Functor.LaxMonoidal.μ_natural_right_assoc, ← Functor.map_comp, ← Functor.map_comp]
  have h : (ρ_ X).inv ≫ (X ◁ a) ≫ b ≫ l = 𝟙 X := by
    have hh := congrArg (fun f => Hom.f f n) (HomologicalComplex.rightUnitor P).inv_hom_id
    change (rightUnitor' P).inv n ≫ l = 𝟙 X at hh
    rw [rightUnitor'_inv] at hh
    simpa only [Category.assoc] using hh
  have hl : (X ◁ a) ≫ b ≫ l = (ρ_ X).hom := by
    apply (cancel_epi (ρ_ X).inv).1
    rw [Iso.inv_hom_id]
    exact h
  rw [hl]
  rw [← Functor.LaxMonoidal.right_unitality, Iso.inv_hom_id]

#print axioms tensorTotalIso_leftUnit
#print axioms tensorTotalIso_rightUnit
end CM
