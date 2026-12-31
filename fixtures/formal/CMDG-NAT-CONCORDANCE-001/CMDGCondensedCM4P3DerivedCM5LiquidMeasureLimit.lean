import CMDGCondensedCM4P3DerivedCM5LiquidMeasurePush
import Mathlib.Topology.Algebra.InfiniteSum.Real

/-! The prefix model is exactly the summable weighted coefficient model.
Use all discrete quotients of an arbitrary profinite S to form the actual
bounded inverse-limit object of Lecture IX, with its limiting cone. -/
noncomputable section
open CategoryTheory Limits
open scoped BigOperators
universe u
namespace CMDG.Liquid

variable {S : Type u} [Fintype S]

def degreeCost (r : ℝ) (a : Coefficients S) (n : ℕ) : ℝ :=
  ∑ s : S, |(a n s : ℝ)| * r^(n+1)

theorem degreeCost_nonneg (r : ℝ) (hr : 0 ≤ r) (a : Coefficients S) (n : ℕ) :
    0 ≤ degreeCost r a n :=
  Finset.sum_nonneg fun s _ => mul_nonneg (abs_nonneg _) (pow_nonneg hr _)

theorem ballSet_iff_summable (r c : ℝ) (hr : 0 ≤ r) (a : Coefficients S) :
    a ∈ BallSet r c ↔ Summable (degreeCost r a) ∧ (∑' n, degreeCost r a n) ≤ c := by
  constructor
  · intro h
    exact ⟨summable_of_sum_range_le (degreeCost_nonneg r hr a) h,
      Real.tsum_le_of_sum_range_le (degreeCost_nonneg r hr a) h⟩
  · rintro ⟨hs,hc⟩ N
    exact (hs.sum_le_tsum (Finset.range N) (fun n _ => degreeCost_nonneg r hr a n)).trans hc

local instance quotientFintype (X : Profinite.{u}) (Q : DiscreteQuotient X) : Fintype Q :=
  Fintype.ofFinite Q

def measureBallDiagram (X : Profinite.{u}) (r c : ℝ) (hr : 0 < r) :
    DiscreteQuotient X ⥤ Profinite.{u} where
  obj Q := measureBallProfinite Q r c hr
  map f := ballPush r c hr (DiscreteQuotient.ofLE f.le)
  map_id Q := by
    rw [DiscreteQuotient.ofLE_refl]
    exact ballPush_id r c hr
  map_comp f g := by
    rw [ballPush_comp]
    congr 1
    funext a
    exact (DiscreteQuotient.ofLE_ofLE f.le g.le a).symm

def profiniteMeasureBall (X : Profinite.{u}) (r c : ℝ) (hr : 0 < r) : Profinite.{u} :=
  (Profinite.limitCone (measureBallDiagram X r c hr)).pt

def profiniteMeasureProjection (X : Profinite.{u}) (r c : ℝ) (hr : 0 < r)
    (Q : DiscreteQuotient X) :
    profiniteMeasureBall X r c hr ⟶ measureBallProfinite Q r c hr :=
  (Profinite.limitCone (measureBallDiagram X r c hr)).π.app Q

def profiniteMeasureBallIsLimit (X : Profinite.{u}) (r c : ℝ) (hr : 0 < r) :
    IsLimit (Profinite.limitCone (measureBallDiagram X r c hr)) :=
  Profinite.limitConeIsLimit _

#print axioms ballSet_iff_summable
#print axioms profiniteMeasureBallIsLimit
end CMDG.Liquid
