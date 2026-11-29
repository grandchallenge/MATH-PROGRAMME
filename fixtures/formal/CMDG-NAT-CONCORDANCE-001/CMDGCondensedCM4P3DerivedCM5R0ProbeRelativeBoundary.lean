import CMDGCondensedCM4P3DerivedCM5R0ProbeRelativeDiscrete

/-! Genuine probe-relative boundary and finite torus Ext vanishing. -/
noncomputable section
set_option backward.isDefEq.respectTransparency false
universe u
open CategoryTheory Limits Opposite
namespace CMDG.CondensedCM5R0.BreenDeligneProbe
open RealProductProjection AcyclicResolution FiniteTorusBoundary

def relativeFiniteBicone (I : Type u) (S : Profinite.{u}) :=
  (relativeOnSheaf (probeSet S)).mapBicone (finiteBicone I)

def relativeFiniteBilimit (I : Type u) [Fintype I] (S : Profinite.{u}) :
    (relativeFiniteBicone I S).IsBilimit := by
  let F := relativeOnSheaf (probeSet S)
  apply isBilimitOfTotal
  change ∑ i : I, F.map ((finiteBicone I).π i) ≫ F.map ((finiteBicone I).ι i) = 𝟙 _
  simp_rw [← F.map_comp]
  rw [← F.map_sum,IsBilimit.total (finiteBilimit I),F.map_id]

theorem relativeScalar_extPositive_zero (S : Profinite.{u}) (q : ℕ)
    (e : Abelian.Ext ((relativeOnSheaf (probeSet S)).obj discreteIntegerCoeff)
      discreteIntegerCoeff (q+1)) : e=0 := by
  let i := relativeScalarFreeIso (probeSet S)
  apply CompactCover.Dyadic.ext_zero_of_retract i.hom i.inv i.hom_inv_id q _ e
  intro z
  exact CompactCover.freeProfinite_extPositive_scalar_zero S q z

theorem relativeInteger_finite_extPositive_zero (I : Type u) [Fintype I]
    (S : Profinite.{u}) (q : ℕ)
    (e : Abelian.Ext (relativeInteger I S) discreteIntegerCoeff (q+1)) : e=0 := by
  let i := relativeIntegerIso I S
  apply CompactCover.Dyadic.ext_zero_of_retract i.hom i.inv i.hom_inv_id q _ e
  intro z
  let e' := Abelian.Ext.biproductAddEquiv (relativeFiniteBilimit I S)
    discreteIntegerCoeff (q+1)
  apply e'.injective
  rw [map_zero]
  funext j
  exact relativeScalar_extPositive_zero S q _

def relativeConnecting (I : Type u) (S : Profinite.{u}) (n : ℕ) :
    Abelian.Ext (relativeInteger I S) discreteIntegerCoeff n →+
      Abelian.Ext (relativeCircle I S) discreteIntegerCoeff (n+1) :=
  (relativeRealCircle_shortExact I S).extClass.precomp discreteIntegerCoeff (by omega)

def relativeBoundaryEquiv (I : Type u) (S : Profinite.{u}) (B : UniversalBD.{u}) (n : ℕ) :
    Abelian.Ext (relativeInteger I S) discreteIntegerCoeff n ≃+
      Abelian.Ext (relativeCircle I S) discreteIntegerCoeff (n+1) := by
  let h := relativeRealCircle_shortExact I S
  apply AddEquiv.ofBijective (relativeConnecting I S n)
  constructor
  · intro a b hab
    have hx : relativeConnecting I S n (a-b) = 0 := by rw [map_sub,hab,sub_self]
    have hx' : h.extClass.comp (a-b) (by omega : 1+n=n+1) = 0 := hx
    obtain ⟨z,hz⟩ := Abelian.Ext.contravariant_sequence_exact₁
      h discreteIntegerCoeff (a-b) (by omega : 1+n=n+1) hx'
    have hz0 : z = 0 := relativeReal_extZero S I B n z
    rw [hz0,Abelian.Ext.comp_zero] at hz
    exact sub_eq_zero.mp hz.symm
  · intro e
    obtain ⟨x,hx⟩ := Abelian.Ext.contravariant_sequence_exact₃
      h discreteIntegerCoeff e (relativeReal_extZero S I B (n+1) _)
      (by omega : 1+n=n+1)
    exact ⟨x,hx⟩

theorem relativeCircle_finite_extHigh_zero (I : Type u) [Fintype I]
    (S : Profinite.{u}) (B : UniversalBD.{u}) (q : ℕ)
    (e : Abelian.Ext (relativeCircle I S) discreteIntegerCoeff (q+2)) : e=0 := by
  obtain ⟨a,ha⟩ := (relativeBoundaryEquiv I S B (q+1)).surjective e
  rw [← ha,relativeInteger_finite_extPositive_zero I S q a,map_zero]

theorem relativeCircle_extHigh_zero (I : Type u) (S : Profinite.{u}) (s : S)
    (B : UniversalBD.{u}) (q : ℕ)
    (e : Abelian.Ext (relativeCircle I S) discreteIntegerCoeff (q+2)) : e=0 := by
  obtain ⟨F,b,hb⟩ := relativeCircle_ext_finiteSupport I S s B (q+2) e
  rw [← hb,relativeCircle_finite_extHigh_zero (↥F) S B q b,map_zero]

theorem relativeInteger_extPositive_zero (I : Type u) (S : Profinite.{u}) (s : S)
    (B : UniversalBD.{u}) (q : ℕ)
    (e : Abelian.Ext (relativeInteger I S) discreteIntegerCoeff (q+1)) : e=0 := by
  apply (relativeBoundaryEquiv I S B (q+1)).injective
  rw [map_zero]
  exact relativeCircle_extHigh_zero I S s B q _

#print axioms relativeInteger_finite_extPositive_zero
#print axioms relativeBoundaryEquiv
#print axioms relativeInteger_extPositive_zero
end CMDG.CondensedCM5R0.BreenDeligneProbe
