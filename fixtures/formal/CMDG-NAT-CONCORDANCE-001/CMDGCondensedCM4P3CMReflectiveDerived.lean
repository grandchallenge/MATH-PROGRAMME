import CMDGCondensedCM4P3CMDerivedReflectionAdjunction

noncomputable section
set_option backward.isDefEq.respectTransparency false
set_option maxHeartbeats 400000
open CategoryTheory CategoryTheory.Functor Limits HomologicalComplex
open scoped CM
universe u
namespace CM
variable [HasDerivedCategory CM.Ambient.{u}] [HasDerivedCategory Solid.{u}]

def probeToRelative : AmbientModels.{u} ⥤ RelativeModels.{u} :=
  ObjectProperty.ιOfLE (fun _X h n => probeModel_relativeAcyclic (h n))

def derivedReflectionCompare : relativeDerivedReflection.{u} ≅ derivedSolidification.{u} := by
  let L := ambientDerivedLocalization.{u}
  let W := modelChainWeakEquivalence probeModel.{u}
  let F := modelReflection.{u} ⋙ solidDerivedLocalization.{u}
  letI : Localization.Lifting L W F relativeDerivedReflection :=
    ⟨(Functor.associator probeToRelative relativeLocalization relativeDerivedReflection) ≪≫
      isoWhiskerLeft probeToRelative relativeDerivedReflection_fac ≪≫
      (Functor.associator probeToRelative relativeReflection solidDerivedLocalization).symm⟩
  exact Localization.liftNatIso L W F F relativeDerivedReflection derivedSolidification (Iso.refl F)

def derivedSolidificationAdjunction : derivedSolidification.{u} ⊣ derivedSolidInclusion.{u} :=
  relativeDerivedAdjunction.ofNatIsoLeft derivedReflectionCompare

def derivedSolidInclusionFullyFaithful : derivedSolidInclusion.{u}.FullyFaithful :=
  relativeDerivedAdjunction.fullyFaithfulROfIsIsoCounit

scoped instance : derivedSolidInclusion.{u}.Full := derivedSolidInclusionFullyFaithful.full
scoped instance : derivedSolidInclusion.{u}.Faithful := derivedSolidInclusionFullyFaithful.faithful

scoped instance derivedSolidificationCounit_isIso :
    IsIso (derivedSolidificationAdjunction.{u}).counit := inferInstance

theorem derivedSolidificationLocalization :
    derivedSolidification.{u}.IsLocalization
      ((MorphismProperty.isomorphisms SolidDerivedMonoidal.{u}).inverseImage derivedSolidification) :=
  derivedSolidificationAdjunction.isLocalization

theorem derivedSolid_unit_iff_image (X : AmbientDerivedMonoidal.{u}) :
    IsIso (derivedSolidificationAdjunction.unit.app X) ↔ derivedSolidInclusion.essImage X :=
  derivedSolidificationAdjunction.isIso_unit_app_iff_mem_essImage

#print axioms derivedReflectionCompare
#print axioms derivedSolidificationAdjunction
#print axioms derivedSolidInclusionFullyFaithful
#print axioms derivedSolidificationLocalization
#print axioms derivedSolid_unit_iff_image
end CM
