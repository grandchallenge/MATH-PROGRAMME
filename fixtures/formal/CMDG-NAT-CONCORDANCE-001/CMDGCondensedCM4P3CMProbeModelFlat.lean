import CMDGCondensedCM4P3CMProbeModels

noncomputable section
set_option backward.isDefEq.respectTransparency false
set_option maxHeartbeats 200000
open CategoryTheory Limits MonoidalCategory MonoidalClosed Opposite HomologicalComplex
open CMDG.CondensedCM5R0
open CMDG.CondensedCM5R0.BreenDeligneProbe
universe u
namespace CM
local instance : solidObjects.{u}.IsClosedUnderCokernels := solid_cokernels_unconditional
local instance : MonoidalCategory Solid.{u} := solidMonoidalCategory
local instance : SymmetricCategory Solid.{u} := solidSymmetricCategory
local instance : MonoidalClosed Solid.{u} := solidMonoidalClosed

theorem probeModel_coproduct_small {J : Type} (A : J → CM.Ambient.{u})
    (hA : ∀ j, probeModel (A j)) : probeModel (∐ A) := by
  apply probeModel_iso (Sigma.reindex (Equiv.ulift : ULift.{u+1} J ≃ J) A)
  exact probeModel_coproduct (fun j : ULift.{u+1} J => A j.down) (fun j => hA j.down)

theorem probeModel_biprod {A B : CM.Ambient.{u}} (hA : probeModel A) (hB : probeModel B) :
    probeModel (A ⊞ B) := by
  apply probeModel_iso (biprod.isoCoprod A B).symm
  let V : WalkingPair → CM.Ambient.{u} := fun j => WalkingPair.casesOn j A B
  have h : probeModel (∐ V) := probeModel_coproduct_small V (by intro j; cases j <;> assumption)
  let i : (∐ V) ≅ A ⨿ B :=
    { hom := Sigma.desc (fun j => by cases j; exact coprod.inl; exact coprod.inr)
      inv := coprod.desc (Sigma.ι V WalkingPair.left) (Sigma.ι V WalkingPair.right)
      hom_inv_id := by
        apply Sigma.hom_ext
        intro j
        cases j <;> simp [V]
      inv_hom_id := by apply coprod.hom_ext <;> simp [V] }
  exact probeModel_iso i h

open RealProductProjection in
def pointProbeSetIso : probeSet (Profinite.of (PUnit : Type u)) ≅ oneSet.{u} :=
  NatIso.ofComponents (fun T => Equiv.toIso {
    toFun := fun _ => PUnit.unit
    invFun := fun _ => ⟨CompHausLike.ofHom _ (⟨fun _ => PUnit.unit,continuous_const⟩ : C(T.unop,PUnit))⟩
    left_inv := by
      intro x
      apply ULift.ext
      apply ConcreteCategory.hom_ext
      intro t
      change PUnit.unit = (x.down.hom.hom t : PUnit)
      exact Subsingleton.elim _ _
    right_inv := by intro x; change PUnit.unit = (x : PUnit); exact Subsingleton.elim _ _ }) (by
      intro X Y f
      apply ConcreteCategory.hom_ext
      intro x
      change PUnit.unit = PUnit.unit
      rfl)

def probeUnitIso : F (Profinite.of (PUnit : Type u)) ≅ (𝟙_ CM.Ambient.{u}) :=
  FFree.mapIso pointProbeSetIso ≪≫ moduleSheafification.mapIso scalarFreeIso.symm ≪≫
    (Functor.Monoidal.εIso moduleSheafification).symm

theorem ambientUnit_projective : Projective (𝟙_ CM.Ambient.{u}) :=
  Projective.of_iso probeUnitIso (freeStonean_projective (Stonean.of (PUnit : Type u)))

theorem solidUnit_projective : Projective (𝟙_ Solid.{u}) :=
  Projective.of_iso (Functor.Monoidal.εIso solidify).symm
    (probeModel_reflect_projective (probeModel_projective _ ambientUnit_projective))

theorem probeSum_tensor_shortExact {J : Type (u+1)} (U : J → Profinite.{u})
    (S : ShortComplex CM.Ambient.{u}) (hS : S.ShortExact) :
    (S.map (tensorLeft (∐ fun j => F (U j)))).ShortExact := by
  let A : J → CM.Ambient.{u} := fun j => F (U j)
  let D : J → ShortComplex CM.Ambient.{u} := fun j => S.map (tensorLeft (A j))
  have hD (j : J) : (D j).ShortExact := tensorFree_shortExact (probeSet (U j)) S hS
  let T := large_coproductSequence D
  let E (X : CM.Ambient.{u}) := PreservesCoproduct.iso (tensorRight X) A
  have he {X Y : CM.Ambient.{u}} (f : X ⟶ Y) :
      (E X).inv ≫ ((∐ A) ◁ f) = Limits.Sigma.map (fun j => A j ◁ f) ≫ (E Y).inv := by
    apply Sigma.hom_ext
    intro j
    change Sigma.ι _ j ≫ sigmaComparison (tensorRight X) A ≫ _ =
      Sigma.ι _ j ≫ Limits.Sigma.map (fun j => A j ◁ f) ≫ sigmaComparison (tensorRight Y) A
    rw [ι_comp_sigmaComparison_assoc,Sigma.ι_map_assoc]
    have hh := ι_comp_sigmaComparison (tensorRight Y) A j
    change Sigma.ι (fun j => A j ⊗ Y) j ≫ sigmaComparison (tensorRight Y) A =
      Sigma.ι A j ▷ Y at hh
    rw [hh]
    exact (whisker_exchange (Sigma.ι A j) f).symm
  exact ShortComplex.shortExact_of_iso
    (ShortComplex.isoMk (S₁ := T) (S₂ := S.map (tensorLeft (∐ A)))
      (E S.X₁).symm (E S.X₂).symm (E S.X₃).symm (he S.f) (he S.g))
    (large_coproductSequence_shortExact D hD)

local instance (X : CM.Ambient.{u}) : (tensorLeft X).Additive :=
  rightExactFunctor_le_additiveFunctor _ _ _ (by rw [rightExactFunctor_iff]; infer_instance)

theorem probeModel_flat {A : CM.Ambient.{u}} (hA : probeModel A) :
    PreservesFiniteLimits (tensorLeft A) := by
  obtain ⟨J,U,s,r,h⟩ := hA
  have hsum : PreservesFiniteLimits (tensorLeft (∐ fun j => F (U j))) := by
    apply (Functor.preservesFiniteLimits_iff_forall_exact_map_and_mono _).2
    intro S hS
    have he := probeSum_tensor_shortExact U S hS
    exact ⟨he.exact,he.mono_f⟩
  letI := hsum
  letI := tensorLeft_retract_preservesMono s r h
  letI : (tensorLeft A).PreservesHomology :=
    Functor.preservesHomology_of_preservesMonos_and_cokernels (tensorLeft A)
  apply (Functor.preservesFiniteLimits_iff_forall_exact_map_and_mono _).2
  intro S hS
  letI := hS.mono_f
  exact ⟨hS.exact.map _, inferInstance⟩

#print axioms probeModel_biprod
#print axioms ambientUnit_projective
#print axioms solidUnit_projective
#print axioms probeModel_flat
end CM
