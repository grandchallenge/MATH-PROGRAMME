import CMDGCondensedCM4P3CMSolidDerivedExt
import CMDGCondensedCM4P3DerivedCM5R0InternalZeroIso

/-! Tensoring a defining solidification map with a free profinite probe
is orthogonal to arbitrary sums of genuine free-solid objects. -/
noncomputable section
set_option backward.isDefEq.respectTransparency false
set_option maxHeartbeats 200000
open CategoryTheory Limits MonoidalCategory MonoidalClosed
open CMDG.CondensedCM5R0.BreenDeligneProbe
universe u
namespace CM
attribute [local instance] Classical.decEq

theorem tensorUnit_sum_bijective {J : Type (u+1)} (U : J → Profinite.{u})
    (P T : Profinite.{u}) :
    Function.Bijective (fun k : G T ⊗ F P ⟶ sumObj U => (eta T ▷ F P) ≫ k) := by
  let f := eta T ▷ F P
  constructor
  · intro a b hab
    apply sub_eq_zero.mp
    apply coproduct_projections_detect (sumFamily U)
    intro j
    rw [Preadditive.sub_comp,sub_eq_zero]
    apply (solidTensor_precomp_bijective P T (U j)).injective
    change f ≫ (a ≫ Sigma.π (sumFamily U) j) = f ≫ (b ≫ Sigma.π (sumFamily U) j)
    change f ≫ a = f ≫ b at hab
    rw [← Category.assoc, ← Category.assoc, hab]
  · intro a
    let i : F T ⊗ F P ≅ F (Profinite.of (T × P)) := freeProbeProductIso T P
    letI : Epi i.inv := inferInstance
    obtain ⟨s,hs⟩ := freeCover_hom_finite U (Profinite.of (T × P)) i.inv a
    choose b hb using fun j : s =>
      (solidTensor_precomp_bijective P T (U j.val.as)).surjective
        (a ≫ Sigma.π (sumFamily U) j.val.as)
    refine ⟨∑ j : s, b j ≫ Sigma.ι (sumFamily U) j.val.as, ?_⟩
    change f ≫ (∑ j : s, b j ≫ Sigma.ι (sumFamily U) j.val.as) = a
    rw [Preadditive.comp_sum]
    simp only [← Category.assoc]
    have hb' (j : s) : f ≫ b j = a ≫ Sigma.π (sumFamily U) j.val.as := hb j
    simp only [hb',Category.assoc]
    rw [← Preadditive.comp_sum, ← sumTrunc_eq_sum, hs]

theorem ihom_solid_of_tensorUnit_bijective (P : Profinite.{u}) (Y : CM.Ambient.{u})
    (h : ∀ T : Profinite.{u}, Function.Bijective
      (fun k : G T ⊗ F P ⟶ Y => (eta T ▷ F P) ≫ k)) :
    solidObjects ((ihom (F P)).obj Y) := by
  apply (isSolid_iff_local _).mpr
  intro A B f hf
  cases hf with
  | mk T =>
    have h' : Function.Bijective (fun k : F P ⊗ G T ⟶ Y => (F P ◁ eta T) ≫ k) :=
      precomp_bijective_of_square (eta T ▷ F P) (F P ◁ eta T)
        (β_ (F T) (F P)) (β_ (G T) (F P))
        (BraidedCategory.braiding_naturality_left (eta T) (F P)) (h T)
    constructor
    · intro a b hab
      apply uncurry_injective
      apply h'.injective
      change (F P ◁ eta T) ≫ uncurry a = (F P ◁ eta T) ≫ uncurry b
      apply curry_injective
      rw [curry_natural_left,curry_natural_left,curry_uncurry,curry_uncurry]
      exact hab
    · intro a
      obtain ⟨b,hb⟩ := h'.surjective (uncurry a)
      refine ⟨curry b,?_⟩
      change eta T ≫ curry b = a
      rw [← curry_natural_left]
      change (F P ◁ eta T) ≫ b = uncurry a at hb
      rw [hb,curry_uncurry]

theorem ihom_free_sum_solid {J : Type (u+1)} (U : J → Profinite.{u}) (P : Profinite.{u}) :
    solidObjects ((ihom (F P)).obj (sumObj U)) :=
  ihom_solid_of_tensorUnit_bijective P _ (tensorUnit_sum_bijective U P)

#print axioms tensorUnit_sum_bijective
#print axioms ihom_free_sum_solid
end CM
