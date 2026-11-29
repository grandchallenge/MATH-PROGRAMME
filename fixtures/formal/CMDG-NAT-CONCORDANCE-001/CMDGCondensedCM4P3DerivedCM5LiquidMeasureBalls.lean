import CMDGCondensedCM4P3DerivedCM5R0RealCircleCondensedComplex
import Mathlib.Topology.Instances.Int
import Mathlib.Topology.Category.Profinite.Basic

/-! The positive-power integer measure balls of Scholze, Analytic Geometry,
May 2026, p. 56, for finite S. Prefix bounds encode the full nonnegative
weighted series bound without assuming convergence. -/
noncomputable section
open scoped BigOperators
open Set
universe u
namespace CMDG.Liquid

variable {S T : Type u} [Fintype S] [Fintype T]

abbrev Coefficients (S : Type u) := ℕ → S → ℤ

def prefixCost (r : ℝ) (N : ℕ) (a : Coefficients S) : ℝ :=
  ∑ n ∈ Finset.range N, ∑ s : S, |(a n s : ℝ)| * r ^ (n+1)

def BallSet (r c : ℝ) : Set (Coefficients S) :=
  {a | ∀ N, prefixCost r N a ≤ c}

abbrev Ball (S : Type u) [Fintype S] (r c : ℝ) := ↥(BallSet (S:=S) r c)

theorem prefixCost_nonneg (r : ℝ) (hr : 0 ≤ r) (N : ℕ) (a : Coefficients S) :
    0 ≤ prefixCost r N a :=
  Finset.sum_nonneg fun _n _ => Finset.sum_nonneg fun _s _ =>
    mul_nonneg (abs_nonneg _) (pow_nonneg hr _)

theorem coordinate_le (r c : ℝ) (hr : 0 < r) {a : Coefficients S}
    (ha : a ∈ BallSet r c) (n : ℕ) (s : S) :
    |(a n s : ℝ)| * r^(n+1) ≤ c := by
  calc
    _ ≤ ∑ t : S, |(a n t : ℝ)| * r^(n+1) :=
      Finset.single_le_sum (fun t _ => mul_nonneg (abs_nonneg _) (pow_nonneg hr.le _)) (Finset.mem_univ s)
    _ ≤ prefixCost r (n+1) a :=
      Finset.single_le_sum (f := fun k => ∑ t : S, |(a k t : ℝ)| * r^(k+1))
        (fun k _ => Finset.sum_nonneg fun t _ =>
        mul_nonneg (abs_nonneg _) (pow_nonneg hr.le _)) (Finset.mem_range.mpr (Nat.lt_succ_self n))
    _ ≤ c := ha (n+1)

theorem prefixCost_continuous (r : ℝ) (N : ℕ) :
    Continuous (prefixCost (S:=S) r N) := by
  unfold prefixCost
  apply continuous_finsetSum
  intro n hn
  apply continuous_finsetSum
  intro s hs
  exact ((continuous_of_discreteTopology : Continuous (fun z : ℤ => (z : ℝ))).comp
    ((continuous_apply s).comp (continuous_apply n))).abs.mul continuous_const

theorem ballSet_closed (r c : ℝ) : IsClosed (BallSet (S:=S) r c) := by
  have h : BallSet (S:=S) r c = ⋂ N : ℕ, {a | prefixCost r N a ≤ c} := by
    ext a
    simp [BallSet]
  rw [h]
  exact isClosed_iInter fun n => isClosed_le (prefixCost_continuous r n) continuous_const

def coordinateBound (r c : ℝ) (n : ℕ) : ℤ := ⌈c / r^(n+1)⌉

theorem ballSet_subset_box (r c : ℝ) (hr : 0 < r) :
    BallSet (S:=S) r c ⊆
      Set.pi Set.univ (fun n : ℕ => Set.pi Set.univ
        (fun _ : S => Set.Icc (-coordinateBound r c n) (coordinateBound r c n))) := by
  intro a ha
  simp only [Set.mem_pi,Set.mem_univ,forall_const,Set.mem_Icc]
  intro n s
  have h := (le_div_iff₀ (pow_pos hr (n+1))).2 (coordinate_le r c hr ha n s)
  have hb : |(a n s : ℝ)| ≤ (coordinateBound r c n : ℝ) :=
    h.trans (Int.le_ceil _)
  constructor
  · exact_mod_cast (abs_le.mp hb).1
  · exact_mod_cast (abs_le.mp hb).2

theorem ballSet_compact (r c : ℝ) (hr : 0 < r) :
    IsCompact (BallSet (S:=S) r c) := by
  apply IsCompact.of_isClosed_subset _ (ballSet_closed r c) (ballSet_subset_box r c hr)
  have hbox : (Set.pi Set.univ (fun n : ℕ => Set.pi Set.univ
      (fun _ : S => Set.Icc (-coordinateBound r c n) (coordinateBound r c n)))) =
      {a | ∀ n, a n ∈ {b : S → ℤ | ∀ s, b s ∈
        Set.Icc (-coordinateBound r c n) (coordinateBound r c n)}} := by
    ext a
    simp only [Set.mem_pi, Set.mem_univ, true_implies, Set.mem_setOf_eq]
  rw [hbox]
  apply isCompact_pi_infinite
  intro n
  apply isCompact_pi_infinite
  intro s
  exact (Set.finite_Icc _ _).isCompact

def measureBallProfinite (S : Type u) [Fintype S] (r c : ℝ) (hr : 0 < r) :
    Profinite.{u} := by
  letI : CompactSpace (Ball S r c) := isCompact_iff_compactSpace.mp (ballSet_compact r c hr)
  exact Profinite.of (Ball S r c)

#print axioms ballSet_compact
#print axioms measureBallProfinite
end CMDG.Liquid
