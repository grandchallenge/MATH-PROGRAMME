import CMDGCondensedCM4P3CMTensorAssociativity
import CMDGCondensedCM4P3DerivedCM5R0ProbeTensorExact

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





/-! The actual ambient projectives are flat. A free condensed
module on the underlying condensed set surjects onto every object. -/
open RealProductProjection in
theorem ambientProjective_freeRetract (A : CM.Ambient.{u}) [Projective A] :
    ∃ (P : SetPsh.{u}) (s : A ⟶ FFree.obj P) (r : FFree.obj P ⟶ A), s ≫ r = 𝟙 A := by
  let D := Condensed.freeForgetAdjunction Coeff.{u}
  let P := ((Condensed.forget Coeff.{u}).obj A).obj
  let r := D.counit.app A
  haveI : (Condensed.forget Coeff.{u}).Faithful := inferInstanceAs
    (sheafCompose _ (CategoryTheory.forget (ModuleCat.{u+1} Coeff.{u}))).Faithful
  letI : Epi r := D.counit_epi_of_R_faithful A
  obtain ⟨s,hs⟩ := Projective.factors (𝟙 A) r
  exact ⟨P,s,r,hs⟩

theorem tensorLeft_retract_preservesMono {C : Type*} [Category* C] [MonoidalCategory C]
    {A B : C} (s : A ⟶ B) (r : B ⟶ A) (h : s ≫ r = 𝟙 A)
    [(tensorLeft B).PreservesMonomorphisms] : (tensorLeft A).PreservesMonomorphisms where
  preserves {X Y} f hf := by
    haveI : Mono (B ◁ f) := inferInstanceAs (Mono ((tensorLeft B).map f))
    constructor
    intro Z a b hab
    change a ≫ (A ◁ f) = b ≫ (A ◁ f) at hab
    have e : a ≫ (s ▷ X) = b ≫ (s ▷ X) := by
      apply (cancel_mono (B ◁ f)).1
      simpa only [Category.assoc, whisker_exchange] using
        congrArg (fun t => t ≫ (s ▷ Y)) hab
    have hh := congrArg (fun t => t ≫ (r ▷ X)) e
    simp only [Category.assoc, ← comp_whiskerRight, h, id_whiskerRight] at hh
    change a ≫ 𝟙 (A ⊗ X) = b ≫ 𝟙 (A ⊗ X) at hh
    exact (cancel_mono (𝟙 (A ⊗ X))).1 hh

theorem ambientProjective_tensorLeft_mono (A : CM.Ambient.{u}) [Projective A] :
    (tensorLeft A).PreservesMonomorphisms := by
  obtain ⟨P,s,r,h⟩ := ambientProjective_freeRetract A
  letI := tensorFree_preservesFiniteLimits P
  exact tensorLeft_retract_preservesMono s r h

theorem ambientProjective_flat (A : CM.Ambient.{u}) [Projective A] :
    PreservesFiniteLimits (tensorLeft A) := by
  letI := ambientProjective_tensorLeft_mono A
  letI : (tensorLeft A).PreservesHomology :=
    Functor.preservesHomology_of_preservesMonos_and_cokernels (tensorLeft A)
  apply (Functor.preservesFiniteLimits_iff_forall_exact_map_and_mono _).2
  intro S hS
  letI := hS.mono_f
  exact ⟨hS.exact.map _, inferInstance⟩

#print axioms ambientProjective_freeRetract
#print axioms ambientProjective_flat
end CM
