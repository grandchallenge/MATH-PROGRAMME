import CMDGCondensedCM4P3CMConnectiveDerivedClosed

noncomputable section
set_option backward.isDefEq.respectTransparency false
set_option maxHeartbeats 500000
set_option synthInstance.maxHeartbeats 100000
open CategoryTheory CategoryTheory.Functor Limits MonoidalCategory MonoidalClosed
open scoped CM
universe u
namespace CM
local instance : HasDerivedCategory.{u+2} CM.Ambient.{u} := HasDerivedCategory.standard _
local instance : HasDerivedCategory.{u+2} Solid.{u} := HasDerivedCategory.standard _
local instance : MonoidalClosed SolidDerivedMonoidal.{u} := connectiveSolidClosed

def mixedDerivedTensorCompare (A : AmbientDerivedMonoidal.{u}) :
    derivedSolidification ⋙ tensorLeft (derivedSolidification.obj A) ≅
      tensorLeft A ⋙ derivedSolidification :=
  NatIso.ofComponents (fun B => Functor.Monoidal.μIso derivedSolidification A B)
    (by
      intro B C f
      exact Functor.LaxMonoidal.μ_natural_right derivedSolidification A f)

def mixedDerivedTensorHomAdjunction (A : AmbientDerivedMonoidal.{u}) :
    tensorLeft A ⋙ derivedSolidification ⊣
      ihom (derivedSolidification.obj A) ⋙ derivedSolidInclusion :=
  (derivedSolidificationAdjunction.comp (ihom.adjunction (derivedSolidification.obj A))).ofNatIsoLeft
    (mixedDerivedTensorCompare A)

def mixedDerivedMappingEquiv (A B : AmbientDerivedMonoidal.{u}) (C : SolidDerivedMonoidal.{u}) :
    (A ⊗ B ⟶ derivedSolidInclusion.obj C) ≃
      (B ⟶ derivedSolidInclusion.obj ((ihom (derivedSolidification.obj A)).obj C)) :=
  (derivedSolidificationAdjunction.homEquiv (A ⊗ B) C).symm.trans
    ((mixedDerivedTensorHomAdjunction A).homEquiv B C)

theorem mixedDerivedMapping_solidHomology (A : AmbientDerivedMonoidal.{u}) (C : SolidDerivedMonoidal.{u})
    (i : ℤ) :
    solidObjects ((DerivedCategory.homologyFunctor CM.Ambient i).obj
      (derivedSolidInclusion.obj ((ihom (derivedSolidification.obj A)).obj C)).obj) :=
  derivedSolidInclusion_solidHomology _ i

#print axioms mixedDerivedTensorHomAdjunction
#print axioms mixedDerivedMappingEquiv
#print axioms mixedDerivedMapping_solidHomology
end CM
