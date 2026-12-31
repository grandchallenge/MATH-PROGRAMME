import CMDGCondensedCM4P3CMTopologicalKernel
import Mathlib.LinearAlgebra.Finsupp.VectorSpace
import Mathlib.LinearAlgebra.Quotient.Basic

/-! Dualize the algebraic quotient of the free real vector space by
the row span. The two coordinate transformations are continuous,
because each evaluated vector has finite support. -/
noncomputable section
set_option backward.isDefEq.respectTransparency false
set_option maxHeartbeats 800000
open CategoryTheory Limits
open Module
open CMDG.CondensedCM5R0
open CMDG.CondensedCM5R0.RealCircleStoneanPresheaf
open CMDG.CondensedCM5R0.RealCircleFiniteCoordinateNaturality
universe u
namespace CM
attribute [local instance] Classical.decEq
variable {I J : Type u} (a : J → I →₀ ℤ)

def realRow (j : J) : I →₀ ℝ :=
  ∑ i ∈ (a j).support, Finsupp.single i (a j i : ℝ)

def rowSpan : Submodule ℝ (I →₀ ℝ) :=
  Submodule.span ℝ (Set.range (realRow a))

abbrev RowQuot := (I →₀ ℝ) ⧸ rowSpan a
abbrev QuotIndex := Module.Free.ChooseBasisIndex ℝ (RowQuot a)
abbrev quotientBasis := Module.Free.chooseBasis ℝ (RowQuot a)

def evalReal (x : TopProd I ℝ) : (I →₀ ℝ) →ₗ[ℝ] ℝ :=
  Finsupp.linearCombination ℝ x.down

theorem evalReal_row (x : TopProd I ℝ) (j : J) :
    evalReal x (realRow a j) = (matrixTopHom a ℝ x).down j := by
  unfold realRow evalReal
  rw [map_sum]
  simp only [Finsupp.linearCombination_single,smul_eq_mul]
  change _ = ∑ i ∈ (a j).support, a j i • x.down i
  simp only [zsmul_eq_mul]

abbrev RealKer := ↥(matrixTopHom a ℝ).ker

def quotientFunctional (x : RealKer a) : RowQuot a →ₗ[ℝ] ℝ :=
  (rowSpan a).liftQ (evalReal x.val) (by
    apply Submodule.span_le.mpr
    rintro _ ⟨j,rfl⟩
    change evalReal x.val (realRow a j) = 0
    rw [evalReal_row]
    exact congrArg (fun t : TopProd J ℝ => t.down j) x.property)

def quotientRep (l : QuotIndex a) : I →₀ ℝ :=
  Classical.choose ((rowSpan a).mkQ_surjective (quotientBasis a l))

theorem quotientRep_spec (l : QuotIndex a) :
    (rowSpan a).mkQ (quotientRep a l) = quotientBasis a l :=
  Classical.choose_spec ((rowSpan a).mkQ_surjective (quotientBasis a l))

def realKernelToProduct : RealKer a →+ TopProd (QuotIndex a) ℝ where
  toFun x := ⟨fun l => evalReal x.val (quotientRep a l)⟩
  map_zero' := by
    apply ULift.ext
    funext l
    simp [evalReal]
  map_add' x y := by
    apply ULift.ext
    funext l
    simp [evalReal,Finsupp.linearCombination_apply, mul_add,Finset.sum_add_distrib,
      Finsupp.sum,Pi.add_apply]
    
theorem realKernelToProduct_eval (x : RealKer a) (l : QuotIndex a) :
    (realKernelToProduct a x).down l = quotientFunctional a x (quotientBasis a l) := by
  rw [← quotientRep_spec a l]
  rfl

def productFunctional (z : TopProd (QuotIndex a) ℝ) :
    RowQuot a →ₗ[ℝ] ℝ :=
  (quotientBasis a).constr ℝ z.down

def productToRealKernel : TopProd (QuotIndex a) ℝ →+ RealKer a where
  toFun z := ⟨⟨fun i => productFunctional a z ((rowSpan a).mkQ (Finsupp.single i 1))⟩, by
    have h : evalReal (⟨fun i => productFunctional a z ((rowSpan a).mkQ (Finsupp.single i 1))⟩) =
        (productFunctional a z).comp (rowSpan a).mkQ := by
      apply (Finsupp.basisSingleOne : Basis I ℝ (I →₀ ℝ)).ext
      intro i
      simp [evalReal,Finsupp.basisSingleOne]
    apply ULift.ext
    funext j
    change (matrixTopHom a ℝ _).down j = 0
    rw [← evalReal_row,h]
    change productFunctional a z ((rowSpan a).mkQ (realRow a j)) = 0
    rw [show (rowSpan a).mkQ (realRow a j) = 0 from
      (Submodule.Quotient.mk_eq_zero (p := rowSpan a)).mpr (Submodule.subset_span ⟨j,rfl⟩),map_zero]⟩
  map_zero' := by
    apply Subtype.ext
    apply ULift.ext
    funext i
    simp [productFunctional]
  map_add' x y := by
    apply Subtype.ext
    apply ULift.ext
    funext i
    change (productFunctional a (x+y)) _ = _
    simp [productFunctional]

theorem productToRealKernel_functional (z : TopProd (QuotIndex a) ℝ) :
    quotientFunctional a (productToRealKernel a z) = productFunctional a z := by
  apply LinearMap.ext
  intro q
  obtain ⟨v,rfl⟩ := (rowSpan a).mkQ_surjective q
  change evalReal (productToRealKernel a z).val v = productFunctional a z ((rowSpan a).mkQ v)
  have h : evalReal (productToRealKernel a z).val = (productFunctional a z).comp (rowSpan a).mkQ := by
    apply (Finsupp.basisSingleOne : Basis I ℝ (I →₀ ℝ)).ext
    intro i
    simp [evalReal,Finsupp.basisSingleOne,productToRealKernel]
  exact DFunLike.congr_fun h v

theorem realKernel_inverse_left (x : RealKer a) :
    productToRealKernel a (realKernelToProduct a x) = x := by
  have h : productFunctional a (realKernelToProduct a x) = quotientFunctional a x := by
    apply (quotientBasis a).ext
    intro l
    rw [productFunctional,Basis.constr_basis,realKernelToProduct_eval]
  apply Subtype.ext
  apply ULift.ext
  funext i
  change productFunctional a (realKernelToProduct a x) ((rowSpan a).mkQ (Finsupp.single i 1)) =
    x.val.down i
  rw [h]
  change evalReal x.val (Finsupp.single i 1) = _
  simp [evalReal]

theorem realKernel_inverse_right (z : TopProd (QuotIndex a) ℝ) :
    realKernelToProduct a (productToRealKernel a z) = z := by
  apply ULift.ext
  funext l
  rw [realKernelToProduct_eval,productToRealKernel_functional,productFunctional,Basis.constr_basis]

theorem realKernelToProduct_continuous : Continuous (realKernelToProduct a) := by
  apply continuous_uliftUp.comp
  apply continuous_pi
  intro l
  change Continuous (fun x : RealKer a => evalReal x.val (quotientRep a l))
  simp only [evalReal,Finsupp.linearCombination_apply,Finsupp.sum]
  apply continuous_finsetSum
  intro i hi
  exact continuous_const.mul ((continuous_apply i).comp (continuous_uliftDown.comp continuous_subtype_val))

theorem productToRealKernel_continuous : Continuous (productToRealKernel a) := by
  apply Continuous.subtype_mk
  apply continuous_uliftUp.comp
  apply continuous_pi
  intro i
  change Continuous (fun z : TopProd (QuotIndex a) ℝ =>
    productFunctional a z ((rowSpan a).mkQ (Finsupp.single i 1)))
  simp only [productFunctional,Basis.constr_apply,Finsupp.sum]
  apply continuous_finsetSum
  intro l hl
  exact continuous_const.mul ((continuous_apply l).comp continuous_uliftDown)

private theorem pointMap_id (M : Type (u+1)) [TopologicalSpace M] [AddCommGroup M]
    [IsTopologicalAddGroup M] :
    pointMap (𝟙 (condensedTopologicalGroupViaSheaf M)) = AddMonoidHom.id M := by
  apply AddMonoidHom.ext
  intro x
  change probeAt (𝟙 (condensedTopologicalGroupViaSheaf M)) oneStonean (ContinuousMap.const _ x) onePoint = x
  unfold probeAt
  have h : IntegerProductBridge.E.functor.preimage
      (𝟙 (condensedTopologicalGroupViaSheaf M)) = 𝟙 (stoneanModuleSheaf M) := by
    apply IntegerProductBridge.E.functor.map_injective
    rw [Functor.map_preimage]
    exact (IntegerProductBridge.E.functor.map_id _).symm
  rw [h]
  rfl

def realKernelProductIso :
    condensedTopologicalGroupViaSheaf (RealKer a) ≅
      condensedTopologicalGroupViaSheaf (TopProd (QuotIndex a) ℝ) where
  hom := condensedGroupMap _ (realKernelToProduct a) (realKernelToProduct_continuous a)
  inv := condensedGroupMap _ (productToRealKernel a) (productToRealKernel_continuous a)
  hom_inv_id := by
    apply pointMap_ext
    rw [pointMap_comp,pointMap_induced,pointMap_induced,pointMap_id]
    apply AddMonoidHom.ext
    intro x
    change productToRealKernel a (realKernelToProduct a x) = _
    rw [realKernel_inverse_left]
    rfl
  inv_hom_id := by
    apply pointMap_ext
    rw [pointMap_comp,pointMap_induced,pointMap_induced,pointMap_id]
    apply AddMonoidHom.ext
    intro z
    change realKernelToProduct a (productToRealKernel a z) = _
    rw [realKernel_inverse_right]
    rfl

def realMatrixKernelIso :
    kernel (matrixMap a ℝ) ≅
      condensedTopologicalGroupViaSheaf (TopProd (QuotIndex a) ℝ) :=
  (topKernelIso _ (matrixTopHom_continuous a ℝ)).symm ≪≫ realKernelProductIso a

#print axioms realKernel_inverse_left
#print axioms realKernel_inverse_right
#print axioms realMatrixKernelIso
end CM
