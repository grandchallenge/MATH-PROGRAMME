import CMDGCondensedCM4P3DerivedCM5R0InternalZeroIso
import Mathlib.Algebra.Homology.Embedding.ExtendHomology
import Mathlib.Algebra.Homology.Embedding.Basic

/-! Actual bounded-below internal derived Hom objects of degree-zero
inputs, represented by Hom into an injective resolution, and the
canonical comparison in the derived category. -/
noncomputable section
set_option backward.isDefEq.respectTransparency false
universe u
open CategoryTheory Limits MonoidalCategory MonoidalClosed
namespace CMDG.CondensedCM5R0.BreenDeligneProbe

abbrev internalHomResolution (A Y : Ambient.{u}) (I : InjectiveResolution Y) :=
  ((ihom A).mapHomologicalComplex (ComplexShape.up ℕ)).obj I.cocomplex

def internalHomResolutionPre {A B Y : Ambient.{u}} (f : A ⟶ B)
    (I : InjectiveResolution Y) :
    internalHomResolution B Y I ⟶ internalHomResolution A Y I :=
  (NatTrans.mapHomologicalComplex (MonoidalClosed.pre f) (ComplexShape.up ℕ)).app I.cocomplex

theorem canonicalResolutionPre_quasiIso (T S : Profinite.{u})
    (I : InjectiveResolution (underivedObject S)) :
    QuasiIso (internalHomResolutionPre (sigmaUnit T) I) := by
  rw [quasiIso_iff]
  intro n
  rw [quasiIsoAt_iff_isIso_homologyMap]
  let α := MonoidalClosed.pre (sigmaUnit T)
  let e := I.isoRightDerivedObj (ihom (underivedObject T)) n
  let e' := I.isoRightDerivedObj (ihom (freeProbe T)) n
  let f := (HomologicalComplex.homologyFunctor Ambient (ComplexShape.up ℕ) n).map
    (internalHomResolutionPre (sigmaUnit T) I)
  have h : internalCanonicalComparison T S n = e.hom ≫ f ≫ e'.inv :=
    I.rightDerived_app_eq α n
  haveI := internalCanonicalComparison_allDegrees T S n
  haveI : IsIso (e.hom ≫ f ≫ e'.inv) := h ▸ inferInstance
  haveI : IsIso (f ≫ e'.inv) := IsIso.of_isIso_comp_left e.hom _
  haveI : IsIso f := IsIso.of_isIso_comp_right f e'.inv
  exact ‹IsIso f›

private noncomputable instance : HasDerivedCategory Ambient :=
  HasDerivedCategory.standard Ambient

def internalDerivedObject (A Y : Ambient.{u}) (I : InjectiveResolution Y) :
    DerivedCategory Ambient :=
  DerivedCategory.Q.obj ((internalHomResolution A Y I).extend ComplexShape.embeddingUpNat)

def internalDerivedObjectPre {A B Y : Ambient.{u}} (f : A ⟶ B)
    (I : InjectiveResolution Y) :
    internalDerivedObject B Y I ⟶ internalDerivedObject A Y I :=
  DerivedCategory.Q.map (HomologicalComplex.extendMap (internalHomResolutionPre f I)
    ComplexShape.embeddingUpNat)

theorem canonicalInternalDerivedObjectPre_isIso (T S : Profinite.{u})
    (I : InjectiveResolution (underivedObject S)) :
    IsIso (internalDerivedObjectPre (sigmaUnit T) I) := by
  change IsIso (DerivedCategory.Q.map _)
  rw [DerivedCategory.isIso_Q_map_iff_quasiIso,
    HomologicalComplex.quasiIso_extendMap_iff]
  exact canonicalResolutionPre_quasiIso T S I

#print axioms canonicalResolutionPre_quasiIso
#print axioms canonicalInternalDerivedObjectPre_isIso
end CMDG.CondensedCM5R0.BreenDeligneProbe
