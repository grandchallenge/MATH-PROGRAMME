import CMDGCondensedCM4P3CMCircleKernelSupport

/-! Circle source support reduces solid source support to real-source
vanishing in exactly two adjacent degrees. Both hypotheses are explicit;
no assumption of a projective solid source or exact solidification. -/
noncomputable section
set_option backward.isDefEq.respectTransparency false
set_option maxHeartbeats 1500000
open CategoryTheory Limits
open CMDG.CondensedCM5R0
open CMDG.CondensedCM5R0.RealCircleStoneanPresheaf
open CMDG.CondensedCM5R0.RealCircleSheafExact
open CMDG.CondensedCM5R0.RealCircleExtDimensionShift
open CMDG.CondensedCM5R0.AcyclicResolution
universe u
namespace CM
attribute [local instance] Classical.decEq
private noncomputable instance : HasExt.{u+2} CM.Ambient.{u} := HasExt.standard _
variable {J L : Type (u+1)} (U : J → Profinite.{u}) (V : L → Profinite.{u})

theorem realCircle_connecting_injective (I : Type u) (Y : CM.Ambient.{u}) (q : ℕ)
    (hReal : ∀ e : Abelian.Ext (realProductCondensed I) Y q, e = 0) :
    Function.Injective (connecting I Y q) := by
  intro a b hab
  have hx : connecting I Y q (a-b) = 0 := by
    rw [map_sub,hab,sub_self]
  obtain ⟨z,hz⟩ := Abelian.Ext.contravariant_sequence_exact₁
    (realCircleCondensedSequence_shortExact I) Y (a-b)
    (by omega : 1+q=q+1) hx
  rw [hReal z,Abelian.Ext.comp_zero] at hz
  exact sub_eq_zero.mp hz.symm

theorem integerProduct_kernelExtSupport_of_real (f : sumObj U ⟶ sumObj V)
    (I : Type u) (q : ℕ)
    (hGlobal : ∀ e : Abelian.Ext (realProductCondensed I) (kernel f) q, e=0)
    (hRect : ∀ (s : Finset (Discrete J)) (t : Finset (Discrete L)),
      (rectInc U s ≫ f) ≫ sumTrunc V t = rectInc U s ≫ f →
      ∀ e : Abelian.Ext (realProductCondensed I) (kernel (rectMap U V f s t)) (q+1),
        e=0) :
    KernelExtSupport U V f (realCircleCondensedSequence I).X₁ q := by
  intro e
  obtain ⟨s,t,h,b,hb⟩ := circleProduct_kernelExtSupport U V f I (q+1)
    (connecting I (kernel f) q e)
  let Y := kernel (rectMap U V f s t)
  let k := rectKernelInc U V f s t h
  let hS := realCircleCondensedSequence_shortExact I
  have hz : (Abelian.Ext.mk₀ (realCircleCondensedSequence I).g).comp b
      (zero_add (q+1)) = 0 := hRect s t h _
  obtain ⟨a,ha⟩ := Abelian.Ext.contravariant_sequence_exact₃ hS Y b hz
    (by omega : 1+q=q+1)
  refine ⟨s,t,h,a,?_⟩
  apply realCircle_connecting_injective I (kernel f) q hGlobal
  change hS.extClass.comp (pushExt k q a) (by omega : 1+q=q+1) =
    connecting I (kernel f) q e
  rw [← boundary_push hS k q a,ha]
  exact hb

theorem solidProbe_kernelExtSupport_of_real (f : sumObj U ⟶ sumObj V)
    (T : Profinite.{u}) (q : ℕ)
    (hGlobal : ∀ e : Abelian.Ext (realProductCondensed (SolidIntegerProduct.Index T))
        (kernel f) q, e=0)
    (hRect : ∀ (s : Finset (Discrete J)) (t : Finset (Discrete L)),
      (rectInc U s ≫ f) ≫ sumTrunc V t = rectInc U s ≫ f →
      ∀ e : Abelian.Ext (realProductCondensed (SolidIntegerProduct.Index T))
        (kernel (rectMap U V f s t)) (q+1), e=0) :
    KernelExtSupport U V f (G T) q := by
  intro e
  let i : G T ≅ (realCircleCondensedSequence (SolidIntegerProduct.Index T)).X₁ :=
    SolidIntegerProduct.solidIntegerIso T
  obtain ⟨s,t,h,b,hb⟩ := integerProduct_kernelExtSupport_of_real U V f
    (SolidIntegerProduct.Index T) q hGlobal hRect (pb (kernel f) i.inv q e)
  refine ⟨s,t,h,pb _ i.hom q b,?_⟩
  calc
    _ = pb (kernel f) i.hom q (pushExt (rectKernelInc U V f s t h) q b) :=
      (pull_push_comm i.hom (rectKernelInc U V f s t h) q b).symm
    _ = _ := by
      rw [hb,pb_comp,i.hom_inv_id]
      exact Abelian.Ext.mk₀_id_comp e


theorem realGroup_hom_zero_of_mono_sum (I : Type u)
    {A : CM.Ambient.{u}} (j : A ⟶ sumObj U) [Mono j]
    (g : realProductCondensed I ⟶ A) : g=0 := by
  apply (cancel_mono j).1
  rw [zero_comp]
  apply Abelian.Ext.addEquiv₀.symm.injective
  rw [map_zero]
  exact realGroup_sum_extZero U I 0 _

theorem realGroup_kernelExtZero_zero (f : sumObj U ⟶ sumObj V) (I : Type u)
    (e : Abelian.Ext (realProductCondensed I) (kernel f) 0) : e=0 := by
  obtain ⟨g,rfl⟩ := Abelian.Ext.homEquiv₀.symm.surjective e
  change Abelian.Ext.mk₀ g = 0
  rw [realGroup_hom_zero_of_mono_sum U I (kernel.ι f) g,Abelian.Ext.mk₀_zero]

theorem realGroup_kernelExtZero_one (f : sumObj U ⟶ sumObj V) (I : Type u)
    (e : Abelian.Ext (realProductCondensed I) (kernel f) 1) : e=0 := by
  let g := factorThruImage f
  let S := ShortComplex.kernelSequence g
  letI : Epi S.g := inferInstanceAs (Epi g)
  let hS : S.ShortExact := ShortComplex.ShortExact.mk (ShortComplex.kernelSequence_exact g)
  let i := kernelFactorThruImage f
  let a := pushExt i.inv 1 e
  have hz : a.comp (Abelian.Ext.mk₀ S.f) (add_zero 1) = 0 :=
    realGroup_sum_extZero U I 1 _
  obtain ⟨b,hb⟩ := Abelian.Ext.covariant_sequence_exact₁
    (realProductCondensed I) hS a hz (n₀ := 0) rfl
  obtain ⟨m,rfl⟩ := Abelian.Ext.homEquiv₀.symm.surjective b
  change (Abelian.Ext.mk₀ m).comp hS.extClass (zero_add 1) = a at hb
  have hm : m = 0 := realGroup_hom_zero_of_mono_sum V I (image.ι f) m
  rw [hm,Abelian.Ext.mk₀_zero,Abelian.Ext.zero_comp] at hb
  have he := congrArg (pushExt i.hom 1) hb.symm
  change pushExt i.hom 1 (pushExt i.inv 1 e) = pushExt i.hom 1 0 at he
  rw [map_zero,pushExt_comp,Iso.inv_hom_id] at he
  change e.comp (Abelian.Ext.mk₀ (𝟙 _)) (add_zero 1) = 0 at he
  simpa only [Abelian.Ext.comp_mk₀_id] using he

#print axioms realGroup_kernelExtZero_zero
#print axioms realGroup_kernelExtZero_one


theorem circleProduct_kernelExtZero_of_rect (f : sumObj U ⟶ sumObj V)
    (I : Type u) (q : ℕ)
    (hRect : ∀ (s : Finset (Discrete J)) (t : Finset (Discrete L)),
      (rectInc U s ≫ f) ≫ sumTrunc V t = rectInc U s ≫ f →
      ∀ e : Abelian.Ext (circleProductCondensed I)
        (kernel (rectMap U V f s t)) q, e=0)
    (e : Abelian.Ext (circleProductCondensed I) (kernel f) q) : e=0 := by
  obtain ⟨s,t,h,b,hb⟩ := circleProduct_kernelExtSupport U V f I q e
  rw [← hb,hRect s t h b,map_zero]

/-- Direct vanishing needs only degree-q real-source vanishing globally
and degree-(q+1) circle-source vanishing on finite rectangles. It does
not require lifting a finite circle class back to a solid class. -/
theorem solidProbe_kernelExtZero_of_real_circle_rect (f : sumObj U ⟶ sumObj V)
    (T : Profinite.{u}) (q : ℕ)
    (hReal : ∀ e : Abelian.Ext (realProductCondensed (SolidIntegerProduct.Index T))
      (kernel f) q, e=0)
    (hCircle : ∀ (s : Finset (Discrete J)) (t : Finset (Discrete L)),
      (rectInc U s ≫ f) ≫ sumTrunc V t = rectInc U s ≫ f →
      ∀ e : Abelian.Ext (circleProductCondensed (SolidIntegerProduct.Index T))
        (kernel (rectMap U V f s t)) (q+1), e=0)
    (e : Abelian.Ext (G T) (kernel f) q) : e=0 := by
  let I := SolidIntegerProduct.Index T
  let i : G T ≅ (realCircleCondensedSequence I).X₁ :=
    SolidIntegerProduct.solidIntegerIso T
  have hz : pb (kernel f) i.inv q e = 0 := by
    apply realCircle_connecting_injective I (kernel f) q hReal
    rw [map_zero]
    exact circleProduct_kernelExtZero_of_rect U V f I (q+1) hCircle _
  have he := congrArg (pb (kernel f) i.hom q) hz
  rw [map_zero,pb_comp,i.hom_inv_id] at he
  change (Abelian.Ext.mk₀ (𝟙 (G T))).comp e (zero_add q) = 0 at he
  rw [Abelian.Ext.mk₀_id_comp] at he
  exact he

#print axioms solidProbe_kernelExtZero_of_real_circle_rect


/-- Combined free and solid probe criterion for an arbitrary explicit
generator-sum map, with no solid-probe transport premise. -/
theorem probeExtZero_kernel_of_real_circle_rect (f : sumObj U ⟶ sumObj V) (q : ℕ)
    (hFree : ∀ (T : Profinite.{u}) (s : Finset (Discrete J)) (t : Finset (Discrete L)),
      (rectInc U s ≫ f) ≫ sumTrunc V t = rectInc U s ≫ f →
      ∀ e : Abelian.Ext (F T) (kernel (rectMap U V f s t)) q, e=0)
    (hReal : ∀ (T : Profinite.{u}),
      ∀ e : Abelian.Ext (realProductCondensed (SolidIntegerProduct.Index T))
        (kernel f) q, e=0)
    (hCircle : ∀ (T : Profinite.{u}) (s : Finset (Discrete J)) (t : Finset (Discrete L)),
      (rectInc U s ≫ f) ≫ sumTrunc V t = rectInc U s ≫ f →
      ∀ e : Abelian.Ext (circleProductCondensed (SolidIntegerProduct.Index T))
        (kernel (rectMap U V f s t)) (q+1), e=0) :
    ProbeExtZero (kernel f) q := by
  intro T
  constructor
  · intro e
    obtain ⟨s,t,h,b,hb⟩ := free_kernelExtSupport U V f T q e
    rw [← hb,hFree T s t h b,map_zero]
  · exact solidProbe_kernelExtZero_of_real_circle_rect U V f T q (hReal T) (hCircle T)

#print axioms probeExtZero_kernel_of_real_circle_rect

#print axioms solidProbe_kernelExtSupport_of_real
end CM
