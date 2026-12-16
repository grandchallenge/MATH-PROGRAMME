import CMDGCondensedCM4P3CMSignedHomotopyAdjunction

noncomputable section
set_option backward.isDefEq.respectTransparency false
set_option maxHeartbeats 500000
set_option synthInstance.maxHeartbeats 100000
open CategoryTheory CategoryTheory.Functor Limits MonoidalCategory MonoidalClosed HomologicalComplex
open scoped CM
universe u
namespace CM
local instance : HasDerivedCategory.{u+2} Solid.{u} := HasDerivedCategory.standard _
local notation "c" => ComplexShape.down ℕ

def signedDerivedTensor (P : SolidModels.{u}) :
    SolidDerivedMonoidal.{u} ⥤ SolidDerivedMonoidal.{u} :=
  derivedFromProjective (signedHomotopyTensor P.obj)

def signedDerivedInternalHom (P : SolidModels.{u}) :
    SolidDerivedMonoidal.{u} ⥤ SolidDerivedMonoidal.{u} :=
  derivedFromProjective (signedHomotopyInternalHom P.obj)

def signedDerivedAdjunction (P : SolidModels.{u}) :
    signedDerivedTensor P ⊣ signedDerivedInternalHom P :=
  derivedProjectiveAdjunction (signedHomotopyTensorHomAdjunction P.obj)
    (fun X h n => solidTensorComplex_projective P.obj X.as P.property h n)

def signedDerivedModelCompare (P : SolidModels.{u}) :
    solidDerivedLocalization.{u} ⋙ signedDerivedTensor P ≅
      solidDerivedLocalization ⋙ tensorLeft (solidDerivedLocalization.obj P) := by
  let A := projectiveTerm Solid.{u}
  let E := projectiveDerivedEquivalence (C := Solid.{u})
  let I := (projectiveHomotopyObjects Solid.{u}).ι
  let J := modelQuotient A
  let L := nonnegativeLocalization (C := Solid.{u})
  let H := signedHomotopyTensor P.obj
  let U := (modelChainObjects A).ι
  let Q := HomotopyCategory.quotient Solid.{u} c
  let D := solidDerivedLocalization.{u}
  let e : D ⋙ signedDerivedTensor P ≅ J ⋙ I ⋙ H ⋙ L := by
    change (J ⋙ E.functor) ⋙ ((E.inverse ⋙ I) ⋙ H ⋙ L) ≅ _
    exact (Iso.refl (J ⋙ ((E.functor ⋙ E.inverse) ⋙ (I ⋙ H ⋙ L)))) ≪≫
      isoWhiskerLeft J (isoWhiskerRight E.unitIso.symm (I ⋙ H ⋙ L)) ≪≫ Iso.refl _
  let k : J ⋙ I ⋙ H ⋙ L ≅ U ⋙ tensorLeft P.obj ⋙ Q ⋙ L := Iso.refl _
  let z : U ⋙ tensorLeft P.obj ⋙ Q ⋙ L ≅ tensorLeft P ⋙ D := Iso.refl _
  let t : D ⋙ tensorLeft (D.obj P) ≅ tensorLeft P ⋙ D :=
    NatIso.ofComponents (fun X => solidDerivedTensorIso P X) (by
      intro X Y f
      exact Functor.LaxMonoidal.μ_natural_right D P f)
  exact e ≪≫ k ≪≫ z ≪≫ t.symm

def signedDerivedTensorCompare (P : SolidModels.{u}) :
    signedDerivedTensor P ≅ tensorLeft (solidDerivedLocalization.obj P) := by
  let L := solidDerivedLocalization.{u}
  let W := modelChainWeakEquivalence (projectiveTerm Solid.{u})
  letI : Localization.Lifting L W (L ⋙ signedDerivedTensor P)
      (signedDerivedTensor P) := ⟨Iso.refl _⟩
  letI : Localization.Lifting L W (L ⋙ tensorLeft (L.obj P))
      (tensorLeft (L.obj P)) := ⟨Iso.refl _⟩
  exact Localization.liftNatIso L W _ _ _ _ (signedDerivedModelCompare P)

def signedIntrinsicTensorHomAdjunction (P : SolidModels.{u}) :
    tensorLeft (solidDerivedLocalization.obj P) ⊣ signedDerivedInternalHom P :=
  (signedDerivedAdjunction P).ofNatIsoLeft (signedDerivedTensorCompare P)

@[instance_reducible]
def connectiveSolidClosed : MonoidalClosed SolidDerivedMonoidal.{u} where
  closed X := by
    let L := solidDerivedLocalization.{u}
    haveI : L.EssSurj := Localization.essSurj L (modelChainWeakEquivalence (projectiveTerm Solid.{u}))
    let P := L.objPreimage X
    let e := L.objObjPreimageIso X
    exact ⟨signedDerivedInternalHom P,
      (signedIntrinsicTensorHomAdjunction P).ofNatIsoLeft ((tensoringLeft _).mapIso e)⟩

#print axioms signedIntrinsicTensorHomAdjunction
#print axioms connectiveSolidClosed
end CM
