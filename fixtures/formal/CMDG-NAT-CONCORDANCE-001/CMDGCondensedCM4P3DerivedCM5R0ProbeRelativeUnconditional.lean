import CMDGCondensedCM4P3DerivedCM5R0ProbeRelativeBoundary
import CMDGCondensedCM4P3DerivedCM5R0CanonicalUnitUnconditional

/-! The probe-relative real and integer product calculations, now
without any assumed finite-type resolution. Empty probes are
handled separately, not excluded by choosing a basepoint. -/
noncomputable section
set_option backward.isDefEq.respectTransparency false
universe u
open CategoryTheory Limits Opposite
namespace CMDG.CondensedCM5R0.BreenDeligneProbe
open RealProductProjection AcyclicResolution

theorem relativeInteger_empty_isZero (I : Type u) (S : Profinite.{u})
    [IsEmpty S] : IsZero (relativeInteger I S) := by
  have hz : 𝟙 (indexedSum (probeSet S) (integerPsh I)) = 0 := by
    apply NatTrans.ext
    funext T
    change 𝟙 (∐ fun _ : (probeSet S).obj T => (integerPsh I).obj T) = 0
    apply Sigma.hom_ext
    intro k
    rw [Category.comp_id,comp_zero]
    apply ConcreteCategory.hom_ext
    intro x
    change ULift.{u+1,u} (T.unop ⟶ profiniteToCompHaus.obj S) at k
    have hT : IsEmpty T.unop := ⟨fun t => (inferInstance : IsEmpty S).false (show S from k.down t)⟩
    have hx : x = 0 := by
      apply ContinuousMap.ext
      intro t
      exact isEmptyElim t
    rw [hx,map_zero]
    rfl
  apply (IsZero.iff_id_eq_zero _).2
  change 𝟙 (moduleSheafification.obj (indexedSum (probeSet S) (integerPsh I))) = 0
  rw [← moduleSheafification.map_id,hz,Functor.map_zero]

theorem relativeReal_extZero_unconditional (I : Type u) (S : Profinite.{u}) (q : ℕ)
    (e : Abelian.Ext (relativeReal I S) discreteIntegerCoeff q) : e=0 :=
  relativeReal_extZero S I actualUniversalBD q e

def relativeBoundaryEquiv_unconditional (I : Type u) (S : Profinite.{u}) (q : ℕ) :
    Abelian.Ext (relativeInteger I S) discreteIntegerCoeff q ≃+
      Abelian.Ext (relativeCircle I S) discreteIntegerCoeff (q+1) :=
  relativeBoundaryEquiv I S actualUniversalBD q

theorem relativeInteger_extPositive_zero_unconditional (I : Type u) (S : Profinite.{u})
    (q : ℕ) (e : Abelian.Ext (relativeInteger I S) discreteIntegerCoeff (q+1)) : e=0 := by
  cases isEmpty_or_nonempty S with
  | inl h =>
    letI := h
    have hz := (IsZero.iff_id_eq_zero _).1 (relativeInteger_empty_isZero I S)
    have he : (Abelian.Ext.mk₀ (𝟙 (relativeInteger I S))).comp e (zero_add (q+1)) = e :=
      Abelian.Ext.mk₀_id_comp _
    rw [hz,Abelian.Ext.mk₀_zero,Abelian.Ext.zero_comp] at he
    exact he.symm
  | inr h =>
    exact relativeInteger_extPositive_zero I S (Classical.choice h) actualUniversalBD q e

theorem relativeCircle_extHigh_zero_unconditional (I : Type u) (S : Profinite.{u})
    (q : ℕ) (e : Abelian.Ext (relativeCircle I S) discreteIntegerCoeff (q+2)) : e=0 := by
  obtain ⟨a,ha⟩ := (relativeBoundaryEquiv_unconditional I S (q+1)).surjective e
  rw [← ha,relativeInteger_extPositive_zero_unconditional I S q a,map_zero]

#print axioms relativeReal_extZero_unconditional
#print axioms relativeBoundaryEquiv_unconditional
#print axioms relativeInteger_extPositive_zero_unconditional
#print axioms relativeCircle_extHigh_zero_unconditional
end CMDG.CondensedCM5R0.BreenDeligneProbe
