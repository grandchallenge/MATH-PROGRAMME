import CMDGCondensedCM4P3CMTargetSupportTransfer
import CMDGCondensedCM4P3DerivedCM5R0BreenDeligneCircleGroup

noncomputable section
set_option backward.isDefEq.respectTransparency false
set_option maxHeartbeats 800000
open CategoryTheory Limits
open CMDG.CondensedCM5R0
open CMDG.CondensedCM5R0.BreenDeligneProbe
open CMDG.CondensedCM5R0.AcyclicResolution
open CMDG.CondensedCM5R0.RealCircleStoneanPresheaf
open CMDG.CondensedCM5R0.CompactCover.CircleContinuity
universe u
namespace CM
attribute [local instance] Classical.decEq
private noncomputable instance : HasExt.{u+2} CM.Ambient.{u} := HasExt.standard _
variable {J : Type (u+1)} (U : J → Profinite.{u})

theorem finiteCoproduct_targetFinite {L : Type u} [Fintype L]
    (X : L → CM.Ambient.{u}) (n : ℕ) (h : ∀ l, TargetFinite U (X l) n) :
    TargetFinite U (∐ X) n := by
  intro e
  choose s hs using fun l => h l (pb (sumObj U) (Sigma.ι X l) n e)
  let t := Finset.univ.biUnion s
  refine ⟨t,?_⟩
  apply sub_eq_zero.mp
  apply coproduct_ext_detect n X (sumObj U)
  intro l
  change pb (sumObj U) (Sigma.ι X l) n (pushExt (sumTrunc U t) n e - e) = 0
  rw [map_sub,pull_push_comm]
  have ht : s l ⊆ t := fun i hi => Finset.mem_biUnion.mpr ⟨l,Finset.mem_univ _,hi⟩
  rw [fixed_mono U ht _ (hs l),sub_self]

theorem finiteFin_targetFinite {k : ℕ} (X : Fin k → CM.Ambient.{u}) (n : ℕ)
    (h : ∀ l, TargetFinite U (X l) n) : TargetFinite U (∐ X) n := by
  let Y (l : ULift.{u} (Fin k)) := X l.down
  let i : (∐ Y) ≅ (∐ X) := Sigma.whiskerEquiv
    (f := Y) (g := X) (Equiv.ulift : ULift.{u} (Fin k) ≃ Fin k) (fun _ => Iso.refl _)
  exact targetFinite_iso U i n (finiteCoproduct_targetFinite U Y n (fun l => h l.down))

theorem circle_term_targetFinite (I : Type u) (S : Profinite.{u}) (B : UniversalBD.{u})
    (n q : ℕ) : TargetFinite U ((circleResolution I S B).term n) q := by
  apply targetFinite_iso U (circleTermIso I S (B.arity n)) q
  exact finiteFin_targetFinite U _ q (fun j =>
    compactFree_targetFinite U (circlePowerT S I (B.arity n j)) q)

theorem circle_targetFinite (I : Type u) (q : ℕ) :
    TargetFinite U (circleProductCondensed I) q := by
  apply targetFinite_iso U (pointCircleIso I) q
  exact resolution_targetFinite U (circleResolution I pointProbe actualUniversalBD)
    (circle_term_targetFinite U I pointProbe actualUniversalBD) q 0

-- Transport scalar vanishing to the actual product coefficients.
theorem gs_target_ext_zero {A : CM.Ambient.{u}} (S : Profinite.{u}) (q : ℕ)
    (h : ∀ e : Abelian.Ext A discreteIntegerCoeff q, e=0)
    (e : Abelian.Ext A (G S) q) : e=0 := by
  let i := gsFreeSolidToCoefficientProductIso S
  have hz : pushExt i.hom q e = 0 := by
    apply product_ext_detect _ q A
    intro j
    exact h _
  have hh := congrArg (pushExt i.inv q) hz
  rw [map_zero,pushExt_comp,Iso.hom_inv_id] at hh
  change e.comp (Abelian.Ext.mk₀ (𝟙 _)) (add_zero q) = 0 at hh
  rw [Abelian.Ext.comp_mk₀_id] at hh
  exact hh

theorem circle_extHigh_sum_zero (I : Type u) (q : ℕ)
    (e : Abelian.Ext (circleProductCondensed I) (sumObj U) (q+2)) : e=0 := by
  apply targetFinite_detect U _ (circle_targetFinite U I _) e
  intro j
  exact gs_target_ext_zero (U j) _ (FiniteTorusBoundary.circle_extHigh_zero I actualUniversalBD q) _

#print axioms circle_targetFinite
#print axioms circle_extHigh_sum_zero
end CM
