import CMDGCondensedCM4P3CMTensorSolidTarget

/-! The actual solidification reflector is a tensor localization.
Test the canonical internal-Hom comparison on the genuine Stonean
generators, using the proven solidness of free-probe internal Hom. -/
noncomputable section
set_option backward.isDefEq.respectTransparency false
set_option maxHeartbeats 180000
open CategoryTheory Limits MonoidalCategory MonoidalClosed Opposite
open CMDG.CondensedCM5R0
open CMDG.CondensedCM5R0.BreenDeligneProbe
universe u
namespace CM

theorem tensorUnit_free_bijective (A : CM.Ambient.{u}) (B : Solid.{u})
    (P : Profinite.{u}) :
    Function.Bijective (fun k : (solidify.obj A).obj ⊗ F P ⟶ B.obj =>
      (solidifyUnit A ▷ F P) ≫ k) := by
  let H : Solid := ⟨(ihom (F P)).obj B.obj,ihom_free_solid P B.obj B.property⟩
  have hb := solidifyUnit_bijective A H
  have h : Function.Bijective (fun k : F P ⊗ (solidify.obj A).obj ⟶ B.obj =>
      (F P ◁ solidifyUnit A) ≫ k) := by
    constructor
    · intro a b hab
      apply curry_injective
      apply hb.injective
      change solidifyUnit A ≫ curry a = solidifyUnit A ≫ curry b
      change (F P ◁ solidifyUnit A) ≫ a = (F P ◁ solidifyUnit A) ≫ b at hab
      rw [← curry_natural_left,← curry_natural_left,hab]
    · intro a
      obtain ⟨b,hb'⟩ := hb.surjective (curry a)
      refine ⟨uncurry b,?_⟩
      apply curry_injective
      rw [curry_natural_left,curry_uncurry]
      exact hb'
  exact precomp_bijective_of_square (F P ◁ solidifyUnit A) (solidifyUnit A ▷ F P)
    (β_ (F P) A) (β_ (F P) (solidify.obj A).obj)
    (BraidedCategory.braiding_naturality_right (F P) (solidifyUnit A)) h

theorem solidify_internalPre_probe_bijective (A : CM.Ambient.{u}) (B : Solid.{u})
    (P : Profinite.{u}) :
    Function.Bijective (fun k : F P ⟶ (ihom (solidify.obj A).obj).obj B.obj =>
      k ≫ (MonoidalClosed.pre (solidifyUnit A)).app B.obj) := by
  constructor
  · intro a b hab
    apply uncurry_injective
    apply (tensorUnit_free_bijective A B P).injective
    apply curry_injective
    rw [← curry_pre_app,← curry_pre_app,curry_uncurry,curry_uncurry]
    exact hab
  · intro a
    obtain ⟨b,hb⟩ := (tensorUnit_free_bijective A B P).surjective (uncurry a)
    refine ⟨curry b,?_⟩
    change curry b ≫ (MonoidalClosed.pre (solidifyUnit A)).app B.obj = a
    rw [curry_pre_app]
    change (solidifyUnit A ▷ F P) ≫ b = uncurry a at hb
    rw [hb,curry_uncurry]

theorem solidify_internalPre_isIso (A : CM.Ambient.{u}) (B : Solid.{u}) :
    IsIso ((MonoidalClosed.pre (solidifyUnit A)).app B.obj) := by
  let f := (MonoidalClosed.pre (solidifyUnit A)).app B.obj
  have he : Epi f := by
    rw [CondensedMod.epi_iff_surjective_on_stonean]
    intro U y
    let P := Stonean.toProfinite.obj U
    let b := (freeProfiniteSectionsEquiv P _).symm y
    obtain ⟨a,ha⟩ := (solidify_internalPre_probe_bijective A B P).surjective b
    refine ⟨freeProfiniteSectionsEquiv P _ a,?_⟩
    change (((Condensed.forget ZLift).map f).hom.app (testObj P))
      (freeProfiniteSectionsEquiv P _ a) = y
    rw [← freeProfiniteSectionsEquiv_naturality_target]
    change freeProfiniteSectionsEquiv P _ (a ≫ f) = y
    change a ≫ f = b at ha
    rw [ha]
    exact (freeProfiniteSectionsEquiv P _).apply_symm_apply y
  have hm : Mono f := by
    constructor
    intro X a b hab
    letI := generatorCover_epi X
    apply (cancel_epi (generatorCover X)).1
    apply Sigma.hom_ext
    intro j
    simp only [← Category.assoc]
    unfold generatorCover
    rw [Sigma.ι_desc]
    apply (solidify_internalPre_probe_bijective A B (Stonean.toProfinite.obj j.1)).injective
    change (j.2 ≫ a) ≫ f = (j.2 ≫ b) ≫ f
    rw [Category.assoc,Category.assoc,hab]
  exact isIso_of_mono_of_epi f

theorem solidify_tensorUnit_isIso (A X : CM.Ambient.{u}) :
    IsIso (solidify.map (solidifyUnit A ▷ X)) := by
  have h : (∀ (B : Solid.{u}) (A : CM.Ambient.{u}),
      IsIso ((MonoidalClosed.pre (solidifyUnit A)).app B.obj)) ↔
      (∀ A X : CM.Ambient.{u}, IsIso (solidify.map (solidifyUnit A ▷ X))) :=
    (Monoidal.Reflective.isIso_tfae solidifyAdjunction).out 1 2
  exact h.mp (fun B A => solidify_internalPre_isIso A B) A X

theorem solidify_tensorUnits_isIso (A B : CM.Ambient.{u}) :
    IsIso (solidify.map (solidifyUnit A ⊗ₘ solidifyUnit B)) := by
  have h : (∀ (B : Solid.{u}) (A : CM.Ambient.{u}),
      IsIso ((MonoidalClosed.pre (solidifyUnit A)).app B.obj)) ↔
      (∀ A B : CM.Ambient.{u}, IsIso (solidify.map (solidifyUnit A ⊗ₘ solidifyUnit B))) :=
    (Monoidal.Reflective.isIso_tfae solidifyAdjunction).out 1 3
  exact h.mp (fun B A => solidify_internalPre_isIso A B) A B

theorem ihom_solid_target (A : CM.Ambient.{u}) (B : Solid.{u}) :
    solidObjects ((ihom A).obj B.obj) := by
  have h : (∀ (B : Solid.{u}) (A : CM.Ambient.{u}),
      IsIso ((MonoidalClosed.pre (solidifyUnit A)).app B.obj)) ↔
      (∀ (B : Solid.{u}) (A : CM.Ambient.{u}), IsIso (solidifyUnit ((ihom A).obj B.obj))) :=
    (Monoidal.Reflective.isIso_tfae solidifyAdjunction).out 1 0
  letI := h.mp (fun B A => solidify_internalPre_isIso A B) B A
  exact solidObjects.prop_of_iso (asIso (solidifyUnit ((ihom A).obj B.obj))).symm
    (solidify.obj ((ihom A).obj B.obj)).property

def solidTensor (A B : Solid.{u}) : Solid.{u} :=
  solidify.obj (A.obj ⊗ B.obj)

def solidifyTensorCompare (A B : CM.Ambient.{u}) :
    solidify.obj (A ⊗ B) ≅ solidTensor (solidify.obj A) (solidify.obj B) := by
  letI := solidify_tensorUnits_isIso A B
  exact asIso (solidify.map (solidifyUnit A ⊗ₘ solidifyUnit B))

#print axioms solidify_internalPre_isIso
#print axioms solidify_tensorUnit_isIso
#print axioms solidifyTensorCompare
#print axioms ihom_solid_target
end CM
