import CMDGCondensedCM4P3CMSolidReflector
import CMDGCondensedCM4P3DerivedCM5R0AmbientProjectiveGenerators
import Mathlib.Condensed.AB
import Mathlib.Algebra.Category.ModuleCat.FilteredColimits
import Mathlib.CategoryTheory.Presentable.StrongGenerator

/-! Use the Stonean extensive site and the genuine free Stonean generators
to prove local finite presentability of the integer condensed category. -/
noncomputable section
open CategoryTheory Limits Opposite
universe u
namespace CM
open CMDG.CondensedCM5R0

abbrev stoneanFree (S : Stonean.{u}) : CM.Ambient.{u} :=
  (Condensed.profiniteFree CM.ZLift).obj (Stonean.toProfinite.obj S)

def stoneanExtensiveEquiv :
    CM.Ambient.{u} ≌ Sheaf (extensiveTopology Stonean.{u}) (ModuleCat CM.ZLift) :=
  (Condensed.StoneanCompHaus.equivalence (ModuleCat CM.ZLift)).symm.trans
    Presheaf.coherentExtensiveEquivalence

def stoneanEvaluation (S : Stonean.{u}) : CM.Ambient.{u} ⥤ Type (u+1) :=
  stoneanExtensiveEquiv.functor ⋙ sheafToPresheaf _ _ ⋙
    (evaluation _ _).obj (op S) ⋙ CategoryTheory.forget _

set_option backward.isDefEq.respectTransparency false in
def stoneanHomEvaluation (S : Stonean.{u}) :
    coyoneda.obj (op (stoneanFree S)) ≅ stoneanEvaluation S :=
  NatIso.ofComponents
    (fun A => Equiv.toIso (freeProfiniteSectionsEquiv (Stonean.toProfinite.obj S) A))
    (by
      intro A B f
      ext g
      exact freeProfiniteSectionsEquiv_naturality_target (Stonean.toProfinite.obj S) g f)

theorem stoneanFree_presentable (S : Stonean.{u}) (κ : Cardinal.{u+1})
    [Fact κ.IsRegular] : IsCardinalPresentable (stoneanFree S) κ := by
  constructor
  intro J _ _
  letI := isFiltered_of_isCardinalFiltered J κ
  haveI : PreservesColimitsOfShape J (stoneanEvaluation S) := by
    unfold stoneanEvaluation
    infer_instance
  exact preservesColimitsOfShape_of_natIso (stoneanHomEvaluation S).symm

def stoneanGenerators : ObjectProperty CM.Ambient.{u} :=
  ObjectProperty.ofObj stoneanFree

instance : ObjectProperty.Small.{u+1} stoneanGenerators.{u} := by
  unfold stoneanGenerators
  infer_instance

theorem stoneanGenerators_strong : stoneanGenerators.{u}.IsStrongGenerator := by
  apply ObjectProperty.IsStrongGenerator.mk_of_exists_extremalEpi.{u+1}
  intro X
  letI : Epi (generatorCover X) := generatorCover_epi X
  letI : ExtremalEpi (generatorCover X) := by
    constructor
    intro Z p i fac hi
    letI : Epi i := epi_of_epi_fac fac
    exact isIso_of_mono_of_epi i
  exact ⟨generatorIndex X, generatorFamily X,
    fun j => ⟨j.1⟩, _, coproductIsCoproduct _, generatorCover X, inferInstance⟩

theorem ambient_locallyPresentable (κ : Cardinal.{u+1}) [Fact κ.IsRegular] :
    IsCardinalLocallyPresentable CM.Ambient.{u} κ := by
  rw [IsCardinalLocallyPresentable.iff_exists_isStrongGenerator]
  refine ⟨stoneanGenerators, inferInstance, stoneanGenerators_strong, ?_⟩
  rintro _ ⟨S⟩
  exact stoneanFree_presentable S κ

theorem solid_inclusion_isRightAdjoint_unconditional :
    solidObjects.{u}.ι.IsRightAdjoint := by
  letI : Fact (Cardinal.aleph0 : Cardinal.{u+1}).IsRegular := Cardinal.fact_isRegular_aleph0
  letI : IsCardinalLocallyPresentable CM.Ambient.{u} (Cardinal.aleph0 : Cardinal.{u+1}) :=
    ambient_locallyPresentable Cardinal.aleph0
  letI : IsLocallyPresentable.{u+1} CM.Ambient.{u} :=
    ⟨⟨Cardinal.aleph0, inferInstance, inferInstance⟩⟩
  exact solid_inclusion_isRightAdjoint_of_presentable (fun _ => inferInstance)
    (fun _ => inferInstance)

#print axioms stoneanFree_presentable
#print axioms ambient_locallyPresentable
#print axioms solid_inclusion_isRightAdjoint_unconditional
end CM
