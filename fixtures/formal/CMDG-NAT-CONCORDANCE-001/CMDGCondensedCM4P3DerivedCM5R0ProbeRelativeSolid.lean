import CMDGCondensedCM4P3DerivedCM5R0ProbeRelativeUnconditional

noncomputable section
set_option backward.isDefEq.respectTransparency false
universe u
open CategoryTheory Limits
namespace CMDG.CondensedCM5R0.BreenDeligneProbe
open RealProductProjection SolidIntegerProduct RealCircleStoneanPresheaf

theorem relativeGenuineInteger_extPositive_zero (I : Type u) (S : Profinite.{u}) (q : ℕ)
    (e : Abelian.Ext ((relativeOnSheaf (probeSet S)).obj (realCircleCondensedSequence I).X₁)
       discreteIntegerCoeff (q+1)) : e=0 := by
  let i := relativeIntegerIso I S
  exact CompactCover.Dyadic.ext_zero_of_retract i.inv i.hom i.inv_hom_id q
    (relativeInteger_extPositive_zero_unconditional I S q) e

theorem relativeSolid_scalar_extPositive_zero (S T : Profinite.{u}) (q : ℕ)
    (e : Abelian.Ext ((relativeOnSheaf (probeSet S)).obj (underivedObject T))
        discreteIntegerCoeff (q+1)) : e=0 := by
  let i := (relativeOnSheaf (probeSet S)).mapIso (solidIntegerIso T)
  exact CompactCover.Dyadic.ext_zero_of_retract i.hom i.inv i.hom_inv_id q
    (relativeGenuineInteger_extPositive_zero (Index T) S q) e

theorem relativeSolid_genuineTarget_extPositive_zero (P T S : Profinite.{u}) (q : ℕ)
     (e : Abelian.Ext ((relativeOnSheaf (probeSet P)).obj (underivedObject T))
       (underivedObject S) (q+1)) : e=0 := by
  let iso := gsFreeSolidToCoefficientProductIso S
  have hz := product_extPositive_zero (fun _ : LiftedSourceBasisIndex S => discreteIntegerCoeff.{u})
    ((relativeOnSheaf (probeSet P)).obj (underivedObject T)) q
    (fun _ a => relativeSolid_scalar_extPositive_zero P T q a)
    (e.comp (Abelian.Ext.mk₀ iso.hom) (add_zero (q+1)))
  have h := congrArg (fun x => x.comp (Abelian.Ext.mk₀ iso.inv) (add_zero (q+1))) hz
  rw [Abelian.Ext.comp_assoc_of_second_deg_zero,Abelian.Ext.mk₀_comp_mk₀,Iso.hom_inv_id,
    Abelian.Ext.comp_mk₀_id,Abelian.Ext.zero_comp] at h
  exact h

#print axioms relativeGenuineInteger_extPositive_zero
#print axioms relativeSolid_scalar_extPositive_zero
#print axioms relativeSolid_genuineTarget_extPositive_zero
end CMDG.CondensedCM5R0.BreenDeligneProbe
