import CMDGCondensedCM4P3CMExtendFunctorComparison
import CMDGCondensedCM4P3CMDerivedHeart

noncomputable section
set_option backward.isDefEq.respectTransparency false
set_option maxHeartbeats 400000
set_option quotPrecheck false
open CategoryTheory CategoryTheory.Functor Limits HomologicalComplex
open scoped CM
universe u
namespace CM
section
variable {C : Type*} [Category* C] [Abelian C] [HasDerivedCategory C]
variable (A : ObjectProperty C)

def modelChainToDerivedIso :
    modelChainLocalization A ⋙ (nonnegativeDerivedObjects C).ι ≅
      (modelChainObjects A).ι ⋙ ComplexShape.embeddingDownNat.extendFunctor C ⋙ DerivedCategory.Q :=
  NatIso.ofComponents
    (fun X => (DerivedCategory.quotientCompQhIso C).app (X.obj.extend ComplexShape.embeddingDownNat))
    (by
      intro X Y f
      exact DerivedCategory.quotientCompQhIso_hom_naturality (extendMap f.hom ComplexShape.embeddingDownNat))
end

variable [HasDerivedCategory CM.Ambient.{u}] [HasDerivedCategory Solid.{u}]
local instance : PreservesFiniteLimits solidObjects.{u}.ι := solidInclusion_preservesFiniteLimits
local instance : PreservesFiniteColimits solidObjects.{u}.ι := solidInclusion_preservesFiniteColimits
local instance : solidObjects.{u}.ι.Additive := inferInstance
def derivedInclusionModelCompare :
    (solidDerivedLocalization.{u} ⋙ (ObjectProperty.ι (nonnegativeDerivedObjects Solid.{u}))) ⋙ ((ObjectProperty.ι solidObjects.{u})).mapDerivedCategory ≅
      (relativeInclusion.{u} ⋙ relativeLocalization) ⋙ (ObjectProperty.ι (nonnegativeDerivedObjects CM.Ambient.{u})) := by
  calc
    _ ≅ ((ObjectProperty.ι (modelChainObjects (projectiveTerm Solid.{u}))) ⋙ (ComplexShape.embeddingDownNat).extendFunctor Solid.{u} ⋙ DerivedCategory.Q) ⋙ ((ObjectProperty.ι solidObjects.{u})).mapDerivedCategory :=
      isoWhiskerRight (modelChainToDerivedIso (projectiveTerm Solid.{u})) _
    _ ≅ (ObjectProperty.ι (modelChainObjects (projectiveTerm Solid.{u}))) ⋙ (ComplexShape.embeddingDownNat).extendFunctor Solid.{u} ⋙ (DerivedCategory.Q ⋙ ((ObjectProperty.ι solidObjects.{u})).mapDerivedCategory) :=
      Iso.refl _
    _ ≅ (ObjectProperty.ι (modelChainObjects (projectiveTerm Solid.{u}))) ⋙ (ComplexShape.embeddingDownNat).extendFunctor Solid.{u} ⋙ (((ObjectProperty.ι solidObjects.{u})).mapHomologicalComplex (.up ℤ) ⋙ DerivedCategory.Q) :=
      isoWhiskerLeft (ObjectProperty.ι (modelChainObjects (projectiveTerm Solid.{u}))) (isoWhiskerLeft ((ComplexShape.embeddingDownNat).extendFunctor Solid.{u}) ((ObjectProperty.ι solidObjects.{u})).mapDerivedCategoryFactors)
    _ ≅ (ObjectProperty.ι (modelChainObjects (projectiveTerm Solid.{u}))) ⋙ ((ComplexShape.embeddingDownNat).extendFunctor Solid.{u} ⋙ ((ObjectProperty.ι solidObjects.{u})).mapHomologicalComplex (.up ℤ)) ⋙ DerivedCategory.Q :=
      Iso.refl _
    _ ≅ (ObjectProperty.ι (modelChainObjects (projectiveTerm Solid.{u}))) ⋙ (((ObjectProperty.ι solidObjects.{u})).mapHomologicalComplex (.down ℕ) ⋙ (ComplexShape.embeddingDownNat).extendFunctor CM.Ambient.{u}) ⋙ DerivedCategory.Q :=
      isoWhiskerLeft (ObjectProperty.ι (modelChainObjects (projectiveTerm Solid.{u}))) (isoWhiskerRight (mapExtendFunctorIso ComplexShape.embeddingDownNat (ObjectProperty.ι solidObjects.{u})) DerivedCategory.Q)
    _ ≅ relativeInclusion ⋙ ((modelChainObjects relativeTerm.{u}).ι ⋙
      (ComplexShape.embeddingDownNat).extendFunctor CM.Ambient.{u} ⋙ DerivedCategory.Q) := Iso.refl _
    _ ≅ relativeInclusion ⋙ (relativeLocalization ⋙ (ObjectProperty.ι (nonnegativeDerivedObjects CM.Ambient.{u}))) :=
      isoWhiskerLeft relativeInclusion (modelChainToDerivedIso relativeTerm.{u}).symm
    _ ≅ _ := Iso.refl _

def derivedSolidInclusionCompare :
    derivedSolidInclusion.{u} ⋙ (ObjectProperty.ι (nonnegativeDerivedObjects CM.Ambient.{u})) ≅ (ObjectProperty.ι (nonnegativeDerivedObjects Solid.{u})) ⋙ ((ObjectProperty.ι solidObjects.{u})).mapDerivedCategory := by
  let L := solidDerivedLocalization.{u}
  let W := modelChainWeakEquivalence (projectiveTerm Solid.{u})
  let G := L ⋙ ((ObjectProperty.ι (nonnegativeDerivedObjects Solid.{u})) ⋙ ((ObjectProperty.ι solidObjects.{u})).mapDerivedCategory)
  let H := relativeInclusion ⋙ (relativeLocalization ⋙ (ObjectProperty.ι (nonnegativeDerivedObjects CM.Ambient.{u})))
  letI : Localization.Lifting L W H (derivedSolidInclusion ⋙ (ObjectProperty.ι (nonnegativeDerivedObjects CM.Ambient.{u}))) :=
    ⟨(Functor.associator _ _ _).symm ≪≫
      isoWhiskerRight derivedSolidInclusion_fac (ObjectProperty.ι (nonnegativeDerivedObjects CM.Ambient.{u})) ≪≫ Functor.associator _ _ _⟩
  letI : Localization.Lifting L W G ((ObjectProperty.ι (nonnegativeDerivedObjects Solid.{u})) ⋙ ((ObjectProperty.ι solidObjects.{u})).mapDerivedCategory) := ⟨Iso.refl _⟩
  exact Localization.liftNatIso L W H G _ _ derivedInclusionModelCompare.symm

theorem derivedSolidInclusion_solidHomology (X : SolidDerivedMonoidal.{u}) (i : ℤ) :
    solidObjects ((DerivedCategory.homologyFunctor CM.Ambient i).obj (derivedSolidInclusion.obj X).obj) := by
  let h := DerivedCategory.homologyFunctor CM.Ambient.{u} i
  let z := derivedSolidInclusionCompare.app X
  let j := derived_cohomologyIso (ObjectProperty.ι solidObjects.{u}) X.obj i
  exact solidObjects.prop_of_iso ((h.mapIso z ≪≫ j).symm)
    ((DerivedCategory.homologyFunctor Solid.{u} i).obj X.obj).property

#print axioms modelChainToDerivedIso
#print axioms derivedSolidInclusionCompare
#print axioms derivedSolidInclusion_solidHomology
end CM
