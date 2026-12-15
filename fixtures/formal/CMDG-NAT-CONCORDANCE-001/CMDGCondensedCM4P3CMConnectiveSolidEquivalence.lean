import CMDGCondensedCM4P3CMProjectiveInternalHom

noncomputable section
set_option backward.isDefEq.respectTransparency false
set_option maxHeartbeats 300000
open CategoryTheory Limits DerivedCategory
open scoped CM
universe u
namespace CM
local instance : HasDerivedCategory.{u+2} CM.Ambient.{u} := HasDerivedCategory.standard _
local instance : HasDerivedCategory.{u+2} Solid.{u} := HasDerivedCategory.standard _

def connectiveSolidHomology : ObjectProperty AmbientDerivedMonoidal.{u} :=
  fun X => ∀ i : ℤ, solidObjects ((homologyFunctor CM.Ambient i).obj X.obj)

def connectiveSolidFunctor : SolidDerivedMonoidal.{u} ⥤
    (connectiveSolidHomology.{u}).FullSubcategory :=
  connectiveSolidHomology.lift derivedSolidInclusion derivedSolidInclusion_solidHomology

local instance : connectiveSolidFunctor.{u}.Full := inferInstanceAs
  ((connectiveSolidHomology.lift derivedSolidInclusion derivedSolidInclusion_solidHomology).Full)
local instance : connectiveSolidFunctor.{u}.Faithful := inferInstanceAs
  ((connectiveSolidHomology.lift derivedSolidInclusion derivedSolidInclusion_solidHomology).Faithful)

local instance : connectiveSolidFunctor.{u}.EssSurj where
  mem_essImage X := by
    obtain ⟨Y,⟨e⟩⟩ := (connective_solid_essImage_iff X.obj).2 X.property
    exact ⟨Y,⟨ObjectProperty.isoMk _ e⟩⟩

def connectiveSolidEquivalence : SolidDerivedMonoidal.{u} ≌
    (connectiveSolidHomology.{u}).FullSubcategory :=
  by
    letI : connectiveSolidFunctor.{u}.IsEquivalence := {}
    exact connectiveSolidFunctor.asEquivalence

#print axioms connectiveSolidEquivalence
end CM
