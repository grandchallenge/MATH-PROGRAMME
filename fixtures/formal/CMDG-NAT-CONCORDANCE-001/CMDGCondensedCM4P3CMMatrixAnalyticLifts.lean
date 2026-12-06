import CMDGCondensedCM4P3CMIntegerMatrix

/-! Lift every genuine condensed integer-product map to its real and
circle products via the recovered row-finite integer matrix. -/
noncomputable section
set_option backward.isDefEq.respectTransparency false
set_option maxHeartbeats 800000
open CategoryTheory Limits
open CMDG.CondensedCM5R0
open CMDG.CondensedCM5R0.RealCircleStoneanPresheaf
open CMDG.CondensedCM5R0.RealCircleFiniteCoordinateNaturality
universe u
namespace CM
variable {I J : Type u}
attribute [local instance] Classical.decEq
abbrev TopProd (I : Type u) (M : Type) := ULift.{u+1,u} (I → M)
variable (a : J → I →₀ ℤ)

def matrixTopHom (M : Type) [AddCommGroup M] : TopProd I M →+ TopProd J M where
  toFun x := ⟨fun j => ∑ i ∈ (a j).support, a j i • x.down i⟩
  map_zero' := by
    apply ULift.ext
    funext j
    simp
  map_add' x y := by
    apply ULift.ext
    funext j
    change (∑ i ∈ (a j).support, a j i • (x.down i + y.down i)) = _
    simp only [zsmul_add,Finset.sum_add_distrib]
    rfl

theorem matrixTopHom_continuous (M : Type) [AddCommGroup M] [TopologicalSpace M]
    [IsTopologicalAddGroup M] : Continuous (matrixTopHom a M) := by
  apply continuous_uliftUp.comp
  apply continuous_pi
  intro j
  apply continuous_finsetSum
  intro i hi
  exact (continuous_const_smul (a j i)).comp ((continuous_apply i).comp continuous_uliftDown)

theorem matrixTopHom_natural {M N : Type} [AddCommGroup M] [AddCommGroup N]
    (h : M →+ N) (x : TopProd I M) (j : J) :
    h ((matrixTopHom a M x).down j) =
      (matrixTopHom a N ⟨fun i => h (x.down i)⟩).down j := by
  change h (∑ i ∈ (a j).support, a j i • x.down i) =
    ∑ i ∈ (a j).support, a j i • h (x.down i)
  simp

theorem int_real_matrix_square :
    (matrixTopHom a ℝ).comp (intProductTopHom I) =
      (intProductTopHom J).comp (matrixTopHom a ℤ) := by
  apply AddMonoidHom.ext
  intro x
  apply ULift.ext
  funext j
  exact (matrixTopHom_natural a (Int.castAddHom ℝ) x j).symm

theorem real_circle_matrix_square :
    (matrixTopHom a UnitAddCircle).comp (realProductTopHom I) =
      (realProductTopHom J).comp (matrixTopHom a ℝ) := by
  apply AddMonoidHom.ext
  intro x
  apply ULift.ext
  funext j
  exact (matrixTopHom_natural a (QuotientAddGroup.mk' (AddSubgroup.zmultiples (1 : ℝ))) x j).symm

local instance (L : Type u) (M : Type) [AddCommGroup M] [TopologicalSpace M] [IsTopologicalAddGroup M] : IsTopologicalAddGroup (TopProd L M) := ⟨⟩

def matrixMap (M : Type) [AddCommGroup M] [TopologicalSpace M] [IsTopologicalAddGroup M] :
    condensedTopologicalGroupViaSheaf (TopProd I M) ⟶
      condensedTopologicalGroupViaSheaf (TopProd J M) :=
  condensedGroupMap _ (matrixTopHom a M) (matrixTopHom_continuous a M)

theorem integerMap_eq_matrix (f : ZProd I ⟶ ZProd J) :
    matrixMap (integerMatrix I J f) ℤ = f := by
  apply pointMap_ext
  rw [matrixMap,pointMap_induced]
  apply AddMonoidHom.ext
  intro x
  apply ULift.ext
  funext j
  change (∑ i ∈ (integerMatrix I J f j).support, integerMatrix I J f j i • x.down i) =
    (pointMap f x).down j
  rw [integerMatrix_apply]
  simp only [zsmul_eq_mul, Int.cast_id]

theorem integer_real_square :
    condensedIntegerToReal I ≫ matrixMap a ℝ =
      matrixMap a ℤ ≫ condensedIntegerToReal J := by
  apply pointMap_ext
  rw [pointMap_comp,pointMap_comp]
  unfold condensedIntegerToReal matrixMap
  simp only [pointMap_induced]
  exact int_real_matrix_square a

theorem real_circle_square :
    condensedRealToCircle I ≫ matrixMap a UnitAddCircle =
      matrixMap a ℝ ≫ condensedRealToCircle J := by
  apply pointMap_ext
  rw [pointMap_comp,pointMap_comp]
  unfold condensedRealToCircle matrixMap
  simp only [pointMap_induced]
  exact real_circle_matrix_square a

def analyticLifts (f : ZProd I ⟶ ZProd J) :
    realCircleCondensedSequence I ⟶ realCircleCondensedSequence J where
  τ₁ := f
  τ₂ := matrixMap (integerMatrix I J f) ℝ
  τ₃ := matrixMap (integerMatrix I J f) UnitAddCircle
  comm₁₂ := by
    change f ≫ condensedIntegerToReal J =
      condensedIntegerToReal I ≫ matrixMap (integerMatrix I J f) ℝ
    rw [integer_real_square, integerMap_eq_matrix]
  comm₂₃ := (real_circle_square (integerMatrix I J f)).symm

#print axioms matrixTopHom_continuous
#print axioms integerMap_eq_matrix
#print axioms analyticLifts
end CM
