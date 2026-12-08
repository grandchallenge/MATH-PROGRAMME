import CMDGCondensedCM4P3CMRealKernelLocalization
import CMDGCondensedCM4P3CMScalarSplitTransport
import Mathlib.LinearAlgebra.Basis.Prod

/-! Partial projective resolutions whose scalar duals are free.
All profinite and compact-free sources, and genuine circle products,
have these resolutions to every finite degree. -/
noncomputable section
set_option backward.isDefEq.respectTransparency false
set_option maxHeartbeats 1000000
open CategoryTheory Limits
open CMDG.CondensedCM5R0
open CMDG.CondensedCM5R0.CompactCover
open CMDG.CondensedCM5R0.BreenDeligneFP
open CMDG.CondensedCM5R0.BreenDeligneFPClosure
open CMDG.CondensedCM5R0.BreenDeligneProbe
open CMDG.CondensedCM5R0.AcyclicResolution
open CMDG.CondensedCM5R0.RealCircleStoneanPresheaf
open scoped ZeroObject
universe u
namespace CM
attribute [local instance] Classical.decEq Abelian.hasFiniteBiproducts
private noncomputable instance : HasExt.{u+2} CM.Ambient.{u} := HasExt.standard _

theorem integralFree_of_injective {X Y : Type*} [AddCommGroup X]
    [AddCommGroup Y] [Module.Free ℤ Y]
    (f : X →ₗ[ℤ] Y) (hf : Function.Injective f) : Module.Free ℤ X := by
  letI := integralFree_submodule_free f.range
  exact Module.Free.of_equiv (LinearEquiv.ofInjective f hf).symm

theorem free_scalarHom_free (T : Profinite.{u}) :
    Module.Free ℤ (F T ⟶ discreteIntegerCoeff.{u}) := by
  let e := AddEquiv.ofBijective (uniformFreeRelationHomScalarAddHom T)
    (freeProfiniteDiscreteIntegerHomScalarEquiv T).bijective
  exact Module.Free.of_equiv e.toIntLinearEquiv.symm

def scalarFreeProjectives : FiniteClass CM.Ambient.{u} where
  finite A := Projective A ∧ Module.Free ℤ (A ⟶ discreteIntegerCoeff.{u})
  projective _ h := h.1
  zero := by
    refine ⟨inferInstance,?_⟩
    letI : Subsingleton ((0 : CM.Ambient.{u}) ⟶ discreteIntegerCoeff.{u}) :=
      ⟨fun _ _ => (isZero_zero _).eq_of_src _ _⟩
    infer_instance
  sum A B hA hB := by
    letI := hA.1
    letI := hB.1
    letI := hA.2
    letI := hB.2
    refine ⟨inferInstance,?_⟩
    let e : ((A ⊞ B) ⟶ discreteIntegerCoeff.{u}) ≃+
        (A ⟶ discreteIntegerCoeff.{u}) × (B ⟶ discreteIntegerCoeff.{u}) :=
      { toFun := fun f => (biprod.inl ≫ f,biprod.inr ≫ f)
        invFun := fun x => biprod.desc x.1 x.2
        left_inv := by
          intro f
          apply biprod.hom_ext'
          · simp
          · simp
        right_inv := by intro x; simp
        map_add' := by intro f g; simp [Preadditive.comp_add] }
    exact Module.Free.of_equiv e.toIntLinearEquiv.symm

theorem scalarFree_FP_zero (T : Profinite.{u}) :
    FP scalarFreeProjectives 0 (F T) :=
  ⟨_,⟨freeStoneanPresentation_source_projective T,free_scalarHom_free _⟩,
    freeStoneanPresentationMap T,freeStoneanPresentationMap_epi T⟩

theorem scalarFree_free_syzygy_fp (q : ℕ) :
    (∀ T : Profinite.{u}, FP scalarFreeProjectives q (F T)) ∧
    (∀ (T : Profinite.{u}) (n : ℕ), FP scalarFreeProjectives q (cechSyzygy T n)) := by
  induction q with
  | zero =>
    refine ⟨scalarFree_FP_zero,?_⟩
    intro T n
    letI := cechSyzygyCover_epi T n
    exact fp0_epi scalarFreeProjectives (cechSyzygyCover T n) (scalarFree_FP_zero _)
  | succ q ih =>
    have hterm (T : Profinite.{u}) : FP scalarFreeProjectives (q+1) (cechTerm T 0) := by
      apply fp_of_finite
      exact ⟨cechTerm_zero_projective T,free_scalarHom_free _⟩
    have hf (T : Profinite.{u}) : FP scalarFreeProjectives (q+1) (F T) :=
      fp_cokernel scalarFreeProjectives q _ (cechAug_shortExact T) (ih.2 T 0) (hterm T)
    refine ⟨hf,?_⟩
    intro T n
    exact fp_cokernel scalarFreeProjectives q _ (cechSyzygy_shortExact T n)
      (ih.2 T (n+1)) (hf _)

theorem scalarFree_compactTower_fp (P : Profinite.{u}) (T : CompHaus.{u})
    (p : profiniteToCompHaus.obj P ⟶ T) [Epi p] (q : ℕ) :
    ∀ n, FP scalarFreeProjectives q (towerObj P T p n) := by
  induction q with
  | zero =>
    intro n
    let hS := tower_shortExact P T p n
    letI : Epi (towerSeq P T p n).g := hS.epi_g
    exact fp0_epi scalarFreeProjectives (towerSeq P T p n).g
      (scalarFree_FP_zero (compactRelationProfinite P T p n))
  | succ q ih =>
    intro n
    exact fp_cokernel scalarFreeProjectives q (towerSeq P T p n)
      (tower_shortExact P T p n) (ih (n+1))
      ((scalarFree_free_syzygy_fp (q+1)).1 (compactRelationProfinite P T p n))

theorem scalarFree_compact_fp (T : CompHaus.{u}) (q : ℕ) :
    FP scalarFreeProjectives q (compactFreeFunctor.obj T) := by
  letI := CompHaus.presentation.epi_π T
  exact scalarFree_compactTower_fp (Stonean.toProfinite.obj T.presentation) T
    (CompHaus.presentation.π T) q 0

theorem scalarFree_finCoproduct_fp (q : ℕ) {k : ℕ} (X : Fin k → CM.Ambient.{u})
    (h : ∀ j, FP scalarFreeProjectives q (X j)) :
    FP scalarFreeProjectives q (∐ X) := by
  induction k with
  | zero =>
    have hz : IsZero (∐ X) := (IsZero.iff_id_eq_zero _).mpr (by
      apply Sigma.hom_ext
      intro j
      exact Fin.elim0 j)
    exact fp_iso scalarFreeProjectives hz.isoZero.symm
      (fp_of_finite scalarFreeProjectives q scalarFreeProjectives.zero)
  | succ k ih =>
    exact fp_iso scalarFreeProjectives (finCoproductSuccIso X)
      ((fp_sum_iff scalarFreeProjectives q _ _).mpr
        ⟨h 0,ih (fun j : Fin k => X j.succ) (fun j => h j.succ)⟩)

theorem scalarFree_resolution_fp (R : Resolution.{u})
    (h : ∀ n q, FP scalarFreeProjectives q (R.term n)) (q : ℕ) :
    ∀ n, FP scalarFreeProjectives q (tower R n) := by
  induction q with
  | zero =>
    intro n
    letI := towerCover_epi R n
    exact fp0_epi scalarFreeProjectives (towerCover R n) (h n 0)
  | succ q ih =>
    intro n
    exact fp_cokernel scalarFreeProjectives q (seq R n)
      (seq_shortExact R n) (ih (n+1)) (h n (q+1))

theorem scalarFree_circleTerm_fp (I : Type u) (S : Profinite.{u}) (B : UniversalBD.{u})
    (n q : ℕ) : FP scalarFreeProjectives q ((circleResolution I S B).term n) := by
  apply fp_iso scalarFreeProjectives (circleTermIso I S (B.arity n))
  exact scalarFree_finCoproduct_fp q _ (fun j => scalarFree_compact_fp _ q)

theorem scalarFree_circle_fp (I : Type u) (q : ℕ) :
    FP scalarFreeProjectives q (circleProductCondensed I) := by
  apply fp_iso scalarFreeProjectives (pointCircleIso I)
  exact scalarFree_resolution_fp (circleResolution I pointProbe actualUniversalBD)
    (scalarFree_circleTerm_fp I pointProbe actualUniversalBD) q 0

#print axioms scalarFree_free_syzygy_fp
#print axioms scalarFree_compact_fp
#print axioms scalarFree_circle_fp
end CM
