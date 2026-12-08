import CMDGCondensedCM4P3CMRectangleMatrix

/-! The recovered row formula as a genuine equality of condensed
morphisms against the integer product fans. -/
noncomputable section
set_option backward.isDefEq.respectTransparency false
set_option maxHeartbeats 500000
open CategoryTheory Limits Opposite
open CMDG.CondensedCM5R0
open CMDG.CondensedCM5R0.IntegerProductBridge
open CMDG.CondensedCM5R0.RealCircleStoneanPresheaf
universe u
namespace CM
attribute [local instance] Classical.decEq
local instance : HasLimitsOfSize.{u,u+1} IntegerProductBridge.Mod.{u} :=
  hasLimitsOfSizeShrink.{u,u+1,u+1,u} _

theorem matrix_stonean_coord {I J : Type u} (a : J → I →₀ ℤ) (j : J) :
    stoneanSheafMap (IntTop I) (matrixTopHom a ℤ) (matrixTopHom_continuous a ℤ) ≫ coord J j =
      ∑ i ∈ (a j).support, a j i • coord I i := by
  apply Sheaf.hom_ext
  apply NatTrans.ext
  funext S
  apply ModuleCat.hom_ext
  apply LinearMap.ext
  intro g
  let z : C(S.unop, IntTop I) := g
  change (lcAt S (((stoneanSheafMap (IntTop I) (matrixTopHom a ℤ) (matrixTopHom_continuous a ℤ) ≫ coord J j).hom.app S).hom g)) = lcAt S (((∑ i ∈ (a j).support, a j i • coord I i).hom.app S).hom g)
  apply LocallyConstant.ext
  intro x
  change (⟨(matrixTopHom a ℤ (z x)).down j⟩ : ULift.{u+1} ℤ) =
    lcAt S (((∑ i ∈ (a j).support, a j i • coord I i).hom.app S).hom g) x
  have h : lcAt S (((∑ i ∈ (a j).support, a j i • coord I i).hom.app S).hom g) x =
      ∑ i ∈ (a j).support, a j i • (⟨(z x).down i⟩ : ULift.{u+1} ℤ) := by
    induction (a j).support using Finset.induction_on with
    | empty => rfl
    | insert i s hi ih =>
      rw [Finset.sum_insert hi,Finset.sum_insert hi]
      change (⟨a j i • (z x).down i⟩ : ULift.{u+1} ℤ) +
        lcAt S (((∑ k ∈ s, a j k • coord I k).hom.app S).hom g) x = _
      rw [ih]
      rfl
  rw [h]
  apply ULift.ext
  change (∑ i ∈ (a j).support, a j i • (z x).down i) =
    (∑ i ∈ (a j).support, a j i • (⟨(z x).down i⟩ : ULift.{u+1} ℤ)).down
  induction (a j).support using Finset.induction_on with
  | empty => rfl
  | insert i s hi ih =>
    rw [Finset.sum_insert hi,Finset.sum_insert hi]
    change _ + _ = a j i • (z x).down i + _
    rw [ih]

theorem matrixMap_row {I J : Type u} (a : J → I →₀ ℤ) (j : J) :
    matrixMap a ℤ ≫ (integerFan J).proj j =
      ∑ i ∈ (a j).support, a j i • (integerFan I).proj i := by
  letI : E.functor.Additive := E.functor.additive_of_preserves_binary_products
  change E.functor.map (stoneanSheafMap (IntTop I) (matrixTopHom a ℤ)
    (matrixTopHom_continuous a ℤ)) ≫ E.functor.map (coord J j) ≫
      E.counitIso.hom.app Zdisc = _
  rw [← E.functor.map_comp_assoc,matrix_stonean_coord]
  rw [E.functor.map_sum,Preadditive.sum_comp]
  apply Finset.sum_congr rfl
  intro i hi
  rw [E.functor.map_zsmul,Preadditive.zsmul_comp]
  rfl

#print axioms matrixMap_row
end CM
