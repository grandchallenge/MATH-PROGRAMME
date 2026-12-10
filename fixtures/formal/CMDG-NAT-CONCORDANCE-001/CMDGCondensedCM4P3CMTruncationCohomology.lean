import CMDGCondensedCM4P3CMBoundedDerivedComparison

/-! Cohomology of a truncation triangle agrees with the retained
degrees and vanishes in the discarded degrees. -/
noncomputable section
set_option backward.isDefEq.respectTransparency false
set_option maxHeartbeats 100000
open CategoryTheory Limits DerivedCategory Pretriangulated
universe u v t
namespace CM
variable {C : Type u} [Category.{v} C] [Abelian C] [HasDerivedCategory.{t} C]

def triangle_low_cohomologyIso (T : Triangle (DerivedCategory C))
    (hT : T ∈ distTriang _) (n i : ℤ) (h₃ : T.obj₃.IsGE n) (hi : i < n) :
    (homologyFunctor C i).obj T.obj₁ ≅ (homologyFunctor C i).obj T.obj₂ := by
  let H := homologyFunctor C i
  letI := h₃
  letI : (T.obj₃⟦(-1 : ℤ)⟧).IsGE (n+1) :=
    DerivedCategory.TStructure.t.isGE_shift _ n (-1) (n+1) (by omega)
  have hz := isZero_of_isGE T.obj₃ n i hi
  have hz' := isZero_of_isGE (T.obj₃⟦(-1 : ℤ)⟧) (n+1) i (by omega)
  let S := (shortComplexOfDistTriangle T hT).map H
  let R := (shortComplexOfDistTriangle T.invRotate (inv_rot_of_distTriang _ hT)).map H
  have hS : S.Exact := H.map_distinguished_exact T hT
  have hR : R.Exact := H.map_distinguished_exact _ (inv_rot_of_distTriang _ hT)
  have hmono : Mono (H.map T.mor₁) :=
    (R.exact_iff_mono (hz'.eq_zero_of_src R.f)).mp hR
  have hepi : Epi (H.map T.mor₁) :=
    (S.exact_iff_epi (hz.eq_zero_of_tgt S.g)).mp hS
  letI := hmono
  letI := hepi
  letI := isIso_of_mono_of_epi (H.map T.mor₁)
  exact asIso (H.map T.mor₁)

def triangle_high_cohomologyIso (T : Triangle (DerivedCategory C))
    (hT : T ∈ distTriang _) (n i : ℤ) (h₁ : T.obj₁.IsLE (n-1)) (hi : n ≤ i) :
    (homologyFunctor C i).obj T.obj₂ ≅ (homologyFunctor C i).obj T.obj₃ := by
  let H := homologyFunctor C i
  letI := h₁
  letI : (T.obj₁⟦(1 : ℤ)⟧).IsLE (n-2) :=
    DerivedCategory.TStructure.t.isLE_shift _ (n-1) 1 (n-2) (by omega)
  have hz := isZero_of_isLE T.obj₁ (n-1) i (by omega)
  have hz' := isZero_of_isLE (T.obj₁⟦(1 : ℤ)⟧) (n-2) i (by omega)
  let S := (shortComplexOfDistTriangle T hT).map H
  let R := (shortComplexOfDistTriangle T.rotate (rot_of_distTriang _ hT)).map H
  have hS : S.Exact := H.map_distinguished_exact T hT
  have hR : R.Exact := H.map_distinguished_exact _ (rot_of_distTriang _ hT)
  have hmono : Mono (H.map T.mor₂) :=
    (S.exact_iff_mono (hz.eq_zero_of_src S.f)).mp hS
  have hepi : Epi (H.map T.mor₂) :=
    (R.exact_iff_epi (hz'.eq_zero_of_tgt R.g)).mp hR
  letI := hmono
  letI := hepi
  letI := isIso_of_mono_of_epi (H.map T.mor₂)
  exact asIso (H.map T.mor₂)

#print axioms triangle_low_cohomologyIso
#print axioms triangle_high_cohomologyIso
end CM
