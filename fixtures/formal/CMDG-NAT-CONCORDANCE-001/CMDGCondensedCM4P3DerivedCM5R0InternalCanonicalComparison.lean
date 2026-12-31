import CMDGCondensedCM4P3DerivedCM5R0FreeProbeTensor

noncomputable section
set_option backward.isDefEq.respectTransparency false
universe u
open CategoryTheory Limits MonoidalCategory MonoidalClosed Opposite
namespace CMDG.CondensedCM5R0.BreenDeligneProbe

def internalCanonicalComparison (T S : Profinite.{u}) (n : ℕ) :
    (internalDerived (underivedObject T) n).obj (underivedObject S) ⟶
      (internalDerived (freeProbe T) n).obj (underivedObject S) :=
  (internalDerivedPre ((Condensed.profiniteSolidification Coeff).app T) n).app (underivedObject S)

theorem internalCanonicalComparison_positive (T S : Profinite.{u}) (n : ℕ) :
    IsIso (internalCanonicalComparison T S (n+1)) :=
  (solidInternalDerived_isZero T S n).isIso (freeInternalDerived_isZero T S n) _

theorem rightDerivedZero_transform {F G : Ambient.{u} ⥤ Ambient.{u}}
    [F.Additive] [G.Additive] (α : F ⟶ G) (Y : Ambient.{u}) :
    F.toRightDerivedZero.app Y ≫ (α.rightDerived 0).app Y =
      α.app Y ≫ G.toRightDerivedZero.app Y := by
  let I := injectiveResolution Y
  let f := (NatTrans.mapHomologicalComplex α (ComplexShape.up ℕ)).app I.cocomplex
  have h : I.toRightDerivedZero' F ≫ HomologicalComplex.cyclesMap f 0 =
      α.app Y ≫ I.toRightDerivedZero' G := by
    apply (cancel_mono (HomologicalComplex.iCycles _ _)).mp
    simp only [Category.assoc, HomologicalComplex.cyclesMap_i,
      InjectiveResolution.toRightDerivedZero'_comp_iCycles_assoc,
      InjectiveResolution.toRightDerivedZero'_comp_iCycles]
    exact α.naturality (I.ι.f 0)
  rw [I.toRightDerivedZero_eq F, I.toRightDerivedZero_eq G, I.rightDerived_app_eq α]
  simp only [Category.assoc, Iso.inv_hom_id_assoc]
  change I.toRightDerivedZero' F ≫ HomologicalComplex.homologyπ _ 0 ≫
    HomologicalComplex.homologyMap f 0 ≫ _ =
    α.app Y ≫ I.toRightDerivedZero' G ≫ HomologicalComplex.homologyπ _ 0 ≫ _
  rw [HomologicalComplex.homologyπ_naturality_assoc, ← Category.assoc, h, Category.assoc]

theorem internalCanonicalComparison_zero (T S : Profinite.{u}) :
    internalCanonicalComparison T S 0 ≫
      (internalDerivedZeroIso (freeProbe T)).hom.app (underivedObject S) =
    (internalDerivedZeroIso (underivedObject T)).hom.app (underivedObject S) ≫
      (MonoidalClosed.pre ((Condensed.profiniteSolidification Coeff).app T)).app (underivedObject S) := by
  let F := ihom (underivedObject T)
  let G := ihom (freeProbe T)
  let α := MonoidalClosed.pre ((Condensed.profiniteSolidification Coeff).app T)
  change (α.rightDerived 0).app (underivedObject S) ≫
    G.rightDerivedZeroIsoSelf.hom.app (underivedObject S) =
    F.rightDerivedZeroIsoSelf.hom.app (underivedObject S) ≫ α.app (underivedObject S)
  apply (cancel_epi (F.toRightDerivedZero.app (underivedObject S))).mp
  rw [← Category.assoc, rightDerivedZero_transform, Category.assoc,
    Functor.rightDerivedZeroIsoSelf_inv_hom_id_app, Category.comp_id,
    ← Category.assoc, Functor.rightDerivedZeroIsoSelf_inv_hom_id_app, Category.id_comp]

#print axioms internalCanonicalComparison_positive
#print axioms internalCanonicalComparison_zero
end CMDG.CondensedCM5R0.BreenDeligneProbe
