import CMDGCondensedCM4P3CMSolidGeneratorPresentation
import CMDGCondensedCM4P3DerivedCM5R0CompactCoverExtClasses

/-! Finite **target** support for Ext out of compact free objects.
Use the genuine compact-cover tower, not projectivity of its terms. -/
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
abbrev sumFamily := fun j => G (U j)
abbrev sumObj := ∐ sumFamily U

def sumTrunc (s : Finset (Discrete J)) : sumObj U ⟶ sumObj U :=
  Sigma.desc fun j => if Discrete.mk j ∈ s then Sigma.ι (sumFamily U) j else 0

theorem sumTrunc_ι (s : Finset (Discrete J)) (j : J) :
    Sigma.ι (sumFamily U) j ≫ sumTrunc U s =
      if Discrete.mk j ∈ s then Sigma.ι (sumFamily U) j else 0 := by
  simp [sumTrunc]

theorem sumTrunc_absorb {s t : Finset (Discrete J)} (h : s ⊆ t) :
    sumTrunc U s ≫ sumTrunc U t = sumTrunc U s := by
  apply Sigma.hom_ext
  intro j
  rw [← Category.assoc,sumTrunc_ι]
  by_cases hj : Discrete.mk j ∈ s
  · rw [if_pos hj,sumTrunc_ι,if_pos (h hj)]
  · rw [if_neg hj,zero_comp]

theorem sumTrunc_comm {s t : Finset (Discrete J)} :
    sumTrunc U s ≫ sumTrunc U t = sumTrunc U t ≫ sumTrunc U s := by
  apply Sigma.hom_ext
  intro j
  simp only [← Category.assoc,sumTrunc_ι]
  by_cases hs : Discrete.mk j ∈ s <;> by_cases ht : Discrete.mk j ∈ t <;>
    simp [hs,ht,sumTrunc_ι]

def pushExt {A B C : CM.Ambient.{u}} (f : B ⟶ C) (n : ℕ) :
    Abelian.Ext A B n →+ Abelian.Ext A C n :=
  (Abelian.Ext.mk₀ f).postcomp A (add_zero n)

theorem pushExt_comp {A B C D : CM.Ambient.{u}} (f : B ⟶ C) (g : C ⟶ D) (n : ℕ)
    (e : Abelian.Ext A B n) :
    pushExt g n (pushExt f n e) = pushExt (f ≫ g) n e := by
  change (e.comp (Abelian.Ext.mk₀ f) (add_zero n)).comp (Abelian.Ext.mk₀ g) (add_zero n) = _
  rw [Abelian.Ext.comp_assoc_of_third_deg_zero,Abelian.Ext.mk₀_comp_mk₀]
  rfl

def TargetFinite (A : CM.Ambient.{u}) (n : ℕ) : Prop :=
  ∀ e : Abelian.Ext A (sumObj U) n, ∃ s : Finset (Discrete J), pushExt (sumTrunc U s) n e = e

theorem fixed_mono {A : CM.Ambient.{u}} {n : ℕ} {s t : Finset (Discrete J)}
    (h : s ⊆ t) (e : Abelian.Ext A (sumObj U) n)
    (he : pushExt (sumTrunc U s) n e = e) :
    pushExt (sumTrunc U t) n e = e := by
  rw [← he, pushExt_comp, sumTrunc_absorb U h]

theorem freeCover_hom_finite (T : Profinite.{u}) {A : CM.Ambient.{u}}
    (p : F T ⟶ A) [Epi p] (f : A ⟶ sumObj U) :
    ∃ s : Finset (Discrete J), f ≫ sumTrunc U s = f := by
  obtain ⟨s,b,hb⟩ := epi_free_finiteSupport (sumFamily U) T p f
  refine ⟨s,?_⟩
  rw [← hb, Category.assoc]
  congr 1
  apply Sigma.hom_ext
  intro j
  -- inc is the finite-subsum inclusion, hence each leg belongs to s.
  change Sigma.ι (fun i : s => sumFamily U i.val.as) j ≫
    (Sigma.desc (fun i : s => Sigma.ι (sumFamily U) i.val.as) ≫ sumTrunc U s) =
    Sigma.ι (fun i : s => sumFamily U i.val.as) j ≫
      Sigma.desc (fun i : s => Sigma.ι (sumFamily U) i.val.as)
  rw [Sigma.ι_desc_assoc, Sigma.ι_desc, sumTrunc_ι]
  exact if_pos j.property

theorem freeCover_ext_zero_finite (T : Profinite.{u}) {A : CM.Ambient.{u}}
    (p : F T ⟶ A) [Epi p] : TargetFinite U A 0 := by
  intro e
  obtain ⟨f,rfl⟩ := Abelian.Ext.homEquiv₀.symm.surjective e
  obtain ⟨s,hs⟩ := freeCover_hom_finite U T p f
  refine ⟨s,?_⟩
  change (Abelian.Ext.mk₀ f).comp (Abelian.Ext.mk₀ (sumTrunc U s)) (add_zero 0) = _
  rw [Abelian.Ext.mk₀_comp_mk₀,hs]
  rfl

theorem boundary_push {S : ShortComplex CM.Ambient.{u}} (hS : S.ShortExact)
    {B C : CM.Ambient.{u}} (f : B ⟶ C) (n : ℕ)
    (e : Abelian.Ext S.X₁ B n) :
    pushExt f (n+1) (hS.extClass.comp e (by omega : 1+n=n+1)) =
      hS.extClass.comp (pushExt f n e) (by omega : 1+n=n+1) := by
  change (hS.extClass.comp e (by omega : 1+n=n+1)).comp (Abelian.Ext.mk₀ f) (add_zero (n+1)) =
    hS.extClass.comp (e.comp (Abelian.Ext.mk₀ f) (add_zero n)) (by omega : 1+n=n+1)
  rw [Abelian.Ext.comp_assoc_of_third_deg_zero]

open CompactCover in
theorem compactTower_finite (P : Profinite.{u}) (T : CompHaus.{u})
    (p : profiniteToCompHaus.obj P ⟶ T) [Epi p] (q : ℕ) :
    ∀ n, TargetFinite U (towerObj P T p n) q := by
  induction q with
  | zero =>
    intro n
    cases n with
    | zero =>
      exact @freeCover_ext_zero_finite _ U (compactRelationProfinite P T p 0) _
        (aug P T p) (compactFreeCechAugmentationEpi P T p)
    | succ n =>
      exact @freeCover_ext_zero_finite _ U (compactRelationProfinite P T p (n+1)) _
        (syzygyCover P T p n) (cover_epi P T p n)
  | succ q ih =>
    intro n e
    let hS := tower_shortExact P T p n
    have hz : (Abelian.Ext.mk₀ (towerSeq P T p n).g).comp e (zero_add (q+1)) = 0 :=
      (freeAndSyzygy_extPositive_sumG_zero U q).1 _ _
    obtain ⟨b,hb⟩ := Abelian.Ext.contravariant_sequence_exact₃ hS (sumObj U) e hz
      (by omega : 1+q=q+1)
    obtain ⟨s,hs⟩ := ih (n+1) b
    refine ⟨s,?_⟩
    rw [← hb]
    exact (boundary_push hS (sumTrunc U s) q b).trans
      (congrArg (fun x => hS.extClass.comp x (by omega : 1+q=q+1)) hs)

theorem compactFree_targetFinite (T : CompHaus.{u}) (q : ℕ) :
    TargetFinite U (CompactCover.compactFreeFunctor.obj T) q := by
  letI := CompHaus.presentation.epi_π T
  exact compactTower_finite U (Stonean.toProfinite.obj T.presentation) T
    (CompHaus.presentation.π T) q 0

#print axioms compactFree_targetFinite
end CM
