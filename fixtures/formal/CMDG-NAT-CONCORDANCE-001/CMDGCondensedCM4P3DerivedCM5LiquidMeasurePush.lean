import CMDGCondensedCM4P3DerivedCM5LiquidMeasureBalls
import Mathlib.Topology.Category.Profinite.AsLimit

/-! Coefficientwise pushforward is contractive for the actual weighted
integer measure bounds, and is continuous and functorial. -/
noncomputable section
open scoped BigOperators
open CategoryTheory
universe u
namespace CMDG.Liquid
open Classical
variable {S T U : Type u} [Fintype S] [Fintype T] [Fintype U]

def push (f : S → T) (a : Coefficients S) : Coefficients T :=
  fun n t => ∑ s ∈ Finset.univ.filter (fun s => f s = t), a n s

theorem push_id (a : Coefficients S) : push id a = a := by
  classical
  funext n s
  unfold push
  apply Finset.sum_eq_single s
  · intro b hb hne
    exact False.elim (hne (Finset.mem_filter.mp hb).2)
  · simp

theorem push_comp (f : S → T) (g : T → U) (a : Coefficients S) :
    push g (push f a) = push (g ∘ f) a := by
  classical
  funext n u
  unfold push
  rw [Finset.sum_fiberwise_eq_sum_filter Finset.univ (Finset.univ.filter (fun t => g t = u)) f]
  congr 1
  ext s
  simp [Function.comp_def]

theorem push_prefixCost_le (r : ℝ) (hr : 0 ≤ r) (N : ℕ) (f : S → T)
    (a : Coefficients S) : prefixCost r N (push f a) ≤ prefixCost r N a := by
  classical
  unfold prefixCost
  apply Finset.sum_le_sum
  intro n hn
  calc
    ∑ t : T, |(push f a n t : ℝ)| * r^(n+1) ≤
        ∑ t : T, ∑ s ∈ Finset.univ.filter (fun s => f s = t), |(a n s : ℝ)| * r^(n+1) := by
      apply Finset.sum_le_sum
      intro t ht
      rw [← Finset.sum_mul]
      apply mul_le_mul_of_nonneg_right _ (pow_nonneg hr _)
      unfold push
      rw [Int.cast_sum]
      exact Finset.abs_sum_le_sum_abs _ _
    _ = _ := by
      rw [Finset.sum_fiberwise_of_maps_to (fun s _ => Finset.mem_univ (f s))]

omit [Fintype T] in
theorem push_continuous (f : S → T) : Continuous (push f) := by
  classical
  apply continuous_pi
  intro n
  apply continuous_pi
  intro t
  exact continuous_finsetSum _ fun s _ => (continuous_apply s).comp (continuous_apply n)

def ballPush (r c : ℝ) (hr : 0 < r) (f : S → T) :
    measureBallProfinite S r c hr ⟶ measureBallProfinite T r c hr :=
  CompHausLike.ofHom (X := measureBallProfinite S r c hr) (Y := measureBallProfinite T r c hr) _ ⟨fun a => ⟨push f a.val, fun N =>
    (push_prefixCost_le r hr.le N f a.val).trans (a.property N)⟩,
    ((push_continuous f).comp continuous_subtype_val).subtype_mk _⟩

theorem ballPush_id (r c : ℝ) (hr : 0 < r) :
    ballPush (S:=S) r c hr id = 𝟙 _ := by
  ext a
  apply Subtype.ext
  exact push_id a.val

theorem ballPush_comp (r c : ℝ) (hr : 0 < r) (f : S → T) (g : T → U) :
    ballPush r c hr f ≫ ballPush r c hr g = ballPush r c hr (g ∘ f) := by
  ext a
  apply Subtype.ext
  exact push_comp f g a.val

#print axioms push_prefixCost_le
#print axioms ballPush_comp
end CMDG.Liquid
