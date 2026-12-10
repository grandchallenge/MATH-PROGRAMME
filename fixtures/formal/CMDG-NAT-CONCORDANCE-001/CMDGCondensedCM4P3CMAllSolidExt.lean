import CMDGCondensedCM4P3CMSolidAbelianClosure

/-! All positive ambient Ext degrees, not only the degree-one
closure criterion. Use the unrestricted degree in the proven
rectangle acyclicity and two target-side shifts. -/
noncomputable section
set_option backward.isDefEq.respectTransparency false
set_option maxHeartbeats 1000000
open CategoryTheory Limits
open CMDG.CondensedCM5R0
universe u
namespace CM
attribute [local instance] Classical.decEq
private noncomputable instance : HasExt.{u+2} CM.Ambient.{u} := HasExt.standard _

theorem explicitGeneratorKernel_probeExtPositive
    {J L : Type (u+1)} (U : J → Profinite.{u}) (V : L → Profinite.{u})
    (f : sumObj U ⟶ sumObj V) (q : ℕ) :
    ProbeExtZero (kernel f) (q+1) := by
  apply probeExtZero_kernel_of_real_circle_rect U V f (q+1)
  · intro T s t hs
    exact rectCompactBox_implies_free U V f q (rectCompactBox_acyclic U V f q) T s t hs q le_rfl
  · intro T
    exact realGroup_kernelExtZero_of_compact_rect U V f q (rectCompactBox_acyclic U V f q)
      (SolidIntegerProduct.Index T) q le_rfl
  · intro T s t hs
    exact rectCircle_extHigh_zero U V f (SolidIntegerProduct.Index T) s t q

theorem generatorKernel_probeExtPositive {A B : CM.Ambient.{u}} (f : A ⟶ B)
    (hA : GeneratorSum A) (hB : GeneratorSum B) (q : ℕ) :
    ProbeExtZero (kernel f) (q+1) := by
  obtain ⟨J,U,⟨i⟩⟩ := hA
  obtain ⟨L,V,⟨j⟩⟩ := hB
  let g := i.inv ≫ f ≫ j.hom
  have hi : f ≫ j.hom = i.hom ≫ g := by simp [g]
  exact probeExtZero_of_iso (kernel.mapIso f g i j hi).symm (q+1)
    (explicitGeneratorKernel_probeExtPositive U V g q)

theorem all_solid_probeExtPositive (A : CM.Ambient.{u}) (hA : solidObjects A)
    (n : ℕ) : ProbeExtZero A (n+1) := by
  let p := solidGeneratorCover A hA
  let K := solidRelations A hA
  let q := solidGeneratorCover K (solidRelations_solid A hA)
  letI : Epi p := solidGeneratorCover_epi A hA
  letI : Epi q := solidGeneratorCover_epi K (solidRelations_solid A hA)
  letI : Epi (ShortComplex.kernelSequence q).g := inferInstanceAs (Epi q)
  letI : Epi (ShortComplex.kernelSequence p).g := inferInstanceAs (Epi p)
  have hp := generatorSum_probeExt_zero (generatorSource_isSum A) n
  have hq := generatorSum_probeExt_zero (generatorSource_isSum K) (n+1)
  have hk : ProbeExtZero (kernel q) (n+3) :=
    probeExtZero_of_iso (kernelCompMono q (kernel.ι p)) (n+3)
      (generatorKernel_probeExtPositive (q ≫ kernel.ι p)
        (generatorSource_isSum K) (generatorSource_isSum A) (n+2))
  have hk2 := probeExtZero_shift (ShortComplex.kernelSequence q)
    (ShortComplex.ShortExact.mk (ShortComplex.kernelSequence_exact q)) (n+2) hq hk
  exact probeExtZero_shift (ShortComplex.kernelSequence p)
    (ShortComplex.ShortExact.mk (ShortComplex.kernelSequence_exact p)) (n+1) hp hk2

#print axioms explicitGeneratorKernel_probeExtPositive
#print axioms generatorKernel_probeExtPositive
#print axioms all_solid_probeExtPositive
end CM
