import CMDGCondensedCM4P3DerivedCM5R0RelativeBoundarySupport
import CMDGCondensedCM4P3DerivedCM5R0ProbeTensorNatural

/-! The finite-support result is transferred along natural comparisons
to actual tensors of the genuine condensed integer product. -/
noncomputable section
set_option backward.isDefEq.respectTransparency false
universe u
open CategoryTheory Limits Opposite MonoidalCategory
namespace CMDG.CondensedCM5R0.BreenDeligneProbe
open RealProductProjection RealCircleStoneanPresheaf RealCircleFiniteCoordinateNaturality
open FiniteTorusBoundary

def integerDirectRestrict (I : Type u) (F : Finset I) :
    integerDirectCondensed I ⟶ integerDirectCondensed (↥F) :=
  ⟨integerRestrict I F⟩

theorem integerDirectIso_natural (I : Type u) (F : Finset I) :
    integerDirectRestrict I F ≫ (integerDirectIso (↥F)).hom =
      (integerDirectIso I).hom ≫ integerReindex I (↥F) Subtype.val := by
  letI : HasLimitsOfSize.{u,u+1} Mod.{u} := hasLimitsOfSizeShrink.{u,u+1,u+1,u} _
  let E := Condensed.StoneanCompHaus.equivalence Mod.{u}
  exact E.counitIso.inv.naturality (integerDirectRestrict I F)

theorem relativeLocalizationIso_natural (P : SetPsh.{u}) {A B : Psh.{u}} (f : A ⟶ B) :
    (relativeSheafify P).map f ≫ (relativeLocalizationIso P B).hom =
      (relativeLocalizationIso P A).hom ≫ (relativeOnSheaf P).map (moduleSheafification.map f) := by
  change (relativeSheafify P).map f ≫ (relativeSheafify P).map (toSheafify J B) =
    (relativeSheafify P).map (toSheafify J A) ≫
      (relativeSheafify P).map ((sheafToPresheaf J Mod).map (moduleSheafification.map f))
  rw [← Functor.map_comp, ← Functor.map_comp]
  exact congrArg (relativeSheafify P).map ((sheafificationAdjunction J Mod).unit.naturality f)

theorem relativeIntegerIso_natural (I : Type u) (S : Profinite.{u}) (F : Finset I) :
    relativeIntegerRestrict I S F ≫ (relativeIntegerIso (↥F) S).hom =
      (relativeIntegerIso I S).hom ≫
        (relativeOnSheaf (probeSet S)).map (integerReindex I (↥F) Subtype.val) := by
  let P := probeSet S
  let R := relativeOnSheaf P
  let i := integerDirectRestrict I F
  let a := (sheafificationIso (integerDirectCondensed I)).inv
  let b := (sheafificationIso (integerDirectCondensed (↥F))).inv
  let c := (integerDirectIso I).hom
  let d := (integerDirectIso (↥F)).hom
  let r := integerReindex I (↥F) Subtype.val
  have hn : moduleSheafification.map (integerRestrict I F) ≫ b = a ≫ i :=
    (sheafificationNatIso (J:=J) (D:=Mod)).inv.naturality i
  have hc : i ≫ d = c ≫ r := integerDirectIso_natural I F
  change (relativeSheafify P).map (integerRestrict I F) ≫
    ((relativeLocalizationIso P (integerPsh (↥F))).hom ≫ R.map (b ≫ d)) =
    ((relativeLocalizationIso P (integerPsh I)).hom ≫ R.map (a ≫ c)) ≫ R.map r
  rw [← Category.assoc,relativeLocalizationIso_natural,Category.assoc,
      ← R.map_comp,← Category.assoc,hn,Category.assoc,hc]
  rw [Category.assoc, ← R.map_comp,Category.assoc]

def integerTensorIso (I : Type u) (S : Profinite.{u}) :
    relativeInteger I S ≅ (FFree.obj (probeSet S) ⊗ integers I) :=
  relativeIntegerIso I S ≪≫ (relativeTensorNatIso (probeSet S)).app (integers I)

theorem integerTensorIso_natural (I : Type u) (S : Profinite.{u}) (F : Finset I) :
    relativeIntegerRestrict I S F ≫ (integerTensorIso (↥F) S).hom =
      (integerTensorIso I S).hom ≫ (FFree.obj (probeSet S) ◁ integerReindex I (↥F) Subtype.val) := by
  let R := relativeOnSheaf (probeSet S)
  let e := relativeTensorNatIso (probeSet S)
  let r := integerReindex I (↥F) Subtype.val
  have hn : R.map r ≫ e.hom.app (integers (↥F)) =
    e.hom.app (integers I) ≫ (FFree.obj (probeSet S) ◁ r) := e.hom.naturality r
  change relativeIntegerRestrict I S F ≫ ((relativeIntegerIso (↥F) S).hom ≫
    e.hom.app (integers (↥F))) = ((relativeIntegerIso I S).hom ≫
      e.hom.app (integers I)) ≫ (FFree.obj (probeSet S) ◁ r)
  rw [← Category.assoc, relativeIntegerIso_natural, Category.assoc, hn, Category.assoc]

theorem tensorIntegerHom_finiteSupport (I : Type u) (S : Profinite.{u})
    (g : FFree.obj (probeSet S) ⊗ integers I ⟶ discreteIntegerCoeff) :
    ∃ F : Finset I, ∃ b : FFree.obj (probeSet S) ⊗ integers (↥F) ⟶ discreteIntegerCoeff,
      (FFree.obj (probeSet S) ◁ integerReindex I (↥F) Subtype.val) ≫ b = g := by
  obtain ⟨F,b,hb⟩ := relativeIntegerHom_finiteSupport_all I S ((integerTensorIso I S).hom ≫ g)
  refine ⟨F,(integerTensorIso (↥F) S).inv ≫ b,?_⟩
  apply (cancel_epi (integerTensorIso I S).hom).1
  rw [← Category.assoc, ← integerTensorIso_natural, Category.assoc,Iso.hom_inv_id_assoc]
  exact hb

#print axioms tensorIntegerHom_finiteSupport
end CMDG.CondensedCM5R0.BreenDeligneProbe
