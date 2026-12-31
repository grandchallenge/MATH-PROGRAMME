import CMDGCondensedCM4P3CMIntrinsicSolidImage

noncomputable section
set_option backward.isDefEq.respectTransparency false
set_option maxHeartbeats 300000
open CategoryTheory Limits MonoidalCategory MonoidalClosed
open scoped CM
universe u
namespace CM

theorem solidProjective_ihom_preservesEpi (P : Solid.{u}) [Projective P] :
    (ihom P).PreservesEpimorphisms where
  preserves {E B} f hf := by
    letI := hf
    let Q := Projective.over ((ihom P).obj B)
    let h := Projective.π ((ihom P).obj B)
    letI : Projective ((tensorLeft P).obj Q) := solidProjectiveTensor_projective P Q
    let adj := ihom.adjunction P
    obtain ⟨g,hg⟩ := Projective.factors ((adj.homEquiv Q B).symm h) f
    have he : adj.homEquiv Q E g ≫ (ihom P).map f = h := by
      rw [← adj.homEquiv_naturality_right, hg, Equiv.apply_symm_apply]
    letI : Epi (adj.homEquiv Q E g ≫ (ihom P).map f) := by rw [he]; infer_instance
    exact epi_of_epi (adj.homEquiv Q E g) ((ihom P).map f)

theorem solidProjective_ihom_preservesFiniteColimits (P : Solid.{u}) [Projective P] :
    PreservesFiniteColimits (ihom P) := by
  letI := solidProjective_ihom_preservesEpi P
  letI : (ihom P).Additive := by
    apply leftExactFunctor_le_additiveFunctor _ _ _
    rw [leftExactFunctor_iff]
    infer_instance
  apply (Functor.preservesFiniteColimits_iff_forall_exact_map_and_epi (ihom P)).2
  intro S hS
  letI := hS.epi_g
  have hm := (Functor.preservesFiniteLimits_iff_forall_exact_map_and_mono (ihom P)).1
    (by infer_instance) S hS
  exact ⟨hm.1,inferInstance⟩

#print axioms solidProjective_ihom_preservesEpi
#print axioms solidProjective_ihom_preservesFiniteColimits
end CM
