import CMDGCondensedCM4P3CMGeneratorSumAcyclic

/-! Finite rectangles of an arbitrary generator-sum map. The source
and target inclusions are split monomorphisms in the ambient category.
No closure of solid objects under cokernels is required. -/
noncomputable section
set_option backward.isDefEq.respectTransparency false
set_option maxHeartbeats 1000000
open CategoryTheory Limits
open CMDG.CondensedCM5R0
universe u
namespace CM
attribute [local instance] Classical.decEq
private noncomputable instance : HasExt.{u+2} CM.Ambient.{u} := HasExt.standard _
variable {J L : Type (u+1)} (U : J → Profinite.{u}) (V : L → Profinite.{u})

abbrev rectFamily (s : Finset (Discrete J)) (j : s) := G (U j.val.as)
abbrev rectObj (s : Finset (Discrete J)) := ∐ rectFamily U s

def rectInc (s : Finset (Discrete J)) : rectObj U s ⟶ sumObj U :=
  Sigma.desc (fun j => Sigma.ι (sumFamily U) j.val.as)

def rectRet (s : Finset (Discrete J)) : sumObj U ⟶ rectObj U s :=
  Sigma.desc (fun j => if h : Discrete.mk j ∈ s then
    Sigma.ι (rectFamily U s) ⟨Discrete.mk j,h⟩ else 0)

theorem rectInc_ret (s : Finset (Discrete J)) :
    rectInc U s ≫ rectRet U s = 𝟙 _ := by
  apply Sigma.hom_ext
  rintro ⟨⟨j⟩,hj⟩
  simp [rectInc,rectRet,hj]

instance rectInc_mono (s : Finset (Discrete J)) : Mono (rectInc U s) := by
  constructor
  intro Z a b h
  have hh := congrArg (fun g => g ≫ rectRet U s) h
  simpa only [Category.assoc,rectInc_ret,Category.comp_id] using hh

theorem rectRet_inc (s : Finset (Discrete J)) :
    rectRet U s ≫ rectInc U s = sumTrunc U s := by
  apply Sigma.hom_ext
  intro j
  rw [← Category.assoc, sumTrunc_ι]
  by_cases h : Discrete.mk j ∈ s <;> simp [rectRet,rectInc,h]

theorem rectMap_finite (f : sumObj U ⟶ sumObj V) (s : Finset (Discrete J)) :
    ∃ t : Finset (Discrete L),
      (rectInc U s ≫ f) ≫ sumTrunc V t = rectInc U s ≫ f := by
  classical
  choose t ht using fun j : s =>
    solidSource_hom_targetFinite V (U j.val.as) (Sigma.ι (sumFamily U) j.val.as ≫ f)
  let w := Finset.univ.biUnion t
  refine ⟨w,?_⟩
  apply Sigma.hom_ext
  intro j
  simp only [← Category.assoc,rectInc,Sigma.ι_desc]
  have hj : t j ⊆ w := Finset.subset_biUnion_of_mem t (Finset.mem_univ j)
  calc
    (Sigma.ι (sumFamily U) j.val.as ≫ f) ≫ sumTrunc V w =
        ((Sigma.ι (sumFamily U) j.val.as ≫ f) ≫ sumTrunc V (t j)) ≫ sumTrunc V w := by
          rw [ht j]
    _ = Sigma.ι (sumFamily U) j.val.as ≫ f := by
      rw [Category.assoc,sumTrunc_absorb V hj,ht j]

def rectMap (f : sumObj U ⟶ sumObj V) (s : Finset (Discrete J))
    (t : Finset (Discrete L)) : rectObj U s ⟶ rectObj V t :=
  rectInc U s ≫ f ≫ rectRet V t

theorem rectMap_comm (f : sumObj U ⟶ sumObj V) (s : Finset (Discrete J))
    (t : Finset (Discrete L))
    (h : (rectInc U s ≫ f) ≫ sumTrunc V t = rectInc U s ≫ f) :
    rectMap U V f s t ≫ rectInc V t = rectInc U s ≫ f := by
  simpa only [rectMap,Category.assoc,rectRet_inc] using h

def rectKernelInc (f : sumObj U ⟶ sumObj V) (s : Finset (Discrete J))
    (t : Finset (Discrete L))
    (h : (rectInc U s ≫ f) ≫ sumTrunc V t = rectInc U s ≫ f) :
    kernel (rectMap U V f s t) ⟶ kernel f :=
  kernel.map _ _ (rectInc U s) (rectInc V t) (rectMap_comm U V f s t h)

theorem rectKernelInc_fac (f : sumObj U ⟶ sumObj V) (s : Finset (Discrete J))
    (t : Finset (Discrete L))
    (h : (rectInc U s ≫ f) ≫ sumTrunc V t = rectInc U s ≫ f) :
    rectKernelInc U V f s t h ≫ kernel.ι f =
      kernel.ι (rectMap U V f s t) ≫ rectInc U s := by
  simp [rectKernelInc]

theorem rectKernel_hom_factor (f : sumObj U ⟶ sumObj V)
    {A : CM.Ambient.{u}} (T : Profinite.{u}) (p : F T ⟶ A) [Epi p]
    (g : A ⟶ kernel f) :
    ∃ (s : Finset (Discrete J)) (t : Finset (Discrete L))
      (h : (rectInc U s ≫ f) ≫ sumTrunc V t = rectInc U s ≫ f)
      (b : A ⟶ kernel (rectMap U V f s t)),
      b ≫ rectKernelInc U V f s t h = g := by
  obtain ⟨s,hs⟩ := freeCover_hom_finite U T p (g ≫ kernel.ι f)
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

/-- Degree one for the free-profinite probe: every extension class is
pushed forward from a finite rectangle kernel. -/
theorem rectKernel_freeExtOne_factor (f : sumObj U ⟶ sumObj V)
    (T : Profinite.{u}) (e : Abelian.Ext (F T) (kernel f) 1) :
    ∃ (s : Finset (Discrete J)) (t : Finset (Discrete L))
      (h : (rectInc U s ≫ f) ≫ sumTrunc V t = rectInc U s ≫ f)
      (b : Abelian.Ext (F T) (kernel (rectMap U V f s t)) 1),
      pushExt (rectKernelInc U V f s t h) 1 b = e := by
  let S := stoneanPresentationShortComplex T
  let hS := stoneanPresentationShortExact T
  letI := freeStoneanPresentation_source_projective T
  have hz : (Abelian.Ext.mk₀ S.g).comp e (zero_add 1) = 0 :=
    Abelian.Ext.eq_zero_of_projective _
  obtain ⟨c,hc⟩ := Abelian.Ext.contravariant_sequence_exact₃ hS (kernel f) e hz
    (show 1+0=1 by rfl)
  obtain ⟨g,rfl⟩ := Abelian.Ext.homEquiv₀.symm.surjective c
  letI := stoneanCechRelationToKernel_epi T
  obtain ⟨s,t,h,b,hb⟩ := rectKernel_hom_factor U V f
    (stoneanPresentationCechPairs T) (stoneanCechRelationToKernel T) g
  refine ⟨s,t,h,hS.extClass.comp (Abelian.Ext.mk₀ b) (by rfl),?_⟩
  rw [boundary_push hS]
  change hS.extClass.comp ((Abelian.Ext.mk₀ b).comp
    (Abelian.Ext.mk₀ (rectKernelInc U V f s t h)) (add_zero 0)) (by rfl) = e
  rw [Abelian.Ext.mk₀_comp_mk₀,hb]
  exact hc

#print axioms rectKernel_freeExtOne_factor
#print axioms rectMap_finite
#print axioms rectKernel_hom_factor
end CM
