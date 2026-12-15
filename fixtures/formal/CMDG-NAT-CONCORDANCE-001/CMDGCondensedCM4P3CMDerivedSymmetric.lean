import CMDGCondensedCM4P3CMChainSymmetric
import Mathlib.CategoryTheory.Localization.Monoidal.Braided

noncomputable section
set_option backward.isDefEq.respectTransparency false
set_option maxHeartbeats 400000
open CategoryTheory Limits MonoidalCategory HomologicalComplex
open scoped CM
universe u
namespace CM

scoped instance ambientChainSymmetric : SymmetricCategory (ChainComplex CM.Ambient.{u} ℕ) :=
  chainKoszulSymmetric
scoped instance solidChainSymmetric : SymmetricCategory (ChainComplex Solid.{u} ℕ) :=
  chainKoszulSymmetric

scoped instance chainReflectionBraided : chainReflection.{u}.Braided where
  braided X Y := tensorTotalIso_symmetry X Y

scoped instance modelReflectionBraided : modelReflection.{u}.Braided where
  braided X Y := by
    apply ObjectProperty.hom_ext
    exact tensorTotalIso_symmetry X.obj Y.obj

variable [HasDerivedCategory CM.Ambient.{u}] [HasDerivedCategory Solid.{u}]

scoped instance ambientDerivedSymmetric : SymmetricCategory AmbientDerivedMonoidal.{u} :=
  inferInstanceAs (SymmetricCategory (LocalizedMonoidal
    (modelChainLocalization probeModel.{u}) (modelChainWeakEquivalence probeModel.{u}) (Iso.refl _)))

scoped instance solidDerivedSymmetric : SymmetricCategory SolidDerivedMonoidal.{u} :=
  inferInstanceAs (SymmetricCategory (LocalizedMonoidal
    (modelChainLocalization (projectiveTerm Solid.{u}))
    (modelChainWeakEquivalence (projectiveTerm Solid.{u})) (Iso.refl _)))

scoped instance ambientDerivedLocalizationBraided : ambientDerivedLocalization.{u}.Braided :=
  inferInstanceAs ((Localization.Monoidal.toMonoidalCategory
    (modelChainLocalization probeModel.{u}) (modelChainWeakEquivalence probeModel.{u}) (Iso.refl _)).Braided)

scoped instance solidDerivedLocalizationBraided : solidDerivedLocalization.{u}.Braided :=
  inferInstanceAs ((Localization.Monoidal.toMonoidalCategory
    (modelChainLocalization (projectiveTerm Solid.{u}))
    (modelChainWeakEquivalence (projectiveTerm Solid.{u})) (Iso.refl _)).Braided)

#print axioms ambientDerivedSymmetric
#print axioms solidDerivedSymmetric
#print axioms chainReflectionBraided
#print axioms modelReflectionBraided
end CM
