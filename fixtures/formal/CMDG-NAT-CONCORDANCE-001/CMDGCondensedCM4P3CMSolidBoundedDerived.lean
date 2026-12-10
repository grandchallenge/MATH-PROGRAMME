import CMDGCondensedCM4P3CMBoundedEssentialImage

/-! The actual bounded solid derived category and its essential image. -/
noncomputable section
set_option backward.isDefEq.respectTransparency false
set_option maxHeartbeats 160000
open CategoryTheory Limits Abelian DerivedCategory Pretriangulated ZeroObject
open CMDG.CondensedCM5R0
universe u
namespace CM
local instance : solidObjects.{u}.IsClosedUnderCokernels := solid_cokernels_unconditional
local instance : PreservesFiniteLimits solidObjects.{u}.ι := solidInclusion_preservesFiniteLimits
local instance : PreservesFiniteColimits solidObjects.{u}.ι := solidInclusion_preservesFiniteColimits
private noncomputable instance : HasExt.{u+2} CM.Ambient.{u} := HasExt.standard _
private noncomputable instance : HasExt.{u+2} Solid.{u} := HasExt.standard _
local instance : HasDerivedCategory.{u+2} CM.Ambient.{u} := HasDerivedCategory.standard _
local instance : HasDerivedCategory.{u+2} Solid.{u} := HasDerivedCategory.standard _

abbrev solidDerivedInclusion : DerivedCategory Solid.{u} ⥤ DerivedCategory CM.Ambient.{u} :=
  solidObjects.ι.mapDerivedCategory

theorem solid_boundedDerived_mapBij (X Y : DerivedCategory Solid.{u}) (a b c d : ℤ)
    (ha : X.IsGE a) (hb : X.IsLE b) (hc : Y.IsGE c) (hd : Y.IsLE d) :
    MapHomBij solidDerivedInclusion X Y :=
  boundedDerived_mapBij solidObjects.ι solid_mapExt_bijective X Y a b c d ha hb hc hd

def solidDerived_cohomologyIso (X : DerivedCategory Solid.{u}) (i : ℤ) :
    (homologyFunctor CM.Ambient i).obj (solidDerivedInclusion.obj X) ≅
      ((homologyFunctor Solid i).obj X).obj :=
  derived_cohomologyIso solidObjects.ι X i

theorem solidDerived_cohomology_solid (X : DerivedCategory Solid.{u}) (i : ℤ) :
    solidObjects ((homologyFunctor CM.Ambient i).obj (solidDerivedInclusion.obj X)) :=
  solidObjects.prop_of_iso (solidDerived_cohomologyIso X i).symm
    ((homologyFunctor Solid i).obj X).property

theorem solidDerived_cohomology_isZero_iff (X : DerivedCategory Solid.{u}) (i : ℤ) :
    IsZero ((homologyFunctor CM.Ambient i).obj (solidDerivedInclusion.obj X)) ↔
      IsZero ((homologyFunctor Solid i).obj X) := by
  let Y := (homologyFunctor Solid i).obj X
  let e := solidDerived_cohomologyIso X i
  constructor
  · intro hz
    exact IsZero.of_full_of_faithful_of_isZero solidObjects.ι Y (hz.of_iso e.symm)
  · intro hz
    exact (solidObjects.ι.map_isZero hz).of_iso e

theorem solidDerived_isGE_iff (X : DerivedCategory Solid.{u}) (n : ℤ) :
    (solidDerivedInclusion.obj X).IsGE n ↔ X.IsGE n := by
  rw [DerivedCategory.isGE_iff,DerivedCategory.isGE_iff]
  exact forall_congr' (fun i => forall_congr' (fun _ => solidDerived_cohomology_isZero_iff X i))

theorem solidDerived_isLE_iff (X : DerivedCategory Solid.{u}) (n : ℤ) :
    (solidDerivedInclusion.obj X).IsLE n ↔ X.IsLE n := by
  rw [DerivedCategory.isLE_iff,DerivedCategory.isLE_iff]
  exact forall_congr' (fun i => forall_congr' (fun _ => solidDerived_cohomology_isZero_iff X i))

theorem solidDerived_bounded_essentialImage (K : DerivedCategory CM.Ambient.{u}) (a b : ℤ)
    (ha : K.IsGE a) (hb : K.IsLE b) :
    (∀ i : ℤ, solidObjects ((homologyFunctor CM.Ambient i).obj K)) ↔
      ∃ X : DerivedCategory Solid.{u}, X.IsGE a ∧ X.IsLE b ∧
        Nonempty (solidDerivedInclusion.obj X ≅ K) := by
  constructor
  · intro h
    have he : FiniteDerivedImage solidObjects.ι K := by
      by_cases hab : a ≤ b
      · have heq : a + ((b-a).toNat : ℤ) = b := by omega
        exact bounded_cohomology_image solidObjects.ι solid_mapExt_bijective K a (b-a).toNat
          ha (heq.symm ▸ hb) (fun i => ⟨⟨_,h i⟩,⟨Iso.refl _⟩⟩)
      · letI := ha
        letI := hb
        exact finiteDerivedImage_zero solidObjects.ι K
          (DerivedCategory.TStructure.t.isZero K b a (by omega))
    obtain ⟨X,_,⟨e⟩⟩ := he
    letI := ha
    letI := hb
    have hge := DerivedCategory.TStructure.t.isGE_of_iso e.symm a
    have hle := DerivedCategory.TStructure.t.isLE_of_iso e.symm b
    exact ⟨X,(solidDerived_isGE_iff X a).mp hge,(solidDerived_isLE_iff X b).mp hle,⟨e⟩⟩
  · rintro ⟨X,_,_,⟨e⟩⟩ i
    exact solidObjects.prop_of_iso ((homologyFunctor CM.Ambient i).mapIso e)
      (solidDerived_cohomology_solid X i)

/-- The ambient full subcategory of bounded complexes with solid cohomology. -/
def ambientBoundedSolid : ObjectProperty (DerivedCategory CM.Ambient.{u}) :=
  fun K => (∃ a : ℤ, K.IsGE a) ∧ (∃ b : ℤ, K.IsLE b) ∧
    ∀ i : ℤ, solidObjects ((homologyFunctor CM.Ambient i).obj K)

def solidBoundedFunctor :
    DerivedCategory.Bounded Solid.{u} ⥤ ambientBoundedSolid.FullSubcategory :=
  ambientBoundedSolid.lift (DerivedCategory.Bounded.ι ⋙ solidDerivedInclusion)
    (fun X => by
      obtain ⟨⟨a,ha⟩,⟨b,hb⟩⟩ := X.property
      exact ⟨⟨a,(solidDerived_isGE_iff X.obj a).mpr ha⟩,
        ⟨b,(solidDerived_isLE_iff X.obj b).mpr hb⟩,
        solidDerived_cohomology_solid X.obj⟩)

theorem solidBoundedFunctor_map_bijective (X Y : DerivedCategory.Bounded Solid.{u}) :
    Function.Bijective (solidBoundedFunctor.map : (X ⟶ Y) → _) := by
  obtain ⟨⟨a,ha⟩,⟨b,hb⟩⟩ := X.property
  obtain ⟨⟨c,hc⟩,⟨d,hd⟩⟩ := Y.property
  have h := solid_boundedDerived_mapBij X.obj Y.obj a b c d ha hb hc hd
  constructor
  · intro f g e
    apply ObjectProperty.hom_ext _
    apply h.injective
    exact congrArg (fun q => q.hom) e
  · intro f
    obtain ⟨g,hg⟩ := h.surjective f.hom
    exact ⟨ObjectProperty.homMk g,ObjectProperty.hom_ext _ hg⟩

local instance : solidBoundedFunctor.{u}.Full where
  map_surjective {X Y} := (solidBoundedFunctor_map_bijective X Y).surjective

local instance : solidBoundedFunctor.{u}.Faithful where
  map_injective {X Y} := (solidBoundedFunctor_map_bijective X Y).injective

local instance : solidBoundedFunctor.{u}.EssSurj where
  mem_essImage K := by
    obtain ⟨⟨a,ha⟩,⟨b,hb⟩,hK⟩ := K.property
    obtain ⟨X,hXa,hXb,⟨e⟩⟩ :=
      (solidDerived_bounded_essentialImage K.obj a b ha hb).mp hK
    let Y : DerivedCategory.Bounded Solid.{u} := ⟨X,⟨⟨a,hXa⟩,⟨b,hXb⟩⟩⟩
    exact ⟨Y,⟨ambientBoundedSolid.isoMk e⟩⟩

local instance : solidBoundedFunctor.{u}.IsEquivalence where

def solidBoundedEquivalence :
    DerivedCategory.Bounded Solid.{u} ≌ ambientBoundedSolid.FullSubcategory :=
  solidBoundedFunctor.asEquivalence

#print axioms solidBoundedEquivalence
#print axioms solid_boundedDerived_mapBij
#print axioms solidDerived_cohomologyIso
#print axioms solidDerived_isGE_iff
#print axioms solidDerived_isLE_iff
#print axioms solidDerived_bounded_essentialImage
end CM
