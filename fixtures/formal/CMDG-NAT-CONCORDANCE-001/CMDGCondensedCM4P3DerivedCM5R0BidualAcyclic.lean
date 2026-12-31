import CMDGCondensedCM4P3DerivedCM5R0CanonicalBidualUnit
import CMDGCondensedCM4P3DerivedCM5R0InternalDerivedVanishing

/-! Both genuine scalar dualizations are concentrated in degree zero. -/
noncomputable section
set_option backward.isDefEq.respectTransparency false
universe u
open CategoryTheory Limits Opposite MonoidalCategory MonoidalClosed
namespace CMDG.CondensedCM5R0.BreenDeligneProbe
open FiniteTorusBoundary SolidIntegerProduct RealProductProjection

theorem extZero_isoSource {A B Y : Ambient.{u}} (i : A ≅ B) (q : ℕ)
    (h : ∀ e : Abelian.Ext B Y (q+1), e=0)
    (e : Abelian.Ext A Y (q+1)) : e=0 := by
  have hz := h ((Abelian.Ext.mk₀ i.inv).comp e (zero_add (q+1)))
  have hh := congrArg (fun a => (Abelian.Ext.mk₀ i.hom).comp a (zero_add (q+1))) hz
  rw [Abelian.Ext.mk₀_comp_mk₀_assoc,Iso.hom_inv_id,Abelian.Ext.mk₀_id_comp,
    Abelian.Ext.comp_zero] at hh
  exact hh

theorem probeAcyclic_sourceIso {A B Y : Ambient.{u}} (i : A ≅ B)
    (h : ProbeAcyclic B Y) : ProbeAcyclic A Y := by
  intro U q e
  exact extZero_isoSource ((tensorRight (freeProbe (Stonean.toProfinite.obj U))).mapIso i) q
    (h U q) e

theorem integerProductProbeAcyclic (I : Type u) :
    ProbeAcyclic (integers I) discreteIntegerCoeff := by
  intro U q e
  let P := Stonean.toProfinite.obj U
  let iso := β_ (integers I) (freeProbe P) ≪≫ (integerTensorIso I P).symm
  exact extZero_isoSource iso q (relativeInteger_extPositive_zero_unconditional I P q) e

theorem scalarProbeAcyclic : ProbeAcyclic discreteIntegerCoeff.{u} discreteIntegerCoeff := by
  intro U q e
  let P := Stonean.toProfinite.obj U
  let i := (tensorRight (freeProbe P)).mapIso scalarUnitIso.{u} ≪≫ λ_ (freeProbe P)
  exact extZero_isoSource i q (CompactCover.freeProfinite_extPositive_scalar_zero P q) e

theorem coproductProbeAcyclic (I : Type u) (A : I → Ambient.{u}) (Y : Ambient.{u})
    (h : ∀ i, ProbeAcyclic (A i) Y) : ProbeAcyclic (∐ A) Y := by
  intro U q e
  let P := freeProbe (Stonean.toProfinite.obj U)
  let i := PreservesCoproduct.iso (tensorRight P) A
  exact extZero_isoSource i q
    (coproduct_extPositive_zero (fun j => A j ⊗ P) Y q (fun j => h j U q)) e

theorem integerProductDualProbeAcyclic (I : Type u) :
    ProbeAcyclic (Dual (integers I)) discreteIntegerCoeff :=
  probeAcyclic_sourceIso (productDualIso I).symm
    (coproductProbeAcyclic I _ _
      (fun _ => probeAcyclic_sourceIso dualScalarIso scalarProbeAcyclic))

theorem solidScalarProbeAcyclic (T : Profinite.{u}) :
    ProbeAcyclic (underivedObject T) discreteIntegerCoeff :=
  probeAcyclic_sourceIso (solidIntegerIso T) (integerProductProbeAcyclic (Index T))

theorem solidDualScalarProbeAcyclic (T : Profinite.{u}) :
    ProbeAcyclic (Dual (underivedObject T)) discreteIntegerCoeff :=
  probeAcyclic_sourceIso (dualFunctor.mapIso (solidIntegerIso T).symm.op)
    (integerProductDualProbeAcyclic (Index T))

theorem solidScalarDual_higherZero (T : Profinite.{u}) (n : ℕ) :
    IsZero ((internalDerived (underivedObject T) (n+1)).obj discreteIntegerCoeff) :=
  internalDerived_isZero_of_probeAcyclic (injectiveResolution discreteIntegerCoeff) _
    (solidScalarProbeAcyclic T) n

theorem solidScalarBidual_higherZero (T : Profinite.{u}) (n : ℕ) :
    IsZero ((internalDerived (Dual (underivedObject T)) (n+1)).obj discreteIntegerCoeff) :=
  internalDerived_isZero_of_probeAcyclic (injectiveResolution discreteIntegerCoeff) _
    (solidDualScalarProbeAcyclic T) n

#print axioms solidScalarDual_higherZero
#print axioms solidScalarBidual_higherZero
end CMDG.CondensedCM5R0.BreenDeligneProbe
