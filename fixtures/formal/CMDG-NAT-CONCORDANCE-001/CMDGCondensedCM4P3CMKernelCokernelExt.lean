import CMDGCondensedCM4P3CMGeneratorSumAcyclic

/-! Target-side dimension shifting with both directions explicit.
No ambient solid closure is used in the comparison. -/
noncomputable section
open CategoryTheory Limits
open CMDG.CondensedCM5R0
universe u
namespace CM
private noncomputable instance : HasExt.{u+2} CM.Ambient.{u} := HasExt.standard _

theorem probeExtZero_shift_back (S : ShortComplex CM.Ambient.{u}) (hS : S.ShortExact)
    (n : ℕ) (hm : ProbeExtZero S.X₂ (n+1)) (hr : ProbeExtZero S.X₃ n) :
    ProbeExtZero S.X₁ (n+1) := by
  intro T
  constructor
  · intro e
    obtain ⟨b,hb⟩ := Abelian.Ext.covariant_sequence_exact₁ (F T) hS e ((hm T).1 _) (n₀ := n) rfl
    rw [(hr T).1 b, Abelian.Ext.zero_comp] at hb
    exact hb.symm
  · intro e
    obtain ⟨b,hb⟩ := Abelian.Ext.covariant_sequence_exact₁ (G T) hS e ((hm T).2 _) (n₀ := n) rfl
    rw [(hr T).2 b, Abelian.Ext.zero_comp] at hb
    exact hb.symm

theorem probeExtZero_shift_iff (S : ShortComplex CM.Ambient.{u}) (hS : S.ShortExact)
    (n : ℕ) (hm : ProbeExtZero S.X₂ n) (hm' : ProbeExtZero S.X₂ (n+1)) :
    ProbeExtZero S.X₁ (n+1) ↔ ProbeExtZero S.X₃ n :=
  ⟨probeExtZero_shift S hS n hm, probeExtZero_shift_back S hS n hm'⟩

theorem generatorMap_kernel_cokernel_ext_iff {A B : CM.Ambient.{u}} (f : A ⟶ B)
    (hA : GeneratorSum A) (hB : GeneratorSum B) (q : ℕ) :
    ProbeExtZero (kernel f) (q+3) ↔ ProbeExtZero (cokernel f) (q+1) := by
  let g := Limits.factorThruImage f
  let i := Limits.image.ι f
  let S := ShortComplex.kernelSequence g
  let R := ShortComplex.cokernelSequence i
  letI : Epi S.g := inferInstanceAs (Epi g)
  letI : Mono R.f := inferInstanceAs (Mono i)
  have hs : S.ShortExact := ShortComplex.ShortExact.mk (ShortComplex.kernelSequence_exact g)
  have hr : R.ShortExact := ShortComplex.ShortExact.mk (ShortComplex.cokernelSequence_exact i)
  have h₁ : ProbeExtZero (kernel g) (q+3) ↔ ProbeExtZero (Limits.image f) (q+2) :=
    probeExtZero_shift_iff S hs (q+2) (generatorSum_probeExt_zero hA (q+1))
      (generatorSum_probeExt_zero hA (q+2))
  have h₂ : ProbeExtZero (Limits.image f) (q+2) ↔ ProbeExtZero (cokernel i) (q+1) :=
    probeExtZero_shift_iff R hr (q+1) (generatorSum_probeExt_zero hB q)
      (generatorSum_probeExt_zero hB (q+1))
  exact ⟨fun h => probeExtZero_of_iso (cokernelImageι f) _ (h₂.mp (h₁.mp
    (probeExtZero_of_iso (kernelFactorThruImage f).symm _ h))),
    fun h => probeExtZero_of_iso (kernelFactorThruImage f) _ (h₁.mpr (h₂.mpr
    (probeExtZero_of_iso (cokernelImageι f).symm _ h)))⟩

abbrev solid_abelian_of_generatorCokernelExtOne
    (h : ∀ {A B : CM.Ambient.{u}} (f : A ⟶ B),
      GeneratorSum A → GeneratorSum B → ProbeExtZero (cokernel f) 1) :
    Abelian solidObjects.{u}.FullSubcategory :=
  solid_abelian_of_kernelExtThree (fun f ha hb =>
    (generatorMap_kernel_cokernel_ext_iff f ha hb 0).mpr (h f ha hb))

#print axioms generatorMap_kernel_cokernel_ext_iff
#print axioms solid_abelian_of_generatorCokernelExtOne
end CM
