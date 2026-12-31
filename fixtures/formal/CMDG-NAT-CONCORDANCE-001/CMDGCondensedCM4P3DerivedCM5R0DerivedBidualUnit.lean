import CMDGCondensedCM4P3DerivedCM5R0BidualAcyclic
import Mathlib.Algebra.Homology.Embedding.ExtendHomology

/-! Genuine injective-resolution representatives for the two scalar
dualizations, with the evaluation-induced bidual unit. -/
noncomputable section
set_option backward.isDefEq.respectTransparency false
universe u
open CategoryTheory Limits MonoidalCategory MonoidalClosed HomologicalComplex
namespace CMDG.CondensedCM5R0.BreenDeligneProbe

abbrev dualResolution (A : Ambient.{u}) (I : InjectiveResolution discreteIntegerCoeff.{u}) :=
  ((ihom A).mapHomologicalComplex (ComplexShape.up ℕ)).obj I.cocomplex

def dualAugmentation (A : Ambient.{u}) (I : InjectiveResolution discreteIntegerCoeff.{u}) :
    (CochainComplex.single₀ Ambient).obj (Dual A) ⟶ dualResolution A I :=
  (CochainComplex.fromSingle₀Equiv _ _).symm
    ⟨(ihom A).map (I.ι.f 0), by
      change (ihom A).map (I.ι.f 0) ≫ (ihom A).map (I.cocomplex.d 0 1) = 0
      rw [← Functor.map_comp, I.ι.comm 0 1, HomologicalComplex.single_obj_d,zero_comp,Functor.map_zero]⟩

theorem dualAugmentation_zero (A : Ambient.{u})
    (I : InjectiveResolution discreteIntegerCoeff.{u}) :
    (dualAugmentation A I).f 0 = (ihom A).map (I.ι.f 0) :=
  CochainComplex.fromSingle₀Equiv_symm_apply_f_zero _ _

theorem dualAugmentation_quasiIso (A : Ambient.{u})
    (I : InjectiveResolution discreteIntegerCoeff.{u})
    (h : ProbeAcyclic A discreteIntegerCoeff) :
    QuasiIso (dualAugmentation A I) := by
  rw [quasiIso_iff]
  intro n
  cases n with
  | zero =>
    rw [quasiIsoAt_iff_isIso_homologyMap]
    let K := (CochainComplex.single₀ Ambient).obj (Dual A)
    let L := dualResolution A I
    let f := dualAugmentation A I
    let e := singleObjCyclesSelfIso (ComplexShape.up ℕ) 0 (Dual A)
    have hc : e.inv ≫ cyclesMap f 0 = I.toRightDerivedZero' (ihom A) := by
      apply (cancel_mono (iCycles L 0)).1
      rw [Category.assoc,cyclesMap_i,← Category.assoc,
        singleObjCyclesSelfIso_inv_iCycles,InjectiveResolution.toRightDerivedZero'_comp_iCycles]
      change 𝟙 _ ≫ (dualAugmentation A I).f 0 = _
      rw [Category.id_comp,dualAugmentation_zero]
    haveI : IsIso (e.inv ≫ cyclesMap f 0) := hc ▸ inferInstance
    haveI : IsIso (cyclesMap f 0) := IsIso.of_isIso_comp_left e.inv _
    have hn : (CochainComplex.isoHomologyπ₀ K).hom ≫ homologyMap f 0 =
      cyclesMap f 0 ≫ (CochainComplex.isoHomologyπ₀ L).hom :=
      homologyπ_naturality f 0
    haveI : IsIso ((CochainComplex.isoHomologyπ₀ K).hom ≫ homologyMap f 0) :=
      hn ▸ inferInstance
    exact IsIso.of_isIso_comp_left (CochainComplex.isoHomologyπ₀ K).hom _
  | succ n =>
    rw [quasiIsoAt_iff_exactAt _ _ (CochainComplex.exactAt_succ_single_obj (Dual A) n)]
    exact ihomResolution_exactAt I A h n

def bidualEvaluationComplex (A : Ambient.{u})
    (I : InjectiveResolution discreteIntegerCoeff.{u}) :
    (CochainComplex.single₀ Ambient).obj A ⟶ dualResolution (Dual A) I :=
  (CochainComplex.single₀ Ambient).map (bidualUnit A) ≫ dualAugmentation (Dual A) I

theorem bidualEvaluationComplex_zero (A : Ambient.{u})
    (I : InjectiveResolution discreteIntegerCoeff.{u}) :
    (bidualEvaluationComplex A I).f 0 =
      bidualUnit A ≫ (ihom (Dual A)).map (I.ι.f 0) := by
  change ((CochainComplex.single₀ Ambient).map (bidualUnit A)).f 0 ≫
    (dualAugmentation (Dual A) I).f 0 = _
  rw [CochainComplex.single₀_map_f_zero,dualAugmentation_zero]

theorem solidDualAugmentation_quasiIso (T : Profinite.{u})
    (I : InjectiveResolution discreteIntegerCoeff.{u}) :
    QuasiIso (dualAugmentation (underivedObject T) I) :=
  dualAugmentation_quasiIso _ I (solidScalarProbeAcyclic T)

theorem solidBidualEvaluation_quasiIso (T : Profinite.{u})
    (I : InjectiveResolution discreteIntegerCoeff.{u}) :
    QuasiIso (bidualEvaluationComplex (underivedObject T) I) := by
  letI := bidualUnit_solid_isIso T
  letI := dualAugmentation_quasiIso _ I (solidDualScalarProbeAcyclic T)
  unfold bidualEvaluationComplex
  infer_instance

private noncomputable instance : HasDerivedCategory Ambient :=
  HasDerivedCategory.standard Ambient

def scalarDerivedDualObject (A : Ambient.{u}) (I : InjectiveResolution discreteIntegerCoeff.{u}) :
    DerivedCategory Ambient :=
  DerivedCategory.Q.obj ((dualResolution A I).extend ComplexShape.embeddingUpNat)

def scalarDerivedBidualEvaluation (A : Ambient.{u}) (I : InjectiveResolution discreteIntegerCoeff.{u}) :
    DerivedCategory.Q.obj (((CochainComplex.single₀ Ambient).obj A).extend ComplexShape.embeddingUpNat) ⟶
      scalarDerivedDualObject (Dual A) I :=
  DerivedCategory.Q.map (extendMap (bidualEvaluationComplex A I) ComplexShape.embeddingUpNat)

def scalarDerivedDualAugmentation (A : Ambient.{u}) (I : InjectiveResolution discreteIntegerCoeff.{u}) :
    DerivedCategory.Q.obj (((CochainComplex.single₀ Ambient).obj (Dual A)).extend ComplexShape.embeddingUpNat) ⟶
      scalarDerivedDualObject A I :=
  DerivedCategory.Q.map (extendMap (dualAugmentation A I) ComplexShape.embeddingUpNat)

theorem solidDerivedDualAugmentation_isIso (T : Profinite.{u})
    (I : InjectiveResolution discreteIntegerCoeff.{u}) :
    IsIso (scalarDerivedDualAugmentation (underivedObject T) I) := by
  change IsIso (DerivedCategory.Q.map _)
  rw [DerivedCategory.isIso_Q_map_iff_quasiIso,quasiIso_extendMap_iff]
  exact solidDualAugmentation_quasiIso T I

theorem bidualEvaluationComplex_pairing (A : Ambient.{u})
    (I : InjectiveResolution discreteIntegerCoeff.{u}) :
    uncurry ((bidualEvaluationComplex A I).f 0) =
      (β_ (Dual A) A).hom ≫ (ihom.ev A).app discreteIntegerCoeff ≫ I.ι.f 0 := by
  rw [bidualEvaluationComplex_zero,uncurry_natural_right]
  unfold bidualUnit
  rw [uncurry_curry,Category.assoc]

theorem solidDerivedBidualEvaluation_isIso (T : Profinite.{u})
    (I : InjectiveResolution discreteIntegerCoeff.{u}) :
    IsIso (scalarDerivedBidualEvaluation (underivedObject T) I) := by
  change IsIso (DerivedCategory.Q.map _)
  rw [DerivedCategory.isIso_Q_map_iff_quasiIso,quasiIso_extendMap_iff]
  exact solidBidualEvaluation_quasiIso T I

#print axioms solidDualAugmentation_quasiIso
#print axioms bidualEvaluationComplex_zero
#print axioms solidDerivedDualAugmentation_isIso
#print axioms bidualEvaluationComplex_pairing
#print axioms solidDerivedBidualEvaluation_isIso
end CMDG.CondensedCM5R0.BreenDeligneProbe
