import CMDGCondensedCM4P3CMMonoidalModels

noncomputable section
set_option backward.isDefEq.respectTransparency false
set_option maxHeartbeats 200000
open CategoryTheory CategoryTheory.Functor Limits MonoidalCategory HomologicalComplex
open scoped CM
universe u
namespace CM

variable [HasDerivedCategory CM.Ambient.{u}] [HasDerivedCategory Solid.{u}]

scoped instance : (modelChainLocalization (probeModel.{u})).IsLocalization
    (modelChainWeakEquivalence probeModel.{u}) :=
  modelChainLocalization_isLocalization _ probeModel_projective
    (fun i h => probeModel_iso i h) (fun h k => probeModel_biprod h k)

scoped instance : (modelChainLocalization (projectiveTerm Solid.{u})).IsLocalization
    (modelChainWeakEquivalence (projectiveTerm Solid.{u})) :=
  modelChainLocalization_isLocalization _ (fun _ h => h)
    (fun i h => Projective.of_iso i h) (fun h k => solidProjective_biprod h k)

/-- The actual full subcategory of ambient derived objects with a
nonnegative chain representative, equipped with its localized tensor. -/
abbrev AmbientDerivedMonoidal :=
  LocalizedMonoidal (modelChainLocalization (probeModel.{u}))
    (modelChainWeakEquivalence probeModel.{u}) (Iso.refl _)

/-- The corresponding intrinsic solid derived category. -/
abbrev SolidDerivedMonoidal :=
  LocalizedMonoidal (modelChainLocalization (projectiveTerm Solid.{u}))
    (modelChainWeakEquivalence (projectiveTerm Solid.{u})) (Iso.refl _)

def ambientDerivedLocalization : AmbientModels.{u} ⥤ AmbientDerivedMonoidal.{u} :=
  Localization.Monoidal.toMonoidalCategory _ _ (Iso.refl _)

def solidDerivedLocalization : SolidModels.{u} ⥤ SolidDerivedMonoidal.{u} :=
  Localization.Monoidal.toMonoidalCategory _ _ (Iso.refl _)

scoped instance : ambientDerivedLocalization.{u}.Monoidal :=
  inferInstanceAs ((Localization.Monoidal.toMonoidalCategory
    (modelChainLocalization (probeModel.{u})) (modelChainWeakEquivalence probeModel.{u}) (Iso.refl _)).Monoidal)

scoped instance : solidDerivedLocalization.{u}.Monoidal :=
  inferInstanceAs ((Localization.Monoidal.toMonoidalCategory
    (modelChainLocalization (projectiveTerm Solid.{u}))
    (modelChainWeakEquivalence (projectiveTerm Solid.{u})) (Iso.refl _)).Monoidal)

def ambientDerivedTensorBifunctor : AmbientDerivedMonoidal.{u} ⥤
    AmbientDerivedMonoidal.{u} ⥤ AmbientDerivedMonoidal.{u} :=
  curriedTensor _

def solidDerivedTensorBifunctor : SolidDerivedMonoidal.{u} ⥤
    SolidDerivedMonoidal.{u} ⥤ SolidDerivedMonoidal.{u} :=
  curriedTensor _

def ambientDerivedTensorIso (P Q : AmbientModels.{u}) :
    ambientDerivedLocalization.obj P ⊗ ambientDerivedLocalization.obj Q ≅
      ambientDerivedLocalization.obj (P ⊗ Q) :=
  Functor.Monoidal.μIso ambientDerivedLocalization P Q

def solidDerivedTensorIso (P Q : SolidModels.{u}) :
    solidDerivedLocalization.obj P ⊗ solidDerivedLocalization.obj Q ≅
      solidDerivedLocalization.obj (P ⊗ Q) :=
  Functor.Monoidal.μIso solidDerivedLocalization P Q

omit [HasDerivedCategory Solid.{u}] in
theorem ambientDerived_pentagon (P Q R S : AmbientDerivedMonoidal.{u}) :
    (α_ P Q R).hom ▷ S ≫ (α_ P (Q ⊗ R) S).hom ≫ P ◁ (α_ Q R S).hom =
      (α_ (P ⊗ Q) R S).hom ≫ (α_ P Q (R ⊗ S)).hom :=
  MonoidalCategory.pentagon P Q R S

omit [HasDerivedCategory CM.Ambient.{u}] in
theorem solidDerived_pentagon (P Q R S : SolidDerivedMonoidal.{u}) :
    (α_ P Q R).hom ▷ S ≫ (α_ P (Q ⊗ R) S).hom ≫ P ◁ (α_ Q R S).hom =
      (α_ (P ⊗ Q) R S).hom ≫ (α_ P Q (R ⊗ S)).hom :=
  MonoidalCategory.pentagon P Q R S

omit [HasDerivedCategory Solid.{u}] in
theorem ambientDerived_triangle (P Q : AmbientDerivedMonoidal.{u}) :
    (α_ P (𝟙_ _) Q).hom ≫ P ◁ (λ_ Q).hom = (ρ_ P).hom ▷ Q :=
  MonoidalCategory.triangle P Q

omit [HasDerivedCategory CM.Ambient.{u}] in
theorem solidDerived_triangle (P Q : SolidDerivedMonoidal.{u}) :
    (α_ P (𝟙_ _) Q).hom ≫ P ◁ (λ_ Q).hom = (ρ_ P).hom ▷ Q :=
  MonoidalCategory.triangle P Q

#print axioms ambientDerivedTensorBifunctor
#print axioms solidDerivedTensorBifunctor
#print axioms ambientDerived_pentagon
#print axioms solidDerived_pentagon
#print axioms ambientDerived_triangle
#print axioms solidDerived_triangle
end CM
