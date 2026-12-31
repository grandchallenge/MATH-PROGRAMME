import CMDGCondensedCM4P3CMKernelExtAllDegrees

/-! Compact free probes have all finite projective partial resolutions
in the target-support class. No solidity or kernel Ext vanishing is assumed. -/
noncomputable section
set_option backward.isDefEq.respectTransparency false
set_option maxHeartbeats 1500000
open CategoryTheory Limits
open CMDG.CondensedCM5R0
open CMDG.CondensedCM5R0.BreenDeligneFP
open CMDG.CondensedCM5R0.BreenDeligneFPClosure
open CMDG.CondensedCM5R0.CompactCover
universe u
namespace CM
attribute [local instance] Classical.decEq Abelian.hasFiniteBiproducts
private noncomputable instance : HasExt.{u+2} CM.Ambient.{u} := HasExt.standard _
variable {J L : Type (u+1)} (U : J → Profinite.{u}) (V : L → Profinite.{u})

theorem compactTower_fp (P : Profinite.{u}) (T : CompHaus.{u})
    (p : profiniteToCompHaus.obj P ⟶ T) [Epi p] (q : ℕ) :
    ∀ n, FP (supportProjectives U) q (towerObj P T p n) := by
  induction q with
  | zero =>
    intro n
    let hS := tower_shortExact P T p n
    letI : Epi (towerSeq P T p n).g := hS.epi_g
    exact fp0_epi (supportProjectives U) (towerSeq P T p n).g
      (free_fp_zero U (compactRelationProfinite P T p n))
  | succ q ih =>
    intro n
    exact fp_cokernel (supportProjectives U) q (towerSeq P T p n)
      (tower_shortExact P T p n) (ih (n+1))
      ((free_syzygy_fp U (q+1)).1 (compactRelationProfinite P T p n))

theorem compactFree_fp (T : CompHaus.{u}) (q : ℕ) :
    FP (supportProjectives U) q (compactFreeFunctor.obj T) := by
  letI := CompHaus.presentation.epi_π T
  exact compactTower_fp U (Stonean.toProfinite.obj T.presentation) T
    (CompHaus.presentation.π T) q 0

theorem compactFree_kernelExtSupport (f : sumObj U ⟶ sumObj V)
    (T : CompHaus.{u}) (q : ℕ) :
    KernelExtSupport U V f (compactFreeFunctor.obj T) q :=
  fp_kernelExtSupport U V f q (compactFree_fp U T q)

theorem solidProbe_kernelHomSupport (f : sumObj U ⟶ sumObj V)
    (T : Profinite.{u}) : KernelExtSupport U V f (G T) 0 := by
  intro e
  obtain ⟨g,rfl⟩ := Abelian.Ext.homEquiv₀.symm.surjective e
  obtain ⟨s,t,h,b,hb⟩ := rectKernel_hom_of_support U V f
    (solidSource_hom_targetFinite U T) g
  refine ⟨s,t,h,Abelian.Ext.mk₀ b,?_⟩
  change (Abelian.Ext.mk₀ b).comp (Abelian.Ext.mk₀ (rectKernelInc U V f s t h)) (add_zero 0) = _
  rw [Abelian.Ext.mk₀_comp_mk₀,hb]
  rfl

#print axioms compactFree_kernelExtSupport
#print axioms solidProbe_kernelHomSupport
end CM
