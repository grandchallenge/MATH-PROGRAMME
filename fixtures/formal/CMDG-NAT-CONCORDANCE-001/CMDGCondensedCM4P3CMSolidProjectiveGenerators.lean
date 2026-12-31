import CMDGCondensedCM4P3CMAllSolidExt
import CMDGCondensedCM4P3CMLargeCoproductExt
import Mathlib.CategoryTheory.Preadditive.LeftExact

/-! Enough genuine projectives in the solid category, and their
relative ambient acyclicity. Projectivity is internal, not ambient. -/
noncomputable section
set_option backward.isDefEq.respectTransparency false
set_option maxHeartbeats 100000
open CategoryTheory Limits
open CMDG.CondensedCM5R0
universe u
namespace CM
abbrev Solid := solidObjects.{u}.FullSubcategory
local instance : solidObjects.{u}.IsClosedUnderCokernels := solid_cokernels_unconditional
private noncomputable instance : HasExt.{u+2} CM.Ambient.{u} := HasExt.standard _

theorem solidInclusion_preservesEpi : solidObjects.{u}.ι.PreservesEpimorphisms :=
  solidObjects.preservesEpimorphisms_ι_of_isNormalMonoCategory

local instance : solidObjects.{u}.ι.PreservesEpimorphisms := solidInclusion_preservesEpi

theorem solid_projective_of_relativeExtOne (P : Solid.{u})
    (h : ∀ A : Solid.{u}, ∀ e : Abelian.Ext P.obj A.obj 1, e=0) :
    Projective P where
  factors {E X} g f _ := by
    letI : Epi f.hom := inferInstanceAs (Epi (solidObjects.ι.map f))
    let K : Solid.{u} := ⟨kernel f.hom,solidObjects.prop_kernel f.hom E.property X.property⟩
    let S := ShortComplex.kernelSequence f.hom
    letI : Epi S.g := inferInstanceAs (Epi f.hom)
    have hS : S.ShortExact := ShortComplex.ShortExact.mk (ShortComplex.kernelSequence_exact f.hom)
    obtain ⟨b,hb⟩ := hom_lift_of_extOne_zero S hS P.obj (h K) g.hom
    exact ⟨ObjectProperty.homMk b, ObjectProperty.hom_ext solidObjects hb⟩

abbrev solidFree (T : Profinite.{u}) : Solid.{u} :=
  ⟨G T,freeSolid_isSolid T⟩

theorem solidFree_projective (T : Profinite.{u}) : Projective (solidFree T) :=
  solid_projective_of_relativeExtOne _ (fun A => (all_solid_probeExtPositive A.obj A.property 0 T).2)

abbrev solidCoverSource (A : Solid.{u}) : Solid.{u} :=
  ⟨∐ solidGeneratorFamily A.obj,solidGeneratorSource_solid A.obj⟩

abbrev solidCoverMap (A : Solid.{u}) : solidCoverSource A ⟶ A :=
  ObjectProperty.homMk (solidGeneratorCover A.obj A.property)

theorem solidCoverMap_epi (A : Solid.{u}) : Epi (solidCoverMap A) := by
  letI : Epi (solidObjects.ι.map (solidCoverMap A)) :=
    solidGeneratorCover_epi A.obj A.property
  exact solidObjects.ι.epi_of_epi_map (solidGeneratorCover_epi A.obj A.property)

theorem solidCoverSource_relativeExtZero (A B : Solid.{u}) (q : ℕ)
    (e : Abelian.Ext (solidCoverSource A).obj B.obj (q+1)) : e=0 :=
  large_coproduct_extPositive_zero (solidGeneratorFamily A.obj) B.obj q
    (fun (j : generatorIndex A.obj) => (all_solid_probeExtPositive B.obj B.property q (Stonean.toProfinite.obj j.1)).2) e

theorem solidCoverSource_projective (A : Solid.{u}) : Projective (solidCoverSource A) :=
  solid_projective_of_relativeExtOne _ (fun B => solidCoverSource_relativeExtZero A B 0)

def solidProjectivePresentation (A : Solid.{u}) : ProjectivePresentation A where
  p := solidCoverSource A
  f := solidCoverMap A
  projective := solidCoverSource_projective A
  epi := solidCoverMap_epi A

theorem solid_enoughProjectives : EnoughProjectives Solid.{u} :=
  ⟨fun A => ⟨solidProjectivePresentation A⟩⟩

theorem solidProjective_relativeExtZero (P B : Solid.{u}) (hP : Projective P)
    (q : ℕ) (e : Abelian.Ext P.obj B.obj (q+1)) : e=0 := by
  letI := hP
  letI := solidCoverMap_epi P
  obtain ⟨s,hs⟩ := Projective.factors (𝟙 P) (solidCoverMap P)
  have h : s.hom ≫ (solidCoverMap P).hom = 𝟙 P.obj :=
    congrArg (fun f : P ⟶ P => f.hom) hs
  exact ext_zero_of_source_retract s.hom (solidCoverMap P).hom h (q+1)
    (solidCoverSource_relativeExtZero P B q) e

#print axioms solidFree_projective
#print axioms solidProjectivePresentation
#print axioms solid_enoughProjectives
#print axioms solidProjective_relativeExtZero
end CM
