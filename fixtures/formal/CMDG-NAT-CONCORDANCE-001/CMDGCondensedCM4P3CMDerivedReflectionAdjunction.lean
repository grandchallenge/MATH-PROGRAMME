import CMDGCondensedCM4P3CMRelativeModelAdjunction

noncomputable section
set_option backward.isDefEq.respectTransparency false
set_option maxHeartbeats 400000
open CategoryTheory Limits HomologicalComplex
open scoped CM
universe u
namespace CM
variable [HasDerivedCategory CM.Ambient.{u}] [HasDerivedCategory Solid.{u}]
local instance : PreservesFiniteLimits solidObjects.{u}.ι := solidInclusion_preservesFiniteLimits
local instance : PreservesFiniteColimits solidObjects.{u}.ι := solidInclusion_preservesFiniteColimits
local instance : solidObjects.{u}.ι.Additive := inferInstance

def relativeLocalization : RelativeModels.{u} ⥤ AmbientDerivedMonoidal.{u} :=
  modelChainLocalization relativeTerm.{u}

scoped instance : relativeLocalization.{u}.IsLocalization (modelChainWeakEquivalence relativeTerm.{u}) :=
  modelChainLocalization_isLocalization _ relativeTerm_projective
    (fun i h => relativeAcyclic_iso i.symm h) (fun h k => relativeTerm_biprod h k)

omit [HasDerivedCategory CM.Ambient.{u}] in
theorem relativeReflection_inverts :
    (modelChainWeakEquivalence relativeTerm.{u}).IsInvertedBy
      (relativeReflection ⋙ solidDerivedLocalization) := by
  intro X Y f hf
  apply Localization.inverts solidDerivedLocalization (modelChainWeakEquivalence (projectiveTerm Solid.{u}))
  exact relativeReflection_quasiIso f.hom hf X.property Y.property

omit [HasDerivedCategory Solid.{u}] in
theorem relativeInclusion_inverts :
    (modelChainWeakEquivalence (projectiveTerm Solid.{u})).IsInvertedBy
      (relativeInclusion ⋙ relativeLocalization) := by
  intro X Y f hf
  apply Localization.inverts relativeLocalization (modelChainWeakEquivalence relativeTerm.{u})
  change QuasiIso (chainInclusion.map f.hom)
  letI : QuasiIso f.hom := hf
  exact HomologicalComplex.quasiIso_map_of_preservesHomology _ _

def relativeDerivedReflection : AmbientDerivedMonoidal.{u} ⥤ SolidDerivedMonoidal.{u} :=
  Localization.lift (relativeReflection ⋙ solidDerivedLocalization)
    relativeReflection_inverts relativeLocalization

def derivedSolidInclusion : SolidDerivedMonoidal.{u} ⥤ AmbientDerivedMonoidal.{u} :=
  Localization.lift (relativeInclusion ⋙ relativeLocalization)
    relativeInclusion_inverts solidDerivedLocalization

def relativeDerivedReflection_fac :
    relativeLocalization ⋙ relativeDerivedReflection.{u} ≅ relativeReflection ⋙ solidDerivedLocalization :=
  Localization.fac _ relativeReflection_inverts relativeLocalization

def derivedSolidInclusion_fac :
    solidDerivedLocalization ⋙ derivedSolidInclusion.{u} ≅ relativeInclusion ⋙ relativeLocalization :=
  Localization.fac _ relativeInclusion_inverts solidDerivedLocalization

local instance : CatCommSq relativeReflection.{u} relativeLocalization solidDerivedLocalization relativeDerivedReflection :=
  ⟨relativeDerivedReflection_fac.symm⟩
local instance : CatCommSq relativeInclusion.{u} solidDerivedLocalization relativeLocalization derivedSolidInclusion :=
  ⟨derivedSolidInclusion_fac.symm⟩

def relativeDerivedAdjunction : relativeDerivedReflection.{u} ⊣ derivedSolidInclusion.{u} :=
  relativeModelAdjunction.localization relativeLocalization (modelChainWeakEquivalence relativeTerm.{u})
    solidDerivedLocalization (modelChainWeakEquivalence (projectiveTerm Solid.{u}))
    relativeDerivedReflection derivedSolidInclusion

omit [HasDerivedCategory CM.Ambient.{u}] [HasDerivedCategory Solid.{u}] in
theorem relativeModelCounit_isIso (X : SolidModels.{u}) :
    IsIso (relativeModelAdjunction.counit.app X) := by
  apply (ObjectProperty.isIso_hom_iff _).1
  letI : ∀ n, IsIso ((relativeModelAdjunction.counit.app X).hom.f n) :=
    fun n => solidify_counit_isIso (X.obj.X n)
  exact HomologicalComplex.Hom.isIso_of_components _

theorem relativeDerivedCounit_model_isIso (X : SolidModels.{u}) :
    IsIso (relativeDerivedAdjunction.counit.app (solidDerivedLocalization.obj X)) := by
  unfold relativeDerivedAdjunction
  rw [relativeModelAdjunction.localization_counit_app]
  letI := relativeModelCounit_isIso X
  infer_instance

scoped instance relativeDerivedCounit_isIso : IsIso (relativeDerivedAdjunction.{u}).counit := by
  have hX : ∀ X, IsIso (relativeDerivedAdjunction.{u}.counit.app X) := by
    intro X
    letI : solidDerivedLocalization.{u}.EssSurj :=
      Localization.essSurj solidDerivedLocalization (modelChainWeakEquivalence (projectiveTerm Solid.{u}))
    let e := solidDerivedLocalization.objObjPreimageIso X
    letI := relativeDerivedCounit_model_isIso (solidDerivedLocalization.objPreimage X)
    have h := relativeDerivedAdjunction.counit.naturality e.hom
    haveI : IsIso ((derivedSolidInclusion ⋙ relativeDerivedReflection).map e.hom ≫ relativeDerivedAdjunction.counit.app X) := by
      rw [h]
      infer_instance
    exact IsIso.of_isIso_comp_left ((derivedSolidInclusion ⋙ relativeDerivedReflection).map e.hom) _
  letI := hX
  exact NatIso.isIso_of_isIso_app _

#print axioms relativeDerivedAdjunction
#print axioms relativeDerivedCounit_isIso
end CM
