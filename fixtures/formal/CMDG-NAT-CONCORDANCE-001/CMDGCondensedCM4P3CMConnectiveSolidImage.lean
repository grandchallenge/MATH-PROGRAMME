import CMDGCondensedCM4P3CMTruncationDetection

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
private noncomputable instance : HasExt.{u+2} CM.Ambient.{u} := HasExt.standard _
private noncomputable instance : HasExt.{u+2} Solid.{u} := HasExt.standard _
local instance : HasDerivedCategory.{u+2} CM.Ambient.{u} := HasDerivedCategory.standard _
local instance : HasDerivedCategory.{u+2} Solid.{u} := HasDerivedCategory.standard _

theorem exactSolidInclusion_isLE_iff (X : DerivedCategory Solid.{u}) (a : ℤ) :
    (solidObjects.ι.mapDerivedCategory.obj X).IsLE a ↔ X.IsLE a := by
  rw [DerivedCategory.isLE_iff,DerivedCategory.isLE_iff]
  apply forall_congr'
  intro i
  apply forall_congr'
  intro hi
  let j := derived_cohomologyIso solidObjects.ι X i
  constructor
  · intro h
    exact IsZero.of_full_of_faithful_of_isZero solidObjects.ι _ (h.of_iso j.symm)
  · intro h
    exact (solidObjects.ι.map_isZero h).of_iso j

theorem boundedSolid_isConnectiveImage (X : AmbientDerivedMonoidal.{u}) (a : ℤ)
    (ha : X.obj.IsGE a)
    (h : ∀ i : ℤ, solidObjects ((homologyFunctor CM.Ambient i).obj X.obj)) :
    derivedSolidInclusion.essImage X := by
  have hb := (nonnegativeDerivedObjects_iff_isLE X.obj).1 X.property
  have hF (i : ℤ) : solidObjects.ι.essImage ((homologyFunctor CM.Ambient i).obj X.obj) :=
    ⟨⟨_,h i⟩,⟨Iso.refl _⟩⟩
  have he : FiniteDerivedImage solidObjects.ι X.obj := by
    by_cases hh : a ≤ 0
    · have hnat : a + ((-a).toNat : ℤ) = 0 := by omega
      exact bounded_cohomology_image solidObjects.ι solid_mapExt_bijective X.obj a (-a).toNat ha (hnat.symm ▸ hb) hF
    · letI := ha
      letI := hb
      exact finiteDerivedImage_zero solidObjects.ι X.obj (TStructure.t.isZero X.obj 0 a (by omega))
  obtain ⟨Y,_,⟨e⟩⟩ := he
  letI := hb
  have hY : Y.IsLE 0 :=
    (exactSolidInclusion_isLE_iff Y 0).1 (TStructure.t.isLE_of_iso e.symm 0)
  let Z : SolidDerivedMonoidal.{u} := ⟨Y,(nonnegativeDerivedObjects_iff_isLE Y).2 hY⟩
  exact ⟨Z,⟨ObjectProperty.isoMk _ (derivedSolidInclusionCompare.app Z ≪≫ e)⟩⟩

theorem unit_precomp_image_bijective (X Z : AmbientDerivedMonoidal.{u})
    (hZ : derivedSolidInclusion.essImage Z) :
    Function.Bijective (fun g : derivedSolidInclusion.obj (derivedSolidification.obj X) ⟶ Z =>
      derivedSolidificationAdjunction.unit.app X ≫ g) := by
  obtain ⟨W,⟨i⟩⟩ := hZ
  let uX := derivedSolidificationAdjunction.unit.app X
  have h : Function.Bijective (fun g : derivedSolidInclusion.obj (derivedSolidification.obj X) ⟶ derivedSolidInclusion.obj W =>
      uX ≫ g) := by
    have he : (fun g : derivedSolidInclusion.obj (derivedSolidification.obj X) ⟶ derivedSolidInclusion.obj W =>
      uX ≫ g) ∘ (derivedSolidInclusion.map : (derivedSolidification.obj X ⟶ W) → _) =
        (derivedSolidificationAdjunction.homEquiv X W : _ → _) := by
      funext g
      exact (derivedSolidificationAdjunction.homEquiv_unit _ _ _).symm
    have hm : Function.Bijective (derivedSolidInclusion.map :
        (derivedSolidification.obj X ⟶ W) → _) :=
      ⟨derivedSolidInclusion.map_injective,derivedSolidInclusion.map_surjective⟩
    exact (Function.Bijective.of_comp_iff _ hm).mp
      (he ▸ (derivedSolidificationAdjunction.homEquiv X W).bijective)

  constructor
  · intro f g hf
    apply (cancel_mono i.inv).1
    apply h.injective
    simpa only [Category.assoc] using congrArg (fun k => k ≫ i.inv) hf
  · intro f
    obtain ⟨g,hg⟩ := h.surjective (f ≫ i.inv)
    refine ⟨g ≫ i.hom,?_⟩
    change uX ≫ g ≫ i.hom = f
    rw [← Category.assoc,show uX ≫ g = f ≫ i.inv from hg,Category.assoc,i.inv_hom_id,Category.comp_id]

#print axioms exactSolidInclusion_isLE_iff
#print axioms boundedSolid_isConnectiveImage
#print axioms unit_precomp_image_bijective
end CM
