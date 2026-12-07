import CMDGCondensedCM4P3CMRealBoxKernelSupport

/-! The full real-product obstruction can be localized to compact-box
Ext on compatible finite rectangles, through the required finite degree.
This is a sufficient criterion, not unconditional kernel acyclicity. -/
noncomputable section
set_option backward.isDefEq.respectTransparency false
set_option maxHeartbeats 1500000
open CategoryTheory Limits
open CMDG.CondensedCM5R0
open CMDG.CondensedCM5R0.CompactCover
open CMDG.CondensedCM5R0.RealProductProjection
open CMDG.CondensedCM5R0.RealCircleStoneanPresheaf
open CMDG.CondensedCM5R0.BreenDeligneProbe
open CMDG.CondensedCM5R0.AcyclicResolution
universe u
namespace CM
attribute [local instance] Classical.decEq
private noncomputable instance : HasExt.{u+2} CM.Ambient.{u} := HasExt.standard _
variable {J L : Type (u+1)} (U : J → Profinite.{u}) (V : L → Profinite.{u})
variable (f : sumObj U ⟶ sumObj V) (q : ℕ)
variable (h : RectCompactBoxAcyclic U V f q)
include h

theorem powerFamily_kernelExtZero_bounded (S : Profinite.{u}) (I : Type u)
    {k : ℕ} (arity : Fin k → ℕ) (l : ℕ) (hl : l ≤ q)
    (e : Abelian.Ext (∐ powerFamily S I arity) (kernel f) (l+1)) : e=0 := by
  let X (j : ULift.{u} (Fin k)) : CM.Ambient.{u} := powerFamily S I arity j.down
  let iso : (∐ powerFamily S I arity) ≅ (∐ X) :=
    Sigma.whiskerEquiv (f := powerFamily S I arity) (g := X)
      (Equiv.ulift.symm : Fin k ≃ ULift.{u} (Fin k)) (fun _ => Iso.refl _)
  exact ext_zero_of_source_retract iso.hom iso.inv iso.hom_inv_id (l+1)
    (coproduct_extPositive_zero X (kernel f) l (fun j =>
      freeProbeReal_kernelExtZero_bounded U V S (Fin (arity j.down) × I) f q h l hl)) e

namespace KernelRealResolution
variable {S : Profinite.{u}} {I : Type u} (B : FiniteTypeRealResolution S I)

theorem term_extZero_bounded (n l : ℕ) (hl : l ≤ q)
    (e : Abelian.Ext (B.resolution.term n) (kernel f) (l+1)) : e=0 :=
  ext_zero_of_source_retract (B.termIso n).hom (B.termIso n).inv
    (B.termIso n).hom_inv_id (l+1)
    (powerFamily_kernelExtZero_bounded U V f q h S I (B.arity n) l hl) e

theorem reduced_term_extZero_bounded (n l : ℕ) (hl : l ≤ q)
    (e : Abelian.Ext (B.zeroSplit.K n) (kernel f) (l+1)) : e=0 :=
  ext_zero_of_source_retract (B.zeroSplit.i n) (B.zeroSplit.r n)
    (B.zeroSplit.ir n) (l+1) (term_extZero_bounded U V f q h B n l hl) e

omit h in
theorem reduced_term_kernelHomZero (n : ℕ)
    (g : B.zeroSplit.K n ⟶ kernel f) : g=0 := by
  apply (cancel_mono (kernel.ι f)).1
  rw [zero_comp]
  exact SumRealResolution.reduced_term_homZero U B n _

theorem target_kernelExtZero_bounded (l : ℕ) (hl : l ≤ q)
    (e : Abelian.Ext B.resolution.target (kernel f) (l+1)) : e=0 := by
  apply resolution_tower_extZero_bounded B.zeroSplit.reducedResolution (kernel f)
    _ l (fun n k hk => reduced_term_extZero_bounded U V f q h B n k (le_trans hk hl)) 0 e
  intro n g hg
  refine ⟨0,?_⟩
  rw [comp_zero]
  exact (reduced_term_kernelHomZero U V f B (n+1) g).symm
end KernelRealResolution

theorem realGroup_kernelExtZero_of_compact_rect (I : Type u)
    (l : ℕ) (hl : l ≤ q)
    (e : Abelian.Ext (realProductCondensed I) (kernel f) (l+1)) : e=0 :=
  ext_zero_of_source_retract (pointRealIso I).inv (pointRealIso I).hom
    (pointRealIso I).inv_hom_id (l+1)
    (KernelRealResolution.target_kernelExtZero_bounded U V f q h
      (realBD pointProbe I actualUniversalBD) l hl) e

omit h in
theorem probeExtZero_kernel_of_compact_circle_rect
    (hBox : RectCompactBoxAcyclic U V f 2)
    (hFree : ∀ (T : Profinite.{u}) (s : Finset (Discrete J)) (t : Finset (Discrete L)),
      (rectInc U s ≫ f) ≫ sumTrunc V t = rectInc U s ≫ f →
      ∀ e : Abelian.Ext (F T) (kernel (rectMap U V f s t)) 3, e=0)
    (hCircle : ∀ (T : Profinite.{u}) (s : Finset (Discrete J)) (t : Finset (Discrete L)),
      (rectInc U s ≫ f) ≫ sumTrunc V t = rectInc U s ≫ f →
      ∀ e : Abelian.Ext
        (circleProductCondensed (SolidIntegerProduct.Index T))
        (kernel (rectMap U V f s t)) 4, e=0) :
    ProbeExtZero (kernel f) 3 :=
  probeExtZero_kernel_of_real_circle_rect U V f 3 hFree
    (fun T => realGroup_kernelExtZero_of_compact_rect U V f 2 hBox
      (SolidIntegerProduct.Index T) 2 (by rfl)) hCircle


omit h in
theorem rectCompactBox_implies_free (hBox : RectCompactBoxAcyclic U V f q)
    (T : Profinite.{u}) (s : Finset (Discrete J)) (t : Finset (Discrete L))
    (hs : (rectInc U s ≫ f) ≫ sumTrunc V t = rectInc U s ≫ f)
    (l : ℕ) (hl : l ≤ q)
    (e : Abelian.Ext (F T) (kernel (rectMap U V f s t)) (l+1)) : e=0 := by
  let I := PUnit.{u+1}
  let r := zeroRadius I
  let a : F T ⟶ compactFreeFunctor.obj (radiusBox T I r) :=
    compactFreeFunctor.map (radiusZero T I r)
  let b : compactFreeFunctor.obj (radiusBox T I r) ⟶ F T :=
    compactFreeFunctor.map (radiusProjection T I r)
  have hab : a ≫ b = 𝟙 _ := by
    change compactFreeFunctor.map (radiusZero T I r) ≫
      compactFreeFunctor.map (radiusProjection T I r) =
        𝟙 (compactFreeFunctor.obj (profiniteToCompHaus.obj T))
    rw [← Functor.map_comp,radiusZero_projection]
    exact compactFreeFunctor.map_id _
  exact ext_zero_of_source_retract a b hab (l+1)
    (hBox T I r s t hs l hl) e

omit h in
theorem probeExtZero_kernel_of_two_rect_conditions
    (hBox : RectCompactBoxAcyclic U V f 2)
    (hCircle : ∀ (T : Profinite.{u}) (s : Finset (Discrete J)) (t : Finset (Discrete L)),
      (rectInc U s ≫ f) ≫ sumTrunc V t = rectInc U s ≫ f →
      ∀ e : Abelian.Ext
        (circleProductCondensed (SolidIntegerProduct.Index T))
        (kernel (rectMap U V f s t)) 4, e=0) :
    ProbeExtZero (kernel f) 3 :=
  probeExtZero_kernel_of_compact_circle_rect U V f hBox
    (fun T s t hs => rectCompactBox_implies_free U V f 2 hBox T s t hs 2 (by rfl))
    hCircle

#print axioms rectCompactBox_implies_free
#print axioms probeExtZero_kernel_of_two_rect_conditions
#print axioms realGroup_kernelExtZero_of_compact_rect
#print axioms probeExtZero_kernel_of_compact_circle_rect
end CM
