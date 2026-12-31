import CMDGCondensedCM4P3CMRowKernelExtTransfer
import CMDGCondensedCM4P3CMMatrixRows

/-! Unconditional abelian closure of the actual solid full subcategory.
The previous finite-rectangle hypotheses are discharged by scalar
splitting transport, not by a decomposition of the integer kernels. -/
noncomputable section
set_option backward.isDefEq.respectTransparency false
set_option maxHeartbeats 1000000
open CategoryTheory Limits
open CMDG.CondensedCM5R0
open CMDG.CondensedCM5R0.IntegerProductBridge
open CMDG.CondensedCM5R0.RealProductProjection
open CMDG.CondensedCM5R0.RealProductCondensedColimit
open CMDG.CondensedCM5R0.RealCircleStoneanPresheaf
open CMDG.CondensedCM5R0.CompactCover
universe u
namespace CM
attribute [local instance] Classical.decEq
private noncomputable instance : HasExt.{u+2} CM.Ambient.{u} := HasExt.standard _

theorem extZero_targetIso {X A B : CM.Ambient.{u}} (i : A ≅ B) (n : ℕ)
    (h : ∀ e : Abelian.Ext X B n, e=0) (e : Abelian.Ext X A n) : e=0 := by
  have hz := h (pushExt i.hom n e)
  have hh := congrArg (pushExt i.inv n) hz
  rw [map_zero,pushExt_comp,Iso.hom_inv_id] at hh
  change e.comp (Abelian.Ext.mk₀ (𝟙 _)) (add_zero n) = 0 at hh
  rw [Abelian.Ext.comp_mk₀_id] at hh
  exact hh

variable {J L : Type (u+1)} (U : J → Profinite.{u}) (V : L → Profinite.{u})
variable (f : sumObj U ⟶ sumObj V)

theorem rectCompactBox_acyclic (q : ℕ) : RectCompactBoxAcyclic U V f q := by
  intro S I r s t hs k hk e
  let a := rectMatrix U V f s t
  apply extZero_targetIso (rectKernel_matrixIso U V f s t) (k+1) _ e
  exact radius_rowKernel_ext_zero
    (integerFan (rectIndices U s)) (integerFan (rectIndices V t))
    (integerFanIsLimit _) (integerFanIsLimit _)
    a (matrixMap a ℤ) (matrixMap_row a) S I r k

theorem rectCircle_extHigh_zero (I : Type u) (s : Finset (Discrete J))
    (t : Finset (Discrete L)) (q : ℕ)
    (e : Abelian.Ext (circleProductCondensed I) (kernel (rectMap U V f s t)) (q+2)) : e=0 := by
  let a := rectMatrix U V f s t
  apply extZero_targetIso (rectKernel_matrixIso U V f s t) (q+2) _ e
  exact circle_rowKernel_extHigh_zero
    (integerFan (rectIndices U s)) (integerFan (rectIndices V t))
    (integerFanIsLimit _) (integerFanIsLimit _)
    a (matrixMap a ℤ) (matrixMap_row a) I q

theorem explicitGeneratorKernel_probeExtThree :
    ProbeExtZero (kernel f) 3 :=
  probeExtZero_kernel_of_two_rect_conditions U V f
    (rectCompactBox_acyclic U V f 2)
    (fun T s t _ => rectCircle_extHigh_zero U V f (SolidIntegerProduct.Index T) s t 2)

theorem generatorKernel_probeExtThree {A B : CM.Ambient.{u}} (f : A ⟶ B)
    (hA : GeneratorSum A) (hB : GeneratorSum B) : ProbeExtZero (kernel f) 3 := by
  obtain ⟨J,U,⟨i⟩⟩ := hA
  obtain ⟨L,V,⟨j⟩⟩ := hB
  let g := i.inv ≫ f ≫ j.hom
  have hi : f ≫ j.hom = i.hom ≫ g := by simp [g]
  exact probeExtZero_of_iso (kernel.mapIso f g i j hi).symm 3
    (explicitGeneratorKernel_probeExtThree U V g)

theorem all_solid_probeAcyclic (A : CM.Ambient.{u}) (hA : solidObjects A) :
    ProbeAcyclic A :=
  all_solid_acyclic_of_kernelExtThree generatorKernel_probeExtThree A hA

theorem solid_cokernels_unconditional : solidObjects.{u}.IsClosedUnderCokernels :=
  solid_cokernels_of_kernelExtThree generatorKernel_probeExtThree

theorem solid_extensions_unconditional : solidObjects.{u}.IsClosedUnderExtensions :=
  solid_extensions_of_kernelExtThree generatorKernel_probeExtThree

abbrev solid_abelian_unconditional : Abelian solidObjects.{u}.FullSubcategory :=
  solid_abelian_of_kernelExtThree generatorKernel_probeExtThree

#print axioms rectCompactBox_acyclic
#print axioms rectCircle_extHigh_zero
#print axioms generatorKernel_probeExtThree
#print axioms all_solid_probeAcyclic
#print axioms solid_cokernels_unconditional
#print axioms solid_extensions_unconditional
#print axioms solid_abelian_unconditional
end CM
