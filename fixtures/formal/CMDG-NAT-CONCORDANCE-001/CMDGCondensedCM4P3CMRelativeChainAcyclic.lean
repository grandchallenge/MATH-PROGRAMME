import CMDGCondensedCM4P3CMTensorTotalComparison

/-! Solidification preserves acyclic nonnegative complexes of relative
acyclic terms, even when the terms are not ambient projective. -/
noncomputable section
set_option backward.isDefEq.respectTransparency false
set_option maxHeartbeats 150000
open CategoryTheory Limits HomologicalComplex ZeroObject
open CMDG.CondensedCM5R0
open CMDG.CondensedCM5R0.AcyclicResolution
universe u
namespace CM
local instance : solidObjects.{u}.IsClosedUnderCokernels := solid_cokernels_unconditional
local instance : solidify.{u}.IsLeftAdjoint := solidifyAdjunction.isLeftAdjoint
local instance : solidify.{u}.Additive :=
  rightExactFunctor_le_additiveFunctor _ _ _ (by rw [rightExactFunctor_iff]; infer_instance)
private noncomputable instance : HasExt.{u+2} CM.Ambient.{u} := HasExt.standard _

theorem relativeAcyclic_left_of_shortExact (S : ShortComplex CM.Ambient.{u})
    (hS : S.ShortExact) (h₂ : SolidifyRelativeAcyclic S.X₂)
    (h₃ : SolidifyRelativeAcyclic S.X₃) : SolidifyRelativeAcyclic S.X₁ := by
  intro B q e
  obtain ⟨x,hx⟩ := Abelian.Ext.contravariant_sequence_exact₁ hS B.obj e
    (show 1+(q+1)=(q+1)+1 by omega) (h₃ B (q+1) _)
  rw [h₂ B q x, Abelian.Ext.comp_zero] at hx
  exact hx.symm

theorem relativeAcyclic_tower_of_terms (R : Resolution.{u}) (h : SolidifyRelativeAcyclic R.target)
    (ht : ∀ n, SolidifyRelativeAcyclic (R.term n)) :
    ∀ n, SolidifyRelativeAcyclic (tower R n) := by
  intro n
  induction n with
  | zero => exact h
  | succ n ih => exact relativeAcyclic_left_of_shortExact _ (seq_shortExact R n) (ht n) ih

theorem solidify_resolution_shortExact (R : Resolution.{u}) (h : SolidifyRelativeAcyclic R.target)
    (ht : ∀ n, SolidifyRelativeAcyclic (R.term n)) (n : ℕ) :
    ((seq R n).map solidify).ShortExact :=
  solidify_map_shortExact_of_relativeExtOne _ (seq_shortExact R n)
    (fun B => relativeAcyclic_tower_of_terms R h ht n B 0)

private theorem prev_down (n : ℕ) : (ComplexShape.down ℕ).prev n = n+1 :=
  (ComplexShape.down ℕ).prev_eq' (show (ComplexShape.down ℕ).Rel (n+1) n from rfl)

private theorem next_down_zero : (ComplexShape.down ℕ).next 0 = 0 :=
  (ComplexShape.down ℕ).next_eq_self' 0 (by intro k hk; change k+1=0 at hk; omega)

def acyclicAsResolution (K : ChainComplex CM.Ambient.{u} ℕ) (h : K.Acyclic) :
    Resolution.{u} where
  target := 0
  term := K.X
  aug := 0
  d := fun n => K.d (n+1) n
  aug_zero := by simp
  sq_zero := fun n => K.d_comp_d (n+2) (n+1) n
  aug_epi := inferInstance
  aug_exact := by
    apply (ShortComplex.exact_iff_epi _ rfl).2
    have he := (HomologicalComplex.exactAt_iff' K 1 0 0 (prev_down 0) next_down_zero).1 (h 0)
    exact (ShortComplex.exact_iff_epi (K.sc' 1 0 0) (K.shape 0 0 (by simp))).1 he
  exact := fun n => (HomologicalComplex.exactAt_iff' K (n+2) (n+1) n
    (prev_down (n+1)) (by simp)).1 (h (n+1))

theorem solidify_acyclic_of_relativeTerms (K : ChainComplex CM.Ambient.{u} ℕ)
    (h : K.Acyclic) (ht : ∀ n, SolidifyRelativeAcyclic (K.X n)) :
    (reflectedComplex K).Acyclic := by
  let R := acyclicAsResolution K h
  have hzero : SolidifyRelativeAcyclic R.target := by
    intro B q e
    letI : Projective R.target := inferInstanceAs (Projective (0 : CM.Ambient.{u}))
    exact Abelian.Ext.eq_zero_of_projective e
  have hs (k : ℕ) : ((seq R k).map solidify).ShortExact :=
    solidify_resolution_shortExact R hzero ht k
  let L := reflectedComplex K
  change L.Acyclic
  intro n
  cases n with
  | zero =>
    apply (HomologicalComplex.exactAt_iff' L 1 0 0 (prev_down 0) next_down_zero).2
    apply (ShortComplex.exact_iff_epi _ (L.shape 0 0 (by simp))).2
    have he := (ShortComplex.exact_iff_epi _ rfl).1 R.aug_exact
    letI : Epi (R.d 0) := he
    change Epi (solidify.map (R.d 0))
    infer_instance
  | succ n =>
    apply (HomologicalComplex.exactAt_iff' L (n+2) (n+1) n (prev_down (n+1)) (by simp)).2
    let S := (seq R (n+1)).map solidify
    let a := solidify.map (cover R (n+1))
    let b := solidify.map (inclusion R n)
    letI : Epi a := (hs (n+2)).epi_g
    letI : Mono b := (hs n).mono_f
    have ha : a ≫ S.f = L.d (n+2) (n+1) := by
      change solidify.map (cover R (n+1)) ≫ solidify.map (inclusion R (n+1)) = _
      rw [← Functor.map_comp, cover_inclusion]
      rfl
    have hb : S.g ≫ b = L.d (n+1) n := by
      change solidify.map (cover R n) ≫ solidify.map (inclusion R n) = _
      rw [← Functor.map_comp, cover_inclusion]
      rfl
    let U := ShortComplex.mk (a ≫ S.f) S.g (by simp [Category.assoc, S.zero])
    let φ : U ⟶ S := ShortComplex.Hom.mk a (𝟙 _) (𝟙 _) (by simp [U]) (by simp [U])
    have hU : U.Exact := (ShortComplex.exact_iff_of_epi_of_isIso_of_mono φ).2 (hs (n+1)).exact
    let V := ShortComplex.mk U.f (S.g ≫ b) (by rw [← Category.assoc, U.zero, zero_comp])
    let ψ : U ⟶ V := ShortComplex.Hom.mk (𝟙 _) (𝟙 _) b (by simp [V]) (by simp [U,V])
    have hV : V.Exact := (ShortComplex.exact_iff_of_epi_of_isIso_of_mono ψ).1 hU
    change (ShortComplex.mk (L.d (n+2) (n+1)) (L.d (n+1) n) _).Exact
    let W := ShortComplex.mk (L.d (n+2) (n+1)) (L.d (n+1) n) (L.d_comp_d _ _ _)
    let χ : V ⟶ W := ShortComplex.Hom.mk (𝟙 _) (𝟙 _) (𝟙 _) (by simpa [V,U,W] using ha.symm) (by simpa [V,W] using hb.symm)
    exact (ShortComplex.exact_iff_of_epi_of_isIso_of_mono χ).1 hV
#print axioms relativeAcyclic_left_of_shortExact
#print axioms solidify_resolution_shortExact
#print axioms solidify_acyclic_of_relativeTerms
end CM
