import CMDGCondensedCM4P3DerivedCM5R0ProbeScalarPrecomp
import CMDGCondensedCM4P3DerivedCM5R0AmbientProjectiveGenerators

noncomputable section
set_option backward.isDefEq.respectTransparency false
universe u
open CategoryTheory Limits MonoidalCategory MonoidalClosed Opposite
namespace CMDG.CondensedCM5R0.BreenDeligneProbe

theorem precomp_bijective_of_square {A B C D Y : Ambient.{u}}
    (f : A ⟶ B) (g : C ⟶ D) (i : A ≅ C) (j : B ≅ D)
    (h : f ≫ j.hom = i.hom ≫ g)
    (hf : Function.Bijective (fun k : B ⟶ Y => f ≫ k)) :
    Function.Bijective (fun k : D ⟶ Y => g ≫ k) := by
  constructor
  · intro a b hab
    change g ≫ a = g ≫ b at hab
    have hh : f ≫ (j.hom ≫ a) = f ≫ (j.hom ≫ b) := by
      rw [← Category.assoc,h,Category.assoc,hab,← Category.assoc,← h,Category.assoc]
    exact (cancel_epi j.hom).1 (hf.1 hh)
  · intro a
    obtain ⟨b,hb⟩ := hf.2 (i.hom ≫ a)
    refine ⟨j.inv ≫ b,?_⟩
    apply (cancel_epi i.hom).1
    rw [← Category.assoc,← h,Category.assoc,Iso.hom_inv_id_assoc]
    exact hb

theorem scalarTensor_precomp_bijective (P T : Profinite.{u}) :
    Function.Bijective (fun k : underivedObject T ⊗ freeProbe P ⟶ discreteIntegerCoeff =>
      (sigmaUnit T ▷ freeProbe P) ≫ k) := by
  let i := (relativeTensorNatIso (probeSet P)).app (freeProbe T) ≪≫ β_ (freeProbe P) (freeProbe T)
  let j := (relativeTensorNatIso (probeSet P)).app (underivedObject T) ≪≫ β_ (freeProbe P) (underivedObject T)
  apply precomp_bijective_of_square ((relativeOnSheaf (probeSet P)).map (sigmaUnit T)) _ i j
  · change (relativeOnSheaf (probeSet P)).map (sigmaUnit T) ≫
      (relativeTensorNatIso (probeSet P)).hom.app (underivedObject T) ≫
        (β_ (freeProbe P) (underivedObject T)).hom =
      ((relativeTensorNatIso (probeSet P)).hom.app (freeProbe T) ≫
        (β_ (freeProbe P) (freeProbe T)).hom) ≫ (sigmaUnit T ▷ freeProbe P)
    have hn := (relativeTensorNatIso (probeSet P)).hom.naturality (sigmaUnit T)
    change (relativeOnSheaf (probeSet P)).map (sigmaUnit T) ≫
      (relativeTensorNatIso (probeSet P)).hom.app (underivedObject T) =
      (relativeTensorNatIso (probeSet P)).hom.app (freeProbe T) ≫ (freeProbe P ◁ sigmaUnit T) at hn
    rw [← Category.assoc,hn,Category.assoc]
    have hb := BraidedCategory.braiding_naturality_right (freeProbe P) (sigmaUnit T)
    change (freeProbe P ◁ sigmaUnit T) ≫ (β_ (freeProbe P) (underivedObject T)).hom =
      (β_ (freeProbe P) (freeProbe T)).hom ≫ (sigmaUnit T ▷ freeProbe P) at hb
    rw [Category.assoc]
    exact congrArg (fun k : freeProbe P ⊗ freeProbe T ⟶ underivedObject T ⊗ freeProbe P =>
      (relativeTensorNatIso (probeSet P)).hom.app (freeProbe T) ≫ k) hb
  · exact relativeScalar_precomp_bijective P T

theorem solidTensor_precomp_bijective (P T S : Profinite.{u}) :
    Function.Bijective (fun k : underivedObject T ⊗ freeProbe P ⟶ underivedObject S =>
      (sigmaUnit T ▷ freeProbe P) ≫ k) := by
  let e := gsFreeSolidToCoefficientProductIso S
  let f := sigmaUnit T ▷ freeProbe P
  constructor
  · intro a b h
    apply (cancel_mono e.hom).1
    apply Pi.hom_ext
    intro k
    apply (scalarTensor_precomp_bijective P T).1
    change f ≫ ((a ≫ e.hom) ≫ _) = f ≫ ((b ≫ e.hom) ≫ _)
    change f ≫ a = f ≫ b at h
    simp only [← Category.assoc]
    rw [h]
  · intro a
    choose g hg using fun k : LiftedSourceBasisIndex S =>
      (scalarTensor_precomp_bijective P T).2
        (a ≫ e.hom ≫ Pi.π (fun _ : LiftedSourceBasisIndex S => discreteIntegerCoeff) k)
    refine ⟨Pi.lift g ≫ e.inv,?_⟩
    apply (cancel_mono e.hom).1
    simp only [Category.assoc,Iso.inv_hom_id,Category.comp_id]
    apply Pi.hom_ext
    intro k
    rw [Category.assoc,Pi.lift_π]
    exact hg k

theorem internalPre_hom_bijective (P T S : Profinite.{u}) :
    Function.Bijective (fun k : freeProbe P ⟶ (ihom (underivedObject T)).obj (underivedObject S) =>
      k ≫ (MonoidalClosed.pre (sigmaUnit T)).app (underivedObject S)) := by
  constructor
  · intro a b h
    apply uncurry_injective
    apply (solidTensor_precomp_bijective P T S).1
    change (sigmaUnit T ▷ freeProbe P) ≫ uncurry a =
      (sigmaUnit T ▷ freeProbe P) ≫ uncurry b
    apply curry_injective
    rw [← curry_pre_app,← curry_pre_app,curry_uncurry,curry_uncurry]
    exact h
  · intro a
    obtain ⟨b,hb⟩ := (solidTensor_precomp_bijective P T S).2 (uncurry a)
    refine ⟨curry b,?_⟩
    change curry b ≫ (MonoidalClosed.pre (sigmaUnit T)).app (underivedObject S) = a
    rw [curry_pre_app]
    change (sigmaUnit T ▷ freeProbe P) ≫ b = uncurry a at hb
    change curry ((sigmaUnit T ▷ freeProbe P) ≫ b) = a
    rw [hb,curry_uncurry]

theorem internalPre_isIso (T S : Profinite.{u}) :
    IsIso ((MonoidalClosed.pre (sigmaUnit T)).app (underivedObject S)) := by
  let f := (MonoidalClosed.pre (sigmaUnit T)).app (underivedObject S)
  have he : Epi f := by
    rw [CondensedMod.epi_iff_surjective_on_stonean]
    intro U y
    let P := Stonean.toProfinite.obj U
    let b := (freeProfiniteSectionsEquiv P _).symm y
    obtain ⟨a,ha⟩ := (internalPre_hom_bijective P T S).2 b
    refine ⟨freeProfiniteSectionsEquiv P _ a,?_⟩
    change (((Condensed.forget Coeff).map f).hom.app (testObj P))
      (freeProfiniteSectionsEquiv P _ a) = y
    rw [← freeProfiniteSectionsEquiv_naturality_target]
    change freeProfiniteSectionsEquiv P _ (a ≫ f) = y
    change a ≫ f = b at ha
    rw [ha]
    exact (freeProfiniteSectionsEquiv P _).apply_symm_apply y
  have hm : Mono f := by
    constructor
    intro A a b hab
    letI := generatorCover_epi A
    apply (cancel_epi (generatorCover A)).1
    apply Sigma.hom_ext
    intro j
    simp only [← Category.assoc]
    unfold generatorCover
    rw [Sigma.ι_desc]
    apply (internalPre_hom_bijective (Stonean.toProfinite.obj j.1) T S).1
    change (j.2 ≫ a) ≫ f = (j.2 ≫ b) ≫ f
    rw [Category.assoc,Category.assoc,hab]
  exact isIso_of_mono_of_epi f

theorem internalCanonicalComparison_allDegrees (T S : Profinite.{u}) (n : ℕ) :
    IsIso (internalCanonicalComparison T S n) := by
  cases n with
  | zero =>
    haveI := internalPre_isIso T S
    haveI : IsIso (internalCanonicalComparison T S 0 ≫
      (internalDerivedZeroIso (freeProbe T)).hom.app (underivedObject S)) := by
      rw [internalCanonicalComparison_zero]
      infer_instance
    exact IsIso.of_isIso_comp_right (internalCanonicalComparison T S 0)
      ((internalDerivedZeroIso (freeProbe T)).hom.app (underivedObject S))
  | succ n => exact internalCanonicalComparison_positive T S n

#print axioms scalarTensor_precomp_bijective
#print axioms internalPre_isIso
#print axioms internalCanonicalComparison_allDegrees
end CMDG.CondensedCM5R0.BreenDeligneProbe
