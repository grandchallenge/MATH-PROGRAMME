import CMDGCondensedCM4P3CMRelativeQuasiIso
import Mathlib.Algebra.Homology.Factorizations.CM5a
import Mathlib.Algebra.Homology.Embedding.ExtendHomology

/-! Actual epimorphic termwise projective replacements in nonnegative
chain degrees, by duality and careful truncation at degree zero. -/
noncomputable section
set_option backward.isDefEq.respectTransparency false
set_option maxHeartbeats 200000
open CategoryTheory Limits Opposite HomologicalComplex ComplexShape
namespace CM

private theorem mono_zero_of_mono_one_quasiIso {C : Type*} [Category* C] [Abelian C]
    {K Q : CochainComplex C ℕ} (f : K ⟶ Q) [Mono (f.f 1)] [QuasiIso f] :
    Mono (f.f 0) := by
  apply Abelian.mono_of_kernel_ι_eq_zero
  have h : kernel.ι (f.f 0) ≫ K.d 0 1 = 0 := by
    apply (cancel_mono (f.f 1)).1
    rw [Category.assoc, ← f.comm, ← Category.assoc, kernel.condition, zero_comp, zero_comp]
  let a := K.liftCycles (kernel.ι (f.f 0)) 1 (ComplexShape.next_eq' _ (show (ComplexShape.up ℕ).Rel 0 1 from rfl)) h
  have ha : a ≫ K.iCycles 0 = kernel.ι (f.f 0) := K.liftCycles_i _ _ _ _
  have hz : a ≫ cyclesMap f 0 = 0 := by
    apply (cancel_mono (Q.iCycles 0)).1
    rw [Category.assoc, cyclesMap_i, ← Category.assoc, ha, kernel.condition, zero_comp]
  have hm : Mono (cyclesMap f 0) := by
    apply mono_of_mono_fac (homologyπ_naturality f 0).symm
  have : a = 0 := (cancel_mono (cyclesMap f 0)).1 (by simpa only [zero_comp] using hz)
  rw [← ha, this, zero_comp]

private theorem boundary_upNat_iff (n : ℕ) : embeddingUpNat.BoundaryGE n ↔ n=0 := by
  constructor
  · intro h
    by_contra hn
    exact h.2 (n-1) (by change (↑(n-1) : ℤ)+1=↑n; omega)
  · rintro rfl
    apply embeddingUpNat.boundaryGE (i' := -1)
    · rfl
    · intro i
      change (i : ℤ) ≠ -1
      omega

private def extendRestrictIso {C : Type*} [Category* C] [Abelian C]
    (K : CochainComplex C ℕ) :
    K ≅ (K.extend embeddingUpNat).restriction embeddingUpNat :=
  Hom.isoOfComponents (fun n => (K.extendXIso embeddingUpNat (i := n) rfl).symm)
    (by intro i j h; change _ ≫ (K.extend embeddingUpNat).d (embeddingUpNat.f i) (embeddingUpNat.f j) = _; rw [extend_d_eq _ _ rfl rfl]; simp)

theorem exists_mono_quasiIso_injective_nat {C : Type*} [Category* C]
    [Abelian C] [EnoughInjectives C] (K : CochainComplex C ℕ) :
    ∃ (Q : CochainComplex C ℕ) (f : K ⟶ Q), Mono f ∧ QuasiIso f ∧
      ∀ n, Injective (Q.X n) := by
  let U : CochainComplex C ℤ := K.extend embeddingUpNat
  letI : U.IsStrictlyGE 0 := inferInstance
  obtain ⟨V, i, hi, hqi, hV, hge⟩ :=
    CochainComplex.Plus.modelCategoryQuillen.exists_mono_quasiIso_injective U (-1) 0 (by norm_num)
  letI := hi
  letI := hqi
  letI := hge
  have hExact : V.ExactAt (-1) := by
    apply (exactAt_iff_of_quasiIsoAt i (-1)).1
    exact ExactAt.of_isZero (U.isZero_of_isStrictlyGE 0 (-1) (by norm_num))
  have hV0 : Injective (V.opcycles 0) := by
    letI := hV (-1)
    letI := hV 0
    exact V.injective_opcycles (-1) 0 hExact (by norm_num)
  let e := embeddingUpNat
  let Q := V.truncGE' e
  let a : K ≅ U.restriction e := extendRestrictIso K
  let b := U.restrictionToTruncGE' e
  haveI : IsIso b := HomologicalComplex.Hom.isIso_of_components b
  let g := truncGE'Map i e
  have hg : QuasiIso g := by
    apply (quasiIso_extendMap_iff g e).1
    apply (quasiIso_truncGEMap_iff i e).2
    intro n k hk
    infer_instance
  let f : K ⟶ Q := a.hom ≫ b ≫ g
  haveI : QuasiIso f := by
    letI := hg
    dsimp [f]
    infer_instance
  have hm (n : ℕ) (hn : n ≠ 0) : Mono (f.f n) := by
    have hb : ¬ e.BoundaryGE n := by simpa [e,boundary_upNat_iff] using hn
    haveI : Mono (g.f n) := by
      dsimp [g]
      rw [truncGE'Map_f_eq i e hb rfl]
      infer_instance
    dsimp [f]
    infer_instance
  haveI : Mono (f.f 1) := hm 1 (by decide)
  haveI : Mono (f.f 0) := mono_zero_of_mono_one_quasiIso f
  refine ⟨Q,f,HomologicalComplex.mono_of_mono_f f (fun n => ?_),inferInstance,fun n => ?_⟩
  · by_cases hn : n=0
    · subst hn; infer_instance
    · exact hm n hn
  · by_cases hn : n=0
    · subst hn
      exact Injective.of_iso (V.truncGE'XIsoOpcycles e (i := 0) rfl
        ((boundary_upNat_iff 0).2 rfl)).symm hV0
    · exact Injective.of_iso (V.truncGE'XIso e (i := n) rfl
        (fun h => hn ((boundary_upNat_iff n).1 h))).symm (hV _)

theorem exists_epi_quasiIso_projective_nat {C : Type*} [Category* C]
    [Abelian C] [EnoughProjectives C] (K : ChainComplex C ℕ) :
    ∃ (P : ChainComplex C ℕ) (f : P ⟶ K), Epi f ∧ QuasiIso f ∧
      ∀ n, Projective (P.X n) := by
  obtain ⟨Q,g,hm,hq,hI⟩ := exists_mono_quasiIso_injective_nat K.op
  letI := hm
  letI := hq
  let P : ChainComplex C ℕ := Q.unop
  let f : P ⟶ K := (unopFunctor C (ComplexShape.up ℕ)).map g.op
  haveI : Epi f := by
    apply HomologicalComplex.epi_of_epi_f
    intro n
    change Epi (g.f n).unop
    infer_instance
  haveI : QuasiIso f := by dsimp [f]; infer_instance
  exact ⟨P,f,inferInstance,inferInstance,fun n =>
    (Injective.projective_iff_injective_op).2 (hI n)⟩

#print axioms exists_epi_quasiIso_projective_nat
end CM
