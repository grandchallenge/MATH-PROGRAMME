import CMDGCondensedCM4P3CMRelativeChainAcyclic
import Mathlib.Algebra.Homology.HomologySequenceLemmas

/-! A degreewise epimorphic quasi-isomorphism between relative-acyclic
nonnegative complexes is preserved by solidification. In particular,
any epimorphic projective replacement of a relative-acyclic complex
computes its reflected complex without resolving each term again. -/
noncomputable section
set_option backward.isDefEq.respectTransparency false
set_option maxHeartbeats 150000
open CategoryTheory Limits HomologicalComplex
open CMDG.CondensedCM5R0
universe u
namespace CM
local instance : solidObjects.{u}.IsClosedUnderCokernels := solid_cokernels_unconditional
local instance : solidify.{u}.IsLeftAdjoint := solidifyAdjunction.isLeftAdjoint
local instance : solidify.{u}.Additive :=
  rightExactFunctor_le_additiveFunctor _ _ _ (by rw [rightExactFunctor_iff]; infer_instance)
local notation "c" => ComplexShape.down ℕ

private theorem quasiIso_of_acyclic_kernel {C : Type*} [Category* C] [Abelian C]
    (S : ShortComplex (ChainComplex C ℕ)) (hS : S.ShortExact)
    (h : S.X₁.Acyclic) : QuasiIso S.g := by
  rw [quasiIso_iff]
  intro n
  rw [quasiIsoAt_iff_isIso_homologyMap]
  have hm : Mono (homologyMap S.g n) :=
    (ShortComplex.exact_iff_mono _ ((h n).isZero_homology.eq_of_src _ _)).1 (hS.homology_exact₂ n)
  have he : Epi (homologyMap S.g n) := by
    cases n with
    | zero =>
      letI := hS.epi_g
      apply epi_homologyMap_of_epi_of_not_rel
      intro k hk
      change k+1=0 at hk
      omega
    | succ n =>
      let T := hS.homology_exact₃ (n+1) n (by rfl)
      exact (ShortComplex.exact_iff_epi _ ((h n).isZero_homology.eq_of_tgt _ _)).1 T
  exact isIso_of_mono_of_epi _

theorem solidify_relative_shortExact_complex
    (S : ShortComplex (ChainComplex CM.Ambient.{u} ℕ)) (hS : S.ShortExact)
    (ht : ∀ n, SolidifyRelativeAcyclic (S.X₃.X n)) :
    (S.map (solidify.mapHomologicalComplex c)).ShortExact := by
  apply HomologicalComplex.shortExact_of_degreewise_shortExact
  intro n
  let T := S.map (HomologicalComplex.eval CM.Ambient.{u} c n)
  have hT := (HomologicalComplex.shortExact_iff_degreewise_shortExact S).1 hS n
  exact solidify_map_shortExact_of_relativeExtOne T hT (fun B => ht n B 0)

theorem solidify_relative_quasiIso_of_epi
    {K Q : ChainComplex CM.Ambient.{u} ℕ} (f : K ⟶ Q) [Epi f] (hf : QuasiIso f)
    (hK : ∀ n, SolidifyRelativeAcyclic (K.X n))
    (hQ : ∀ n, SolidifyRelativeAcyclic (Q.X n)) :
    QuasiIso ((solidify.mapHomologicalComplex c).map f) := by
  let S := ShortComplex.kernelSequence f
  letI : Epi S.g := inferInstanceAs (Epi f)
  have hS : S.ShortExact := ⟨ShortComplex.kernelSequence_exact f⟩
  have h : S.X₁.Acyclic := hS.acyclic_X₁ hf
  have ht (n : ℕ) : SolidifyRelativeAcyclic (S.X₁.X n) := by
    let T := S.map (HomologicalComplex.eval CM.Ambient.{u} c n)
    exact relativeAcyclic_left_of_shortExact T ((HomologicalComplex.shortExact_iff_degreewise_shortExact S).1 hS n) (hK n) (hQ n)
  exact quasiIso_of_acyclic_kernel _ (solidify_relative_shortExact_complex S hS hQ)
    (solidify_acyclic_of_relativeTerms S.X₁ h ht)

theorem solidify_projectiveReplacement_quasiIso
    {K Q : ChainComplex CM.Ambient.{u} ℕ} (f : K ⟶ Q) [Epi f] (hf : QuasiIso f)
    (hp : ∀ n, Projective (K.X n)) (hQ : ∀ n, SolidifyRelativeAcyclic (Q.X n)) :
    QuasiIso ((solidify.mapHomologicalComplex c).map f) := by
  apply solidify_relative_quasiIso_of_epi f hf _ hQ
  intro n B q e
  letI := hp n
  exact Abelian.Ext.eq_zero_of_projective e

def derivedTensorReplacementComparison
    {P Q R : ChainComplex CM.Ambient.{u} ℕ}
    (f : R ⟶ ambientTensorComplex P Q) :
    reflectedComplex R ⟶ reflectedTensorComplex P Q :=
  (solidify.mapHomologicalComplex c).map f ≫ (tensorTotalIso P Q).inv

theorem derivedTensorReplacementComparison_quasiIso
    {P Q R : ChainComplex CM.Ambient.{u} ℕ}
    (f : R ⟶ ambientTensorComplex P Q) [Epi f] (hf : QuasiIso f)
    (hP : ∀ n, Projective (P.X n)) (hQ : ∀ n, Projective (Q.X n))
    (hR : ∀ n, Projective (R.X n)) :
    QuasiIso (derivedTensorReplacementComparison f) := by
  letI := solidify_projectiveReplacement_quasiIso f hf hR
    (ambientTensorComplex_relativeAcyclic P Q hP hQ)
  unfold derivedTensorReplacementComparison
  infer_instance

theorem reflectedComplex_projective (K : ChainComplex CM.Ambient.{u} ℕ)
    (hK : ∀ n, Projective (K.X n)) (n : ℕ) :
    Projective ((reflectedComplex K).X n) := by
  letI := hK n
  exact solidify_preserves_projective (K.X n)

theorem reflectedTensorComplex_projective (P Q : ChainComplex CM.Ambient.{u} ℕ)
    (hP : ∀ n, Projective (P.X n)) (hQ : ∀ n, Projective (Q.X n)) (n : ℕ) :
    Projective ((reflectedTensorComplex P Q).X n) :=
  solidTensorComplex_projective _ _ (reflectedComplex_projective P hP)
    (reflectedComplex_projective Q hQ) n

#print axioms derivedTensorReplacementComparison_quasiIso
#print axioms reflectedTensorComplex_projective
#print axioms solidify_relative_shortExact_complex
#print axioms solidify_relative_quasiIso_of_epi
#print axioms solidify_projectiveReplacement_quasiIso
end CM
