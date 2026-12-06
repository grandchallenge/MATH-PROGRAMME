import CMDGCondensedCM4P3CMRealMatrixKernel

/-! The induced kernel row is left exact, not necessarily short exact.
This is the actual ambient categorical statement for the analytic lifts. -/
noncomputable section
set_option backward.isDefEq.respectTransparency false
open CategoryTheory Limits
open CMDG.CondensedCM5R0
open CMDG.CondensedCM5R0.RealCircleStoneanPresheaf
universe u
namespace CM
variable {S T : ShortComplex CM.Ambient.{u}} (m : S ⟶ T)

def kernelFirst : kernel m.τ₁ ⟶ kernel m.τ₂ :=
  kernel.map m.τ₁ m.τ₂ S.f T.f m.comm₁₂

def kernelSecond : kernel m.τ₂ ⟶ kernel m.τ₃ :=
  kernel.map m.τ₂ m.τ₃ S.g T.g m.comm₂₃

theorem kernelFirst_fac :
    kernelFirst m ≫ kernel.ι m.τ₂ = kernel.ι m.τ₁ ≫ S.f := by
  simp [kernelFirst]

theorem kernelSecond_fac :
    kernelSecond m ≫ kernel.ι m.τ₃ = kernel.ι m.τ₂ ≫ S.g := by
  simp [kernelSecond]

theorem kernelRow_zero : kernelFirst m ≫ kernelSecond m = 0 := by
  apply (cancel_mono (kernel.ι m.τ₃)).1
  rw [Category.assoc,kernelSecond_fac,← Category.assoc,kernelFirst_fac,
    Category.assoc,S.zero,comp_zero,zero_comp]

def kernelRow : ShortComplex CM.Ambient.{u} :=
  ShortComplex.mk (kernelFirst m) (kernelSecond m) (kernelRow_zero m)

theorem kernelFirst_mono (hS : S.ShortExact) : Mono (kernelFirst m) := by
  letI := hS.mono_f
  haveI : Mono (kernelFirst m ≫ kernel.ι m.τ₂) := by
    rw [kernelFirst_fac]
    infer_instance
  exact mono_of_mono _ (kernel.ι m.τ₂)

def kernelRow_isKernel (hS : S.ShortExact) (hT : T.ShortExact) :
    IsLimit (KernelFork.ofι (kernelFirst m) (kernelRow_zero m)) := by
  letI := kernelFirst_mono m hS
  letI := hT.mono_f
  apply KernelFork.IsLimit.ofι'
  intro A g hg
  have hz : (g ≫ kernel.ι m.τ₂) ≫ S.g = 0 := by
    rw [Category.assoc,← kernelSecond_fac,← Category.assoc,hg,zero_comp]
  obtain ⟨l,hl⟩ := KernelFork.IsLimit.lift' hS.fIsKernel _ hz
  change l ≫ S.f = g ≫ kernel.ι m.τ₂ at hl
  have hl0 : l ≫ m.τ₁ = 0 := by
    apply (cancel_mono T.f).1
    rw [Category.assoc,m.comm₁₂,← Category.assoc,hl,Category.assoc,kernel.condition,comp_zero,zero_comp]
  refine ⟨kernel.lift _ l hl0,?_⟩
  apply (cancel_mono (kernel.ι m.τ₂)).1
  rw [Category.assoc,kernelFirst_fac,← Category.assoc,kernel.lift_ι,hl]

theorem kernelRow_exact (hS : S.ShortExact) (hT : T.ShortExact) :
    (kernelRow m).Exact :=
  (kernelRow m).exact_of_f_is_kernel (kernelRow_isKernel m hS hT)

theorem analyticKernelRow_exact {I J : Type u} (d : ZProd I ⟶ ZProd J) :
    (kernelRow (analyticLifts d)).Exact :=
  kernelRow_exact _ (RealCircleSheafExact.realCircleCondensedSequence_shortExact I)
    (RealCircleSheafExact.realCircleCondensedSequence_shortExact J)

#print axioms kernelRow_exact
#print axioms analyticKernelRow_exact
end CM
