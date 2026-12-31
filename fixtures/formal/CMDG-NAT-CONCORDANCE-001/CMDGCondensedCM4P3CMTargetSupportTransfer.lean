import CMDGCondensedCM4P3CMCompactSumExt
import CMDGCondensedCM4P3DerivedCM5R0ResolutionFiniteSupport

noncomputable section
set_option backward.isDefEq.respectTransparency false
set_option maxHeartbeats 800000
open CategoryTheory Limits
open CMDG.CondensedCM5R0
universe u
namespace CM
attribute [local instance] Classical.decEq
private noncomputable instance : HasExt.{u+2} CM.Ambient.{u} := HasExt.standard _
variable {J : Type (u+1)} (U : J → Profinite.{u})

theorem sumTrunc_eq_sum (s : Finset (Discrete J)) :
    sumTrunc U s = ∑ j : s, Sigma.π (sumFamily U) j.val.as ≫ Sigma.ι (sumFamily U) j.val.as := by
  apply Sigma.hom_ext
  intro j
  rw [sumTrunc_ι,Preadditive.comp_sum]
  by_cases hj : Discrete.mk j ∈ s
  · rw [if_pos hj, Finset.sum_eq_single (⟨Discrete.mk j,hj⟩ : s)]
    · simp
    · intro i _ hi
      have h : j ≠ i.val.as := by
        intro he
        apply hi
        apply Subtype.ext
        exact Discrete.ext he.symm
      rw [Sigma.ι_π_of_ne_assoc _ h,zero_comp]
    · simp
  · rw [if_neg hj]
    symm
    apply Finset.sum_eq_zero
    intro i _
    have h : j ≠ i.val.as := by
      intro he
      apply hj
      exact (Discrete.ext he : Discrete.mk j = i.val) ▸ i.property
    rw [Sigma.ι_π_of_ne_assoc _ h,zero_comp]

theorem targetFinite_detect {A : CM.Ambient.{u}} (n : ℕ)
    (h : TargetFinite U A n) (e : Abelian.Ext A (sumObj U) n)
    (hz : ∀ j, pushExt (Sigma.π (sumFamily U) j) n e = 0) : e=0 := by
  obtain ⟨s,hs⟩ := h e
  rw [← hs,sumTrunc_eq_sum]
  change e.comp (Abelian.Ext.mk₀ _) (add_zero n) = 0
  rw [Abelian.Ext.mk₀_sum,Abelian.Ext.comp_sum]
  apply Finset.sum_eq_zero
  intro j _
  rw [← Abelian.Ext.mk₀_comp_mk₀, ← Abelian.Ext.comp_assoc_of_third_deg_zero]
  change (pushExt (Sigma.π (sumFamily U) j.val.as) n e).comp _ _ = _
  rw [hz,Abelian.Ext.zero_comp]

theorem pull_push_comm {A B C D : CM.Ambient.{u}} (f : A ⟶ B) (g : C ⟶ D) (n : ℕ)
    (e : Abelian.Ext B C n) :
    AcyclicResolution.pb D f n (pushExt g n e) =
      pushExt g n (AcyclicResolution.pb C f n e) := by
  change (Abelian.Ext.mk₀ f).comp (e.comp (Abelian.Ext.mk₀ g) (add_zero n)) (zero_add n) =
    ((Abelian.Ext.mk₀ f).comp e (zero_add n)).comp (Abelian.Ext.mk₀ g) (add_zero n)
  rw [Abelian.Ext.comp_assoc_of_third_deg_zero]

theorem targetFinite_iso {A B : CM.Ambient.{u}} (i : A ≅ B) (n : ℕ)
    (h : TargetFinite U A n) : TargetFinite U B n := by
  intro e
  obtain ⟨s,hs⟩ := h (AcyclicResolution.pb (sumObj U) i.hom n e)
  refine ⟨s,?_⟩
  have he := congrArg (AcyclicResolution.pb (sumObj U) i.inv n) hs
  rw [← pull_push_comm, AcyclicResolution.pb_comp, Iso.inv_hom_id,
    AcyclicResolution.pb_comp, Iso.inv_hom_id] at he
  simpa [AcyclicResolution.pb,Abelian.Ext.mk₀_id_comp] using he

open AcyclicResolution in
theorem resolution_targetFinite (R : Resolution.{u}) (ht : ∀ n q, TargetFinite U (R.term n) q)
    (q : ℕ) : ∀ n, TargetFinite U (tower R n) q := by
  induction q with
  | zero =>
    intro n e
    obtain ⟨s,hs⟩ := ht n 0 (pb (sumObj U) (towerCover R n) 0 e)
    refine ⟨s,?_⟩
    letI := towerCover_epi R n
    apply Abelian.Ext.precomp_mk₀_injective_of_epi (sumObj U) (towerCover R n)
    exact (pull_push_comm (towerCover R n) (sumTrunc U s) 0 e).trans hs
  | succ q ih =>
    intro n e
    let p := towerCover R n
    obtain ⟨s,hs⟩ := ht n (q+1) (pb (sumObj U) p (q+1) e)
    let a := pushExt (sumTrunc U s) (q+1) e
    have ha : pushExt (sumTrunc U s) (q+1) a = a := by
      dsimp [a]
      rw [pushExt_comp,sumTrunc_absorb U (Finset.Subset.refl s)]
    have hz : pb (sumObj U) p (q+1) (e-a) = 0 := by
      rw [map_sub]
      dsimp [a]
      rw [pull_push_comm,hs,sub_self]
    obtain ⟨b,hb⟩ := Abelian.Ext.contravariant_sequence_exact₃
      (seq_shortExact R n) (sumObj U) (e-a) hz (by omega : 1+q=q+1)
    obtain ⟨t,hT⟩ := ih (n+1) b
    let c := (seq_shortExact R n).extClass.comp b (by omega : 1+q=q+1)
    have hc : pushExt (sumTrunc U t) (q+1) c = c := by
      exact (boundary_push (seq_shortExact R n) (sumTrunc U t) q b).trans
        (congrArg (fun x => (seq_shortExact R n).extClass.comp x (by omega : 1+q=q+1)) hT)
    have he : a+c=e := by
      dsimp [c]
      rw [hb]
      abel
    refine ⟨s ∪ t,?_⟩
    rw [← he,map_add, fixed_mono U Finset.subset_union_left a ha,
      fixed_mono U Finset.subset_union_right c hc]

#print axioms targetFinite_detect
#print axioms resolution_targetFinite
end CM
