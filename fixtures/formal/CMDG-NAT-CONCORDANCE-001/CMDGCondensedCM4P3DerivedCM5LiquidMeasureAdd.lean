import CMDGCondensedCM4P3DerivedCM5LiquidMeasureShift

/-! Bounded additive operations on the positive-power integer measure balls.
The radius parameter is monotone and sums enlarge the budget additively.
No comparison with the real p-measure object is assumed. -/
noncomputable section
open scoped BigOperators
open CategoryTheory Limits
universe u
namespace CMDG.Liquid
variable {S T : Type u} [Fintype S] [Fintype T]

theorem prefixCost_radius_mono {r q : ℝ} (hr : 0 ≤ r) (h : r ≤ q)
    (N : ℕ) (a : Coefficients S) :
    prefixCost r N a ≤ prefixCost q N a := by
  unfold prefixCost
  apply Finset.sum_le_sum
  intro n _
  apply Finset.sum_le_sum
  intro s _
  exact mul_le_mul_of_nonneg_left (pow_le_pow_left₀ hr h _) (abs_nonneg _)

theorem ballSet_mono {r q c d : ℝ} (hr : 0 ≤ r) (hrq : r ≤ q)
    (hcd : c ≤ d) : BallSet (S:=S) q c ⊆ BallSet r d := by
  intro a ha N
  exact (prefixCost_radius_mono hr hrq N a).trans ((ha N).trans hcd)

theorem prefixCost_add_le (r : ℝ) (hr : 0 ≤ r) (N : ℕ)
    (a b : Coefficients S) :
    prefixCost r N (a+b) ≤ prefixCost r N a + prefixCost r N b := by
  unfold prefixCost
  rw [← Finset.sum_add_distrib]
  apply Finset.sum_le_sum
  intro n _
  rw [← Finset.sum_add_distrib]
  apply Finset.sum_le_sum
  intro s _
  change |((a n s + b n s : ℤ) : ℝ)| * r^(n+1) ≤
    |(a n s : ℝ)| * r^(n+1) + |(b n s : ℝ)| * r^(n+1)
  push_cast
  rw [← add_mul]
  exact mul_le_mul_of_nonneg_right (abs_add_le _ _) (pow_nonneg hr _)

theorem prefixCost_neg (r : ℝ) (N : ℕ) (a : Coefficients S) :
    prefixCost r N (-a) = prefixCost r N a := by
  unfold prefixCost
  apply Finset.sum_congr rfl
  intro n _
  apply Finset.sum_congr rfl
  intro s _
  change |((-a n s : ℤ) : ℝ)| * r^(n+1) = |(a n s : ℝ)| * r^(n+1)
  simp

theorem zero_mem_ballSet (r c : ℝ) (hc : 0 ≤ c) :
    (0 : Coefficients S) ∈ BallSet r c := by
  intro N
  simpa [prefixCost] using hc

theorem add_mem_ballSet {r c d : ℝ} (hr : 0 ≤ r) {a b : Coefficients S}
    (ha : a ∈ BallSet r c) (hb : b ∈ BallSet r d) :
    a+b ∈ BallSet r (c+d) := by
  intro N
  exact (prefixCost_add_le r hr N a b).trans (add_le_add (ha N) (hb N))

theorem neg_mem_ballSet {r c : ℝ} {a : Coefficients S}
    (ha : a ∈ BallSet r c) : -a ∈ BallSet r c := by
  intro N
  rw [prefixCost_neg]
  exact ha N

/-- The union of the bounded balls is an actual additive subgroup of
the integer coefficient product, rather than a single fixed ball. -/
def boundedCoefficients (r : ℝ) (hr : 0 ≤ r) :
    AddSubgroup (Coefficients S) where
  carrier := {a | ∃ c : ℝ, a ∈ BallSet r c}
  zero_mem' := ⟨0, zero_mem_ballSet r 0 le_rfl⟩
  add_mem' := by
    rintro a b ⟨c, ha⟩ ⟨d, hb⟩
    exact ⟨c+d, add_mem_ballSet hr ha hb⟩
  neg_mem' := by
    rintro a ⟨c, ha⟩
    exact ⟨c, neg_mem_ballSet ha⟩

#print axioms ballSet_mono
#print axioms add_mem_ballSet
#print axioms boundedCoefficients
end CMDG.Liquid
