import CMDGCondensedCM4P3CMConnectiveSolidImage

noncomputable section
set_option backward.isDefEq.respectTransparency false
set_option maxHeartbeats 400000
open CategoryTheory Limits DerivedCategory Abelian
open scoped CM
universe u
namespace CM
local instance : PreservesFiniteLimits solidObjects.{u}.ι := solidInclusion_preservesFiniteLimits
local instance : PreservesFiniteColimits solidObjects.{u}.ι := solidInclusion_preservesFiniteColimits
local instance : solidObjects.{u}.ι.Additive := inferInstance
local instance : HasDerivedCategory.{u+2} CM.Ambient.{u} := HasDerivedCategory.standard _
local instance : HasDerivedCategory.{u+2} Solid.{u} := HasDerivedCategory.standard _
local notation "t" => DerivedCategory.TStructure.t

def connectiveTrunc (X : AmbientDerivedMonoidal.{u}) (a : ℤ) : AmbientDerivedMonoidal.{u} := by
  letI := (nonnegativeDerivedObjects_iff_isLE X.obj).1 X.property
  exact ⟨((t).truncGE a).obj X.obj,(nonnegativeDerivedObjects_iff_isLE _).2 inferInstance⟩

theorem connectiveTrunc_solidHomology (X : AmbientDerivedMonoidal.{u}) (a : ℤ)
    (h : ∀ i : ℤ, solidObjects ((homologyFunctor CM.Ambient i).obj X.obj)) :
    ∀ i : ℤ, solidObjects ((homologyFunctor CM.Ambient i).obj (connectiveTrunc X a).obj) := by
  intro i
  let tt := DerivedCategory.TStructure.t (C := CM.Ambient.{u})
  let T := (tt.triangleLTGE a).obj X.obj
  have hT := tt.triangleLTGE_distinguished a X.obj
  change solidObjects ((homologyFunctor CM.Ambient i).obj T.obj₃)
  by_cases hi : i < a
  · haveI : T.obj₃.IsGE a := by dsimp [T]; infer_instance
    obtain ⟨Z,⟨e⟩⟩ := cohomology_essImage_zero solidObjects.ι _
      (isZero_of_isGE T.obj₃ a i hi)
    exact solidObjects.prop_of_iso e Z.property
  · exact solidObjects.prop_of_iso
      (triangle_high_cohomologyIso T hT a i (by dsimp [T]; infer_instance) (by omega))
      (h i)

theorem connectiveTrunc_inImage (X : AmbientDerivedMonoidal.{u}) (a : ℤ)
    (h : ∀ i : ℤ, solidObjects ((homologyFunctor CM.Ambient i).obj X.obj)) :
    derivedSolidInclusion.essImage (connectiveTrunc X a) :=
  boundedSolid_isConnectiveImage _ a (by change ((DerivedCategory.TStructure.t.truncGE a).obj X.obj).IsGE a; infer_instance)
    (connectiveTrunc_solidHomology X a h)

theorem unit_precomp_image_bijective_ambient (X Z : AmbientDerivedMonoidal.{u})
    (hZ : derivedSolidInclusion.essImage Z) :
    Function.Bijective (fun g : (derivedSolidInclusion.obj (derivedSolidification.obj X)).obj ⟶ Z.obj =>
      (derivedSolidificationAdjunction.unit.app X).hom ≫ g) := by
  have h := unit_precomp_image_bijective X Z hZ
  constructor
  · intro f g he
    have hh := h.injective (a₁ := ObjectProperty.homMk f) (a₂ := ObjectProperty.homMk g)
      (ObjectProperty.hom_ext _ he)
    exact congrArg (fun k => k.hom) hh
  · intro f
    obtain ⟨g,hg⟩ := h.surjective (ObjectProperty.homMk f)
    exact ⟨g.hom,congrArg (fun k => k.hom) hg⟩

theorem connective_solid_unit_isIso (X : AmbientDerivedMonoidal.{u})
    (h : ∀ i : ℤ, solidObjects ((homologyFunctor CM.Ambient i).obj X.obj)) :
    IsIso (derivedSolidificationAdjunction.unit.app X) := by
  let Y := derivedSolidInclusion.obj (derivedSolidification.obj X)
  let f := derivedSolidificationAdjunction.unit.app X
  apply (ObjectProperty.isIso_hom_iff _).1
  apply isIso_of_truncGE_map_isIso f.hom
  intro a
  apply truncGE_map_isIso_of_precomp
  · exact unit_precomp_image_bijective_ambient X (connectiveTrunc X a) (connectiveTrunc_inImage X a h)
  · exact unit_precomp_image_bijective_ambient X (connectiveTrunc Y a)
      (connectiveTrunc_inImage Y a (derivedSolidInclusion_solidHomology (derivedSolidification.obj X)))

theorem connective_solid_essImage_iff (X : AmbientDerivedMonoidal.{u}) :
    derivedSolidInclusion.essImage X ↔
      ∀ i : ℤ, solidObjects ((homologyFunctor CM.Ambient i).obj X.obj) := by
  constructor
  · rintro ⟨Y,⟨e⟩⟩ i
    exact solidObjects.prop_of_iso ((homologyFunctor CM.Ambient i).mapIso ((nonnegativeDerivedObjects CM.Ambient).ι.mapIso e))
      (derivedSolidInclusion_solidHomology Y i)
  · intro h
    exact (derivedSolid_unit_iff_image X).1 (connective_solid_unit_isIso X h)

#print axioms connectiveTrunc_solidHomology
#print axioms connective_solid_unit_isIso
#print axioms connective_solid_essImage_iff
end CM
