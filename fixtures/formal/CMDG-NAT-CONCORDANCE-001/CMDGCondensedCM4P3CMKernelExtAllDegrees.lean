import CMDGCondensedCM4P3CMFiniteKernelRectangle
import CMDGCondensedCM4P3DerivedCM5R0BreenDeligneFPClosure

/-! Finite partial projective resolutions and all-degree target support
for free-profinite probes. The higher Cech terms are NOT projective. -/
noncomputable section
set_option backward.isDefEq.respectTransparency false
set_option maxHeartbeats 1500000
open CategoryTheory Limits
open CMDG.CondensedCM5R0
open CMDG.CondensedCM5R0.BreenDeligneFP
open CMDG.CondensedCM5R0.BreenDeligneFPClosure
universe u
namespace CM
attribute [local instance] Classical.decEq Abelian.hasFiniteBiproducts
private noncomputable instance : HasExt.{u+2} CM.Ambient.{u} := HasExt.standard _
variable {J L : Type (u+1)} (U : J → Profinite.{u}) (V : L → Profinite.{u})

def HomSupport (A : CM.Ambient.{u}) : Prop :=
  ∀ g : A ⟶ sumObj U, ∃ s : Finset (Discrete J), g ≫ sumTrunc U s = g

def supportProjectives : FiniteClass CM.Ambient.{u} where
  finite A := Projective A ∧ HomSupport U A
  projective _ h := h.1
  zero := ⟨inferInstance, fun g => ⟨∅, (isZero_zero _).eq_of_src _ _⟩⟩
  sum A B hA hB := by
    letI := hA.1
    letI := hB.1
    refine ⟨inferInstance,?_⟩
    intro g
    obtain ⟨s,hs⟩ := hA.2 (biprod.inl ≫ g)
    obtain ⟨t,ht⟩ := hB.2 (biprod.inr ≫ g)
    refine ⟨s ∪ t,?_⟩
    apply biprod.hom_ext'
    · rw [← Category.assoc, ← hs, Category.assoc, sumTrunc_absorb U Finset.subset_union_left]
    · rw [← Category.assoc, ← ht, Category.assoc, sumTrunc_absorb U Finset.subset_union_right]

theorem freeStonean_supportProjective (T : Profinite.{u}) :
    (supportProjectives U).finite (F (Stonean.toProfinite.obj T.presentation)) :=
  ⟨freeStoneanPresentation_source_projective T,
    fun g => freeCover_hom_finite U _ (𝟙 _) g⟩

theorem free_fp_zero (T : Profinite.{u}) : FP (supportProjectives U) 0 (F T) :=
  ⟨_,freeStonean_supportProjective U T, freeStoneanPresentationMap T,
    freeStoneanPresentationMap_epi T⟩

theorem free_syzygy_fp (q : ℕ) :
    (∀ T : Profinite.{u}, FP (supportProjectives U) q (F T)) ∧
    (∀ (T : Profinite.{u}) (n : ℕ), FP (supportProjectives U) q (cechSyzygy T n)) := by
  induction q with
  | zero =>
    refine ⟨free_fp_zero U,?_⟩
    intro T n
    letI := cechSyzygyCover_epi T n
    exact fp0_epi (supportProjectives U) (cechSyzygyCover T n)
      (free_fp_zero U _)
  | succ q ih =>
    have hterm (T : Profinite.{u}) : FP (supportProjectives U) (q+1) (cechTerm T 0) := by
      apply fp_of_finite
      refine ⟨cechTerm_zero_projective T,?_⟩
      intro g
      exact freeCover_hom_finite U _ (𝟙 _) g
    have hf (T : Profinite.{u}) : FP (supportProjectives U) (q+1) (F T) :=
      fp_cokernel (supportProjectives U) q _ (cechAug_shortExact T) (ih.2 T 0) (hterm T)
    refine ⟨hf,?_⟩
    intro T n
    exact fp_cokernel (supportProjectives U) q _ (cechSyzygy_shortExact T n)
      (ih.2 T (n+1)) (hf _)

theorem fp_homSupport {A : CM.Ambient.{u}} (q : ℕ)
    (hA : FP (supportProjectives U) q A) : HomSupport U A := by
  obtain ⟨P,hP,p,hp⟩ := fp_zero_of_fp (supportProjectives U) q hA
  letI := hp
  intro g
  obtain ⟨s,hs⟩ := hP.2 (p ≫ g)
  exact ⟨s,(cancel_epi p).1 (by simpa only [Category.assoc] using hs)⟩

theorem rectKernel_hom_of_support (f : sumObj U ⟶ sumObj V)
    {A : CM.Ambient.{u}} (hA : HomSupport U A) (g : A ⟶ kernel f) :
    ∃ (s : Finset (Discrete J)) (t : Finset (Discrete L))
      (h : (rectInc U s ≫ f) ≫ sumTrunc V t = rectInc U s ≫ f)
      (b : A ⟶ kernel (rectMap U V f s t)),
      b ≫ rectKernelInc U V f s t h = g := by
  obtain ⟨s,hs⟩ := hA (g ≫ kernel.ι f)
  obtain ⟨t,ht⟩ := rectMap_finite U V f s
  let a := (g ≫ kernel.ι f) ≫ rectRet U s
  have ha : a ≫ rectInc U s = g ≫ kernel.ι f := by
    simpa only [a,Category.assoc,rectRet_inc] using hs
  have hz : a ≫ rectMap U V f s t = 0 := by
    apply (cancel_mono (rectInc V t)).1
    rw [Category.assoc,rectMap_comm U V f s t ht,← Category.assoc,ha,
      Category.assoc,kernel.condition,comp_zero,zero_comp]
  refine ⟨s,t,ht,kernel.lift _ a hz,?_⟩
  apply (cancel_mono (kernel.ι f)).1
  rw [Category.assoc,rectKernelInc_fac,← Category.assoc,kernel.lift_ι,ha]

def KernelExtSupport (f : sumObj U ⟶ sumObj V) (A : CM.Ambient.{u}) (q : ℕ) : Prop :=
  ∀ e : Abelian.Ext A (kernel f) q,
    ∃ (s : Finset (Discrete J)) (t : Finset (Discrete L))
      (h : (rectInc U s ≫ f) ≫ sumTrunc V t = rectInc U s ≫ f)
      (b : Abelian.Ext A (kernel (rectMap U V f s t)) q),
      pushExt (rectKernelInc U V f s t h) q b = e

theorem fp_kernelExtSupport (f : sumObj U ⟶ sumObj V) (q : ℕ)
    {A : CM.Ambient.{u}} (hA : FP (supportProjectives U) q A) :
    KernelExtSupport U V f A q := by
  induction q generalizing A with
  | zero =>
    intro e
    obtain ⟨g,rfl⟩ := Abelian.Ext.homEquiv₀.symm.surjective e
    obtain ⟨s,t,h,b,hb⟩ := rectKernel_hom_of_support U V f (fp_homSupport U 0 hA) g
    refine ⟨s,t,h,Abelian.Ext.mk₀ b,?_⟩
    change (Abelian.Ext.mk₀ b).comp (Abelian.Ext.mk₀ (rectKernelInc U V f s t h)) (add_zero 0) = _
    rw [Abelian.Ext.mk₀_comp_mk₀,hb]
    rfl
  | succ q ih =>
    obtain ⟨P,hP,p,hp,hK⟩ := hA
    letI := hp
    letI := hP.1
    let S := ShortComplex.kernelSequence p
    letI : Epi S.g := inferInstanceAs (Epi p)
    letI : Projective S.X₂ := inferInstanceAs (Projective P)
    let hS : S.ShortExact := ShortComplex.ShortExact.mk (ShortComplex.kernelSequence_exact p)
    intro e
    have hz : (Abelian.Ext.mk₀ S.g).comp e (zero_add (q+1)) = 0 :=
      Abelian.Ext.eq_zero_of_projective _
    obtain ⟨c,hc⟩ := Abelian.Ext.contravariant_sequence_exact₃ hS (kernel f) e hz
      (by omega : 1+q=q+1)
    obtain ⟨s,t,h,b,hb⟩ := ih hK c
    refine ⟨s,t,h,hS.extClass.comp b (by omega : 1+q=q+1),?_⟩
    exact (boundary_push hS (rectKernelInc U V f s t h) q b).trans
      ((congrArg (fun x : Abelian.Ext S.X₁ (kernel f) q => hS.extClass.comp x (by omega : 1+q=q+1)) hb).trans hc)

theorem free_kernelExtSupport (f : sumObj U ⟶ sumObj V) (T : Profinite.{u}) (q : ℕ) :
    KernelExtSupport U V f (F T) q :=
  fp_kernelExtSupport U V f q ((free_syzygy_fp U q).1 T)

#print axioms free_syzygy_fp
#print axioms free_kernelExtSupport
end CM
