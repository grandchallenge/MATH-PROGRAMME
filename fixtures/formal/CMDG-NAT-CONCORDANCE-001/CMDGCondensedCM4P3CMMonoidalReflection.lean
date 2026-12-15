import CMDGCondensedCM4P3CMDerivedMonoidal

noncomputable section
set_option backward.isDefEq.respectTransparency false
set_option maxHeartbeats 400000
open CategoryTheory Limits MonoidalCategory MonoidalClosed HomologicalComplex
open scoped CM
universe u
namespace CM

local notation "c" => ComplexShape.down ℕ

def chainReflection : ChainComplex CM.Ambient.{u} ℕ ⥤ ChainComplex Solid.{u} ℕ :=
  solidify.mapHomologicalComplex c

scoped instance chainReflectionMonoidal : chainReflection.{u}.Monoidal :=
  Functor.CoreMonoidal.toMonoidal {
    εIso := tensorUnitComparison
    μIso := tensorTotalIso
    μIso_hom_natural_left := by
      intro X Y f Z
      have h := tensorTotalIso_natural f (𝟙 Z)
      have hi : reflectedMap (𝟙 Z) = 𝟙 (reflectedComplex Z) :=
        chainReflection.map_id Z
      rw [hi] at h
      exact h
    μIso_hom_natural_right := by
      intro X Y Z f
      have h := tensorTotalIso_natural (𝟙 Z) f
      have hi : reflectedMap (𝟙 Z) = 𝟙 (reflectedComplex Z) :=
        chainReflection.map_id Z
      rw [hi] at h
      exact h
    associativity := tensorTotalIso_associativity
    left_unitality := tensorTotalIso_leftUnit
    right_unitality := tensorTotalIso_rightUnit }

def modelReflection : AmbientModels.{u} ⥤ SolidModels.{u} :=
  (modelChainObjects (projectiveTerm Solid.{u})).lift
    ((modelChainObjects probeModel.{u}).ι ⋙ chainReflection)
    (fun X n => probeModel_reflect_projective (X.property n))

scoped instance modelReflectionMonoidal : modelReflection.{u}.Monoidal :=
  Functor.CoreMonoidal.toMonoidal {
    εIso := ObjectProperty.isoMk _ tensorUnitComparison
    μIso := fun X Y => ObjectProperty.isoMk _ (tensorTotalIso X.obj Y.obj)
    μIso_hom_natural_left := by
      intro X Y f Z
      apply ObjectProperty.hom_ext
      exact Functor.LaxMonoidal.μ_natural_left chainReflection f.hom Z.obj
    μIso_hom_natural_right := by
      intro X Y Z f
      apply ObjectProperty.hom_ext
      exact Functor.LaxMonoidal.μ_natural_right chainReflection Z.obj f.hom
    associativity := by
      intro X Y Z
      apply ObjectProperty.hom_ext
      exact tensorTotalIso_associativity X.obj Y.obj Z.obj
    left_unitality := by
      intro X
      apply ObjectProperty.hom_ext
      exact tensorTotalIso_leftUnit X.obj
    right_unitality := by
      intro X
      apply ObjectProperty.hom_ext
      exact tensorTotalIso_rightUnit X.obj }

#print axioms chainReflectionMonoidal
#print axioms modelReflectionMonoidal
end CM
