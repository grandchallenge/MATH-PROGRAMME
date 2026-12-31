import CMDGCondensedCM4P3DerivedCM5LiquidMeasureLimit

/-! The action of T^{-1} on the positive-power quotient is the left
shift dropping the coefficient of T. Bound enlargement is exactly r^{-1}. -/
noncomputable section
open CategoryTheory Limits
open scoped BigOperators
universe u
namespace CMDG.Liquid
variable {S T : Type u} [Fintype S] [Fintype T]

def shiftDown (a : Coefficients S) : Coefficients S := fun n => a (n+1)

theorem degreeCost_shiftDown (r : ℝ) (a : Coefficients S) (n : ℕ) :
    r * degreeCost r (shiftDown a) n = degreeCost r a (n+1) := by
  unfold degreeCost shiftDown
  rw [Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro s _
  rw [pow_succ]
  ring

theorem prefixCost_shiftDown (r : ℝ) (a : Coefficients S) (N : ℕ) :
    r * prefixCost r N (shiftDown a) + degreeCost r a 0 = prefixCost r (N+1) a := by
  change r * (∑ n ∈ Finset.range N, degreeCost r (shiftDown a) n) +
      degreeCost r a 0 = ∑ n ∈ Finset.range (N+1), degreeCost r a n
  rw [Finset.mul_sum]
  simp_rw [degreeCost_shiftDown]
  exact (Finset.sum_range_succ' (degreeCost r a) N).symm

theorem shiftDown_mem (r c : ℝ) (hr : 0 < r) {a : Coefficients S}
    (ha : a ∈ BallSet r c) : shiftDown a ∈ BallSet r (c/r) := by
  intro N
  apply (le_div_iff₀ hr).2
  have h := prefixCost_shiftDown r a N
  have hc := ha (N+1)
  have hn := degreeCost_nonneg r hr.le a 0
  linarith

omit [Fintype S] in
theorem shiftDown_continuous : Continuous (shiftDown (S:=S)) :=
  continuous_pi fun n => continuous_apply (n+1)

omit [Fintype T] in
theorem shiftDown_push (f : S → T) (a : Coefficients S) :
    shiftDown (push f a) = push f (shiftDown a) := rfl

def ballShiftDown (r c : ℝ) (hr : 0 < r) :
    measureBallProfinite S r c hr ⟶ measureBallProfinite S r (c/r) hr :=
  CompHausLike.ofHom (X := measureBallProfinite S r c hr)
    (Y := measureBallProfinite S r (c/r) hr) _
    ⟨fun a => ⟨shiftDown a.val, shiftDown_mem r c hr a.property⟩,
      (shiftDown_continuous.comp continuous_subtype_val).subtype_mk _⟩

theorem ballShiftDown_natural (r c : ℝ) (hr : 0 < r) (f : S → T) :
    ballPush r c hr f ≫ ballShiftDown r c hr =
      ballShiftDown r c hr ≫ ballPush r (c/r) hr f := by
  ext a
  apply Subtype.ext
  exact shiftDown_push f a.val

attribute [local instance] quotientFintype

def measureShiftNat (X : Profinite.{u}) (r c : ℝ) (hr : 0 < r) :
    measureBallDiagram X r c hr ⟶ measureBallDiagram X r (c/r) hr where
  app Q := ballShiftDown r c hr
  naturality Q R f := ballShiftDown_natural r c hr (DiscreteQuotient.ofLE f.le)

def profiniteShiftDown (X : Profinite.{u}) (r c : ℝ) (hr : 0 < r) :
    profiniteMeasureBall X r c hr ⟶ profiniteMeasureBall X r (c/r) hr :=
  (profiniteMeasureBallIsLimit X r (c/r) hr).lift
    ((Cone.postcompose (measureShiftNat X r c hr)).obj
      (Profinite.limitCone (measureBallDiagram X r c hr)))

theorem profiniteShiftDown_projection (X : Profinite.{u}) (r c : ℝ) (hr : 0 < r)
    (Q : DiscreteQuotient X) :
    profiniteShiftDown X r c hr ≫ profiniteMeasureProjection X r (c/r) hr Q =
      profiniteMeasureProjection X r c hr Q ≫ ballShiftDown r c hr :=
  (profiniteMeasureBallIsLimit X r (c/r) hr).fac _ Q

#print axioms shiftDown_mem
#print axioms profiniteShiftDown_projection
end CMDG.Liquid
